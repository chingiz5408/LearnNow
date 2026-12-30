import json
import os
import urllib.error
import urllib.request
from urllib.parse import urlencode

from django.contrib.auth import get_user_model
from django.utils.text import slugify

from billing.models import grant_welcome_bonus

User = get_user_model()

GOOGLE_AUTH_URL = 'https://accounts.google.com/o/oauth2/v2/auth'
GOOGLE_TOKEN_URL = 'https://oauth2.googleapis.com/token'
GOOGLE_USERINFO_URL = 'https://openidconnect.googleapis.com/v1/userinfo'


class GoogleAuthError(Exception):
    """Google OAuth 2.0 jarayonida xatolik yuz berganda."""


def get_google_client_id() -> str:
    return os.environ.get('GOOGLE_CLIENT_ID', '').strip()


def get_google_client_secret() -> str:
    return os.environ.get('GOOGLE_CLIENT_SECRET', '').strip()


def get_google_redirect_uri(default_uri: str = '') -> str:
    return os.environ.get('GOOGLE_REDIRECT_URI', '').strip() or default_uri


def is_google_configured() -> bool:
    return bool(get_google_client_id() and get_google_client_secret())


def build_google_authorize_url(redirect_uri: str, state: str) -> str:
    params = {
        'client_id': get_google_client_id(),
        'redirect_uri': redirect_uri,
        'response_type': 'code',
        'scope': 'openid email profile',
        'state': state,
        'access_type': 'online',
        'prompt': 'select_account',
    }
    return f'{GOOGLE_AUTH_URL}?{urlencode(params)}'


def exchange_google_code(code: str, redirect_uri: str) -> dict:
    """Authorization code ni access_token ga almashtiradi va userinfo ni oladi."""
    token_data = urlencode({
        'code': code,
        'client_id': get_google_client_id(),
        'client_secret': get_google_client_secret(),
        'redirect_uri': redirect_uri,
        'grant_type': 'authorization_code',
    }).encode('utf-8')

    req = urllib.request.Request(
        GOOGLE_TOKEN_URL,
        data=token_data,
        headers={'Content-Type': 'application/x-www-form-urlencoded'},
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            tokens = json.loads(resp.read().decode('utf-8'))
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as exc:
        raise GoogleAuthError(f'Google token olishda xatolik: {exc}') from exc

    access_token = tokens.get('access_token')
    if not access_token:
        raise GoogleAuthError('Google access_token qaytarmadi.')

    info_req = urllib.request.Request(
        GOOGLE_USERINFO_URL,
        headers={'Authorization': f'Bearer {access_token}'},
        method='GET',
    )
    try:
        with urllib.request.urlopen(info_req, timeout=12) as resp:
            profile = json.loads(resp.read().decode('utf-8'))
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as exc:
        raise GoogleAuthError(f'Google profilini olishda xatolik: {exc}') from exc

    google_id = str(profile.get('sub') or '').strip()
    if not google_id:
        raise GoogleAuthError('Google foydalanuvchi ID (sub) topilmadi.')

    return {
        'google_id': google_id,
        'email': str(profile.get('email') or '').strip().lower(),
        'email_verified': bool(profile.get('email_verified')),
        'full_name': str(profile.get('name') or '').strip(),
        'photo_url': str(profile.get('picture') or '').strip(),
    }


def _unique_username(seed: str) -> str:
    base = slugify(seed or 'google_user').replace('-', '_')[:28] or 'google_user'
    candidate = base
    idx = 1
    while User.objects.filter(username=candidate).exists():
        candidate = f'{base[:24]}_{idx}'
        idx += 1
    return candidate


def _unique_handle(seed: str) -> str:
    base = slugify(seed or 'google_user').replace('-', '_')[:40] or 'google_user'
    candidate = f'@{base}'
    idx = 1
    while User.objects.filter(handle=candidate).exists():
        candidate = f'@{base[:35]}_{idx}'
        idx += 1
    return candidate


def get_or_create_google_user(g_user: dict):
    """
    Google sub (google_id) yoki tasdiqlangan email bo'yicha foydalanuvchini topadi,
    yoki yangi hisob yaratib faqat 1 marta 100 ta boshlang'ich tanga beradi.
    """
    google_id = str(g_user['google_id']).strip()
    email = str(g_user.get('email') or '').strip().lower()
    email_verified = bool(g_user.get('email_verified'))
    full_name = str(g_user.get('full_name') or '').strip() or (email.split('@')[0] if email else 'Google User')
    photo_url = str(g_user.get('photo_url') or '').strip()

    user = User.objects.filter(google_id=google_id).first()
    if not user and email and email_verified:
        user = User.objects.filter(email__iexact=email).first()

    if user:
        changed = []
        if not user.google_id:
            user.google_id = google_id[:64]
            changed.append('google_id')
        if photo_url and not user.avatar_photo:
            user.avatar_photo = photo_url[:500]
            changed.append('avatar_photo')
        if changed:
            changed.append('updated_at')
            user.save(update_fields=changed)
        return user, False

    seed = email.split('@')[0] if email else full_name
    safe_email = email if (email and not User.objects.filter(email__iexact=email).exists()) else None
    user = User.objects.create(
        username=_unique_username(seed),
        full_name=full_name[:120],
        handle=_unique_handle(seed),
        email=safe_email,
        google_id=google_id[:64],
        avatar_photo=photo_url[:500] if photo_url else None,
        coins=100,
    )
    user.set_unusable_password()
    user.save(update_fields=['password'])
    grant_welcome_bonus(user, amount=100)
    return user, True
