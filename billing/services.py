import base64
import hashlib
import os
from urllib.parse import urlencode

from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils import timezone

from .models import CoinOrder, CoinTransaction

User = get_user_model()


class InsufficientCoinsError(Exception):
    """Foydalanuvchi balansida tanga yetarli bo'lmaganda ko'tariladi."""

    def __init__(self, required: int, available: int):
        self.required = required
        self.available = available
        super().__init__(f'Kerak: {required} tanga, mavjud: {available} tanga')


def is_sandbox_mode() -> bool:
    """Real merchant kalitlari kiritilmagan bo'lsa yoki PAYMENT_SANDBOX=True bo'lsa test rejimi."""
    env_flag = os.environ.get('PAYMENT_SANDBOX', '').strip().lower()
    if env_flag in ('0', 'false', 'no', 'off'):
        return False
    if env_flag in ('1', 'true', 'yes', 'on'):
        return True
    return bool(settings.DEBUG)


def is_click_configured() -> bool:
    return bool(
        os.environ.get('CLICK_SERVICE_ID', '').strip()
        and os.environ.get('CLICK_MERCHANT_ID', '').strip()
        and os.environ.get('CLICK_SECRET_KEY', '').strip()
    )


def is_payme_configured() -> bool:
    return bool(
        os.environ.get('PAYME_MERCHANT_ID', '').strip()
        and os.environ.get('PAYME_SECRET_KEY', '').strip()
    )


def credit_coins(
    user,
    amount: int,
    kind: str = CoinTransaction.Kind.PURCHASE,
    description: str = '',
    idempotency_key: str | None = None,
    package=None,
    order=None,
    reference_id: str = '',
) -> CoinTransaction:
    """Foydalanuvchi balansiga atomar va idempotent tarzda tanga qo'shadi."""
    if amount <= 0:
        raise ValueError("Qo'shiladigan tanga musbat bo'lishi kerak.")

    with transaction.atomic():
        if idempotency_key:
            existing = CoinTransaction.objects.filter(idempotency_key=idempotency_key).first()
            if existing:
                return existing

        locked_user = User.objects.select_for_update().get(pk=user.pk)
        locked_user.coins += amount
        locked_user.save(update_fields=['coins', 'updated_at'])
        user.coins = locked_user.coins

        return CoinTransaction.objects.create(
            user=locked_user,
            kind=kind,
            amount=amount,
            balance_after=locked_user.coins,
            package=package,
            order=order,
            idempotency_key=idempotency_key,
            reference_id=str(reference_id or ''),
            description=description,
        )


def debit_coins(
    user,
    amount: int,
    description: str = '',
    idempotency_key: str | None = None,
    reference_id: str = '',
) -> CoinTransaction | None:
    """Foydalanuvchi balansidan atomar va idempotent tarzda tanga yechadi."""
    if amount <= 0:
        return None

    with transaction.atomic():
        if idempotency_key:
            existing = CoinTransaction.objects.filter(idempotency_key=idempotency_key).first()
            if existing:
                return existing

        locked_user = User.objects.select_for_update().get(pk=user.pk)
        if locked_user.coins < amount:
            raise InsufficientCoinsError(required=amount, available=locked_user.coins)

        locked_user.coins -= amount
        locked_user.save(update_fields=['coins', 'updated_at'])
        user.coins = locked_user.coins

        return CoinTransaction.objects.create(
            user=locked_user,
            kind=CoinTransaction.Kind.SPEND,
            amount=-amount,
            balance_after=locked_user.coins,
            idempotency_key=idempotency_key,
            reference_id=str(reference_id or ''),
            description=description,
        )


def refund_coins(
    user,
    amount: int,
    description: str = '',
    idempotency_key: str | None = None,
    order=None,
    reference_id: str = '',
) -> CoinTransaction:
    """Yechilgan tangani atomar tarzda qaytaradi."""
    return credit_coins(
        user=user,
        amount=amount,
        kind=CoinTransaction.Kind.REFUND,
        description=description or 'Tanga qaytarildi',
        idempotency_key=idempotency_key,
        order=order,
        reference_id=reference_id,
    )


