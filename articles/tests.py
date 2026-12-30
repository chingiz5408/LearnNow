import json
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Article, ArticleHighlight, ArticleUnlock, UserVocabWord, WordTranslationCache

User = get_user_model()


class ArticlesFeatureTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='reader1',
            password='StrongPass123!',
            email='reader1@example.com',
            coins=100,
        )
        self.article = Article.objects.create(
            slug='ai-education-test',
            title='AI in Modern Education',
            subtitle='Short summary',
            language=Article.Language.ENGLISH,
            topic=Article.Topic.TECHNOLOGY,
            kind=Article.Kind.ARTICLE,
            level_code='B2',
            coin_price=20,
            cover_image_url='https://images.unsplash.com/photo-1677442136019-21780ecad995',
            body='Artificial intelligence transforms classrooms.\n\nStudents learn faster with adaptive feedback.',
            is_active=True,
        )
        self.client.force_login(self.user)

    def test_list_and_language_filter(self):
        resp = self.client.get(reverse('articles:list') + '?lang=english&topic=technology')
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'AI in Modern Education')

        resp_de = self.client.get(reverse('articles:list') + '?lang=german')
        self.assertNotContains(resp_de, 'AI in Modern Education')

    def test_unlock_costs_20_coins_once_and_blocks_when_low(self):
        # 100 -> 80 tanga
        resp = self.client.post(reverse('articles:unlock', args=[self.article.slug]))
        self.assertRedirects(resp, reverse('articles:detail', args=[self.article.slug]), fetch_redirect_response=False)
        self.user.refresh_from_db()
        self.assertEqual(self.user.coins, 80)
        self.assertTrue(ArticleUnlock.objects.filter(user=self.user, article=self.article).exists())

        # Qayta unlock bosilsa 2-marta yechilmaydi (80 qoladi)
        self.client.post(reverse('articles:unlock', args=[self.article.slug]))
        self.user.refresh_from_db()
        self.assertEqual(self.user.coins, 80)

        # Balans yetmasa tariflarga yo'naltiradi
        self.user.coins = 10
        self.user.save(update_fields=['coins'])
        art2 = Article.objects.create(
            slug='locked-art-2',
            title='Locked Article 2',
            language=Article.Language.ENGLISH,
            coin_price=20,
            body='Hello world.',
            is_active=True,
        )
        r_low = self.client.post(reverse('articles:unlock', args=[art2.slug]))
        self.assertRedirects(r_low, reverse('billing:tariffs'), fetch_redirect_response=False)

    def test_select_to_translate_uses_google_and_caches(self):
        fake_gt = {
            'translation_uz': 'moslashuvchan',
            'other_meanings': 'moslasha oladigan, egiluvchan',
            'part_of_speech': 'sifat',
            'explanation': '',
        }
        with patch('articles.views._google_translate_uz', return_value=fake_gt) as mock_gt:
            r1 = self.client.post(
                reverse('articles:translate'),
                data=json.dumps({'text': 'adaptive', 'language': 'english', 'context': 'adaptive feedback'}),
                content_type='application/json',
            )
            self.assertEqual(r1.status_code, 200)
            d1 = r1.json()
            self.assertTrue(d1['ok'])
            self.assertEqual(d1['translation_uz'], 'moslashuvchan')
            self.assertEqual(d1['other_meanings'], 'moslasha oladigan, egiluvchan')
            self.assertEqual(d1['hit_count'], 1)
            self.assertFalse(d1['cached'])
            self.assertEqual(mock_gt.call_count, 1)

            # 2-marta keshdan qaytadi (tashqi API chaqirilmaydi!) va hit_count 2 bo'ladi
            r2 = self.client.post(
                reverse('articles:translate'),
                data=json.dumps({'text': 'Adaptive', 'language': 'english'}),
                content_type='application/json',
            )
            d2 = r2.json()
            self.assertTrue(d2['cached'])
            self.assertEqual(d2['other_meanings'], 'moslasha oladigan, egiluvchan')
            self.assertEqual(d2['hit_count'], 2)
            self.assertEqual(mock_gt.call_count, 1)
            row = WordTranslationCache.objects.get(normalized_text='adaptive')
            self.assertEqual(row.hit_count, 2)
            self.assertEqual(row.other_meanings, 'moslasha oladigan, egiluvchan')

    def test_color_highlight_create_update_delete(self):
        ArticleUnlock.objects.create(user=self.user, article=self.article, coins_paid=10)

        # Yaratish
        r_create = self.client.post(
            reverse('articles:highlight_create', args=[self.article.slug]),
            data=json.dumps({
                'paragraph_index': 0,
                'start_offset': 0,
                'end_offset': 23,
                'selected_text': 'Artificial intelligence',
                'color': 'yellow',
            }),
            content_type='application/json',
        )
        self.assertEqual(r_create.status_code, 200)
        d = r_create.json()
        self.assertTrue(d['ok'])
        hl_id = d['highlight']['id']
        self.assertEqual(ArticleHighlight.objects.filter(id=hl_id, color='yellow').count(), 1)

        # Rangini o'zgartirish
        r_upd = self.client.post(
            reverse('articles:highlight_update', args=[hl_id]),
            data=json.dumps({'color': 'green'}),
            content_type='application/json',
        )
        self.assertEqual(r_upd.status_code, 200)
        self.assertEqual(ArticleHighlight.objects.get(id=hl_id).color, 'green')

        # O'chirish
        r_del = self.client.post(
            reverse('articles:highlight_delete', args=[hl_id]),
            data='{}',
            content_type='application/json',
        )
        self.assertEqual(r_del.status_code, 200)
        self.assertFalse(ArticleHighlight.objects.filter(id=hl_id).exists())

    def test_personal_vocab_save_toggle_delete(self):
        # 1. Maqola oynasidan AJAX orqali saqlash
        r_save = self.client.post(
            reverse('articles:vocab_save'),
            data=json.dumps({
                'word': 'adaptive',
                'source_lang': 'english',
                'translation_uz': 'moslashuvchan',
                'other_meanings': 'egiluvchan',
                'part_of_speech': 'sifat',
                'article_slug': self.article.slug,
            }),
            content_type='application/json',
        )
        self.assertEqual(r_save.status_code, 200)
        d = r_save.json()
        self.assertTrue(d['ok'])
        wid = d['id']

        # 2. Mening lug'atim sahifasida ko'rinadi
        r_page = self.client.get(reverse('articles:vocab'))
        self.assertEqual(r_page.status_code, 200)
        self.assertContains(r_page, 'adaptive')
        self.assertContains(r_page, 'moslashuvchan')

        # 3. Flashcard/Yodladim toggle
        r_tog = self.client.post(
            reverse('articles:vocab_toggle', args=[wid]),
            data=json.dumps({'is_mastered': True}),
            content_type='application/json',
        )
        self.assertEqual(r_tog.status_code, 200)
        w = UserVocabWord.objects.get(id=wid)
        self.assertTrue(w.is_mastered)
        self.assertEqual(w.review_count, 1)

        # 4. O'chirish
        r_del = self.client.post(reverse('articles:vocab_delete', args=[wid]))
        self.assertEqual(r_del.status_code, 302)
        self.assertFalse(UserVocabWord.objects.filter(id=wid).exists())
