from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Max, Prefetch
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import AttemptAnswer, Exam, ExamAttempt, ExamSection, Question
from .services.attempts import evaluate_attempt
from .services.ai_evaluator import evaluate_speaking_transcript, evaluate_writing
from .services.listening_evidence import build_listening_review_parts
from .services.reading_evidence import build_reading_review_parts
from .services.writing_review import build_writing_review_tasks
from .services.scoring.cefr import CEFRScorer
from .services.scoring.ielts import IELTSScorer
from core.services.groq import GroqError, transcribe_audio
from core.services.muxlisa import MuxlisaError, submit_audio


EXAM_FAMILY_META = {
    'ielts': {
        'code': 'IELTS',
        'title': 'IELTS Academic',
        'language_label': 'Ingliz tili',
        'badge': 'Band 4.0 – 9.0',
        'theme': 'blue',
        'flag': 'gb',
        'desc': '4 ta asosiy ko‘nikma (Listening, Reading, Writing, Speaking) bo‘yicha sinov imtihonlari va Overall Band baho.',
        'order': 1,
    },
    'cefr': {
        'code': 'CEFR',
        'title': 'CEFR Multilevel (A1 – C1)',
        'language_label': 'Ingliz tili',
        'badge': 'Multilevel • A1–C1',
        'theme': 'coral',
        'flag': 'gb',
        'desc': 'O‘zbekiston rasmiy CEFR standarti bo‘yicha Reading, Listening, Writing, Speaking va daraja aniqlash testlari.',
        'order': 2,
    },
    'goethe': {
        'code': 'GOETHE',
        'title': 'Goethe-Zertifikat (A1 – B2)',
        'language_label': 'Nemis tili',
        'badge': 'Nemis tili • Goethe',
        'theme': 'coral',
        'flag': 'de',
        'desc': 'Germaniyada o‘qish va Ausbildung uchun Goethe-Zertifikat imtihoniga tayyorlik testlari.',
        'order': 3,
    },
    'topik': {
        'code': 'TOPIK',
        'title': 'TOPIK I / II (1–4 daraja)',
        'language_label': 'Koreys tili',
        'badge': 'Koreys tili • TOPIK',
        'theme': 'blue',
        'flag': 'kr',
        'desc': 'Koreya universitetlari va grantlari uchun TOPIK lug‘at, grammatika hamda o‘qib tushunish testlari.',
        'order': 4,
    },
    'hsk': {
        'code': 'HSK',
        'title': 'HSK Sinov Imtihoni (HSK 1 – 4)',
        'language_label': 'Xitoy tili',
        'badge': 'Xitoy tili • HSK',
        'theme': 'dark',
        'flag': 'cn',
        'desc': 'Xitoy tili (Hanzi & Pinyin) bo‘yicha xalqaro HSK darajangizni aniqlash uchun interaktiv testlar.',
        'order': 5,
    },
    'torfl': {
        'code': 'TRKI',
        'title': 'TORFL / TRKI (A1 – B2)',
        'language_label': 'Rus tili',
        'badge': 'Rus tili • TRKI',
        'theme': 'blue',
        'flag': 'ru',
        'desc': 'Rus tili grammatikasi, kelishiklar va erkin muloqot darajangizni xalqaro TRKI standarti bo‘yicha tekshiring.',
        'order': 6,
    },
}


def _infer_attempt_skill(attempt):
    """Attempt qaysi ko'nikmaga tegishli ekanligini aniqlaydi."""
    if attempt.skill:
        return attempt.skill.lower()
    if attempt.exam:
        meta_skill = ((attempt.exam.meta_json or {}).get('skill') or '').lower()
        if meta_skill:
            return meta_skill
        if attempt.exam.exam_type == Exam.ExamType.MOCK:
            return 'full'
    title_low = (attempt.exam_title_snapshot or '').lower()
    for sk in ('listening', 'reading', 'writing', 'speaking'):
        if sk in title_low:
            return sk
    return 'other'


TRACK_META = [
    {
        'key': 'ielts',
        'code': 'IELTS',
        'flag': 'gb',
        'title': 'IELTS Academic',
        'language_code': 'english',
        'language_label': 'Ingliz tili',
        'scale_label': 'Band 4.0 – 9.0',
    },
    {
        'key': 'cefr',
        'code': 'CEFR',
        'flag': 'gb',
        'title': 'CEFR Multilevel',
        'language_code': 'english',
        'language_label': 'Ingliz tili',
        'scale_label': 'A1 – C1 (75 ball)',
    },
    {
        'key': 'goethe',
        'code': 'Goethe',
        'flag': 'de',
        'title': 'Goethe-Zertifikat',
        'language_code': 'german',
        'language_label': 'Nemis tili',
        'scale_label': 'A1 – B2',
    },
    {
        'key': 'topik',
        'code': 'TOPIK',
        'flag': 'kr',
        'title': 'TOPIK I / II',
        'language_code': 'korean',
        'language_label': 'Koreys tili',
        'scale_label': '1 – 6 daraja',
    },
    {
        'key': 'hsk',
        'code': 'HSK',
        'flag': 'cn',
        'title': 'HSK',
        'language_code': 'chinese',
        'language_label': 'Xitoy tili',
        'scale_label': 'HSK 1 – 6',
    },
    {
        'key': 'torfl',
        'code': 'TRKI',
        'flag': 'ru',
        'title': 'TRKI / TORFL',
        'language_code': 'russian',
        'language_label': 'Rus tili',
        'scale_label': 'A1 – B2',
    },
]
TRACK_BY_KEY = {t['key']: t for t in TRACK_META}