def complete_order(
    order: CoinOrder,
    provider: str = CoinOrder.Provider.CLICK,
    external_id: str = '',
    payload: dict | None = None,
) -> tuple[CoinOrder, CoinTransaction]:
    """
    Buyurtmani PAID holatiga o'tkazadi va tangalarni foydalanuvchi hisobiga avtomatik tushiradi.
    Idempotent: qayta chaqirilsa ham tanga 2 marta qo'shilmaydi.
    """
    idem_key = f'order_paid:{order.id}'
    with transaction.atomic():
        locked_order = CoinOrder.objects.select_for_update().select_related('user', 'package').get(pk=order.pk)
        if locked_order.status == CoinOrder.Status.PAID:
            tx = CoinTransaction.objects.filter(idempotency_key=idem_key).first()
            return locked_order, tx

        locked_order.status = CoinOrder.Status.PAID
        locked_order.provider = provider
        if external_id:
            locked_order.external_id = str(external_id)
        if payload:
            locked_order.provider_payload = payload
        locked_order.paid_at = timezone.now()
        locked_order.save(update_fields=['status', 'provider', 'external_id', 'provider_payload', 'paid_at', 'updated_at'])

        tx = credit_coins(
            user=locked_order.user,
            amount=locked_order.coins,
            kind=CoinTransaction.Kind.PURCHASE,
            description=f"«{locked_order.package.name}» tarifi ({locked_order.coins_formatted} tanga — {locked_order.get_provider_display()})",
            idempotency_key=idem_key,
            package=locked_order.package,
            order=locked_order,
            reference_id=str(locked_order.id),
        )
        return locked_order, tx


# ==========================================================================
# CLICK (PREPARE + COMPLETE) VA PAYME INTEGRATSIYA YORDAMCHILARI
# ==========================================================================

def build_click_checkout_url(order: CoinOrder, return_url: str = '') -> str:
    """Click to'lov sahifasiga yo'naltirish URL manzilini yasaydi."""
    params = {
        'service_id': os.environ.get('CLICK_SERVICE_ID', ''),
        'merchant_id': os.environ.get('CLICK_MERCHANT_ID', ''),
        'amount': str(order.amount_uzs),
        'transaction_param': str(order.id),
    }
    if return_url:
        params['return_url'] = return_url
    return f'https://my.click.uz/services/pay?{urlencode(params)}'


def build_payme_checkout_url(order: CoinOrder, return_url: str = '') -> str:
    """Payme to'lov sahifasi uchun Base64 checkout URL yasaydi (summa tiyinda)."""
    merchant_id = os.environ.get('PAYME_MERCHANT_ID', '')
    amount_tiyin = int(order.amount_uzs) * 100
    raw = f'm={merchant_id};ac.order_id={order.id};a={amount_tiyin}'
    if return_url:
        raw += f';c={return_url}'
    encoded = base64.b64encode(raw.encode('utf-8')).decode('ascii')
    return f'https://checkout.paycom.uz/{encoded}'


def verify_click_signature(
    click_trans_id: str,
    service_id: str,
    merchant_trans_id: str,
    amount: str,
    action: str,
    sign_time: str,
    sign_string: str,
    merchant_prepare_id: str = '',
) -> bool:
    """Click rasmiy MD5 imzosini tekshiradi (action=0 Prepare, action=1 Complete)."""
    secret_key = os.environ.get('CLICK_SECRET_KEY', '').strip()
    if not secret_key:
        return False
    if str(action) == '1':
        raw = f'{click_trans_id}{service_id}{secret_key}{merchant_trans_id}{merchant_prepare_id}{amount}{action}{sign_time}'
    else:
        raw = f'{click_trans_id}{service_id}{secret_key}{merchant_trans_id}{amount}{action}{sign_time}'
    expected = hashlib.md5(raw.encode('utf-8')).hexdigest()
    return expected.lower() == str(sign_string or '').strip().lower()
