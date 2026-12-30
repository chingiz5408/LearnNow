from datetime import timedelta
from functools import wraps

from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.core.files.storage import default_storage
from django.db.models import Avg, Count, Q
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from exams.models import Exam, ExamAttempt, ExamSection, Question

User = get_user_model()


def is_panel_admin(user) -> bool:
    return bool(
        user
        and getattr(user, 'is_authenticated', False)
        and (user.is_superuser or user.is_staff or getattr(user, 'role', '') == 'admin')
    )


def is_panel_staff(user) -> bool:
    """Admin yoki O'qituvchi (teacher) Test Studio ga kira oladi."""
    return bool(
        is_panel_admin(user)
        or (
            user
            and getattr(user, 'is_authenticated', False)
            and getattr(user, 'role', '') == 'teacher'
        )
    )


def staff_panel_required(view_fn):
    @wraps(view_fn)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect(f'/panel/login/?next={request.path}')
        if not is_panel_staff(request.user):
            return HttpResponseForbidden("Test Studio faqat Admin va O'qituvchilar uchun.")
        return view_fn(request, *args, **kwargs)

    return wrapper


def _base_ctx(request, nav_active: str, page_title: str, **extra):
    return {
        'nav_active': nav_active,
        'page_title': page_title,
        'is_admin': is_panel_admin(request.user),
        'is_teacher': getattr(request.user, 'role', '') == 'teacher' and not is_panel_admin(request.user),
        **extra,
    }


def validate_exam_qa(exam: Exam) -> dict:
    """
    Bitta imtihonning texnik sifatini (QA) tekshiradi:
    - Bo'limlar va savollar mavjudligi
    - Reading matni / Listening audiosi borligi
    - MCQ / Gap Fill savollarida to'g'ri javob berilganligi
    """
    issues = []
    warnings = []
    sections = list(exam.sections.all().order_by('order_no'))
    is_full_mock = bool((exam.meta_json or {}).get('stages'))

    if is_full_mock:
        stages = (exam.meta_json or {}).get('stages') or []
        if len(stages) < 4:
            issues.append(f'Full Mock da 4 ta bosqich bo‘lishi kerak (hozir: {len(stages)} ta).')
        else:
            for st in stages:
                if not Exam.objects.filter(id=st.get('exam_id')).exists():
                    issues.append(f"«{st.get('title', st.get('skill'))}» bosqichiga biriktirilgan test bazada topilmadi.")
        return {
            'exam': exam,
            'sections_count': len(stages),
            'questions_count': sum(
                Question.objects.filter(section__exam_id=st.get('exam_id')).count() for st in stages
            ),
            'issues': issues,
            'warnings': warnings,
            'is_ready': len(issues) == 0,
        }

    total_q = 0
    if not sections:
        issues.append("Birorta ham bo'lim (Part) qo'shilmagan.")
    for sec in sections:
        qs = list(sec.questions.all().order_by('order_no'))
        total_q += len(qs)
        cfg = sec.config_json or {}
        if not qs:
            issues.append(f'Part {sec.order_no} («{sec.title}»): savollar kiritilmagan.')
        if sec.skill == ExamSection.Skill.READING and not (
            cfg.get('passage') or cfg.get('text') or cfg.get('paragraphs') or cfg.get('texts') or cfg.get('info_texts') or cfg.get('headings')
        ):
            warnings.append(f'Part {sec.order_no}: Reading matni (passage) ko‘rsatilmagan.')
        if sec.skill == ExamSection.Skill.LISTENING and not (
            cfg.get('audio_url') or cfg.get('audio') or cfg.get('audio_script') or cfg.get('transcript') or cfg.get('tapescript')
        ):
            warnings.append(f'Part {sec.order_no}: Audio manzili yoki skript (audio_url / audio_script) ko‘rsatilmagan.')

        for q in qs:
            p = q.payload_json or {}
            if q.q_type == Question.QuestionType.MCQ:
                if not p.get('options') or len(p.get('options') or []) < 2:
                    issues.append(f'Part {sec.order_no}, Q{q.order_no}: variantlar (options) yetarli emas.')
                if not (p.get('answer') or p.get('correct') or p.get('correct_index') is not None):
                    issues.append(f'Part {sec.order_no}, Q{q.order_no}: to‘g‘ri javob belgilanmagan.')
            elif q.q_type == Question.QuestionType.GAP_FILL:
                if not (p.get('accepted') or p.get('answer') or p.get('answers') or p.get('correct') or p.get('correct_index') is not None):
                    issues.append(f'Part {sec.order_no}, Q{q.order_no}: to‘g‘ri javob kiritilmagan.')

    return {
        'exam': exam,
        'sections_count': len(sections),
        'questions_count': total_q,
        'issues': issues,
        'warnings': warnings,
        'is_ready': len(issues) == 0,
    }


