from django.urls import path

from . import views

app_name = 'mcp_server'

urlpatterns = [
    path('', views.mcp_rpc_view, name='rpc'),
    path('info/', views.mcp_info_view, name='info'),
]
