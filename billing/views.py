import uuid

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import CoinOrder, CoinPackage, ensure_default_packages
from .services import (
    build_click_checkout_url,
    build_payme_checkout_url,
    complete_order,
    is_click_configured,
    is_payme_configured,
    is_sandbox_mode,
    verify_click_signature,
)


def _get_active_packages():
    qs = CoinPackage.objects.filter(is_active=True).order_by('order', 'price_uzs')
    if not qs.exists():
        ensure_default_packages()
        qs = CoinPackage.objects.filter(is_active=True).order_by('order', 'price_uzs')
    return list(qs)


def tariffs_view(request):
    """Tarif rejalari va tangalar hisob-kitob sahifasi."""
    packages = _get_active_packages()
    transactions = []
    recent_orders = []
    if request.user.is_authenticated:
        transactions = list(request.user.coin_transactions.select_related('package', 'order')[:20])
        recent_orders = list(request.user.coin_orders.select_related('package')[:10])
    return render(request, 'billing/tariffs.html', {
        'page_title': 'Tariflar va tangalar',
        'packages': packages,
        'transactions': transactions,
        'recent_orders': recent_orders,
    })


@login_required
def onboarding_plan_view(request):
    """Ro'yxatdan o'tgandan so'ng tarif tanlash (yoki Skip) bosqichi."""
    packages = _get_active_packages()
    return render(request, 'billing/onboarding.html', {
        'page_title': 'Tarif tanlash',
        'packages': packages,
    })


@login_required
@require_POST
def select_package_view(request, code):
    """Tanlangan tanga paketi uchun buyurtma yaratadi va to'lov sahifasiga o'tkazadi."""
    pkg = get_object_or_404(CoinPackage, code=code, is_active=True)
    order = CoinOrder.objects.create(
        user=request.user,
        package=pkg,
        amount_uzs=pkg.price_uzs,
        coins=pkg.coins,
        status=CoinOrder.Status.PENDING,
    )
    return redirect('billing:checkout', order_id=order.id)


@login_required
def checkout_view(request, order_id):
    """Click / Payme avtomatik to'lov sahifasi (Sandbox qo'llab-quvvatlash bilan)."""
    order = get_object_or_404(
        CoinOrder.objects.select_related('package'),
        id=order_id,
        user=request.user,
    )
    return_url = request.build_absolute_uri(reverse('billing:tariffs'))
    click_live = is_click_configured()
    payme_live = is_payme_configured()
    sandbox = is_sandbox_mode()

    return render(request, 'billing/checkout.html', {
        'page_title': "To'lovni amalga oshirish",
        'order': order,
        'click_live': click_live,
        'payme_live': payme_live,
        'sandbox_mode': sandbox,
        'click_url': build_click_checkout_url(order, return_url=return_url) if click_live else '',
        'payme_url': build_payme_checkout_url(order, return_url=return_url) if payme_live else '',
    })


@login_required
@require_POST
def sandbox_pay_view(request, order_id):
    """Test (Sandbox) rejimida Click/Payme avtomatik to'lovini simulyatsiya qiladi."""
    if not is_sandbox_mode():
        return HttpResponseForbidden("Sandbox to'lov faqat test rejimida ishlaydi.")

    order = get_object_or_404(
        CoinOrder.objects.select_related('package'),
        id=order_id,
        user=request.user,
    )
    provider = request.POST.get('provider', CoinOrder.Provider.CLICK)
    if provider not in (CoinOrder.Provider.CLICK, CoinOrder.Provider.PAYME, CoinOrder.Provider.SANDBOX):
        provider = CoinOrder.Provider.CLICK

    order, _tx = complete_order(
        order,
        provider=provider,
        external_id=f'TEST-{order.id.hex[:10].upper()}',
        payload={'mode': 'sandbox', 'provider': provider},
    )
    messages.success(
        request,
        f"To'lov muvaffaqiyatli amalga oshirildi! Hisobingizga +{order.coins_formatted} tanga qo'shildi 🪙",
    )
    return redirect('billing:tariffs')


@login_required
def skip_onboarding_view(request):
    """Tarif tanlashni o'tkazib yuborish (keyinroq sotib olish)."""
    messages.success(
        request,
        f"Xush kelibsiz! Hisobingizda {request.user.coins} ta bonus tanga mavjud. "
        "Tariflarni istalgan vaqtda «Tariflar» bo'limidan sotib olishingiz mumkin.",
    )
    return redirect('exams:dashboard')