# ==========================================================================
# ALOHIDA TEST STUDIO KIRISH SAHIFASI (/panel/login/)
# ==========================================================================

def panel_login_view(request):
    if request.user.is_authenticated and is_panel_staff(request.user):
        return redirect('admin_panel:dashboard')

    error = ''
    username_val = ''
    if request.method == 'POST':
        username_val = (request.POST.get('username') or '').strip()
        password = request.POST.get('password') or ''
        user = authenticate(request, username=username_val, password=password)
        if user is None:
            error = 'Login yoki parol noto‘g‘ri.'
        elif not is_panel_staff(user):
            error = 'Sizda Test Studio ga kirish huquqi yo‘q (faqat Admin va O‘qituvchilar).'
        else:
            login(request, user)
            next_url = request.POST.get('next') or request.GET.get('next') or ''
            if next_url.startswith('/panel/'):
                return redirect(next_url)
            return redirect('admin_panel:dashboard')

    return render(request, 'admin_panel/login.html', {
        'error': error,
        'username_val': username_val,
        'next': request.GET.get('next') or request.POST.get('next') or '',
    })


@require_POST
def panel_logout_view(request):
    logout(request)
    return redirect('admin_panel:login')


# ==========================================================================
# 1. TEST STUDIO DASHBOARD
# ==========================================================================

@staff_panel_required
def panel_dashboard_view(request):
    exams = list(Exam.objects.prefetch_related('sections__questions').order_by('-updated_at'))
    active_exams = sum(1 for e in exams if e.is_active)
    draft_exams = len(exams) - active_exams
    total_questions = Question.objects.count()

    qa_results = [validate_exam_qa(e) for e in exams]
    ready_exams = sum(1 for r in qa_results if r['is_ready'])
    issues_exams = [r for r in qa_results if not r['is_ready'] or r['warnings']][:5]

    attempts_total = ExamAttempt.objects.count()
    avg_score = ExamAttempt.objects.filter(score_pct__isnull=False).aggregate(a=Avg('score_pct'))['a']

    today = timezone.localdate()
    daily_bars = []
    max_day_cnt = 1
    for offset in range(6, -1, -1):
        day = today - timedelta(days=offset)
        cnt = ExamAttempt.objects.filter(created_at__date=day).count()
        if cnt > max_day_cnt:
            max_day_cnt = cnt
        daily_bars.append({
            'label': day.strftime('%d.%m'),
            'is_today': offset == 0,
            'attempts': cnt,
        })
    for b in daily_bars:
        b['height_pct'] = max(8, int((b['attempts'] / max_day_cnt) * 100)) if b['attempts'] else 6

    recent_attempts = list(ExamAttempt.objects.select_related('user').order_by('-created_at')[:6])

    return render(request, 'admin_panel/dashboard.html', _base_ctx(
        request,
        'dashboard',
        'Test Studio',
        total_exams=len(exams),
        active_exams=active_exams,
        draft_exams=draft_exams,
        total_questions=f'{total_questions:,}'.replace(',', ' '),
        ready_exams=ready_exams,
        issues_count=len(exams) - ready_exams,
        issues_exams=issues_exams,
        attempts_total=attempts_total,
        avg_score=round(float(avg_score), 1) if avg_score is not None else 0,
        daily_bars=daily_bars,
        recent_attempts=recent_attempts,
    ))


# ==========================================================================
# 2. VIZUAL TEST BUILDER + SINAB KO'RISH (FREE TEST DRIVE)
# ==========================================================================

def _default_price_for_skill(exam_type: str, skill: str) -> int:
    s = (skill or '').lower()
    if exam_type == Exam.ExamType.MOCK or s == 'full':
        return 100
    if s in ('writing', 'speaking'):
        return 40
    return 20