def dashboard_view(request):
    """Bosh sahifa: anonim mehmonlar uchun LearnNow Welcome/Landing, kirgan o'quvchilar uchun Bento Dashboard."""
    from articles.models import Article, ArticleUnlock
    from billing.models import CoinPackage, ensure_default_packages

    if not request.user.is_authenticated:
        packages = list(CoinPackage.objects.filter(is_active=True).order_by('order', 'price_uzs'))
        if not packages:
            packages = ensure_default_packages()
        return render(request, 'landing.html', {
            'track_tabs': TRACK_META,
            'tariff_packages': packages,
            'exams_count': Exam.objects.filter(is_active=True).count(),
            'questions_count': Question.objects.count(),
            'articles_count': Article.objects.filter(is_active=True).count(),
        })

    context = {'page_title': 'Dashboard'}
    today = timezone.localdate()
    day_labels = ['Du', 'Se', 'Ch', 'Pa', 'Ju', 'Sh', 'Ya']

    req_track = (request.GET.get('track') or '').strip().lower()
    needs_target_exam = False

    if request.user.is_authenticated:
        if req_track in TRACK_BY_KEY and request.user.target_exam != req_track:
            request.user.target_exam = req_track
            request.user.save(update_fields=['target_exam', 'updated_at'])

        needs_target_exam = not bool(request.user.target_exam)
        active_track = request.user.target_exam if request.user.target_exam in TRACK_BY_KEY else 'ielts'
        active_track_meta = TRACK_BY_KEY[active_track]

        all_attempts = list(
            ExamAttempt.objects.filter(user=request.user)
            .select_related('exam')
            .order_by('-submitted_at', '-created_at')
        )
        # Faqat tanlangan imtihon yo'nalishiga (IELTS / CEFR / Goethe / ...) tegishli urinishlar
        attempts = [
            a for a in all_attempts
            if a.exam and a.exam.exam_family == active_track
        ]
        scored = [a for a in attempts if a.score_pct is not None]
        avg_score = round(sum(float(a.score_pct) for a in scored) / len(scored)) if scored else 0

        best_attempt = max(scored, key=lambda a: float(a.score_pct)) if scored else None
        best_score = round(float(best_attempt.score_pct)) if best_attempt else 0
        best_attempt_title = best_attempt.exam_title_snapshot if best_attempt else ''

        # Tanlangan yo'nalishdagi oxirgi daraja / Band
        track_level_label = ''
        for a in scored:
            if a.overall_label:
                track_level_label = a.overall_label
                break

        # Oxirgi 2 natija bo'yicha o'sish trendi
        trend_delta = None
        if len(scored) >= 2:
            trend_delta = round(float(scored[0].score_pct) - float(scored[1].score_pct))

        # Shu haftadagi testlar soni (tanlangan yo'nalish bo'yicha)
        week_start = today - timedelta(days=6)
        week_tests_count = sum(
            1 for a in attempts
            if (a.submitted_at or a.created_at) and timezone.localtime(a.submitted_at or a.created_at).date() >= week_start
        )

        # Umumiy kunlik faollik (streak barcha o'qish harakatlaridan hisoblanadi)
        active_dates = set()
        for a in all_attempts:
            dt = a.submitted_at or a.created_at
            if dt:
                active_dates.add(timezone.localtime(dt).date())
        unlock_qs = ArticleUnlock.objects.filter(user=request.user)
        unlocked_ids = set(unlock_qs.values_list('article_id', flat=True))
        for udt in unlock_qs.values_list('unlocked_at', flat=True):
            if udt:
                active_dates.add(timezone.localtime(udt).date())

        streak_days = 0
        cursor_day = today
        if cursor_day not in active_dates:
            cursor_day = today - timedelta(days=1)
        while cursor_day in active_dates:
            streak_days += 1
            cursor_day -= timedelta(days=1)

        week_activity = []
        for offset in range(6, -1, -1):
            d = today - timedelta(days=offset)
            week_activity.append({
                'label': day_labels[d.weekday()],
                'active': d in active_dates,
                'is_today': d == today,
            })

        # Oxirgi 12 ta baholangan urinish (xronologik tartibda Line Chart uchun)
        chrono_scored = list(reversed(scored[:12]))
        progress_points = [
            {
                'label': (a.submitted_at or a.created_at).strftime('%d.%m'),
                'title': a.exam_title_snapshot,
                'score': round(float(a.score_pct), 1),
                'badge': a.overall_label or f'{round(float(a.score_pct))}%',
            }
            for a in chrono_scored
        ]

        # 4 ta ko'nikma bo'yicha o'rtacha ko'rsatkichlar
        skill_defs = [
            ('listening', 'Listening', '#2563eb'),
            ('reading', 'Reading', '#065F46'),
            ('writing', 'Writing', '#d97706'),
            ('speaking', 'Speaking', '#7c3aed'),
        ]
        scores_by_skill = {k: [] for k, _, _ in skill_defs}
        for a in scored:
            sk = _infer_attempt_skill(a)
            if sk in scores_by_skill:
                scores_by_skill[sk].append(float(a.score_pct))

        skill_stats = []
        for key, label, color in skill_defs:
            vals = scores_by_skill[key]
            avg_val = round(sum(vals) / len(vals)) if vals else 0
            skill_stats.append({
                'key': key,
                'label': label,
                'color': color,
                'avg': avg_val,
                'count': len(vals),
            })

        attempted_skills = [s for s in skill_stats if s['count'] > 0]
        weakest_skill = min(attempted_skills, key=lambda s: s['avg']) if attempted_skills else None

        recent_rows = [
            {'attempt': a, 'skill_key': _infer_attempt_skill(a)}
            for a in attempts[:5]
        ]

        # Faqat tanlangan imtihon tilidagi tavsiya maqolalar
        track_lang = active_track_meta['language_code']
        rec_articles = list(Article.objects.filter(is_active=True, language=track_lang).order_by('-created_at')[:3])
        for art in rec_articles:
            art.is_unlocked = (art.coin_price == 0) or (art.id in unlocked_ids)

        ring_circ = 276.46
        ring_offset = round(ring_circ * (1 - max(0, min(100, avg_score)) / 100.0), 1)

        context.update({
            'active_track': active_track,
            'active_track_meta': active_track_meta,
            'track_tabs': TRACK_META,
            'needs_target_exam': needs_target_exam,
            'track_level_label': track_level_label,
            'attempts_total': len(attempts),
            'avg_score': avg_score,
            'best_score': best_score,
            'best_attempt_title': best_attempt_title,
            'trend_delta': trend_delta,
            'week_tests_count': week_tests_count,
            'streak_days': streak_days,
            'week_activity': week_activity,
            'unlocked_articles_count': len(unlocked_ids),
            'recent_rows': recent_rows,
            'progress_points': progress_points,
            'skill_stats': skill_stats,
            'weakest_skill': weakest_skill,
            'recommend_family': active_track,
            'recommended_articles': rec_articles,
            'ring_offset': ring_offset,
        })
    else:
        active_track = req_track if req_track in TRACK_BY_KEY else 'ielts'
        active_track_meta = TRACK_BY_KEY[active_track]
        rec_articles = list(Article.objects.filter(is_active=True, language=active_track_meta['language_code']).order_by('-created_at')[:3])
        context.update({
            'active_track': active_track,
            'active_track_meta': active_track_meta,
            'track_tabs': TRACK_META,
            'needs_target_exam': False,
            'track_level_label': '',
            'attempts_total': 0,
            'avg_score': 0,
            'best_score': 0,
            'best_attempt_title': '',
            'trend_delta': None,
            'week_tests_count': 0,
            'streak_days': 0,
            'week_activity': [{'label': day_labels[(today - timedelta(days=o)).weekday()], 'active': False, 'is_today': o == 0} for o in range(6, -1, -1)],
            'unlocked_articles_count': 0,
            'recent_rows': [],
            'progress_points': [],
            'skill_stats': [],
            'weakest_skill': None,
            'recommend_family': active_track,
            'recommended_articles': rec_articles,
            'ring_offset': 276.46,
        })
    hour = timezone.localtime().hour
    if 5 <= hour < 12:
        greeting = 'Xayrli tong'
    elif 12 <= hour < 18:
        greeting = 'Xayrli kun'
    elif 18 <= hour < 22:
        greeting = 'Xayrli kech'
    else:
        greeting = 'Xayrli tun'
    context['greeting'] = greeting
    return render(request, 'exams/dashboard.html', context)


