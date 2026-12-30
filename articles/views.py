import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import F, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from billing.services import InsufficientCoinsError, debit_coins
from core.services.groq import GroqError, generate_text

from .models import Article, ArticleHighlight, ArticleUnlock, UserVocabWord, WordTranslationCache

LANGUAGE_META = [
    ('all', '🌐', 'Barcha tillar'),
    ('english', '🇬🇧', 'Ingliz tili'),
    ('german', '🇩🇪', 'Nemis tili'),
    ('korean', '🇰🇷', 'Koreys tili'),
    ('chinese', '🇨🇳', 'Xitoy tili'),
    ('russian', '🇷🇺', 'Rus tili'),
]

LANG_NAME_MAP = {
    'english': 'English',
    'german': 'German',
    'korean': 'Korean',
    'chinese': 'Chinese',
    'russian': 'Russian',
}


@login_required
def article_list_view(request):
    """Tillar va mavzular bo'yicha saralanadigan maqolalar va ma'ruzalar kutubxonasi."""
    lang = (request.GET.get('lang') or 'all').strip().lower()
    topic = (request.GET.get('topic') or 'all').strip().lower()
    kind = (request.GET.get('kind') or 'all').strip().lower()
    q = (request.GET.get('q') or '').strip()

    all_active = Article.objects.filter(is_active=True)
    lang_counts = {'all': all_active.count()}
    for code, _flag, _label in LANGUAGE_META[1:]:
        lang_counts[code] = all_active.filter(language=code).count()

    qs = all_active
    if lang != 'all':
        qs = qs.filter(language=lang)
    if topic != 'all':
        qs = qs.filter(topic=topic)
    if kind in ('article', 'lecture'):
        qs = qs.filter(kind=kind)
    if q:
        qs = qs.filter(
            Q(title__icontains=q)
            | Q(subtitle__icontains=q)
            | Q(body__icontains=q)
        )

    unlocked_ids = set(
        ArticleUnlock.objects.filter(user=request.user).values_list('article_id', flat=True)
    )
    articles = list(qs.order_by('-created_at'))
    for art in articles:
        art.is_unlocked = (art.coin_price == 0) or (art.id in unlocked_ids)

    language_tabs = [
        {'code': code, 'flag': flag, 'label': label, 'count': lang_counts.get(code, 0)}
        for code, flag, label in LANGUAGE_META
    ]

    paid_prices = sorted({p for p in all_active.values_list('coin_price', flat=True) if p and p > 0})
    if len(paid_prices) == 1:
        price_label = f'{paid_prices[0]} tanga'
    elif len(paid_prices) > 1:
        price_label = f'{paid_prices[0]}–{paid_prices[-1]} tanga'
    else:
        price_label = f"{Article._meta.get_field('coin_price').default} tanga"

    return render(request, 'articles/list.html', {
        'page_title': "Maqolalar va Ma'ruzalar",
        'articles': articles,
        'language_tabs': language_tabs,
        'topics': Article.Topic.choices,
        'lang': lang,
        'topic': topic,
        'kind': kind,
        'q': q,
        'price_label': price_label,
    })


@login_required
def article_detail_view(request, slug):
    """Maqola / ma'ruza o'qish oynasi (10 tanga bilan ochilgach to'liq matn + belgilab tarjima)."""
    article = get_object_or_404(Article, slug=slug, is_active=True)
    is_unlocked = (article.coin_price == 0) or ArticleUnlock.objects.filter(
        user=request.user,
        article=article,
    ).exists()

    related = list(
        Article.objects.filter(is_active=True, language=article.language)
        .exclude(id=article.id)
        .order_by('-created_at')[:3]
    )

    highlights_data = []
    if is_unlocked:
        highlights_data = [
            {
                'id': str(h.id),
                'paragraph_index': h.paragraph_index,
                'start_offset': h.start_offset,
                'end_offset': h.end_offset,
                'selected_text': h.selected_text,
                'color': h.color,
            }
            for h in ArticleHighlight.objects.filter(user=request.user, article=article)
        ]

    return render(request, 'articles/detail.html', {
        'page_title': article.title,
        'article': article,
        'is_unlocked': is_unlocked,
        'related': related,
        'highlights_data': highlights_data,
    })


