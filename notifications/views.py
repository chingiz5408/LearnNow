from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import Notification


@login_required
def notifications_list_view(request):
    """Bildirishnomalar ro'yxati (shaxsiy va rolga yuborilganlar)."""
    notifications = Notification.objects.filter(
        Q(user=request.user) | Q(user__isnull=True, target_role=request.user.role)
    ).order_by('-created_at')
    unread_count = Notification.objects.filter(user=request.user, is_read=False).count()
    return render(request, 'notifications/list.html', {
        'page_title': 'Bildirishnomalar',
        'notifications': notifications,
        'unread_count': unread_count,
    })


@login_required
@require_POST
def notifications_mark_all_read_view(request):
    """Foydalanuvchining shaxsiy bildirishnomalarini o'qilgan qilish."""
    Notification.objects.filter(user=request.user, is_read=False).update(is_read=True, read_at=timezone.now())
    return redirect('notifications:list')
