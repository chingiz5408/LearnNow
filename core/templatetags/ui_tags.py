import re

from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe

from notifications.models import Notification

register = template.Library()


@register.filter(name='highlight_text')
def highlight_text(text, ai_raw):
    """
    O'quvchi matnidagi xato qismlarni qizil (ai-hl-error) va yaxshi so'z/iboralarni
    yashil (ai-hl-good) rangda xavfsiz (XSS-safe) ajratib ko'rsatadi.
    """
    source = str(text or '')
    if not source or not isinstance(ai_raw, dict):
        return escape(source)

    spans = []
    # 1. Xatolar (qizil — ustuvor)
    for m in ai_raw.get('mistakes') or []:
        if not isinstance(m, dict):
            continue
        phrase = str(m.get('phrase') or '').strip()
        if len(phrase) < 2:
            continue
        correction = str(m.get('correction') or '').strip()
        reason = str(m.get('reason') or '').strip()
        tip_parts = []
        if correction:
            tip_parts.append(f"To'g'ri: {correction}")
        if reason:
            tip_parts.append(reason)
        tip = ' — '.join(tip_parts) or 'Xato'
        for match in re.finditer(re.escape(phrase), source, flags=re.IGNORECASE):
            spans.append((match.start(), match.end(), 'error', tip))

    # 2. Yaxshi ishlatilgan so'z/iboralar (yashil)
    for g in ai_raw.get('good_phrases') or []:
        if isinstance(g, dict):
            phrase = str(g.get('phrase') or '').strip()
            reason = str(g.get('reason') or '').strip() or 'Yaxshi ibora'
        elif isinstance(g, str):
            phrase = g.strip()
            reason = 'Yaxshi ibora'
        else:
            continue
        if len(phrase) < 2:
            continue
        for match in re.finditer(re.escape(phrase), source, flags=re.IGNORECASE):
            spans.append((match.start(), match.end(), 'good', reason))

    if not spans:
        return escape(source)

    # Uzunroq va qizil (error) ustuvor bo'lsin, ustma-ust tushadiganlarini chiqarib tashlaymiz
    spans.sort(key=lambda s: (s[0], 0 if s[2] == 'error' else 1, -(s[1] - s[0])))
    accepted_spans = []
    last_end = 0
    for start, end, kind, tip in spans:
        if start >= last_end:
            accepted_spans.append((start, end, kind, tip))
            last_end = end

    parts = []
    cursor = 0
    for start, end, kind, tip in accepted_spans:
        if start > cursor:
            parts.append(escape(source[cursor:start]))
        css_cls = 'ai-hl-error' if kind == 'error' else 'ai-hl-good'
        parts.append(
            f'<mark class="{css_cls}" title="{escape(tip)}">{escape(source[start:end])}</mark>'
        )
        cursor = end
    if cursor < len(source):
        parts.append(escape(source[cursor:]))

    return mark_safe(''.join(parts))


@register.filter(name='render_inline_gaps')
def render_inline_gaps(paragraph, questions):
    """
    CEFR Reading Part 1 matnidagi `(1) _____` ko'rinishidagi bo'sh joylarni
    raqamlangan inline `<input>` maydonlariga almashtiradi (XSS-safe).
    """
    text = str(paragraph or '')
    if not text:
        return ''

    q_by_order = {}
    for idx, q in enumerate(questions or [], start=1):
        q_by_order[getattr(q, 'order_no', idx)] = q

    pattern = re.compile(r'\((\d+)\)\s*_{2,}')
    parts = []
    cursor = 0
    for match in pattern.finditer(text):
        start, end = match.span()
        num = int(match.group(1))
        if start > cursor:
            parts.append(escape(text[cursor:start]))

        q = q_by_order.get(num)
        if q is not None:
            q_id = escape(str(q.id))
            parts.append(
                f'<span class="inline-gap-wrap">'
                f'<span class="inline-gap-num">{num}</span>'
                f'<input class="inline-gap-input" type="text" name="q_{q_id}" '
                f'data-track-answer autocomplete="off" spellcheck="false" '
                f'placeholder="..." aria-label="Savol {num}">'
                f'</span>'
            )
        else:
            parts.append(escape(text[start:end]))
        cursor = end

    if cursor < len(text):
        parts.append(escape(text[cursor:]))

    return mark_safe(''.join(parts))


@register.inclusion_tag('components/sidebar.html', takes_context=True)
def app_sidebar(context):
    """Asosiy sidebar komponenti."""
    return {
        'request': context.get('request'),
        'user': context.get('user'),
    }


@register.inclusion_tag('components/topbar.html', takes_context=True)
def app_topbar(context, title='Dashboard'):
    """Yuqori topbar komponenti."""
    user = context.get('user')
    notifications = []
    unread_count = 0
    if user and getattr(user, 'is_authenticated', False):
        notifications = list(Notification.objects.filter(user=user).order_by('-created_at')[:5])
        unread_count = Notification.objects.filter(user=user, is_read=False).count()
    return {
        'request': context.get('request'),
        'user': user,
        'title': title,
        'notifications': notifications,
        'unread_count': unread_count,
    }


