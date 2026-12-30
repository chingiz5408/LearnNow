from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import Avg, Count, Q, Sum
from django.utils.text import slugify

from billing.models import CoinOrder, CoinPackage, ensure_default_packages
from exams.models import Exam, ExamAttempt, ExamSection, Question

from .registry import get_current_mcp_actor, registry

User = get_user_model()


@registry.tool(
    name='list_exams',
    description="LearnNow platformasidagi faol imtihonlar ro'yxatini qaytaradi (oilasi va ko'nikmasi bo'yicha filtrlash mumkin).",
    input_schema={
        'type': 'object',
        'properties': {
            'family': {
                'type': 'string',
                'description': "Imtihon yo'nalishi: cefr, ielts, goethe, topik, hsk, torfl (ixtiyoriy)",
            },
            'skill': {
                'type': 'string',
                'description': "Ko'nikma: reading, listening, writing, speaking, full (ixtiyoriy)",
            },
            'limit': {
                'type': 'integer',
                'description': 'Maksimal natijalar soni (default: 20, maks: 100)',
                'default': 20,
            },
        },
    },
)
def tool_list_exams(family: str = '', skill: str = '', limit: int = 20):
    qs = Exam.objects.filter(is_active=True).order_by('exam_family', 'sort_order', 'title')
    if family:
        qs = qs.filter(exam_family=family.strip().lower())

    limit = max(1, min(int(limit or 20), 100))
    skill_clean = (skill or '').strip().lower()
    results = []
    for ex in qs:
        meta_skill = str((ex.meta_json or {}).get('skill') or '').lower()
        if skill_clean:
            if skill_clean == 'full':
                if ex.exam_type != Exam.ExamType.MOCK and meta_skill != 'full':
                    continue
            elif meta_skill != skill_clean and skill_clean not in ex.slug.lower():
                continue
        results.append({
            'id': ex.id,
            'slug': ex.slug,
            'title': ex.title,
            'family': ex.exam_family,
            'language': ex.language,
            'exam_type': ex.exam_type,
            'duration_minutes': ex.duration_minutes,
            'coin_price': ex.coin_price,
        })
        if len(results) >= limit:
            break

    return {'count': len(results), 'exams': results}


@registry.tool(
    name='get_exam_detail',
    description=(
        "Slug bo'yicha bitta imtihonning batafsil ma'lumoti, bo'limlari (`config_json`), "
        "savollar soni va savol formati (`q_type`, `payload_json`) namunalarini qaytaradi. "
        "include_questions=true berilsa barcha savollar to'liq qaytadi."
    ),
    input_schema={
        'type': 'object',
        'properties': {
            'exam_slug': {
                'type': 'string',
                'description': 'Imtihon slugi (masalan: cefr-reading-1 yoki ielts-full-mock-1)',
            },
            'include_questions': {
                'type': 'boolean',
                'description': "True bo'lsa barcha savollar (q_type, prompt, payload_json) qaytadi; False bo'lsa har bo'limdan 2 ta namuna qaytadi.",
                'default': False,
            },
        },
        'required': ['exam_slug'],
    },
)
def tool_get_exam_detail(exam_slug: str, include_questions: bool = False):
    ex = Exam.objects.filter(slug=exam_slug).prefetch_related('sections__questions').first()
    if not ex:
        return {'error': f"Imtihon topilmadi: {exam_slug}"}

    sections = []
    total_questions = 0
    for sec in ex.sections.all().order_by('order_no'):
        qs = list(sec.questions.all().order_by('order_no'))
        q_cnt = len(qs)
        total_questions += q_cnt
        selected_qs = qs if include_questions else qs[:2]
        sections.append({
            'order_no': sec.order_no,
            'skill': sec.skill,
            'title': sec.title,
            'duration_minutes': sec.duration_minutes,
            'instructions': sec.instructions,
            'config_json': sec.config_json,
            'questions_count': q_cnt,
            'questions' if include_questions else 'sample_questions': [
                {
                    'order_no': q.order_no,
                    'q_type': q.q_type,
                    'prompt': q.prompt,
                    'payload_json': q.payload_json,
                    'points': float(q.points),
                }
                for q in selected_qs
            ],
        })

    return {
        'id': ex.id,
        'slug': ex.slug,
        'title': ex.title,
        'family': ex.exam_family,
        'language': ex.language,
        'exam_type': ex.exam_type,
        'level_code': ex.level_code,
        'duration_minutes': ex.duration_minutes,
        'coin_price': ex.coin_price,
        'is_active': ex.is_active,
        'meta_json': ex.meta_json,
        'total_questions': total_questions,
        'sections': sections,
    }


@registry.tool(
    name='get_user_stats',
    description="SUPER ADMIN: Foydalanuvchining tanga balansi, darajasi va so'nggi imtihon natijalarini qaytaradi.",
    min_role='super_admin',
    input_schema={
        'type': 'object',
        'properties': {
            'identifier': {
                'type': 'string',
                'description': 'Username, email, telefon raqam yoki Telegram ID',
            },
        },
        'required': ['identifier'],
    },
)
def tool_get_user_stats(identifier: str):
    ident = str(identifier or '').strip()
    query = Q(username__iexact=ident) | Q(email__iexact=ident) | Q(phone=ident) | Q(telegram_username__iexact=ident.lstrip('@'))
    if ident.isdigit():
        query |= Q(telegram_id=int(ident))

    user = User.objects.filter(query).first()
    if not user:
        return {'error': f"Foydalanuvchi topilmadi: {ident}"}

    attempts = ExamAttempt.objects.filter(user=user).order_by('-submitted_at', '-started_at')
    evaluated = attempts.filter(score_pct__isnull=False)
    avg_score = evaluated.aggregate(avg=Avg('score_pct'))['avg']

    recent = [
        {
            'attempt_id': str(a.id),
            'exam_title': a.exam_title_snapshot,
            'status': a.status,
            'score_pct': float(a.score_pct) if a.score_pct is not None else None,
            'overall_label': a.overall_label,
            'submitted_at': a.submitted_at.isoformat() if a.submitted_at else None,
        }
        for a in attempts[:5]
    ]

    return {
        'user': {
            'id': str(user.id),
            'username': user.username,
            'full_name': user.full_name,
            'email': user.email,
            'phone': user.phone,
            'telegram_id': user.telegram_id,
            'telegram_username': user.telegram_username,
            'level_label': user.level_label,
            'coins': user.coins,
        },
        'attempts_total': attempts.count(),
        'avg_score_pct': round(float(avg_score), 1) if avg_score is not None else None,
        'recent_attempts': recent,
    }


