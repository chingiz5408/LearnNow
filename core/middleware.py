from django.http import HttpResponseForbidden
from django.shortcuts import redirect


class RoleIsolationMiddleware:
    """
    Qat'iy rol izolyatsiyasi:
    - Admin / O'qituvchi (Test Studio foydalanuvchilari) o'quvchilar platformasiga kira olmaydi
      (faqat Test Studio ning 'Sinab ko'rish' /exams/attempt/... oynasi bundan mustasno).
    - Oddiy o'quvchilar (/panel/ va /admin/) admin sahifalariga o'ta olmaydi.
    """

    EXEMPT_PREFIXES = (
        '/static/',
        '/media/',
        '/mcp',
        '/billing/webhooks/',
        '/accounts/telegram/webhook/',
        '/accounts/logout/',
        '/panel/logout/',
        '/speaking/status/',
    )

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path or '/'
        if any(path.startswith(p) for p in self.EXEMPT_PREFIXES):
            return self.get_response(request)

        user = getattr(request, 'user', None)
        if not user or not getattr(user, 'is_authenticated', False):
            return self.get_response(request)

        is_staff_or_teacher = bool(
            user.is_superuser
            or user.is_staff
            or getattr(user, 'role', '') in ('admin', 'teacher')
        )

        if is_staff_or_teacher:
            # Admin / O'qituvchi faqat /panel/, /admin/ (superuser/staff) va Test Studio sinov oynasiga kira oladi
            if path.startswith('/panel/') or path.startswith('/admin/') or path.startswith('/exams/attempt/'):
                return self.get_response(request)
            return redirect('/panel/')

        # Oddiy o'quvchi /panel/ yoki /admin/ ga o'ta olmaydi
        if path.startswith('/panel/') or path.startswith('/admin/'):
            return HttpResponseForbidden("Bu bo'lim faqat Admin va O'qituvchilar uchun.")

        return self.get_response(request)
