from django.contrib import admin
from django.utils.html import format_html

from .models import CoinOrder, CoinPackage, CoinTransaction


@admin.register(CoinPackage)
class CoinPackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'coins', 'price_uzs', 'badge', 'is_popular', 'is_active', 'order')
    list_editable = ('coins', 'price_uzs', 'badge', 'is_popular', 'is_active', 'order')
    list_filter = ('is_active', 'is_popular')
    ordering = ('order', 'price_uzs')


@admin.register(CoinTransaction)
class CoinTransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'kind_badge', 'amount_colored', 'balance_after', 'description', 'created_at')
    list_filter = ('kind', 'created_at')
    search_fields = ('user__username', 'user__full_name', 'description', 'idempotency_key')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    list_per_page = 30

    @admin.display(description='Turi', ordering='kind')
    def kind_badge(self, obj):
        styles = {
            'purchase': ('#065f46', '#d1fae5'),
            'bonus': ('#92400e', '#fef3c7'),
            'spend': ('#991b1b', '#fee2e2'),
            'refund': ('#1e40af', '#dbeafe'),
        }
        fg, bg = styles.get(obj.kind, ('#334155', '#f1f5f9'))
        return format_html(
            '<span style="padding:3px 9px;border-radius:999px;font-weight:700;font-size:11px;color:{};background:{};">{}</span>',
            fg, bg, obj.get_kind_display(),
        )

    @admin.display(description='Miqdor', ordering='amount')
    def amount_colored(self, obj):
        color = '#059669' if obj.amount >= 0 else '#dc2626'
        sign = '+' if obj.amount >= 0 else ''
        return format_html('<strong style="color:{};">{}{} 🪙</strong>', color, sign, obj.amount)


@admin.register(CoinOrder)
class CoinOrderAdmin(admin.ModelAdmin):
    list_display = ('short_id', 'user', 'package', 'coins_col', 'price_col', 'status_badge', 'provider', 'paid_at', 'created_at')
    list_filter = ('status', 'provider', 'created_at')
    search_fields = ('id', 'user__username', 'user__full_name', 'external_id')
    readonly_fields = ('created_at', 'updated_at', 'paid_at')
    date_hierarchy = 'created_at'
    list_per_page = 25

    @admin.display(description='ID')
    def short_id(self, obj):
        return str(obj.id)[:8]

    @admin.display(description='Tangalar', ordering='coins')
    def coins_col(self, obj):
        return f'🪙 {obj.coins_formatted}'

    @admin.display(description='Summa', ordering='amount_uzs')
    def price_col(self, obj):
        return f"{obj.price_formatted} so'm"

    @admin.display(description='Holat', ordering='status')
    def status_badge(self, obj):
        styles = {
            'paid': ('#065f46', '#d1fae5'),
            'pending': ('#92400e', '#fef3c7'),
            'cancelled': ('#64748b', '#f1f5f9'),
            'failed': ('#991b1b', '#fee2e2'),
            'refunded': ('#1e40af', '#dbeafe'),
        }
        fg, bg = styles.get(obj.status, ('#334155', '#f1f5f9'))
        return format_html(
            '<span style="padding:3px 9px;border-radius:999px;font-weight:700;font-size:11px;color:{};background:{};">{}</span>',
            fg, bg, obj.get_status_display(),
        )
