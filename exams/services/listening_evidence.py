import re

from .reading_evidence import _extract_keywords, _format_answer_display, _split_sentences

# Og'zaki matnni o'qilishi qulay dialog/abzatslarga bo'lish uchun belgi andozasi
SPEAKER_SPLIT_RE = re.compile(
    r'(?<=[\.\!\?])\s+(?=(?:'
    r'[A-Z][a-zA-Z0-9\s]{1,22}:|'
    r'Question\s+(?:one|two|three|four|five|six|seven|eight|nine|ten|\d+)\b|'
    r'Extract\s+(?:one|two|three|four|\d+)\b|'
    r'Speaker\s+(?:one|two|three|four|five|six|\d+|[A-F])\b'
    r'))'
)


def _split_script_to_paragraphs(raw_script: str) -> list[str]:
    """Audio skriptni dialog qatorlari yoki qulay 2-3 jumlalik abzatslarga ajratadi."""
    text = (raw_script or '').strip()
    if not text:
        return []

    if '\n' in text:
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        if len(lines) >= 2:
            return lines

    chunks = [c.strip() for c in SPEAKER_SPLIT_RE.split(text) if c.strip()]
    if len(chunks) >= 2:
        return chunks

    # Monolog (masalan Part 4 ma'ruza) bo'lsa har 3 jumlada yangi abzats qilamiz
    sents = [s.strip() for _, _, s in _split_sentences(text) if s.strip()]
    if len(sents) <= 3:
        return [text]
    return [' '.join(sents[i:i + 3]) for i in range(0, len(sents), 3)]