@staff_panel_required
def panel_exams_view(request):
    family = (request.GET.get('family') or 'all').strip().lower()
    state = (request.GET.get('state') or 'all').strip().lower()
    q = (request.GET.get('q') or '').strip()

    qs = (
        Exam.objects.annotate(
            sections_cnt=Count('sections', distinct=True),
            questions_cnt=Count('sections__questions', distinct=True),
            attempts_cnt=Count('attempts', distinct=True),
        )
        .order_by('exam_family', 'sort_order', 'title')
    )
    if family != 'all':
        qs = qs.filter(exam_family=family)
    if state == 'active':
        qs = qs.filter(is_active=True)
    elif state == 'draft':
        qs = qs.filter(is_active=False)
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(slug__icontains=q))

    return render(request, 'admin_panel/exams.html', _base_ctx(
        request, 'exams', 'Testlar va Builder',
        exams=list(qs), family=family, state=state, q=q,
    ))


@staff_panel_required
def panel_exam_create_view(request):
    """Yangi imtihon yaratish (qoralama yoki faol)."""
    if request.method == 'POST':
        title = (request.POST.get('title') or '').strip()
        raw_slug = (request.POST.get('slug') or '').strip()
        exam_family = (request.POST.get('exam_family') or Exam.ExamFamily.CEFR).strip().lower()
        exam_type = (request.POST.get('exam_type') or Exam.ExamType.SECTION).strip().lower()
        skill = (request.POST.get('skill') or 'reading').strip().lower()
        language = (request.POST.get('language') or 'english').strip()
        level_code = (request.POST.get('level_code') or '').strip()
        description = (request.POST.get('description') or '').strip()

        try:
            duration = int(request.POST.get('duration_minutes') or 60)
        except ValueError:
            duration = 60

        if not title:
            messages.error(request, 'Imtihon nomini kiriting.')
            return redirect('admin_panel:exam_create')

        base_slug = slugify(raw_slug or title)[:70] or 'exam'
        slug = base_slug
        n = 1
        while Exam.objects.filter(Q(slug=slug) | Q(id=slug)).exists():
            slug = f'{base_slug[:64]}-{n}'
            n += 1

        exam = Exam.objects.create(
            id=slug,
            slug=slug,
            title=title[:200],
            exam_family=exam_family,
            exam_type=exam_type,
            language=language[:20],
            level_code=level_code[:20],
            duration_minutes=duration,
            coin_price=_default_price_for_skill(exam_type, skill),
            description=description,
            created_by=request.user,
            meta_json={'skill': skill} if skill else {},
            is_active=False,
        )
        messages.success(
            request,
            f'«{exam.title}» qoralama sifatida yaratildi! Bo‘lim va savollarni qo‘shib sinab ko‘rgach, «Tasdiqlash va ochish» tugmasi orqali o‘quvchilarga oching.',
        )
        return redirect('admin_panel:exam_builder', exam_slug=exam.slug)

    return render(request, 'admin_panel/exam_create.html', _base_ctx(
        request, 'exams', 'Yangi test yaratish',
        families=Exam.ExamFamily.choices,
        exam_types=Exam.ExamType.choices,
    ))


@staff_panel_required
def panel_exam_builder_view(request, exam_slug):
    """Vizual Test Builder + QA holati + bepul Sinab ko'rish tugmasi."""
    exam = get_object_or_404(
        Exam.objects.prefetch_related('sections__questions'),
        slug=exam_slug,
    )
    qa = validate_exam_qa(exam)
    sections = []
    total_q = 0
    for sec in exam.sections.all().order_by('order_no'):
        qs = list(sec.questions.all().order_by('order_no'))
        total_q += len(qs)
        cfg = sec.config_json or {}
        sections.append({
            'obj': sec,
            'questions': qs,
            'passage': cfg.get('passage') or cfg.get('text') or '',
            'audio_url': cfg.get('audio_url') or '',
            'next_q_no': (qs[-1].order_no + 1) if qs else 1,
        })

    next_sec_no = (sections[-1]['obj'].order_no + 1) if sections else 1
    default_skill = (exam.meta_json or {}).get('skill') or 'reading'

    return render(request, 'admin_panel/exam_builder.html', _base_ctx(
        request, 'exams', f'Builder: {exam.title}',
        exam=exam,
        qa=qa,
        sections=sections,
        total_questions=total_q,
        next_sec_no=next_sec_no,
        default_skill=default_skill,
        skills=ExamSection.Skill.choices,
        q_types=Question.QuestionType.choices,
    ))


