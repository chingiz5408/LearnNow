from django.contrib import admin

from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'target_role', 'type', 'is_read', 'created_at')
    list_filter = ('type', 'is_read', 'target_role')
    search_fields = ('title', 'message', 'user__full_name')
