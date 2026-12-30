import hmac
import json
import os

from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import MCPApiToken, MCPAuditLog
from .registry import (
    MCPActor,
    registry,
    reset_current_mcp_actor,
    role_allows,
    set_current_mcp_actor,
)

MCP_PROTOCOL_VERSION = '2025-03-26'
SERVER_INFO = {
    'name': 'learnnow-mcp',
    'version': '2.0.0',
}


def _extract_bearer(request) -> str:
    auth_header = request.headers.get('Authorization', '').strip()
    if auth_header.lower().startswith('bearer '):
        return auth_header[7:].strip()
    return request.headers.get('X-MCP-API-Key', '').strip()


def _resolve_mcp_actor(request) -> MCPActor | None:
    """
    Kimning nomidan kirilganini va uning huquq darajasini (teacher vs super_admin) aniqlaydi:
    1) Shaxsiy MCPApiToken (mcp_...) -> aynan o'sha ustoz/admin + uning role_scope huquqi
    2) Master MCP_API_KEY (.env) -> super_admin (orqaga moslik uchun)
    3) Django sessiyasi -> superuser/admin (super_admin) yoki teacher (teacher)
    """
    provided = _extract_bearer(request)
    if provided:
        # 1. Shaxsiy bazadagi token (mcp_...)
        if provided.startswith('mcp_'):
            tok = MCPApiToken.authenticate(provided)
            if not tok:
                return None
            uname = tok.user.full_name or tok.user.username
            return MCPActor(
                user=tok.user,
                token=tok,
                role_scope=tok.role_scope,
                label=f'{uname} ({tok.name})',
            )

        # 2. Legacy Master MCP_API_KEY (.env)
        expected = os.environ.get('MCP_API_KEY', '').strip()
        if expected and hmac.compare_digest(provided, expected):
            return MCPActor(
                user=None,
                token=None,
                role_scope=MCPApiToken.RoleScope.SUPER_ADMIN,
                label='Master MCP_API_KEY',
            )
        return None

    # 3. Django login sessiyasi
    user = getattr(request, 'user', None)
    if user and getattr(user, 'is_authenticated', False):
        uname = user.full_name or user.username
        if user.is_superuser or user.is_staff or getattr(user, 'role', '') == 'admin':
            return MCPActor(
                user=user,
                token=None,
                role_scope=MCPApiToken.RoleScope.SUPER_ADMIN,
                label=f'{uname} (session)',
            )
        if getattr(user, 'role', '') == 'teacher':
            return MCPActor(
                user=user,
                token=None,
                role_scope=MCPApiToken.RoleScope.TEACHER,
                label=f'{uname} (session)',
            )
    return None


def _summarize_args(arguments: dict) -> str:
    safe = {}
    for k, v in (arguments or {}).items():
        if 'base64' in k.lower() and isinstance(v, str) and len(v) > 60:
            safe[k] = f'<base64:{len(v)} chars>'
        elif isinstance(v, str) and len(v) > 160:
            safe[k] = v[:157] + '...'
        else:
            safe[k] = v
    try:
        return json.dumps(safe, ensure_ascii=False)[:1500]
    except Exception:
        return str(safe)[:500]


def _log_audit(actor: MCPActor, tool_name: str, arguments: dict, status: str, error_message: str = ''):
    try:
        MCPAuditLog.objects.create(
            user=actor.user,
            token=actor.token,
            actor_label=actor.label[:140],
            role_scope=actor.role_scope[:20],
            tool_name=tool_name[:80],
            arguments_summary=_summarize_args(arguments),
            status=status,
            error_message=(error_message or '')[:320],
        )
    except Exception:
        pass


def _rpc_result(req_id, result):
    return JsonResponse({'jsonrpc': '2.0', 'id': req_id, 'result': result})


def _rpc_error(req_id, code: int, message: str, status: int = 200):
    return JsonResponse(
        {'jsonrpc': '2.0', 'id': req_id, 'error': {'code': code, 'message': message}},
        status=status,
    )


def mcp_info_view(request):
    """MCP server holati, joriy kimlik va unga ruxsat etilgan tool/resurslar ro'yxati."""
    actor = _resolve_mcp_actor(request)
    if not actor:
        return JsonResponse({'error': 'Forbidden: Admin/Teacher MCP token required'}, status=401)
    return JsonResponse({
        'server': SERVER_INFO,
        'actor': actor.label,
        'role_scope': actor.role_scope,
        'protocolVersion': MCP_PROTOCOL_VERSION,
        'endpoint': request.build_absolute_uri('/mcp/'),
        'authRequired': True,
        'tools': [t['name'] for t in registry.list_tools(actor.role_scope)],
        'resources': [r['uri'] for r in registry.list_resources(actor.role_scope)],
    })