@staff_panel_required
@require_POST
def panel_exam_try_view(request, exam_slug):
    """
    Test Studio sinov rejimi: tanga yechmasdan va hatto qoralama (nofaol) testni ham
    haqiqiy imtihon muhitida sinab ko'rish imkonini beradi!
    """
    exam = get_object_or_404(Exam, slug=exam_slug)
    attempt = ExamAttempt.objects.create(
        user=request.user,
        exam=exam,
        exam_title_snapshot=f'[Sinov] {exam.title}',
        exam_type=exam.exam_type,
        status=ExamAttempt.Status.IN_PROGRESS,
        started_at=timezone.now(),
        result_json={'studio_preview': True},
    )
    messages.info(request, f'«{exam.title}» bepul sinov rejimida ochildi (tanga yechilmadi).')
    return redirect('exams:attempt', attempt_id=attempt.id)


@staff_panel_required
@require_POST
def panel_exam_update_view(request, exam_slug):
    """Imtihonni tasdiqlash/yopish (QA tekshiruvi bilan) yoki kontent sozlamalarini saqlash."""
    exam = get_object_or_404(Exam.objects.prefetch_related('sections__questions'), slug=exam_slug)
    action = request.POST.get('action', 'meta')

    if action in ('toggle', 'approve', 'unpublish'):
        want_active = (not exam.is_active) if action == 'toggle' else (action == 'approve')
        if want_active:
            qa = validate_exam_qa(exam)
            if not qa['is_ready']:
                messages.error(
                    request,
                    f"«{exam.title}» ni o'quvchilarga ochib bo'lmaydi — avval QA xatolarini tuzating: {qa['issues'][0]}",
                )
                next_url = request.POST.get('next') or ''
                return redirect(next_url if next_url.startswith('/panel/') else 'admin_panel:exam_builder', exam_slug=exam.slug) if not next_url.startswith('/panel/') else redirect(next_url)

            meta = dict(exam.meta_json or {})
            meta['approved_by'] = request.user.full_name or request.user.username
            meta['approved_at'] = timezone.now().strftime('%Y-%m-%d %H:%M')
            exam.meta_json = meta
            exam.is_active = True
            exam.save(update_fields=['is_active', 'meta_json', 'updated_at'])
            messages.success(request, f'✅ «{exam.title}» tasdiqlandi va o‘quvchilar uchun ochildi!')
        else:
            exam.is_active = False
            exam.save(update_fields=['is_active', 'updated_at'])
            messages.warning(request, f'⏸ «{exam.title}» yopildi (o‘quvchilarga ko‘rinmaydi).')
    else:
        exam.title = (request.POST.get('title') or exam.title).strip()[:200]
        exam.description = (request.POST.get('description') or '').strip()
        exam.level_code = (request.POST.get('level_code') or '').strip()[:20]
        try:
            exam.duration_minutes = int(request.POST.get('duration_minutes') or exam.duration_minutes or 60)
        except ValueError:
            pass
        exam.save(update_fields=['title', 'description', 'level_code', 'duration_minutes', 'updated_at'])
        messages.success(request, 'Imtihon sozlamalari saqlandi.')

    next_url = request.POST.get('next') or ''
    if next_url.startswith('/panel/'):
        return redirect(next_url)
    return redirect('admin_panel:exams')


@staff_panel_required
@require_POST
def panel_exam_delete_view(request, exam_slug):
    exam = get_object_or_404(Exam, slug=exam_slug)
    title = exam.title
    exam.delete()
    messages.warning(request, f'«{title}» o‘chirildi.')
    return redirect('admin_panel:exams')