@registry.tool(
    name='list_coin_packages',
    description="SUPER ADMIN: Platformadagi barcha faol tanga tarif rejalarini (narxi va tangalar soni) qaytaradi.",
    min_role='super_admin',
    input_schema={'type': 'object', 'properties': {}},
)
def tool_list_coin_packages():
    pkgs = list(CoinPackage.objects.filter(is_active=True).order_by('order', 'price_uzs'))
    if not pkgs:
        pkgs = ensure_default_packages()
    return {
        'packages': [
            {
                'code': p.code,
                'name': p.name,
                'price_uzs': p.price_uzs,
                'coins': p.coins,
                'badge': p.badge,
                'uzs_per_coin': p.uzs_per_coin,
            }
            for p in pkgs
        ]
    }


@registry.tool(
    name='get_platform_summary',
    description="SUPER ADMIN: LearnNow platformasining umumiy statistikasi (foydalanuvchilar, testlar, urinishlar va tushum).",
    min_role='super_admin',
    input_schema={'type': 'object', 'properties': {}},
)
def tool_get_platform_summary():
    paid_orders = CoinOrder.objects.filter(status=CoinOrder.Status.PAID)
    revenue_uzs = paid_orders.aggregate(total=Sum('amount_uzs'))['total'] or 0
    return {
        'users_total': User.objects.count(),
        'active_exams_total': Exam.objects.filter(is_active=True).count(),
        'attempts_total': ExamAttempt.objects.count(),
        'paid_orders_total': paid_orders.count(),
        'total_revenue_uzs': int(revenue_uzs),
    }


@registry.tool(
    name='list_recent_orders',
    description="SUPER ADMIN: So'nggi to'lov buyurtmalarini (Click/Payme/Sandbox) admin monitoringi uchun qaytaradi.",
    min_role='super_admin',
    input_schema={
        'type': 'object',
        'properties': {
            'status': {
                'type': 'string',
                'description': 'Holat: pending, paid, cancelled, failed, refunded (ixtiyoriy)',
            },
            'limit': {
                'type': 'integer',
                'description': 'Natijalar soni (default: 20, maks: 100)',
                'default': 20,
            },
        },
    },
)
def tool_list_recent_orders(status: str = '', limit: int = 20):
    qs = CoinOrder.objects.select_related('user', 'package').order_by('-created_at')
    if status:
        qs = qs.filter(status=status.strip().lower())
    limit = max(1, min(int(limit or 20), 100))
    orders = [
        {
            'order_id': str(o.id),
            'user': o.user.username,
            'full_name': o.user.full_name,
            'package': o.package.name,
            'coins': o.coins,
            'amount_uzs': o.amount_uzs,
            'status': o.status,
            'provider': o.provider,
            'paid_at': o.paid_at.isoformat() if o.paid_at else None,
            'created_at': o.created_at.isoformat(),
        }
        for o in qs[:limit]
    ]
    return {'count': len(orders), 'orders': orders}


def _default_coin_price(exam_type: str, skill: str) -> int:
    s = (skill or '').strip().lower()
    if exam_type == Exam.ExamType.MOCK or s == 'full':
        return 100
    if s in ('writing', 'speaking'):
        return 40
    return 20


@registry.tool(
    name='create_exam',
    description=(
        "ADMIN TOOL: Bazaga yangi imtihon (ixtiyoriy bo'limlar va savollar bilan birga) yuklaydi. "
        "Bir chaqiruvda butun Reading/Listening/Writing/Speaking testini yaratish mumkin."
    ),
    input_schema={
        'type': 'object',
        'properties': {
            'slug': {'type': 'string', 'description': 'Unikal slug (masalan: cefr-reading-4)'},
            'title': {'type': 'string', 'description': 'Imtihon sarlavhasi'},
            'exam_family': {'type': 'string', 'description': 'cefr, ielts, goethe, topik, hsk, torfl'},
            'language': {'type': 'string', 'description': 'Til (masalan: English)', 'default': 'English'},
            'exam_type': {'type': 'string', 'description': 'section, mock yoki quiz', 'default': 'section'},
            'skill': {'type': 'string', 'description': 'reading, listening, writing, speaking, full'},
            'level_code': {'type': 'string', 'description': 'Masalan: B1-C1 (ixtiyoriy)', 'default': ''},
            'duration_minutes': {'type': 'integer', 'description': 'Davomiylik daqiqada (masalan: 60)'},
            'coin_price': {'type': 'integer', 'description': 'Tanga narxi (bo‘sh bo‘lsa: R/L=20, W/S=40, Full=100)'},
            'description': {'type': 'string', 'description': 'Qisqa tavsif', 'default': ''},
            'is_active': {'type': 'boolean', 'default': False, 'description': "Standart False (qoralama) — o'qituvchi Test Studio da tekshirib tasdiqlagach ochiladi"},
            'sections': {
                'type': 'array',
                'description': "Bo'limlar ro'yxati (har birida skill, title, order_no, instructions, config_json, questions)",
                'items': {'type': 'object'},
            },
        },
        'required': ['slug', 'title', 'exam_family'],
    },
)
def tool_create_exam(
    slug: str,
    title: str,
    exam_family: str,
    language: str = 'english',
    exam_type: str = 'section',
    skill: str = '',
    level_code: str = '',
    duration_minutes: int | None = None,
    coin_price: int | None = None,
    description: str = '',
    is_active: bool = False,
    sections: list | None = None,
):
    clean_slug = slugify(slug)
    if not clean_slug:
        return {'error': 'Slug noto‘g‘ri.'}

    fam = (exam_family or 'other').strip().lower()
    valid_fams = {c[0] for c in Exam.ExamFamily.choices}
    if fam not in valid_fams:
        return {'error': f'Noto‘g‘ri exam_family: {fam}. Ruxsat etilgan: {sorted(valid_fams)}'}

    e_type = (exam_type or Exam.ExamType.SECTION).strip().lower()
    if e_type not in (Exam.ExamType.SECTION, Exam.ExamType.MOCK, Exam.ExamType.QUIZ):
        e_type = Exam.ExamType.SECTION

    actor = get_current_mcp_actor()
    is_teacher_only = bool(actor and not actor.is_super_admin)

    existing = Exam.objects.filter(id=clean_slug).first()
    if existing and is_teacher_only and existing.created_by_id != getattr(actor.user, 'id', None):
        return {'error': f"Ruxsat rad etildi: '{clean_slug}' testi boshqa muallifga tegishli."}

    if is_teacher_only:
        price = _default_coin_price(e_type, skill)
        final_active = False
    else:
        price = int(coin_price) if coin_price is not None else _default_coin_price(e_type, skill)
        final_active = bool(is_active)

    meta = {'skill': skill.strip().lower()} if skill else {}

    with transaction.atomic():
        defaults = {
            'slug': clean_slug,
            'title': title.strip()[:200],
            'exam_family': fam,
            'language': (language or 'English').strip()[:50],
            'exam_type': e_type,
            'level_code': (level_code or '').strip()[:30],
            'duration_minutes': int(duration_minutes) if duration_minutes else None,
            'coin_price': max(0, price),
            'description': description or '',
            'meta_json': meta,
            'is_active': final_active,
        }
        if not existing and actor and actor.user:
            defaults['created_by'] = actor.user

        exam, created = Exam.objects.update_or_create(
            id=clean_slug,
            defaults=defaults,
        )

        created_sections = 0
        created_questions = 0
        if sections:
            for idx, sec_data in enumerate(sections, start=1):
                order_no = int(sec_data.get('order_no') or idx)
                sec_skill = (sec_data.get('skill') or skill or ExamSection.Skill.READING).strip().lower()
                sec, _ = ExamSection.objects.update_or_create(
                    exam=exam,
                    order_no=order_no,
                    defaults={
                        'skill': sec_skill,
                        'title': str(sec_data.get('title') or f'Part {order_no}')[:200],
                        'duration_minutes': sec_data.get('duration_minutes'),
                        'instructions': str(sec_data.get('instructions') or ''),
                        'config_json': sec_data.get('config_json') or {},
                    },
                )
                created_sections += 1
                for q_idx, q_data in enumerate(sec_data.get('questions') or [], start=1):
                    q_order = int(q_data.get('order_no') or q_idx)
                    Question.objects.update_or_create(
                        section=sec,
                        order_no=q_order,
                        defaults={
                            'q_type': (q_data.get('q_type') or Question.QuestionType.MCQ).strip().lower(),
                            'prompt': str(q_data.get('prompt') or ''),
                            'payload_json': q_data.get('payload_json') or {},
                            'points': q_data.get('points', 1),
                        },
                    )
                    created_questions += 1

    return {
        'created': created,
        'exam_id': exam.id,
        'slug': exam.slug,
        'title': exam.title,
        'coin_price': exam.coin_price,
        'sections_saved': created_sections,
        'questions_saved': created_questions,
    }


