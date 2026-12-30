import os

from django.core.management.base import BaseCommand, CommandError

from accounts.telegram_auth import get_telegram_bot_token, get_telegram_webapp_url, telegram_api_call


class Command(BaseCommand):
    help = "Telegram botga WebApp menyu tugmasi ('Ilovani ochish') va webhookni avtomatik sozlaydi."

    def add_arguments(self, parser):
        parser.add_argument(
            '--url',
            type=str,
            default='',
            help='Saytning HTTPS manzili (masalan: https://edusphere.uz)',
        )

    def handle(self, *args, **options):
        token = get_telegram_bot_token()
        if not token:
            raise CommandError('.env faylida TELEGRAM_BOT_TOKEN kiritilmagan!')

        base_url = (options.get('url') or '').strip().rstrip('/')
        if base_url:
            webapp_url = f'{base_url}/accounts/telegram/'
            webhook_url = f'{base_url}/accounts/telegram/webhook/'
        else:
            webapp_url = get_telegram_webapp_url()
            if not webapp_url:
                raise CommandError('--url https://your-domain.uz bering yoki .env da TELEGRAM_WEBAPP_URL kiriting.')
            webhook_url = webapp_url.rstrip('/').replace('/accounts/telegram', '/accounts/telegram/webhook/')

        if not webapp_url.startswith('https://'):
            raise CommandError("Telegram Mini App faqat HTTPS manzilda ishlaydi (masalan: https://... yoki ngrok HTTPS).")

        # 1. Menu button ("Ilovani ochish")
        menu_res = telegram_api_call('setChatMenuButton', {
            'menu_button': {
                'type': 'web_app',
                'text': 'Ilovani ochish',
                'web_app': {'url': webapp_url},
            }
        }, bot_token=token)
        self.stdout.write(f'setChatMenuButton: {menu_res}')

        # 2. Webhook
        wh_payload = {'url': webhook_url}
        secret = os.environ.get('TELEGRAM_WEBHOOK_SECRET', '').strip()
        if secret:
            wh_payload['secret_token'] = secret
        wh_res = telegram_api_call('setWebhook', wh_payload, bot_token=token)
        self.stdout.write(f'setWebhook: {wh_res}')

        if menu_res.get('ok') and wh_res.get('ok'):
            self.stdout.write(self.style.SUCCESS(f'Telegram Mini App muvaffaqiyatli sozlandi: {webapp_url}'))
        else:
            raise CommandError('Telegram API javobida xatolik yuz berdi.')
