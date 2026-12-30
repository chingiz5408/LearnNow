from django.core.management.base import BaseCommand

from articles.models import Article

SEED_ARTICLES = [
    {
        'slug': 'ai-transforming-modern-education',
        'title': 'How Artificial Intelligence Is Reshaping Modern Education',
        'subtitle': 'Explore how adaptive tutors and instant feedback are helping students learn languages faster than ever before.',
        'language': Article.Language.ENGLISH,
        'topic': Article.Topic.TECHNOLOGY,
        'kind': Article.Kind.ARTICLE,
        'level_code': 'B2',
        'reading_minutes': 5,
        'coin_price': 20,
        'cover_image_url': 'https://images.unsplash.com/photo-1677442136019-21780ecad995?auto=format&fit=crop&w=900&q=80',
        'vocab_json': [
            {'word': 'adaptive', 'uz': 'moslashuvchan'},
            {'word': 'personalized', 'uz': 'shaxsiylashtirilgan'},
            {'word': 'proficiency', 'uz': 'malaka / til darajasi'},
            {'word': 'feedback', 'uz': 'fikr-mulohaza'},
        ],
        'body': (
            "Over the past decade, classrooms around the world have evolved from chalkboards and printed textbooks into interactive digital ecosystems. "
            "At the center of this transformation stands artificial intelligence, a technology capable of analyzing how each individual student learns, remembers, and solves problems.\n\n"
            "Traditional education often struggled with a single pace: fast learners grew bored while struggling students fell behind. "
            "Adaptive learning platforms solve this challenge by adjusting the difficulty of exercises in real time. "
            "When a language learner repeatedly makes mistakes with past tenses, the system immediately offers targeted explanations and extra practice.\n\n"
            "In language assessment, speech recognition and large language models now provide instant feedback on essays and spoken answers. "
            "Instead of waiting days for a teacher to grade a mock exam, students receive detailed corrections, vocabulary suggestions, and model answers within seconds.\n\n"
            "Nevertheless, educators emphasize that technology cannot replace human mentorship. Empathy, cultural nuance, and motivation still depend on inspiring teachers. "
            "The most effective classrooms combine AI efficiency with human guidance, giving every student a fair chance to reach high proficiency."
        ),
    },
    {
        'slug': 'science-of-deep-sleep-and-memory',
        'title': 'The Science of Deep Sleep: Why Rest Sharpens Your Memory',
        'subtitle': 'A short lecture on how nighttime brain waves consolidate newly learned vocabulary and boost exam performance.',
        'language': Article.Language.ENGLISH,
        'topic': Article.Topic.HEALTH,
        'kind': Article.Kind.LECTURE,
        'level_code': 'B1',
        'reading_minutes': 4,
        'coin_price': 20,
        'cover_image_url': 'https://images.unsplash.com/photo-1541781774459-bb2af2f05b55?auto=format&fit=crop&w=900&q=80',
        'vocab_json': [
            {'word': 'consolidate', 'uz': 'mustahkamlamoq'},
            {'word': 'retention', 'uz': 'eslab qolish qobiliyati'},
            {'word': 'deprivation', 'uz': 'yetishmaslik / mahrumlik'},
        ],
        'body': (
            "Many students believe that staying awake until three in the morning before an important test will improve their score. "
            "However, neuroscience research proves the exact opposite: sleep is not wasted time, but the essential stage when the brain organizes new information.\n\n"
            "During deep sleep, the hippocampus replays electrical signals recorded throughout the day and transfers fragile short-term memories into stable long-term storage. "
            "Students who sleep seven to eight hours after studying vocabulary show significantly higher retention the following week.\n\n"
            "Sleep deprivation also weakens concentration and emotional balance. Even a single night of poor rest slows reaction time and reduces creative problem-solving, "
            "making reading comprehension passages feel far more exhausting than usual.\n\n"
            "To maximize your study sessions, review challenging words in the evening, avoid bright screens thirty minutes before bed, and let your sleeping brain do the heavy lifting."
        ),
    },
    {
        'slug': 'future-of-remote-work-and-global-teams',
        'title': 'The Future of Remote Work and Borderless Careers',
        'subtitle': 'Why strong English communication skills unlock international opportunities without leaving your home city.',
        'language': Article.Language.ENGLISH,
        'topic': Article.Topic.BUSINESS,
        'kind': Article.Kind.ARTICLE,
        'level_code': 'C1',
        'reading_minutes': 6,
        'coin_price': 20,
        'cover_image_url': 'https://images.unsplash.com/photo-1522071820081-009f0129c71c?auto=format&fit=crop&w=900&q=80',
        'vocab_json': [
            {'word': 'asynchronous', 'uz': 'asinxron (bir vaqtda bo‘lmagan)'},
            {'word': 'collaboration', 'uz': 'hamkorlik'},
            {'word': 'autonomy', 'uz': 'mustaqillik'},
        ],
        'body': (
            "In a rapidly interconnected economy, geography no longer dictates where talented professionals can build their careers. "
            "Software engineers in Tashkent collaborate daily with product designers in Berlin and marketing directors in London.\n\n"
            "Distributed organizations rely heavily on asynchronous communication—clear written documentation, concise emails, and structured project updates. "
            "Consequently, strong writing skills have become just as valuable as technical expertise.\n\n"
            "Remote work grants employees remarkable autonomy and eliminates exhausting daily commutes. Yet it also demands strict self-discipline: "
            "without clear boundaries between office hours and personal life, burnout can quietly creep in.\n\n"
            "Professionals who master international communication standards, cultural awareness, and time management will thrive in this borderless marketplace."
        ),
    },
    {
        'slug': 'renewable-energy-and-smart-cities',
        'title': 'Renewable Energy and the Rise of Smart Eco-Cities',
        'subtitle': 'How solar grids, electric transit, and green architecture are redesigning urban life.',
        'language': Article.Language.ENGLISH,
        'topic': Article.Topic.SCIENCE,
        'kind': Article.Kind.LECTURE,
        'level_code': 'B2',
        'reading_minutes': 5,
        'coin_price': 20,
        'cover_image_url': 'https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?auto=format&fit=crop&w=900&q=80',
        'vocab_json': [
            {'word': 'renewable', 'uz': 'qayta tiklanadigan'},
            {'word': 'emissions', 'uz': 'chiqindilar / gazlar'},
            {'word': 'sustainable', 'uz': 'barqaror'},
        ],
        'body': (
            "Cities cover less than three percent of Earth's land surface, yet they consume more than seventy percent of global energy. "
            "Making urban areas cleaner is therefore one of the most urgent priorities of the twenty-first century.\n\n"
            "Across Europe and Asia, engineers are integrating solar rooftops directly into residential buildings and deploying battery storage hubs that keep streetlights glowing after sunset. "
            "Meanwhile, quiet electric buses and dedicated cycling lanes are reducing traffic congestion and harmful emissions.\n\n"
            "Green roofs covered with native plants absorb rainwater, cool overheated streets during summer, and provide habitats for urban birds and bees. "
            "Sustainable urban planning proves that economic growth and environmental protection can advance hand in hand."
        ),
    },
    {
        'slug': 'studieren-und-leben-in-deutschland',
        'title': 'Studieren und Leben in Deutschland: Tipps für internationale Studierende',
        'subtitle': 'Nemis universitetlarida o‘qish, kundalik hayot va til muhitiga tez moslashish haqida foydali maqola.',
        'language': Article.Language.GERMAN,
        'topic': Article.Topic.EDUCATION,
        'kind': Article.Kind.ARTICLE,
        'level_code': 'B1',
        'reading_minutes': 5,
        'coin_price': 20,
        'cover_image_url': 'https://images.unsplash.com/photo-1467269204594-9661b134dd2b?auto=format&fit=crop&w=900&q=80',
        'vocab_json': [
            {'word': 'die Hochschule', 'uz': 'oliy o‘quv yurti'},
            {'word': 'die Erfahrung', 'uz': 'tajriba'},
            {'word': 'selbstständig', 'uz': 'mustaqil'},
        ],
        'body': (
            "Deutschland gehört zu den beliebtesten Studienzielen der Welt. Jedes Jahr kommen Hunderttausende junge Menschen aus verschiedenen Ländern, "
            "um an deutschen Universitäten und Hochschulen zu studieren.\n\n"
            "Ein großer Vorteil ist, dass die meisten staatlichen Universitäten keine Studiengebühren verlangen. "
            "Studierende zahlen nur einen kleinen Semesterbeitrag, der oft auch ein Ticket für den öffentlichen Nahverkehr enthält.\n\n"
            "Am Anfang kann der Alltag in einer neuen Sprache eine Herausforderung sein. Doch wer aktiv spricht, lokale Vereine besucht und regelmäßig deutsche Artikel liest, "
            "gewinnt schnell Selbstvertrauen und sammelt wertvolle internationale Erfahrungen."
        ),
    },
    {
        'slug': 'seoul-coffee-and-study-cafe-culture',
        'title': '한국의 스터디 카페와 공부 문화 (Koreya Study-Cafe madaniyati)',
        'subtitle': 'Janubiy Koreyada 24 soat ishlaydigan o‘quv kafelari va talabalarning til o‘rganish odatlari.',
        'language': Article.Language.KOREAN,
        'topic': Article.Topic.CULTURE,
        'kind': Article.Kind.ARTICLE,
        'level_code': 'B1',
        'reading_minutes': 4,
        'coin_price': 20,
        'cover_image_url': 'https://images.unsplash.com/photo-1517154421773-0529f29ea451?auto=format&fit=crop&w=900&q=80',
        'vocab_json': [
            {'word': '집중하다', 'uz': 'diqqatni jamlamoq'},
            {'word': '분위기', 'uz': 'muhit / atmosfera'},
            {'word': '시험 준비', 'uz': 'imtihonga tayyorgarlik'},
        ],
        'body': (
            "한국의 도시를 걷다 보면 어디에서나 조용하고 깔끔한 스터디 카페를 쉽게 볼 수 있습니다. "
            "많은 학생들과 직장인들이 시험 준비를 하거나 외국어를 공부하기 위해 이곳을 찾습니다.\n\n"
            "스터디 카페는 도서관보다 자유롭고 일반 카페보다 조용한 분위기가 특징입니다. "
            "편안한 의자와 밝은 조명, 그리고 무료 음료 덕분에 사람들은 오랜 시간 동안 공부에 집중할 수 있습니다.\n\n"
            "한국어를 배우는 외국인 학생들에게도 이러한 공부 문화는 매우 흥미로운 경험이 됩니다."
        ),
    },
    {
        'slug': 'modern-digital-life-in-china',
        'title': '中国的数字生活与移动支付 (Xitoyda raqamli hayot)',
        'subtitle': 'Xitoy shaharlarida mobil to‘lovlar, tezyurar poyezdlar va kundalik texnologiyalar haqida qisqa ma’ruza.',
        'language': Article.Language.CHINESE,
        'topic': Article.Topic.TECHNOLOGY,
        'kind': Article.Kind.LECTURE,
        'level_code': 'B1',
        'reading_minutes': 4,
        'coin_price': 20,
        'cover_image_url': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?auto=format&fit=crop&w=900&q=80',
        'vocab_json': [
            {'word': '移动支付', 'uz': 'mobil to‘lov'},
            {'word': '方便', 'uz': 'qulay'},
            {'word': '高铁', 'uz': 'tezyurar poyezd'},
        ],
        'body': (
            "如今在中国的大城市里，人们出门几乎不需要带现金。无论是买一杯咖啡、乘坐地铁，还是在超市购物，只要用手机扫一扫二维码就可以完成支付。\n\n"
            "除了移动支付以外，中国的高铁网络也非常发达。乘客可以在几个小时内从一个城市到达另一个遥远的城市，既安全又舒适。\n\n"
            "科技的发展让日常生活变得更加方便，也为学习汉语的外国朋友提供了许多有趣的交流话题。"
        ),
    },
    {
        'slug': 'kak-effektivno-uchit-inostrannye-yazyki',
        'title': 'Как эффективно учить иностранные языки через чтение',
        'subtitle': 'Rus tilida maqolalar o‘qish orqali so‘z boyligini tabiiy ravishda oshirish sirlari.',
        'language': Article.Language.RUSSIAN,
        'topic': Article.Topic.EDUCATION,
        'kind': Article.Kind.LECTURE,
        'level_code': 'B2',
        'reading_minutes': 5,
        'coin_price': 20,
        'cover_image_url': 'https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?auto=format&fit=crop&w=900&q=80',
        'vocab_json': [
            {'word': 'словарный запас', 'uz': 'so‘z boyligi'},
            {'word': 'контекст', 'uz': 'kontekst / matn ma’nosi'},
            {'word': 'регулярность', 'uz': 'muntazamlik'},
        ],
        'body': (
            "Регулярное чтение статей на изучаемом языке — один из самых надёжных способов расширить словарный запас и почувствовать естественную грамматику. "
            "Когда вы встречаете новое слово в живом контексте, мозг запоминает его значительно быстрее, чем из сухого списка.\n\n"
            "Не пытайтесь переводить каждое предложение дословно. Сначала уловите общий смысл абзаца, а затем выделите ключевые незнакомые слова, чтобы узнать их точное значение.\n\n"
            "Даже пятнадцать минут осознанного чтения каждый день через три месяца дадут заметный прогресс в понимании речи и письме."
        ),
    },
]


class Command(BaseCommand):
    help = "Tillar bo'yicha rasmli maqolalar va ma'ruzalarni bazaga yuklaydi."

    def handle(self, *args, **options):
        count = 0
        for item in SEED_ARTICLES:
            Article.objects.update_or_create(
                slug=item['slug'],
                defaults={
                    'title': item['title'],
                    'subtitle': item['subtitle'],
                    'language': item['language'],
                    'topic': item['topic'],
                    'kind': item['kind'],
                    'level_code': item['level_code'],
                    'reading_minutes': item['reading_minutes'],
                    'coin_price': item['coin_price'],
                    'cover_image_url': item['cover_image_url'],
                    'vocab_json': item['vocab_json'],
                    'body': item['body'],
                    'is_active': True,
                },
            )
            count += 1
        self.stdout.write(self.style.SUCCESS(f'{count} ta rasmli maqola va ma’ruza bazaga yuklandi!'))
