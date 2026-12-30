from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from exams.models import Exam, ExamAttempt, ExamSection, Question

User = get_user_model()


class TestStudioTests(TestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='regular_student',
            password='StrongPass123!',
            email='student@example.com',
            role=User.Role.STUDENT,
            coins=100,
        )
        self.teacher = User.objects.create_user(
            username='english_teacher',
            password='StrongPass123!',
            email='teacher@example.com',
            role=User.Role.TEACHER,
            coins=100,
        )

    def test_studio_access_and_all_pages(self):
        # Anonim -> /panel/login/
        r_anon = self.client.get(reverse('admin_panel:dashboard'))
        self.assertIn('/panel/login/', r_anon['Location'])

        # Student login qila olmaydi
        r_stu = self.client.post(reverse('admin_panel:login'), {
            'username': 'regular_student',
            'password': 'StrongPass123!',
        })
        self.assertEqual(r_stu.status_code, 200)
        self.assertContains(r_stu, 'huquqi yo‘q')

        # O'qituvchi barcha Test Studio sahifalariga kira oladi
        r_t = self.client.post(reverse('admin_panel:login'), {
            'username': 'english_teacher',
            'password': 'StrongPass123!',
        })
        self.assertRedirects(r_t, reverse('admin_panel:dashboard'), fetch_redirect_response=False)
        for name in ('dashboard', 'exams', 'exam_create', 'qa', 'attempts'):
            self.assertEqual(self.client.get(reverse(f'admin_panel:{name}')).status_code, 200)

    def test_builder_qa_and_free_test_drive(self):
        self.client.force_login(self.teacher)

        # 1. Qoralama (draft) test yaratish -> bo'sh testni tasdiqlab bo'lmaydi!
        r_create = self.client.post(reverse('admin_panel:exam_create'), {
            'title': 'Draft Reading Test',
            'exam_family': 'cefr',
            'skill': 'reading',
            'exam_type': 'section',
            'duration_minutes': '60',
        })
        exam = Exam.objects.get(title='Draft Reading Test')
        self.assertFalse(exam.is_active)
        self.assertRedirects(r_create, reverse('admin_panel:exam_builder', args=[exam.slug]), fetch_redirect_response=False)

        # Savolsiz testni tasdiqlash bloklanadi
        self.client.post(reverse('admin_panel:exam_update', args=[exam.slug]), {'action': 'approve'})
        exam.refresh_from_db()
        self.assertFalse(exam.is_active)

        # 2. Part va savol qo'shish
        self.client.post(reverse('admin_panel:section_add', args=[exam.slug]), {
            'order_no': '1',
            'skill': 'reading',
            'title': 'Part 1',
            'passage': 'The sun rises in the east.',
        })
        sec = ExamSection.objects.get(exam=exam, order_no=1)
        self.client.post(reverse('admin_panel:question_add', args=[sec.id]), {
            'order_no': '1',
            'q_type': 'mcq',
            'prompt': 'Where does the sun rise?',
            'opt_a': 'East',
            'opt_b': 'West',
            'mcq_answer': 'A',
            'points': '1',
        })

        # 3. Endi o'qituvchi tasdiqlab o'quvchilarga ocha oladi va qayta yopa oladi
        self.client.post(reverse('admin_panel:exam_update', args=[exam.slug]), {'action': 'approve'})
        exam.refresh_from_db()
        self.assertTrue(exam.is_active)
        self.assertTrue((exam.meta_json or {}).get('approved_by'))

        self.client.post(reverse('admin_panel:exam_update', args=[exam.slug]), {'action': 'unpublish'})
        exam.refresh_from_db()
        self.assertFalse(exam.is_active)

        # 3. QA sahifasida tayyor deb chiqadi
        qa_resp = self.client.get(reverse('admin_panel:qa'))
        self.assertEqual(qa_resp.status_code, 200)
        self.assertContains(qa_resp, 'Draft Reading Test')

        # 4. Bepul Sinab ko'rish (Free Test Drive) -> tanga yechilmaydi (100 qoladi!)
        try_resp = self.client.post(reverse('admin_panel:exam_try', args=[exam.slug]))
        self.assertEqual(try_resp.status_code, 302)
        self.teacher.refresh_from_db()
        self.assertEqual(self.teacher.coins, 100)
        attempt = ExamAttempt.objects.get(user=self.teacher, exam=exam)
        self.assertTrue((attempt.result_json or {}).get('studio_preview'))

    def test_strict_role_isolation_both_ways(self):
        # 1. O'qituvchi / Admin o'quvchi platformasiga kira olmaydi -> /panel/ ga qaytadi
        self.client.force_login(self.teacher)
        for student_url in ('/', '/exams/', '/billing/tariffs/', '/accounts/profile/'):
            resp = self.client.get(student_url)
            self.assertEqual(resp.status_code, 302)
            self.assertEqual(resp['Location'], '/panel/')

        # 2. Oddiy o'quvchi /panel/ va /admin/ ga kira olmaydi -> 403
        self.client.force_login(self.student)
        self.assertEqual(self.client.get('/panel/').status_code, 403)
        self.assertEqual(self.client.get('/admin/').status_code, 403)

    def test_teacher_articles_crud(self):
        from articles.models import Article

        self.client.force_login(self.teacher)
        self.assertEqual(self.client.get(reverse('admin_panel:articles')).status_code, 200)
        self.assertEqual(self.client.get(reverse('admin_panel:article_create')).status_code, 200)

        # Yaratish
        r_new = self.client.post(reverse('admin_panel:article_create'), {
            'title': 'Teacher German Lecture',
            'subtitle': 'Short intro',
            'language': 'german',
            'topic': 'education',
            'kind': 'lecture',
            'level_code': 'B2',
            'reading_minutes': '6',
            'body': 'Erster Absatz.\n\nZweiter Absatz.',
            'is_active': 'on',
        })
        self.assertRedirects(r_new, reverse('admin_panel:articles'), fetch_redirect_response=False)
        art = Article.objects.get(title='Teacher German Lecture')
        self.assertEqual(art.coin_price, 20)
        self.assertTrue(art.is_active)

        # Tahrirlash va holatini almashtirish
        self.client.post(reverse('admin_panel:article_toggle', args=[art.id]))
        art.refresh_from_db()
        self.assertFalse(art.is_active)

        # O'chirish
        self.client.post(reverse('admin_panel:article_delete', args=[art.id]))
        self.assertFalse(Article.objects.filter(id=art.id).exists())