@login_required
def exams_hub_view(request):
    """Imtihonlar markazi: faqat imtihon yo'nalishlari (IELTS, CEFR, Goethe, TOPIK, HSK, TRKI)."""
    active_exams = Exam.objects.filter(is_active=True)
    counts_by_family = {}
    for fam in active_exams.values_list('exam_family', flat=True):
        counts_by_family[fam] = counts_by_family.get(fam, 0) + 1

    families = []
    for fam_key, meta in sorted(EXAM_FAMILY_META.items(), key=lambda item: item[1]['order']):
        count = counts_by_family.get(fam_key, 0)
        if count > 0:
            families.append({
                'key': fam_key,
                **meta,
                'tests_count': count,
            })

    return render(request, 'exams/exams_hub.html', {
        'page_title': 'Imtihonlar',
        'families': families,
    })


def _exam_matches_skill(exam, skill_tab):
    """Imtihon tanlangan skill tabiga (all/full/listening/reading/writing/speaking) mosligini tekshiradi."""
    if skill_tab == 'all':
        return True
    skills = {s.skill for s in exam.sections.all()}
    meta_skill = (exam.meta_json or {}).get('skill')
    if skill_tab == 'full':
        return exam.exam_type == Exam.ExamType.MOCK or len(skills) >= 2
    if meta_skill:
        return meta_skill == skill_tab
    return skill_tab in skills


@login_required
def exam_library_view(request, family):
    """Bitta imtihon yo'nalishidagi barcha testlar kutubxonasi (skill tablari va qidiruv bilan)."""
    family_key = (family or '').lower()
    if family_key not in EXAM_FAMILY_META:
        raise Http404('Imtihon yo‘nalishi topilmadi.')

    meta = EXAM_FAMILY_META[family_key]
    skill_tab = (request.GET.get('skill') or 'all').lower()
    if skill_tab not in ('all', 'listening', 'reading', 'writing', 'speaking', 'full'):
        skill_tab = 'all'
    search_q = (request.GET.get('q') or '').strip()

    all_family_exams = list(
        Exam.objects.filter(exam_family=family_key, is_active=True)
        .prefetch_related(Prefetch('sections', queryset=ExamSection.objects.order_by('order_no')))
        .order_by('sort_order', 'title')
    )

    # Har bir skill tab uchun real sonlar
    tab_defs = [
        ('all', '📚', 'Barchasi'),
        ('reading', '📖', 'Reading'),
        ('listening', '🎧', 'Listening'),
        ('writing', '✍️', 'Writing'),
        ('speaking', '🎤', 'Speaking'),
        ('full', '🏅', 'Full Mock'),
    ]
    skill_tabs = []
    for tab_id, icon, label in tab_defs:
        cnt = sum(1 for ex in all_family_exams if _exam_matches_skill(ex, tab_id))
        skill_tabs.append({'id': tab_id, 'icon': icon, 'label': label, 'count': cnt})

    # Foydalanuvchining urinishlari statistikasi
    user_attempts = ExamAttempt.objects.filter(user=request.user, exam__exam_family=family_key).order_by('-submitted_at')
    attempts_by_exam = {}
    for att in user_attempts:
        if att.exam_id:
            attempts_by_exam.setdefault(att.exam_id, []).append(att)

    cover_imgs = [
        '/static/assets/practice/test-1.jpg',
        '/static/assets/practice/test-2.jpg',
        '/static/assets/practice/test-3.jpg',
        '/static/assets/practice/test-4.jpg',
    ]

    filtered_cards = []
    for idx, ex in enumerate(all_family_exams):
        if not _exam_matches_skill(ex, skill_tab):
            continue
        if search_q and search_q.lower() not in f'{ex.title} {ex.description}'.lower():
            continue
        ex_attempts = attempts_by_exam.get(ex.id, [])
        latest = ex_attempts[0] if ex_attempts else None
        q_count = Question.objects.filter(section__exam=ex).count()
        filtered_cards.append({
            'exam': ex,
            'cover_img': cover_imgs[idx % len(cover_imgs)],
            'done_count': len(ex_attempts),
            'latest': latest,
            'questions_count': q_count,
        })

    return render(request, 'exams/exam_library.html', {
        'page_title': meta['title'],
        'family_key': family_key,
        'meta': meta,
        'skill_tab': skill_tab,
        'skill_tabs': skill_tabs,
        'search_q': search_q,
        'cards': filtered_cards,
    })


