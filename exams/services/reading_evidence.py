import re
from collections import defaultdict

from django.utils.html import escape
from django.utils.safestring import mark_safe

STOPWORDS = {
    'the', 'and', 'for', 'that', 'with', 'this', 'from', 'have', 'were', 'was',
    'are', 'not', 'but', 'what', 'when', 'where', 'which', 'who', 'why', 'how',
    'they', 'their', 'them', 'there', 'into', 'about', 'more', 'most', 'only',
    'also', 'than', 'then', 'does', 'did', 'has', 'had', 'can', 'could', 'would',
    'should', 'will', 'been', 'being', 'true', 'false', 'given', 'information',
    'choose', 'best', 'heading', 'paragraph', 'according', 'author', 'writer',
    'passage', 'text', 'statement', 'question', 'gap', 'one', 'word',
}


def _extract_keywords(text):
    words = re.findall(r'[a-zA-Z0-9]{3,}', (text or '').lower())
    return {w for w in words if w not in STOPWORDS}


def _split_sentences(paragraph):
    """Matnni jumlalarga ajratib (start, end, sentence) qaytaradi."""
    out = []
    for m in re.finditer(r'[^.!?\n]+[.!?]?', paragraph):
        s = m.group(0)
        if s.strip():
            out.append((m.start(), m.end(), s))
    return out


def _format_answer_display(answer, question):
    """Foydalanuvchi javobi va to'g'ri javobni o'qilishi qulay matnga aylantiradi."""
    payload = question.payload_json or {}
    options = payload.get('options') or []
    correct_idx = payload.get('correct_index')
    accepted = payload.get('accepted') or []

    user_val = 'Javob berilmagan'
    correct_val = '—'

    if question.q_type == 'gap_fill' and accepted:
        typed = (answer.answer_json or {}).get('text', '').strip() if answer else ''
        user_val = typed or 'Javob berilmagan'
        correct_val = ' / '.join(str(a) for a in accepted)
    elif options:
        sel = (answer.answer_json or {}).get('selected_index') if answer else None
        if sel is not None and 0 <= int(sel) < len(options):
            user_val = str(options[int(sel)])
        if correct_idx is not None and 0 <= int(correct_idx) < len(options):
            correct_val = str(options[int(correct_idx)])

    return user_val, correct_val


def _highlight_paragraph(paragraph, matches):
    """
    paragraph ichidagi (start, end, q_num, is_correct) spanlarni xavfsiz <mark> bilan o'raydi.
    """
    if not matches:
        return mark_safe(escape(paragraph))

    # Ustma-ust tushmasligi uchun saralash
    matches.sort(key=lambda m: (m[0], -(m[1] - m[0])))
    accepted = []
    last_end = 0
    for start, end, q_num, is_correct in matches:
        if start >= last_end and end > start:
            accepted.append((start, end, q_num, is_correct))
            last_end = end

    parts = []
    cursor = 0
    for start, end, q_num, is_correct in accepted:
        if start > cursor:
            parts.append(escape(paragraph[cursor:start]))
        status_cls = 'ev-ok' if is_correct else 'ev-miss'
        parts.append(
            f'<mark class="ev-hl {status_cls}" id="ev-q-{q_num}" data-ev-q="{q_num}">'
            f'<span class="ev-badge">{q_num}</span>'
            f'{escape(paragraph[start:end])}'
            f'</mark>'
        )
        cursor = end
    if cursor < len(paragraph):
        parts.append(escape(paragraph[cursor:]))
    return mark_safe(''.join(parts))


