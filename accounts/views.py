import json
import os
import secrets

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden, JsonResponse
from django.middleware.csrf import get_token
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from billing.models import grant_welcome_bonus

from .forms import CustomPasswordChangeForm, LoginForm, ProfileUpdateForm, RegisterForm
from .google_auth import (
    GoogleAuthError,
    build_google_authorize_url,
    exchange_google_code,
    get_google_redirect_uri,
    get_or_create_google_user,
    is_google_configured,
)
from .telegram_auth import (
    TelegramAuthError,
    get_or_create_telegram_user,
    get_telegram_bot_token,
    get_telegram_webapp_url,
    normalize_phone,
    telegram_api_call,
    verify_telegram_init_data,
)

User = get_user_model()


def login_view(request):
    """Login sahifasi."""
    if request.user.is_authenticated:
        return redirect('exams:dashboard')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        request.session['show_tariff_modal'] = True
        next_url = request.POST.get('next') or request.GET.get('next') or ''
        if next_url and url_has_allowed_host_and_scheme(
            url=next_url,
            allowed_hosts={request.get_host()},
            require_https=request.is_secure(),
        ):
            return redirect(next_url)
        return redirect('exams:dashboard')
    return render(request, 'accounts/login.html', {'page_title': 'Kirish', 'form': form})


def register_view(request):
    """Ro'yxatdan o'tish sahifasi — 100 ta bonus tanga va tarif tanlash bosqichi."""
    if request.user.is_authenticated:
        return redirect('exams:dashboard')
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        grant_welcome_bonus(user, amount=100)
        login(request, user)
        request.session['show_tariff_modal'] = True
        request.session['just_registered_bonus'] = True
        return redirect('exams:dashboard')
    return render(request, 'accounts/register.html', {'page_title': "Ro'yxatdan o'tish", 'form': form})


@require_POST
def logout_view(request):
    """Chiqish (faqat POST)."""
    logout(request)
    return redirect('accounts:login')


@login_required
def profile_view(request):
    """Foydalanuvchi profili / hisob sozlamalari sahifasi."""
    attempts_count = request.user.exam_attempts.count()
    form = ProfileUpdateForm(instance=request.user)
    return render(request, 'accounts/profile.html', {
        'page_title': 'Hisob',
        'attempts_count': attempts_count,
        'form': form,
    })


@login_required
@require_POST
def profile_update_view(request):
    """Profil ma'lumotlarini validatsiya bilan yangilash."""
    form = ProfileUpdateForm(request.POST, instance=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, "Profil ma'lumotlari muvaffaqiyatli yangilandi.")
        return redirect('accounts:profile')

    attempts_count = request.user.exam_attempts.count()
    return render(request, 'accounts/profile.html', {
        'page_title': 'Hisob',
        'attempts_count': attempts_count,
        'form': form,
    }, status=400)


@login_required
def password_change_view(request):
    """Parolni o'zgartirish."""
    form = CustomPasswordChangeForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, "Parolingiz muvaffaqiyatli o'zgartirildi.")
        return redirect('accounts:profile')
    return render(request, 'accounts/password_change.html', {
        'page_title': "Parolni o'zgartirish",
        'form': form,
    })


# ==========================================================================
# TELEGRAM MINI APP (WEBAPP) AVTORIZATSIYA, TELEFON RAQAM VA BOT WEBHOOK
# ==========================================================================

def telegram_app_view(request):
    """Telegram Mini App (WebApp) kirish oynasi."""
    return render(request, 'accounts/telegram_app.html', {
        'is_debug': bool(settings.DEBUG),
        'bot_configured': bool(get_telegram_bot_token()),
    })


@require_POST
def telegram_auth_view(request):
    """Telegram WebApp initData (HMAC-SHA256) orqali kirish / ro'yxatdan o'tish."""
    try:
        body = json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return JsonResponse({'ok': False, 'error': 'Noto‘g‘ri JSON.'}, status=400)

    init_data = str(body.get('initData') or '').strip()
    phone = str(body.get('phone') or '').strip()

    if body.get('demo') and settings.DEBUG:
        raw_id = body.get('telegram_id')
        try:
            tg_id = int(raw_id)
        except (TypeError, ValueError):
            return JsonResponse({'ok': False, 'error': 'Telegram ID raqam bo‘lishi kerak.'}, status=400)
        tg_user = {
            'telegram_id': tg_id,
            'username': str(body.get('username') or '').strip().lstrip('@'),
            'full_name': str(body.get('full_name') or '').strip() or f'Telegram User {tg_id}',
            'photo_url': '',
        }
    else:
        try:
            tg_user = verify_telegram_init_data(init_data)
        except TelegramAuthError as exc:
            return JsonResponse({'ok': False, 'error': str(exc)}, status=403)

    user, created = get_or_create_telegram_user(tg_user, phone=phone)
    login(request, user, backend='django.contrib.auth.backends.ModelBackend')
    request.session['show_tariff_modal'] = True
    if created:
        request.session['just_registered_bonus'] = True

    return JsonResponse({
        'ok': True,
        'created': created,
        'has_phone': bool(user.phone),
        'csrf_token': get_token(request),
        'user': {
            'full_name': user.full_name,
            'telegram_id': user.telegram_id,
            'telegram_username': user.telegram_username,
            'phone': user.phone or '',
            'coins': user.coins,
        },
        'redirect_url': reverse('exams:dashboard'),
    })