@login_required
def exam_detail_view(request, exam_slug):
    """Bitta imtihon haqida sahifa."""
    exam = get_object_or_404(Exam, slug=exam_slug, is_active=True)
    last_attempt = ExamAttempt.objects.filter(user=request.user, exam=exam).order_by('-submitted_at').first()
    return render(request, 'exams/exam_detail.html', {
        'page_title': exam.title,
        'exam': exam,
        'last_attempt': last_attempt,
    })


@login_required
def exam_start_view(request, exam_slug):
    """Imtihonni boshlash: darhol tanga yechadi (chiqib ketsa ham qaytarilmaydi) va attempt yaratadi."""
    from django.db import transaction as db_transaction
    from billing.services import InsufficientCoinsError, debit_coins

    exam = get_object_or_404(Exam, slug=exam_slug, is_active=True)
    if request.method == 'POST':
        try:
            with db_transaction.atomic():
                attempt = ExamAttempt.objects.create(
                    user=request.user,
                    exam=exam,
                    exam_title_snapshot=exam.title,
                    exam_type=exam.exam_type,
                    status=ExamAttempt.Status.IN_PROGRESS,
                    started_at=timezone.now(),
                )
                if exam.coin_price and exam.coin_price > 0:
                    debit_coins(
                        user=request.user,
                        amount=exam.coin_price,
                        description=f'Imtihon boshlandi: {exam.title}',
                        idempotency_key=f'exam_attempt:{attempt.id}',
                        reference_id=str(attempt.id),
                    )
        except InsufficientCoinsError as exc:
            messages.warning(
                request,
                f"Tangalaringiz yetarli emas! «{exam.title}» uchun {exc.required} tanga kerak, "
                f"balansingizda {exc.available} tanga mavjud.",
            )
            return redirect('billing:tariffs')

        return redirect('exams:attempt', attempt_id=attempt.id)
    return render(request, 'exams/exam_start.html', {'page_title': f'Boshlash: {exam.title}', 'exam': exam})


def _get_attempt_questions(attempt):
    if not attempt.exam_id:
        return Question.objects.none()
    return Question.objects.filter(section__exam_id=attempt.exam_id).select_related('section').order_by('section__order_no', 'order_no')


def _resolve_stt_language(exam):
    """Imtihon tiliga mos STT til kodini qaytaradi."""
    lang = ((exam.language if exam else '') or '').strip().lower()
    mapping = {
        'english': 'en',
        'en': 'en',
        'uzbek': 'uz',
        'uz': 'uz',
        "o'zbek": 'uz',
        'karakalpak': 'qr',
        'qr': 'qr',
        'russian': 'ru',
        'ru': 'ru',
        'german': 'de',
        'de': 'de',
        'korean': 'ko',
        'ko': 'ko',
        'chinese': 'zh',
        'zh': 'zh',
    }
    return mapping.get(lang, 'en')