def build_listening_review_parts(attempt):
    """
    Listening urinishi uchun 2 oynali tahlil ma'lumotlarini tuzadi:
    - Chap oyna: audio pleyer (MP3 yoki TTS) + dialog/abzatslarga ajratilgan to'liq tapescript
    - O'ng oyna: Partlar bo'yicha savollar, barcha MCQ variantlari (tanlangan vs to'g'ri),
      va har bir savol uchun 'Tahlil' + 'Jumlani eshitish' dalil xaritasi (evidence_map).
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
        raw_script = str(cfg.get('audio_script') or cfg.get('transcript') or cfg.get('tapescript') or '').strip()
        script_paragraphs = _split_script_to_paragraphs(raw_script)
        audio_url = str(cfg.get('audio_url') or '').strip()
        tts_lang = str(cfg.get('tts_lang') or 'en-GB').strip()
        headings = list(cfg.get('headings') or [])

        q_rows = []
        total_in_sec = max(len(questions), 1)
        for q_idx_in_sec, q in enumerate(questions):
            global_q_num += 1
            q_num = global_q_num
            ans = answers_by_qid.get(q.id)
            is_correct = bool(ans and ans.is_correct is True)
            user_val, correct_val = _format_answer_display(ans, q)
            payload = q.payload_json or {}
            options = payload.get('options') or []
            correct_idx = payload.get('correct_index')
            selected_idx = (ans.answer_json or {}).get('selected_index') if ans else None

            # MCQ variantlarini statusi bilan tayyorlaymiz (faqat radio/multiple-choice uchun)
            option_rows = []
            if options and payload.get('display') != 'select':
                for o_idx, opt_text in enumerate(options):
                    option_rows.append({
                        'letter': chr(65 + o_idx) if o_idx < 26 else str(o_idx + 1),
                        'text': str(opt_text),
                        'is_selected': (selected_idx is not None and int(selected_idx) == o_idx),
                        'is_correct': (correct_idx is not None and int(correct_idx) == o_idx),
                    })

            ev_entry = None
            if script_paragraphs:
                explicit = str(payload.get('evidence') or '').strip()

                # 1. Aniq kiritilgan evidence iqtibosi
                if explicit:
                    for p_idx, para in enumerate(script_paragraphs):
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
                                'quote': para[m.start():m.end()].strip(),
                            }
                            break

                # 2. Gap-fill: to'g'ri javob (accepted) aytilgan jumlani topish
                if not ev_entry and q.q_type == 'gap_fill':
                    for word in (payload.get('accepted') or []):
                        w = str(word).strip()
                        if not w:
                            continue
                        for p_idx, para in enumerate(script_paragraphs):
                            m = re.search(r'\b' + re.escape(w) + r'\b', para, flags=re.IGNORECASE)
                            if m:
                                for s_start, s_end, sent in _split_sentences(para):
                                    if s_start <= m.start() < s_end:
                                        ev_entry = {
                                            'part_idx': part_idx,
                                            'q_num': q_num,
                                            'is_correct': is_correct,
                                            'type': 'paragraph',
                                            'p_idx': p_idx,
                                            'start': s_start,
                                            'end': s_end,
                                            'quote': sent.strip(),
                                        }
                                        break
                            if ev_entry:
                                break
                        if ev_entry:
                            break

                # 3. Kalit so'zlar + tartib bo'yicha eng mos jumlani topish
                if not ev_entry:
                    query_parts = [
                        q.prompt or '',
                        str(payload.get('before') or ''),
                        str(payload.get('after') or ''),
                    ]
                    if correct_val and correct_val != '—' and len(correct_val) > 1:
                        query_parts.append(correct_val)
                    # Headings matching bo'lsa mos sarlavha matnini ham qo'shamiz
                    if headings and correct_val:
                        for h in headings:
                            if str(h.get('letter', '')).strip().lower() == correct_val.strip().lower():
                                query_parts.append(str(h.get('text') or ''))
                                break

                    q_kws = _extract_keywords(' '.join(query_parts))
                    # Listening savollari odatda skript bo'ylab ketma-ket keladi — taxminiy pozitsiya
                    expected_ratio = q_idx_in_sec / total_in_sec
                    total_paras = max(len(script_paragraphs), 1)

                    best_score = (0, 0, -999.0)
                    best_loc = None
                    for p_idx, para in enumerate(script_paragraphs):
                        para_ratio = p_idx / total_paras
                        proximity = -abs(para_ratio - expected_ratio)
                        for s_start, s_end, sent in _split_sentences(para):
                            s_kws = _extract_keywords(sent)
                            common = q_kws & s_kws
                            if common:
                                score = (len(common), sum(len(w) for w in common), proximity)
                                if score > best_score:
                                    best_score = score
                                    best_loc = (p_idx, s_start, s_end, sent.strip())

                    if best_loc and best_score[0] >= 1:
                        ev_entry = {
                            'part_idx': part_idx,
                            'q_num': q_num,
                            'is_correct': is_correct,
                            'type': 'paragraph',
                            'p_idx': best_loc[0],
                            'start': best_loc[1],
                            'end': best_loc[2],
                            'quote': best_loc[3],
                        }
                    else:
                        # Oxirgi zaxira: tartib bo'yicha mos abzatsning birinchi jumlasi
                        fallback_p = min(len(script_paragraphs) - 1, int(expected_ratio * len(script_paragraphs)))
                        sents = _split_sentences(script_paragraphs[fallback_p])
                        if sents:
                            ev_entry = {
                                'part_idx': part_idx,
                                'q_num': q_num,
                                'is_correct': is_correct,
                                'type': 'paragraph',
                                'p_idx': fallback_p,
                                'start': sents[0][0],
                                'end': sents[0][1],
                                'quote': sents[0][2].strip(),
                            }

            if ev_entry:
                evidence_map[str(q_num)] = ev_entry

            q_rows.append({
                'q_num': q_num,
                'question': q,
                'is_correct': is_correct,
                'user_val': user_val,
                'correct_val': correct_val,
                'option_rows': option_rows,
                'before': payload.get('before', ''),
                'after': payload.get('after', ''),
                'explain': payload.get('explain', ''),
                'has_evidence': bool(ev_entry),
                'quote': ev_entry['quote'] if ev_entry else '',
            })

        correct_in_part = sum(1 for r in q_rows if r['is_correct'])
        parts.append({
            'part_idx': part_idx,
            'section': sec,
            'audio_url': audio_url,
            'tts_lang': tts_lang,
            'raw_script': raw_script,
            'paragraphs': script_paragraphs,
            'headings_title': cfg.get('headings_title', ''),
            'headings': headings,
            'questions': q_rows,
            'correct_in_part': correct_in_part,
            'wrong_in_part': len(q_rows) - correct_in_part,
            'total_in_part': len(q_rows),
        })

    return parts, evidence_map