def build_reading_review_parts(attempt):
    """
    Reading urinishi uchun har bir Part/Passage bo'yicha:
    - chap oynada toza matn va har bir savol uchun aniq dalil koordinatalari (evidence_map)
    - o'ng oynada o'quvchi javobi vs to'g'ri javob va 'Tahlil' tugmasi ma'lumotlarini tuzadi.
    """
    answers_by_qid = {
        a.question_id: a
        for a in attempt.answers.select_related('question', 'question__section').all()
        if a.question_id
    }
    sections = list(
        attempt.exam.sections.prefetch_related('questions').order_by('order_no')
    )

    parts = []
    evidence_map = {}
    global_q_num = 0

    for part_idx, sec in enumerate(sections):
        cfg = sec.config_json or {}
        questions = list(sec.questions.all().order_by('order_no'))
        passage = cfg.get('passage') or {}
        raw_paragraphs = list(passage.get('paragraphs') or [])
        info_texts = list(cfg.get('info_texts') or [])
        headings = list(cfg.get('headings') or [])

        q_rows = []
        for q in questions:
            global_q_num += 1
            q_num = global_q_num
            ans = answers_by_qid.get(q.id)
            is_correct = bool(ans and ans.is_correct is True)
            user_val, correct_val = _format_answer_display(ans, q)
            payload = q.payload_json or {}
            ev_entry = None

            # 1. Agar Part 2 info_texts (A-J) bo'lsa -> mos kartani topamiz
            if info_texts and payload.get('options') and payload.get('correct_index') is not None:
                c_idx = int(payload['correct_index'])
                if 0 <= c_idx < len(payload['options']):
                    letter = str(payload['options'][c_idx])
                    ev_entry = {
                        'part_idx': part_idx,
                        'q_num': q_num,
                        'is_correct': is_correct,
                        'type': 'info',
                        'letter': letter,
                    }

            # 2. Agar Headings (A-H / i-viii) bo'lsa -> mos sarlavha + matndagi tegishli paragrafni topamiz
            if not ev_entry and headings and payload.get('display') == 'select' and payload.get('options') and payload.get('correct_index') is not None:
                c_idx = int(payload['correct_index'])
                if 0 <= c_idx < len(payload['options']):
                    code = str(payload['options'][c_idx])
                    ev_entry = {
                        'part_idx': part_idx,
                        'q_num': q_num,
                        'is_correct': is_correct,
                        'type': 'heading',
                        'letter': code,
                    }
                    # Agar savolda "Paragraph A" / "Section B" ko'rsatilgan bo'lsa, matndagi o'sha paragrafni ham biriktiramiz
                    m_para = re.search(r'(?:Paragraph|Section)\s+([A-Z])\b', q.prompt or '', flags=re.IGNORECASE)
                    if m_para and raw_paragraphs:
                        p_letter = m_para.group(1).upper()
                        for p_idx, para in enumerate(raw_paragraphs):
                            if re.match(rf'^\s*(?:Paragraph\s+)?{p_letter}[\.\:\)\s\-]', para, flags=re.IGNORECASE):
                                sents = _split_sentences(para)
                                if sents:
                                    ev_entry['p_idx'] = p_idx
                                    ev_entry['start'] = sents[0][0]
                                    ev_entry['end'] = sents[0][1]
                                break

            # 3. Passage matnidan aniq dalil jumlasini / so'zini topish
            if raw_paragraphs and not ev_entry:
                explicit = str(payload.get('evidence') or '').strip()

                # 3a. Aniq evidence berilgan bo'lsa
                if explicit:
                    for p_idx, para in enumerate(raw_paragraphs):
                        m = re.search(re.escape(explicit), para, flags=re.IGNORECASE)
                        if m:
                            ev_entry = {
                                'part_idx': part_idx,
                                'q_num': q_num,
                                'is_correct': is_correct,
                                'type': 'paragraph',
                                'p_idx': p_idx,
                                'start': m.start(),
                                'end': m.end(),
                            }
                            break

                # 3b. Gap-fill uchun (1) _____ yoki to'g'ri so'z turgan jumlani topish
                if not ev_entry and q.q_type == 'gap_fill':
                    gap_marker = f'({q.order_no}) _____'
                    for p_idx, para in enumerate(raw_paragraphs):
                        pos = para.find(gap_marker)
                        if pos >= 0:
                            ev_entry = {
                                'part_idx': part_idx,
                                'q_num': q_num,
                                'is_correct': is_correct,
                                'type': 'paragraph',
                                'p_idx': p_idx,
                                'start': pos,
                                'end': pos + len(gap_marker),
                            }
                            break
                    if not ev_entry:
                        for word in (payload.get('accepted') or []):
                            w = str(word).strip()
                            if not w:
                                continue
                            for p_idx, para in enumerate(raw_paragraphs):
                                m = re.search(r'\b' + re.escape(w) + r'\b', para, flags=re.IGNORECASE)
                                if m:
                                    for s_start, s_end, _ in _split_sentences(para):
                                        if s_start <= m.start() < s_end:
                                            ev_entry = {
                                                'part_idx': part_idx,
                                                'q_num': q_num,
                                                'is_correct': is_correct,
                                                'type': 'paragraph',
                                                'p_idx': p_idx,
                                                'start': s_start,
                                                'end': s_end,
                                            }
                                            break
                                if ev_entry:
                                    break
                            if ev_entry:
                                break

                # 3c. MCQ / TFNG / YNNG uchun eng mos dalil jumlasini keyword overlap bilan topish
                if not ev_entry:
                    query_text = q.prompt
                    if correct_val and correct_val.upper() not in ('TRUE', 'FALSE', 'YES', 'NO', 'NOT GIVEN', 'NO INFORMATION', '—'):
                        query_text += ' ' + correct_val
                    q_kws = _extract_keywords(query_text)
                    best_score = (0, 0)
                    best_loc = None
                    for p_idx, para in enumerate(raw_paragraphs):
                        for s_start, s_end, sent in _split_sentences(para):
                            s_kws = _extract_keywords(sent)
                            common = q_kws & s_kws
                            if common:
                                # Avval mos so'zlar soni, teng bo'lsa uzunroq (nodirroq) so'zlar ustun
                                score = (len(common), sum(len(w) for w in common))
                                if score > best_score:
                                    best_score = score
                                    best_loc = (p_idx, s_start, s_end)
                    if best_loc and best_score[0] >= 1:
                        ev_entry = {
                            'part_idx': part_idx,
                            'q_num': q_num,
                            'is_correct': is_correct,
                            'type': 'paragraph',
                            'p_idx': best_loc[0],
                            'start': best_loc[1],
                            'end': best_loc[2],
                        }

            if ev_entry:
                evidence_map[str(q_num)] = ev_entry

            q_rows.append({
                'q_num': q_num,
                'question': q,
                'is_correct': is_correct,
                'user_val': user_val,
                'correct_val': correct_val,
                'explain': payload.get('explain', ''),
                'has_evidence': bool(ev_entry),
            })

        parts.append({
            'part_idx': part_idx,
            'section': sec,
            'passage_title': passage.get('title', ''),
            'paragraphs': raw_paragraphs,
            'info_title': cfg.get('info_title', ''),
            'info_texts': info_texts,
            'headings_title': cfg.get('headings_title', ''),
            'headings': headings,
            'questions': q_rows,
            'correct_in_part': sum(1 for r in q_rows if r['is_correct']),
            'total_in_part': len(q_rows),
        })

    return parts, evidence_map