def _sync_full_mock_parent(parent_attempt):
    """4 bosqichli CEFR (75 ball) yoki IELTS (Band 0.5) Full Mock urinishining holatini hisoblaydi."""
    stages_cfg = (parent_attempt.exam.meta_json or {}).get('stages') if parent_attempt.exam else None
    if not stages_cfg:
        return [], None, False

    is_ielts = bool(parent_attempt.exam and parent_attempt.exam.exam_family == Exam.ExamFamily.IELTS)
    cefr_scorer = CEFRScorer()
    ielts_scorer = IELTSScorer()
    rjson = parent_attempt.result_json or {}
    stage_attempts_map = dict(rjson.get('stage_attempts') or {})
    child_ids = [cid for cid in stage_attempts_map.values() if cid]
    children_by_id = {
        str(a.id): a
        for a in ExamAttempt.objects.filter(id__in=child_ids, user=parent_attempt.user)
    }

    stage_rows = []
    next_stage = None
    done_pts = []
    done_bands = []
    done_pcts = []
    total_correct = 0
    total_qs = 0

    for idx, st in enumerate(stages_cfg, start=1):
        skill = st['skill']
        cid = stage_attempts_map.get(skill)
        child = children_by_id.get(str(cid)) if cid else None
        is_done = bool(child and child.status in (ExamAttempt.Status.SUBMITTED, ExamAttempt.Status.EVALUATED))
        is_in_progress = bool(child and child.status == ExamAttempt.Status.IN_PROGRESS)

        pts = None
        band = None
        level = ''
        score_display = ''
        pct = None
        if is_done:
            pct = float(child.score_pct or 0)
            done_pcts.append(pct)
            total_correct += int(child.correct_count or 0)
            total_qs += int(child.total_questions or 0)
            if is_ielts:
                band = float(child.band_score) if child.band_score is not None else ielts_scorer.pct_to_band(pct)
                done_bands.append(band)
                level = f'Band {band:.1f}'
                score_display = f'Band {band:.1f}'
            else:
                pts = int((child.result_json or {}).get('cefr_points_75') or cefr_scorer.pct_to_75_points(pct))
                done_pts.append(pts)
                level = cefr_scorer.level_from_75_points(pts)
                score_display = f'{pts} / 75'

        row = {
            'num': idx,
            'skill': skill,
            'exam_id': st['exam_id'],
            'title': st['title'],
            'meta': st['meta'],
            'icon': st.get('icon', '📝'),
            'child': child,
            'is_done': is_done,
            'is_in_progress': is_in_progress,
            'pts': pts,
            'band': band,
            'level': level,
            'score_display': score_display,
            'pct': round(pct, 1) if pct is not None else None,
        }
        stage_rows.append(row)
        if not is_done and next_stage is None:
            next_stage = row

    all_done = len(stage_rows) > 0 and all(r['is_done'] for r in stage_rows)
    if done_pcts:
        avg_pct = round(sum(done_pcts) / len(done_pcts), 2)
        parent_attempt.score_pct = avg_pct
        parent_attempt.correct_count = total_correct
        parent_attempt.total_questions = total_qs
        if is_ielts and done_bands:
            raw_avg_band = sum(done_bands) / len(done_bands)
            overall_band = round(raw_avg_band * 2) / 2
            parent_attempt.band_score = overall_band
            parent_attempt.overall_label = f'Band {overall_band:.1f}'
            parent_attempt.overall_sub = 'IELTS Academic Overall Band'
            parent_attempt.result_json = {
                **rjson,
                'is_full_mock': True,
                'stage_attempts': stage_attempts_map,
                'band_score': overall_band,
            }
        elif done_pts:
            avg_pts = round(sum(done_pts) / len(done_pts))
            overall_level = cefr_scorer.level_from_75_points(avg_pts)
            parent_attempt.overall_label = f'{overall_level} ({avg_pts}/75)'
            parent_attempt.overall_sub = cefr_scorer.sub_from_label(overall_level)
            parent_attempt.result_json = {
                **rjson,
                'is_full_mock': True,
                'stage_attempts': stage_attempts_map,
                'cefr_level': overall_level,
                'cefr_points_75': avg_pts,
            }
        if all_done:
            parent_attempt.status = ExamAttempt.Status.EVALUATED
            if not parent_attempt.submitted_at:
                parent_attempt.submitted_at = timezone.now()
            if parent_attempt.overall_label and parent_attempt.user_id:
                fam_prefix = 'IELTS ' if is_ielts else 'CEFR '
                new_label = f'{fam_prefix}{parent_attempt.overall_label}'[:50]
                if parent_attempt.user.level_label != new_label:
                    parent_attempt.user.level_label = new_label
                    parent_attempt.user.save(update_fields=['level_label'])
        parent_attempt.save()

    return stage_rows, next_stage, all_done


@login_required
def full_mock_start_stage_view(request, attempt_id, skill):
    """Full Mock ichidagi navbatdagi bosqichni (Listening -> Reading -> Writing -> Speaking) boshlaydi."""
    parent = get_object_or_404(ExamAttempt, id=attempt_id, user=request.user)
    if request.method != 'POST':
        return redirect('exams:attempt', attempt_id=parent.id)

    stages_cfg = (parent.exam.meta_json or {}).get('stages') if parent.exam else None
    if not stages_cfg:
        return redirect('exams:attempt', attempt_id=parent.id)

    stage_cfg = next((s for s in stages_cfg if s['skill'] == skill), None)
    if not stage_cfg:
        raise Http404('Bosqich topilmadi.')

    rjson = parent.result_json or {}
    stage_attempts = dict(rjson.get('stage_attempts') or {})
    existing_id = stage_attempts.get(skill)
    if existing_id:
        existing = ExamAttempt.objects.filter(id=existing_id, user=request.user).first()
        if existing and existing.status == ExamAttempt.Status.IN_PROGRESS:
            return redirect('exams:attempt', attempt_id=existing.id)
        if existing and existing.status in (ExamAttempt.Status.SUBMITTED, ExamAttempt.Status.EVALUATED):
            return redirect('exams:attempt', attempt_id=parent.id)

    stage_exam = get_object_or_404(Exam, id=stage_cfg['exam_id'], is_active=True)
    child = ExamAttempt.objects.create(
        user=request.user,
        exam=stage_exam,
        exam_title_snapshot=f"{parent.exam_title_snapshot} — {stage_cfg['title']}",
        exam_type=stage_exam.exam_type,
        skill=skill,
        status=ExamAttempt.Status.IN_PROGRESS,
        started_at=timezone.now(),
        result_json={
            'parent_full_mock_id': str(parent.id),
            'stage_skill': skill,
        },
    )
    stage_attempts[skill] = str(child.id)
    parent.result_json = {**rjson, 'is_full_mock': True, 'stage_attempts': stage_attempts}
    parent.save(update_fields=['result_json'])
    return redirect('exams:attempt', attempt_id=child.id)