@login_required
@require_POST
def article_unlock_view(request, slug):
    """Maqolani 10 tanga evaziga doimiy ochish (atomar va idempotent)."""
    article = get_object_or_404(Article, slug=slug, is_active=True)
    if article.coin_price <= 0 or ArticleUnlock.objects.filter(user=request.user, article=article).exists():
        return redirect('articles:detail', slug=article.slug)

    try:
        with transaction.atomic():
            debit_coins(
                user=request.user,
                amount=article.coin_price,
                description=f"Maqola ochildi: {article.title}",
                idempotency_key=f'article_unlock:{request.user.id}:{article.id}',
                reference_id=str(article.id),
            )
            ArticleUnlock.objects.get_or_create(
                user=request.user,
                article=article,
                defaults={'coins_paid': article.coin_price},
            )
    except InsufficientCoinsError as exc:
        messages.warning(
            request,
            f"Tangalaringiz yetarli emas! Ushbu maqolani ochish uchun {exc.required} tanga kerak, "
            f"balansingizda {exc.available} tanga mavjud.",
        )
        return redirect('billing:tariffs')

    messages.success(request, f"«{article.title}» ochildi (-{article.coin_price} tanga). Endi istalgan vaqtda qayta o‘qishingiz mumkin!")
    return redirect('articles:detail', slug=article.slug)


LANG_ISO_MAP = {
    'english': 'en',
    'german': 'de',
    'korean': 'ko',
    'chinese': 'zh-CN',
    'russian': 'ru',
}

POS_UZ_MAP = {
    'noun': 'ot',
    'verb': "fe'l",
    'adjective': 'sifat',
    'adverb': 'ravish',
    'pronoun': 'olmosh',
    'preposition': "ko'makchi",
    'conjunction': "bog'lovchi",
    'interjection': 'undov',
}


def _google_translate_uz(text: str, source_lang: str) -> dict | None:
    """
    Google Translate NMT + Dictionary (client=gtx) orqali 100-200ms ichida
    aniq O'zbekcha tarjima, so'z turkumi va sinonimlarni oladi.
    """
    sl = LANG_ISO_MAP.get(source_lang, 'auto')
    qs = urllib.parse.urlencode([
        ('client', 'gtx'),
        ('sl', sl),
        ('tl', 'uz'),
        ('dt', 't'),
        ('dt', 'bd'),
        ('q', text),
    ])
    url = f'https://translate.googleapis.com/translate_a/single?{qs}'
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'},
    )
    try:
        with urllib.request.urlopen(req, timeout=6) as resp:
            data = json.loads(resp.read().decode('utf-8'))
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError):
        return None

    if not isinstance(data, list) or not data or not data[0]:
        return None

    translated_parts = [seg[0] for seg in data[0] if isinstance(seg, list) and seg and seg[0]]
    translation_uz = ''.join(translated_parts).strip()
    if not translation_uz:
        return None

    part_of_speech = ''
    synonyms = []
    if len(data) > 1 and isinstance(data[1], list) and data[1]:
        first_dict = data[1][0]
        if isinstance(first_dict, list) and first_dict:
            raw_pos = str(first_dict[0] or '').strip().lower()
            part_of_speech = POS_UZ_MAP.get(raw_pos, raw_pos)
            if len(first_dict) > 1 and isinstance(first_dict[1], list):
                synonyms = [str(s).strip() for s in first_dict[1][:4] if s]

    other_meanings = ''
    if synonyms:
        alt = [s for s in synonyms if s.lower() != translation_uz.lower()]
        if alt:
            other_meanings = ', '.join(alt)

    return {
        'translation_uz': translation_uz[:255],
        'other_meanings': other_meanings[:320],
        'part_of_speech': part_of_speech[:60],
        'explanation': '',
    }


def _extract_json(raw: str) -> dict:
    text = (raw or '').strip()
    m = re.search(r'\{[\s\S]*\}', text)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    return {}


