import uuid

from django.conf import settings
from django.db import models


DEFAULT_COIN_PACKAGES = [
    {
        'code': 'start',
        'name': 'Starter',
        'price_uzs': 60000,
        'coins': 1200,
        'badge': 'Eng tejamkor',
        'description': 'Boshlash va muntazam mashq qilish uchun eng tejamkor paket.',
        'is_popular': False,
        'order': 1,
    },
    {
        'code': 'standard',
        'name': 'Standart',
        'price_uzs': 90000,
        'coins': 2100,
        'badge': 'Ommabop',
        'description': 'Eng ko‘p tanlanadigan tarif — har bir tanga arzonroq tushadi.',
        'is_popular': True,
        'order': 2,
    },
    {
        'code': 'pro',
        'name': 'Pro',
        'price_uzs': 120000,
        'coins': 3000,
        'badge': 'Eng foydali',
        'description': 'To‘liq tayyorgarlik va Full Mock imtihonlari uchun maksimal zaxira.',
        'is_popular': False,
        'order': 3,
    },
]


class CoinPackage(models.Model):
    code = models.SlugField('Kod', max_length=40, unique=True)
    name = models.CharField('Tarif nomi', max_length=80)
    price_uzs = models.PositiveIntegerField("Narxi (so'm)")
    coins = models.PositiveIntegerField('Tangalar soni')
    badge = models.CharField('Yorliq', max_length=40, blank=True, default='')
    description = models.CharField('Tavsif', max_length=255, blank=True, default='')
    is_popular = models.BooleanField('Ommabop', default=False)
    is_active = models.BooleanField('Faol', default=True)
    order = models.PositiveSmallIntegerField('Tartib', default=1)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)

    class Meta:
        db_table = 'coin_packages'
        ordering = ['order', 'price_uzs']
        verbose_name = 'Tanga tarifi'
        verbose_name_plural = 'Tanga tariflari'

    def __str__(self):
        return f"{self.name} — {self.coins} tanga ({self.price_uzs:,} so'm)"

    @property
    def price_formatted(self):
        return f"{self.price_uzs:,}".replace(',', ' ')

    @property
    def coins_formatted(self):
        return f"{self.coins:,}".replace(',', ' ')

    @property
    def uzs_per_coin(self):
        return round(self.price_uzs / self.coins) if self.coins else 0


class CoinTransaction(models.Model):
    class Kind(models.TextChoices):
        BONUS = 'bonus', 'Bonus'
        PURCHASE = 'purchase', 'Xarid'
        SPEND = 'spend', 'Sarflandi'
        REFUND = 'refund', 'Qaytarildi'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='coin_transactions',
    )
    kind = models.CharField('Turi', max_length=20, choices=Kind.choices)
    amount = models.IntegerField('Miqdor')
    balance_after = models.PositiveIntegerField('Keyingi balans', default=0)
    package = models.ForeignKey(
        CoinPackage,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='transactions',
    )
    order = models.ForeignKey(
        'CoinOrder',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='transactions',
    )
    idempotency_key = models.CharField('Idempotency kaliti', max_length=120, unique=True, null=True, blank=True)
    reference_id = models.CharField('Bog‘langan obyekt ID', max_length=120, blank=True, default='')
    description = models.CharField('Izoh', max_length=255, blank=True, default='')
    created_at = models.DateTimeField('Sana', auto_now_add=True)

    class Meta:
        db_table = 'coin_transactions'
        ordering = ['-created_at']
        verbose_name = 'Tanga amaliyoti'
        verbose_name_plural = 'Tanga amaliyotlari'

    def __str__(self):
        sign = '+' if self.amount >= 0 else ''
        return f'{self.user} {sign}{self.amount} tanga'


class CoinOrder(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Kutilmoqda'
        PAID = 'paid', "To'langan"
        CANCELLED = 'cancelled', 'Bekor qilingan'
        FAILED = 'failed', 'Xatolik'
        REFUNDED = 'refunded', 'Qaytarilgan'

    class Provider(models.TextChoices):
        CLICK = 'click', 'Click'
        PAYME = 'payme', 'Payme'
        UZUM = 'uzum', 'Uzum'
        SANDBOX = 'sandbox', 'Test (Sandbox)'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='coin_orders',
    )
    package = models.ForeignKey(
        CoinPackage,
        on_delete=models.PROTECT,
        related_name='orders',
    )
    amount_uzs = models.PositiveIntegerField("Summa (so'm)")
    coins = models.PositiveIntegerField('Tangalar soni')
    status = models.CharField('Holat', max_length=20, choices=Status.choices, default=Status.PENDING)
    provider = models.CharField("To'lov tizimi", max_length=30, choices=Provider.choices, blank=True, default='')
    external_id = models.CharField('Tashqi tranzaksiya ID', max_length=120, blank=True, default='')
    provider_payload = models.JSONField("To'lov ma'lumotlari", default=dict, blank=True)
    paid_at = models.DateTimeField("To'langan vaqt", null=True, blank=True)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)
    updated_at = models.DateTimeField('Yangilangan', auto_now=True)

    class Meta:
        db_table = 'coin_orders'
        ordering = ['-created_at']
        verbose_name = 'Tanga buyurtmasi'
        verbose_name_plural = 'Tanga buyurtmalari'

    def __str__(self):
        return f'{self.user} — {self.package.name} ({self.get_status_display()})'

    @property
    def price_formatted(self):
        return f"{self.amount_uzs:,}".replace(',', ' ')

    @property
    def coins_formatted(self):
        return f"{self.coins:,}".replace(',', ' ')


def ensure_default_packages():
    """Standart 3 ta tanga tarif rejasini bazada mavjudligini ta'minlaydi."""
    packages = []
    for item in DEFAULT_COIN_PACKAGES:
        pkg, _ = CoinPackage.objects.update_or_create(
            code=item['code'],
            defaults={
                'name': item['name'],
                'price_uzs': item['price_uzs'],
                'coins': item['coins'],
                'badge': item['badge'],
                'description': item['description'],
                'is_popular': item['is_popular'],
                'is_active': True,
                'order': item['order'],
            },
        )
        packages.append(pkg)
    return packages


def grant_welcome_bonus(user, amount=100):
    """Yangi ro'yxatdan o'tgan foydalanuvchiga 100 ta boshlang'ich tanga beradi (faqat 1 marta)."""
    already = CoinTransaction.objects.filter(
        user=user,
        kind=CoinTransaction.Kind.BONUS,
        description__icontains="Ro'yxatdan o'tish",
    ).exists()
    if already:
        return None
    if user.coins < amount:
        user.coins = amount
        user.save(update_fields=['coins', 'updated_at'])
    return CoinTransaction.objects.create(
        user=user,
        kind=CoinTransaction.Kind.BONUS,
        amount=amount,
        balance_after=user.coins,
        description="Ro'yxatdan o'tish bonusi (+100 tanga)",
    )
