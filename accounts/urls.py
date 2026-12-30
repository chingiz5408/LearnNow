from django.urls import path

from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.profile_update_view, name='profile_edit'),
    path('target-exam/', views.set_target_exam_view, name='set_target_exam'),
    path('password/change/', views.password_change_view, name='password_change'),
    path('telegram/', views.telegram_app_view, name='telegram_app'),
    path('telegram/auth/', views.telegram_auth_view, name='telegram_auth'),
    path('telegram/phone/', views.telegram_phone_view, name='telegram_phone'),
    path('telegram/webhook/', views.telegram_webhook_view, name='telegram_webhook'),
    path('google/login/', views.google_login_view, name='google_login'),
    path('google/callback/', views.google_callback_view, name='google_callback'),
]