@register.inclusion_tag('components/mobile_bottom_nav.html', takes_context=True)
def app_bottom_nav(context):
    """Mobil pastki navigatsiya komponenti."""
    return {
        'request': context.get('request'),
        'user': context.get('user'),
    }


@register.inclusion_tag('components/footer.html', takes_context=True)
def app_footer(context):
    """Footer komponenti."""
    return {
        'request': context.get('request'),
    }


@register.inclusion_tag('components/modals.html', takes_context=True)
def app_modals(context):
    """Umumiy modal va toast komponentlari."""
    return {
        'request': context.get('request'),
        'user': context.get('user'),
    }


@register.inclusion_tag('components/tariff_modal.html', takes_context=True)
def app_tariff_modal(context):
    """Platformaga kirganda 1 marta chiqadigan katta tarif tanlash modali."""
    request = context.get('request')
    user = context.get('user')
    if not request or not user or not getattr(user, 'is_authenticated', False):
        return {'show_tariff_modal': False}

    show = bool(request.session.pop('show_tariff_modal', False))
    just_registered = bool(request.session.pop('just_registered_bonus', False))
    if not show:
        return {'show_tariff_modal': False}

    from billing.models import CoinPackage, ensure_default_packages

    packages = list(CoinPackage.objects.filter(is_active=True).order_by('order', 'price_uzs'))
    if not packages:
        packages = ensure_default_packages()
    return {
        'show_tariff_modal': True,
        'just_registered_bonus': just_registered,
        'tariff_packages': packages,
        'request': request,
    }