@registry.tool(
    name='add_exam_section',
    description="ADMIN TOOL: Mavjud imtihonga yangi bo'lim (Part/Passage) va uning savollarini qo'shadi yoki yangilaydi.",
    input_schema={
        'type': 'object',
        'properties': {
            'exam_slug': {'type': 'string', 'description': 'Mavjud imtihon slugi'},
            'order_no': {'type': 'integer', 'description': "Bo'lim tartib raqami (1, 2, 3...)"},
            'skill': {'type': 'string', 'description': 'reading, listening, writing, speaking'},
            'title': {'type': 'string', 'description': "Bo'lim sarlavhasi"},
            'instructions': {'type': 'string', 'default': ''},
            'config_json': {'type': 'object', 'description': 'Matn (passage), audio_url va h.k.'},
            'questions': {
                'type': 'array',
                'description': 'Savollar ro‘yxati (order_no, q_type, prompt, payload_json, points)',
                'items': {'type': 'object'},
            },
        },
        'required': ['exam_slug', 'order_no', 'skill', 'title'],
    },
)
def tool_add_exam_section(
    exam_slug: str,
    order_no: int,
    skill: str,
    title: str,
    instructions: str = '',
    config_json: dict | None = None,
    questions: list | None = None,
):
    exam = Exam.objects.filter(slug=exam_slug).first()
    if not exam:
        return {'error': f'Imtihon topilmadi: {exam_slug}'}

    actor = get_current_mcp_actor()
    if actor and not actor.is_super_admin and exam.created_by_id != getattr(actor.user, 'id', None):
        return {'error': f"Ruxsat rad etildi: '{exam_slug}' testi boshqa muallifga tegishli."}

    with transaction.atomic():
        sec, created = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=int(order_no),
            defaults={
                'skill': skill.strip().lower(),
                'title': title.strip()[:200],
                'instructions': instructions or '',
                'config_json': config_json or {},
            },
        )
        q_saved = 0
        for idx, q_data in enumerate(questions or [], start=1):
            q_order = int(q_data.get('order_no') or idx)
            Question.objects.update_or_create(
                section=sec,
                order_no=q_order,
                defaults={
                    'q_type': (q_data.get('q_type') or Question.QuestionType.MCQ).strip().lower(),
                    'prompt': str(q_data.get('prompt') or ''),
                    'payload_json': q_data.get('payload_json') or {},
                    'points': q_data.get('points', 1),
                },
            )
            q_saved += 1

    return {
        'exam_slug': exam.slug,
        'section_id': str(sec.id),
        'order_no': sec.order_no,
        'created': created,
        'questions_saved': q_saved,
    }


@registry.tool(
    name='update_exam_settings',
    description="SUPER ADMIN: Imtihonni yoqish/o'chirish (is_active) yoki tanga narxini (coin_price) o'zgartirish.",
    min_role='super_admin',
    input_schema={
        'type': 'object',
        'properties': {
            'exam_slug': {'type': 'string', 'description': 'Imtihon slugi'},
            'is_active': {'type': 'boolean', 'description': 'Faol holati (ixtiyoriy)'},
            'coin_price': {'type': 'integer', 'description': 'Yangi tanga narxi (ixtiyoriy)'},
        },
        'required': ['exam_slug'],
    },
)
def tool_update_exam_settings(exam_slug: str, is_active: bool | None = None, coin_price: int | None = None):
    exam = Exam.objects.filter(slug=exam_slug).first()
    if not exam:
        return {'error': f'Imtihon topilmadi: {exam_slug}'}

    actor = get_current_mcp_actor()
    if actor and not actor.is_super_admin and exam.created_by_id != getattr(actor.user, 'id', None):
        return {'error': f"Ruxsat rad etildi: '{exam_slug}' testi boshqa muallifga tegishli."}

    fields = []
    if is_active is not None:
        exam.is_active = bool(is_active)
        fields.append('is_active')
    if coin_price is not None:
        exam.coin_price = max(0, int(coin_price))
        fields.append('coin_price')
    if fields:
        fields.append('updated_at')
        exam.save(update_fields=fields)

    return {
        'slug': exam.slug,
        'title': exam.title,
        'is_active': exam.is_active,
        'coin_price': exam.coin_price,
    }


