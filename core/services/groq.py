import json
import os
import urllib.error
import urllib.request
import uuid


class GroqError(Exception):
    pass


def _base_headers(api_key, content_type='application/json'):
    headers = {
        'Authorization': f'Bearer {api_key}',
        # Groq/Cloudflare ba'zi muhitlarda oddiy Python User-Agent ni rad etadi
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36',
        'Accept': 'application/json',
    }
    if content_type:
        headers['Content-Type'] = content_type
    return headers


def _post_json(url, headers, body):
    data = json.dumps(body).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers=headers, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        detail = e.read().decode('utf-8', errors='ignore')
        raise GroqError(f'Groq HTTP {e.code}: {detail}')
    except urllib.error.URLError as e:
        raise GroqError(f'Groq connection error: {e}')


def _multipart(fields, file_field, file_name, file_bytes, content_type):
    boundary = f'----EduSphereGroq{uuid.uuid4().hex}'
    parts = []
    for key, value in fields.items():
        if value is None or value == '':
            continue
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n'.encode('utf-8')
        )
    parts.append(
        (
            f'--{boundary}\r\nContent-Disposition: form-data; name="{file_field}"; filename="{file_name}"\r\n'
            f'Content-Type: {content_type}\r\n\r\n'
        ).encode('utf-8')
    )
    parts.append(file_bytes)
    parts.append(f'\r\n--{boundary}--\r\n'.encode('utf-8'))
    return b''.join(parts), f'multipart/form-data; boundary={boundary}'


def generate_text(prompt, model=None, max_tokens=2048):
    """Groq responses API orqali matn generatsiya qilish (openai-compatible)."""
    api_key = os.environ.get('GROQ_API_KEY', '')
    base_url = os.environ.get('GROQ_BASE_URL', 'https://api.groq.com/openai/v1').rstrip('/')
    model = model or os.environ.get('GROQ_MODEL', 'openai/gpt-oss-20b')

    if not api_key:
        raise GroqError('GROQ_API_KEY .env faylda kiritilmagan.')

    headers = _base_headers(api_key, content_type='application/json')
    body = {
        'model': model,
        'input': prompt,
        'max_output_tokens': max_tokens,
    }
    data = _post_json(f'{base_url}/responses', headers, body)

    output_text = data.get('output_text')
    if output_text:
        return output_text.strip()

    # Ba'zi response shakllarida output[].content[].text bo'ladi
    for item in data.get('output', []) or []:
        for c in item.get('content', []) or []:
            if c.get('type') == 'output_text' and c.get('text'):
                return c['text'].strip()
    raise GroqError('Groq javobida matn topilmadi.')


def transcribe_audio(file_name, file_bytes, content_type='audio/webm', language=None, model=None):
    """Groq Whisper API orqali audioni matnga aylantirish (ingliz va boshqa tillar uchun)."""
    api_key = os.environ.get('GROQ_API_KEY', '')
    base_url = os.environ.get('GROQ_BASE_URL', 'https://api.groq.com/openai/v1').rstrip('/')
    model = model or os.environ.get('GROQ_STT_MODEL', 'whisper-large-v3-turbo')

    if not api_key:
        raise GroqError('GROQ_API_KEY .env faylda kiritilmagan.')

    fields = {'model': model, 'response_format': 'json'}
    if language:
        fields['language'] = language

    body, mp_content_type = _multipart(fields, 'file', file_name or 'audio.webm', file_bytes, content_type or 'audio/webm')
    headers = _base_headers(api_key, content_type=mp_content_type)
    req = urllib.request.Request(f'{base_url}/audio/transcriptions', data=body, headers=headers, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        detail = e.read().decode('utf-8', errors='ignore')
        raise GroqError(f'Groq Whisper HTTP {e.code}: {detail}')
    except urllib.error.URLError as e:
        raise GroqError(f'Groq Whisper connection error: {e}')

    text = (data.get('text') or '').strip()
    return text, data
