import uuid

from django.conf import settings
from django.db import models


class Exam(models.Model):
    class ExamFamily(models.TextChoices):
        IELTS = 'ielts', 'IELTS'
        CEFR = 'cefr', 'CEFR'
        TOPIK = 'topik', 'TOPIK'
        HSK = 'hsk', 'HSK'
        GOETHE = 'goethe', 'Goethe'
        TORFL = 'torfl', 'TORFL'
        OTHER = 'other', 'Boshqa'

    class ExamType(models.TextChoices):
        MOCK = 'mock', 'Mock'
        SECTION = 'section', 'Section'
        QUIZ = 'quiz', 'Quiz'

    id = models.SlugField(primary_key=True, max_length=80)  # masalan: ielts-full
    slug = models.SlugField(max_length=100, unique=True)
    title = models.CharField('Nomi', max_length=200)
    exam_family = models.CharField('Oilasi', max_length=30, choices=ExamFamily.choices)
    exam_type = models.CharField('Turi', max_length=30, choices=ExamType.choices, default=ExamType.MOCK)
    level_code = models.CharField('Daraja kodi', max_length=20, blank=True, default='')
    language = models.CharField('Til', max_length=20, default='english')
    description = models.TextField('Tavsif', blank=True, default='')
    duration_minutes = models.PositiveIntegerField('Davomiylik (daqiqa)', null=True, blank=True)
    coin_price = models.PositiveIntegerField('Narxi (tanga)', default=0)
    is_active = models.BooleanField('Faol', default=True)
    sort_order = models.PositiveIntegerField('Tartib', default=0)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_exams',
        verbose_name='Muallif (Tuzuvchi)',
    )
    meta_json = models.JSONField('Meta', default=dict, blank=True)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)
    updated_at = models.DateTimeField('Yangilangan', auto_now=True)

    class Meta:
        db_table = 'exams'
        verbose_name = 'Imtihon'
        verbose_name_plural = 'Imtihonlar'
        ordering = ['sort_order', 'title']
        indexes = [
            models.Index(fields=['exam_family', 'is_active', 'sort_order'], name='exams_family_active_idx'),
        ]

    def __str__(self):
        return self.title


class ExamSection(models.Model):
    class Skill(models.TextChoices):
        LISTENING = 'listening', 'Listening'
        READING = 'reading', 'Reading'
        WRITING = 'writing', 'Writing'
        SPEAKING = 'speaking', 'Speaking'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='sections')
    skill = models.CharField("Ko'nikma", max_length=20, choices=Skill.choices)
    title = models.CharField('Sarlavha', max_length=200)
    order_no = models.PositiveIntegerField('Tartib raqami')
    duration_minutes = models.PositiveIntegerField('Davomiylik (daqiqa)', null=True, blank=True)
    instructions = models.TextField("Ko'rsatma", blank=True, default='')
    config_json = models.JSONField('Konfiguratsiya', default=dict, blank=True)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)

    class Meta:
        db_table = 'exam_sections'
        verbose_name = "Imtihon bo'limi"
        verbose_name_plural = "Imtihon bo'limlari"
        ordering = ['exam', 'order_no']
        constraints = [
            models.UniqueConstraint(fields=['exam', 'order_no'], name='uq_exam_section_order'),
        ]
        indexes = [
            models.Index(fields=['exam', 'skill'], name='exam_sections_skill_idx'),
        ]

    def __str__(self):
        return f'{self.exam_id} / {self.skill} #{self.order_no}'


class Question(models.Model):
    class QuestionType(models.TextChoices):
        MCQ = 'mcq', 'Multiple Choice'
        GAP_FILL = 'gap_fill', 'Gap Fill'
        WRITING = 'writing', 'Writing'
        SPEAKING_PROMPT = 'speaking_prompt', 'Speaking Prompt'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    section = models.ForeignKey(ExamSection, on_delete=models.CASCADE, related_name='questions')
    order_no = models.PositiveIntegerField('Tartib raqami')
    q_type = models.CharField('Savol turi', max_length=30, choices=QuestionType.choices, default=QuestionType.MCQ)
    prompt = models.TextField('Savol matni')
    payload_json = models.JSONField('Payload', default=dict, blank=True)
    points = models.DecimalField('Ball', max_digits=6, decimal_places=2, default=1)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)

    class Meta:
        db_table = 'questions'
        verbose_name = 'Savol'
        verbose_name_plural = 'Savollar'
        ordering = ['section', 'order_no']
        constraints = [
            models.UniqueConstraint(fields=['section', 'order_no'], name='uq_question_section_order'),
        ]

    def __str__(self):
        return f'Q{self.order_no} ({self.q_type})'


