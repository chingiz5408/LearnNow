from django.contrib import admin
from django.db.models import Count
from django.urls import reverse
from django.utils.html import format_html

from .models import AttemptAnswer, Exam, ExamAttempt, ExamSection, Question


class ExamAttemptInline(admin.TabularInline):
    """Imtihon sahifasida uni kimlar va qachon ishlaganini ko'rsatadi."""
    model = ExamAttempt
    extra = 0
    fields = ('user', 'status', 'score_pct', 'overall_label', 'submitted_at')
    readonly_fields = ('user', 'status', 'score_pct', 'overall_label', 'submitted_at')
    ordering = ('-submitted_at', '-created_at')
    can_delete = False
    show_change_link = True
    max_num = 0
    verbose_name = 'Ushbu testni ishlagan o‘quvchi'
    verbose_name_plural = 'Ushbu testni ishlagan o‘quvchilar'


class ExamSectionInline(admin.TabularInline):
    model = ExamSection
    extra = 0
    fields = ('order_no', 'skill', 'title', 'duration_minutes')
    ordering = ('order_no',)
    show_change_link = True


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 0
    fields = ('order_no', 'q_type', 'prompt', 'points')
    ordering = ('order_no',)
    show_change_link = True


class AttemptAnswerInline(admin.TabularInline):
    model = AttemptAnswer
    extra = 0
    fields = ('question', 'is_correct', 'score_awarded', 'max_score', 'ai_status')
    readonly_fields = ('question', 'is_correct', 'score_awarded', 'max_score', 'ai_status')
    can_delete = False


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'exam_family_badge',
        'author_display',
        'attempts_total_link',
        'unique_students_count',
        'sections_total',
        'coin_price',
        'is_active',
        'sort_order',
    )
    list_editable = ('coin_price', 'is_active', 'sort_order')
    list_filter = ('exam_family', 'created_by', 'exam_type', 'is_active', 'language')
    search_fields = ('id', 'slug', 'title', 'created_by__username', 'created_by__full_name')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ExamSectionInline, ExamAttemptInline]
    actions = ['make_active', 'make_inactive', 'set_price_20', 'set_price_40', 'set_price_100']
    list_per_page = 25

    def get_queryset(self, request):
        return (
            super().get_queryset(request)
            .select_related('created_by')
            .annotate(
                _sec_count=Count('sections', distinct=True),
                _att_count=Count('attempts', distinct=True),
                _stu_count=Count('attempts__user', distinct=True),
            )
        )

    def save_model(self, request, obj, form, change):
        if not change and not obj.created_by_id:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

    @admin.display(description='Muallif', ordering='created_by')
    def author_display(self, obj):
        if obj.created_by:
            return obj.created_by.full_name or obj.created_by.username
        return 'Tizim / Baza'

    @admin.display(description='Ishlangan', ordering='_att_count')
    def attempts_total_link(self, obj):
        cnt = getattr(obj, '_att_count', 0) or 0
        url = reverse('admin:exams_examattempt_changelist') + f'?exam__id__exact={obj.id}'
        return format_html('<a href="{}" style="font-weight:700;color:#059669;">{} marta</a>', url, cnt)

    @admin.display(description="O'quvchilar", ordering='_stu_count')
    def unique_students_count(self, obj):
        return f'{getattr(obj, "_stu_count", 0) or 0} nafar'

    @admin.display(description="Yo'nalish", ordering='exam_family')
    def exam_family_badge(self, obj):
        colors = {
            'cefr': ('#065f46', '#d1fae5'),
            'ielts': ('#1e40af', '#dbeafe'),
            'goethe': ('#92400e', '#fef3c7'),
            'topik': ('#9d174d', '#fce7f3'),
            'hsk': ('#991b1b', '#fee2e2'),
            'torfl': ('#3730a3', '#e0e7ff'),
        }
        fg, bg = colors.get(obj.exam_family, ('#334155', '#f1f5f9'))
        return format_html(
            '<span style="padding:3px 9px;border-radius:999px;font-weight:700;font-size:11px;color:{};background:{};">{}</span>',
            fg, bg, obj.get_exam_family_display(),
        )

    @admin.display(description="Bo'limlar", ordering='_sec_count')
    def sections_total(self, obj):
        return f'{obj._sec_count} ta'

    @admin.action(description='Tanlangan imtihonlarni faollashtirish')
    def make_active(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} ta imtihon faollashtirildi.')

    @admin.action(description='Tanlangan imtihonlarni nofaol qilish')
    def make_inactive(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} ta imtihon nofaol qilindi.')

    @admin.action(description='Narxni 20 tanga qilish (Reading/Listening)')
    def set_price_20(self, request, queryset):
        updated = queryset.update(coin_price=20)
        self.message_user(request, f'{updated} ta imtihon narxi 20 tanga qilindi.')

    @admin.action(description='Narxni 40 tanga qilish (Writing/Speaking)')
    def set_price_40(self, request, queryset):
        updated = queryset.update(coin_price=40)
        self.message_user(request, f'{updated} ta imtihon narxi 40 tanga qilindi.')

    @admin.action(description='Narxni 100 tanga qilish (Full Mock)')
    def set_price_100(self, request, queryset):
        updated = queryset.update(coin_price=100)
        self.message_user(request, f'{updated} ta imtihon narxi 100 tanga qilindi.')


