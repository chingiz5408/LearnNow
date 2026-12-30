from django.core.management.base import BaseCommand

from exams.models import Exam, ExamSection, Question


IELTS_LISTENING_SCRIPT = (
    'Welcome to the City University Library orientation. The main reading hall on the second floor '
    'is open from eight in the morning until ten at night on weekdays, and until six on weekends. '
    'Students may borrow up to twelve books at a time for a period of three weeks. To reserve a '
    'private study room, you must book online at least twenty-four hours in advance using your '
    'student ID card. Please remember that silent zones are strictly enforced on the third floor, '
    'where phone calls and group discussions are not permitted.'
)

IELTS_LISTENING_QS = [
    {
        'prompt': 'What time does the main reading hall close on weekdays?',
        'options': ['6:00 PM', '8:00 PM', '10:00 PM', 'Midnight'],
        'correct_index': 2,
        'explain': 'Audio: "open from eight in the morning until ten at night on weekdays."',
    },
    {
        'prompt': 'How many books can a student borrow at one time?',
        'options': ['Up to 6 books', 'Up to 10 books', 'Up to 12 books', 'Up to 20 books'],
        'correct_index': 2,
        'explain': 'Audio: "Students may borrow up to twelve books at a time."',
    },
    {
        'prompt': 'How far in advance must you book a private study room?',
        'options': ['12 hours', '24 hours', '48 hours', '1 week'],
        'correct_index': 1,
        'explain': 'Audio: "book online at least twenty-four hours in advance."',
    },
    {
        'prompt': 'Which floor is designated as a strict silent zone?',
        'options': ['First floor', 'Second floor', 'Third floor', 'Fourth floor'],
        'correct_index': 2,
        'explain': 'Audio: "silent zones are strictly enforced on the third floor."',
    },
]

IELTS_READING_PASSAGE = {
    'title': 'The Rise of Urban Vertical Farming',
    'paragraphs': [
        'As the global urban population continues to expand rapidly, traditional agriculture faces mounting pressure from climate change, water scarcity, and shrinking arable land. In response, vertical farming—the practice of growing crops in vertically stacked layers inside controlled indoor environments—has emerged as a promising supplement to conventional food production.',
        'Unlike open-field farms, vertical farms rely on hydroponic or aeroponic systems that deliver nutrient-rich mist directly to plant roots. According to recent agricultural engineering studies, these closed-loop systems can reduce water consumption by up to 95 percent compared to traditional irrigation while eliminating the need for chemical pesticides.',
        'Moreover, because vertical farms can be built inside repurposed warehouses or high-rise buildings within city centers, fresh produce travels only a few kilometers from harvest to supermarket shelves. This dramatic reduction in "food miles" lowers transport emissions and preserves nutritional quality.',
        'However, critics point out that vertical farming is not yet a universal solution. Artificial LED lighting and climate control systems require substantial electricity, making operational costs high. Consequently, most commercial vertical farms currently focus on fast-growing leafy greens and herbs rather than staple calorie crops such as wheat, rice, or corn.',
    ],
}

IELTS_READING_QS = [
    {
        'prompt': 'Vertical farming uses up to 95% less water than traditional irrigation. (TRUE / FALSE / NOT GIVEN)',
        'options': ['TRUE', 'FALSE', 'NOT GIVEN'],
        'correct_index': 0,
        'explain': '2-xatboshida aniq aytilgan: "reduce water consumption by up to 95 percent compared to traditional irrigation."',
    },
    {
        'prompt': 'Vertical farms still require small amounts of chemical pesticides to protect crops. (TRUE / FALSE / NOT GIVEN)',
        'options': ['TRUE', 'FALSE', 'NOT GIVEN'],
        'correct_index': 1,
        'explain': '2-xatboshida buning aksi aytilgan: "eliminating the need for chemical pesticides."',
    },
    {
        'prompt': 'What is the main challenge mentioned by critics of vertical farming?',
        'options': [
            'Lack of urban warehouse space',
            'High electricity and operational costs',
            'Poor nutritional quality of vegetables',
            'Shortage of skilled farmers',
        ],
        'correct_index': 1,
        'explain': '4-xatboshi: "Artificial LED lighting and climate control systems require substantial electricity, making operational costs high."',
    },
    {
        'prompt': 'Which crops are most commercial vertical farms currently focused on?',
        'options': [
            'Wheat and corn',
            'Rice and potatoes',
            'Leafy greens and herbs',
            'Tropical fruits',
        ],
        'correct_index': 2,
        'explain': '4-xatboshi: "currently focus on fast-growing leafy greens and herbs rather than staple calorie crops."',
    },
]

