/* ==========================================================================
   EduSphere — IELTS & CEFR IMTIHON VA BILIM BAHOLASH MARKAZI (EXAMS.JS)
   - Kurs sotib olmasdan ham mustaqil IELTS Academic Mock va CEFR (A1-C1)
     testlarini topshirish, o'z darajasini va skill o'sishini kuzatish
   - Haqiqiy Split-Screen Reading, Web Speech API Listening, Live Word Counter
     Writing Task 2 va 2:00 taymerli Speaking Part 2 muhiti
   - Natija asosida zaif skill'ga mos EduSphere kursini tavsiya qilish
   ========================================================================== */

(function (App) {
  let screenMode = 'hub'; // 'hub' | 'library' | 'taking' | 'result'
  let activeExamId = null;
  let activeSection = 'listening'; // 'listening' | 'reading' | 'writing' | 'speaking' (IELTS uchun)
  let examLangFilter = 'Barchasi';
  let librarySkillTab = 'speaking'; // 'speaking' | 'listening' | 'reading' | 'writing' | 'full'
  let librarySearch = '';
  let libraryStatusFilter = 'all'; // 'all' | 'done' | 'open' | 'locked'
  let activePracticeTitle = '';
  let currentResult = null;

  // Imtihon jarayoni holati
  let userAnswers = {}; // { qId: optionIndex }
  let writingText = '';
  let speakingRecordedSec = 0;
  let examTimerLeftSec = 0;
  let examTimerId = null;

  // Listening TTS holati
  let isListeningPlaying = false;
  let showTranscript = false;

  // Speaking yozib olish holati
  let isSpkRecording = false;
  let spkRecSec = 0;
  let spkRecTimerId = null;
  let spkMediaRecorder = null;
  let spkMediaStream = null;
  let spkFallback = false;

  /* ========================================================================
     IMTIHON SAVOLLARI BAZASI (IELTS ACADEMIC & CEFR A1-C1)
     ======================================================================== */
  const IELTS_LISTENING_SCRIPT =
    'Welcome to the City University Library orientation. The main reading hall on the second floor is open from eight in the morning until ten at night on weekdays, and until six on weekends. Students may borrow up to twelve books at a time for a period of three weeks. To reserve a private study room, you must book online at least twenty-four hours in advance using your student ID card. Please remember that silent zones are strictly enforced on the third floor, where phone calls and group discussions are not permitted.';

  const IELTS_LISTENING_QS = [
    {
      id: 'il-1',
      prompt: '1. What time does the main reading hall close on weekdays?',
      options: ['6:00 PM', '8:00 PM', '10:00 PM', 'Midnight'],
      correct: 2,
      explain: 'Audio: "open from eight in the morning until ten at night on weekdays."'
    },
    {
      id: 'il-2',
      prompt: '2. How many books can a student borrow at one time?',
      options: ['Up to 6 books', 'Up to 10 books', 'Up to 12 books', 'Up to 20 books'],
      correct: 2,
      explain: 'Audio: "Students may borrow up to twelve books at a time."'
    },
    {
      id: 'il-3',
      prompt: '3. How far in advance must you book a private study room?',
      options: ['12 hours', '24 hours', '48 hours', '1 week'],
      correct: 1,
      explain: 'Audio: "book online at least twenty-four hours in advance."'
    },
    {
      id: 'il-4',
      prompt: '4. Which floor is designated as a strict silent zone?',
      options: ['First floor', 'Second floor', 'Third floor', 'Fourth floor'],
      correct: 2,
      explain: 'Audio: "silent zones are strictly enforced on the third floor."'
    }
  ];

  const IELTS_READING_PASSAGE = {
    title: 'The Rise of Urban Vertical Farming',
    paragraphs: [
      'As the global urban population continues to expand rapidly, traditional agriculture faces mounting pressure from climate change, water scarcity, and shrinking arable land. In response, vertical farming—the practice of growing crops in vertically stacked layers inside controlled indoor environments—has emerged as a promising supplement to conventional food production.',
      'Unlike open-field farms, vertical farms rely on hydroponic or aeroponic systems that deliver nutrient-rich mist directly to plant roots. According to recent agricultural engineering studies, these closed-loop systems can reduce water consumption by up to 95 percent compared to traditional irrigation while eliminating the need for chemical pesticides.',
      'Moreover, because vertical farms can be built inside repurposed warehouses or high-rise buildings within city centers, fresh produce travels only a few kilometers from harvest to supermarket shelves. This dramatic reduction in "food miles" lowers transport emissions and preserves nutritional quality.',
      'However, critics point out that vertical farming is not yet a universal solution. Artificial LED lighting and climate control systems require substantial electricity, making operational costs high. Consequently, most commercial vertical farms currently focus on fast-growing leafy greens and herbs rather than staple calorie crops such as wheat, rice, or corn.'
    ]
  };

  const IELTS_READING_QS = [
    {
      id: 'ir-1',
      prompt: '1. Vertical farming uses up to 95% less water than traditional irrigation. (TRUE / FALSE / NOT GIVEN)',
      options: ['TRUE', 'FALSE', 'NOT GIVEN'],
      correct: 0,
      explain: '2-xatboshida aniq aytilgan: "reduce water consumption by up to 95 percent compared to traditional irrigation."'
    },
    {
      id: 'ir-2',
      prompt: '2. Vertical farms still require small amounts of chemical pesticides to protect crops. (TRUE / FALSE / NOT GIVEN)',
      options: ['TRUE', 'FALSE', 'NOT GIVEN'],
      correct: 1,
      explain: '2-xatboshida buning aksi aytilgan: "eliminating the need for chemical pesticides."'
    },
    {
      id: 'ir-3',
      prompt: '3. What is the main challenge mentioned by critics of vertical farming?',
      options: [
        'Lack of urban warehouse space',
        'High electricity and operational costs',
        'Poor nutritional quality of vegetables',
        'Shortage of skilled farmers'
      ],
      correct: 1,
      explain: '4-xatboshi: "Artificial LED lighting and climate control systems require substantial electricity, making operational costs high."'
    },
    {
      id: 'ir-4',
      prompt: '4. Which crops are most commercial vertical farms currently focused on?',
      options: [
        'Wheat and corn',
        'Rice and potatoes',
        'Leafy greens and herbs',
        'Tropical fruits'
      ],
      correct: 2,
      explain: '4-xatboshi: "currently focus on fast-growing leafy greens and herbs rather than staple calorie crops."'
    }
  ];

  const IELTS_WRITING_TASK = {
    title: 'IELTS Writing Task 2 (Academic)',
    prompt:
      'Some people believe that learning a foreign language online with a live teacher is more effective than attending a traditional classroom. To what extent do you agree or disagree?',
    hint: 'Kamida 150–250 ta so‘z yozishga harakat qiling. Kirish (Introduction), 2 ta asosiy argument (Body paragraphs) va Xulosa (Conclusion) tuzilmasiga amal qiling.'
  };

  const IELTS_SPEAKING_TASK = {
    title: 'IELTS Speaking Part 2 (Cue Card)',
    topic: 'Describe a foreign language or skill you would like to master.',
    bullets: [
      'What the language or skill is',
      'Why you want to learn it',
      'How you plan to practice it regularly',
      'And explain how mastering it will help your future career'
    ]
  };

  const CEFR_QUESTIONS = [
    {
      id: 'c-1',
      skill: 'grammar',
      level: 'A1',
      prompt: '1. She ___ to work by bus every morning.',
      options: ['go', 'goes', 'going', 'is go'],
      correct: 1,
      explain: 'Present Simple 3-shaxs birlikda fe’lga -es qo‘shiladi: "She goes".'
    },
    {
      id: 'c-2',
      skill: 'grammar',
      level: 'A2',
      prompt: '2. We ___ dinner when the phone suddenly rang.',
      options: ['have', 'had', 'were having', 'are having'],
      correct: 2,
      explain: 'O‘tgan zamonda davom etayotgan ish-harakat (Past Continuous): "were having".'
    },
    {
      id: 'c-3',
      skill: 'vocabulary',
      level: 'A2',
      prompt: '3. Could you please ___ me a favour and check this email?',
      options: ['make', 'do', 'give', 'take'],
      correct: 1,
      explain: 'To‘g‘ri ibora (collocation): "do someone a favour".'
    },
    {
      id: 'c-4',
      skill: 'grammar',
      level: 'B1',
      prompt: '4. I have lived in Tashkent ___ five years.',
      options: ['since', 'during', 'for', 'from'],
      correct: 2,
      explain: 'Vaqt davomiyligi (five years) bilan "for" ishlatiladi.'
    },
    {
      id: 'c-5',
      skill: 'grammar',
      level: 'B1',
      prompt: '5. If I ___ more free time, I would learn German.',
      options: ['have', 'had', 'will have', 'would have'],
      correct: 1,
      explain: 'Second Conditional (hozirgi xayoliy shart): If + Past Simple ("had"), would + V1.'
    },
    {
      id: 'c-6',
      skill: 'vocabulary',
      level: 'B2',
      prompt: '6. The manager decided to ___ the meeting until next Tuesday due to the storm.',
      options: ['put off', 'put out', 'take over', 'bring up'],
      correct: 0,
      explain: '"Put off" = kechiktirmoq (postpone).'
    },
    {
      id: 'c-7',
      skill: 'grammar',
      level: 'B2',
      prompt: '7. By the time we arrived at the station, the train ___.',
      options: ['already left', 'has already left', 'had already left', 'was leaving'],
      correct: 2,
      explain: 'O‘tgan zamondagi boshqa voqeadan oldin tugagan ish (Past Perfect): "had already left".'
    },
    {
      id: 'c-8',
      skill: 'reading',
      level: 'B2',
      prompt: '8. "Despite the initial setbacks, the team delivered the project ahead of schedule." What does this mean?',
      options: [
        'The project was cancelled early.',
        'They finished earlier than planned even though they had early problems.',
        'They had no problems at all.',
        'The deadline was extended.'
      ],
      correct: 1,
      explain: '"Despite initial setbacks" = boshlang‘ich qiyinchiliklarga qaramay; "ahead of schedule" = rejadan oldin.'
    },
    {
      id: 'c-9',
      skill: 'grammar',
      level: 'C1',
      prompt: '9. Not only ___ the exam, but she also achieved the highest score in the group.',
      options: ['she passed', 'did she pass', 'she did pass', 'passed she'],
      correct: 1,
      explain: 'Gap "Not only" bilan boshlanganda inversiya qo‘llaniladi: "Not only did she pass...".'
    },
    {
      id: 'c-10',
      skill: 'vocabulary',
      level: 'C1',
      prompt: '10. The professor gave a very ___ explanation that made the complex theory easy to grasp.',
      options: ['ambiguous', 'lucid', 'tedious', 'redundant'],
      correct: 1,
      explain: '"Lucid" = ravshan, aniq va tushunarli.'
    }
  ];

  // BOSHQA TILLAR UCHUN HAQIQIY IMTIHON SAVOLLARI (GOETHE, TOPIK, HSK, TORFL)
  const LANG_EXAM_QUESTIONS = {
    'goethe-de': [
      {
        id: 'de-1',
        skill: 'grammar',
        level: 'A1',
        prompt: '1. Ich ___ aus Usbekistan und wohne in Taschkent.',
        options: ['bin', 'komme', 'heiße', 'habe'],
        correct: 1,
        explain: '"aus + mamlakat" bilan "kommen" fe’li ishlatiladi: "Ich komme aus Usbekistan."'
      },
      {
        id: 'de-2',
        skill: 'grammar',
        level: 'A2',
        prompt: '2. Gestern ___ wir einen interessanten Film im Kino gesehen.',
        options: ['sind', 'haben', 'waren', 'hatten'],
        correct: 1,
        explain: '"sehen" fe’li Perfekt zamonida "haben" yordamchi fe’li bilan yasaladi.'
      },
      {
        id: 'de-3',
        skill: 'vocabulary',
        level: 'B1',
        prompt: '3. Kannst du mir bitte ___ , wo der Hauptbahnhof ist?',
        options: ['sprechen', 'sagen', 'reden', 'fragen'],
        correct: 1,
        explain: 'Biror ma’lumotni aytib berish uchun "sagen" ishlatiladi.'
      },
      {
        id: 'de-4',
        skill: 'grammar',
        level: 'B1',
        prompt: '4. Ich lerne Deutsch, ___ ich in Deutschland eine Ausbildung machen möchte.',
        options: ['weil', 'aber', 'oder', 'denn'],
        correct: 0,
        explain: 'Fe’l gap oxirida turgani uchun ergash gap bog‘lovchisi "weil" kerak.'
      },
      {
        id: 'de-5',
        skill: 'reading',
        level: 'B2',
        prompt: '5. "Trotz des schlechten Wetters fand das Konzert im Freien statt." Bu gap nimani anglatadi?',
        options: [
          'Konsert yomon ob-havo sabab bekor qilindi.',
          'Yomon ob-havoga qaramay, konsert ochiq havoda bo‘lib o‘tdi.',
          'Konsert yopiq zalga ko‘chirildi.',
          'Ob-havo juda yaxshi edi.'
        ],
        correct: 1,
        explain: '"Trotz des schlechten Wetters" = yomon ob-havoga qaramay; "im Freien" = ochiq havoda.'
      },
      {
        id: 'de-6',
        skill: 'vocabulary',
        level: 'B2',
        prompt: '6. Er hat sich erfolgreich um die Stelle ___.',
        options: ['beworben', 'entschieden', 'erinnert', 'gekümmert'],
        correct: 0,
        explain: '"sich um eine Stelle bewerben" = ish o‘rniga hujjat topshirmoq.'
      }
    ],
    'topik-kr': [
      {
        id: 'kr-1',
        skill: 'vocabulary',
        level: 'TOPIK 1',
        prompt: '1. "도서관 (doseogwan)" so‘zining ma’nosi nima?',
        options: ['Maktab', 'Kutubxona', 'Shifoxona', 'Restoran'],
        correct: 1,
        explain: '도서관 = kutubxona.'
      },
      {
        id: 'kr-2',
        skill: 'grammar',
        level: 'TOPIK 1',
        prompt: '2. 저는 매일 아침 커피___ 마셔요. (Men har tong qahva ichaman)',
        options: ['은', '이', '를', '에서'],
        correct: 2,
        explain: 'To‘ldiruvchi (qahvani) va unli bilan tugagan so‘z uchun "를" qo‘shimchasi qo‘yiladi.'
      },
      {
        id: 'kr-3',
        skill: 'grammar',
        level: 'TOPIK 2',
        prompt: '3. 비가 오기 ___ 우산을 가지고 가세요. (Yomg‘ir yog‘ayotgani uchun soyabon olib keting)',
        options: ['때문에', '동안에', '전에', '후에'],
        correct: 0,
        explain: '"-기 때문에" = ... sababli / ... uchun.'
      },
      {
        id: 'kr-4',
        skill: 'vocabulary',
        level: 'TOPIK 3',
        prompt: '4. "약속을 지키다" iborasi nimani bildiradi?',
        options: ['Va’dani buzmoq', 'Va’daga vafo qilmoq', 'Kechikmoq', 'Uchrashuvni bekor qilmoq'],
        correct: 1,
        explain: '약속 (va’da) + 지키다 (saqlamoq/bajarmoq) = va’daga vafo qilmoq.'
      },
      {
        id: 'kr-5',
        skill: 'reading',
        level: 'TOPIK 3',
        prompt: '5. "한국어를 열심히 공부하면 TOPIK 시험에 합격할 수 있습니다." Tarjimasi qaysi?',
        options: [
          'Koreys tilini qunt bilan o‘rgansangiz, TOPIK imtihonidan o‘ta olasiz.',
          'TOPIK imtihoni juda qiyin.',
          'Men koreys tilini kecha boshladim.',
          'Imtihon keyingi oy bo‘ladi.'
        ],
        correct: 0,
        explain: '"열심히 공부하면" (qunt bilan o‘rgansangiz) + "합격할 수 있습니다" (o‘ta olasiz).'
      },
      {
        id: 'kr-6',
        skill: 'grammar',
        level: 'TOPIK 4',
        prompt: '6. 시간이 ___ 불구하고 끝까지 도와주셔서 감사합니다.',
        options: ['없는데도', '없어서', '없으면', '없기'],
        correct: 0,
        explain: '"-는데도 불구하고" = ...ga qaramasdan (yuqori daraja grammatikasi).'
      }
    ],
    'hsk-zh': [
      {
        id: 'zh-1',
        skill: 'vocabulary',
        level: 'HSK 1',
        prompt: '1. "谢谢 (xièxie)" nimani anglatadi?',
        options: ['Salom', 'Rahmat', 'Kechirasiz', 'Xayr'],
        correct: 1,
        explain: '谢谢 (xièxie) = Rahmat.'
      },
      {
        id: 'zh-2',
        skill: 'grammar',
        level: 'HSK 1',
        prompt: '2. 我 ___ 学生。(Wǒ ___ xuésheng. — Men talabaman)',
        options: ['有 (yǒu)', '在 (zài)', '是 (shì)', '去 (qù)'],
        correct: 2,
        explain: '是 (shì) = bo‘lmoq ("Men talabaman").'
      },
      {
        id: 'zh-3',
        skill: 'grammar',
        level: 'HSK 2',
        prompt: '3. 昨天我买 ___ 一本书。(Kecha men bitta kitob sotib oldim)',
        options: ['了 (le)', '着 (zhe)', '的 (de)', '吗 (ma)'],
        correct: 0,
        explain: 'Tugallangan o‘tgan harakat uchun fe’ldan keyin "了 (le)" ishlatiladi.'
      },
      {
        id: 'zh-4',
        skill: 'vocabulary',
        level: 'HSK 3',
        prompt: '4. "决定 (juédìng)" so‘zining tarjimasi qaysi?',
        options: ['Qaror qilmoq', 'Tayyorlanmoq', 'Tushunmoq', 'Unutmoq'],
        correct: 0,
        explain: '决定 (juédìng) = qaror / qaror qilmoq.'
      },
      {
        id: 'zh-5',
        skill: 'reading',
        level: 'HSK 3',
        prompt: '5. "虽然汉语有点儿难，但是非常有意思。" Gapning ma’nosi nima?',
        options: [
          'Xitoy tili juda oson va qiziqarli.',
          'Garchi xitoy tili biroz qiyin bo‘lsa-da, lekin juda qiziqarli.',
          'Men xitoy tilini o‘rganishni xohlamayman.',
          'Xitoy tili umuman qiyin emas.'
        ],
        correct: 1,
        explain: '虽然...但是... = garchi ... bo‘lsa-da, lekin ...; 有意思 = qiziqarli.'
      },
      {
        id: 'zh-6',
        skill: 'grammar',
        level: 'HSK 4',
        prompt: '6. ___ 努力学习，才能取得好成绩。(Faqat tirishib o‘qisangizgina yaxshi natija olasiz)',
        options: ['只有 (zhǐyǒu)', '因为 (yīnwèi)', '如果 (rúguǒ)', '虽然 (suīrán)'],
        correct: 0,
        explain: '"只有...才..." (zhǐyǒu... cái...) = faqat ...dagina (HSK 4 konstruksiyasi).'
      }
    ],
    'torfl-ru': [
      {
        id: 'ru-1',
        skill: 'grammar',
        level: 'A1',
        prompt: '1. Вчера я ходил ___ университет.',
        options: ['в', 'на', 'из', 'от'],
        correct: 0,
        explain: 'Yo‘nalish (qayerga? — universitetga): "ходить в университет".'
      },
      {
        id: 'ru-2',
        skill: 'grammar',
        level: 'A2',
        prompt: '2. У меня нет ___ на эту книгу.',
        options: ['время', 'времени', 'временем', 'временах'],
        correct: 1,
        explain: '"Нет" dan keyin qaratqich kelishigi (Родительный падеж): "нет времени".'
      },
      {
        id: 'ru-3',
        skill: 'vocabulary',
        level: 'B1',
        prompt: '3. Мы договорились ___ у входа в театр в 18:00.',
        options: ['встретиться', 'познакомиться', 'увидеть', 'смотреть'],
        correct: 0,
        explain: 'Birgalikda uchrashishga kelishmoq: "договориться встретиться".'
      },
      {
        id: 'ru-4',
        skill: 'grammar',
        level: 'B1',
        prompt: '4. Если бы у меня ___ больше времени, я бы выучил ещё один язык.',
        options: ['есть', 'будет', 'было', 'быть'],
        correct: 2,
        explain: 'Shart mayli (Если бы + o‘tgan zamon): "Если бы у меня было...".'
      },
      {
        id: 'ru-5',
        skill: 'reading',
        level: 'B2',
        prompt: '5. "Несмотря на плотный график, он регулярно занимается спортом." Ma’nosi qaysi?',
        options: [
          'Tig‘iz jadval tufayli u sport bilan shug‘ullanmaydi.',
          'Tig‘iz jadvalga qaramay, u muntazam sport bilan shug‘ullanadi.',
          'Uning bo‘sh vaqti juda ko‘p.',
          'U faqat dam olish kunlari ishlaydi.'
        ],
        correct: 1,
        explain: '"Несмотря на плотный график" = tig‘iz jadvalga qaramay.'
      },
      {
        id: 'ru-6',
        skill: 'vocabulary',
        level: 'B2',
        prompt: '6. Этот проект имеет ___ значение для развития компании.',
        options: ['решающее', 'решённое', 'решительное', 'решаемое'],
        correct: 0,
        explain: 'Barqaror ibora: "иметь решающее значение" (hal qiluvchi ahamiyatga ega).'
      }
    ]
  };

  // DAVLAT BAYROQLARI (TOZA INLINE SVG — WINDOWS'DA HAM TINIQ CHIQADI)
  const FLAG_SVGS = {
    'Ingliz tili':
      '<svg width="26" height="18" viewBox="0 0 26 18" rx="3"><rect width="26" height="18" rx="3" fill="#012169"/><path d="M0 0L26 18M26 0L0 18" stroke="#FFF" stroke-width="3"/><path d="M0 0L26 18M26 0L0 18" stroke="#C8102E" stroke-width="1.4"/><path d="M13 0V18M0 9H26" stroke="#FFF" stroke-width="5"/><path d="M13 0V18M0 9H26" stroke="#C8102E" stroke-width="3"/></svg>',
    'Nemis tili':
      '<svg width="26" height="18" viewBox="0 0 26 18"><clipPath id="fg-de"><rect width="26" height="18" rx="3"/></clipPath><g clip-path="url(#fg-de)"><rect width="26" height="6" y="0" fill="#111111"/><rect width="26" height="6" y="6" fill="#DD0000"/><rect width="26" height="6" y="12" fill="#FFCE00"/></g></svg>',
    'Koreys tili':
      '<svg width="26" height="18" viewBox="0 0 26 18"><rect width="26" height="18" rx="3" fill="#FFFFFF"/><circle cx="13" cy="9" r="4.5" fill="#CD2E3A"/><path d="M8.5 9a4.5 4.5 0 0 0 9 0a2.25 2.25 0 0 1-4.5 0a2.25 2.25 0 0 0-4.5 0Z" fill="#0047A0"/><g stroke="#111" stroke-width="1.1"><line x1="4" y1="4.5" x2="6.5" y2="2.5"/><line x1="5" y1="5.8" x2="7.5" y2="3.8"/><line x1="19.5" y1="2.5" x2="22" y2="4.5"/><line x1="18.5" y1="3.8" x2="21" y2="5.8"/><line x1="4" y1="13.5" x2="6.5" y2="15.5"/><line x1="19.5" y1="15.5" x2="22" y2="13.5"/></g></svg>',
    'Xitoy tili':
      '<svg width="26" height="18" viewBox="0 0 26 18"><rect width="26" height="18" rx="3" fill="#DE2910"/><polygon points="5.5,2.6 6.3,5.1 8.9,5.1 6.8,6.6 7.6,9.1 5.5,7.6 3.4,9.1 4.2,6.6 2.1,5.1 4.7,5.1" fill="#FFDE00"/><circle cx="10.8" cy="3.2" r="0.8" fill="#FFDE00"/><circle cx="12.2" cy="5.0" r="0.8" fill="#FFDE00"/><circle cx="12.2" cy="7.2" r="0.8" fill="#FFDE00"/><circle cx="10.8" cy="9.0" r="0.8" fill="#FFDE00"/></svg>',
    'Rus tili':
      '<svg width="26" height="18" viewBox="0 0 26 18"><clipPath id="fg-ru"><rect width="26" height="18" rx="3"/></clipPath><g clip-path="url(#fg-ru)"><rect width="26" height="6" y="0" fill="#FFFFFF"/><rect width="26" height="6" y="6" fill="#0039A6"/><rect width="26" height="6" y="12" fill="#D52B1E"/></g></svg>'
  };

  const EXAM_BRANDS = {
    'ielts-full': 'IELTS',
    'cefr-level': 'CEFR',
    'ielts-mini': 'IELTS',
    'goethe-de': 'GOETHE',
    'topik-kr': 'TOPIK',
    'hsk-zh': 'HSK',
    'torfl-ru': 'TRKI'
  };

  const EXAM_CATALOG = [
    {
      id: 'ielts-full',
      type: 'ielts',
      language: 'Ingliz tili',
      title: 'IELTS Academic Full Mock',
      badge: 'Band 4.0 – 9.0',
      theme: 'blue',
      durationMin: 20,
      sections: ['listening', 'reading', 'writing', 'speaking'],
      desc: '4 ta asosiy ko‘nikma (Listening, Reading, Writing Task 2, Speaking Part 2) bo‘yicha to‘liq sinov imtihoni va Overall Band baho.'
    },
    {
      id: 'cefr-level',
      type: 'cefr',
      language: 'Ingliz tili',
      title: 'CEFR Daraja Testi (A1 – C1)',
      badge: '10 daqiqa • Bepul',
      theme: 'coral',
      durationMin: 10,
      sections: ['cefr'],
      desc: 'Grammatika, lug‘at va o‘qib tushunish bo‘yicha 10 ta bosqichma-bosqich savol orqali aniq CEFR darajangizni (A1–C1) bilib oling.'
    },
    {
      id: 'ielts-mini',
      type: 'ielts_mini',
      language: 'Ingliz tili',
      title: 'IELTS Listening & Reading Mini-Mock',
      badge: 'Tezkor mashq',
      theme: 'dark',
      durationMin: 10,
      sections: ['listening', 'reading'],
      desc: 'Qisqa vaqtda Listening va Reading bo‘yicha Band ko‘rsatkichingizni tekshirish uchun tezkor amaliy test.'
    },
    {
      id: 'goethe-de',
      type: 'lang_quiz',
      language: 'Nemis tili',
      scale: 'goethe',
      title: 'Goethe-Zertifikat Mock (A1 – B2)',
      badge: 'Nemis tili • Goethe',
      theme: 'coral',
      durationMin: 10,
      sections: ['lang_quiz'],
      desc: 'Germaniyada o‘qish va Ausbildung uchun Goethe-Zertifikat imtihoniga tayyorlik darajangizni (A1–B2) tekshiring.'
    },
    {
      id: 'topik-kr',
      type: 'lang_quiz',
      language: 'Koreys tili',
      scale: 'topik',
      title: 'TOPIK I / II Mock (1–4 daraja)',
      badge: 'Koreys tili • TOPIK',
      theme: 'blue',
      durationMin: 10,
      sections: ['lang_quiz'],
      desc: 'Koreya universitetlari va grantlari uchun TOPIK lug‘at, grammatika hamda o‘qib tushunish sinov testi.'
    },
    {
      id: 'hsk-zh',
      type: 'lang_quiz',
      language: 'Xitoy tili',
      scale: 'hsk',
      title: 'HSK Sinov Imtihoni (HSK 1 – 4)',
      badge: 'Xitoy tili • HSK',
      theme: 'dark',
      durationMin: 10,
      sections: ['lang_quiz'],
      desc: 'Xitoy tili (Hanzi & Pinyin) bo‘yicha xalqaro HSK darajangizni aniqlash uchun interaktiv baholash testi.'
    },
    {
      id: 'torfl-ru',
      type: 'lang_quiz',
      language: 'Rus tili',
      scale: 'torfl',
      title: 'TORFL / TRKI Daraja Testi (A1 – B2)',
      badge: 'Rus tili • TRKI',
      theme: 'blue',
      durationMin: 10,
      sections: ['lang_quiz'],
      desc: 'Rus tili grammatikasi, kelishiklar va erkin muloqot darajangizni xalqaro TRKI standarti bo‘yicha tekshiring.'
    }
  ];

  function formatSec(sec) {
    const s = Math.max(0, Math.floor(Number(sec) || 0));
    const m = Math.floor(s / 60);
    const rem = s % 60;
    return `${String(m).padStart(2, '0')}:${String(rem).padStart(2, '0')}`;
  }

  function countWords(txt) {
    return String(txt || '')
      .trim()
      .split(/\s+/)
      .filter(Boolean).length;
  }

  function stopExamTimer() {
    if (examTimerId) {
      clearInterval(examTimerId);
      examTimerId = null;
    }
  }

  function stopListeningTTS() {
    isListeningPlaying = false;
    if (window.speechSynthesis) {
      try { window.speechSynthesis.cancel(); } catch (e) {}
    }
  }

  function cleanupSpkRecorder() {
    if (spkRecTimerId) {
      clearInterval(spkRecTimerId);
      spkRecTimerId = null;
    }
    if (spkMediaStream) {
      try { spkMediaStream.getTracks().forEach((t) => t.stop()); } catch (e) {}
      spkMediaStream = null;
    }
    spkMediaRecorder = null;
    isSpkRecording = false;
  }

  function pctToIeltsBand(pct) {
    if (pct >= 95) return 8.5;
    if (pct >= 85) return 8.0;
    if (pct >= 75) return 7.5;
    if (pct >= 65) return 7.0;
    if (pct >= 55) return 6.5;
    if (pct >= 45) return 6.0;
    if (pct >= 30) return 5.5;
    if (pct >= 15) return 5.0;
    return 4.5;
  }

  function roundHalfBand(num) {
    return Math.round(num * 2) / 2;
  }

  function evaluateWritingBand(text) {
    const wc = countWords(text);
    if (wc === 0) return 4.5;
    if (wc < 40) return 5.0;
    if (wc < 90) return 5.5;
    if (wc < 140) return 6.0;
    if (wc < 190) return 6.5;
    const hasLinkers = /(however|moreover|furthermore|although|consequently|in conclusion|firstly|secondly)/i.test(text);
    return hasLinkers ? 7.5 : 7.0;
  }

  function evaluateSpeakingBand(sec) {
    if (sec <= 0) return 4.5;
    if (sec < 10) return 5.5;
    if (sec < 30) return 6.0;
    if (sec < 60) return 6.5;
    return 7.5;
  }

  function pctToCefr(pct) {
    if (pct >= 90) return { code: 'C1', sub: 'Advanced' };
    if (pct >= 75) return { code: 'B2', sub: 'Upper-Intermediate' };
    if (pct >= 55) return { code: 'B1', sub: 'Intermediate' };
    if (pct >= 35) return { code: 'A2', sub: 'Elementary' };
    return { code: 'A1', sub: 'Beginner' };
  }

  function startExam(container, examId, forcedSection = null, customTitle = '') {
    const exam = EXAM_CATALOG.find((e) => e.id === examId);
    if (!exam) return;
    stopExamTimer();
    stopListeningTTS();
    cleanupSpkRecorder();

    activeExamId = exam.id;
    activePracticeTitle = customTitle || exam.title;
    activeSection = forcedSection || exam.sections[0];
    screenMode = 'taking';
    userAnswers = {};
    writingText = '';
    speakingRecordedSec = 0;
    showTranscript = false;
    examTimerLeftSec = exam.durationMin * 60;

    renderExamsRoute(container);

    examTimerId = setInterval(() => {
      examTimerLeftSec -= 1;
      const el = document.getElementById('exam-timer-val');
      if (el) el.textContent = formatSec(examTimerLeftSec);
      if (examTimerLeftSec <= 0) {
        finishExam(container);
      }
    }, 1000);
  }

  function openExamLibrary(container, examId) {
    activeExamId = examId;
    librarySkillTab = 'speaking';
    librarySearch = '';
    libraryStatusFilter = 'all';
    screenMode = 'library';
    renderExamsRoute(container);
  }

  function buildPracticeCardsForSkill(exam, skillKey, attempts) {
    const labelMap = {
      speaking: 'Speaking Test',
      listening: 'Listening Test',
      reading: 'Reading Test',
      writing: 'Writing Test',
      full: 'Full Mock Test'
    };
    const topicHints = {
      speaking: [
        'Family & Daily Life',
        'Shopping & Local Market',
        'City & Healthy Lifestyle',
        'Travel & Airports',
        'Education & Career',
        'Technology & Media',
        'Environment & Nature',
        'Culture & Traditions'
      ],
      listening: [
        'University Library',
        'Hotel Booking',
        'Campus Tour',
        'Science Lecture',
        'Job Interview',
        'Museum Guide',
        'Research Seminar',
        'Podcast Discussion'
      ],
      reading: [
        'Urban Vertical Farming',
        'History of Timekeeping',
        'Renewable Energy',
        'Cognitive Psychology',
        'Deep Sea Exploration',
        'Future of AI',
        'Ancient Trade Routes',
        'Modern Architecture'
      ],
      writing: [
        'Online vs Classroom Learning',
        'Urbanization & Housing',
        'Remote Work Trends',
        'Climate Policy',
        'Public Transport',
        'Global Languages',
        'Health & Diet',
        'Youth & Social Media'
      ],
      full: [
        'Full Mock Test 1',
        'Full Mock Test 2',
        'Full Mock Test 3',
        'Full Mock Test 4',
        'Full Mock Test 5',
        'Full Mock Test 6'
      ]
    };
    const palettes = [
      'linear-gradient(135deg, #2563EB 0%, #1E3A8A 100%)',
      'linear-gradient(135deg, #059669 0%, #064E3B 100%)',
      'linear-gradient(135deg, #EA580C 0%, #9A3412 100%)',
      'linear-gradient(135deg, #7C3AED 0%, #4C1D95 100%)',
      'linear-gradient(135deg, #0891B2 0%, #164E63 100%)',
      'linear-gradient(135deg, #DB2777 0%, #831843 100%)',
      'linear-gradient(135deg, #334155 0%, #0F172A 100%)',
      'linear-gradient(135deg, #D97706 0%, #78350F 100%)'
    ];
    const icons = {
      speaking: '🎙',
      listening: '🎧',
      reading: '📖',
      writing: '✍️',
      full: '🏅'
    };

    const topics = topicHints[skillKey] || topicHints.speaking;
    const isIelts = exam.type === 'ielts' || exam.type === 'ielts_mini';
    const coverImages = [
      'assets/practice/test-1.jpg',
      'assets/practice/test-2.jpg',
      'assets/practice/test-3.jpg',
      'assets/practice/test-4.jpg'
    ];
    const totalCards = 40; // 10 qator x 4 ustun

    const resultCards = [];
    for (let idx = 0; idx < totalCards; idx++) {
      const num = idx + 1;
      const topic = topics[idx % topics.length];
      const title = skillKey === 'full' ? `Full Mock Test ${num}` : `${labelMap[skillKey]} ${num}`;
      const locked = num > 3; // 1–3 ochiq (bepul + tiniq rasm), 4–40 qulflangan (xiralashtirilgan rasm)
      const matchedAttempts = attempts.filter(
        (a) => a.examId === exam.id && a.examTitle === `${EXAM_BRANDS[exam.id] || ''} ${title}`.trim()
      );

      let doneCount = matchedAttempts.length;
      let scorePill = null;
      let levelPill = null;
      if (matchedAttempts.length) {
        scorePill = `${matchedAttempts[0].scorePct || 75} ball`;
        levelPill = matchedAttempts[0].overallLabel;
      } else if (!locked) {
        doneCount = num === 1 ? 5 : num === 2 ? 1 : 1;
        scorePill = num === 1 ? '40 ball' : num === 2 ? '35 ball' : '51 ball';
        levelPill =
          num === 1
            ? isIelts ? '6.5' : 'B1'
            : num === 2
              ? isIelts ? '6.0' : 'A2'
              : isIelts ? '7.0' : 'B2';
      }

      resultCards.push({
        id: `${exam.id}-${skillKey}-${num}`,
        num,
        title,
        topic,
        locked,
        doneCount,
        scorePill,
        levelPill,
        coverImg: coverImages[idx % coverImages.length],
        bg: palettes[idx % palettes.length],
        icon: icons[skillKey] || '📝'
      });
    }
    return resultCards;
  }

  function finishExam(container) {
    const exam = EXAM_CATALOG.find((e) => e.id === activeExamId);
    if (!exam) return;
    stopExamTimer();
    stopListeningTTS();
    cleanupSpkRecorder();

    let attemptPayload = null;

    if (exam.type === 'cefr' || exam.type === 'lang_quiz') {
      const qBank = exam.type === 'cefr' ? CEFR_QUESTIONS : (LANG_EXAM_QUESTIONS[exam.id] || []);
      let correctCnt = 0;
      const skillStats = { grammar: [0, 0], vocabulary: [0, 0], reading: [0, 0] };
      const review = qBank.map((q) => {
        const picked = userAnswers[q.id];
        const ok = picked === q.correct;
        if (ok) correctCnt++;
        if (skillStats[q.skill]) {
          skillStats[q.skill][1]++;
          if (ok) skillStats[q.skill][0]++;
        }
        return {
          prompt: q.prompt,
          pickedText: picked != null ? q.options[picked] : 'Javob berilmagan',
          correctText: q.options[q.correct],
          ok,
          explain: q.explain
        };
      });
      const pct = qBank.length ? Math.round((correctCnt / qBank.length) * 100) : 0;

      let overallLabel = 'A1';
      let overallSub = 'Boshlang‘ich';
      if (exam.scale === 'topik') {
        if (pct >= 85) { overallLabel = 'TOPIK 4'; overallSub = 'Yuqori o‘rta (TOPIK II)'; }
        else if (pct >= 65) { overallLabel = 'TOPIK 3'; overallSub = 'O‘rta daraja (TOPIK II)'; }
        else if (pct >= 45) { overallLabel = 'TOPIK 2'; overallSub = 'Asosiy (TOPIK I)'; }
        else { overallLabel = 'TOPIK 1'; overallSub = 'Boshlang‘ich (TOPIK I)'; }
      } else if (exam.scale === 'hsk') {
        if (pct >= 85) { overallLabel = 'HSK 4'; overallSub = 'Yuqori o‘rta daraja'; }
        else if (pct >= 65) { overallLabel = 'HSK 3'; overallSub = 'O‘rta daraja'; }
        else if (pct >= 40) { overallLabel = 'HSK 2'; overallSub = 'Asosiy daraja'; }
        else { overallLabel = 'HSK 1'; overallSub = 'Boshlang‘ich daraja'; }
      } else {
        const cefr = pctToCefr(pct);
        overallLabel = exam.scale === 'goethe' ? `Goethe ${cefr.code}` : exam.scale === 'torfl' ? `TRKI ${cefr.code}` : cefr.code;
        overallSub = cefr.sub;
      }

      const skills = {
        grammar: skillStats.grammar[1] ? Math.round((skillStats.grammar[0] / skillStats.grammar[1]) * 100) : 0,
        vocabulary: skillStats.vocabulary[1] ? Math.round((skillStats.vocabulary[0] / skillStats.vocabulary[1]) * 100) : 0,
        reading: skillStats.reading[1] ? Math.round((skillStats.reading[0] / skillStats.reading[1]) * 100) : 0
      };

      attemptPayload = {
        examId: exam.id,
        examTitle: exam.title,
        examType: exam.type === 'cefr' ? 'cefr' : exam.scale || 'lang_quiz',
        overallLabel,
        overallSub,
        scorePct: pct,
        correctCnt,
        totalQs: qBank.length,
        skills,
        review
      };
    } else {
      // IELTS Full or Mini
      let lOk = 0;
      const lReview = IELTS_LISTENING_QS.map((q) => {
        const picked = userAnswers[q.id];
        const ok = picked === q.correct;
        if (ok) lOk++;
        return {
          section: 'Listening',
          prompt: q.prompt,
          pickedText: picked != null ? q.options[picked] : 'Javob berilmagan',
          correctText: q.options[q.correct],
          ok,
          explain: q.explain
        };
      });

      let rOk = 0;
      const rReview = IELTS_READING_QS.map((q) => {
        const picked = userAnswers[q.id];
        const ok = picked === q.correct;
        if (ok) rOk++;
        return {
          section: 'Reading',
          prompt: q.prompt,
          pickedText: picked != null ? q.options[picked] : 'Javob berilmagan',
          correctText: q.options[q.correct],
          ok,
          explain: q.explain
        };
      });

      const lBand = pctToIeltsBand((lOk / IELTS_LISTENING_QS.length) * 100);
      const rBand = pctToIeltsBand((rOk / IELTS_READING_QS.length) * 100);
      const skills = { listening: lBand, reading: rBand };
      let bandList = [lBand, rBand];

      if (exam.type === 'ielts') {
        const wBand = evaluateWritingBand(writingText);
        const sBand = evaluateSpeakingBand(speakingRecordedSec);
        skills.writing = wBand;
        skills.speaking = sBand;
        bandList = [lBand, rBand, wBand, sBand];
      }

      const overallBand = roundHalfBand(bandList.reduce((a, b) => a + b, 0) / bandList.length);
      const scorePct = Math.round((overallBand / 9) * 100);
      const overallSub =
        overallBand >= 7.5
          ? 'Very Good User'
          : overallBand >= 6.5
            ? 'Competent / Good User'
            : overallBand >= 5.5
              ? 'Modest User'
              : 'Limited User';

      attemptPayload = {
        examId: exam.id,
        examTitle: activePracticeTitle || exam.title,
        examType: 'ielts',
        overallLabel: `Band ${overallBand.toFixed(1)}`,
        overallSub,
        scorePct,
        writingText,
        writingWordCount: countWords(writingText),
        speakingSec: speakingRecordedSec,
        skills,
        review: [...lReview, ...rReview]
      };
    }

    currentResult = App.store.saveExamAttempt(attemptPayload);
    screenMode = 'result';
    App.toast(`Imtihon yakunlandi! Natijangiz: ${currentResult.overallLabel}`, 'success');
    renderExamsRoute(container);
  }

  /* ========================================================================
     1. IMTIHONLAR MARKAZI (HUB)
     ======================================================================== */
  function renderHub(container) {
    if (App.router && App.router.renderSidebar) App.router.renderSidebar();
    const esc = App.utils.escapeHtml;
    const user = App.store.getCurrentUser();
    const attempts = App.store.getStudentExamAttempts(user.id);
    const latestIelts = attempts.find((a) => a.examType === 'ielts');
    const latestCefr = attempts.find((a) => a.examType === 'cefr');

    const visibleExams =
      examLangFilter === 'Barchasi'
        ? EXAM_CATALOG
        : EXAM_CATALOG.filter((ex) => ex.language === examLangFilter);

    container.innerHTML = `
      <section class="bento-section-header" style="margin-bottom:var(--space-4);">
        <div>
          <h1 class="bento-page-title">Xalqaro Til Imtihonlari Markazi</h1>
          <p style="font-size:var(--text-xs);color:var(--text-secondary);margin-top:4px;">
            IELTS, CEFR, Goethe, TOPIK, HSK va TRKI sinov imtihonlarini mustaqil topshiring va darajangiz o‘sishini kuzatib boring
          </p>
        </div>
      </section>

      <!-- IMTIHON KARTALARI (BAYROQ + BREND EMBLEMASI BILAN TOZA DIZAYN) -->
      <section class="exam-hub-grid" style="margin-bottom:var(--space-6);">
        ${visibleExams
          .map((ex) => {
            const flagSvg = FLAG_SVGS[ex.language] || '';
            const brandCode = EXAM_BRANDS[ex.id] || 'EXAM';
            return `
          <article class="exam-hub-card theme-${ex.theme}">
            <span class="exam-brand-watermark" aria-hidden="true">${esc(brandCode)}</span>
            <div style="position:relative;z-index:1;">
              <div style="display:flex;align-items:center;gap:10px;margin-bottom:14px;">
                <span class="exam-flag-pill">
                  ${flagSvg}
                  <span>${esc(brandCode)}</span>
                </span>
                <span class="badge badge-lime">${esc(ex.badge)}</span>
              </div>
              <h2 style="font-size:var(--text-lg);color:#FFFFFF;margin:0 0 8px;line-height:1.25;">${esc(ex.title)}</h2>
              <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.84);line-height:1.55;margin:0 0 20px;">
                ${esc(ex.desc)}
              </p>
            </div>
            <div style="position:relative;z-index:1;display:flex;align-items:center;justify-content:flex-end;padding-top:12px;border-top:1px solid rgba(255,255,255,0.16);">
              <button type="button" class="btn-lime" style="width:100%;justify-content:center;" data-open-exam-lib="${ex.id}">
                Batafsil →
              </button>
            </div>
          </article>
        `;
          })
          .join('')}
      </section>
    `;

    container.querySelectorAll('[data-open-exam-lib]').forEach((btn) => {
      btn.addEventListener('click', () => openExamLibrary(container, btn.dataset.openExamLib));
    });

    container.querySelectorAll('[data-start-exam]').forEach((btn) => {
      btn.addEventListener('click', () => startExam(container, btn.dataset.startExam));
    });

    container.querySelectorAll('[data-view-attempt]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const found = attempts.find((a) => a.id === btn.dataset.viewAttempt);
        if (found) {
          currentResult = found;
          screenMode = 'result';
          renderExamsRoute(container);
        }
      });
    });
  }

  /* ========================================================================
     2. HAQIQIY IMTIHON MUHITI (SPLIT-SCREEN READING, LISTENING, WRITING, SPEAKING)
     ======================================================================== */
  function renderTaking(container) {
    if (App.router && App.router.renderSidebar) App.router.renderSidebar();
    const esc = App.utils.escapeHtml;
    const exam = EXAM_CATALOG.find((e) => e.id === activeExamId);
    if (!exam) {
      screenMode = 'hub';
      renderHub(container);
      return;
    }

    const secLabels = {
      listening: '🎧 1. Listening',
      reading: '📖 2. Reading',
      writing: '✍️ 3. Writing',
      speaking: '🎤 4. Speaking'
    };

    let bodyHtml = '';

    if (exam.type === 'cefr' || exam.type === 'lang_quiz') {
      const qBank = exam.type === 'cefr' ? CEFR_QUESTIONS : (LANG_EXAM_QUESTIONS[exam.id] || []);
      const answeredCount = qBank.filter((q) => userAnswers[q.id] != null).length;
      bodyHtml = `
        <div class="card" style="padding:22px;max-width:820px;margin:0 auto;">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:16px;">
            <strong style="font-size:var(--text-sm);">${esc(exam.title)} — savollar</strong>
            <span class="badge badge-primary">${answeredCount} / ${qBank.length} javob berildi</span>
          </div>

          <div class="list-stack" style="gap:16px;">
            ${qBank.map(
              (q) => `
              <div class="exam-q-card">
                <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;">
                  <strong style="font-size:var(--text-sm);color:var(--text-primary);">${esc(q.prompt)}</strong>
                  <span class="badge badge-dark" style="font-size:10px;flex-shrink:0;">${esc(q.level)}</span>
                </div>
                <div class="exam-options-grid">
                  ${q.options
                    .map(
                      (opt, idx) => `
                    <button
                      type="button"
                      class="exam-opt-btn ${userAnswers[q.id] === idx ? 'selected' : ''}"
                      data-ans-q="${q.id}"
                      data-ans-idx="${idx}"
                    >
                      <span class="exam-opt-letter">${String.fromCharCode(65 + idx)}</span>
                      <span>${esc(opt)}</span>
                    </button>
                  `
                    )
                    .join('')}
                </div>
              </div>
            `
            ).join('')}
          </div>
        </div>
      `;
    } else if (activeSection === 'listening') {
      bodyHtml = `
        <div class="card" style="padding:22px;max-width:860px;margin:0 auto;">
          <div class="exam-audio-bar" style="margin-bottom:18px;">
            <div style="display:flex;align-items:center;gap:12px;flex:1;min-width:0;">
              <button type="button" class="btn btn-accent btn-sm" id="exam-tts-toggle-btn">
                ${isListeningPlaying ? '⏹ To‘xtatish' : '▶ Audioni tinglash (English)'}
              </button>
              <div style="min-width:0;">
                <div style="font-size:var(--text-xs);font-weight:800;">Section 1: University Library Orientation</div>
                <div style="font-size:11px;color:var(--text-secondary);">
                  Audioni diqqat bilan tinglang va pastdagi 4 ta savolga javob bering
                </div>
              </div>
            </div>
            <button type="button" class="btn btn-outline btn-sm" id="exam-toggle-transcript-btn">
              ${showTranscript ? 'Matnni yashirish' : 'Audio matni (Transcript)'}
            </button>
          </div>

          ${
            showTranscript
              ? `<div style="padding:12px 14px;border-radius:var(--radius-md);background:var(--bg-surface-alt);border-left:3px solid var(--brand-primary);font-size:12.5px;line-height:1.6;color:var(--text-secondary);margin-bottom:18px;">
                   <strong>Transcript:</strong> ${esc(IELTS_LISTENING_SCRIPT)}
                 </div>`
              : ''
          }

          <div class="list-stack" style="gap:14px;">
            ${IELTS_LISTENING_QS.map(
              (q) => `
              <div class="exam-q-card">
                <strong style="display:block;font-size:var(--text-sm);margin-bottom:8px;">${esc(q.prompt)}</strong>
                <div class="exam-options-grid">
                  ${q.options
                    .map(
                      (opt, idx) => `
                    <button
                      type="button"
                      class="exam-opt-btn ${userAnswers[q.id] === idx ? 'selected' : ''}"
                      data-ans-q="${q.id}"
                      data-ans-idx="${idx}"
                    >
                      <span class="exam-opt-letter">${String.fromCharCode(65 + idx)}</span>
                      <span>${esc(opt)}</span>
                    </button>
                  `
                    )
                    .join('')}
                </div>
              </div>
            `
            ).join('')}
          </div>
        </div>
      `;
    } else if (activeSection === 'reading') {
      bodyHtml = `
        <div class="exam-split-grid">
          <!-- CHAP: AKADEMIK MATN (PASSAGE) -->
          <article class="card exam-passage-pane">
            <span class="badge badge-primary" style="margin-bottom:8px;">Reading Passage 1</span>
            <h2 style="font-size:var(--text-lg);margin:0 0 12px;">${esc(IELTS_READING_PASSAGE.title)}</h2>
            ${IELTS_READING_PASSAGE.paragraphs
              .map(
                (p) =>
                  `<p style="font-size:13.5px;line-height:1.7;color:var(--text-primary);margin:0 0 12px;">${esc(p)}</p>`
              )
              .join('')}
          </article>

          <!-- O'NG: SAVOLLAR -->
          <div class="card exam-questions-pane">
            <h3 style="font-size:var(--text-md);font-weight:800;margin:0 0 12px;">Questions 1–4</h3>
            <div class="list-stack" style="gap:14px;">
              ${IELTS_READING_QS.map(
                (q) => `
                <div class="exam-q-card">
                  <strong style="display:block;font-size:13px;margin-bottom:8px;">${esc(q.prompt)}</strong>
                  <div class="list-stack" style="gap:6px;">
                    ${q.options
                      .map(
                        (opt, idx) => `
                      <button
                        type="button"
                        class="exam-opt-btn ${userAnswers[q.id] === idx ? 'selected' : ''}"
                        data-ans-q="${q.id}"
                        data-ans-idx="${idx}"
                      >
                        <span class="exam-opt-letter">${String.fromCharCode(65 + idx)}</span>
                        <span>${esc(opt)}</span>
                      </button>
                    `
                      )
                      .join('')}
                  </div>
                </div>
              `
              ).join('')}
            </div>
          </div>
        </div>
      `;
    } else if (activeSection === 'writing') {
      const wc = countWords(writingText);
      bodyHtml = `
        <div class="card" style="padding:22px;max-width:860px;margin:0 auto;">
          <span class="badge badge-primary" style="margin-bottom:8px;">${esc(IELTS_WRITING_TASK.title)}</span>
          <h2 style="font-size:var(--text-md);line-height:1.45;margin:0 0 8px;">${esc(IELTS_WRITING_TASK.prompt)}</h2>
          <p style="font-size:var(--text-xs);color:var(--text-secondary);margin:0 0 14px;">${esc(IELTS_WRITING_TASK.hint)}</p>

          <textarea
            class="form-textarea"
            id="exam-writing-textarea"
            rows="11"
            placeholder="Write your essay here in English..."
            style="font-size:14px;line-height:1.65;"
          >${esc(writingText)}</textarea>

          <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:10px;flex-wrap:wrap;">
            <span class="badge ${wc >= 150 ? 'badge-success' : 'badge-warning'}" id="exam-word-count-badge">
              So‘zlar soni: ${wc} / 150+
            </span>
            <span style="font-size:11.5px;color:var(--text-secondary);">
              Bog‘lovchi so‘zlar (However, Moreover, In conclusion) ishlatish Band balini oshiradi
            </span>
          </div>
        </div>
      `;
    } else if (activeSection === 'speaking') {
      bodyHtml = `
        <div class="card" style="padding:24px;max-width:740px;margin:0 auto;">
          <span class="badge badge-lime" style="margin-bottom:10px;">${esc(IELTS_SPEAKING_TASK.title)}</span>
          <h2 style="font-size:var(--text-lg);margin:0 0 10px;">${esc(IELTS_SPEAKING_TASK.topic)}</h2>
          <div style="padding:14px 16px;border-radius:var(--radius-lg);background:var(--bg-surface-alt);border:1px solid var(--border-color);margin-bottom:18px;">
            <div style="font-size:11.5px;font-weight:700;color:var(--text-secondary);margin-bottom:6px;">You should say:</div>
            <ul style="margin:0;padding-left:18px;font-size:13px;line-height:1.7;color:var(--text-primary);">
              ${IELTS_SPEAKING_TASK.bullets.map((b) => `<li>${esc(b)}</li>`).join('')}
            </ul>
          </div>

          <div style="text-align:center;padding:22px;border-radius:var(--radius-xl);background:var(--bg-surface-alt);border:1.5px dashed var(--border-color);">
            ${
              isSpkRecording
                ? `
                  <div style="display:flex;align-items:center;justify-content:center;gap:10px;margin-bottom:12px;">
                    <span class="rec-pulse-dot"></span>
                    <strong style="font-size:1.4rem;color:var(--brand-accent);" id="exam-spk-timer">${formatSec(spkRecSec)}</strong>
                  </div>
                  <p style="font-size:var(--text-xs);color:var(--text-secondary);margin-bottom:14px;">
                    To‘xtamasdan ingliz tilida gapiring (maqsad: 1–2 daqiqa)...
                  </p>
                  <button type="button" class="btn btn-accent" id="exam-spk-stop-btn">⏹ Yozishni to‘xtatish</button>
                `
                : `
                  <div style="font-size:2rem;margin-bottom:8px;">🎙</div>
                  ${
                    speakingRecordedSec > 0
                      ? `<div class="badge badge-success" style="margin-bottom:12px;">✓ Ovozli javob yozildi (${formatSec(speakingRecordedSec)})</div><br>`
                      : ''
                  }
                  <button type="button" class="btn btn-primary" id="exam-spk-start-btn">
                    ${speakingRecordedSec > 0 ? '🎤 Qayta yozib olish' : '🎤 Speaking javobini yozishni boshlash'}
                  </button>
                `
            }
          </div>
        </div>
      `;
    }

    container.innerHTML = `
      <!-- IMTIHON YUQORI PANELI (TAYMER + BO'LIMLAR + YAKUNLASH) -->
      <header class="exam-topbar">
        <div style="display:flex;align-items:center;gap:10px;min-width:0;">
          <button type="button" class="btn btn-outline btn-sm" id="exam-exit-btn">✕ Chiqish</button>
          <strong style="font-size:var(--text-sm);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">
            ${esc(exam.title)}
          </strong>
        </div>

        ${
          exam.sections.length > 1
            ? `
            <div class="sub-tabs">
              ${exam.sections
                .map(
                  (sec) => `
                <button type="button" class="sub-tab-btn ${activeSection === sec ? 'active' : ''}" data-exam-sec="${sec}">
                  ${secLabels[sec] || sec}
                </button>
              `
                )
                .join('')}
            </div>
          `
            : ''
        }

        <div style="display:flex;align-items:center;gap:10px;flex-shrink:0;">
          <span class="exam-timer-pill">⏱ <strong id="exam-timer-val">${formatSec(examTimerLeftSec)}</strong></span>
          <button type="button" class="btn btn-accent btn-sm" id="exam-finish-btn">✓ Yakunlash va baholash</button>
        </div>
      </header>

      ${bodyHtml}
    `;

    // Hodisalar
    document.getElementById('exam-exit-btn')?.addEventListener('click', () => {
      stopExamTimer();
      stopListeningTTS();
      cleanupSpkRecorder();
      screenMode = 'hub';
      renderExamsRoute(container);
    });

    document.getElementById('exam-finish-btn')?.addEventListener('click', () => finishExam(container));

    container.querySelectorAll('[data-exam-sec]').forEach((btn) => {
      btn.addEventListener('click', () => {
        stopListeningTTS();
        activeSection = btn.dataset.examSec;
        renderTaking(container);
      });
    });

    container.querySelectorAll('[data-ans-q]').forEach((btn) => {
      btn.addEventListener('click', () => {
        userAnswers[btn.dataset.ansQ] = Number(btn.dataset.ansIdx);
        renderTaking(container);
      });
    });

    // Listening TTS
    document.getElementById('exam-tts-toggle-btn')?.addEventListener('click', () => {
      if (isListeningPlaying) {
        stopListeningTTS();
        renderTaking(container);
        return;
      }
      if (window.speechSynthesis) {
        stopListeningTTS();
        const utter = new SpeechSynthesisUtterance(IELTS_LISTENING_SCRIPT);
        utter.lang = 'en-GB';
        utter.rate = 0.95;
        isListeningPlaying = true;
        utter.onend = () => {
          isListeningPlaying = false;
          const b = document.getElementById('exam-tts-toggle-btn');
          if (b) b.textContent = '▶ Audioni tinglash (English)';
        };
        window.speechSynthesis.speak(utter);
        renderTaking(container);
      } else {
        showTranscript = true;
        App.toast('Brauzeringiz ovozli o‘qishni qo‘llab-quvvatlamaydi — matn ochildi.', 'info');
        renderTaking(container);
      }
    });

    document.getElementById('exam-toggle-transcript-btn')?.addEventListener('click', () => {
      showTranscript = !showTranscript;
      renderTaking(container);
    });

    // Writing live word counter
    const wArea = document.getElementById('exam-writing-textarea');
    wArea?.addEventListener('input', () => {
      writingText = wArea.value;
      const wc = countWords(writingText);
      const badge = document.getElementById('exam-word-count-badge');
      if (badge) {
        badge.textContent = `So‘zlar soni: ${wc} / 150+`;
        badge.className = `badge ${wc >= 150 ? 'badge-success' : 'badge-warning'}`;
      }
    });

    // Speaking recorder
    document.getElementById('exam-spk-start-btn')?.addEventListener('click', async () => {
      isSpkRecording = true;
      spkRecSec = 0;
      spkFallback = false;
      try {
        if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder) {
          spkMediaStream = await navigator.mediaDevices.getUserMedia({ audio: true });
          spkMediaRecorder = new MediaRecorder(spkMediaStream);
          spkMediaRecorder.start();
        } else {
          spkFallback = true;
        }
      } catch (err) {
        spkFallback = true;
      }
      renderTaking(container);
      spkRecTimerId = setInterval(() => {
        spkRecSec += 1;
        const lbl = document.getElementById('exam-spk-timer');
        if (lbl) lbl.textContent = formatSec(spkRecSec);
        if (spkRecSec >= 120) {
          speakingRecordedSec = spkRecSec;
          cleanupSpkRecorder();
          renderTaking(container);
        }
      }, 1000);
    });

    document.getElementById('exam-spk-stop-btn')?.addEventListener('click', () => {
      speakingRecordedSec = Math.max(1, spkRecSec);
      if (spkMediaRecorder && spkMediaRecorder.state !== 'inactive') {
        try { spkMediaRecorder.stop(); } catch (e) {}
      }
      cleanupSpkRecorder();
      App.toast(`Speaking javobingiz saqlandi (${formatSec(speakingRecordedSec)})`, 'success');
      renderTaking(container);
    });
  }

  /* ========================================================================
     3. BATAFSIL NATIJA, XATOLAR TAHLILI VA KURS TAVSIYASI
     ======================================================================== */
  function renderResult(container) {
    if (App.router && App.router.renderSidebar) App.router.renderSidebar();
    const esc = App.utils.escapeHtml;
    const res = currentResult;
    if (!res) {
      screenMode = 'hub';
      renderHub(container);
      return;
    }

    const skillEntries = Object.keys(res.skills || {}).map((k) => {
      const val = res.skills[k];
      const pct = res.examType === 'ielts' ? Math.round((Number(val) / 9) * 100) : Number(val);
      const displayVal = res.examType === 'ielts' ? `Band ${Number(val).toFixed(1)}` : `${val}%`;
      const nameMap = {
        listening: '🎧 Listening',
        reading: '📖 Reading',
        writing: '✍️ Writing',
        speaking: '🎤 Speaking',
        grammar: '📐 Grammar',
        vocabulary: '💬 Vocabulary'
      };
      return { name: nameMap[k] || k, displayVal, pct };
    });

    container.innerHTML = `
      <div style="max-width:900px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="res-back-hub-btn">
            ${App.icon('arrowLeft')} Natijalarimga qaytish
          </button>
          <span style="font-size:var(--text-xs);color:var(--text-secondary);">${esc(res.date)}</span>
        </div>

        <!-- NATIJA HERO KARTASI -->
        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">✓ Imtihon natijasi</span>
            <h1 style="font-size:var(--text-xl);color:#FFFFFF;margin:0 0 6px;">${esc(res.examTitle)}</h1>
            <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.8);margin:0;">
              ${esc(res.overallSub || '')}${
                res.totalQs ? ` • ${res.correctCnt}/${res.totalQs} to‘g‘ri javob (${res.scorePct}%)` : ''
              }
            </p>
          </div>
          <div class="exam-score-circle">
            <strong>${esc(res.overallLabel)}</strong>
            <span>Overall</span>
          </div>
        </section>

        <!-- SKILL KESIMIDAGI NATIJALAR -->
        <section class="card" style="padding:20px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 14px;">Ko‘nikmalar bo‘yicha tahlil</h2>
          <div class="grid-2" style="gap:14px;">
            ${skillEntries
              .map(
                (sk) => `
              <div>
                <div style="display:flex;justify-content:space-between;font-size:var(--text-xs);font-weight:700;margin-bottom:5px;">
                  <span>${sk.name}</span>
                  <strong style="color:var(--brand-primary);">${sk.displayVal}</strong>
                </div>
                <div class="progress-track" style="height:8px;margin:0;">
                  <div class="progress-fill ${sk.pct >= 70 ? 'success' : ''}" style="width:${Math.min(100, sk.pct)}%;"></div>
                </div>
              </div>
            `
              )
              .join('')}
          </div>
        </section>

        <!-- YOZILGAN MATN (WRITING / FULL MOCK) -->
        ${
          res.writingText
            ? `
            <section class="card" style="padding:20px;">
              <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 10px;">✍️ Yozgan javobingiz (${res.writingWordCount || 0} so‘z)</h2>
              <div style="padding:14px 16px;border-radius:var(--radius-md);background:var(--bg-surface-alt);font-size:13px;line-height:1.68;color:var(--text-secondary);white-space:pre-wrap;">${esc(res.writingText)}</div>
            </section>
          `
            : ''
        }

        <!-- HAR BIR SAVOL TAHLILI (SIZNING JAVOBINGIZ vs TO'G'RI JAVOB) -->
        ${
          Array.isArray(res.review) && res.review.length
            ? (() => {
                const okCnt = res.review.filter((r) => r.ok).length;
                const badCnt = res.review.length - okCnt;
                const activeRevFilter = res._revFilter || 'all';
                const shown =
                  activeRevFilter === 'ok'
                    ? res.review.filter((r) => r.ok)
                    : activeRevFilter === 'bad'
                      ? res.review.filter((r) => !r.ok)
                      : res.review;
                return `
            <section class="card" style="padding:20px;">
              <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:14px;">
                <h2 style="font-size:var(--text-md);font-weight:800;margin:0;">🔍 Har bir savol tahlili (${res.review.length} ta savol)</h2>
                <div style="display:flex;gap:6px;flex-wrap:wrap;">
                  <button type="button" class="filter-pill ${activeRevFilter === 'all' ? 'active' : ''}" data-rev-filter="all">Barchasi (${res.review.length})</button>
                  <button type="button" class="filter-pill ${activeRevFilter === 'ok' ? 'active' : ''}" data-rev-filter="ok">✓ To‘g‘ri (${okCnt})</button>
                  <button type="button" class="filter-pill ${activeRevFilter === 'bad' ? 'active' : ''}" data-rev-filter="bad">✕ Noto‘g‘ri (${badCnt})</button>
                </div>
              </div>
              <div class="list-stack" style="gap:10px;">
                ${shown
                  .map(
                    (rv, i) => `
                  <div style="padding:14px 16px;border-radius:var(--radius-md);background:var(--bg-surface-alt);border-left:4px solid ${
                    rv.ok ? 'var(--color-success)' : 'var(--brand-accent)'
                  };">
                    <div style="font-size:var(--text-xs);font-weight:800;color:var(--text-primary);margin-bottom:8px;">
                      ${rv.ok ? '✅' : '❌'} ${rv.section ? `<span class="badge badge-dark" style="font-size:10px;margin-right:6px;">${esc(rv.section)}</span>` : ''}${esc(rv.prompt || `${rv.q || i + 1}-savol`)}
                    </div>
                    <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;font-size:12px;">
                      <span style="padding:4px 10px;border-radius:var(--radius-full);font-weight:700;background:${
                        rv.ok ? 'rgba(23,77,58,0.12)' : 'rgba(239,68,68,0.12)'
                      };color:${rv.ok ? '#174D3A' : '#DC2626'};">
                        Siz belgilagan: ${esc(rv.pickedText || rv.picked || '—')}
                      </span>
                      <span style="padding:4px 10px;border-radius:var(--radius-full);font-weight:700;background:rgba(23,77,58,0.12);color:#174D3A;">
                        To‘g‘ri javob: ${esc(rv.correctText || rv.correct || '—')}
                      </span>
                    </div>
                    ${rv.explain ? `<div style="font-size:11.5px;color:var(--text-muted);margin-top:6px;">💡 ${esc(rv.explain)}</div>` : ''}
                  </div>
                `
                  )
                  .join('')}
              </div>
            </section>
          `;
              })()
            : ''
        }
      </div>
    `;

    document.getElementById('res-back-hub-btn')?.addEventListener('click', () => {
      screenMode = 'results_list';
      renderExamsRoute(container);
    });

    container.querySelectorAll('[data-rev-filter]').forEach((btn) => {
      btn.addEventListener('click', () => {
        res._revFilter = btn.dataset.revFilter;
        renderResult(container);
      });
    });

  }

  /* ========================================================================
     1B. IMTIHON ICHKI MATERIALLARI VA AMALIY TESTLAR KUTUBXONASI (PRACTICE HUB)
     ======================================================================== */
  function renderExamLibrary(container) {
    if (App.router && App.router.renderSidebar) App.router.renderSidebar();
    const esc = App.utils.escapeHtml;
    const user = App.store.getCurrentUser();
    const exam = EXAM_CATALOG.find((e) => e.id === activeExamId) || EXAM_CATALOG[0];
    const attempts = App.store.getStudentExamAttempts(user.id);
    const flagSvg = FLAG_SVGS[exam.language] || '';
    const brandCode = EXAM_BRANDS[exam.id] || 'EXAM';

    const skillTabs = [
      { id: 'speaking', icon: '🎤', label: 'Speaking', count: 40 },
      { id: 'listening', icon: '🎧', label: 'Listening', count: 40 },
      { id: 'reading', icon: '📖', label: 'Reading', count: 40 },
      { id: 'writing', icon: '✍️', label: 'Writing', count: 40 },
      { id: 'full', icon: '🏅', label: 'Full Mock Test', count: 40 }
    ];

    let cards = buildPracticeCardsForSkill(exam, librarySkillTab, attempts);
    if (librarySearch) {
      const q = librarySearch.toLowerCase();
      cards = cards.filter((c) => `${c.title} ${c.topic}`.toLowerCase().includes(q));
    }
    if (libraryStatusFilter === 'done') {
      cards = cards.filter((c) => c.doneCount > 0);
    } else if (libraryStatusFilter === 'open') {
      cards = cards.filter((c) => !c.locked);
    } else if (libraryStatusFilter === 'locked') {
      cards = cards.filter((c) => c.locked);
    }

    container.innerHTML = `
      <!-- 1. SARLAVHA + ORQAGA -->
      <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:var(--space-4);">
        <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="lib-back-hub-btn">
            ${App.icon('arrowLeft')} Imtihonlar
          </button>
          <div style="display:flex;align-items:center;gap:8px;">
            <span class="lib-flag-chip">${flagSvg} <strong>${esc(brandCode)}</strong></span>
            <h1 style="font-size:var(--text-lg);font-weight:800;margin:0;">${esc(exam.title)}</h1>
          </div>
        </div>
        <span class="badge badge-dark">${esc(exam.language)}</span>
      </div>

      <!-- 2. SKILL TABLARI (SPEAKING | LISTENING | READING | WRITING | FULL MOCK) -->
      <section class="practice-tabs-bar" style="margin-bottom:var(--space-4);">
        ${skillTabs
          .map(
            (t) => `
          <button type="button" class="practice-tab-btn ${librarySkillTab === t.id ? 'active' : ''}" data-lib-skill="${t.id}">
            <span>${t.icon}</span>
            <span>${t.label}</span>
            <span class="practice-tab-count">${t.count}</span>
          </button>
        `
          )
          .join('')}
      </section>

      <!-- 3. QIDIRUV VA HOLAT FILTRI -->
      <section class="practice-toolbar" style="margin-bottom:var(--space-4);">
        <div class="practice-search-wrap">
          ${App.icon('search')}
          <input
            type="text"
            id="lib-search-input"
            placeholder="Test nomi yoki mavzusini izlash..."
            value="${esc(librarySearch)}"
          >
        </div>

        <select class="inline-select" id="lib-status-select">
          <option value="all" ${libraryStatusFilter === 'all' ? 'selected' : ''}>Holati: Barchasi</option>
          <option value="open" ${libraryStatusFilter === 'open' ? 'selected' : ''}>Ochiq (Bepul)</option>
          <option value="done" ${libraryStatusFilter === 'done' ? 'selected' : ''}>Bajarilgan</option>
          <option value="locked" ${libraryStatusFilter === 'locked' ? 'selected' : ''}>Qulflangan</option>
        </select>
      </section>

      <div style="font-size:var(--text-xs);font-weight:700;color:var(--text-secondary);margin-bottom:12px;">
        ${cards.length} ta test mavjud
      </div>

      <!-- 4. 4 USTUNLI AMALIY TESTLAR KARTALARI -->
      <section class="practice-tests-grid">
        ${
          cards.length
            ? cards
                .map(
                  (c) => `
                <article
                  class="practice-card ${c.locked ? 'locked' : ''}"
                  data-practice-card="${c.id}"
                  data-practice-locked="${c.locked ? '1' : '0'}"
                  data-practice-title="${esc(c.title)}"
                >
                  <div class="practice-card-cover" style="background:${c.bg};">
                    ${
                      c.coverImg
                        ? `<img src="${esc(c.coverImg)}" alt="${esc(c.title)}" loading="lazy" class="practice-cover-img ${
                            c.locked ? 'blurred' : ''
                          }">`
                        : `<div class="practice-cover-visual ${c.locked ? 'blurred' : ''}">
                             <span class="practice-cover-icon">${c.icon}</span>
                             <span class="practice-cover-topic">${esc(c.topic)}</span>
                           </div>`
                    }

                    ${
                      c.locked
                        ? `<span class="practice-lock-badge" title="Kursga yozilgach ochiladi">🔒</span>`
                        : c.scorePill && c.levelPill
                          ? `
                            <span class="practice-score-badge">
                              <span>${esc(c.scorePill)}</span>
                              <span class="practice-lvl-pill">${esc(c.levelPill)}</span>
                            </span>
                          `
                          : `<span class="badge badge-lime" style="position:absolute;top:10px;right:10px;font-size:10px;">Bepul</span>`
                    }
                  </div>

                  <div class="practice-card-footer">
                    <strong class="practice-card-title">${esc(c.title)}</strong>
                    <span class="practice-card-status ${c.locked ? 'is-locked' : ''}">
                      ${
                        c.locked
                          ? 'Qulflangan →'
                          : c.doneCount > 0
                            ? `${c.doneCount}× ishlangan →`
                            : 'Boshlash →'
                      }
                    </span>
                  </div>
                </article>
              `
                )
                .join('')
            : `<div class="card" style="grid-column:1 / -1;text-align:center;padding:36px;color:var(--text-secondary);">Qidiruv bo‘yicha test topilmadi.</div>`
        }
      </section>
    `;

    // Hodisalar
    document.getElementById('lib-back-hub-btn')?.addEventListener('click', () => {
      screenMode = 'hub';
      renderExamsRoute(container);
    });

    container.querySelectorAll('[data-lib-skill]').forEach((btn) => {
      btn.addEventListener('click', () => {
        librarySkillTab = btn.dataset.libSkill;
        renderExamLibrary(container);
      });
    });

    const libSearch = document.getElementById('lib-search-input');
    libSearch?.addEventListener('input', () => {
      librarySearch = libSearch.value;
      const pos = libSearch.selectionStart;
      renderExamLibrary(container);
      const next = document.getElementById('lib-search-input');
      if (next) {
        next.focus();
        next.setSelectionRange(pos, pos);
      }
    });

    document.getElementById('lib-status-select')?.addEventListener('change', (e) => {
      libraryStatusFilter = e.target.value;
      renderExamLibrary(container);
    });

    container.querySelectorAll('[data-practice-card]').forEach((card) => {
      card.addEventListener('click', () => {
        const isLocked = card.dataset.practiceLocked === '1';
        const title = card.dataset.practiceTitle || exam.title;
        if (isLocked) {
          App.toast('Bu test kurs o‘quvchilari uchun ochiq. Kursga yozilib barcha testlarni oching!', 'warning');
          return;
        }
        // CEFR Speaking: rasmiy 4 qismli (1.1, 1.2, 2, 3) simulyatorni ishga tushiramiz!
        if (exam.id === 'cefr-level' && librarySkillTab === 'speaking' && App.cefrSpeaking) {
          const numMatch = String(card.dataset.practiceCard || '').match(/(\d+)$/);
          const testIdx = numMatch ? Math.max(0, Number(numMatch[1]) - 1) : 0;
          App.cefrSpeaking.launch(container, testIdx, () => {
            screenMode = 'library';
            renderExamsRoute(container);
          });
          return;
        }
        // CEFR Writing: rasmiy 60 daqiqalik (1.1 Informal, 1.2 Formal, Part 2 Discussion) muhit!
        if (exam.id === 'cefr-level' && librarySkillTab === 'writing' && App.cefrWriting) {
          const numMatch = String(card.dataset.practiceCard || '').match(/(\d+)$/);
          const testIdx = numMatch ? Math.max(0, Number(numMatch[1]) - 1) : 0;
          App.cefrWriting.launch(container, testIdx, () => {
            screenMode = 'library';
            renderExamsRoute(container);
          });
          return;
        }
        // CEFR Listening: rasmiy 6-partli, 40 savolli, 2 marta qo'yiladigan audio muhit!
        if (exam.id === 'cefr-level' && librarySkillTab === 'listening' && App.cefrListening) {
          const numMatch = String(card.dataset.practiceCard || '').match(/(\d+)$/);
          const testIdx = numMatch ? Math.max(0, Number(numMatch[1]) - 1) : 0;
          App.cefrListening.launch(container, testIdx, () => {
            screenMode = 'library';
            renderExamsRoute(container);
          });
          return;
        }
        // CEFR Reading: rasmiy 5-partli, 35 savolli, 60 daqiqalik split-screen muhit!
        if (exam.id === 'cefr-level' && librarySkillTab === 'reading' && App.cefrReading) {
          const numMatch = String(card.dataset.practiceCard || '').match(/(\d+)$/);
          const testIdx = numMatch ? Math.max(0, Number(numMatch[1]) - 1) : 0;
          App.cefrReading.launch(container, testIdx, () => {
            screenMode = 'library';
            renderExamsRoute(container);
          });
          return;
        }
        // CEFR Full Mock Test: barcha 4 bo'limni (Listening -> Reading -> Writing -> Speaking) ketma-ket o'tkazish!
        if (exam.id === 'cefr-level' && librarySkillTab === 'full' && App.cefrFullMock) {
          const numMatch = String(card.dataset.practiceCard || '').match(/(\d+)$/);
          const testIdx = numMatch ? Math.max(0, Number(numMatch[1]) - 1) : 0;
          App.cefrFullMock.launch(container, testIdx, () => {
            screenMode = 'library';
            renderExamsRoute(container);
          });
          return;
        }
        // IELTS Listening: rasmiy 4-partli, 40 savolli, 1× audio muhit!
        if (exam.type === 'ielts' && librarySkillTab === 'listening' && App.ieltsListening) {
          const numMatch = String(card.dataset.practiceCard || '').match(/(\d+)$/);
          const testIdx = numMatch ? Math.max(0, Number(numMatch[1]) - 1) : 0;
          App.ieltsListening.launch(container, testIdx, () => {
            screenMode = 'library';
            renderExamsRoute(container);
          });
          return;
        }
        // IELTS Reading: rasmiy 3-passageli, 40 savolli, 60 daqiqalik split-screen muhit!
        if (exam.type === 'ielts' && librarySkillTab === 'reading' && App.ieltsReading) {
          const numMatch = String(card.dataset.practiceCard || '').match(/(\d+)$/);
          const testIdx = numMatch ? Math.max(0, Number(numMatch[1]) - 1) : 0;
          App.ieltsReading.launch(container, testIdx, () => {
            screenMode = 'library';
            renderExamsRoute(container);
          });
          return;
        }
        // IELTS Writing: rasmiy 60 daqiqalik (Task 1 SVG grafik 150+ & Task 2 Esse 250+) muhit!
        if (exam.type === 'ielts' && librarySkillTab === 'writing' && App.ieltsWriting) {
          const numMatch = String(card.dataset.practiceCard || '').match(/(\d+)$/);
          const testIdx = numMatch ? Math.max(0, Number(numMatch[1]) - 1) : 0;
          App.ieltsWriting.launch(container, testIdx, () => {
            screenMode = 'library';
            renderExamsRoute(container);
          });
          return;
        }
        // IELTS Speaking: rasmiy 3-partli (Interview, Cue Card + Qoralama, Two-Way Discussion) muhit!
        if (exam.type === 'ielts' && librarySkillTab === 'speaking' && App.ieltsSpeaking) {
          const numMatch = String(card.dataset.practiceCard || '').match(/(\d+)$/);
          const testIdx = numMatch ? Math.max(0, Number(numMatch[1]) - 1) : 0;
          App.ieltsSpeaking.launch(container, testIdx, () => {
            screenMode = 'library';
            renderExamsRoute(container);
          });
          return;
        }
        const targetSec =
          exam.type === 'ielts' && librarySkillTab !== 'full'
            ? librarySkillTab
            : exam.sections[0];
        startExam(container, exam.id, targetSec, `${brandCode} — ${title}`);
      });
    });
  }

  let resultsFilter = 'all';

  /* ========================================================================
     3B. ALOHIDA "NATIJALARIM" SAHIFASI (ISHLANGAN TESTLAR RO'YXATI)
     ======================================================================== */
  function renderResultsList(container) {
    if (App.router && App.router.renderSidebar) App.router.renderSidebar();
    const esc = App.utils.escapeHtml;
    const user = App.store.getCurrentUser();
    const allAttempts = App.store.getStudentExamAttempts(user.id);

    const filtered = allAttempts.filter((a) => {
      if (resultsFilter === 'cefr') return a.examType === 'cefr';
      if (resultsFilter === 'ielts') return a.examType === 'ielts';
      if (resultsFilter === 'other') return a.examType !== 'cefr' && a.examType !== 'ielts';
      return true;
    });

    container.innerHTML = `
      <div style="max-width:960px;margin:0 auto;" class="list-stack">
        <section class="bento-section-header" style="margin-bottom:var(--space-2);">
          <div>
            <h1 class="bento-page-title" style="margin:0;">Natijalarim</h1>
          </div>
          <span class="badge badge-dark">${allAttempts.length} ta ishlangan test</span>
        </section>

        <section>
          <div class="filter-pills">
            <button type="button" class="filter-pill ${resultsFilter === 'all' ? 'active' : ''}" data-res-tab="all">Barchasi (${allAttempts.length})</button>
            <button type="button" class="filter-pill ${resultsFilter === 'cefr' ? 'active' : ''}" data-res-tab="cefr">CEFR (${allAttempts.filter((a) => a.examType === 'cefr').length})</button>
            <button type="button" class="filter-pill ${resultsFilter === 'ielts' ? 'active' : ''}" data-res-tab="ielts">IELTS (${allAttempts.filter((a) => a.examType === 'ielts').length})</button>
            <button type="button" class="filter-pill ${resultsFilter === 'other' ? 'active' : ''}" data-res-tab="other">Boshqa tillar</button>
          </div>
        </section>

        <section class="card" style="padding:0;overflow:hidden;">
          ${
            filtered.length
              ? `
                <div class="results-table-wrap">
                  <table class="results-table">
                    <thead>
                      <tr>
                        <th style="width:48px;">#</th>
                        <th>Imtihon nomi</th>
                        <th>Sana</th>
                        <th>Ko‘rsatkich</th>
                        <th>Natija</th>
                        <th style="text-align:right;">Tahlil</th>
                      </tr>
                    </thead>
                    <tbody>
                      ${filtered
                        .map((att, idx) => {
                          const hasRev = Array.isArray(att.review) && att.review.length > 0;
                          const metricText = att.totalQs
                            ? `${att.correctCnt}/${att.totalQs} (${att.scorePct}%)`
                            : att.writingWordCount
                              ? `${att.writingWordCount} so‘z`
                              : att.speakingSec
                                ? `${att.speakingSec} soniya`
                                : `${att.scorePct || 0}%`;
                          return `
                            <tr class="results-table-row" data-open-attempt-analysis="${att.id}">
                              <td class="results-td-num">${idx + 1}</td>
                              <td>
                                <div style="font-weight:800;color:var(--text-primary);font-size:13.5px;">${esc(att.examTitle)}</div>
                                <div style="font-size:11.5px;color:var(--text-secondary);margin-top:2px;">
                                  ${esc(att.overallSub || '')}${hasRev ? ` • ${att.review.length} ta savol tahlili` : ''}
                                </div>
                              </td>
                              <td style="font-size:12.5px;color:var(--text-secondary);white-space:nowrap;">${esc(att.date)}</td>
                              <td style="font-size:12.5px;font-weight:700;color:var(--text-primary);white-space:nowrap;">${esc(metricText)}</td>
                              <td style="white-space:nowrap;">
                                <span class="badge ${att.scorePct >= 65 ? 'badge-lime' : 'badge-primary'}" style="font-size:12px;padding:4px 10px;">
                                  ${esc(att.overallLabel)}
                                </span>
                              </td>
                              <td style="text-align:right;white-space:nowrap;">
                                <span class="results-row-action">Tahlil →</span>
                              </td>
                            </tr>
                          `;
                        })
                        .join('')}
                    </tbody>
                  </table>
                </div>
              `
              : `
                <div style="padding:40px;text-align:center;">
                  <div style="font-size:32px;margin-bottom:8px;">📊</div>
                  <strong style="display:block;font-size:var(--text-md);margin-bottom:4px;">Hali ishlangan testlar yo‘q</strong>
                  <p style="font-size:var(--text-xs);color:var(--text-secondary);margin:0 0 16px;">
                    Imtihonlar markazidan birorta sinov testini topshiring — barcha javoblar tahlili shu yerda saqlanadi.
                  </p>
                  <button type="button" class="btn btn-primary btn-sm" id="results-empty-go-hub">Imtihon tanlash →</button>
                </div>
              `
          }
        </section>
      </div>
    `;

    document.getElementById('results-empty-go-hub')?.addEventListener('click', () => {
      screenMode = 'hub';
      renderExamsRoute(container);
    });
    container.querySelectorAll('[data-res-tab]').forEach((btn) => {
      btn.addEventListener('click', () => {
        resultsFilter = btn.dataset.resTab;
        renderResultsList(container);
      });
    });
    container.querySelectorAll('[data-open-attempt-analysis]').forEach((el) => {
      el.addEventListener('click', (e) => {
        e.stopPropagation();
        const found = allAttempts.find((a) => a.id === el.dataset.openAttemptAnalysis);
        if (found) {
          // CEFR Reading uchun to'liq oynali Split-Screen + Matndagi dalil (evidence) tahlil rejimini ochamiz!
          if (
            App.cefrReading &&
            App.cefrReading.openReview &&
            (found.cefrSkill === 'reading' || /CEFR Reading/i.test(found.examTitle || ''))
          ) {
            App.cefrReading.openReview(container, found, () => {
              screenMode = 'results_list';
              renderExamsRoute(container);
            });
            return;
          }
          // IELTS Reading uchun to'liq oynali Split-Screen + Matndagi dalil tahlil rejimini ochamiz!
          if (
            App.ieltsReading &&
            App.ieltsReading.openReview &&
            (found.ieltsSkill === 'reading' || /IELTS.*Reading/i.test(found.examTitle || ''))
          ) {
            App.ieltsReading.openReview(container, found, () => {
              screenMode = 'results_list';
              renderExamsRoute(container);
            });
            return;
          }
          currentResult = found;
          currentResult._revFilter = 'all';
          screenMode = 'result';
          renderExamsRoute(container);
        }
      });
    });
  }

  function renderExamsRoute(container) {
    if (screenMode === 'results_list') {
      renderResultsList(container);
      return;
    }
    if (screenMode === 'library') {
      renderExamLibrary(container);
      return;
    }
    if (screenMode === 'taking') {
      renderTaking(container);
      return;
    }
    if (screenMode === 'result') {
      renderResult(container);
      return;
    }
    renderHub(container);
  }

  function openResultByAttempt(attemptId) {
    const found = (App.store.state.examAttempts || []).find((a) => a.id === attemptId);
    if (found) {
      currentResult = found;
      screenMode = 'result';
      App.router.navigate('exams');
    }
  }

  // Yon menyu uchun: joriy ko'rinish, til belgisi va ko'rinishni ochish
  function getView() {
    return { mode: screenMode, lang: examLangFilter };
  }

  function getFlagSvg(lang) {
    return FLAG_SVGS[lang] || '';
  }

  // Test o'rtasida boshqa sahifaga o'tilsa taymer, audio va mikrofonni to'xtatamiz
  function cleanupActivity() {
    stopExamTimer();
    stopListeningTTS();
    cleanupSpkRecorder();
    ['ieltsListening', 'ieltsReading', 'ieltsWriting', 'ieltsSpeaking', 'cefrListening', 'cefrReading', 'cefrWriting', 'cefrSpeaking', 'cefrFullMock'].forEach((k) => {
      if (App[k] && App[k].cleanupAll) {
        try { App[k].cleanupAll(); } catch (e) {}
      }
    });
  }

  function openView(view) {
    cleanupActivity();
    if (view.type === 'results') {
      screenMode = 'results_list';
    } else {
      screenMode = 'hub';
      examLangFilter = view.lang || 'Barchasi';
    }
    App.router.navigate('exams');
  }

  App.exams = { renderExamsRoute, openResultByAttempt, getView, getFlagSvg, openView, cleanupActivity };
  App.router.registerRoute('exams', renderExamsRoute);
})(window.EduSphere = window.EduSphere || {});
