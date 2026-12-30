import json
import time

from core.services.groq import generate_text


SYSTEM_PROMPT = """Siz til imtihoni (IELTS/CEFR) bo'yicha tajribali baholovchisiz.
Faqat toza va to'liq JSON qaytaring (hech qanday qo'shimcha matn yoki markdown belgisiz).
Format:
{
  "score_pct": 0-100 oralig'idagi son,
  "feedback": "O'zbek tilida 2-4 jumlalik aniq va foydali umumiy tahlil",
  "criteria": {
    "task_achievement": 0-100 son,
    "coherence": 0-100 son,
    "vocabulary": 0-100 son,
    "grammar": 0-100 son
  },
  "strengths": ["kuchli tomon 1", "kuchli tomon 2"],
  "improvements": ["yaxshilash tavsiyasi 1", "yaxshilash tavsiyasi 2"],
  "mistakes": [
    {"phrase": "o'quvchi matnidagi AYNAN xato qism", "correction": "to'g'ri varianti", "reason": "o'zbek tilida qisqa tushuntirish"}
  ],
  "good_phrases": [
    {"phrase": "o'quvchi matnidagi AYNAN yaxshi/kuchli so'z yoki ibora", "reason": "o'zbek tilida qisqa izoh"}
  ],
  "model_answer": "Shu savol va so'z soni talablariga to'liq mos keladigan, yuqori darajadagi (B2-C1) tayyor namunaviy javob (kutilgan imtihon tilida)"
}
Muhim qoidalar:
- "mistakes" va "good_phrases" dagi "phrase" qiymatlari o'quvchi yozgan matndan AYNAN (harfma-harf) olinishi shart, shunda matnda rang bilan ajratib ko'rsatish mumkin bo'ladi.
- "model_answer" chiroyli xatboshilarga bo'lingan, to'liq va tabiiy javob bo'lsin.
- IELTS/CEFR mezonlariga qat'iy amal qilib baholang."""


def _normalize_mistakes(items):
    out = []
    if not isinstance(items, list):
        return out
    for item in items:
        if isinstance(item, dict):
            phrase = str(item.get('phrase') or '').strip()
            if phrase:
                out.append({
                    'phrase': phrase,
                    'correction': str(item.get('correction') or '').strip(),
                    'reason': str(item.get('reason') or '').strip(),
                })
    return out


def _normalize_good_phrases(items):
    out = []
    if not isinstance(items, list):
        return out
    for item in items:
        if isinstance(item, dict):
            phrase = str(item.get('phrase') or '').strip()
            if phrase:
                out.append({
                    'phrase': phrase,
                    'reason': str(item.get('reason') or '').strip(),
                })
        elif isinstance(item, str) and item.strip():
            out.append({'phrase': item.strip(), 'reason': "Yaxshi tanlangan so'z/ibora"})
    return out


def _build_result(raw_text):
    data = _parse_json(raw_text)
    if 'score_pct' not in data:
        raise ValueError(f"AI javobi noto'g'ri JSON formatda keldi: {raw_text[:200]}")

    score_pct = max(0.0, min(100.0, float(data.get('score_pct') or 0)))
    feedback = str(data.get('feedback') or '').strip()
    criteria = data.get('criteria') if isinstance(data.get('criteria'), dict) else {}
    strengths = data.get('strengths') if isinstance(data.get('strengths'), list) else []
    improvements = data.get('improvements') if isinstance(data.get('improvements'), list) else []
    mistakes = _normalize_mistakes(data.get('mistakes'))
    good_phrases = _normalize_good_phrases(data.get('good_phrases'))
    model_answer = str(data.get('model_answer') or '').strip()

    normalized = {
        **data,
        'score_pct': score_pct,
        'feedback': feedback,
        'criteria': criteria,
        'strengths': [str(s) for s in strengths if s],
        'improvements': [str(i) for i in improvements if i],
        'mistakes': mistakes,
        'good_phrases': good_phrases,
        'model_answer': model_answer,
    }
    return {
        'score_pct': score_pct,
        'feedback': feedback,
        'raw': normalized,
    }


def _call_ai_with_retry(full_prompt, max_tokens=3072, max_retries=3, retry_delay=1.5):
    """AI chaqiruvida xatolik chiqsa 1.5 soniya kutib qayta urinadi."""
    last_exc = None
    for attempt in range(1, max_retries + 1):
        try:
            raw = generate_text(full_prompt, max_tokens=max_tokens)
            return _build_result(raw)
        except Exception as exc:
            last_exc = exc
            if attempt < max_retries:
                time.sleep(retry_delay)
    raise last_exc


def evaluate_writing(prompt, answer_text, scale='cefr', expected_language='english'):
    user_prompt = (
        f"Savol (Writing): {prompt}\n\n"
        f"O'quvchi javobi:\n{answer_text}\n\n"
        f"Imtihon turi: {scale.upper()}\n"
        f"Kutilgan javob tili: {expected_language}\n"
        "Agar o'quvchi kutilgan tilda javob bermagan bo'lsa, ballni keskin pasaytiring va buni izohda aniq ko'rsating.\n"
        "Faqat belgilangan JSON formatda qaytaring."
    )
    return _call_ai_with_retry(f'{SYSTEM_PROMPT}\n\n{user_prompt}')


def evaluate_speaking_transcript(prompt, transcript, scale='ielts', expected_language='english'):
    user_prompt = (
        f"Savol (Speaking): {prompt}\n\n"
        f"O'quvchi nutqi (transkript):\n{transcript}\n\n"
        f"Imtihon turi: {scale.upper()}\n"
        f"Kutilgan nutq tili: {expected_language}\n"
        "Agar o'quvchi kutilgan tilda gapirmagan bo'lsa (masalan, ingliz tili imtihonida o'zbekcha gapirgan bo'lsa), "
        "ballni keskin pasaytiring va buni izohda aniq ko'rsating.\n"
        "Faqat belgilangan JSON formatda qaytaring."
    )
    return _call_ai_with_retry(f'{SYSTEM_PROMPT}\n\n{user_prompt}')


def _parse_json(text):
    text = (text or '').strip()
    if text.startswith('```'):
        text = text.strip('`')
        if text.lower().startswith('json'):
            text = text[4:].strip()
    try:
        parsed = json.loads(text)
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        start = text.find('{')
        end = text.rfind('}')
        if start >= 0 and end > start:
            try:
                parsed = json.loads(text[start:end + 1])
                if isinstance(parsed, dict):
                    return parsed
            except json.JSONDecodeError:
                pass
    return {'raw_text': text}