# ==========================================================================
# MAQOLALAR VA MA'RUZALAR (ARTICLES) MCP TOOLS
# ==========================================================================

def _save_base64_article_cover(slug: str, b64_data: str, ext: str = 'jpg') -> str:
    """Base64 rasmni media/articles/covers/ ichiga saqlab, URL manzilini qaytaradi."""
    import base64
    from django.core.files.base import ContentFile
    from django.core.files.storage import default_storage
    from django.utils import timezone
    from django.utils.text import slugify

    raw = (b64_data or '').strip()
    if ',' in raw and raw.lower().startswith('data:image/'):
        header, raw = raw.split(',', 1)
        mime_ext = header.split('/')[1].split(';')[0].strip().lower()
        if mime_ext in ('jpeg', 'jpg', 'png', 'webp', 'gif'):
            ext = 'jpg' if mime_ext == 'jpeg' else mime_ext

    clean_ext = (ext or 'jpg').strip('. ').lower()[:6]
    if clean_ext not in ('jpg', 'jpeg', 'png', 'webp', 'gif'):
        clean_ext = 'jpg'

    binary = base64.b64decode(raw)
    fname = f'articles/covers/{slugify(slug)[:45] or "article"}-{timezone.now().strftime("%Y%m%d%H%M%S")}.{clean_ext}'
    saved_path = default_storage.save(fname, ContentFile(binary))
    return default_storage.url(saved_path)


@registry.tool(
    name='list_articles',
    description="ADMIN TOOL: Platformadagi barcha maqola va ma'ruzalarni til, mavzu yoki holat bo'yicha ro'yxatini qaytaradi.",
    input_schema={
        'type': 'object',
        'properties': {
            'language': {'type': 'string', 'description': 'Til: english, german, korean, chinese, russian (ixtiyoriy)'},
            'topic': {'type': 'string', 'description': 'Mavzu: technology, science, business, education, culture, health, travel (ixtiyoriy)'},
            'is_active': {'type': 'boolean', 'description': 'Faqat faol yoki qoralama maqolalar (ixtiyoriy)'},
            'limit': {'type': 'integer', 'description': 'Maksimal soni (standart 30)'},
        },
    },
)
def tool_list_articles(language: str | None = None, topic: str | None = None, is_active: bool | None = None, limit: int = 30):
    from articles.models import Article

    qs = Article.objects.annotate(unlocks_cnt=Count('unlocks', distinct=True)).order_by('-created_at')
    if language:
        qs = qs.filter(language=language.strip().lower())
    if topic:
        qs = qs.filter(topic=topic.strip().lower())
    if is_active is not None:
        qs = qs.filter(is_active=bool(is_active))

    rows = []
    for art in qs[:max(1, min(int(limit or 30), 100))]:
        rows.append({
            'id': str(art.id),
            'slug': art.slug,
            'title': art.title,
            'language': art.language,
            'topic': art.topic,
            'kind': art.kind,
            'level_code': art.level_code,
            'reading_minutes': art.reading_minutes,
            'coin_price': art.coin_price,
            'cover_image_url': art.cover_image_url,
            'is_active': art.is_active,
            'unlocks_count': art.unlocks_cnt,
        })
    return {'count': len(rows), 'articles': rows}


@registry.tool(
    name='create_article',
    description=(
        "ADMIN TOOL: Yangi maqola yoki ma'ruza yaratadi va muqova rasmini URL (cover_image_url) "
        "yoki base64 fayl (cover_image_base64) orqali biriktiradi. "
        "Paragraflarni ikki qator tashlab (\\n\\n) ajrating."
    ),
    input_schema={
        'type': 'object',
        'properties': {
            'title': {'type': 'string', 'description': 'Maqola sarlavhasi'},
            'body': {'type': 'string', 'description': "Asosiy matn (xatboshilar \\n\\n bilan ajratilsin)"},
            'slug': {'type': 'string', 'description': 'Unikal slug (ixtiyoriy, avtomatik yaratiladi)'},
            'subtitle': {'type': 'string', 'description': 'Qisqa tavsif (ixtiyoriy)'},
            'language': {'type': 'string', 'description': 'english, german, korean, chinese, russian (standart: english)'},
            'topic': {'type': 'string', 'description': 'technology, science, business, education, culture, health, travel (standart: education)'},
            'kind': {'type': 'string', 'description': 'article yoki lecture (standart: article)'},
            'level_code': {'type': 'string', 'description': 'A2, B1, B2, C1, HSK3, TOPIK2 va h.k. (standart: B1)'},
            'reading_minutes': {'type': 'integer', 'description': "O'qish vaqti daqiqada (standart: 5)"},
            'coin_price': {'type': 'integer', 'description': 'Tanga narxi (standart: 20)'},
            'cover_image_url': {'type': 'string', 'description': 'Muqova rasmi tashqi URL manzili (masalan Unsplash)'},
            'cover_image_base64': {'type': 'string', 'description': 'Yoki base64 formatdagi rasm (data:image/...;base64,... ham ishlaydi)'},
            'cover_image_ext': {'type': 'string', 'description': 'Base64 rasm kengaytmasi: jpg, png, webp (standart: jpg)'},
            'is_active': {'type': 'boolean', 'description': "Darhol o'quvchilarga ochish (standart: false — qoralama)"},
        },
        'required': ['title', 'body'],
    },
)
def tool_create_article(
    title: str,
    body: str,
    slug: str | None = None,
    subtitle: str = '',
    language: str = 'english',
    topic: str = 'education',
    kind: str = 'article',
    level_code: str = 'B1',
    reading_minutes: int = 5,
    coin_price: int = 20,
    cover_image_url: str = '',
    cover_image_base64: str = '',
    cover_image_ext: str = 'jpg',
    is_active: bool = False,
):
    from django.utils.text import slugify
    from articles.models import Article

    clean_title = (title or '').strip()[:220]
    clean_body = (body or '').strip()
    if not clean_title or not clean_body:
        return {'error': 'title va body kiritilishi shart.'}

    valid_langs = {c[0] for c in Article.Language.choices}
    valid_topics = {c[0] for c in Article.Topic.choices}
    valid_kinds = {c[0] for c in Article.Kind.choices}

    lang_val = (language or 'english').strip().lower()
    if lang_val not in valid_langs:
        lang_val = Article.Language.ENGLISH
    topic_val = (topic or 'education').strip().lower()
    if topic_val not in valid_topics:
        topic_val = Article.Topic.EDUCATION
    kind_val = (kind or 'article').strip().lower()
    if kind_val not in valid_kinds:
        kind_val = Article.Kind.ARTICLE

    base_slug = slugify(slug or clean_title)[:90] or 'article'
    final_slug = base_slug
    n = 1
    while Article.objects.filter(slug=final_slug).exists():
        final_slug = f'{base_slug[:84]}-{n}'
        n += 1

    final_cover = (cover_image_url or '').strip()[:500]
    if cover_image_base64:
        try:
            final_cover = _save_base64_article_cover(final_slug, cover_image_base64, cover_image_ext)
        except Exception as exc:
            return {'error': f'Base64 rasmni saqlashda xatolik: {exc}'}

    actor = get_current_mcp_actor()
    is_teacher_only = bool(actor and not actor.is_super_admin)

    art = Article.objects.create(
        slug=final_slug,
        title=clean_title,
        subtitle=(subtitle or '').strip()[:320],
        language=lang_val,
        topic=topic_val,
        kind=kind_val,
        level_code=(level_code or 'B1').strip()[:16],
        reading_minutes=max(1, min(60, int(reading_minutes or 5))),
        coin_price=20 if is_teacher_only else max(0, int(coin_price if coin_price is not None else 20)),
        cover_image_url=final_cover,
        body=clean_body,
        is_active=bool(is_active),
    )
    return {
        'created': True,
        'id': str(art.id),
        'slug': art.slug,
        'title': art.title,
        'language': art.language,
        'topic': art.topic,
        'level_code': art.level_code,
        'coin_price': art.coin_price,
        'cover_image_url': art.cover_image_url,
        'is_active': art.is_active,
        'url': f'/articles/{art.slug}/',
    }