@login_required
def exam_attempt_view(request, attempt_id):
    """Imtihon jarayoni: savollarni ko'rsatadi va javoblarni saqlaydi."""
    attempt = get_object_or_404(ExamAttempt, id=attempt_id, user=request.user)
    if attempt.status != ExamAttempt.Status.IN_PROGRESS:
        return redirect('exams:attempt_result', attempt_id=attempt.id)

    # 4 bosqichli CEFR Full Mock yo'l xaritasi
    if attempt.exam and (attempt.exam.meta_json or {}).get('stages'):
        stage_rows, next_stage, all_done = _sync_full_mock_parent(attempt)
        if all_done:
            return redirect('exams:attempt_result', attempt_id=attempt.id)
        return render(request, 'exams/cefr_full_mock.html', {
            'page_title': attempt.exam_title_snapshot,
            'attempt': attempt,
            'stage_rows': stage_rows,
            'next_stage': next_stage,
            'completed_count': sum(1 for r in stage_rows if r['is_done']),
        })

    questions = _get_attempt_questions(attempt)

    if request.method == 'POST':
        answers_payload = []
        # Oldingi javoblarni tozalab qayta yozamiz (faqat IN_PROGRESS holatda)
        attempt.answers.all().delete()

        for q in questions:
            field_name = f'q_{q.id}'
            selected = request.POST.get(field_name)
            payload = q.payload_json or {}
            options = payload.get('options', [])
            correct_index = payload.get('correct_index')
            max_score = float(q.points or 0)

            if q.q_type == 'gap_fill' and payload.get('accepted'):
                typed = (selected or '').strip()
                accepted_list = [str(a).strip().lower() for a in (payload.get('accepted') or []) if str(a).strip()]
                is_correct = bool(typed) and (typed.lower() in accepted_list)
                score_awarded = max_score if is_correct else 0
                AttemptAnswer.objects.create(
                    attempt=attempt,
                    question=q,
                    question_ref=str(q.id),
                    answer_json={'text': typed, 'accepted': payload.get('accepted', [])},
                    is_correct=is_correct,
                    score_awarded=score_awarded,
                    max_score=max_score,
                )
                answers_payload.append({'is_correct': is_correct, 'score_awarded': score_awarded, 'max_score': max_score})
            elif q.q_type in ['mcq', 'gap_fill']:
                selected_int = None
                if selected is not None and selected != '':
                    try:
                        selected_int = int(selected)
                    except ValueError:
                        selected_int = None
                is_correct = (selected_int == correct_index) if (selected_int is not None and correct_index is not None) else False
                score_awarded = max_score if is_correct else 0
                AttemptAnswer.objects.create(
                    attempt=attempt,
                    question=q,
                    question_ref=str(q.id),
                    answer_json={'selected_index': selected_int, 'options': options},
                    is_correct=is_correct,
                    score_awarded=score_awarded,
                    max_score=max_score,
                )
                answers_payload.append({'is_correct': is_correct, 'score_awarded': score_awarded, 'max_score': max_score})
            elif q.q_type in ['writing', 'speaking_prompt']:
                text_answer = (request.POST.get(field_name) or '').strip()
                answer = AttemptAnswer.objects.create(
                    attempt=attempt,
                    question=q,
                    question_ref=str(q.id),
                    answer_json={'text': text_answer},
                    is_correct=None,
                    score_awarded=0,
                    max_score=max_score,
                    ai_status='pending',
                )

                if q.q_type == 'writing' and text_answer:
                    scale = 'ielts' if (attempt.exam and attempt.exam.exam_family == 'ielts') else 'cefr'
                    expected_lang = (attempt.exam.language if attempt.exam and attempt.exam.language else 'english')
                    try:
                        ai = evaluate_writing(q.prompt, text_answer, scale=scale, expected_language=expected_lang)
                        answer.score_awarded = max_score * ai['score_pct'] / 100
                        answer.ai_status = 'evaluated'
                        answer.ai_feedback = ai['feedback']
                        answer.ai_raw_json = ai['raw']
                        answer.save(update_fields=['score_awarded', 'ai_status', 'ai_feedback', 'ai_raw_json'])
                        answers_payload.append({'is_correct': None, 'score_awarded': float(answer.score_awarded), 'max_score': max_score})
                    except Exception as e:
                        answer.ai_status = 'failed'
                        answer.ai_feedback = str(e)
                        answer.save(update_fields=['ai_status', 'ai_feedback'])

                # Speaking: o'zbek/qoraqalpoq uchun Muxlisa async STT, boshqa tillar (ingliz va h.k.) uchun Groq Whisper + AI tahlil
                if q.q_type == 'speaking_prompt':
                    audio = request.FILES.get(f'{field_name}_audio')
                    if audio:
                        audio_bytes = audio.read()
                        audio.seek(0)
                        answer.audio_file = audio
                        answer.save(update_fields=['audio_file'])
                        stt_lang = _resolve_stt_language(attempt.exam)
                        if stt_lang in ('uz', 'qr'):
                            try:
                                task_id, submitted = submit_audio(
                                    audio.name,
                                    audio_bytes,
                                    content_type=audio.content_type or 'audio/webm',
                                    language=stt_lang,
                                )
                                payload = answer.ai_raw_json or {}
                                payload['provider'] = 'muxlisa'
                                payload['task_id'] = task_id
                                payload['submit_response'] = submitted
                                answer.ai_raw_json = payload
                                answer.ai_status = 'processing'
                                answer.save(update_fields=['ai_raw_json', 'ai_status'])
                            except MuxlisaError as e:
                                answer.ai_status = 'failed'
                                answer.ai_feedback = str(e)
                                answer.save(update_fields=['ai_status', 'ai_feedback'])
                        else:
                            scale = 'ielts' if (attempt.exam and attempt.exam.exam_family == 'ielts') else 'cefr'
                            expected_lang = (attempt.exam.language if attempt.exam and attempt.exam.language else 'english')
                            try:
                                # language=None: Whisper nutq tilini o'zi aniqlaydi (boshqa tilni tarjima qilib yubormasligi uchun)
                                transcript, stt_raw = transcribe_audio(
                                    audio.name,
                                    audio_bytes,
                                    content_type=audio.content_type or 'audio/webm',
                                    language=None,
                                )
                                answer.answer_json = {**(answer.answer_json or {}), 'transcript': transcript}
                                if transcript:
                                    ai = evaluate_speaking_transcript(
                                        q.prompt,
                                        transcript,
                                        scale=scale,
                                        expected_language=expected_lang,
                                    )
                                    answer.score_awarded = max_score * ai['score_pct'] / 100
                                    answer.ai_status = 'evaluated'
                                    answer.ai_feedback = ai['feedback']
                                    answer.ai_raw_json = {
                                        **ai['raw'],
                                        'provider': 'groq_whisper',
                                        'transcript': transcript,
                                        'stt_raw': stt_raw,
                                    }
                                    answer.save(update_fields=['answer_json', 'score_awarded', 'ai_status', 'ai_feedback', 'ai_raw_json'])
                                    answers_payload.append({'is_correct': None, 'score_awarded': float(answer.score_awarded), 'max_score': max_score})
                                else:
                                    answer.ai_status = 'failed'
                                    answer.ai_feedback = 'Audiodan nutq aniqlanmadi. Iltimos, aniqroq yozib qayta urinib ko‘ring.'
                                    answer.ai_raw_json = {'provider': 'groq_whisper', 'stt_raw': stt_raw}
                                    answer.save(update_fields=['answer_json', 'ai_status', 'ai_feedback', 'ai_raw_json'])
                            except (GroqError, Exception) as e:
                                answer.ai_status = 'failed'
                                answer.ai_feedback = str(e)
                                answer.save(update_fields=['ai_status', 'ai_feedback'])

        evaluate_attempt(attempt, answers_payload=answers_payload)

        # Agar bu Full Mock ichidagi bosqich bo'lsa, asosiy Full Mock holatini yangilab yo'naltiramiz
        parent_id = (attempt.result_json or {}).get('parent_full_mock_id')
        if parent_id:
            parent = ExamAttempt.objects.filter(id=parent_id, user=request.user).first()
            if parent:
                _, _, all_done = _sync_full_mock_parent(parent)
                if all_done:
                    return redirect('exams:attempt_result', attempt_id=parent.id)
                return redirect('exams:attempt', attempt_id=parent.id)

        return redirect('exams:attempt_result', attempt_id=attempt.id)

    questions_list = list(questions)
    is_speaking_only = bool(questions_list) and all(q.q_type == Question.QuestionType.SPEAKING_PROMPT for q in questions_list)
    if is_speaking_only:
        is_ielts = bool(attempt.exam and attempt.exam.exam_family == Exam.ExamFamily.IELTS)
        part_labels = {1: '1', 2: '2', 3: '3'} if is_ielts else {1: '1.1', 2: '1.2', 3: '2', 4: '3'}
        counts_by_section = {}
        for q in questions_list:
            counts_by_section[q.section_id] = counts_by_section.get(q.section_id, 0) + 1

        seen_in_section = {}
        speaking_steps = []
        for q in questions_list:
            sec = q.section
            cfg = sec.config_json or {}
            payload = q.payload_json or {}
            seen_in_section[sec.id] = seen_in_section.get(sec.id, 0) + 1
            q_num = seen_in_section[sec.id]
            q_total = counts_by_section[sec.id]
            part_code = part_labels.get(sec.order_no, str(sec.order_no))
            speaking_steps.append({
                'questionId': str(q.id),
                'part': part_code,
                'eyebrow': f'PART {part_code}' + (f' • SAVOL {q_num}/{q_total}' if q_total > 1 else ''),
                'qNum': q_num,
                'qTotal': q_total,
                'prompt': q.prompt,
                'ttsText': cfg.get('debate_topic') or cfg.get('cue_card_topic') or q.prompt,
                'prepSec': int(payload.get('prep_sec') or cfg.get('prep_sec') or 5),
                'speakSec': int(payload.get('speak_sec') or cfg.get('speak_sec') or 30),
                'photos': cfg.get('photos') or [],
                'bullets': cfg.get('bullets') or [],
                'cueCardTopic': cfg.get('cue_card_topic') or '',
                'debateTopic': cfg.get('debate_topic') or '',
                'forPoints': cfg.get('for_points') or [],
                'againstPoints': cfg.get('against_points') or [],
            })

        return render(request, 'exams/cefr_speaking_attempt.html', {
            'page_title': attempt.exam_title_snapshot,
            'attempt': attempt,
            'questions': questions_list,
            'speaking_steps': speaking_steps,
        })

    return render(request, 'exams/exam_attempt.html', {
        'page_title': 'Imtihon',
        'attempt': attempt,
        'questions': questions_list,
    })


