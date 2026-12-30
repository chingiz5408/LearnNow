import uuid

from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.text import slugify


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = 'student', "O'quvchi"
        TEACHER = 'teacher', "O'qituvchi"
        ADMIN = 'admin', 'Admin'

    class Status(models.TextChoices):
        ACTIVE = 'active', 'Faol'
        BLOCKED = 'blocked', 'Bloklangan'
        DELETED = 'deleted', "O'chirilgan"

    class TargetExam(models.TextChoices):
        IELTS = 'ielts', 'IELTS Academic'
        CEFR = 'cefr', 'CEFR Multilevel'
        GOETHE = 'goethe', 'Goethe-Zertifikat'
        TOPIK = 'topik', 'TOPIK I / II'
        HSK = 'hsk', 'HSK'
        TORFL = 'torfl', 'TRKI / TORFL'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    full_name = models.CharField("To'liq ism", max_length=120, blank=True, default='')
    handle = models.CharField('Handle', max_length=50, unique=True, null=True, blank=True)
    email = models.EmailField('Email', unique=True, null=True, blank=True)
    phone = models.CharField('Telefon', max_length=32, unique=True, null=True, blank=True)
    telegram_id = models.BigIntegerField('Telegram ID', unique=True, null=True, blank=True)
    telegram_username = models.CharField('Telegram username', max_length=64, blank=True, default='')
    google_id = models.CharField('Google ID', max_length=64, unique=True, null=True, blank=True)
    role = models.CharField('Rol', max_length=20, choices=Role.choices, default=Role.STUDENT)
    avatar_text = models.CharField('Avatar matni', max_length=10, blank=True, default='')
    avatar_color = models.CharField('Avatar rangi', max_length=20, blank=True, default='#FF5733')
    avatar_photo = models.URLField('Avatar rasmi', max_length=500, null=True, blank=True)
    level_label = models.CharField('Daraja', max_length=50, blank=True, default='')
    target_exam = models.CharField('Maqsad imtihoni', max_length=20, choices=TargetExam.choices, blank=True, default='')
    coins = models.PositiveIntegerField('Tangalar', default=100)
    status = models.CharField('Holat', max_length=20, choices=Status.choices, default=Status.ACTIVE)
    joined_at = models.DateField("A'zo bo'lgan sana", auto_now_add=True)
    last_login_at = models.DateTimeField('Oxirgi kirish', null=True, blank=True)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)
    updated_at = models.DateTimeField('Yangilangan', auto_now=True)

    # AbstractUser: username, password, first_name, last_name, is_staff, is_active, etc. mavjud.
    # Hozircha username asosiy login identifikatori (Django default).
    REQUIRED_FIELDS = ['email']

    class Meta:
        db_table = 'users'
        verbose_name = 'Foydalanuvchi'
        verbose_name_plural = 'Foydalanuvchilar'
        indexes = [
            models.Index(fields=['role', 'status'], name='users_role_status_idx'),
        ]

    def save(self, *args, **kwargs):
        if not self.full_name:
            name = f'{self.first_name} {self.last_name}'.strip()
            self.full_name = name or self.username
        if not self.handle:
            base = slugify(self.username or self.full_name or 'user').replace('-', '_')
            self.handle = f'@{base}' if base else None
        if not self.avatar_text and self.full_name:
            parts = [p for p in self.full_name.split() if p]
            self.avatar_text = (''.join(p[0] for p in parts[:2])).upper()[:10]
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.full_name or self.username} ({self.handle or "no-handle"})'

class UserSettings(models.Model):
    class Theme(models.TextChoices):
        LIGHT = 'light', "Yorug'"
        DARK = 'dark', "Qorong'i"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='settings',
        primary_key=True,
    )
    theme = models.CharField('Tema', max_length=10, choices=Theme.choices, default=Theme.LIGHT)
    language = models.CharField('Til', max_length=10, default='uz')
    notifications_enabled = models.BooleanField('Bildirishnomalar yoqilgan', default=True)
    email_notifications = models.BooleanField('Email bildirishnoma', default=False)
    sms_notifications = models.BooleanField('SMS bildirishnoma', default=False)
    updated_at = models.DateTimeField('Yangilangan', auto_now=True)

    class Meta:
        db_table = 'user_settings'
        verbose_name = 'Foydalanuvchi sozlamasi'
        verbose_name_plural = 'Foydalanuvchi sozlamalari'

    def __str__(self):
        return f'Settings: {self.user_id}'


class OTPCode(models.Model):
    class Purpose(models.TextChoices):
        LOGIN = 'login', 'Kirish'
        REGISTER = 'register', "Ro'yxatdan o'tish"
        VERIFY = 'verify', 'Tasdiqlash'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    phone = models.CharField('Telefon', max_length=32)
    code_hash = models.TextField('Kod hash')
    purpose = models.CharField('Maqsad', max_length=30, choices=Purpose.choices)
    expires_at = models.DateTimeField('Amal qilish muddati')
    consumed_at = models.DateTimeField('Ishlatilgan vaqt', null=True, blank=True)
    attempt_count = models.PositiveSmallIntegerField('Urinishlar soni', default=0)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)

    class Meta:
        db_table = 'otp_codes'
        verbose_name = 'OTP kod'
        verbose_name_plural = 'OTP kodlar'
        indexes = [
            models.Index(fields=['phone', 'purpose', '-created_at'], name='otp_phone_purpose_idx'),
        ]

    def __str__(self):
        return f'{self.phone} ({self.purpose})'