CEFR_QUESTIONS = [
    {
        'prompt': 'She ___ to work by bus every morning.',
        'options': ['go', 'goes', 'going', 'is go'],
        'correct_index': 1,
        'explain': 'Present Simple 3-shaxs birlikda fe’lga -es qo‘shiladi: "She goes".',
    },
    {
        'prompt': 'We ___ dinner when the phone suddenly rang.',
        'options': ['have', 'had', 'were having', 'are having'],
        'correct_index': 2,
        'explain': 'O‘tgan zamonda davom etayotgan ish-harakat (Past Continuous): "were having".',
    },
    {
        'prompt': 'Could you please ___ me a favour and check this email?',
        'options': ['make', 'do', 'give', 'take'],
        'correct_index': 1,
        'explain': 'To‘g‘ri ibora (collocation): "do someone a favour".',
    },
    {
        'prompt': 'I have lived in Tashkent ___ five years.',
        'options': ['since', 'during', 'for', 'from'],
        'correct_index': 2,
        'explain': 'Vaqt davomiyligi (five years) bilan "for" ishlatiladi.',
    },
    {
        'prompt': 'If I ___ more free time, I would learn German.',
        'options': ['have', 'had', 'will have', 'would have'],
        'correct_index': 1,
        'explain': 'Second Conditional: If + Past Simple ("had"), would + V1.',
    },
    {
        'prompt': 'The manager decided to ___ the meeting until next Tuesday due to the storm.',
        'options': ['put off', 'put out', 'take over', 'bring up'],
        'correct_index': 0,
        'explain': '"Put off" = kechiktirmoq (postpone).',
    },
    {
        'prompt': 'By the time we arrived at the station, the train ___.',
        'options': ['already left', 'has already left', 'had already left', 'was leaving'],
        'correct_index': 2,
        'explain': 'Past Perfect: "had already left".',
    },
    {
        'prompt': '"Despite the initial setbacks, the team delivered the project ahead of schedule." What does this mean?',
        'options': [
            'The project was cancelled early.',
            'They finished earlier than planned even though they had early problems.',
            'They had no problems at all.',
            'The deadline was extended.',
        ],
        'correct_index': 1,
        'explain': '"Despite initial setbacks" = boshlang‘ich qiyinchiliklarga qaramay; "ahead of schedule" = rejadan oldin.',
    },
    {
        'prompt': 'Not only ___ the exam, but she also achieved the highest score in the group.',
        'options': ['she passed', 'did she pass', 'she did pass', 'passed she'],
        'correct_index': 1,
        'explain': '"Not only" bilan boshlanganda inversiya qo‘llaniladi: "Not only did she pass...".',
    },
    {
        'prompt': 'The professor gave a very ___ explanation that made the complex theory easy to grasp.',
        'options': ['ambiguous', 'lucid', 'tedious', 'redundant'],
        'correct_index': 1,
        'explain': '"Lucid" = ravshan, aniq va tushunarli.',
    },
]