# ==========================================================================
# CLICK MERCHANT API WEBHOOKS (PREPARE & COMPLETE)
# ==========================================================================

def _parse_click_order(merchant_trans_id):
    try:
        uid = uuid.UUID(str(merchant_trans_id))
    except (ValueError, TypeError):
        return None
    return CoinOrder.objects.select_related('user', 'package').filter(id=uid).first()


@csrf_exempt
@require_POST
def click_prepare_view(request):
    """Click Prepare (action=0) webhook endpoint."""
    data = request.POST
    click_trans_id = data.get('click_trans_id', '')
    service_id = data.get('service_id', '')
    merchant_trans_id = data.get('merchant_trans_id', '')
    amount = data.get('amount', '0')
    action = data.get('action', '0')
    sign_time = data.get('sign_time', '')
    sign_string = data.get('sign_string', '')

    if not verify_click_signature(
        click_trans_id=click_trans_id,
        service_id=service_id,
        merchant_trans_id=merchant_trans_id,
        amount=amount,
        action=action,
        sign_time=sign_time,
        sign_string=sign_string,
    ):
        return JsonResponse({'error': -1, 'error_note': 'SIGN CHECK FAILED'})

    order = _parse_click_order(merchant_trans_id)
    if not order:
        return JsonResponse({'error': -5, 'error_note': 'Order not found'})
    if order.status == CoinOrder.Status.PAID:
        return JsonResponse({'error': -4, 'error_note': 'Already paid'})
    if order.status == CoinOrder.Status.CANCELLED:
        return JsonResponse({'error': -9, 'error_note': 'Order cancelled'})
    try:
        if int(float(amount)) != int(order.amount_uzs):
            return JsonResponse({'error': -2, 'error_note': 'Incorrect parameter amount'})
    except (ValueError, TypeError):
        return JsonResponse({'error': -2, 'error_note': 'Incorrect parameter amount'})

    return JsonResponse({
        'click_trans_id': click_trans_id,
        'merchant_trans_id': merchant_trans_id,
        'merchant_prepare_id': str(order.id),
        'error': 0,
        'error_note': 'Success',
    })


@csrf_exempt
@require_POST
def click_complete_view(request):
    """Click Complete (action=1) webhook endpoint — to'lovni tasdiqlab, tangani tushiradi."""
    data = request.POST
    click_trans_id = data.get('click_trans_id', '')
    service_id = data.get('service_id', '')
    merchant_trans_id = data.get('merchant_trans_id', '')
    merchant_prepare_id = data.get('merchant_prepare_id', '')
    amount = data.get('amount', '0')
    action = data.get('action', '1')
    error_code = str(data.get('error', '0'))
    sign_time = data.get('sign_time', '')
    sign_string = data.get('sign_string', '')

    if not verify_click_signature(
        click_trans_id=click_trans_id,
        service_id=service_id,
        merchant_trans_id=merchant_trans_id,
        amount=amount,
        action=action,
        sign_time=sign_time,
        sign_string=sign_string,
        merchant_prepare_id=merchant_prepare_id,
    ):
        return JsonResponse({'error': -1, 'error_note': 'SIGN CHECK FAILED'})

    order = _parse_click_order(merchant_trans_id)
    if not order:
        return JsonResponse({'error': -5, 'error_note': 'Order not found'})

    if error_code != '0':
        if order.status == CoinOrder.Status.PENDING:
            order.status = CoinOrder.Status.CANCELLED
            order.save(update_fields=['status', 'updated_at'])
        return JsonResponse({'error': -9, 'error_note': 'Transaction cancelled'})

    try:
        if int(float(amount)) != int(order.amount_uzs):
            return JsonResponse({'error': -2, 'error_note': 'Incorrect parameter amount'})
    except (ValueError, TypeError):
        return JsonResponse({'error': -2, 'error_note': 'Incorrect parameter amount'})

    if order.status == CoinOrder.Status.PAID:
        return JsonResponse({'error': -4, 'error_note': 'Already paid'})

    complete_order(
        order,
        provider=CoinOrder.Provider.CLICK,
        external_id=str(click_trans_id),
        payload=dict(data.items()),
    )
    return JsonResponse({
        'click_trans_id': click_trans_id,
        'merchant_trans_id': merchant_trans_id,
        'merchant_confirm_id': str(order.id),
        'error': 0,
        'error_note': 'Success',
    })