@login_required
def exam_result_view(request, attempt_id):
    """Imtihon natijasi sahifasi (Reading split-screen dalilli tahlil, Full Mock sertifikat yoki umumiy natija)."""
    attempt = get_object_or_404(ExamAttempt, id=attempt_id, user=request.user)
    is_full_mock = bool(attempt.exam and (attempt.exam.meta_json or {}).get('stages'))
    if is_full_mock:
        stage_rows, _, _ = _sync_full_mock_parent(attempt)
        return render(request, 'exams/exam_result.html', {
            'page_title': 'Natija',
            'attempt': attempt,
            'answers': attempt.answers.select_related('question').all(),
            'is_full_mock': True,
            'stage_rows': stage_rows,
        })

    # Agar bu Reading imtihoni bo'lsa -> 2 oynali yashil dalil highlight qilingan tahlil muhitini ochamiz
    if attempt.exam:
        sec_skills = list(attempt.exam.sections.values_list('skill', flat=True))
        is_reading_only = bool(sec_skills) and all(sk == ExamSection.Skill.READING for sk in sec_skills)
        has_reading_material = any(
            bool((cfg or {}).get('passage') or (cfg or {}).get('info_texts') or (cfg or {}).get('headings'))
            for cfg in attempt.exam.sections.values_list('config_json', flat=True)
        )
        if is_reading_only and has_reading_material:
            reading_parts, evidence_map = build_reading_review_parts(attempt)
            return render(request, 'exams/reading_result.html', {
                'page_title': f'Tahlil: {attempt.exam_title_snapshot}',
                'attempt': attempt,
                'reading_parts': reading_parts,
                'evidence_map': evidence_map,
            })

        # Agar bu Listening imtihoni bo'lsa -> 2 oynali Audio + Tapescript dalilli tahlil muhitini ochamiz
        is_listening_only = bool(sec_skills) and all(sk == ExamSection.Skill.LISTENING for sk in sec_skills)
        if is_listening_only:
            listening_parts, evidence_map = build_listening_review_parts(attempt)
            part_scripts_map = {str(p['part_idx']): p['raw_script'] for p in listening_parts}
            return render(request, 'exams/listening_result.html', {
                'page_title': f'Listening tahlili: {attempt.exam_title_snapshot}',
                'attempt': attempt,
                'listening_parts': listening_parts,
                'evidence_map': evidence_map,
                'part_scripts_map': part_scripts_map,
            })

        # Agar bu Writing imtihoni bo'lsa -> 2 oynali Writing Tahlil Studiyasini ochamiz
        is_writing_only = bool(sec_skills) and all(sk == ExamSection.Skill.WRITING for sk in sec_skills)
        if is_writing_only:
            writing_tasks = build_writing_review_tasks(attempt)
            return render(request, 'exams/writing_result.html', {
                'page_title': f'Writing tahlili: {attempt.exam_title_snapshot}',
                'attempt': attempt,
                'writing_tasks': writing_tasks,
            })

    answers = attempt.answers.select_related('question').all()
    return render(request, 'exams/exam_result.html', {
        'page_title': 'Natija',
        'attempt': attempt,
        'answers': answers,
        'is_full_mock': False,
        'stage_rows': [],
    })


