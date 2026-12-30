from django.urls import path

from . import views

app_name = 'billing'

urlpatterns = [
    path('tariffs/', views.tariffs_view, name='tariffs'),
    path('onboarding/', views.onboarding_plan_view, name='onboarding'),
    path('onboarding/skip/', views.skip_onboarding_view, name='onboarding_skip'),
    path('select/<slug:code>/', views.select_package_view, name='select_package'),
    path('checkout/<uuid:order_id>/', views.checkout_view, name='checkout'),
    path('checkout/<uuid:order_id>/sandbox-pay/', views.sandbox_pay_view, name='sandbox_pay'),
    path('webhooks/click/prepare/', views.click_prepare_view, name='click_prepare'),
    path('webhooks/click/complete/', views.click_complete_view, name='click_complete'),
]
