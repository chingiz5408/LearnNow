from django.contrib import admin

from .models import Article, ArticleHighlight, ArticleUnlock, UserVocabWord, WordTranslationCache


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'language', 'topic', 'kind', 'level_code', 'coin_price', 'reading_minutes', 'is_active')
    list_editable = ('coin_price', 'is_active')
    list_filter = ('language', 'topic', 'kind', 'level_code', 'is_active')
    search_fields = ('title', 'subtitle', 'slug', 'body')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(ArticleUnlock)
class ArticleUnlockAdmin(admin.ModelAdmin):
    list_display = ('user', 'article', 'coins_paid', 'unlocked_at')
    search_fields = ('user__username', 'user__full_name', 'article__title')
    readonly_fields = ('unlocked_at',)


@admin.register(WordTranslationCache)
class WordTranslationCacheAdmin(admin.ModelAdmin):
    list_display = (
        'normalized_text',
        'source_lang',
        'translation_uz',
        'other_meanings',
        'part_of_speech',
        'hit_count',
        'updated_at',
    )
    list_editable = ('translation_uz', 'other_meanings')
    list_filter = ('source_lang', 'part_of_speech')
    search_fields = ('normalized_text', 'translation_uz', 'other_meanings')
    ordering = ('-hit_count', '-updated_at')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(ArticleHighlight)
class ArticleHighlightAdmin(admin.ModelAdmin):
    list_display = ('user', 'article', 'color', 'selected_text', 'paragraph_index', 'created_at')
    list_filter = ('color', 'article__language')
    search_fields = ('user__username', 'article__title', 'selected_text')
    readonly_fields = ('created_at',)


@admin.register(UserVocabWord)
class UserVocabWordAdmin(admin.ModelAdmin):
    list_display = ('user', 'word', 'source_lang', 'translation_uz', 'is_mastered', 'review_count', 'created_at')
    list_filter = ('source_lang', 'is_mastered')
    search_fields = ('user__username', 'word', 'translation_uz')
    readonly_fields = ('created_at', 'updated_at')