@login_required
@require_POST
def article_translate_word_view(request):
    """
    Maqola ichida belgilangan so'z yoki qisqa iborani O'zbek tiliga tarjima qiladi.
    Avval bazadagi WordTranslationCache dan qidiradi, topilmasa Groq AI orqali tarjima qilib keshlaydi.
    """
    try:
        body = json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return JsonResponse({'ok': False, 'error': 'Noto‘g‘ri JSON.'}, status=400)

    raw_text = re.sub(r'\s+', ' ', str(body.get('text') or '')).strip()
    source_lang = (body.get('language') or 'english').strip().lower()
    context_sentence = re.sub(r'\s+', ' ', str(body.get('context') or '')).strip()[:280]

    if not raw_text:
        return JsonResponse({'ok': False, 'error': 'Tarjima qilish uchun so‘z belgilang.'}, status=400)
    if len(raw_text) > 160:
        return JsonResponse({'ok': False, 'error': 'Iltimos, qisqaroq so‘z yoki ibora belgilang (160 belgigacha).'}, status=400)

    norm = raw_text.strip('.,!?;:"\'()[]«»—–-').lower()
    if not norm:
        return JsonResponse({'ok': False, 'error': 'So‘z topilmadi.'}, status=400)

    # 1. Keshdan tekshiramiz (bepul va bir zumda) + hisoblagichni oshiramiz
    cached = WordTranslationCache.objects.filter(source_lang=source_lang, normalized_text=norm).first()
    if cached:
        WordTranslationCache.objects.filter(pk=cached.pk).update(
            hit_count=F('hit_count') + 1,
            updated_at=timezone.now(),
        )
        return JsonResponse({
            'ok': True,
            'word': raw_text,
            'translation_uz': cached.translation_uz,
            'other_meanings': cached.other_meanings,
            'part_of_speech': cached.part_of_speech,
            'explanation': cached.explanation,
            'hit_count': cached.hit_count + 1,
            'cached': True,
        })

    # 2. Birinchi navbatda Google Translate NMT (brauzerdagi kabi tez va aniq, ~150ms)
    gt = _google_translate_uz(raw_text, source_lang)
    if gt:
        translation_uz = gt['translation_uz']
        other_meanings = gt['other_meanings']
        part_of_speech = gt['part_of_speech']
        explanation = gt['explanation']
    else:
        # 3. Zaxira: Groq AI tarjima
        lang_label = LANG_NAME_MAP.get(source_lang, source_lang.title())
        prompt = (
            "Siz professional ko'p tilli lug'at tarjimonisiz. "
            "Berilgan so'z yoki iborani sof, adabiy O'zbek tiliga (lotin alifbosida) tarjima qiling. "
            "Faqat JSON qaytaring: "
            "{\"translation_uz\": \"...\", \"other_meanings\": \"sinonim1, sinonim2\", \"part_of_speech\": \"...\", \"explanation\": \"...\"}.\n\n"
            f"Manba til: {lang_label}\n"
            f"Belgilangan so'z/ibora: {raw_text}"
        )
        if context_sentence:
            prompt += f"\nKontekst gapi: {context_sentence}"

        translate_model = os.environ.get('GROQ_TRANSLATE_MODEL', 'llama-3.3-70b-versatile').strip() or None
        try:
            try:
                raw_reply = generate_text(prompt, model=translate_model, max_tokens=450)
            except GroqError:
                raw_reply = generate_text(prompt, max_tokens=450)
            data = _extract_json(raw_reply)
            translation_uz = str(data.get('translation_uz') or '').strip()
            other_meanings = str(data.get('other_meanings') or '').strip()[:320]
            part_of_speech = str(data.get('part_of_speech') or '').strip()[:60]
            explanation = str(data.get('explanation') or '').strip()[:320]
            if not translation_uz:
                translation_uz = raw_reply.strip()[:200]
        except GroqError as exc:
            return JsonResponse({'ok': False, 'error': f'Tarjima xizmati band: {exc}'}, status=503)

    WordTranslationCache.objects.update_or_create(
        source_lang=source_lang,
        normalized_text=norm,
        defaults={
            'translation_uz': translation_uz[:255],
            'other_meanings': other_meanings[:320],
            'part_of_speech': part_of_speech,
            'explanation': explanation,
            'hit_count': 1,
        },
    )

    return JsonResponse({
        'ok': True,
        'word': raw_text,
        'translation_uz': translation_uz,
        'other_meanings': other_meanings,
        'part_of_speech': part_of_speech,
        'explanation': explanation,
        'hit_count': 1,
        'cached': False,
    })


VALID_HL_COLORS = {c[0] for c in ArticleHighlight.Color.choices}