GOETHE_QS = [
    {
        'prompt': 'Ich ___ aus Usbekistan und wohne in Taschkent.',
        'options': ['bin', 'komme', 'heiße', 'habe'],
        'correct_index': 1,
        'explain': '"aus + mamlakat" bilan "kommen" fe’li ishlatiladi.',
    },
    {
        'prompt': 'Gestern ___ wir einen interessanten Film im Kino gesehen.',
        'options': ['sind', 'haben', 'waren', 'hatten'],
        'correct_index': 1,
        'explain': '"sehen" fe’li Perfekt zamonida "haben" bilan yasaladi.',
    },
    {
        'prompt': 'Kannst du mir bitte ___ , wo der Hauptbahnhof ist?',
        'options': ['sprechen', 'sagen', 'reden', 'fragen'],
        'correct_index': 1,
        'explain': 'Biror ma’lumotni aytib berish uchun "sagen" ishlatiladi.',
    },
    {
        'prompt': 'Ich lerne Deutsch, ___ ich in Deutschland eine Ausbildung machen möchte.',
        'options': ['weil', 'aber', 'oder', 'denn'],
        'correct_index': 0,
        'explain': 'Fe’l gap oxirida turgani uchun "weil" ishlatiladi.',
    },
    {
        'prompt': '"Trotz des schlechten Wetters fand das Konzert im Freien statt." Bu gap nimani anglatadi?',
        'options': [
            'Konsert yomon ob-havo sabab bekor qilindi.',
            'Yomon ob-havoga qaramay, konsert ochiq havoda bo‘lib o‘tdi.',
            'Konsert yopiq zalga ko‘chirildi.',
            'Ob-havo juda yaxshi edi.',
        ],
        'correct_index': 1,
        'explain': '"Trotz des schlechten Wetters" = yomon ob-havoga qaramay; "im Freien" = ochiq havoda.',
    },
    {
        'prompt': 'Er hat sich erfolgreich um die Stelle ___.',
        'options': ['beworben', 'entschieden', 'erinnert', 'gekümmert'],
        'correct_index': 0,
        'explain': '"sich um eine Stelle bewerben" = ish o‘rniga hujjat topshirmoq.',
    },
]

TOPIK_QS = [
    {
        'prompt': '"도서관 (doseogwan)" so‘zining ma’nosi nima?',
        'options': ['Maktab', 'Kutubxona', 'Shifoxona', 'Restoran'],
        'correct_index': 1,
        'explain': '도서관 = kutubxona.',
    },
    {
        'prompt': '저는 매일 아침 커피___ 마셔요. (Men har tong qahva ichaman)',
        'options': ['은', '이', '를', '에서'],
        'correct_index': 2,
        'explain': 'To‘ldiruvchi va unli bilan tugagan so‘z uchun "를" qo‘yiladi.',
    },
    {
        'prompt': '비가 오기 ___ 우산을 가지고 가세요. (Yomg‘ir yog‘ayotgani uchun soyabon olib keting)',
        'options': ['때문에', '동안에', '전에', '후에'],
        'correct_index': 0,
        'explain': '"-기 때문에" = ... sababli / ... uchun.',
    },
    {
        'prompt': '"약속을 지키다" iborasi nimani bildiradi?',
        'options': ['Va’dani buzmoq', 'Va’daga vafo qilmoq', 'Kechikmoq', 'Uchrashuvni bekor qilmoq'],
        'correct_index': 1,
        'explain': '약속 (va’da) + 지키다 (bajarmoq) = va’daga vafo qilmoq.',
    },
    {
        'prompt': '"한국어를 열심히 공부하면 TOPIK 시험에 합격할 수 있습니다." Tarjimasi qaysi?',
        'options': [
            'Koreys tilini qunt bilan o‘rgansangiz, TOPIK imtihonidan o‘ta olasiz.',
            'TOPIK imtihoni juda qiyin.',
            'Men koreys tilini kecha boshladim.',
            'Imtihon keyingi oy bo‘ladi.',
        ],
        'correct_index': 0,
        'explain': '"열심히 공부하면" (qunt bilan o‘rgansangiz) + "합격할 수 있습니다" (o‘ta olasiz).',
    },
    {
        'prompt': '시간이 ___ 불구하고 끝까지 도와주셔서 감사합니다.',
        'options': ['없는데도', '없어서', '없으면', '없기'],
        'correct_index': 0,
        'explain': '"-는데도 불구하고" = ...ga qaramasdan.',
    },
]