@staff_panel_required
@require_POST
def panel_section_add_view(request, exam_slug):
    exam = get_object_or_404(Exam, slug=exam_slug)
    section_id = (request.POST.get('section_id') or '').strip()
    title = (request.POST.get('title') or '').strip()
    skill = (request.POST.get('skill') or 'reading').strip().lower()
    instructions = (request.POST.get('instructions') or '').strip()
    passage = (request.POST.get('passage') or '').strip()
    audio_url = (request.POST.get('audio_url') or '').strip()

    audio_file = request.FILES.get('audio_file')
    if audio_file:
        ext = audio_file.name.rsplit('.', 1)[-1].lower() if '.' in audio_file.name else 'mp3'
        safe_name = f'listening/{exam.slug}_{timezone.now().strftime("%Y%m%d%H%M%S")}_{slugify(audio_file.name.rsplit(".", 1)[0])[:40]}.{ext}'
        saved_path = default_storage.save(safe_name, audio_file)
        audio_url = default_storage.url(saved_path)

    try:
        order_no = int(request.POST.get('order_no') or (exam.sections.count() + 1))
    except ValueError:
        order_no = exam.sections.count() + 1

    try:
        duration = int(request.POST.get('duration_minutes') or 0) or None
    except ValueError:
        duration = None

    if section_id:
        sec = get_object_or_404(ExamSection, id=section_id, exam=exam)
        cfg = dict(sec.config_json or {})
        if passage:
            cfg['passage'] = passage
        else:
            cfg.pop('passage', None)
        if audio_url:
            cfg['audio_url'] = audio_url
        else:
            cfg.pop('audio_url', None)
        sec.skill = skill
        sec.title = (title or sec.title)[:200]
        sec.duration_minutes = duration
        sec.instructions = instructions
        sec.config_json = cfg
        sec.save()
        messages.success(request, f'Part {sec.order_no} yangilandi.')
        return redirect('admin_panel:exam_builder', exam_slug=exam.slug)

    cfg = {}
    if passage:
        cfg['passage'] = passage
    if audio_url:
        cfg['audio_url'] = audio_url

    ExamSection.objects.update_or_create(
        exam=exam,
        order_no=order_no,
        defaults={
            'skill': skill,
            'title': (title or f'Part {order_no}')[:200],
            'duration_minutes': duration,
            'instructions': instructions,
            'config_json': cfg,
        },
    )
    messages.success(request, f'Bo‘lim #{order_no} saqlandi.')
    return redirect('admin_panel:exam_builder', exam_slug=exam.slug)


@staff_panel_required
@require_POST
def panel_section_delete_view(request, section_id):
    sec = get_object_or_404(ExamSection.objects.select_related('exam'), id=section_id)
    slug = sec.exam.slug
    sec.delete()
    messages.warning(request, 'Bo‘lim va uning savollari o‘chirildi.')
    return redirect('admin_panel:exam_builder', exam_slug=slug)


@staff_panel_required
@require_POST
def panel_question_add_view(request, section_id):
    sec = get_object_or_404(ExamSection.objects.select_related('exam'), id=section_id)
    q_type = (request.POST.get('q_type') or Question.QuestionType.MCQ).strip().lower()
    prompt = (request.POST.get('prompt') or '').strip()
    evidence = (request.POST.get('evidence') or '').strip()

    if not prompt:
        messages.error(request, 'Savol matnini kiriting.')
        return redirect('admin_panel:exam_builder', exam_slug=sec.exam.slug)

    try:
        order_no = int(request.POST.get('order_no') or (sec.questions.count() + 1))
    except ValueError:
        order_no = sec.questions.count() + 1

    try:
        points = float(request.POST.get('points') or 1)
    except ValueError:
        points = 1

    payload = {}
    if q_type == Question.QuestionType.MCQ:
        opts = []
        for letter in ('A', 'B', 'C', 'D'):
            val = (request.POST.get(f'opt_{letter.lower()}') or '').strip()
            if val:
                opts.append(f'{letter}) {val}' if not val.startswith(f'{letter})') else val)
        answer = (request.POST.get('mcq_answer') or 'A').strip().upper()
        payload = {'options': opts, 'answer': answer}
    elif q_type == Question.QuestionType.GAP_FILL:
        raw_ans = (request.POST.get('gap_answers') or '').strip()
        accepted = [a.strip() for a in raw_ans.split(',') if a.strip()]
        payload = {'answers': accepted, 'answer': accepted[0] if accepted else ''}
    elif q_type == Question.QuestionType.WRITING:
        try:
            min_words = int(request.POST.get('min_words') or 150)
        except ValueError:
            min_words = 150
        payload = {
            'min_words': min_words,
            'task_label': (request.POST.get('task_label') or 'Writing Task').strip(),
        }
    elif q_type == Question.QuestionType.SPEAKING_PROMPT:
        try:
            prep_sec = int(request.POST.get('prep_seconds') or 30)
            speak_sec = int(request.POST.get('speak_seconds') or 60)
        except ValueError:
            prep_sec, speak_sec = 30, 60
        payload = {'prep_seconds': prep_sec, 'speak_seconds': speak_sec}

    if evidence:
        payload['evidence'] = evidence

    Question.objects.update_or_create(
        section=sec,
        order_no=order_no,
        defaults={
            'q_type': q_type,
            'prompt': prompt,
            'payload_json': payload,
            'points': points,
        },
    )
    messages.success(request, f'Savol #{order_no} qo‘shildi.')
    return redirect('admin_panel:exam_builder', exam_slug=sec.exam.slug)


