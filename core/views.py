from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

from core.services.muxlisa import MuxlisaError, get_status
from exams.models import AttemptAnswer
from exams.services.ai_evaluator import evaluate_speaking_transcript
from exams.services.attempts import evaluate_attempt


@login_required
def check_stt_task(request, answer_id):
    """Qisqa so'rov orqali STT statusini yangilash va transkriptni AI bilan baholash."""
    answer = (
        AttemptAnswer.objects.select_related('attempt', 'attempt__exam', 'question')
        .filter(id=answer_id, attempt__user=request.user)
        .first()
    )
    if not answer:
        return JsonResponse({'error': 'not found'}, status=404)

    if answer.ai_status == 'evaluated':
        transcript = (answer.answer_json or {}).get('transcript', '')
        return JsonResponse({
            'status': 'COMPLETED',
            'result': transcript,
            'ai_status': answer.ai_status,
            'score_awarded': float(answer.score_awarded or 0),
        })

    task_id = (answer.ai_raw_json or {}).get('task_id')
    if not task_id:
        return JsonResponse({'error': 'task topilmadi'}, status=400)

    try:
        data = get_status(task_id)
    except MuxlisaError as e:
        return JsonResponse({'error': str(e)}, status=502)

    status = data.get('status', '')
    result = (data.get('result', '') or '').strip()
    payload = answer.ai_raw_json or {}
    payload['last_status'] = data

    update_fields = ['answer_json', 'ai_status', 'ai_feedback', 'ai_raw_json']

    if status == 'COMPLETED':
        payload['transcript'] = result
        answer.answer_json = {**(answer.answer_json or {}), 'transcript': result}
        answer.ai_status = 'transcribed'
        answer.ai_feedback = result

        if result:
            attempt = answer.attempt
            scale = 'ielts' if (attempt.exam and attempt.exam.exam_family == 'ielts') else 'cefr'
            prompt = answer.question.prompt if answer.question else ''
            max_score = float(answer.max_score or 0)
            try:
                ai = evaluate_speaking_transcript(prompt, result, scale=scale)
                answer.score_awarded = max_score * ai['score_pct'] / 100
                answer.ai_status = 'evaluated'
                answer.ai_feedback = ai['feedback'] or result
                payload.update(ai['raw'])
                payload['ai_evaluation'] = ai['raw']
                update_fields.append('score_awarded')
            except Exception as e:
                payload['ai_error'] = str(e)
    elif status == 'FAILED':
        answer.ai_status = 'failed'
        answer.ai_feedback = str(data.get('message') or 'STT failed')
    else:
        answer.ai_status = str(status).lower()

    answer.ai_raw_json = payload
    answer.save(update_fields=update_fields)

    if status in ('COMPLETED', 'FAILED'):
        evaluate_attempt(answer.attempt)

    return JsonResponse({
        'status': status,
        'result': result,
        'ai_status': answer.ai_status,
        'score_awarded': float(answer.score_awarded or 0),
    })