@csrf_exempt
def mcp_rpc_view(request):
    """
    MCP (Model Context Protocol) Streamable HTTP JSON-RPC 2.0 endpoint
    (Shaxsiy token + Teacher/Super Admin rol izolyatsiyasi + Audit Log).
    """
    if request.method == 'GET':
        return mcp_info_view(request)

    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    actor = _resolve_mcp_actor(request)
    if not actor:
        return _rpc_error(None, -32001, 'Unauthorized: invalid or missing MCP token', status=401)

    try:
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return _rpc_error(None, -32700, 'Parse error: invalid JSON', status=400)

    if not isinstance(payload, dict) or payload.get('jsonrpc') != '2.0':
        return _rpc_error(payload.get('id') if isinstance(payload, dict) else None, -32600, 'Invalid Request', status=400)

    method = payload.get('method', '')
    params = payload.get('params') or {}
    req_id = payload.get('id')

    if method == 'notifications/initialized' or (req_id is None and method.startswith('notifications/')):
        return HttpResponse(status=202)

    if method == 'initialize':
        client_version = params.get('protocolVersion') or MCP_PROTOCOL_VERSION
        return _rpc_result(req_id, {
            'protocolVersion': client_version,
            'capabilities': {
                'tools': {'listChanged': False},
                'resources': {'subscribe': False, 'listChanged': False},
            },
            'serverInfo': SERVER_INFO,
        })

    if method == 'ping':
        return _rpc_result(req_id, {})

    if method == 'tools/list':
        return _rpc_result(req_id, {'tools': registry.list_tools(actor.role_scope)})

    if method == 'tools/call':
        tool_name = params.get('name', '')
        arguments = params.get('arguments') or {}
        if not isinstance(arguments, dict):
            return _rpc_error(req_id, -32602, 'Invalid params: arguments must be an object')

        spec = registry.get_tool(tool_name)
        if not spec:
            return _rpc_error(req_id, -32601, f'Unknown tool: {tool_name}')

        # Qat'iy rol tekshiruvi (O'qituvchi Super Admin toollariga kira olmaydi!)
        if not role_allows(actor.role_scope, spec.min_role):
            msg = f"Ruxsat rad etildi: '{tool_name}' faqat Super Admin uchun."
            _log_audit(actor, tool_name, arguments, MCPAuditLog.Status.DENIED, msg)
            return _rpc_error(req_id, -32003, msg, status=403)

        ctx_token = set_current_mcp_actor(actor)
        try:
            output = spec.handler(**arguments)
            is_err = isinstance(output, dict) and bool(output.get('error'))
            _log_audit(
                actor,
                tool_name,
                arguments,
                MCPAuditLog.Status.DENIED if (is_err and 'Ruxsat' in str(output.get('error'))) else (MCPAuditLog.Status.ERROR if is_err else MCPAuditLog.Status.OK),
                str(output.get('error', '')) if is_err else '',
            )
            text = output if isinstance(output, str) else json.dumps(output, ensure_ascii=False, indent=2)
            return _rpc_result(req_id, {
                'content': [{'type': 'text', 'text': text}],
                'isError': is_err,
            })
        except TypeError as exc:
            _log_audit(actor, tool_name, arguments, MCPAuditLog.Status.ERROR, str(exc))
            return _rpc_error(req_id, -32602, f'Invalid tool arguments: {exc}')
        except Exception as exc:
            _log_audit(actor, tool_name, arguments, MCPAuditLog.Status.ERROR, str(exc))
            return _rpc_result(req_id, {
                'content': [{'type': 'text', 'text': f'Tool error: {exc}'}],
                'isError': True,
            })
        finally:
            reset_current_mcp_actor(ctx_token)

    if method == 'resources/list':
        return _rpc_result(req_id, {'resources': registry.list_resources(actor.role_scope)})

    if method == 'resources/read':
        uri = params.get('uri', '')
        spec = registry.get_resource(uri)
        if not spec:
            return _rpc_error(req_id, -32602, f'Unknown resource URI: {uri}')
        if not role_allows(actor.role_scope, spec.min_role):
            msg = f"Ruxsat rad etildi: '{uri}' faqat Super Admin uchun."
            _log_audit(actor, f'resource:{uri}', {}, MCPAuditLog.Status.DENIED, msg)
            return _rpc_error(req_id, -32003, msg, status=403)
        ctx_token = set_current_mcp_actor(actor)
        try:
            data = spec.handler()
            text = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=2)
            return _rpc_result(req_id, {
                'contents': [{
                    'uri': spec.uri,
                    'mimeType': spec.mime_type,
                    'text': text,
                }]
            })
        finally:
            reset_current_mcp_actor(ctx_token)

    return _rpc_error(req_id, -32601, f'Method not found: {method}')