@registry.tool(
    name='update_article',
    description="ADMIN TOOL: Mavjud maqolani tahrirlash (matn, sarlavha, rasm URL/base64, is_active yoki coin_price).",
    input_schema={
        'type': 'object',
        'properties': {
            'slug': {'type': 'string', 'description': 'Maqola slugi'},
            'title': {'type': 'string'},
            'subtitle': {'type': 'string'},
            'body': {'type': 'string'},
            'cover_image_url': {'type': 'string', 'description': 'Yangi muqova rasm URL'},
            'cover_image_base64': {'type': 'string', 'description': 'Yoki yangi base64 rasm'},
            'cover_image_ext': {'type': 'string', 'description': 'jpg, png, webp'},
            'is_active': {'type': 'boolean'},
            'coin_price': {'type': 'integer'},
        },
        'required': ['slug'],
    },
)
def tool_update_article(
    slug: str,
    title: str | None = None,
    subtitle: str | None = None,
    body: str | None = None,
    cover_image_url: str | None = None,
    cover_image_base64: str | None = None,
    cover_image_ext: str = 'jpg',
    is_active: bool | None = None,
    coin_price: int | None = None,
):
    from articles.models import Article

    art = Article.objects.filter(slug=slug).first()
    if not art:
        return {'error': f'Maqola topilmadi: {slug}'}

    if title is not None and title.strip():
        art.title = title.strip()[:220]
    if subtitle is not None:
        art.subtitle = subtitle.strip()[:320]
    if body is not None and body.strip():
        art.body = body.strip()
    if cover_image_url is not None:
        art.cover_image_url = cover_image_url.strip()[:500]
    if cover_image_base64:
        try:
            art.cover_image_url = _save_base64_article_cover(art.slug, cover_image_base64, cover_image_ext)
        except Exception as exc:
            return {'error': f'Base64 rasmni saqlashda xatolik: {exc}'}
    actor = get_current_mcp_actor()
    is_teacher_only = bool(actor and not actor.is_super_admin)
    if is_active is not None:
        art.is_active = bool(is_active)
    if coin_price is not None and not is_teacher_only:
        art.coin_price = max(0, int(coin_price))

    art.save()
    return {
        'updated': True,
        'slug': art.slug,
        'title': art.title,
        'cover_image_url': art.cover_image_url,
        'is_active': art.is_active,
        'coin_price': art.coin_price,
    }


# ==========================================================================
# YANGI MCP TOOLLAR: WHOAMI, QA, USTOZ STATISTIKASI, TOP SO'ZLAR, UPDATE_QUESTION
# ==========================================================================

@registry.tool(
    name='whoami',
    description="Ulangan MCP tokeni kimning nomidan kirganini, rolini (teacher / super_admin) va ruxsat etilgan toollarni qaytaradi.",
    min_role='teacher',
    input_schema={'type': 'object', 'properties': {}},
)
def tool_whoami():
    actor = get_current_mcp_actor()
    if not actor:
        return {'authenticated': False}
    u = actor.user
    return {
        'authenticated': True,
        'actor_label': actor.label,
        'role_scope': actor.role_scope,
        'is_super_admin': actor.is_super_admin,
        'user': {
            'id': str(u.id),
            'username': u.username,
            'full_name': u.full_name,
            'role': u.role,
        } if u else None,
        'allowed_tools': [t['name'] for t in registry.list_tools(actor.role_scope)],
    }


@registry.tool(
    name='run_exam_qa',
    description="Imtihonni platformaning real QA sifat tekshiruvidan o'tkazadi (xatolar va ogohlantirishlarni qaytaradi).",
    min_role='teacher',
    input_schema={
        'type': 'object',
        'properties': {
            'exam_slug': {'type': 'string', 'description': 'Tekshiriladigan imtihon slugi'},
        },
        'required': ['exam_slug'],
    },
)
def tool_run_exam_qa(exam_slug: str):
    from admin_panel.views import validate_exam_qa

    exam = Exam.objects.prefetch_related('sections__questions').filter(slug=exam_slug).first()
    if not exam:
        return {'error': f'Imtihon topilmadi: {exam_slug}'}
    res = validate_exam_qa(exam)
    return {
        'slug': exam.slug,
        'title': exam.title,
        'is_ready': res['is_ready'],
        'sections_count': res['sections_count'],
        'questions_count': res['questions_count'],
        'issues': res['issues'],
        'warnings': res['warnings'],
    }


