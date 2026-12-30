import uuid

from django.conf import settings
from django.db import models


class Article(models.Model):
    class Language(models.TextChoices):
        ENGLISH = 'english', 'Ingliz tili'
        GERMAN = 'german', 'Nemis tili'
        KOREAN = 'korean', 'Koreys tili'
        CHINESE = 'chinese', 'Xitoy tili'
        RUSSIAN = 'russian', 'Rus tili'

    class Topic(models.TextChoices):
        TECHNOLOGY = 'technology', 'Texnologiya'
        SCIENCE = 'science', 'Fan va tabiat'
        BUSINESS = 'business', 'Biznes'
        EDUCATION = 'education', "Ta'lim"
        CULTURE = 'culture', 'Madaniyat'
        HEALTH = 'health', 'Salomatlik'
        TRAVEL = 'travel', 'Sayohat'

    class Kind(models.TextChoices):
        ARTICLE = 'article', 'Maqola'
        LECTURE = 'lecture', "Ma'ruza"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField('Slug', max_length=120, unique=True)
    title = models.CharField('Sarlavha', max_length=220)
    subtitle = models.CharField('Qisqa tavsif', max_length=320, blank=True, default='')
    language = models.CharField('Til', max_length=20, choices=Language.choices, default=Language.ENGLISH)
    topic = models.CharField('Mavzu', max_length=30, choices=Topic.choices, default=Topic.EDUCATION)
    kind = models.CharField('Turi', max_length=20, choices=Kind.choices, default=Kind.ARTICLE)
    level_code = models.CharField('Daraja', max_length=16, default='B1')
    reading_minutes = models.PositiveSmallIntegerField("O'qish vaqti (daq)", default=5)
    coin_price = models.PositiveIntegerField('Narxi (tanga)', default=20)
    cover_image_url = models.URLField('Muqova rasmi', max_length=500, blank=True, default='')
    body = models.TextField('Asosiy matn')
    vocab_json = models.JSONField("Tayanch so'zlar", default=list, blank=True)
    is_active = models.BooleanField('Faol', default=True)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)
    updated_at = models.DateTimeField('Yangilangan', auto_now=True)

    class Meta:
        db_table = 'articles'
        ordering = ['-created_at']
        verbose_name = "Maqola / Ma'ruza"
        verbose_name_plural = "Maqolalar va Ma'ruzalar"
        indexes = [
            models.Index(fields=['language', 'topic', 'is_active'], name='articles_lang_topic_idx'),
        ]

    def __str__(self):
        return f'{self.title} ({self.get_language_display()})'

    @property
    def paragraphs(self):
        return [p.strip() for p in (self.body or '').split('\n\n') if p.strip()]

    @property
    def preview_text(self):
        paras = self.paragraphs
        return paras[0][:220] + ('...' if paras and len(paras[0]) > 220 else '') if paras else self.subtitle


class ArticleUnlock(models.Model):
    """Foydalanuvchi 20 tanga to'lab ochgan maqolalar (qayta o'qish bepul)."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='unlocked_articles')
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='unlocks')
    coins_paid = models.PositiveIntegerField("To'langan tanga", default=20)
    unlocked_at = models.DateTimeField('Ochilgan vaqt', auto_now_add=True)

    class Meta:
        db_table = 'article_unlocks'
        constraints = [
            models.UniqueConstraint(fields=['user', 'article'], name='uq_article_unlock_user_article'),
        ]
        verbose_name = 'Ochilgan maqola'
        verbose_name_plural = 'Ochilgan maqolalar'

    def __str__(self):
        return f'{self.user} -> {self.article.slug}'


class WordTranslationCache(models.Model):
    """Belgilab tarjima qilingan so'zlar keshi (umumiy DB lug'at + so'ralish hisoblagichi)."""
    source_lang = models.CharField('Manba til', max_length=20)
    normalized_text = models.CharField("So'z/ibora", max_length=180)
    translation_uz = models.CharField("O'zbekcha tarjima", max_length=255)
    other_meanings = models.CharField("Boshqa ma'nolari", max_length=320, blank=True, default='')
    part_of_speech = models.CharField("So'z turkumi", max_length=60, blank=True, default='')
    explanation = models.CharField('Qisqa izoh', max_length=320, blank=True, default='')
    hit_count = models.PositiveIntegerField("So'ralgan soni", default=1)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)
    updated_at = models.DateTimeField("Oxirgi so'rov", auto_now=True)

    class Meta:
        db_table = 'word_translation_cache'
        ordering = ['-hit_count', '-updated_at']
        constraints = [
            models.UniqueConstraint(fields=['source_lang', 'normalized_text'], name='uq_word_trans_lang_text'),
        ]
        verbose_name = 'Tarjima keshi'
        verbose_name_plural = 'Tarjima keshlari'

    def __str__(self):
        return f'[{self.source_lang}] {self.normalized_text} -> {self.translation_uz} ({self.hit_count}x)'