@login_required
@require_POST
def article_highlight_create_view(request, slug):
    """Maqola ichida rangli marker (highlight) saqlash."""
    article = get_object_or_404(Article, slug=slug, is_active=True)
    is_unlocked = (article.coin_price == 0) or ArticleUnlock.objects.filter(
        user=request.user,
        article=article,
    ).exists()
    if not is_unlocked:
        return JsonResponse({'ok': False, 'error': 'Avval maqolani oching.'}, status=403)

    try:
        body = json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return JsonResponse({'ok': False, 'error': 'Noto‘g‘ri JSON.'}, status=400)

    try:
        paragraph_index = int(body.get('paragraph_index'))
        start_offset = int(body.get('start_offset'))
        end_offset = int(body.get('end_offset'))
    except (TypeError, ValueError):
        return JsonResponse({'ok': False, 'error': 'Belgilash koordinatalari noto‘g‘ri.'}, status=400)

    selected_text = re.sub(r'\s+', ' ', str(body.get('selected_text') or '')).strip()[:500]
    color = str(body.get('color') or 'yellow').strip().lower()
    if color not in VALID_HL_COLORS:
        color = 'yellow'

    if paragraph_index < 0 or start_offset < 0 or end_offset <= start_offset or not selected_text:
        return JsonResponse({'ok': False, 'error': 'Matn to‘g‘ri belgilanmadi.'}, status=400)

    hl = ArticleHighlight.objects.create(
        user=request.user,
        article=article,
        paragraph_index=paragraph_index,
        start_offset=start_offset,
        end_offset=end_offset,
        selected_text=selected_text,
        color=color,
    )
    return JsonResponse({
        'ok': True,
        'highlight': {
            'id': str(hl.id),
            'paragraph_index': hl.paragraph_index,
            'start_offset': hl.start_offset,
            'end_offset': hl.end_offset,
            'selected_text': hl.selected_text,
            'color': hl.color,
        },
    })


@login_required
@require_POST
def article_highlight_update_view(request, highlight_id):
    """Mavjud highlight rangini o'zgartirish."""
    hl = get_object_or_404(ArticleHighlight, id=highlight_id, user=request.user)
    try:
        body = json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return JsonResponse({'ok': False, 'error': 'Noto‘g‘ri JSON.'}, status=400)

    color = str(body.get('color') or '').strip().lower()
    if color not in VALID_HL_COLORS:
        return JsonResponse({'ok': False, 'error': 'Noto‘g‘ri rang.'}, status=400)

    hl.color = color
    hl.save(update_fields=['color'])
    return JsonResponse({'ok': True, 'id': str(hl.id), 'color': hl.color})


@login_required
@require_POST
def article_highlight_delete_view(request, highlight_id):
    """Mavjud highlightni o'chirish."""
    hl = get_object_or_404(ArticleHighlight, id=highlight_id, user=request.user)
    hl.delete()
    return JsonResponse({'ok': True, 'id': str(highlight_id)})


# ==========================================================================
# MENING LUG'ATIM (SHAXSIY LUG'AT + INTERAKTIV FLASHCARDS)
# ==========================================================================

TTS_LANG_MAP = {
    'english': 'en-US',
    'german': 'de-DE',
    'korean': 'ko-KR',
    'chinese': 'zh-CN',
    'russian': 'ru-RU',
}


@login_required
def vocab_list_view(request):
    """O'quvchining shaxsiy lug'ati va Flashcard mashqi sahifasi."""
    lang = (request.GET.get('lang') or 'all').strip().lower()
    status = (request.GET.get('status') or 'all').strip().lower()
    q = (request.GET.get('q') or '').strip()

    all_words = UserVocabWord.objects.filter(user=request.user).select_related('article')
    total_count = all_words.count()
    mastered_count = all_words.filter(is_mastered=True).count()
    learning_count = total_count - mastered_count

    lang_counts = {'all': total_count}
    for code, _flag, _label in LANGUAGE_META[1:]:
        lang_counts[code] = all_words.filter(source_lang=code).count()

    qs = all_words
    if lang != 'all':
        qs = qs.filter(source_lang=lang)
    if status == 'learning':
        qs = qs.filter(is_mastered=False)
    elif status == 'mastered':
        qs = qs.filter(is_mastered=True)
    if q:
        qs = qs.filter(
            Q(word__icontains=q)
            | Q(translation_uz__icontains=q)
            | Q(other_meanings__icontains=q)
        )

    words = list(qs)
    flashcards_data = [
        {
            'id': str(w.id),
            'word': w.word,
            'translation_uz': w.translation_uz,
            'other_meanings': w.other_meanings,
            'part_of_speech': w.part_of_speech,
            'context_sentence': w.context_sentence,
            'source_lang': w.source_lang,
            'lang_label': w.get_source_lang_display(),
            'tts_lang': TTS_LANG_MAP.get(w.source_lang, 'en-US'),
            'is_mastered': w.is_mastered,
        }
        for w in words
    ]

    language_tabs = [
        {'code': code, 'label': label, 'count': lang_counts.get(code, 0)}
        for code, _flag, label in LANGUAGE_META
    ]

    return render(request, 'articles/vocab.html', {
        'page_title': "Mening lug'atim",
        'words': words,
        'flashcards_data': flashcards_data,
        'language_tabs': language_tabs,
        'lang_choices': Article.Language.choices,
        'lang': lang,
        'status': status,
        'q': q,
        'total_count': total_count,
        'mastered_count': mastered_count,
        'learning_count': learning_count,
    })


