from django.urls import path

from . import views

app_name = 'exams'

urlpatterns = [
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('', views.exams_hub_view, name='hub'),
    path('family/<str:family>/', views.exam_library_view, name='library'),
    path('results/', views.my_results_view, name='results'),
    path('<slug:exam_slug>/', views.exam_detail_view, name='detail'),
    path('<slug:exam_slug>/start/', views.exam_start_view, name='start'),
    path('attempt/<uuid:attempt_id>/', views.exam_attempt_view, name='attempt'),
    path('attempt/<uuid:attempt_id>/stage/<str:skill>/', views.full_mock_start_stage_view, name='full_mock_stage'),
    path('attempt/<uuid:attempt_id>/result/', views.exam_result_view, name='attempt_result'),
    path('attempt/<uuid:attempt_id>/retry-ai/<uuid:answer_id>/', views.retry_ai_evaluation_view, name='retry_ai'),
]
