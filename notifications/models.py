import uuid

from django.conf import settings
from django.db import models


class Notification(models.Model):
    class Type(models.TextChoices):
        SYSTEM = 'system', 'Tizim'
        EXAM_RESULT = 'exam_result', 'Imtihon natijasi'
        REMINDER = 'reminder', 'Eslatma'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='notifications',
    )
    target_role = models.CharField('Rolga yuborish', max_length=20, blank=True, default='')
    type = models.CharField('Turi', max_length=30, choices=Type.choices, default=Type.SYSTEM)
    title = models.CharField('Sarlavha', max_length=200)
    message = models.TextField('Xabar')
    payload_json = models.JSONField('Payload', default=dict, blank=True)
    is_read = models.BooleanField("O'qilgan", default=False)
    read_at = models.DateTimeField("O'qilgan vaqt", null=True, blank=True)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)

    class Meta:
        db_table = 'notifications'
        verbose_name = 'Bildirishnoma'
        verbose_name_plural = 'Bildirishnomalar'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'is_read', '-created_at'], name='notif_user_read_idx'),
            models.Index(fields=['target_role', '-created_at'], name='notif_role_created_idx'),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(user__isnull=False) | ~models.Q(target_role=''),
                name='notif_user_or_role_required',
            ),
        ]

    def __str__(self):
        return self.title