@staff_panel_required
@require_POST
def panel_question_delete_view(request, question_id):
    q = get_object_or_404(Question.objects.select_related('section__exam'), id=question_id)
    slug = q.section.exam.slug
    q.delete()
    messages.warning(request, 'Savol o‘chirildi.')
    return redirect('admin_panel:exam_builder', exam_slug=slug)


# ==========================================================================
# 3. SIFAT TEKSHIRUVI (QA VALIDATOR)
# ==========================================================================

@staff_panel_required
def panel_qa_view(request):
    """Barcha testlarni avtomatik tekshirib, kamchiliklarni ko'rsatadi."""
    only_issues = request.GET.get('only') == 'issues'
    exams = list(Exam.objects.prefetch_related('sections__questions').order_by('exam_family', 'sort_order', 'title'))
    rows = [validate_exam_qa(e) for e in exams]
    ready_cnt = sum(1 for r in rows if r['is_ready'])
    issues_cnt = len(rows) - ready_cnt
    if only_issues:
        rows = [r for r in rows if not r['is_ready'] or r['warnings']]

    return render(request, 'admin_panel/qa.html', _base_ctx(
        request, 'qa', 'Testlar sifat tekshiruvi (QA)',
        rows=rows,
        ready_cnt=ready_cnt,
        issues_cnt=issues_cnt,
        only_issues=only_issues,
    ))


# ==========================================================================
# 4. NATIJALAR VA TEKSHIRUV
# ==========================================================================

@staff_panel_required
def panel_attempts_view(request):
    status_filter = (request.GET.get('status') or 'all').strip().lower()
    q = (request.GET.get('q') or '').strip()

    qs = ExamAttempt.objects.select_related('user', 'exam').order_by('-created_at')
    if status_filter != 'all':
        qs = qs.filter(status=status_filter)
    if q:
        qs = qs.filter(
            Q(exam_title_snapshot__icontains=q)
            | Q(user__full_name__icontains=q)
            | Q(user__username__icontains=q)
        )

    return render(request, 'admin_panel/attempts.html', _base_ctx(
        request, 'attempts', 'Natijalar va tekshiruv',
        attempts=list(qs[:80]),
        status_filter=status_filter,
        q=q,
    ))


@staff_panel_required
def panel_attempt_detail_view(request, attempt_id):
    attempt = get_object_or_404(
        ExamAttempt.objects.select_related('user', 'exam').prefetch_related('answers__question__section'),
        id=attempt_id,
    )
    answers = list(attempt.answers.all().order_by('question__section__order_no', 'question__order_no'))
    return render(request, 'admin_panel/attempt_detail.html', _base_ctx(
        request, 'attempts', f'Natija: {attempt.user.full_name or attempt.user.username}',
        attempt=attempt,
        answers=answers,
    ))


# ==========================================================================
# 5. MAQOLALAR VA MA'RUZALAR STUDIO (/panel/articles/)
# ==========================================================================

@staff_panel_required
def panel_articles_view(request):
    from articles.models import Article

    lang = (request.GET.get('lang') or 'all').strip().lower()
    state = (request.GET.get('state') or 'all').strip().lower()
    q = (request.GET.get('q') or '').strip()

    qs = Article.objects.annotate(unlocks_cnt=Count('unlocks', distinct=True)).order_by('-created_at')
    if lang != 'all':
        qs = qs.filter(language=lang)
    if state == 'active':
        qs = qs.filter(is_active=True)
    elif state == 'draft':
        qs = qs.filter(is_active=False)
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(subtitle__icontains=q) | Q(slug__icontains=q))

    return render(request, 'admin_panel/articles.html', _base_ctx(
        request, 'articles', "Maqolalar va Ma'ruzalar",
        articles=list(qs),
        lang_choices=Article.Language.choices,
        lang=lang,
        state=state,
        q=q,
    ))


