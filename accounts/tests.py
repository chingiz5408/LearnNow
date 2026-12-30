from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AccountsSecurityAndProfileTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='alice',
            password='StrongPassword123!',
            full_name='Alice Karimova',
            email='alice@example.com',
            handle='@alice',
        )
        self.other = User.objects.create_user(
            username='bob',
            password='StrongPassword123!',
            full_name='Bobur Aliyev',
            email='bob@example.com',
            handle='@bob',
        )

    def test_login_blocks_external_open_redirect(self):
        url = f"{reverse('accounts:login')}?next=https://evil.example.com/phish"
        resp = self.client.post(url, {'username': 'alice', 'password': 'StrongPassword123!'})
        self.assertRedirects(resp, reverse('exams:dashboard'))

    def test_login_allows_safe_relative_redirect(self):
        next_path = reverse('accounts:profile')
        url = f"{reverse('accounts:login')}?next={next_path}"
        resp = self.client.post(url, {'username': 'alice', 'password': 'StrongPassword123!'})
        self.assertRedirects(resp, next_path)

    def test_logout_requires_post(self):
        self.client.force_login(self.user)
        get_resp = self.client.get(reverse('accounts:logout'))
        self.assertEqual(get_resp.status_code, 405)

        post_resp = self.client.post(reverse('accounts:logout'))
        self.assertRedirects(post_resp, reverse('accounts:login'))

    def test_profile_update_rejects_duplicate_handle_and_email(self):
        self.client.force_login(self.user)
        resp = self.client.post(
            reverse('accounts:profile_edit'),
            {'full_name': 'Alice Updated', 'handle': '@bob', 'email': 'bob@example.com'},
        )
        self.assertEqual(resp.status_code, 400)
        self.user.refresh_from_db()
        self.assertEqual(self.user.handle, '@alice')
        self.assertEqual(self.user.email, 'alice@example.com')

    def test_profile_update_succeeds_with_valid_data(self):
        self.client.force_login(self.user)
        resp = self.client.post(
            reverse('accounts:profile_edit'),
            {'full_name': 'Alice New', 'handle': '@alice_new', 'email': 'alice.new@example.com'},
        )
        self.assertRedirects(resp, reverse('accounts:profile'))
        self.user.refresh_from_db()
        self.assertEqual(self.user.full_name, 'Alice New')
        self.assertEqual(self.user.handle, '@alice_new')
        self.assertEqual(self.user.email, 'alice.new@example.com')

    def test_password_change_updates_password(self):
        self.client.force_login(self.user)
        resp = self.client.post(
            reverse('accounts:password_change'),
            {
                'old_password': 'StrongPassword123!',
                'new_password1': 'NewStrongPass456!',
                'new_password2': 'NewStrongPass456!',
            },
        )
        self.assertRedirects(resp, reverse('accounts:profile'))
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password('NewStrongPass456!'))


