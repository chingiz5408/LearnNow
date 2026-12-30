from contextvars import ContextVar
from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class MCPActor:
    user: Any  # Django User instance or None (for legacy master MCP_API_KEY)
    token: Any  # MCPApiToken instance or None
    role_scope: str  # 'teacher' | 'super_admin'
    label: str

    @property
    def is_super_admin(self) -> bool:
        return self.role_scope == 'super_admin'


_current_actor: ContextVar[MCPActor | None] = ContextVar('mcp_current_actor', default=None)


def set_current_mcp_actor(actor: MCPActor | None):
    return _current_actor.set(actor)


def reset_current_mcp_actor(token):
    _current_actor.reset(token)


def get_current_mcp_actor() -> MCPActor | None:
    return _current_actor.get()


ROLE_RANK = {
    'teacher': 1,
    'super_admin': 2,
}


def role_allows(actor_role: str, required_role: str) -> bool:
    return ROLE_RANK.get(actor_role, 0) >= ROLE_RANK.get(required_role, 99)


@dataclass
class MCPToolSpec:
    name: str
    description: str
    input_schema: dict[str, Any]
    handler: Callable[..., Any]
    min_role: str = 'teacher'


@dataclass
class MCPResourceSpec:
    uri: str
    name: str
    description: str
    mime_type: str
    handler: Callable[[], Any]
    min_role: str = 'teacher'


class MCPRegistry:
    """MCP tool va resurslarni ro'yxatdan o'tkazuvchi markaziy reyestr (rol bo'yicha izolyatsiya bilan)."""

    def __init__(self):
        self._tools: dict[str, MCPToolSpec] = {}
        self._resources: dict[str, MCPResourceSpec] = {}

    def tool(self, name: str, description: str, input_schema: dict[str, Any] | None = None, min_role: str = 'teacher'):
        schema = input_schema or {'type': 'object', 'properties': {}}

        def decorator(fn: Callable[..., Any]):
            self._tools[name] = MCPToolSpec(
                name=name,
                description=description,
                input_schema=schema,
                handler=fn,
                min_role=min_role,
            )
            return fn

        return decorator

    def resource(
        self,
        uri: str,
        name: str,
        description: str = '',
        mime_type: str = 'application/json',
        min_role: str = 'teacher',
    ):
        def decorator(fn: Callable[[], Any]):
            self._resources[uri] = MCPResourceSpec(
                uri=uri,
                name=name,
                description=description,
                mime_type=mime_type,
                handler=fn,
                min_role=min_role,
            )
            return fn

        return decorator

    def list_tools(self, role_scope: str = 'super_admin') -> list[dict[str, Any]]:
        return [
            {
                'name': t.name,
                'description': t.description,
                'inputSchema': t.input_schema,
            }
            for t in self._tools.values()
            if role_allows(role_scope, t.min_role)
        ]

    def get_tool(self, name: str) -> MCPToolSpec | None:
        return self._tools.get(name)

    def list_resources(self, role_scope: str = 'super_admin') -> list[dict[str, Any]]:
        return [
            {
                'uri': r.uri,
                'name': r.name,
                'description': r.description,
                'mimeType': r.mime_type,
            }
            for r in self._resources.values()
            if role_allows(role_scope, r.min_role)
        ]

    def get_resource(self, uri: str) -> MCPResourceSpec | None:
        return self._resources.get(uri)


registry = MCPRegistry()
