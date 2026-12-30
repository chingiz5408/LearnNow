import re

from django.utils.html import escape
from django.utils.safestring import mark_safe

from .scoring.cefr import CEFRScorer
from .scoring.ielts import IELTSScorer

CRITERIA_META = [
    ('task_achievement', 'Task Response / Mazmun'),
    ('coherence', 'Coherence & Cohesion / Izchillik'),
    ('vocabulary', 'Lexical Resource / Lug‘at boyligi'),
    ('grammar', 'Grammatical Range / Grammatika'),
]


def _render_writing_highlights(text: str, task_idx: int, mistakes: list, good_phrases: list):
    """
    Insho matni ichida xatolarni qizil (data-wr-err) va kuchli iboralarni yashil (data-wr-good)
    qilib belgilaydi. Ustma-ust tushmasligi uchun spanlarni tartiblab chiqadi.
    """
    if not text:
        return mark_safe('')

    spans = []
    for idx, m in enumerate(mistakes, start=1):
        phrase = str(m.get('phrase') or '').strip()
        if not phrase:
            continue
        match = re.search(re.escape(phrase), text, flags=re.IGNORECASE)
        if match:
            tip = f"{m.get('correction', '')} — {m.get('reason', '')}".strip(' —')
            spans.append((match.start(), match.end(), 'err', idx, tip))

    for idx, g in enumerate(good_phrases, start=1):
        phrase = str(g.get('phrase') or '').strip()
        if not phrase:
            continue
        match = re.search(re.escape(phrase), text, flags=re.IGNORECASE)
        if match:
            tip = str(g.get('reason') or "Kuchli so'z/ibora").strip()
            spans.append((match.start(), match.end(), 'good', idx, tip))

    if not spans:
        return mark_safe(escape(text))

    # Xatolarga ustuvorlik beramiz, keyin uzunroq iboraga
    spans.sort(key=lambda s: (s[0], 0 if s[2] == 'err' else 1, -(s[1] - s[0])))
    accepted = []
    last_end = 0
    for start, end, kind, idx, tip in spans:
        if start >= last_end and end > start:
            accepted.append((start, end, kind, idx, tip))
            last_end = end

    parts = []
    cursor = 0
    for start, end, kind, idx, tip in accepted:
        if start > cursor:
            parts.append(escape(text[cursor:start]))
        seg = escape(text[start:end])
        if kind == 'err':
            parts.append(
                f'<mark class="ai-hl-error" id="wr-t{task_idx}-m{idx}" '
                f'data-wr-err="t{task_idx}-m{idx}" title="{escape(tip)}">'
                f'<span class="wr-err-num">{idx}</span>{seg}</mark>'
            )
        else:
            parts.append(
                f'<mark class="ai-hl-good" id="wr-t{task_idx}-g{idx}" '
                f'data-wr-good="t{task_idx}-g{idx}" title="{escape(tip)}">{seg}</mark>'
            )
        cursor = end

    if cursor < len(text):
        parts.append(escape(text[cursor:]))
    return mark_safe(''.join(parts))


def _build_corrected_essay(text: str, mistakes: list):
    """O'quvchining o'z inshosidagi xatolarni tuzatib, yangi variantini yashil highlight qilib chiqaradi."""
    if not text:
        return mark_safe('')

    spans = []
    for idx, m in enumerate(mistakes, start=1):
        phrase = str(m.get('phrase') or '').strip()
        correction = str(m.get('correction') or '').strip()
        if not phrase or not correction:
            continue
        match = re.search(re.escape(phrase), text, flags=re.IGNORECASE)
        if match:
            spans.append((match.start(), match.end(), phrase, correction))

    if not spans:
        return mark_safe(escape(text))

    spans.sort(key=lambda s: (s[0], -(s[1] - s[0])))
    accepted = []
    last_end = 0
    for start, end, orig_p, corr_p in spans:
        if start >= last_end and end > start:
            accepted.append((start, end, orig_p, corr_p))
            last_end = end

    parts = []
    cursor = 0
    for start, end, orig_p, corr_p in accepted:
        if start > cursor:
            parts.append(escape(text[cursor:start]))
        parts.append(
            f'<mark class="wr-corr-hl" title="Oldingi: {escape(orig_p)}">{escape(corr_p)}</mark>'
        )
        cursor = end
    if cursor < len(text):
        parts.append(escape(text[cursor:]))
    return mark_safe(''.join(parts))


