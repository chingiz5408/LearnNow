from django.urls import path

from . import views

app_name = 'admin_panel'

urlpatterns = [
    path('login/', views.panel_login_view, name='login'),
    path('logout/', views.panel_logout_view, name='logout'),
    path('', views.panel_dashboard_view, name='dashboard'),

    # Test Studio & Visual Builder + Free Test Drive
    path('exams/', views.panel_exams_view, name='exams'),
    path('exams/new/', views.panel_exam_create_view, name='exam_create'),
    path('exams/<slug:exam_slug>/builder/', views.panel_exam_builder_view, name='exam_builder'),
    path('exams/<slug:exam_slug>/try/', views.panel_exam_try_view, name='exam_try'),
    path('exams/<slug:exam_slug>/update/', views.panel_exam_update_view, name='exam_update'),
    path('exams/<slug:exam_slug>/delete/', views.panel_exam_delete_view, name='exam_delete'),
    path('exams/<slug:exam_slug>/sections/add/', views.panel_section_add_view, name='section_add'),
    path('sections/<uuid:section_id>/delete/', views.panel_section_delete_view, name='section_delete'),
    path('sections/<uuid:section_id>/questions/add/', views.panel_question_add_view, name='question_add'),
    path('questions/<uuid:question_id>/delete/', views.panel_question_delete_view, name='question_delete'),

    # QA Validator & Attempts Review
    path('qa/', views.panel_qa_view, name='qa'),
    path('attempts/', views.panel_attempts_view, name='attempts'),
    path('attempts/<uuid:attempt_id>/', views.panel_attempt_detail_view, name='attempt_detail'),

    # Maqolalar va Ma'ruzalar Studio
    path('articles/', views.panel_articles_view, name='articles'),
    path('articles/new/', views.panel_article_edit_view, name='article_create'),
    path('articles/<uuid:article_id>/edit/', views.panel_article_edit_view, name='article_edit'),
    path('articles/<uuid:article_id>/toggle/', views.panel_article_toggle_view, name='article_toggle'),
    path('articles/<uuid:article_id>/delete/', views.panel_article_delete_view, name='article_delete'),
]