@registry.tool(
    name='get_my_tests_stats',
    description="Ustoz/Admin o'zi tuzgan imtihonlar ro'yxati, necha marta ishlangani va o'rtacha natijalarini qaytaradi.",
    min_role='teacher',
    input_schema={'type': 'object', 'properties': {}},
)
def tool_get_my_tests_stats():
    actor = get_current_mcp_actor()
    qs = Exam.objects.annotate(
        attempts_cnt=Count('attempts', distinct=True),
        students_cnt=Count('attempts__user', distinct=True),
        avg_pct=Avg('attempts__score_pct'),
    ).order_by('-attempts_cnt', 'title')

    if actor and actor.user and not actor.is_super_admin:
        qs = qs.filter(created_by=actor.user)

    rows = [
        {
            'slug': e.slug,
            'title': e.title,
            'exam_family': e.exam_family,
            'is_active': e.is_active,
            'attempts_count': e.attempts_cnt or 0,
            'unique_students': e.students_cnt or 0,
            'avg_score_pct': round(float(e.avg_pct), 1) if e.avg_pct is not None else None,
        }
        for e in qs[:50]
    ]
    return {'count': len(rows), 'exams': rows}


@registry.tool(
    name='list_top_translated_words',
    description="O'quvchilar maqolalarda eng ko'p tarjima qilgan (hit_count eng yuqori) qiyin so'zlarni qaytaradi.",
    min_role='teacher',
    input_schema={
        'type': 'object',
        'properties': {
            'language': {'type': 'string', 'description': 'english, german, korean, chinese, russian (ixtiyoriy)'},
            'limit': {'type': 'integer', 'description': 'Maksimal soni (standart: 25)'},
        },
    },
)
def tool_list_top_translated_words(language: str | None = None, limit: int = 25):
    from articles.models import WordTranslationCache

    qs = WordTranslationCache.objects.order_by('-hit_count', '-updated_at')
    if language:
        qs = qs.filter(source_lang=language.strip().lower())
    rows = [
        {
            'source_lang': w.source_lang,
            'word': w.normalized_text,
            'translation_uz': w.translation_uz,
            'other_meanings': w.other_meanings,
            'part_of_speech': w.part_of_speech,
            'hit_count': w.hit_count,
        }
        for w in qs[:max(1, min(int(limit or 25), 100))]
    ]
    return {'count': len(rows), 'words': rows}


@registry.tool(
    name='update_question',
    description="Testdagi bitta savolning matni, payload_json (masalan evidence dalil iqtibosi, options, accepted) yoki ballini yangilaydi.",
    min_role='teacher',
    input_schema={
        'type': 'object',
        'properties': {
            'exam_slug': {'type': 'string', 'description': 'Imtihon slugi'},
            'section_order_no': {'type': 'integer', 'description': "Bo'lim tartib raqami (1, 2, ...)"},
            'question_order_no': {'type': 'integer', 'description': 'Savol tartib raqami (1, 2, ...)'},
            'prompt': {'type': 'string', 'description': 'Yangi savol matni (ixtiyoriy)'},
            'evidence': {'type': 'string', 'description': "Passage/tapescriptdan aniq dalil iqtibosi (payload_json.evidence ga saqlanadi)"},
            'payload_patch': {'type': 'object', 'description': "payload_json ga qo'shiladigan/yangilanadigan maydonlar (ixtiyoriy)"},
            'points': {'type': 'number', 'description': 'Yangi ball (ixtiyoriy)'},
        },
        'required': ['exam_slug', 'section_order_no', 'question_order_no'],
    },
)
def tool_update_question(
    exam_slug: str,
    section_order_no: int,
    question_order_no: int,
    prompt: str | None = None,
    evidence: str | None = None,
    payload_patch: dict | None = None,
    points: float | None = None,
):
    exam = Exam.objects.filter(slug=exam_slug).first()
    if not exam:
        return {'error': f'Imtihon topilmadi: {exam_slug}'}

    actor = get_current_mcp_actor()
    if actor and not actor.is_super_admin and exam.created_by_id != getattr(actor.user, 'id', None):
        return {'error': f"Ruxsat rad etildi: '{exam_slug}' testi boshqa muallifga tegishli."}

    q = Question.objects.filter(
        section__exam=exam,
        section__order_no=int(section_order_no),
        order_no=int(question_order_no),
    ).first()
    if not q:
        return {'error': f'Savol topilmadi: {exam_slug} / Part {section_order_no} / Q{question_order_no}'}

    if prompt is not None and prompt.strip():
        q.prompt = prompt.strip()
    if points is not None:
        q.points = float(points)
    payload = dict(q.payload_json or {})
    if isinstance(payload_patch, dict):
        payload.update(payload_patch)
    if evidence is not None:
        payload['evidence'] = evidence.strip()
    q.payload_json = payload
    q.save()

    return {
        'updated': True,
        'question_id': str(q.id),
        'exam_slug': exam.slug,
        'section_order_no': section_order_no,
        'question_order_no': question_order_no,
        'evidence': payload.get('evidence', ''),
    }


# ==========================================================================
# SUPER ADMIN EXECUTIVE TOOLLAR (7 TA BOSHQARUV TOOLI)
# ==========================================================================

def _find_user_by_identifier(identifier: str):
    ident = str(identifier or '').strip()
    if not ident:
        return None
    query = Q(username__iexact=ident) | Q(email__iexact=ident) | Q(phone=ident) | Q(telegram_username__iexact=ident.lstrip('@'))
    if ident.isdigit():
        query |= Q(telegram_id=int(ident))
    return User.objects.filter(query).first()