class ArticleHighlight(models.Model):
    """Foydalanuvchi maqola ichida rangli marker bilan belgilagan joylari."""
    class Color(models.TextChoices):
        YELLOW = 'yellow', 'Sariq'
        GREEN = 'green', 'Yashil'
        PINK = 'pink', 'Pushti'
        BLUE = 'blue', 'Moviy'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='article_highlights')
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='highlights')
    paragraph_index = models.PositiveSmallIntegerField('Abzats raqami')
    start_offset = models.PositiveIntegerField('Boshlanish')
    end_offset = models.PositiveIntegerField('Tugash')
    selected_text = models.CharField('Belgilangan matn', max_length=500)
    color = models.CharField('Rang', max_length=16, choices=Color.choices, default=Color.YELLOW)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)

    class Meta:
        db_table = 'article_highlights'
        ordering = ['paragraph_index', 'start_offset', 'created_at']
        indexes = [
            models.Index(fields=['user', 'article', 'paragraph_index'], name='art_hl_user_art_idx'),
        ]
        verbose_name = 'Maqola belgisi (Highlight)'
        verbose_name_plural = 'Maqola belgilari (Highlights)'

    def __str__(self):
        return f'{self.user} [{self.color}] {self.selected_text[:40]}'


class UserVocabWord(models.Model):
    """O'quvchining shaxsiy lug'ati (maqoladan saqlangan yoki qo'lda qo'shilgan so'zlar + Flashcard)."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='vocab_words')
    source_lang = models.CharField('Til', max_length=20, choices=Article.Language.choices, default=Article.Language.ENGLISH)
    word = models.CharField("So'z / ibora", max_length=180)
    normalized_word = models.CharField('Normallashtirilgan', max_length=180)
    translation_uz = models.CharField("O'zbekcha tarjima", max_length=255)
    other_meanings = models.CharField("Boshqa ma'nolari", max_length=320, blank=True, default='')
    part_of_speech = models.CharField("So'z turkumi", max_length=60, blank=True, default='')
    context_sentence = models.CharField('Kontekst gapi', max_length=320, blank=True, default='')
    article = models.ForeignKey(Article, on_delete=models.SET_NULL, null=True, blank=True, related_name='saved_vocab_words')
    is_mastered = models.BooleanField('Yodlandi', default=False)
    review_count = models.PositiveIntegerField('Takrorlangan soni', default=0)
    created_at = models.DateTimeField('Saqlangan', auto_now_add=True)
    updated_at = models.DateTimeField('Yangilangan', auto_now=True)

    class Meta:
        db_table = 'user_vocab_words'
        ordering = ['is_mastered', '-created_at']
        constraints = [
            models.UniqueConstraint(fields=['user', 'source_lang', 'normalized_word'], name='uq_user_vocab_lang_word'),
        ]
        indexes = [
            models.Index(fields=['user', 'source_lang', 'is_mastered'], name='user_vocab_filter_idx'),
        ]
        verbose_name = "Shaxsiy lug'at so'zi"
        verbose_name_plural = "Shaxsiy lug'at so'zlari"

    def __str__(self):
        return f'{self.user} [{self.source_lang}] {self.word} -> {self.translation_uz}'