@login_required
@require_POST
def telegram_phone_view(request):
    """Telegram Mini App dan olingan telefon raqamni foydalanuvchi profiliga saqlaydi."""
    try:
        body = json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return JsonResponse({'ok': False, 'error': 'Noto‘g‘ri JSON.'}, status=400)

    phone = normalize_phone(body.get('phone', ''))
    if len(phone) < 9:
        return JsonResponse({'ok': False, 'error': 'Telefon raqam noto‘g‘ri.'}, status=400)

    if User.objects.filter(phone=phone).exclude(pk=request.user.pk).exists():
        return JsonResponse({'ok': False, 'error': 'Bu telefon raqam boshqa hisobga ulangan.'}, status=409)

    request.user.phone = phone
    request.user.save(update_fields=['phone', 'updated_at'])
    return JsonResponse({
        'ok': True,
        'phone': request.user.phone,
        'redirect_url': reverse('exams:dashboard'),
    })


@csrf_exempt
@require_POST
def telegram_webhook_view(request):
    """
    Telegram Bot webhook:
    - /start -> "Ilovani ochish" WebApp tugmasini yuboradi.
    - contact -> foydalanuvchi ulashgan tasdiqlangan telefon raqamni bazaga saqlaydi.
    """
    expected_secret = os.environ.get('TELEGRAM_WEBHOOK_SECRET', '').strip()
    if expected_secret:
        received_secret = request.headers.get('X-Telegram-Bot-Api-Secret-Token', '')
        if received_secret != expected_secret:
            return HttpResponseForbidden('Invalid webhook secret')

    try:
        update = json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return JsonResponse({'ok': False}, status=400)

    message = update.get('message') or {}
    chat = message.get('chat') or {}
    chat_id = chat.get('id')
    sender = message.get('from') or {}
    sender_id = sender.get('id')

    # 1. Tasdiqlangan telefon raqam (contact) kelsa bazaga saqlaymiz
    contact = message.get('contact')
    if contact and contact.get('phone_number'):
        contact_tg_id = contact.get('user_id') or sender_id
        phone = normalize_phone(contact.get('phone_number'))
        if contact_tg_id and phone:
            user = User.objects.filter(telegram_id=int(contact_tg_id)).first()
            if user and not User.objects.filter(phone=phone).exclude(pk=user.pk).exists():
                user.phone = phone
                user.save(update_fields=['phone', 'updated_at'])
            elif not user:
                first_name = str(contact.get('first_name') or sender.get('first_name') or '').strip()
                last_name = str(contact.get('last_name') or sender.get('last_name') or '').strip()
                get_or_create_telegram_user({
                    'telegram_id': int(contact_tg_id),
                    'username': str(sender.get('username') or '').strip(),
                    'full_name': f'{first_name} {last_name}'.strip(),
                    'photo_url': '',
                }, phone=phone)
        if chat_id and get_telegram_bot_token():
            webapp_url = get_telegram_webapp_url() or request.build_absolute_uri(reverse('accounts:telegram_app'))
            telegram_api_call('sendMessage', {
                'chat_id': chat_id,
                'text': f"✅ Telefon raqamingiz ({phone}) saqlandi! Endi ilovani ochib imtihonlarni boshlashingiz mumkin.",
                'reply_markup': {
                    'inline_keyboard': [[
                        {'text': '🚀 EduSphere ilovasini ochish', 'web_app': {'url': webapp_url}}
                    ]]
                },
            })
        return JsonResponse({'ok': True})


# ==========================================================================
# GOOGLE OAUTH 2.0 KIRISH VA RO'YXATDAN O'TISH
# ==========================================================================

def google_login_view(request):
    """Foydalanuvchini Google OAuth 2.0 rozilik oynasiga yo'naltiradi."""
    if not is_google_configured():
        messages.warning(
            request,
            "Google orqali kirish hali sozlanmagan. .env fayliga GOOGLE_CLIENT_ID va GOOGLE_CLIENT_SECRET kiriting.",
        )
        return redirect('accounts:login')

    state = secrets.token_urlsafe(32)
    request.session['google_oauth_state'] = state
    default_cb = request.build_absolute_uri(reverse('accounts:google_callback'))
    redirect_uri = get_google_redirect_uri(default_cb)
    return redirect(build_google_authorize_url(redirect_uri=redirect_uri, state=state))