@registry.tool(
    name='get_revenue_report',
    description="SUPER ADMIN: Oxirgi N kunlik moliya hisoboti — kunlik tushum, tariflar kesimida sotuvlar, Click/Payme ulushi va tanga aylanmasi.",
    min_role='super_admin',
    input_schema={
        'type': 'object',
        'properties': {
            'days': {'type': 'integer', 'description': 'Necha kunlik hisobot (standart: 30, maks: 365)', 'default': 30},
        },
    },
)
def tool_get_revenue_report(days: int = 30):
    from datetime import timedelta
    from django.utils import timezone
    from billing.models import CoinTransaction

    days = max(1, min(int(days or 30), 365))
    today = timezone.localdate()
    since_date = today - timedelta(days=days - 1)

    paid_all = CoinOrder.objects.filter(status=CoinOrder.Status.PAID)
    paid_period = paid_all.filter(paid_at__date__gte=since_date)

    period_revenue = int(paid_period.aggregate(s=Sum('amount_uzs'))['s'] or 0)
    total_revenue = int(paid_all.aggregate(s=Sum('amount_uzs'))['s'] or 0)

    by_package = []
    for pkg in CoinPackage.objects.all().order_by('order', 'price_uzs'):
        agg = paid_period.filter(package=pkg).aggregate(cnt=Count('id'), total=Sum('amount_uzs'))
        by_package.append({
            'code': pkg.code,
            'name': pkg.name,
            'sold_count': agg['cnt'] or 0,
            'revenue_uzs': int(agg['total'] or 0),
        })

    by_provider = []
    for code, label in CoinOrder.Provider.choices:
        agg = paid_period.filter(provider=code).aggregate(cnt=Count('id'), total=Sum('amount_uzs'))
        if (agg['cnt'] or 0) > 0:
            by_provider.append({
                'provider': code,
                'label': label,
                'orders_count': agg['cnt'],
                'revenue_uzs': int(agg['total'] or 0),
            })

    daily = []
    for offset in range(min(days, 14) - 1, -1, -1):
        d = today - timedelta(days=offset)
        agg = paid_all.filter(paid_at__date=d).aggregate(cnt=Count('id'), total=Sum('amount_uzs'))
        daily.append({
            'date': d.isoformat(),
            'orders': agg['cnt'] or 0,
            'revenue_uzs': int(agg['total'] or 0),
        })

    coins_purchased = int(CoinTransaction.objects.filter(kind=CoinTransaction.Kind.PURCHASE).aggregate(s=Sum('amount'))['s'] or 0)
    coins_spent = abs(int(CoinTransaction.objects.filter(kind=CoinTransaction.Kind.SPEND).aggregate(s=Sum('amount'))['s'] or 0))

    return {
        'period_days': days,
        'since': since_date.isoformat(),
        'period_orders_paid': paid_period.count(),
        'period_revenue_uzs': period_revenue,
        'total_revenue_uzs': total_revenue,
        'pending_orders_count': CoinOrder.objects.filter(status=CoinOrder.Status.PENDING).count(),
        'by_package': by_package,
        'by_provider': by_provider,
        'recent_daily': daily,
        'coin_economy': {
            'total_in_wallets': int(User.objects.aggregate(s=Sum('coins'))['s'] or 0),
            'total_purchased': coins_purchased,
            'total_spent': coins_spent,
        },
    }


@registry.tool(
    name='get_teachers_report',
    description="SUPER ADMIN: Har bir ustoz/tuzuvchi nechta test tuzgani, testlari necha marta ishlangani va nechta noyob o'quvchi ishlagani hisoboti.",
    min_role='super_admin',
    input_schema={'type': 'object', 'properties': {}},
)
def tool_get_teachers_report():
    exams_qs = list(
        Exam.objects.select_related('created_by')
        .annotate(
            att_count=Count('attempts', distinct=True),
            stu_count=Count('attempts__user', distinct=True),
        )
        .order_by('-att_count', 'title')
    )
    by_author = {}
    for ex in exams_qs:
        if ex.created_by:
            key = str(ex.created_by_id)
            name = ex.created_by.full_name or ex.created_by.username
            username = ex.created_by.username
            role = ex.created_by.role
        else:
            key = '__system__'
            name = 'Tizim / Asosiy baza'
            username = 'system'
            role = 'system'

        bucket = by_author.setdefault(key, {
            'name': name,
            'username': username,
            'role': role,
            'exams_total': 0,
            'active_exams': 0,
            'attempts_total': 0,
            'exam_ids': [],
        })
        bucket['exams_total'] += 1
        if ex.is_active:
            bucket['active_exams'] += 1
        bucket['attempts_total'] += ex.att_count or 0
        bucket['exam_ids'].append(ex.id)

    authors = []
    for b in sorted(by_author.values(), key=lambda x: (-x['attempts_total'], -x['exams_total'])):
        unique_students = ExamAttempt.objects.filter(exam_id__in=b['exam_ids']).values('user_id').distinct().count()
        authors.append({
            'name': b['name'],
            'username': b['username'],
            'role': b['role'],
            'exams_total': b['exams_total'],
            'active_exams': b['active_exams'],
            'attempts_total': b['attempts_total'],
            'unique_students': unique_students,
        })

    return {'authors_count': len(authors), 'authors': authors}


@registry.tool(
    name='adjust_user_coins',
    description="SUPER ADMIN: Foydalanuvchi balansiga tanga qo'shadi (musbat amount) yoki yechadi (manfiy amount) — atomar CoinTransaction ledger bilan.",
    min_role='super_admin',
    input_schema={
        'type': 'object',
        'properties': {
            'identifier': {'type': 'string', 'description': 'Username, email, telefon yoki Telegram ID'},
            'amount': {'type': 'integer', 'description': "Musbat son = qo'shish, manfiy son = yechish (masalan: 200 yoki -50)"},
            'reason': {'type': 'string', 'description': 'Sabab / izoh (ledger uchun)'},
        },
        'required': ['identifier', 'amount', 'reason'],
    },
)
def tool_adjust_user_coins(identifier: str, amount: int, reason: str):
    from billing.models import CoinTransaction
    from billing.services import InsufficientCoinsError, credit_coins, debit_coins

    user = _find_user_by_identifier(identifier)
    if not user:
        return {'error': f'Foydalanuvchi topilmadi: {identifier}'}

    delta = int(amount)
    if delta == 0:
        return {'error': 'amount 0 bo‘lishi mumkin emas.'}

    desc = f'[MCP Admin] {(reason or "").strip()}'[:220]
    try:
        if delta > 0:
            tx = credit_coins(user=user, amount=delta, kind=CoinTransaction.Kind.BONUS, description=desc)
        else:
            tx = debit_coins(user=user, amount=abs(delta), description=desc)
    except InsufficientCoinsError as exc:
        return {'error': str(exc)}

    return {
        'ok': True,
        'username': user.username,
        'full_name': user.full_name,
        'delta': delta,
        'balance_after': tx.balance_after,
        'transaction_id': str(tx.id),
    }