class TelegramMiniAppTests(TestCase):
    def _make_signed_init_data(self, bot_token: str, user_dict: dict) -> str:
        import hashlib
        import hmac
        import json
        import time
        from urllib.parse import urlencode

        data = {
            'auth_date': str(int(time.time())),
            'query_id': 'AAHdF6IQAAAAAN0XohDhrOrc',
            'user': json.dumps(user_dict, separators=(',', ':')),
        }
        check_string = '\n'.join(f'{k}={v}' for k, v in sorted(data.items()))
        secret_key = hmac.new(b'WebAppData', bot_token.encode(), hashlib.sha256).digest()
        sig = hmac.new(secret_key, check_string.encode(), hashlib.sha256).hexdigest()
        data['hash'] = sig
        return urlencode(data)

    def test_telegram_init_data_auth_grants_100_coins_once_and_saves_phone(self):
        import json
        import os
        from unittest.mock import patch

        bot_token = '123456:ABC-DEF_test_token'
        init_data = self._make_signed_init_data(bot_token, {
            'id': 99887766,
            'first_name': 'Sardor',
            'last_name': 'Karimov',
            'username': 'sardor_uz',
        })

        with patch.dict(os.environ, {'TELEGRAM_BOT_TOKEN': bot_token}):
            # Noto'g'ri imzo -> 403
            bad = self.client.post(
                reverse('accounts:telegram_auth'),
                data=json.dumps({'initData': init_data + 'tampered'}),
                content_type='application/json',
            )
            self.assertEqual(bad.status_code, 403)

            # To'g'ri imzo -> yangi user + 100 tanga
            resp = self.client.post(
                reverse('accounts:telegram_auth'),
                data=json.dumps({'initData': init_data}),
                content_type='application/json',
            )
            self.assertEqual(resp.status_code, 200)
            payload = resp.json()
            self.assertTrue(payload['ok'])
            self.assertTrue(payload['created'])
            self.assertFalse(payload['has_phone'])

            user = User.objects.get(telegram_id=99887766)
            self.assertEqual(user.telegram_username, 'sardor_uz')
            self.assertEqual(user.coins, 100)

            # Telefon raqam saqlash
            ph = self.client.post(
                reverse('accounts:telegram_phone'),
                data=json.dumps({'phone': '998901112233'}),
                content_type='application/json',
            )
            self.assertEqual(ph.status_code, 200)
            user.refresh_from_db()
            self.assertEqual(user.phone, '+998901112233')

            # Qayta kirganda 2-marta 100 tanga bermaydi
            resp2 = self.client.post(
                reverse('accounts:telegram_auth'),
                data=json.dumps({'initData': init_data}),
                content_type='application/json',
            )
            self.assertEqual(resp2.status_code, 200)
            self.assertFalse(resp2.json()['created'])
            self.assertTrue(resp2.json()['has_phone'])
            user.refresh_from_db()
            self.assertEqual(user.coins, 100)

    def test_telegram_webhook_saves_contact_phone(self):
        import json

        user = User.objects.create(username='tg_555', telegram_id=555444333, full_name='Bot User')
        update = {
            'message': {
                'chat': {'id': 555444333},
                'from': {'id': 555444333, 'username': 'botuser'},
                'contact': {
                    'user_id': 555444333,
                    'phone_number': '+998909998877',
                    'first_name': 'Bot',
                },
            }
        }
        resp = self.client.post(
            reverse('accounts:telegram_webhook'),
            data=json.dumps(update),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 200)
        user.refresh_from_db()
        self.assertEqual(user.phone, '+998909998877')


class GoogleOAuthTests(TestCase):
    def test_google_login_redirects_and_callback_creates_user_with_100_coins(self):
        import os
        from unittest.mock import patch

        env = {
            'GOOGLE_CLIENT_ID': 'test-client-id.apps.googleusercontent.com',
            'GOOGLE_CLIENT_SECRET': 'test-client-secret',
        }
        with patch.dict(os.environ, env):
            start_resp = self.client.get(reverse('accounts:google_login'))
            self.assertEqual(start_resp.status_code, 302)
            self.assertIn('accounts.google.com/o/oauth2/v2/auth', start_resp['Location'])

            state = self.client.session['google_oauth_state']
            fake_google_user = {
                'google_id': 'google-sub-123456',
                'email': 'dilshod@gmail.com',
                'email_verified': True,
                'full_name': 'Dilshod Rahimov',
                'photo_url': 'https://lh3.googleusercontent.com/avatar.jpg',
            }
            with patch('accounts.views.exchange_google_code', return_value=fake_google_user):
                cb_resp = self.client.get(
                    reverse('accounts:google_callback'),
                    {'code': 'fake-auth-code', 'state': state},
                )
            self.assertRedirects(cb_resp, reverse('exams:dashboard'), fetch_redirect_response=False)
            user = User.objects.get(google_id='google-sub-123456')
            self.assertEqual(user.email, 'dilshod@gmail.com')
            self.assertEqual(user.full_name, 'Dilshod Rahimov')
            self.assertEqual(user.coins, 100)