@admin.register(ExamSection)
class ExamSectionAdmin(admin.ModelAdmin):
    list_display = ('exam', 'order_no', 'skill', 'title', 'questions_total', 'duration_minutes')
    list_filter = ('skill', 'exam__exam_family')
    search_fields = ('title', 'exam__title', 'exam__slug')
    inlines = [QuestionInline]
    list_per_page = 30

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('exam').annotate(_q_count=Count('questions'))

    @admin.display(description='Savollar', ordering='_q_count')
    def questions_total(self, obj):
        return f'{obj._q_count} ta'


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('section', 'order_no', 'q_type', 'short_prompt', 'points')
    list_filter = ('q_type', 'section__skill')
    search_fields = ('prompt', 'section__title', 'section__exam__title')
    list_per_page = 40

    @admin.display(description='Savol')
    def short_prompt(self, obj):
        txt = (obj.prompt or '').strip()
        return (txt[:75] + '...') if len(txt) > 75 else txt


@admin.register(ExamAttempt)
class ExamAttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'exam_title_snapshot', 'status_badge', 'score_display', 'overall_label', 'submitted_at')
    list_filter = ('status', 'exam_type', 'exam__exam_family')
    search_fields = ('exam_title_snapshot', 'user__full_name', 'user__username', 'user__email')
    readonly_fields = ('created_at', 'started_at', 'submitted_at')
    date_hierarchy = 'created_at'
    inlines = [AttemptAnswerInline]
    list_per_page = 25

    @admin.display(description='Holat', ordering='status')
    def status_badge(self, obj):
        styles = {
            'evaluated': ('#065f46', '#d1fae5'),
            'submitted': ('#1e40af', '#dbeafe'),
            'in_progress': ('#92400e', '#fef3c7'),
        }
        fg, bg = styles.get(obj.status, ('#334155', '#f1f5f9'))
        return format_html(
            '<span style="padding:3px 9px;border-radius:999px;font-weight:700;font-size:11px;color:{};background:{};">{}</span>',
            fg, bg, obj.get_status_display(),
        )

    @admin.display(description='Natija', ordering='score_pct')
    def score_display(self, obj):
        if obj.score_pct is None:
            return '—'
        return f'{obj.score_pct}%'


@admin.register(AttemptAnswer)
class AttemptAnswerAdmin(admin.ModelAdmin):
    list_display = ('attempt', 'question', 'is_correct', 'score_awarded', 'max_score', 'ai_status')
    list_filter = ('is_correct', 'ai_status')
    list_per_page = 40