HSK_QS = [
    {
        'prompt': '"谢谢 (xièxie)" nimani anglatadi?',
        'options': ['Salom', 'Rahmat', 'Kechirasiz', 'Xayr'],
        'correct_index': 1,
        'explain': '谢谢 (xièxie) = Rahmat.',
    },
    {
        'prompt': '我 ___ 学生。(Wǒ ___ xuésheng. — Men talabaman)',
        'options': ['有 (yǒu)', '在 (zài)', '是 (shì)', '去 (qù)'],
        'correct_index': 2,
        'explain': '是 (shì) = bo‘lmoq.',
    },
    {
        'prompt': '昨天我买 ___ 一本书。(Kecha men bitta kitob sotib oldim)',
        'options': ['了 (le)', '着 (zhe)', '的 (de)', '吗 (ma)'],
        'correct_index': 0,
        'explain': 'Tugallangan o‘tgan harakat uchun "了 (le)" ishlatiladi.',
    },
    {
        'prompt': '"决定 (juédìng)" so‘zining tarjimasi qaysi?',
        'options': ['Qaror qilmoq', 'Tayyorlanmoq', 'Tushunmoq', 'Unutmoq'],
        'correct_index': 0,
        'explain': '决定 (juédìng) = qaror / qaror qilmoq.',
    },
    {
        'prompt': '"虽然汉语有点儿难，但是非常有意思。" Gapning ma’nosi nima?',
        'options': [
            'Xitoy tili juda oson va qiziqarli.',
            'Garchi xitoy tili biroz qiyin bo‘lsa-da, lekin juda qiziqarli.',
            'Men xitoy tilini o‘rganishni xohlamayman.',
            'Xitoy tili umuman qiyin emas.',
        ],
        'correct_index': 1,
        'explain': '虽然...但是... = garchi ... bo‘lsa-da, lekin ...; 有意思 = qiziqarli.',
    },
    {
        'prompt': '___ 努力学习，才能取得好成绩。(Faqat tirishib o‘qisangizgina yaxshi natija olasiz)',
        'options': ['只有 (zhǐyǒu)', '因为 (yīnwèi)', '如果 (rúguǒ)', '虽然 (suīrán)'],
        'correct_index': 0,
        'explain': '"只有...才..." = faqat ...dagina.',
    },
]

TORFL_QS = [
    {
        'prompt': 'Вчера я ходил ___ университет.',
        'options': ['в', 'на', 'из', 'от'],
        'correct_index': 0,
        'explain': 'Yo‘nalish: "ходить в университет".',
    },
    {
        'prompt': 'У меня нет ___ на эту книгу.',
        'options': ['время', 'времени', 'временем', 'временах'],
        'correct_index': 1,
        'explain': '"Нет" dan keyin qaratqich kelishigi: "нет времени".',
    },
    {
        'prompt': 'Мы договорились ___ у входа в театр в 18:00.',
        'options': ['встретиться', 'познакомиться', 'увидеть', 'смотреть'],
        'correct_index': 0,
        'explain': '"договориться встретиться" = uchrashishga kelishmoq.',
    },
    {
        'prompt': 'Если бы у меня ___ больше времени, я бы выучил ещё один язык.',
        'options': ['есть', 'будет', 'было', 'быть'],
        'correct_index': 2,
        'explain': 'Shart mayli: "Если бы у меня было...".',
    },
    {
        'prompt': '"Несмотря на плотный график, он регулярно занимается спортом." Ma’nosi qaysi?',
        'options': [
            'Tig‘iz jadval tufayli u sport bilan shug‘ullanmaydi.',
            'Tig‘iz jadvalga qaramay, u muntazam sport bilan shug‘ullanadi.',
            'Uning bo‘sh vaqti juda ko‘p.',
            'U faqat dam olish kunlari ishlaydi.',
        ],
        'correct_index': 1,
        'explain': '"Несмотря на плотный график" = tig‘iz jadvalga qaramay.',
    },
    {
        'prompt': 'Этот проект имеет ___ значение для развития компании.',
        'options': ['решающее', 'решённое', 'решительное', 'решаемое'],
        'correct_index': 0,
        'explain': '"иметь решающее значение" = hal qiluvchi ahamiyatga ega.',
    },
]


