from django.urls import path

from . import views

app_name = 'articles'

urlpatterns = [
    path('', views.article_list_view, name='list'),
    path('vocab/', views.vocab_list_view, name='vocab'),
    path('vocab/save/', views.vocab_save_view, name='vocab_save'),
    path('vocab/<uuid:word_id>/toggle/', views.vocab_toggle_mastered_view, name='vocab_toggle'),
    path('vocab/<uuid:word_id>/delete/', views.vocab_delete_view, name='vocab_delete'),
    path('translate/', views.article_translate_word_view, name='translate'),
    path('highlights/<uuid:highlight_id>/update/', views.article_highlight_update_view, name='highlight_update'),
    path('highlights/<uuid:highlight_id>/delete/', views.article_highlight_delete_view, name='highlight_delete'),
    path('<slug:slug>/', views.article_detail_view, name='detail'),
    path('<slug:slug>/unlock/', views.article_unlock_view, name='unlock'),
    path('<slug:slug>/highlights/', views.article_highlight_create_view, name='highlight_create'),
]
