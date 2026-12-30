import json
import os
import urllib.error
import urllib.request
import uuid


class MuxlisaError(Exception):
    pass


def _headers():
    api_key = os.environ.get('MUXLISA_API_KEY', '')
    if not api_key:
        raise MuxlisaError('MUXLISA_API_KEY .env faylda kiritilmagan.')
    return {'x-api-key': api_key}


def _multipart(fields, file_field, file_name, file_bytes, content_type):
    boundary = f'----EduSphere{uuid.uuid4().hex}'
    lines = []
    for key, value in fields.items():
        if value is None or value == '':
            continue
        lines.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n')
    lines.append(
        f'--{boundary}\r\nContent-Disposition: form-data; name="{file_field}"; filename="{file_name}"\r\n'
        f'Content-Type: {content_type}\r\n\r\n'
    )
    body = ''.join(lines).encode('utf-8') + file_bytes + f'\r\n--{boundary}--\r\n'.encode('utf-8')
    return body, {'Content-Type': f'multipart/form-data; boundary={boundary}'}


def submit_audio(file_name, file_bytes, content_type='audio/wav', language='uz'):
    """Muxlisa async STT ga audio yuboradi. task_id qaytaradi."""
    url = os.environ.get('MUXLISA_STT_URL', 'https://service.muxlisa.uz/api/v1/async/stt')
    fields = {'language': language}
    body, extra_headers = _multipart(fields, 'audio', file_name, file_bytes, content_type)
    headers = {**_headers(), **extra_headers}
    req = urllib.request.Request(url, data=body, headers=headers, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        detail = e.read().decode('utf-8', errors='ignore')
        raise MuxlisaError(f'Muxlisa HTTP {e.code}: {detail}')
    except urllib.error.URLError as e:
        raise MuxlisaError(f'Muxlisa connection error: {e}')
    task_id = data.get('task_id')
    if not task_id:
        raise MuxlisaError(f'Muxlisa javobida task_id yo‘q: {data}')
    return task_id, data


def get_status(task_id):
    """Vazifa statusini qisqa so‘rov bilan olish."""
    base = os.environ.get('MUXLISA_STT_STATUS_URL', 'https://service.muxlisa.uz/api/v1/async/stt/status').rstrip('/')
    url = f'{base}/{task_id}'
    req = urllib.request.Request(url, headers={**_headers(), 'Content-Type': 'application/json'}, method='GET')
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        detail = e.read().decode('utf-8', errors='ignore')
        raise MuxlisaError(f'Muxlisa HTTP {e.code}: {detail}')
    except urllib.error.URLError as e:
        raise MuxlisaError(f'Muxlisa connection error: {e}')
