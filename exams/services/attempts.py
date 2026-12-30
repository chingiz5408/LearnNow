from django.utils import timezone

from exams.services.scoring.registry import get_scorer


def build_answers_payload(attempt):
    """Attemptdagi baholangan javoblardan scorer uchun payload yig'adi."""
    payload = []
    for ans in attempt.answers.all():
        if ans.is_correct is not None or ans.ai_status == 'evaluated':
            payload.append({
                'is_correct': ans.is_correct,
                'score_awarded': float(ans.score_awarded or 0),
                'max_score': float(ans.max_score) if ans.max_score is not None else None,
            })
    return payload


def evaluate_attempt(attempt, answers_payload=None):
    """
    Attemptni baholash.
    answers_payload berilmasa, attempt.answers dan avtomatik yig'iladi.
    """
    if answers_payload is None:
        answers_payload = build_answers_payload(attempt)
    exam_family = None
    if attempt.exam_id and attempt.exam:
        exam_family = attempt.exam.exam_family
    else:
        # exam_type ba'zan 'cefr'/'ielts' sifatida keladi
        exam_family = attempt.exam_type

    scorer = get_scorer(exam_family)
    result = scorer.score(attempt, answers=answers_payload)

    attempt.score_pct = result.score_pct
    attempt.overall_label = result.overall_label
    attempt.overall_sub = result.overall_sub
    attempt.band_score = result.band_score
    attempt.correct_count = result.correct_count
    attempt.total_questions = result.total_questions
    attempt.result_json = {
        **(attempt.result_json or {}),
        **result.details,
        'score_pct': result.score_pct,
        'overall_label': result.overall_label,
        'overall_sub': result.overall_sub,
        'band_score': float(result.band_score) if result.band_score is not None else None,
    }
    has_pending_ai = attempt.answers.filter(ai_status__in=['processing']).exists()
    attempt.status = attempt.Status.SUBMITTED if has_pending_ai else attempt.Status.EVALUATED
    if not attempt.submitted_at:
        attempt.submitted_at = timezone.now()
    if attempt.started_at and attempt.submitted_at and attempt.duration_sec is None:
        delta = int((attempt.submitted_at - attempt.started_at).total_seconds())
        attempt.duration_sec = max(delta, 0)
    attempt.save()

    # Foydalanuvchining joriy darajasini avtomatik yangilash
    if attempt.overall_label and attempt.user_id:
        prefix = ''
        if exam_family in ('ielts', 'cefr'):
            prefix = f'{exam_family.upper()} '
        new_label = f'{prefix}{attempt.overall_label}'[:50]
        if attempt.user.level_label != new_label:
            attempt.user.level_label = new_label
            attempt.user.save(update_fields=['level_label'])

    return attempt
