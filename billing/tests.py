from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import CoinOrder, CoinPackage, CoinTransaction, ensure_default_packages

User = get_user_model()


class BillingAndOnboardingTests(TestCase):
    def setUp(self):
        ensure_default_packages()

    def test_default_three_packages_seeded(self):
        pkgs = list(CoinPackage.objects.filter(is_active=True).order_by('order'))
        self.assertEqual(len(pkgs), 3)
        self.assertEqual([(p.price_uzs, p.coins) for p in pkgs], [
            (60000, 1200),
            (90000, 2100),
            (120000, 3000),
        ])

    def test_registration_grants_100_coins_and_shows_tariff_modal_on_dashboard(self):
        reg_page = self.client.get(reverse('accounts:register'))
        self.assertEqual(reg_page.status_code, 200)
        self.assertNotContains(reg_page, '+100 ta bepul tanga')

        resp = self.client.post(reverse('accounts:register'), {
            'full_name': 'Ali Valiyev',
            'username': 'alivaliyev',
            'email': 'ali@example.com',
            'phone': '+998901234567',
            'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })
        self.assertRedirects(resp, reverse('exams:dashboard'), fetch_redirect_response=False)

        user = User.objects.get(username='alivaliyev')
        self.assertEqual(user.coins, 100)
        tx = CoinTransaction.objects.filter(user=user, kind=CoinTransaction.Kind.BONUS).first()
        self.assertIsNotNone(tx)
        self.assertEqual(tx.amount, 100)
        self.assertEqual(tx.balance_after, 100)

        # Dashboardga kirganda katta tarif modali chiqadi (Starter + Eng tejamkor yorlig'i va Skip bilan)
        dash = self.client.get(reverse('exams:dashboard'))
        self.assertEqual(dash.status_code, 200)
        self.assertContains(dash, 'tariff-welcome-modal')
        self.assertContains(dash, 'Starter')
        self.assertContains(dash, 'Eng tejamkor')
        self.assertContains(dash, '1 200')
        self.assertContains(dash, '2 100')
        self.assertContains(dash, '3 000')
        self.assertContains(dash, 'Skip')

        # Keyingi yangilashda modal qayta chiqmaydi
        dash_again = self.client.get(reverse('exams:dashboard'))
        self.assertNotContains(dash_again, 'tariff-welcome-modal')

    def test_select_package_creates_pending_order_and_sandbox_pays(self):
        user = User.objects.create_user(username='buyer', password='StrongPass123!', email='buyer@example.com')
        self.client.force_login(user)

        resp = self.client.post(reverse('billing:select_package', args=['standard']))
        order = CoinOrder.objects.get(user=user)
        self.assertRedirects(resp, reverse('billing:checkout', args=[order.id]), fetch_redirect_response=False)
        self.assertEqual(order.coins, 2100)
        self.assertEqual(order.amount_uzs, 90000)
        self.assertEqual(order.status, CoinOrder.Status.PENDING)

        # Sandbox to'lov -> avtomatik tanga qo'shiladi (100 + 2100 = 2200)
        import os
        from unittest.mock import patch
        with patch.dict(os.environ, {'PAYMENT_SANDBOX': 'True'}):
            pay_resp = self.client.post(reverse('billing:sandbox_pay', args=[order.id]), {'provider': 'click'})
            self.assertRedirects(pay_resp, reverse('billing:tariffs'), fetch_redirect_response=False)
            user.refresh_from_db()
            order.refresh_from_db()
            self.assertEqual(order.status, CoinOrder.Status.PAID)
            self.assertEqual(user.coins, 2200)

            # Qayta chaqirilsa idempotency sabab 2 marta qo'shilmaydi
            self.client.post(reverse('billing:sandbox_pay', args=[order.id]), {'provider': 'click'})
            user.refresh_from_db()
            self.assertEqual(user.coins, 2200)

    def test_click_prepare_and_complete_webhooks(self):
        import hashlib
        import os
        from unittest.mock import patch

        user = User.objects.create_user(username='clickuser', password='StrongPass123!', email='click@example.com')
        pkg = CoinPackage.objects.get(code='start')
        order = CoinOrder.objects.create(user=user, package=pkg, amount_uzs=pkg.price_uzs, coins=pkg.coins)

        secret = 'test_click_secret'
        service_id = '12345'
        click_trans_id = '998877'
        sign_time = '2026-12-20 00:30:00'

        with patch.dict(os.environ, {'CLICK_SECRET_KEY': secret, 'CLICK_SERVICE_ID': service_id}):
            prep_sig = hashlib.md5(
                f'{click_trans_id}{service_id}{secret}{order.id}{order.amount_uzs}0{sign_time}'.encode()
            ).hexdigest()
            prep = self.client.post(reverse('billing:click_prepare'), {
                'click_trans_id': click_trans_id,
                'service_id': service_id,
                'merchant_trans_id': str(order.id),
                'amount': str(order.amount_uzs),
                'action': '0',
                'sign_time': sign_time,
                'sign_string': prep_sig,
            })
            self.assertEqual(prep.json()['error'], 0)

            comp_sig = hashlib.md5(
                f'{click_trans_id}{service_id}{secret}{order.id}{order.id}{order.amount_uzs}1{sign_time}'.encode()
            ).hexdigest()
            comp = self.client.post(reverse('billing:click_complete'), {
                'click_trans_id': click_trans_id,
                'service_id': service_id,
                'merchant_trans_id': str(order.id),
                'merchant_prepare_id': str(order.id),
                'amount': str(order.amount_uzs),
                'action': '1',
                'error': '0',
                'sign_time': sign_time,
                'sign_string': comp_sig,
            })
            self.assertEqual(comp.json()['error'], 0)

        user.refresh_from_db()
        order.refresh_from_db()
        self.assertEqual(order.status, CoinOrder.Status.PAID)
        self.assertEqual(user.coins, 1300)  # 100 + 1200

    def test_exam_start_debits_coins_and_blocks_when_insufficient(self):
        from exams.models import Exam, ExamAttempt

        user = User.objects.create_user(username='student1', password='StrongPass123!', email='s1@example.com')
        exam = Exam.objects.create(
            id='paid-reading-test',
            slug='paid-reading-test',
            title='Paid Reading Test',
            exam_family=Exam.ExamFamily.CEFR,
            coin_price=40,
            is_active=True,
        )
        self.client.force_login(user)

        # 100 tanga bor -> 40 yechiladi, 60 qoladi
        resp = self.client.post(reverse('exams:start', args=[exam.slug]))
        self.assertEqual(resp.status_code, 302)
        user.refresh_from_db()
        self.assertEqual(user.coins, 60)
        self.assertEqual(ExamAttempt.objects.filter(user=user, exam=exam).count(), 1)

        # Qimmatroq test (100 tanga) -> balans yetmaydi, tariflarga qaytadi
        expensive = Exam.objects.create(
            id='paid-full-mock',
            slug='paid-full-mock',
            title='Paid Full Mock',
            exam_family=Exam.ExamFamily.CEFR,
            coin_price=100,
            is_active=True,
        )
        resp2 = self.client.post(reverse('exams:start', args=[expensive.slug]))
        self.assertRedirects(resp2, reverse('billing:tariffs'), fetch_redirect_response=False)
        self.assertEqual(ExamAttempt.objects.filter(user=user, exam=expensive).count(), 0)

    def test_tariffs_page_renders(self):
        resp = self.client.get(reverse('billing:tariffs'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, '60 000')
        self.assertContains(resp, '90 000')
        self.assertContains(resp, '120 000')
