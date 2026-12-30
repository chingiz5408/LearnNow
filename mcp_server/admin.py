from django.contrib import admin, messages
from django.utils.html import format_html

from .models import MCPApiToken, MCPAuditLog


@admin.register(MCPApiToken)
class MCPApiTokenAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'role_scope_badge', 'token_prefix', 'is_active', 'last_used_at', 'created_at')
    list_editable = ('is_active',)
    list_filter = ('role_scope', 'is_active')
    search_fields = ('name', 'user__username', 'user__full_name', 'token_prefix')
    fields = ('user', 'name', 'role_scope', 'is_active', 'token_prefix', 'last_used_at', 'created_at')
    readonly_fields = ('token_prefix', 'last_used_at', 'created_at')

    @admin.display(description='Huquq darajasi', ordering='role_scope')
    def role_scope_badge(self, obj):
        if obj.role_scope == MCPApiToken.RoleScope.SUPER_ADMIN:
            return format_html('<span style="padding:3px 9px;border-radius:999px;font-weight:700;font-size:11px;background:#fef3c7;color:#92400e;">Super Admin</span>')
        return format_html('<span style="padding:3px 9px;border-radius:999px;font-weight:700;font-size:11px;background:#d1fae5;color:#065f46;">O‘qituvchi</span>')

    def save_model(self, request, obj, form, change):
        if not change:
            raw, prefix, digest = MCPApiToken.generate_raw_token()
            obj.token_prefix = prefix
            obj.token_hash = digest
            super().save_model(request, obj, form, change)
            messages.success(
                request,
                format_html(
                    'Yangi MCP token yaratildi (faqat 1 marta ko‘rsatiladi, nusxalab oling!): '
                    '<code style="padding:4px 8px;background:#0f172a;color:#6ee7b7;border-radius:6px;user-select:all;">{}</code>',
                    raw,
                ),
            )
            return
        super().save_model(request, obj, form, change)


@admin.register(MCPAuditLog)
class MCPAuditLogAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'actor_label', 'role_scope', 'tool_name', 'status_badge', 'error_message')
    list_filter = ('status', 'role_scope', 'tool_name')
    search_fields = ('actor_label', 'tool_name', 'arguments_summary', 'error_message')
    readonly_fields = ('user', 'token', 'actor_label', 'role_scope', 'tool_name', 'arguments_summary', 'status', 'error_message', 'created_at')
    date_hierarchy = 'created_at'
    list_per_page = 40

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    @admin.display(description='Holat', ordering='status')
    def status_badge(self, obj):
        colors = {
            'ok': ('#065f46', '#d1fae5'),
            'denied': ('#991b1b', '#fee2e2'),
            'error': ('#92400e', '#fef3c7'),
        }
        fg, bg = colors.get(obj.status, ('#334155', '#f1f5f9'))
        return format_html(
            '<span style="padding:3px 9px;border-radius:999px;font-weight:700;font-size:11px;color:{};background:{};">{}</span>',
            fg, bg, obj.get_status_display(),
        )