def _seed_mcq_questions(section, items, points=1):
    for idx, item in enumerate(items, start=1):
        Question.objects.update_or_create(
            section=section,
            order_no=idx,
            defaults={
                'q_type': Question.QuestionType.MCQ,
                'prompt': item['prompt'],
                'payload_json': {
                    'options': item['options'],
                    'correct_index': item['correct_index'],
                    'explain': item.get('explain', ''),
                },
                'points': points,
            },
        )


class Command(BaseCommand):
    help = "EduSphere katalogidagi barcha IELTS, CEFR, Goethe, TOPIK, HSK va TORFL imtihonlarini bazaga qo'shadi."

    def handle(self, *args, **options):
        created_or_updated = []

        # 1. IELTS Academic Full Mock
        ielts_full, _ = Exam.objects.update_or_create(
            id='ielts-full',
            defaults={
                'slug': 'ielts-full',
                'title': 'IELTS Academic Full Mock',
                'exam_family': Exam.ExamFamily.IELTS,
                'exam_type': Exam.ExamType.MOCK,
                'level_code': 'Band 4.0 – 9.0',
                'language': 'english',
                'description': '4 ta asosiy ko‘nikma (Listening, Reading, Writing Task 2, Speaking Part 2) bo‘yicha to‘liq sinov imtihoni va Overall Band baho.',
                'duration_minutes': 20,
                'is_active': True,
                'sort_order': 1,
                'meta_json': {'badge': 'Band 4.0 – 9.0', 'theme': 'blue'},
            },
        )
        sec_l, _ = ExamSection.objects.update_or_create(
            exam=ielts_full,
            order_no=1,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Listening — City University Library',
                'duration_minutes': 5,
                'instructions': 'Audioni tinglang va quyidagi 4 ta savolga javob bering.',
                'config_json': {'audio_script': IELTS_LISTENING_SCRIPT, 'tts_lang': 'en-US'},
            },
        )
        _seed_mcq_questions(sec_l, IELTS_LISTENING_QS, points=2.5)

        sec_r, _ = ExamSection.objects.update_or_create(
            exam=ielts_full,
            order_no=2,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Reading — The Rise of Urban Vertical Farming',
                'duration_minutes': 5,
                'instructions': 'Matnni diqqat bilan o‘qing va savollarga javob bering.',
                'config_json': {'passage': IELTS_READING_PASSAGE},
            },
        )
        _seed_mcq_questions(sec_r, IELTS_READING_QS, points=2.5)

        sec_w, _ = ExamSection.objects.update_or_create(
            exam=ielts_full,
            order_no=3,
            defaults={
                'skill': ExamSection.Skill.WRITING,
                'title': 'Writing Task 2 (Academic)',
                'duration_minutes': 6,
                'instructions': 'Kamida 150–250 ta so‘z yozishga harakat qiling. Introduction, Body paragraphs va Conclusion tuzilmasiga amal qiling.',
                'config_json': {'min_words': 150},
            },
        )
        Question.objects.update_or_create(
            section=sec_w,
            order_no=1,
            defaults={
                'q_type': Question.QuestionType.WRITING,
                'prompt': 'Some people believe that learning a foreign language online with a live teacher is more effective than attending a traditional classroom. To what extent do you agree or disagree?',
                'payload_json': {'min_words': 150},
                'points': 10,
            },
        )

        sec_s, _ = ExamSection.objects.update_or_create(
            exam=ielts_full,
            order_no=4,
            defaults={
                'skill': ExamSection.Skill.SPEAKING,
                'title': 'Speaking Part 2 (Cue Card)',
                'duration_minutes': 4,
                'instructions': 'Quyidagi mavzu bo‘yicha 1–2 daqiqa gapirib ovozingizni yozib oling yoki audio fayl yuklang.',
                'config_json': {
                    'bullets': [
                        'What the language or skill is',
                        'Why you want to learn it',
                        'How you plan to practice it regularly',
                        'And explain how mastering it will help your future career',
                    ]
                },
            },
        )
        Question.objects.update_or_create(
            section=sec_s,
            order_no=1,
            defaults={
                'q_type': Question.QuestionType.SPEAKING_PROMPT,
                'prompt': 'Describe a foreign language or skill you would like to master. Explain what it is, why you want to learn it, how you plan to practice it, and how it will help your future career.',
                'payload_json': {},
                'points': 10,
            },
        )
        created_or_updated.append(ielts_full.title)

        # 2. IELTS Listening & Reading Mini-Mock
        ielts_mini, _ = Exam.objects.update_or_create(
            id='ielts-mini',
            defaults={
                'slug': 'ielts-mini',
                'title': 'IELTS Listening & Reading Mini-Mock',
                'exam_family': Exam.ExamFamily.IELTS,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'Tezkor mashq',
                'language': 'english',
                'description': 'Qisqa vaqtda Listening va Reading bo‘yicha Band ko‘rsatkichingizni tekshirish uchun tezkor amaliy test.',
                'duration_minutes': 10,
                'is_active': True,
                'sort_order': 3,
                'meta_json': {'badge': 'Tezkor mashq', 'theme': 'dark'},
            },
        )
        mini_l, _ = ExamSection.objects.update_or_create(
            exam=ielts_mini,
            order_no=1,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Listening — City University Library',
                'duration_minutes': 5,
                'instructions': 'Audioni tinglang va savollarga javob bering.',
                'config_json': {'audio_script': IELTS_LISTENING_SCRIPT, 'tts_lang': 'en-US'},
            },
        )
        _seed_mcq_questions(mini_l, IELTS_LISTENING_QS, points=1)

        mini_r, _ = ExamSection.objects.update_or_create(
            exam=ielts_mini,
            order_no=2,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Reading — Urban Vertical Farming',
                'duration_minutes': 5,
                'instructions': 'Matn asosida savollarga javob bering.',
                'config_json': {'passage': IELTS_READING_PASSAGE},
            },
        )
        _seed_mcq_questions(mini_r, IELTS_READING_QS, points=1)
        created_or_updated.append(ielts_mini.title)

        # 4. Goethe-Zertifikat Mock (Nemis tili)
        goethe, _ = Exam.objects.update_or_create(
            id='goethe-de',
            defaults={
                'slug': 'goethe-de',
                'title': 'Goethe-Zertifikat Mock (A1 – B2)',
                'exam_family': Exam.ExamFamily.GOETHE,
                'exam_type': Exam.ExamType.QUIZ,
                'level_code': 'A1 – B2',
                'language': 'german',
                'description': 'Germaniyada o‘qish va Ausbildung uchun Goethe-Zertifikat imtihoniga tayyorlik darajangizni (A1–B2) tekshiring.',
                'duration_minutes': 10,
                'is_active': True,
                'sort_order': 4,
                'meta_json': {'badge': 'Nemis tili • Goethe', 'theme': 'coral'},
            },
        )
        goethe_sec, _ = ExamSection.objects.update_or_create(
            exam=goethe,
            order_no=1,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Grammatik, Wortschatz & Lesen',
                'duration_minutes': 10,
                'instructions': 'To‘g‘ri variantni tanlang.',
            },
        )
        _seed_mcq_questions(goethe_sec, GOETHE_QS, points=1)
        created_or_updated.append(goethe.title)

        # 5. TOPIK I / II Mock (Koreys tili)
        topik, _ = Exam.objects.update_or_create(
            id='topik-kr',
            defaults={
                'slug': 'topik-kr',
                'title': 'TOPIK I / II Mock (1–4 daraja)',
                'exam_family': Exam.ExamFamily.TOPIK,
                'exam_type': Exam.ExamType.QUIZ,
                'level_code': 'TOPIK 1–4',
                'language': 'korean',
                'description': 'Koreya universitetlari va grantlari uchun TOPIK lug‘at, grammatika hamda o‘qib tushunish sinov testi.',
                'duration_minutes': 10,
                'is_active': True,
                'sort_order': 5,
                'meta_json': {'badge': 'Koreys tili • TOPIK', 'theme': 'blue'},
            },
        )
        topik_sec, _ = ExamSection.objects.update_or_create(
            exam=topik,
            order_no=1,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'TOPIK Lug‘at, Grammatika va O‘qish',
                'duration_minutes': 10,
                'instructions': 'Har bir savol uchun to‘g‘ri javobni belgilang.',
            },
        )
        _seed_mcq_questions(topik_sec, TOPIK_QS, points=1)
        created_or_updated.append(topik.title)

        # 6. HSK Sinov Imtihoni (Xitoy tili)
        hsk, _ = Exam.objects.update_or_create(
            id='hsk-zh',
            defaults={
                'slug': 'hsk-zh',
                'title': 'HSK Sinov Imtihoni (HSK 1 – 4)',
                'exam_family': Exam.ExamFamily.HSK,
                'exam_type': Exam.ExamType.QUIZ,
                'level_code': 'HSK 1–4',
                'language': 'chinese',
                'description': 'Xitoy tili (Hanzi & Pinyin) bo‘yicha xalqaro HSK darajangizni aniqlash uchun interaktiv baholash testi.',
                'duration_minutes': 10,
                'is_active': True,
                'sort_order': 6,
                'meta_json': {'badge': 'Xitoy tili • HSK', 'theme': 'dark'},
            },
        )
        hsk_sec, _ = ExamSection.objects.update_or_create(
            exam=hsk,
            order_no=1,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'HSK Hanzi, Pinyin & Grammar',
                'duration_minutes': 10,
                'instructions': 'To‘g‘ri javobni tanlang.',
            },
        )
        _seed_mcq_questions(hsk_sec, HSK_QS, points=1)
        created_or_updated.append(hsk.title)

        # 7. TORFL / TRKI Daraja Testi (Rus tili)
        torfl, _ = Exam.objects.update_or_create(
            id='torfl-ru',
            defaults={
                'slug': 'torfl-ru',
                'title': 'TORFL / TRKI Daraja Testi (A1 – B2)',
                'exam_family': Exam.ExamFamily.TORFL,
                'exam_type': Exam.ExamType.QUIZ,
                'level_code': 'A1 – B2',
                'language': 'russian',
                'description': 'Rus tili grammatikasi, kelishiklar va erkin muloqot darajangizni xalqaro TRKI standarti bo‘yicha tekshiring.',
                'duration_minutes': 10,
                'is_active': True,
                'sort_order': 7,
                'meta_json': {'badge': 'Rus tili • TRKI', 'theme': 'blue'},
            },
        )
        torfl_sec, _ = ExamSection.objects.update_or_create(
            exam=torfl,
            order_no=1,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Грамматика, Лексика и Чтение',
                'duration_minutes': 10,
                'instructions': 'To‘g‘ri variantni tanlang.',
            },
        )
        _seed_mcq_questions(torfl_sec, TORFL_QS, points=1)
        created_or_updated.append(torfl.title)

        # Mavjud ielts-demo bo'lsa oxiriga qo'yamiz
        Exam.objects.filter(id='ielts-demo').update(sort_order=99)

        self.stdout.write(
            self.style.SUCCESS(
                f"Muvaffaqiyatli yuklandi ({len(created_or_updated)} ta imtihon): " + ', '.join(created_or_updated)
            )
        )