@staff_panel_required
def panel_article_edit_view(request, article_id=None):
    from articles.models import Article

    article = get_object_or_404(Article, id=article_id) if article_id else None

    if request.method == 'POST':
        title = (request.POST.get('title') or '').strip()
        subtitle = (request.POST.get('subtitle') or '').strip()
        language = (request.POST.get('language') or Article.Language.ENGLISH).strip().lower()
        topic = (request.POST.get('topic') or Article.Topic.EDUCATION).strip().lower()
        kind = (request.POST.get('kind') or Article.Kind.ARTICLE).strip().lower()
        level_code = (request.POST.get('level_code') or 'B1').strip()[:16]
        body = (request.POST.get('body') or '').strip()
        cover_image_url = (request.POST.get('cover_image_url') or '').strip()[:500]
        is_active = request.POST.get('is_active') == 'on'

        try:
            reading_minutes = max(1, min(60, int(request.POST.get('reading_minutes') or 5)))
        except ValueError:
            reading_minutes = 5

        if not title or not body:
            messages.error(request, 'Sarlavha va asosiy matn kiritilishi shart.')
        else:
            # Agar rasm fayli yuklangan bo'lsa media/articles/covers/ ga saqlaymiz
            cover_file = request.FILES.get('cover_file')
            if cover_file:
                ext = (cover_file.name.rsplit('.', 1)[-1] if '.' in cover_file.name else 'jpg').lower()[:6]
                saved_path = default_storage.save(
                    f'articles/covers/{slugify(title)[:40] or "cover"}-{timezone.now().strftime("%Y%m%d%H%M%S")}.{ext}',
                    cover_file,
                )
                cover_image_url = default_storage.url(saved_path)

            if article is None:
                base_slug = slugify(title)[:90] or 'article'
                slug = base_slug
                n = 1
                while Article.objects.filter(slug=slug).exists():
                    slug = f'{base_slug[:84]}-{n}'
                    n += 1
                article = Article.objects.create(
                    slug=slug,
                    title=title[:220],
                    subtitle=subtitle[:320],
                    language=language,
                    topic=topic,
                    kind=kind,
                    level_code=level_code,
                    reading_minutes=reading_minutes,
                    cover_image_url=cover_image_url,
                    body=body,
                    is_active=is_active,
                )
                messages.success(request, f'«{article.title}» yaratildi.')
            else:
                article.title = title[:220]
                article.subtitle = subtitle[:320]
                article.language = language
                article.topic = topic
                article.kind = kind
                article.level_code = level_code
                article.reading_minutes = reading_minutes
                if cover_image_url or request.POST.get('clear_cover') == '1':
                    article.cover_image_url = '' if request.POST.get('clear_cover') == '1' else cover_image_url
                article.body = body
                article.is_active = is_active
                article.save()
                messages.success(request, f'«{article.title}» saqlandi.')
            return redirect('admin_panel:articles')

    return render(request, 'admin_panel/article_form.html', _base_ctx(
        request, 'articles',
        f"Tahrirlash: {article.title}" if article else "Yangi maqola / ma'ruza",
        article=article,
        lang_choices=Article.Language.choices,
        topic_choices=Article.Topic.choices,
        kind_choices=Article.Kind.choices,
    ))


@staff_panel_required
@require_POST
def panel_article_toggle_view(request, article_id):
    from articles.models import Article

    article = get_object_or_404(Article, id=article_id)
    article.is_active = not article.is_active
    article.save(update_fields=['is_active', 'updated_at'])
    state_lbl = 'o‘quvchilarga ochildi' if article.is_active else 'qoralamaga o‘tkazildi'
    messages.success(request, f'«{article.title}» {state_lbl}.')
    return redirect('admin_panel:articles')


@staff_panel_required
@require_POST
def panel_article_delete_view(request, article_id):
    from articles.models import Article

    article = get_object_or_404(Article, id=article_id)
    title = article.title
    article.delete()
    messages.success(request, f'«{title}» o‘chirildi.')
    return redirect('admin_panel:articles')