@login_required
@require_POST
def vocab_save_view(request):
    """So'zni shaxsiy lug'atga saqlash (AJAX maqola oynasidan yoki qo'lda forma orqali)."""
    is_json = 'application/json' in (request.content_type or '')
    if is_json:
        try:
            data = json.loads(request.body.decode('utf-8') or '{}')
        except json.JSONDecodeError:
            return JsonResponse({'ok': False, 'error': 'Noto‘g‘ri JSON.'}, status=400)
    else:
        data = request.POST

    word = re.sub(r'\s+', ' ', str(data.get('word') or '')).strip()[:180]
    translation_uz = re.sub(r'\s+', ' ', str(data.get('translation_uz') or '')).strip()[:255]
    source_lang = str(data.get('source_lang') or 'english').strip().lower()
    valid_langs = {c[0] for c in Article.Language.choices}
    if source_lang not in valid_langs:
        source_lang = 'english'

    if not word or not translation_uz:
        if is_json:
            return JsonResponse({'ok': False, 'error': 'So‘z va tarjima kiritilishi shart.'}, status=400)
        messages.error(request, 'So‘z va O‘zbekcha tarjimani kiriting.')
        return redirect('articles:vocab')

    norm = word.strip('.,!?;:"\'()[]«»—–-').lower() or word.lower()
    article_obj = None
    article_slug = str(data.get('article_slug') or '').strip()
    if article_slug:
        article_obj = Article.objects.filter(slug=article_slug).first()

    obj, created = UserVocabWord.objects.update_or_create(
        user=request.user,
        source_lang=source_lang,
        normalized_word=norm,
        defaults={
            'word': word,
            'translation_uz': translation_uz,
            'other_meanings': str(data.get('other_meanings') or '').strip()[:320],
            'part_of_speech': str(data.get('part_of_speech') or '').strip()[:60],
            'context_sentence': str(data.get('context_sentence') or '').strip()[:320],
            **({'article': article_obj} if article_obj else {}),
        },
    )

    if is_json:
        return JsonResponse({
            'ok': True,
            'created': created,
            'id': str(obj.id),
            'word': obj.word,
            'translation_uz': obj.translation_uz,
        })

    messages.success(request, f"«{obj.word}» lug‘atingizga saqlandi.")
    return redirect('articles:vocab')


@login_required
@require_POST
def vocab_toggle_mastered_view(request, word_id):
    """So'zni 'Yodlandi' / 'Yodlanmoqda' holatiga o'tkazadi va review_count ni oshiradi."""
    obj = get_object_or_404(UserVocabWord, id=word_id, user=request.user)
    is_json = 'application/json' in (request.content_type or '')
    if is_json:
        try:
            body = json.loads(request.body.decode('utf-8') or '{}')
        except json.JSONDecodeError:
            body = {}
        if 'is_mastered' in body:
            obj.is_mastered = bool(body['is_mastered'])
        else:
            obj.is_mastered = not obj.is_mastered
    else:
        obj.is_mastered = not obj.is_mastered

    obj.review_count = (obj.review_count or 0) + 1
    obj.save(update_fields=['is_mastered', 'review_count', 'updated_at'])

    if is_json:
        return JsonResponse({
            'ok': True,
            'id': str(obj.id),
            'is_mastered': obj.is_mastered,
            'review_count': obj.review_count,
        })
    return redirect('articles:vocab')


@login_required
@require_POST
def vocab_delete_view(request, word_id):
    """So'zni shaxsiy lug'atdan o'chiradi."""
    obj = get_object_or_404(UserVocabWord, id=word_id, user=request.user)
    obj.delete()
    if 'application/json' in (request.content_type or ''):
        return JsonResponse({'ok': True, 'id': str(word_id)})
    return redirect('articles:vocab')
