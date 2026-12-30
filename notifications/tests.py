from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from notifications.models import Notification

User = get_user_model()


class NotificationViewsTests(TestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username='student_notif',
            password='StrongPassword123!',
            role=User.Role.STUDENT,
            email='student_notif@example.com',
        )
        self.personal = Notification.objects.create(
            user=self.student,
            title='Personal Notice',
            message='Hello student',
        )
        self.role_student = Notification.objects.create(
            user=None,
            target_role=User.Role.STUDENT,
            title='Student Broadcast',
            message='For all students',
        )
        self.role_teacher = Notification.objects.create(
            user=None,
            target_role=User.Role.TEACHER,
            title='Teacher Broadcast',
            message='For teachers only',
        )

    def test_notifications_list_includes_personal_and_role_broadcasts(self):
        self.client.force_login(self.student)
        resp = self.client.get(reverse('notifications:list'))
        self.assertEqual(resp.status_code, 200)
        titles = [n.title for n in resp.context['notifications']]
        self.assertIn('Personal Notice', titles)
        self.assertIn('Student Broadcast', titles)
        self.assertNotIn('Teacher Broadcast', titles)

    def test_mark_all_read_only_updates_personal_notifications(self):
        self.client.force_login(self.student)
        resp = self.client.post(reverse('notifications:read_all'))
        self.assertRedirects(resp, reverse('notifications:list'))
        self.personal.refresh_from_db()
        self.role_student.refresh_from_db()
        self.assertTrue(self.personal.is_read)
        self.assertFalse(self.role_student.is_read)