@register.simple_tag
def get_admin_dashboard_stats():
    """Superuser Django Admin bosh sahifasi uchun to'liq moliya, tanga iqtisodiyoti va KPI statistikasi."""
    from datetime import timedelta

    from django.contrib.auth import get_user_model
    from django.db.models import Avg, Count, Sum
    from django.utils import timezone

    from billing.models import CoinOrder, CoinPackage, CoinTransaction
    from exams.models import Exam, ExamAttempt, Question

    def fmt(val):
        return f'{int(val or 0):,}'.replace(',', ' ')

    User = get_user_model()
    now = timezone.localtime()
    today = now.date()
    month_start = today.replace(day=1)

    users_total = User.objects.count()
    tg_users = User.objects.filter(telegram_id__isnull=False).count()
    google_users = User.objects.filter(google_id__isnull=False).count()
    total_coins = User.objects.aggregate(s=Sum('coins'))['s'] or 0

    active_exams = Exam.objects.filter(is_active=True).count()
    total_questions = Question.objects.count()

    attempts_total = ExamAttempt.objects.count()
    avg_score = ExamAttempt.objects.filter(score_pct__isnull=False).aggregate(a=Avg('score_pct'))['a']

    paid_orders = CoinOrder.objects.filter(status=CoinOrder.Status.PAID)
    pending_orders_count = CoinOrder.objects.filter(status=CoinOrder.Status.PENDING).count()
    revenue_uzs = paid_orders.aggregate(s=Sum('amount_uzs'))['s'] or 0
    today_revenue_uzs = paid_orders.filter(paid_at__date=today).aggregate(s=Sum('amount_uzs'))['s'] or 0
    month_revenue_uzs = paid_orders.filter(paid_at__date__gte=month_start).aggregate(s=Sum('amount_uzs'))['s'] or 0

    # Tanga iqtisodiyoti
    coins_purchased = (
        CoinTransaction.objects.filter(kind=CoinTransaction.Kind.PURCHASE).aggregate(s=Sum('amount'))['s'] or 0
    )
    coins_bonus = (
        CoinTransaction.objects.filter(kind=CoinTransaction.Kind.BONUS).aggregate(s=Sum('amount'))['s'] or 0
    )
    coins_spent_raw = (
        CoinTransaction.objects.filter(kind=CoinTransaction.Kind.SPEND).aggregate(s=Sum('amount'))['s'] or 0
    )
    coins_spent = abs(int(coins_spent_raw))

    # Oxirgi 7 kunlik tushum grafigi
    rev_bars = []
    max_rev = 1
    for offset in range(6, -1, -1):
        day = today - timedelta(days=offset)
        day_rev = int(paid_orders.filter(paid_at__date=day).aggregate(s=Sum('amount_uzs'))['s'] or 0)
        day_cnt = paid_orders.filter(paid_at__date=day).count()
        if day_rev > max_rev:
            max_rev = day_rev
        rev_bars.append({
            'label': day.strftime('%d.%m'),
            'is_today': offset == 0,
            'amount': day_rev,
            'amount_short': f'{day_rev // 1000}k' if day_rev >= 1000 else str(day_rev),
            'count': day_cnt,
        })
    for b in rev_bars:
        b['height_pct'] = max(10, int((b['amount'] / max_rev) * 100)) if b['amount'] else 6

    # Tariflar bo'yicha sotuvlar
    package_stats = []
    for pkg in CoinPackage.objects.all().order_by('order', 'price_uzs'):
        agg = paid_orders.filter(package=pkg).aggregate(cnt=Count('id'), total=Sum('amount_uzs'))
        package_stats.append({
            'name': pkg.name,
            'price_fmt': pkg.price_formatted,
            'coins_fmt': pkg.coins_formatted,
            'sold_count': agg['cnt'] or 0,
            'revenue_fmt': fmt(agg['total'] or 0),
        })

    # To'lov tizimlari bo'yicha (Click / Payme / Sandbox)
    provider_rows = []
    for prov_code, prov_label in CoinOrder.Provider.choices:
        agg = paid_orders.filter(provider=prov_code).aggregate(cnt=Count('id'), total=Sum('amount_uzs'))
        if (agg['cnt'] or 0) > 0:
            provider_rows.append({
                'label': prov_label,
                'count': agg['cnt'],
                'revenue_fmt': fmt(agg['total']),
            })

    recent_orders = list(CoinOrder.objects.select_related('user', 'package').order_by('-created_at')[:6])
    recent_txs = list(CoinTransaction.objects.select_related('user').order_by('-created_at')[:6])

    # Ustozlar / Test tuzuvchilar kesimida hisobot (kim nechta test tuzdi va necha marta ishlandi)
    exams_with_stats = list(
        Exam.objects.select_related('created_by')
        .annotate(
            att_count=Count('attempts', distinct=True),
            stu_count=Count('attempts__user', distinct=True),
        )
        .order_by('-att_count', 'title')
    )
    author_map = {}
    for ex in exams_with_stats:
        if ex.created_by:
            akey = str(ex.created_by_id)
            aname = ex.created_by.full_name or ex.created_by.username
            arole = ex.created_by.get_role_display()
            a_id = str(ex.created_by_id)
        else:
            akey = '__system__'
            aname = 'Tizim / Asosiy baza'
            arole = 'Standart'
            a_id = ''
        bucket = author_map.setdefault(akey, {
            'author_id': a_id,
            'name': aname,
            'role': arole,
            'exams_count': 0,
            'active_count': 0,
            'attempts_count': 0,
            'exam_ids': [],
        })
        bucket['exams_count'] += 1
        if ex.is_active:
            bucket['active_count'] += 1
        bucket['attempts_count'] += ex.att_count
        bucket['exam_ids'].append(ex.id)

    author_stats = []
    for bucket in sorted(author_map.values(), key=lambda x: (-x['attempts_count'], -x['exams_count'])):
        unique_students = (
            ExamAttempt.objects.filter(exam_id__in=bucket['exam_ids'])
            .values('user_id')
            .distinct()
            .count()
        )
        bucket['unique_students'] = unique_students
        author_stats.append(bucket)

    # Har bir test bo'yicha: muallif, necha marta ishlandi va kimlar ishladi
    exam_usage_rows = []
    for ex in exams_with_stats[:12]:
        recent_users_qs = (
            ExamAttempt.objects.filter(exam=ex)
            .select_related('user')
            .order_by('-submitted_at', '-created_at')
        )
        seen_uids = set()
        taker_names = []
        for att in recent_users_qs:
            if att.user_id not in seen_uids:
                seen_uids.add(att.user_id)
                taker_names.append(att.user.full_name or att.user.username)
                if len(taker_names) >= 3:
                    break
        extra_takers = max(0, (ex.stu_count or 0) - len(taker_names))
        exam_usage_rows.append({
            'id': ex.id,
            'title': ex.title,
            'family': ex.get_exam_family_display(),
            'author': (ex.created_by.full_name or ex.created_by.username) if ex.created_by else 'Tizim / Baza',
            'attempts_count': ex.att_count or 0,
            'students_count': ex.stu_count or 0,
            'takers_preview': ', '.join(taker_names) + (f' +{extra_takers}' if extra_takers else ''),
        })

    return {
        'users_total': users_total,
        'tg_users': tg_users,
        'google_users': google_users,
        'total_coins': fmt(total_coins),
        'coins_purchased': fmt(coins_purchased),
        'coins_bonus': fmt(coins_bonus),
        'coins_spent': fmt(coins_spent),
        'active_exams': active_exams,
        'total_questions': fmt(total_questions),
        'attempts_total': attempts_total,
        'avg_score': round(float(avg_score), 1) if avg_score is not None else 0,
        'paid_orders_count': paid_orders.count(),
        'pending_orders_count': pending_orders_count,
        'revenue_uzs': fmt(revenue_uzs),
        'today_revenue_uzs': fmt(today_revenue_uzs),
        'month_revenue_uzs': fmt(month_revenue_uzs),
        'rev_bars': rev_bars,
        'package_stats': package_stats,
        'provider_rows': provider_rows,
        'recent_orders': recent_orders,
        'recent_txs': recent_txs,
        'author_stats': author_stats,
        'exam_usage_rows': exam_usage_rows,
    }