@login_required
def my_results_view(request):
    """Foydalanuvchining barcha natijalari (oila va ko'nikma filtrlari + progress grafigi)."""
    family_filter = (request.GET.get('family') or 'all').lower()
    skill_filter = (request.GET.get('skill') or 'all').lower()

    qs = ExamAttempt.objects.filter(user=request.user).select_related('exam').order_by('-submitted_at', '-created_at')
    if family_filter != 'all':
        qs = qs.filter(exam__exam_family=family_filter)

    all_matching = list(qs)
    if skill_filter != 'all':
        attempts = [a for a in all_matching if _infer_attempt_skill(a) == skill_filter]
    else:
        attempts = all_matching

    scored = [a for a in attempts if a.score_pct is not None]
    avg_score = round(sum(float(a.score_pct) for a in scored) / len(scored)) if scored else 0
    best_score = round(max(float(a.score_pct) for a in scored)) if scored else 0

    return render(request, 'exams/results.html', {
        'page_title': 'Natijalarim',
        'attempts': attempts,
        'family_filter': family_filter,
        'skill_filter': skill_filter,
        'total_count': len(attempts),
        'avg_score': avg_score,
        'best_score': best_score,
    })


@login_required
def retry_ai_evaluation_view(request, attempt_id, answer_id):
    """AI baholashi xatoga uchragan Writing/Speaking javobini qayta tekshirish."""
    if request.method != 'POST':
        return redirect('exams:attempt_result', attempt_id=attempt_id)

    attempt = get_object_or_404(ExamAttempt, id=attempt_id, user=request.user)
    answer = get_object_or_404(AttemptAnswer, id=answer_id, attempt=attempt)
    q = answer.question
    if not q:
        return redirect('exams:attempt_result', attempt_id=attempt.id)

    scale = 'ielts' if (attempt.exam and attempt.exam.exam_family == 'ielts') else 'cefr'
    expected_lang = (attempt.exam.language if attempt.exam and attempt.exam.language else 'english')
    max_score = float(answer.max_score or q.points or 100)

    try:
        if q.q_type == Question.QuestionType.WRITING:
            text_answer = str((answer.answer_json or {}).get('text') or '').strip()
            if not text_answer:
                messages.warning(request, 'Qayta tekshirish uchun yozilgan matn topilmadi.')
                return redirect('exams:attempt_result', attempt_id=attempt.id)
            ai = evaluate_writing(q.prompt, text_answer, scale=scale, expected_language=expected_lang)
        elif q.q_type == Question.QuestionType.SPEAKING_PROMPT:
            transcript = str((answer.answer_json or {}).get('transcript') or '').strip()
            if not transcript:
                messages.warning(request, 'Qayta tekshirish uchun transkript topilmadi.')
                return redirect('exams:attempt_result', attempt_id=attempt.id)
            ai = evaluate_speaking_transcript(q.prompt, transcript, scale=scale, expected_language=expected_lang)
        else:
            return redirect('exams:attempt_result', attempt_id=attempt.id)

        answer.score_awarded = max_score * ai['score_pct'] / 100
        answer.ai_status = 'evaluated'
        answer.ai_feedback = ai['feedback']
        answer.ai_raw_json = {**(answer.ai_raw_json or {}), **ai['raw']}
        answer.save(update_fields=['score_awarded', 'ai_status', 'ai_feedback', 'ai_raw_json'])

        # Urinishning umumiy ballini qayta hisoblaymiz
        payload = [
            {
                'is_correct': a.is_correct,
                'score_awarded': float(a.score_awarded or 0),
                'max_score': float(a.max_score or 0),
            }
            for a in attempt.answers.all()
        ]
        evaluate_attempt(attempt, answers_payload=payload)
        messages.success(request, 'AI qayta tekshiruvi muvaffaqiyatli yakunlandi!')
    except Exception as exc:
        answer.ai_status = 'failed'
        answer.ai_feedback = str(exc)
        answer.save(update_fields=['ai_status', 'ai_feedback'])
        messages.error(request, f'AI xizmati vaqtincha band: {exc}')

    return redirect('exams:attempt_result', attempt_id=attempt.id)
