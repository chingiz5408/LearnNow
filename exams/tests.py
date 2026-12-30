from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from exams.models import AttemptAnswer, Exam, ExamAttempt, ExamSection, Question

User = get_user_model()


class ExamFlowAndSpeakingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='student1',
            password='StrongPassword123!',
            full_name='Student One',
            email='student1@example.com',
        )
        self.client.force_login(self.user)

        self.exam = Exam.objects.create(
            id='ielts-mock-1',
            slug='ielts-mock-1',
            title='IELTS Mock 1',
            exam_family=Exam.ExamFamily.IELTS,
            exam_type=Exam.ExamType.MOCK,
            language='english',
            is_active=True,
        )
        self.section_reading = ExamSection.objects.create(
            exam=self.exam,
            skill=ExamSection.Skill.READING,
            title='Reading',
            order_no=1,
        )
        self.q_mcq = Question.objects.create(
            section=self.section_reading,
            order_no=1,
            q_type=Question.QuestionType.MCQ,
            prompt='2 + 2 = ?',
            payload_json={'options': ['3', '4'], 'correct_index': 1},
            points=10,
        )
        self.section_speaking = ExamSection.objects.create(
            exam=self.exam,
            skill=ExamSection.Skill.SPEAKING,
            title='Speaking',
            order_no=2,
        )
        self.q_speaking = Question.objects.create(
            section=self.section_speaking,
            order_no=1,
            q_type=Question.QuestionType.SPEAKING_PROMPT,
            prompt='Describe your hometown.',
            points=10,
        )

    def test_submitted_attempt_cannot_be_resubmitted(self):
        attempt = ExamAttempt.objects.create(
            user=self.user,
            exam=self.exam,
            exam_title_snapshot=self.exam.title,
            exam_type=self.exam.exam_type,
            status=ExamAttempt.Status.IN_PROGRESS,
        )
        attempt_url = reverse('exams:attempt', args=[attempt.id])
        result_url = reverse('exams:attempt_result', args=[attempt.id])

        # First submission: correct MCQ
        resp1 = self.client.post(attempt_url, {f'q_{self.q_mcq.id}': '1'})
        self.assertRedirects(resp1, result_url)
        attempt.refresh_from_db()
        self.assertEqual(attempt.status, ExamAttempt.Status.EVALUATED)
        self.assertEqual(float(attempt.score_pct), 100.0)

        # Second submission attempt with wrong MCQ should be blocked and redirected
        resp2 = self.client.post(attempt_url, {f'q_{self.q_mcq.id}': '0'})
        self.assertRedirects(resp2, result_url)
        attempt.refresh_from_db()
        self.assertEqual(float(attempt.score_pct), 100.0)

    @patch('exams.views.evaluate_speaking_transcript')
    @patch('exams.views.transcribe_audio')
    def test_english_speaking_uses_groq_whisper_and_evaluates_immediately(self, mock_transcribe, mock_eval):
        mock_transcribe.return_value = ('My favourite place is Samarkand.', {'text': 'My favourite place is Samarkand.'})
        mock_eval.return_value = {
            'score_pct': 85.0,
            'feedback': 'Yaxshi javob, ravon nutq.',
            'raw': {
                'score_pct': 85.0,
                'feedback': 'Yaxshi javob, ravon nutq.',
                'criteria': {'grammar': 85, 'vocabulary': 80},
                'strengths': ['Aniq fikr'],
                'improvements': ['Ko‘proq misol keltiring'],
            },
        }

        attempt = ExamAttempt.objects.create(
            user=self.user,
            exam=self.exam,
            exam_title_snapshot=self.exam.title,
            exam_type=self.exam.exam_type,
            status=ExamAttempt.Status.IN_PROGRESS,
        )
        audio_payload = b'RIFF-fake-audio-bytes-12345'
        audio_file = SimpleUploadedFile('sample.webm', audio_payload, content_type='audio/webm')

        resp = self.client.post(
            reverse('exams:attempt', args=[attempt.id]),
            {
                f'q_{self.q_mcq.id}': '1',
                f'q_{self.q_speaking.id}_audio': audio_file,
            },
        )
        self.assertRedirects(resp, reverse('exams:attempt_result', args=[attempt.id]))

        mock_transcribe.assert_called_once()
        args, kwargs = mock_transcribe.call_args
        self.assertEqual(args[1], audio_payload)
        self.assertIsNone(kwargs.get('language'))

        speaking_answer = AttemptAnswer.objects.get(attempt=attempt, question=self.q_speaking)
        self.assertEqual(speaking_answer.ai_status, 'evaluated')
        self.assertEqual(float(speaking_answer.score_awarded), 8.5)
        self.assertEqual(speaking_answer.ai_feedback, 'Yaxshi javob, ravon nutq.')
        attempt.refresh_from_db()
        self.assertEqual(attempt.status, ExamAttempt.Status.EVALUATED)

    @patch('exams.views.submit_audio')
    def test_uzbek_speaking_uses_muxlisa_with_uz_language(self, mock_submit_audio):
        mock_submit_audio.return_value = ('task-uz-1', {'task_id': 'task-uz-1'})
        uz_exam = Exam.objects.create(
            id='uz-mock-1',
            slug='uz-mock-1',
            title='Uzbek Mock 1',
            exam_family=Exam.ExamFamily.CEFR,
            exam_type=Exam.ExamType.MOCK,
            language='uzbek',
            is_active=True,
        )
        uz_sec = ExamSection.objects.create(exam=uz_exam, skill=ExamSection.Skill.SPEAKING, title='Speaking', order_no=1)
        uz_q = Question.objects.create(section=uz_sec, order_no=1, q_type=Question.QuestionType.SPEAKING_PROMPT, prompt='O‘zingiz haqingizda gapiring.', points=10)
        attempt = ExamAttempt.objects.create(
            user=self.user,
            exam=uz_exam,
            exam_title_snapshot=uz_exam.title,
            exam_type=uz_exam.exam_type,
            status=ExamAttempt.Status.IN_PROGRESS,
        )
        audio_payload = b'RIFF-uz-audio-bytes'
        audio_file = SimpleUploadedFile('sample_uz.webm', audio_payload, content_type='audio/webm')

        resp = self.client.post(
            reverse('exams:attempt', args=[attempt.id]),
            {f'q_{uz_q.id}_audio': audio_file},
        )
        self.assertRedirects(resp, reverse('exams:attempt_result', args=[attempt.id]))
        mock_submit_audio.assert_called_once()
        args, kwargs = mock_submit_audio.call_args
        self.assertEqual(args[1], audio_payload)
        self.assertEqual(kwargs.get('language'), 'uz')
        speaking_answer = AttemptAnswer.objects.get(attempt=attempt, question=uz_q)
        self.assertEqual(speaking_answer.ai_status, 'processing')
        attempt.refresh_from_db()
        self.assertEqual(attempt.status, ExamAttempt.Status.SUBMITTED)

    @patch('core.views.evaluate_speaking_transcript')
    @patch('core.views.get_status')
    def test_check_stt_task_evaluates_speaking_and_updates_attempt(self, mock_get_status, mock_eval_speaking):
        mock_get_status.return_value = {'status': 'COMPLETED', 'result': 'My hometown is Tashkent.'}
        mock_eval_speaking.return_value = {
            'score_pct': 80.0,
            'feedback': 'Good fluency and grammar.',
            'raw': {'score_pct': 80.0},
        }

        attempt = ExamAttempt.objects.create(
            user=self.user,
            exam=self.exam,
            exam_title_snapshot=self.exam.title,
            exam_type=self.exam.exam_type,
            status=ExamAttempt.Status.SUBMITTED,
        )
        AttemptAnswer.objects.create(
            attempt=attempt,
            question=self.q_mcq,
            is_correct=True,
            score_awarded=10,
            max_score=10,
        )
        speaking_ans = AttemptAnswer.objects.create(
            attempt=attempt,
            question=self.q_speaking,
            is_correct=None,
            score_awarded=0,
            max_score=10,
            ai_status='processing',
            ai_raw_json={'task_id': 'task-xyz'},
        )

        resp = self.client.get(reverse('check_stt_task', args=[speaking_ans.id]))
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data['status'], 'COMPLETED')
        self.assertEqual(data['ai_status'], 'evaluated')
        self.assertEqual(data['score_awarded'], 8.0)

        speaking_ans.refresh_from_db()
        self.assertEqual(speaking_ans.ai_status, 'evaluated')
        self.assertEqual(float(speaking_ans.score_awarded), 8.0)
        self.assertEqual(speaking_ans.ai_feedback, 'Good fluency and grammar.')

        attempt.refresh_from_db()
        # (10 + 8) / (10 + 10) = 90%
        self.assertEqual(float(attempt.score_pct), 90.0)
        self.assertEqual(attempt.status, ExamAttempt.Status.EVALUATED)

    def test_seed_cefr_exams_and_text_gap_fill_scoring(self):
        from django.core.management import call_command

        call_command('seed_cefr_exams')

        reading = Exam.objects.get(id='cefr-reading-1')
        listening = Exam.objects.get(id='cefr-listening-1')
        self.assertEqual(reading.sections.count(), 5)
        self.assertEqual(Question.objects.filter(section__exam=reading).count(), 35)
        self.assertEqual(listening.sections.count(), 6)
        self.assertEqual(Question.objects.filter(section__exam=listening).count(), 40)

        # Verify text gap-fill scoring (case-insensitive)
        attempt = ExamAttempt.objects.create(
            user=self.user,
            exam=reading,
            exam_title_snapshot=reading.title,
            exam_type=reading.exam_type,
            status=ExamAttempt.Status.IN_PROGRESS,
        )
        p1_q1 = Question.objects.get(section__exam=reading, section__order_no=1, order_no=1)
        resp = self.client.post(
            reverse('exams:attempt', args=[attempt.id]),
            {f'q_{p1_q1.id}': '  GENES  '},
        )
        self.assertRedirects(resp, reverse('exams:attempt_result', args=[attempt.id]))
        ans = AttemptAnswer.objects.get(attempt=attempt, question=p1_q1)
        self.assertTrue(ans.is_correct)
        self.assertEqual(float(ans.score_awarded), 1.0)

        # Verify hub shows exam families and library filters by skill
        hub_resp = self.client.get(reverse('exams:hub'))
        self.assertEqual(hub_resp.status_code, 200)
        fam_keys = [f['key'] for f in hub_resp.context['families']]
        self.assertIn('cefr', fam_keys)
        self.assertIn('ielts', fam_keys)

        lib_resp = self.client.get(reverse('exams:library', args=['cefr']) + '?skill=reading')
        self.assertEqual(lib_resp.status_code, 200)
        lib_ids = [c['exam'].id for c in lib_resp.context['cards']]
        self.assertIn('cefr-reading-1', lib_ids)
        self.assertNotIn('cefr-listening-1', lib_ids)

    @patch('exams.services.ai_evaluator.time.sleep')
    @patch('exams.services.ai_evaluator.generate_text')
    def test_ai_evaluator_retries_on_error_and_highlights_text(self, mock_gen, mock_sleep):
        from core.templatetags.ui_tags import highlight_text
        from exams.services.ai_evaluator import evaluate_writing

        mock_gen.side_effect = [
            RuntimeError('Temporary Groq timeout'),
            (
                '{"score_pct": 78, "feedback": "Yaxshi insho.", '
                '"criteria": {"grammar": 75, "vocabulary": 82}, '
                '"strengths": ["Yaxshi iboralar"], "improvements": ["Zamonlarga e\'tibor bering"], '
                '"mistakes": [{"phrase": "he go", "correction": "he goes", "reason": "3-shaxs birlik"}], '
                '"good_phrases": [{"phrase": "beneficial impact", "reason": "C1 darajadagi birikma"}], '
                '"model_answer": "Dear Friend, I strongly believe we should keep the current schedule."}'
            ),
        ]

        res = evaluate_writing('Write an email.', 'I think he go there for beneficial impact.')
        self.assertEqual(mock_gen.call_count, 2)
        mock_sleep.assert_called_once_with(1.5)
        self.assertEqual(res['score_pct'], 78.0)
        self.assertTrue(res['raw']['model_answer'].startswith('Dear Friend'))

        html = str(highlight_text('I think he go there for beneficial impact. <script>x</script>', res['raw']))
        self.assertIn('class="ai-hl-error"', html)
        self.assertIn('class="ai-hl-good"', html)
        self.assertNotIn('<script>', html)

    def test_cefr_full_mock_4_stage_roadmap_and_certificate(self):
        from django.core.management import call_command

        call_command('seed_cefr_exams')
        full_exam = Exam.objects.get(id='cefr-full-mock-1')
        parent = ExamAttempt.objects.create(
            user=self.user,
            exam=full_exam,
            exam_title_snapshot=full_exam.title,
            exam_type=full_exam.exam_type,
            status=ExamAttempt.Status.IN_PROGRESS,
        )

        # 1. Roadmap opens with Listening as next stage
        resp = self.client.get(reverse('exams:attempt', args=[parent.id]))
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.context['next_stage']['skill'], 'listening')

        # 2. Start Stage 1 (Listening) -> creates child attempt and redirects to it
        stage_resp = self.client.post(reverse('exams:full_mock_stage', args=[parent.id, 'listening']))
        self.assertEqual(stage_resp.status_code, 302)
        parent.refresh_from_db()
        l_child_id = parent.result_json['stage_attempts']['listening']

        # 3. Submit Listening -> redirects back to parent roadmap with Reading next
        sub_resp = self.client.post(reverse('exams:attempt', args=[l_child_id]), {})
        self.assertRedirects(sub_resp, reverse('exams:attempt', args=[parent.id]))

        roadmap_resp = self.client.get(reverse('exams:attempt', args=[parent.id]))
        self.assertEqual(roadmap_resp.context['completed_count'], 1)
        self.assertEqual(roadmap_resp.context['next_stage']['skill'], 'reading')

        # 4. Dashboard analytics & level_label update + results filters
        self.user.refresh_from_db()
        self.assertTrue(bool(self.user.level_label))

        dash_resp = self.client.get(reverse('exams:dashboard'))
        self.assertEqual(dash_resp.status_code, 200)
        self.assertTrue(len(dash_resp.context['progress_points']) >= 1)
        self.assertEqual(len(dash_resp.context['skill_stats']), 4)

        res_resp = self.client.get(reverse('exams:results') + '?family=cefr&skill=listening')
        self.assertEqual(res_resp.status_code, 200)
        self.assertEqual(res_resp.context['total_count'], 1)
