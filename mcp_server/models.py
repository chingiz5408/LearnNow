import hashlib
import secrets
import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone


def hash_mcp_token(raw_token: str) -> str:
    return hashlib.sha256((raw_token or '').encode('utf-8')).hexdigest()


class MCPApiToken(models.Model):
    """
    Har bir Admin yoki O'qituvchi uchun alohida shaxsiy MCP API kaliti.
    Bazada faqat SHA-256 xesh saqlanadi; asl kalit yaratilganda 1 marta ko'rsatiladi.
    """
    class RoleScope(models.TextChoices):
        TEACHER = 'teacher', "O'qituvchi (Test va Maqola)"
        SUPER_ADMIN = 'super_admin', "Super Admin (To'liq huquq)"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='mcp_tokens',
        verbose_name='Foydalanuvchi',
    )
    name = models.CharField('Token nomi', max_length=120, help_text='Masalan: Ali ustoz — Claude Desktop')
    role_scope = models.CharField('Huquq darajasi', max_length=20, choices=RoleScope.choices, default=RoleScope.TEACHER)
    token_prefix = models.CharField('Prefiks', max_length=20, blank=True, default='')
    token_hash = models.CharField('SHA-256 xesh', max_length=64, unique=True)
    is_active = models.BooleanField('Faol', default=True)
    last_used_at = models.DateTimeField('Oxirgi foydalanish', null=True, blank=True)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)

    class Meta:
        db_table = 'mcp_api_tokens'
        ordering = ['-created_at']
        verbose_name = 'MCP API Token'
        verbose_name_plural = 'MCP API Tokenlar'

    def __str__(self):
        return f'{self.name} ({self.user} • {self.get_role_scope_display()})'

    @classmethod
    def generate_raw_token(cls) -> tuple[str, str, str]:
        raw = 'mcp_' + secrets.token_urlsafe(32)
        return raw, raw[:12], hash_mcp_token(raw)

    @classmethod
    def create_for_user(cls, user, name: str, role_scope: str = RoleScope.TEACHER):
        raw, prefix, digest = cls.generate_raw_token()
        obj = cls.objects.create(
            user=user,
            name=name,
            role_scope=role_scope,
            token_prefix=prefix,
            token_hash=digest,
            is_active=True,
        )
        return obj, raw

    @classmethod
    def authenticate(cls, raw_token: str):
        if not raw_token or not raw_token.startswith('mcp_'):
            return None
        digest = hash_mcp_token(raw_token)
        token_obj = (
            cls.objects.select_related('user')
            .filter(token_hash=digest, is_active=True, user__is_active=True)
            .first()
        )
        if not token_obj:
            return None
        # Super Admin huquqi faqat real superuser/admin ga ruxsat etiladi
        u = token_obj.user
        if token_obj.role_scope == cls.RoleScope.SUPER_ADMIN and not (u.is_superuser or getattr(u, 'role', '') == 'admin'):
            return None
        cls.objects.filter(pk=token_obj.pk).update(last_used_at=timezone.now())
        return token_obj


class MCPAuditLog(models.Model):
    """MCP orqali bajarilgan har bir amalning to'liq audit tarixi."""
    class Status(models.TextChoices):
        OK = 'ok', 'Muvaffaqiyatli'
        DENIED = 'denied', 'Rad etildi'
        ERROR = 'error', 'Xatolik'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='mcp_audit_logs',
        verbose_name='Foydalanuvchi',
    )
    token = models.ForeignKey(
        MCPApiToken,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='audit_logs',
        verbose_name='Token',
    )
    actor_label = models.CharField('Kim', max_length=140)
    role_scope = models.CharField('Huquq', max_length=20, blank=True, default='')
    tool_name = models.CharField('Tool / Metod', max_length=80)
    arguments_summary = models.TextField('Parametrlar', blank=True, default='')
    status = models.CharField('Holat', max_length=16, choices=Status.choices, default=Status.OK)
    error_message = models.CharField('Izoh / Xato', max_length=320, blank=True, default='')
    created_at = models.DateTimeField('Vaqt', auto_now_add=True)

    class Meta:
        db_table = 'mcp_audit_logs'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['tool_name', '-created_at'], name='mcp_audit_tool_idx'),
        ]
        verbose_name = 'MCP Audit Log'
        verbose_name_plural = 'MCP Audit Loglar'

    def __str__(self):
        return f'[{self.status}] {self.actor_label} -> {self.tool_name}'
