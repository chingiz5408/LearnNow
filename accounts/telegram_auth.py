import hashlib
import hmac
import json
import os
import re
import time
import urllib.error
import urllib.request
from urllib.parse import parse_qsl

from django.contrib.auth import get_user_model
from django.utils.text import slugify

from billing.models import grant_welcome_bonus

User = get_user_model()


class TelegramAuthError(Exception):
    """Telegram Mini App initData tekshiruvida xatolik yuz berganda."""


def get_telegram_bot_token() -> str:
    return os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()


def get_telegram_webapp_url() -> str:
    return os.environ.get('TELEGRAM_WEBAPP_URL', '').strip()


def normalize_phone(raw_phone: str) -> str:
    digits = re.sub(r'[^\d+]', '', str(raw_phone or '').strip())
    if not digits:
        return ''
    if not digits.startswith('+'):
        digits = '+' + digits
    return digits[:32]


def verify_telegram_init_data(init_data: str, bot_token: str | None = None, max_age_seconds: int = 86400) -> dict:
    """
    Telegram Mini App `window.Telegram.WebApp.initData` ma'lumotini rasmiy HMAC-SHA256
    algoritmi bilan tekshiradi va tasdiqlangan foydalanuvchi ma'lumotlarini qaytaradi.
    """
    token = (bot_token if bot_token is not None else get_telegram_bot_token()).strip()
    if not token:
        raise TelegramAuthError('TELEGRAM_BOT_TOKEN sozlanmagan.')
    if not init_data:
        raise TelegramAuthError('initData bo‘sh.')

    pairs = parse_qsl(init_data, keep_blank_values=True)
    data = dict(pairs)
    received_hash = data.pop('hash', '')
    if not received_hash:
        raise TelegramAuthError('Imzo (hash) topilmadi.')

    data_check_string = '\n'.join(f'{k}={v}' for k, v in sorted(data.items()))
    secret_key = hmac.new(b'WebAppData', token.encode('utf-8'), hashlib.sha256).digest()
    expected_hash = hmac.new(secret_key, data_check_string.encode('utf-8'), hashlib.sha256).hexdigest()

    if not hmac.compare_digest(expected_hash, received_hash):
        raise TelegramAuthError('Telegram imzosi noto‘g‘ri.')

    try:
        auth_date = int(data.get('auth_date', '0'))
    except ValueError as exc:
        raise TelegramAuthError('auth_date noto‘g‘ri.') from exc

    if max_age_seconds and (int(time.time()) - auth_date) > max_age_seconds:
        raise TelegramAuthError('Telegram sessiya muddati tugagan. Ilovani qayta oching.')

    raw_user = data.get('user', '')
    if not raw_user:
        raise TelegramAuthError('Foydalanuvchi ma’lumotlari topilmadi.')
    try:
        tg_user = json.loads(raw_user)
    except json.JSONDecodeError as exc:
        raise TelegramAuthError('Foydalanuvchi JSON noto‘g‘ri.') from exc

    tg_id = tg_user.get('id')
    if not tg_id:
        raise TelegramAuthError('Telegram ID topilmadi.')

    first_name = str(tg_user.get('first_name') or '').strip()
    last_name = str(tg_user.get('last_name') or '').strip()
    username = str(tg_user.get('username') or '').strip().lstrip('@')
    full_name = f'{first_name} {last_name}'.strip() or username or f'User {tg_id}'

    return {
        'telegram_id': int(tg_id),
        'username': username,
        'first_name': first_name,
        'last_name': last_name,
        'full_name': full_name,
        'photo_url': str(tg_user.get('photo_url') or '').strip(),
    }


def _build_unique_username(tg_id: int, tg_username: str) -> str:
    base = slugify(tg_username or f'tg_{tg_id}').replace('-', '_')[:28] or f'tg_{tg_id}'
    candidate = base
    suffix = 1
    while User.objects.filter(username=candidate).exists():
        candidate = f'{base[:24]}_{suffix}'
        suffix += 1
    return candidate


def _build_unique_handle(tg_id: int, tg_username: str) -> str:
    base = slugify(tg_username or f'tg_{tg_id}').replace('-', '_')[:40] or f'tg_{tg_id}'
    candidate = f'@{base}'
    suffix = 1
    while User.objects.filter(handle=candidate).exists():
        candidate = f'@{base[:35]}_{suffix}'
        suffix += 1
    return candidate


def get_or_create_telegram_user(tg_user: dict, phone: str = ''):
    """
    Telegram ID bo'yicha mavjud foydalanuvchini topadi yoki yangisini yaratib,
    faqat 1 marta 100 ta boshlang'ich tanga beradi.
    """
    tg_id = int(tg_user['telegram_id'])
    tg_username = str(tg_user.get('username') or '').strip().lstrip('@')
    full_name = str(tg_user.get('full_name') or '').strip() or tg_username or f'User {tg_id}'
    photo_url = str(tg_user.get('photo_url') or '').strip()
    norm_phone = normalize_phone(phone)

    user = User.objects.filter(telegram_id=tg_id).first()
    if user:
        changed = []
        if tg_username and user.telegram_username != tg_username:
            user.telegram_username = tg_username
            changed.append('telegram_username')
        if photo_url and user.avatar_photo != photo_url:
            user.avatar_photo = photo_url
            changed.append('avatar_photo')
        if norm_phone and not user.phone and not User.objects.filter(phone=norm_phone).exclude(pk=user.pk).exists():
            user.phone = norm_phone
            changed.append('phone')
        if changed:
            changed.append('updated_at')
            user.save(update_fields=changed)
        return user, False

    safe_phone = norm_phone if (norm_phone and not User.objects.filter(phone=norm_phone).exists()) else None
    username = _build_unique_username(tg_id, tg_username)
    handle = _build_unique_handle(tg_id, tg_username)

    user = User.objects.create(
        username=username,
        full_name=full_name[:120],
        handle=handle,
        phone=safe_phone,
        telegram_id=tg_id,
        telegram_username=tg_username[:64],
        avatar_photo=photo_url[:500] if photo_url else None,
        coins=100,
    )
    user.set_unusable_password()
    user.save(update_fields=['password'])
    grant_welcome_bonus(user, amount=100)
    return user, True


def telegram_api_call(method: str, payload: dict, bot_token: str | None = None) -> dict:
    """Telegram Bot API ga POST so'rov yuboradi."""
    token = (bot_token if bot_token is not None else get_telegram_bot_token()).strip()
    if not token:
        return {'ok': False, 'description': 'TELEGRAM_BOT_TOKEN sozlanmagan.'}

    url = f'https://api.telegram.org/bot{token}/{method}'
    body = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(
        url,
        data=body,
        headers={'Content-Type': 'application/json'},
        method='POST',
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as exc:
        return {'ok': False, 'description': str(exc)}
