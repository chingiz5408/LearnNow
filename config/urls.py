from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from core import views as core_views
from exams.views import dashboard_view
from mcp_server import views as mcp_views

admin.site.site_header = 'LearnNow Boshqaruv Paneli'
admin.site.site_title = 'LearnNow Admin'
admin.site.index_title = 'Platforma statistikasi va boshqaruvi'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('panel/', include('admin_panel.urls')),
    path('', dashboard_view, name='home'),
    path('accounts/', include('accounts.urls')),
    path('exams/', include('exams.urls')),
    path('articles/', include('articles.urls')),
    path('billing/', include('billing.urls')),
    path('mcp', mcp_views.mcp_rpc_view),
    path('mcp/', include('mcp_server.urls')),
    path('notifications/', include('notifications.urls')),
    path('speaking/status/<uuid:answer_id>/', core_views.check_stt_task, name='check_stt_task'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