def google_callback_view(request):
    """Google OAuth 2.0 callback — kodni tekshirib foydalanuvchini tizimga kiritadi."""
    if request.GET.get('error'):
        messages.error(request, "Google orqali kirish bekor qilindi.")
        return redirect('accounts:login')

    expected_state = request.session.pop('google_oauth_state', None)
    received_state = request.GET.get('state', '')
    code = request.GET.get('code', '')

    if not expected_state or not received_state or not secrets.compare_digest(expected_state, received_state):
        messages.error(request, "Xavfsizlik tekshiruvi (state) mos kelmadi. Qayta urinib ko'ring.")
        return redirect('accounts:login')
    if not code:
        messages.error(request, "Google avtorizatsiya kodi topilmadi.")
        return redirect('accounts:login')

    default_cb = request.build_absolute_uri(reverse('accounts:google_callback'))
    redirect_uri = get_google_redirect_uri(default_cb)

    try:
        g_user = exchange_google_code(code=code, redirect_uri=redirect_uri)
    except GoogleAuthError as exc:
        messages.error(request, str(exc))
        return redirect('accounts:login')

    user, created = get_or_create_google_user(g_user)
    login(request, user, backend='django.contrib.auth.backends.ModelBackend')
    request.session['show_tariff_modal'] = True
    if created:
        request.session['just_registered_bonus'] = True
    return redirect('exams:dashboard')

    # 2. /start buyrug'i -> Ilovani ochish tugmasi
    text = str(message.get('text') or '').strip()
    if text.startswith('/start') and chat_id and get_telegram_bot_token():
        webapp_url = get_telegram_webapp_url() or request.build_absolute_uri(reverse('accounts:telegram_app'))
        telegram_api_call('sendMessage', {
            'chat_id': chat_id,
            'text': (
                "👋 <b>LearnNow</b> xalqaro til imtihonlari platformasiga xush kelibsiz!\n\n"
                "CEFR va IELTS (Listening, Reading, Writing AI, Speaking AI, Full Mock) "
                "imtihonlarini topshirish uchun quyidagi tugma orqali ilovani oching:"
            ),
            'parse_mode': 'HTML',
            'reply_markup': {
                'inline_keyboard': [[
                    {'text': '🚀 Ilovani ochish', 'web_app': {'url': webapp_url}}
                ]]
            },
        })

    return JsonResponse({'ok': True})


# ==========================================================================
# GOOGLE OAUTH 2.0 KIRISH VA RO'YXATDAN O'TISH
# ==========================================================================

def google_login_view(request):
    """Foydalanuvchini Google OAuth 2.0 rozilik oynasiga yo'naltiradi."""
    if not is_google_configured():
        messages.warning(
            request,
            "Google orqali kirish hali sozlanmagan. .env fayliga GOOGLE_CLIENT_ID va GOOGLE_CLIENT_SECRET kiriting.",
        )
        return redirect('accounts:login')

    state = secrets.token_urlsafe(32)
    request.session['google_oauth_state'] = state
    default_cb = request.build_absolute_uri(reverse('accounts:google_callback'))
    redirect_uri = get_google_redirect_uri(default_cb)
    return redirect(build_google_authorize_url(redirect_uri=redirect_uri, state=state))


def google_callback_view(request):
    """Google OAuth 2.0 callback — kodni tekshirib foydalanuvchini tizimga kiritadi."""
    if request.GET.get('error'):
        messages.error(request, "Google orqali kirish bekor qilindi.")
        return redirect('accounts:login')

    expected_state = request.session.pop('google_oauth_state', None)
    received_state = request.GET.get('state', '')
    code = request.GET.get('code', '')

    if not expected_state or not received_state or not secrets.compare_digest(expected_state, received_state):
        messages.error(request, "Xavfsizlik tekshiruvi (state) mos kelmadi. Qayta urinib ko'ring.")
        return redirect('accounts:login')
    if not code:
        messages.error(request, "Google avtorizatsiya kodi topilmadi.")
        return redirect('accounts:login')

    default_cb = request.build_absolute_uri(reverse('accounts:google_callback'))
    redirect_uri = get_google_redirect_uri(default_cb)

    try:
        g_user = exchange_google_code(code=code, redirect_uri=redirect_uri)
    except GoogleAuthError as exc:
        messages.error(request, str(exc))
        return redirect('accounts:login')

    user, created = get_or_create_google_user(g_user)
    login(request, user, backend='django.contrib.auth.backends.ModelBackend')
    request.session['show_tariff_modal'] = True
    if created:
        request.session['just_registered_bonus'] = True
    return redirect('exams:dashboard')


@login_required
@require_POST
def set_target_exam_view(request):
    """Foydalanuvchi tayyorlanayotgan asosiy imtihon yo'nalishini saqlaydi."""
    valid_tracks = {c[0] for c in User.TargetExam.choices}
    chosen = (request.POST.get('target_exam') or '').strip().lower()
    if chosen in valid_tracks:
        request.user.target_exam = chosen
        request.user.save(update_fields=['target_exam', 'updated_at'])
    next_url = request.POST.get('next') or reverse('exams:dashboard')
    return redirect(next_url)
