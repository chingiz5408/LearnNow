from django.apps import AppConfig


class McpServerConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'mcp_server'
    verbose_name = 'MCP Server (AI Agents)'

    def ready(self):
        # Tool va resurslarni avtomatik ro'yxatdan o'tkazish
        from . import resources, tools  # noqa: F401