class ExamAttempt(models.Model):
    class Status(models.TextChoices):
        IN_PROGRESS = 'in_progress', 'Jarayonda'
        SUBMITTED = 'submitted', 'Topshirilgan'
        EVALUATED = 'evaluated', 'Baholangan'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='exam_attempts')
    exam = models.ForeignKey(Exam, on_delete=models.SET_NULL, null=True, blank=True, related_name='attempts')
    exam_title_snapshot = models.CharField('Imtihon nomi (snapshot)', max_length=200)
    exam_type = models.CharField('Imtihon turi', max_length=30)
    skill = models.CharField("Ko'nikma", max_length=20, blank=True, default='')
    status = models.CharField('Holat', max_length=20, choices=Status.choices, default=Status.SUBMITTED)
    started_at = models.DateTimeField('Boshlangan vaqt', null=True, blank=True)
    submitted_at = models.DateTimeField('Topshirilgan vaqt', null=True, blank=True)
    duration_sec = models.PositiveIntegerField('Davomiylik (sekund)', null=True, blank=True)
    total_questions = models.PositiveIntegerField('Jami savollar', null=True, blank=True)
    correct_count = models.PositiveIntegerField("To'g'ri javoblar", null=True, blank=True)
    score_pct = models.DecimalField('Foiz natija', max_digits=5, decimal_places=2, null=True, blank=True)
    overall_label = models.CharField('Umumiy label', max_length=50, blank=True, default='')
    overall_sub = models.CharField('Umumiy tavsif', max_length=100, blank=True, default='')
    band_score = models.DecimalField('Band', max_digits=3, decimal_places=1, null=True, blank=True)
    result_json = models.JSONField('Natija detallari', default=dict, blank=True)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)

    class Meta:
        db_table = 'exam_attempts'
        verbose_name = 'Imtihon urinishi'
        verbose_name_plural = 'Imtihon urinishlari'
        ordering = ['-submitted_at', '-created_at']
        indexes = [
            models.Index(fields=['user', '-submitted_at'], name='attempts_user_sub_idx'),
            models.Index(fields=['exam', '-submitted_at'], name='attempts_exam_sub_idx'),
            models.Index(fields=['user', 'exam_type', '-submitted_at'], name='attempts_user_type_idx'),
        ]

    def __str__(self):
        return f'{self.user_id} - {self.exam_title_snapshot} ({self.score_pct}%)'


class AttemptAnswer(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    attempt = models.ForeignKey(ExamAttempt, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.SET_NULL, null=True, blank=True, related_name='attempt_answers')
    question_ref = models.CharField('Savol referensi', max_length=120, blank=True, default='')
    answer_json = models.JSONField('Javob', default=dict)
    is_correct = models.BooleanField("To'g'ri", null=True, blank=True)
    score_awarded = models.DecimalField('Olingan ball', max_digits=6, decimal_places=2, null=True, blank=True)
    max_score = models.DecimalField('Maksimal ball', max_digits=6, decimal_places=2, null=True, blank=True)
    audio_file = models.FileField('Audio', upload_to='speaking/', null=True, blank=True)
    ai_status = models.CharField('AI holati', max_length=20, default='pending')
    ai_feedback = models.TextField('AI izohi', blank=True, default='')
    ai_raw_json = models.JSONField('AI xom javobi', default=dict, blank=True)
    created_at = models.DateTimeField('Yaratilgan', auto_now_add=True)

    class Meta:
        db_table = 'attempt_answers'
        verbose_name = 'Urinish javobi'
        verbose_name_plural = 'Urinish javoblari'
        indexes = [
            models.Index(fields=['attempt'], name='attempt_answers_attempt_idx'),
        ]

    def __str__(self):
        return f'Answer {self.id} ({self.attempt_id})'