@registry.tool(
    name='update_coin_package',
    description="SUPER ADMIN: Tarif rejasining (starter, standart, pro) narxi (price_uzs), tanga soni (coins) yoki faolligini yangilaydi.",
    min_role='super_admin',
    input_schema={
        'type': 'object',
        'properties': {
            'code': {'type': 'string', 'description': 'Tarif kodi (masalan: starter, standart, pro)'},
            'price_uzs': {'type': 'integer', 'description': "Yangi narx so'mda (ixtiyoriy)"},
            'coins': {'type': 'integer', 'description': 'Yangi tangalar soni (ixtiyoriy)'},
            'is_active': {'type': 'boolean', 'description': 'Faol holati (ixtiyoriy)'},
        },
        'required': ['code'],
    },
)
def tool_update_coin_package(code: str, price_uzs: int | None = None, coins: int | None = None, is_active: bool | None = None):
    key = (code or '').strip()
    pkg = CoinPackage.objects.filter(Q(code__iexact=key) | Q(name__iexact=key)).first()
    if not pkg:
        return {'error': f'Tarif topilmadi: {code}'}

    fields = []
    if price_uzs is not None:
        pkg.price_uzs = max(0, int(price_uzs))
        fields.append('price_uzs')
    if coins is not None:
        pkg.coins = max(1, int(coins))
        fields.append('coins')
    if is_active is not None:
        pkg.is_active = bool(is_active)
        fields.append('is_active')
    if fields:
        pkg.save(update_fields=fields)

    return {
        'updated': True,
        'code': pkg.code,
        'name': pkg.name,
        'price_uzs': pkg.price_uzs,
        'coins': pkg.coins,
        'is_active': pkg.is_active,
    }


@registry.tool(
    name='set_user_role_or_status',
    description="SUPER ADMIN: Foydalanuvchining rolini (student / teacher / admin) yoki holatini (active / blocked) o'zgartiradi.",
    min_role='super_admin',
    input_schema={
        'type': 'object',
        'properties': {
            'identifier': {'type': 'string', 'description': 'Username, email, telefon yoki Telegram ID'},
            'role': {'type': 'string', 'description': 'student, teacher yoki admin (ixtiyoriy)'},
            'status': {'type': 'string', 'description': 'active yoki blocked (ixtiyoriy)'},
        },
        'required': ['identifier'],
    },
)
def tool_set_user_role_or_status(identifier: str, role: str | None = None, status: str | None = None):
    user = _find_user_by_identifier(identifier)
    if not user:
        return {'error': f'Foydalanuvchi topilmadi: {identifier}'}
    if user.is_superuser:
        return {'error': 'Superuser akkauntini MCP orqali o‘zgartirish taqiqlangan.'}

    fields = []
    if role is not None:
        r = role.strip().lower()
        if r not in ('student', 'teacher', 'admin'):
            return {'error': f'Noto‘g‘ri rol: {r}. Ruxsat etilgan: student, teacher, admin'}
        user.role = r
        fields.append('role')
    if status is not None:
        st = status.strip().lower()
        if st not in ('active', 'blocked'):
            return {'error': f'Noto‘g‘ri holat: {st}. Ruxsat etilgan: active, blocked'}
        user.status = st
        user.is_active = (st == 'active')
        fields.extend(['status', 'is_active'])

    if fields:
        fields.append('updated_at')
        user.save(update_fields=list(dict.fromkeys(fields)))

    return {
        'updated': True,
        'username': user.username,
        'full_name': user.full_name,
        'role': user.role,
        'status': user.status,
        'is_active': user.is_active,
    }


@registry.tool(
    name='get_mcp_audit_logs',
    description="SUPER ADMIN: MCP orqali ustozlar va adminlar bajargan oxirgi amallar va rad etilgan urinishlar tarixini qaytaradi.",
    min_role='super_admin',
    input_schema={
        'type': 'object',
        'properties': {
            'status': {'type': 'string', 'description': 'ok, denied, error (ixtiyoriy)'},
            'tool_name': {'type': 'string', 'description': 'Tool nomi bo‘yicha filtr (ixtiyoriy)'},
            'limit': {'type': 'integer', 'description': 'Natijalar soni (standart: 30, maks: 100)', 'default': 30},
        },
    },
)
def tool_get_mcp_audit_logs(status: str | None = None, tool_name: str | None = None, limit: int = 30):
    from .models import MCPAuditLog

    qs = MCPAuditLog.objects.order_by('-created_at')
    if status:
        qs = qs.filter(status=status.strip().lower())
    if tool_name:
        qs = qs.filter(tool_name=tool_name.strip())

    rows = [
        {
            'time': log.created_at.isoformat(),
            'actor': log.actor_label,
            'role_scope': log.role_scope,
            'tool_name': log.tool_name,
            'status': log.status,
            'error_message': log.error_message,
            'arguments': log.arguments_summary[:240],
        }
        for log in qs[:max(1, min(int(limit or 30), 100))]
    ]
    return {'count': len(rows), 'logs': rows}


@registry.tool(
    name='approve_exam',
    description="SUPER ADMIN: Qoralama testni avval QA tekshiruvidan o'tkazadi; 0 ta xato bo'lsa tasdiqlab o'quvchilarga ochadi (is_active=True).",
    min_role='super_admin',
    input_schema={
        'type': 'object',
        'properties': {
            'exam_slug': {'type': 'string', 'description': 'Tasdiqlanadigan imtihon slugi'},
        },
        'required': ['exam_slug'],
    },
)
def tool_approve_exam(exam_slug: str):
    from django.utils import timezone
    from admin_panel.views import validate_exam_qa

    exam = Exam.objects.prefetch_related('sections__questions').filter(slug=exam_slug).first()
    if not exam:
        return {'error': f'Imtihon topilmadi: {exam_slug}'}

    qa = validate_exam_qa(exam)
    if not qa['is_ready']:
        return {
            'approved': False,
            'error': 'QA tekshiruvida xatolar topildi, avval ularni tuzating.',
            'issues': qa['issues'],
            'warnings': qa['warnings'],
        }

    actor = get_current_mcp_actor()
    approver = actor.label if actor else 'Super Admin MCP'
    meta = dict(exam.meta_json or {})
    meta['approved_by'] = approver
    meta['approved_at'] = timezone.now().isoformat()
    exam.is_active = True
    exam.meta_json = meta
    exam.save(update_fields=['is_active', 'meta_json', 'updated_at'])

    return {
        'approved': True,
        'slug': exam.slug,
        'title': exam.title,
        'is_active': True,
        'approved_by': approver,
        'warnings': qa['warnings'],
    }
