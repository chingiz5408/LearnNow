from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html

from billing.models import CoinTransaction
from billing.services import credit_coins

from .models import OTPCode, User, UserSettings


class CoinTransactionInline(admin.TabularInline):
    model = CoinTransaction
    extra = 0
    fields = ('kind', 'amount', 'balance_after', 'description', 'created_at')
    readonly_fields = ('kind', 'amount', 'balance_after', 'description', 'created_at')
    can_delete = False
    max_num = 10
    ordering = ('-created_at',)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        'full_name',
        'username',
        'phone',
        'auth_sources',
        'coins_badge',
        'level_label',
        'role',
        'status',
    )
    list_filter = ('role', 'status', 'is_staff', 'is_superuser')
    search_fields = ('full_name', 'handle', 'email', 'phone', 'username', 'telegram_username')
    ordering = ('-created_at',)
    inlines = [CoinTransactionInline]
    actions = ['add_100_bonus_coins', 'add_500_bonus_coins']
    list_per_page = 25

    fieldsets = BaseUserAdmin.fieldsets + (
        ("Qo'shimcha ma'lumotlar", {
            'fields': (
                'full_name', 'handle', 'phone',
                'telegram_id', 'telegram_username', 'google_id',
                'coins', 'role', 'avatar_text', 'avatar_color', 'avatar_photo',
                'level_label', 'status', 'joined_at', 'last_login_at',
            )
        }),
    )
    readonly_fields = ('joined_at', 'created_at', 'updated_at', 'last_login_at')

    @admin.display(description='Kirish usuli')
    def auth_sources(self, obj):
        badges = []
        if obj.telegram_id:
            label = f'@{obj.telegram_username}' if obj.telegram_username else 'Telegram'
            badges.append(
                f'<span style="padding:2px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#e0f2fe;color:#0369a1;">✈️ {label}</span>'
            )
        if obj.google_id:
            badges.append(
                '<span style="padding:2px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#fef3c7;color:#92400e;">G Google</span>'
            )
        if not badges:
            badges.append(
                '<span style="padding:2px 8px;border-radius:999px;font-size:11px;font-weight:600;background:#f1f5f9;color:#475569;">Parol</span>'
            )
        return format_html(' '.join(badges))

    @admin.display(description='Balans', ordering='coins')
    def coins_badge(self, obj):
        return format_html(
            '<span style="font-weight:800;color:#b45309;">🪙 {}</span>',
            f'{obj.coins:,}'.replace(',', ' '),
        )

    @admin.action(description="Tanlangan foydalanuvchilarga +100 bonus tanga qo'shish")
    def add_100_bonus_coins(self, request, queryset):
        for user in queryset:
            credit_coins(user, 100, kind=CoinTransaction.Kind.BONUS, description='Admin bonusi (+100 tanga)')
        self.message_user(request, f'{queryset.count()} ta foydalanuvchiga +100 tanga qo‘shildi.')

    @admin.action(description="Tanlangan foydalanuvchilarga +500 bonus tanga qo'shish")
    def add_500_bonus_coins(self, request, queryset):
        for user in queryset:
            credit_coins(user, 500, kind=CoinTransaction.Kind.BONUS, description='Admin bonusi (+500 tanga)')
        self.message_user(request, f'{queryset.count()} ta foydalanuvchiga +500 tanga qo‘shildi.')


@admin.register(UserSettings)
class UserSettingsAdmin(admin.ModelAdmin):
    list_display = ('user', 'theme', 'language', 'notifications_enabled')
    list_filter = ('theme', 'language', 'notifications_enabled')


@admin.register(OTPCode)
class OTPCodeAdmin(admin.ModelAdmin):
    list_display = ('phone', 'purpose', 'expires_at', 'consumed_at', 'attempt_count', 'created_at')
    list_filter = ('purpose',)
    search_fields = ('phone',)