def build_writing_review_tasks(attempt):
    """Writing urinishi uchun 2 oynali tahlil studiyasi ma'lumotlarini tayyorlaydi."""
    is_ielts = bool(attempt.exam and attempt.exam.exam_family == 'ielts')
    ielts_scorer = IELTSScorer()
    cefr_scorer = CEFRScorer()

    answers = list(
        attempt.answers.select_related('question', 'question__section')
        .order_by('question__section__order_no', 'question__order_no', 'id')
    )

    tasks = []
    for idx, ans in enumerate(answers):
        q = ans.question
        sec = q.section if q else None
        payload = (q.payload_json or {}) if q else {}
        sec_cfg = (sec.config_json or {}) if sec else {}
        raw = ans.ai_raw_json if isinstance(ans.ai_raw_json, dict) else {}

        essay_text = str((ans.answer_json or {}).get('text') or '').strip()
        word_count = len(essay_text.split()) if essay_text else 0

        # Minimal tavsiya etilgan so'z soni
        min_words = int(payload.get('min_words') or sec_cfg.get('min_words') or 0)
        if not min_words:
            if is_ielts:
                min_words = 150 if idx == 0 else 250
            else:
                min_words = 120 if idx == 0 else 180

        score_pct = float(raw.get('score_pct') or 0)
        if not score_pct and ans.max_score:
            score_pct = round(float(ans.score_awarded or 0) / float(ans.max_score) * 100, 1)

        if is_ielts:
            task_score_label = f'Band {ielts_scorer.pct_to_band(score_pct):.1f}'
        else:
            pts75 = cefr_scorer.pct_to_75_points(score_pct)
            task_score_label = f'{cefr_scorer.level_from_75_points(pts75)} ({pts75}/75)'

        raw_criteria = raw.get('criteria') if isinstance(raw.get('criteria'), dict) else {}
        criteria_rows = []
        for key, label in CRITERIA_META:
            val = raw_criteria.get(key)
            if val is None:
                continue
            pct = max(0, min(100, int(round(float(val)))))
            if is_ielts:
                sub_val = f'Band {ielts_scorer.pct_to_band(pct):.1f}'
            else:
                sub_val = f'{pct}%'
            bar_cls = 'bar-high' if pct >= 70 else ('bar-mid' if pct >= 50 else 'bar-low')
            criteria_rows.append({
                'key': key,
                'label': label,
                'pct': pct,
                'display': sub_val,
                'bar_cls': bar_cls,
            })

        mistakes = raw.get('mistakes') if isinstance(raw.get('mistakes'), list) else []
        good_phrases = raw.get('good_phrases') if isinstance(raw.get('good_phrases'), list) else []

        mistakes_indexed = [
            {
                'idx': m_i,
                'err_key': f't{idx}-m{m_i}',
                'phrase': m.get('phrase', ''),
                'correction': m.get('correction', ''),
                'reason': m.get('reason', ''),
            }
            for m_i, m in enumerate(mistakes, start=1)
            if isinstance(m, dict) and m.get('phrase')
        ]

        good_indexed = [
            {
                'idx': g_i,
                'good_key': f't{idx}-g{g_i}',
                'phrase': g.get('phrase', ''),
                'reason': g.get('reason', ''),
            }
            for g_i, g in enumerate(good_phrases, start=1)
            if isinstance(g, dict) and g.get('phrase')
        ]

        tasks.append({
            'task_idx': idx,
            'title': (sec.title if sec else f'Task {idx + 1}'),
            'prompt': (q.prompt if q else ''),
            'answer_id': str(ans.id),
            'ai_status': ans.ai_status,
            'essay_text': essay_text,
            'highlighted_essay': _render_writing_highlights(essay_text, idx, mistakes, good_phrases),
            'corrected_essay': _build_corrected_essay(essay_text, mistakes),
            'word_count': word_count,
            'min_words': min_words,
            'word_ok': word_count >= min_words,
            'score_pct': round(score_pct),
            'task_score_label': task_score_label,
            'score_awarded': ans.score_awarded,
            'max_score': ans.max_score,
            'criteria': criteria_rows,
            'feedback': ans.ai_feedback or raw.get('feedback', ''),
            'mistakes': mistakes_indexed,
            'good_phrases': good_indexed,
            'strengths': raw.get('strengths') or [],
            'improvements': raw.get('improvements') or [],
            'model_answer': raw.get('model_answer') or '',
        })

    return tasks
