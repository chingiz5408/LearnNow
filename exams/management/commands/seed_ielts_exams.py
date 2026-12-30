from django.core.management.base import BaseCommand

from exams.models import Exam, ExamSection, Question


class Command(BaseCommand):
    help = "Rasmiy IELTS Academic Listening (3 ta test, har biri 4 Part / 40 savol) imtihonlarini bazaga yuklaydi."

    def handle(self, *args, **options):
        self._seed_listening_1()
        self._seed_listening_2()
        self._seed_listening_3()
        self._seed_reading_1()
        self._seed_reading_2()
        self._seed_reading_3()
        self._seed_writing_all()
        self._seed_speaking_all()
        self._seed_full_mocks()
        self.stdout.write(
            self.style.SUCCESS(
                "IELTS Listening (3×40), Reading (3×40), Writing (3×2), Speaking (3×3) va Full Mock (3×4 bosqich) bazaga yuklandi!"
            )
        )

    def _upsert_q(self, section, order_no, q_type, prompt, payload, points=1):
        Question.objects.update_or_create(
            section=section,
            order_no=order_no,
            defaults={
                'q_type': q_type,
                'prompt': prompt,
                'payload_json': payload,
                'points': points,
            },
        )

    def _seed_listening_1(self):
        exam, _ = Exam.objects.update_or_create(
            id='ielts-listening-1',
            defaults={
                'slug': 'ielts-listening-1',
                'title': 'IELTS Academic Listening — Test 1 (40 savol)',
                'exam_family': Exam.ExamFamily.IELTS,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'Band 4.0 – 9.0',
                'language': 'english',
                'description': 'Rasmiy IELTS Listening (4 Part, 40 savol, 32 daq, 1× audio): Westgate Sports Club, Greenfield Park Map, Urban Micro-Forests va Marine Bioluminescence.',
                'duration_minutes': 32,
                'is_active': True,
                'sort_order': 2,
                'meta_json': {'badge': '40 savol • 32 daq', 'skill': 'listening'},
            },
        )

        # Part 1: Q1-10
        p1, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=1,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 1 — Westgate Community Sports Club (Q1–10)',
                'duration_minutes': 8,
                'instructions': 'Complete the registration form (Q1–10). Write ONE WORD AND/OR A NUMBER. You will hear the recording ONCE ONLY.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'audio_script': (
                        'Part One. Questions one to ten. Receptionist: Good morning, Westgate Community Sports Club, how can I help you? '
                        'Caller: Hi, I would like to register for a membership, please. Receptionist: Certainly! Could I take your surname first? '
                        'Caller: Yes, it is Henderson, spelled H E N D E R S O N. Receptionist: Thank you, Ms. Henderson. And your street address? '
                        'Caller: I live at forty-eight Maple Road. Receptionist: Great, and what is your postcode? Caller: It is WG4 8LP. '
                        'Receptionist: Now, which membership package are you interested in? We have Bronze, Silver, and Gold. '
                        'Caller: I mainly want access to the swimming pool and fitness studio, so Silver sounds ideal. '
                        'Receptionist: Do you prefer morning or evening classes? Caller: Evening sessions suit me best, especially on Tuesdays. '
                        'Receptionist: We have a popular yoga class every Tuesday at seven thirty. Would you like to add a locker? It costs only six pounds per month. '
                        'Caller: Yes, please! Receptionist: Do you have any medical conditions we should note? Caller: Just mild asthma, nothing serious. '
                        'Receptionist: And finally, how did you hear about Westgate Club? Caller: A colleague at my office recommended it.'
                    ),
                },
            },
        )
        for idx, before, after, accepted in [
            (1, 'Applicant’s surname: Ms.', '', ['henderson']),
            (2, 'Street address: 48', 'Road.', ['maple']),
            (3, 'Postcode: WG4', '', ['8lp']),
            (4, 'Chosen membership package:', 'tier.', ['silver']),
            (5, 'Main facilities wanted: swimming pool and', 'studio.', ['fitness']),
            (6, 'Preferred day for classes: every', 'evening.', ['tuesday', 'tuesdays']),
            (7, 'Class she plans to attend:', 'at 7:30 PM.', ['yoga']),
            (8, 'Monthly locker fee: £', 'per month.', ['6', 'six']),
            (9, 'Medical note: mild', '.', ['asthma']),
            (10, 'Heard about the club from a', 'at work.', ['colleague']),
        ]:
            self._upsert_q(p1, idx, Question.QuestionType.GAP_FILL, f'Q{idx}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        # Part 2: Q11-20 (5 MCQ + 5 Map)
        p2, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=2,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 2 — Greenfield Heritage Park (Q11–20)',
                'duration_minutes': 8,
                'instructions': 'Answer Q11–15 (A–C) and label the park map for Q16–20 (A–G). Recording plays ONCE ONLY.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'map_id': 'greenfield_park',
                    'audio_script': (
                        'Part Two. Questions eleven to twenty. Welcome everyone to Greenfield Heritage Park! '
                        'Originally opened as a private botanical estate in eighteen ninety-two, the park was donated to the city in nineteen fifty-four so local families could enjoy its historic gardens free of charge. '
                        'Our main gates stay open daily until seven thirty in the evening during summer months. '
                        'An electric shuttle bus departs every twenty minutes from the visitor gate and stops at all major viewpoints. '
                        'Holders of a student ID receive a fifteen percent discount at the Lakeview Cafe. '
                        'Our annual pass is the best value because it also includes free parking on weekends. '
                        'Now, please look at your park map. Starting from the South Gate at the bottom, walk straight up the Main Path toward the Central Fountain. '
                        'Immediately to your left in the bottom-left corner is the Sculpture Garden. '
                        'If you continue north past the Sculpture Garden along the west side, that open green area on the middle-left is the Picnic Meadow. '
                        'Now look to the right of the South Gate in the bottom-right corner—that building is our Gift Shop. '
                        'Moving up to the top-left corner overlooking the river, you will find the Birdwatching Tower. '
                        'Finally, in the top-right corner beside the pine woods is the Historic Greenhouse.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q11. When was Greenfield Park first donated to the public?', ['In 1892', 'In 1954', 'In 1974'], 1),
            (2, 'Q12. What time do the main park gates close in summer?', ['At 7:30 PM', 'At 6:00 PM', 'At 8:30 PM'], 0),
            (3, 'Q13. How often does the electric shuttle bus leave the visitor gate?', ['Every 10 minutes', 'Every 15 minutes', 'Every 20 minutes'], 2),
            (4, 'Q14. Who is eligible for a 15% discount at Lakeview Café?', ['Visitors showing a student ID', 'Anyone arriving before noon', 'Bicycle riders only'], 0),
            (5, 'Q15. What extra benefit is included in the annual family pass?', ['Free guided boat tours', 'Free weekend parking', 'Complimentary lunch vouchers'], 1),
        ]:
            self._upsert_q(p2, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        letters_ag = list('ABCDEFG')
        for idx, prompt, ans in [
            (6, 'Q16. [Map] Sculpture Garden', 'D'),
            (7, 'Q17. [Map] Picnic Meadow', 'B'),
            (8, 'Q18. [Map] Gift Shop', 'G'),
            (9, 'Q19. [Map] Birdwatching Tower', 'E'),
            (10, 'Q20. [Map] Historic Greenhouse', 'A'),
        ]:
            self._upsert_q(p2, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ag, 'correct_index': letters_ag.index(ans), 'display': 'select'})

        # Part 3: Q21-30 (5 MCQ + 5 Matching)
        p3, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=3,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 3 — Urban Micro-Forests Research (Q21–30)',
                'duration_minutes': 8,
                'instructions': 'Answer Q21–25 (A–C) and match features A–G to the 5 city sites (Q26–30).',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'headings_title': 'Site Features (A – G)',
                    'headings': [
                        {'letter': 'A', 'text': 'Uses recycled rainwater barrels for irrigation'},
                        {'letter': 'B', 'text': 'Planted entirely by local schoolchildren'},
                        {'letter': 'C', 'text': 'Needed wood-chip mulch to solve soil dryness'},
                        {'letter': 'D', 'text': 'Noticeably reduced nearby traffic noise'},
                        {'letter': 'E', 'text': 'Became a popular outdoor reading area with benches'},
                        {'letter': 'F', 'text': 'Was closed permanently due to road construction'},
                        {'letter': 'G', 'text': 'Funded by an international wildlife charity'},
                    ],
                    'audio_script': (
                        'Part Three. Questions twenty-one to thirty. Tutor: Liam and Maya, how is your urban micro-forests dissertation progressing? '
                        'Maya: Really well! We originally planned to compare twelve European cities, but you advised narrowing the scope, so we focused on five local neighborhood plots instead. '
                        'Liam: For data collection, we measured soil temperature and bird species every fortnight rather than relying solely on satellite images. '
                        'Tutor: What surprised you most in your findings? Maya: Honestly, how rapidly biodiversity rebounded—even tiny plots attracted twenty native insect species within eighteen months. '
                        'Liam: Our biggest challenge was getting reliable funding records from local councils, as several documents were incomplete. '
                        'Tutor: Before next Friday’s seminar, I recommend adding a short cost-benefit chart so the panel can immediately see maintenance savings. '
                        'Now let us review the five sites. First, Riverside Plot stood out because local schoolchildren planted every sapling there. '
                        'Second, Station Square impressed us by reducing nearby traffic noise by nearly five decibels. '
                        'Third, Old Mill Yard was unique for using recycled rainwater barrels for irrigation. '
                        'Fourth, Eastgate Corner became a popular outdoor reading space after benches were added. '
                        'Finally, North Park Strip suffered initial soil dryness until wood-chip mulch was applied.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q21. Why did Liam and Maya narrow their project to five local plots?', ['They ran out of travel budget', 'Their tutor advised a more focused scope', 'European data was unavailable in English'], 1),
            (2, 'Q22. How did the students collect their main environmental data?', ['By conducting fortnightly on-site measurements', 'By using satellite photos exclusively', 'By interviewing park visitors online'], 0),
            (3, 'Q23. What surprised Maya the most about the micro-forests?', ['How expensive the saplings were', 'How slowly the trees grew in winter', 'How quickly native insect biodiversity recovered'], 2),
            (4, 'Q24. What was the students’ biggest research difficulty?', ['Incomplete funding records from local councils', 'Broken temperature sensors', 'Unfavorable spring weather'], 0),
            (5, 'Q25. What does the tutor suggest adding before Friday’s seminar?', ['More photographs of insects', 'A short cost-benefit chart', 'A longer historical introduction'], 1),
        ]:
            self._upsert_q(p3, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        for idx, prompt, ans in [
            (6, 'Q26. [Matching] Riverside Plot', 'B'),
            (7, 'Q27. [Matching] Station Square', 'D'),
            (8, 'Q28. [Matching] Old Mill Yard', 'A'),
            (9, 'Q29. [Matching] Eastgate Corner', 'E'),
            (10, 'Q30. [Matching] North Park Strip', 'C'),
        ]:
            self._upsert_q(p3, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ag, 'correct_index': letters_ag.index(ans), 'display': 'select'})

        # Part 4: Q31-40
        p4, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=4,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 4 — Bioluminescence in Marine Life (Q31–40)',
                'duration_minutes': 8,
                'instructions': 'Complete the lecture notes (Q31–40). Write ONE WORD ONLY for each answer.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'audio_script': (
                        'Part Four. Questions thirty-one to forty. Today’s marine biology lecture explores bioluminescence—the ability of living organisms to produce their own light. '
                        'Unlike ordinary light bulbs, which waste energy as heat, biological light is a cold chemical reaction. '
                        'It occurs when a molecule called luciferin reacts with oxygen inside specialized cells. '
                        'Because sunlight cannot penetrate below two hundred meters, most ocean glow appears in blue wavelengths, which travel farthest through clear seawater. '
                        'First, predators such as the anglerfish dangle a glowing lure to attract curious prey in pitch darkness. '
                        'Second, certain squids release a bright cloud of luminous fluid to confuse attackers while escaping. '
                        'Third, hatchetfish use counter-illumination along their bellies to match faint light from above, making their shadow invisible to hunters below. '
                        'Beyond ecology, researchers insert glowing proteins from jellyfish into laboratory cells to track tumor growth in real time. '
                        'Engineers are also studying glowing bacteria to design sustainable street lamps that require zero electricity.'
                    ),
                },
            },
        )
        for idx, qnum, before, after, accepted in [
            (1, 31, 'Unlike bulbs, biological light produces almost no wasted', '.', ['heat']),
            (2, 32, 'The light reaction occurs when luciferin mixes with', '.', ['oxygen']),
            (3, 33, 'Sunlight cannot reach deeper than 200', '.', ['meters', 'metres']),
            (4, 34, 'Most marine glow appears in', 'wavelengths that travel farthest.', ['blue']),
            (5, 35, 'Anglerfish use a glowing lure to attract', 'in darkness.', ['prey']),
            (6, 36, 'Some squids release glowing fluid to confuse', '.', ['attackers', 'predators']),
            (7, 37, 'Hatchetfish glow underneath to hide their', 'from hunters below.', ['shadow']),
            (8, 38, 'Glowing proteins from', 'are used in medical cell tracking.', ['jellyfish']),
            (9, 39, 'Engineers study glowing', 'to create eco-friendly street lights.', ['bacteria']),
            (10, 40, 'Future biological lamps could operate without any', '.', ['electricity']),
        ]:
            self._upsert_q(p4, idx, Question.QuestionType.GAP_FILL, f'Q{qnum}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

    def _seed_listening_2(self):
        exam, _ = Exam.objects.update_or_create(
            id='ielts-listening-2',
            defaults={
                'slug': 'ielts-listening-2',
                'title': 'IELTS Academic Listening — Test 2 (40 savol)',
                'exam_family': Exam.ExamFamily.IELTS,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'Band 4.0 – 9.0',
                'language': 'english',
                'description': 'Rasmiy IELTS Listening (4 Part, 40 savol, 32 daq, 1× audio): Riverside Bike Rental, Maritime Park Map, Packaging Study va History of Salt Trade.',
                'duration_minutes': 32,
                'is_active': True,
                'sort_order': 3,
                'meta_json': {'badge': '40 savol • 32 daq', 'skill': 'listening'},
            },
        )

        # Part 1: Q1-10
        p1, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=1,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 1 — Riverside Bicycle Rental (Q1–10)',
                'duration_minutes': 8,
                'instructions': 'Complete the booking form (Q1–10). Write ONE WORD AND/OR A NUMBER. Recording plays ONCE ONLY.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'audio_script': (
                        'Part One. Questions one to ten. Staff: Hello, Riverside Bicycle Rental, how can I help? '
                        'Customer: Hi, I would like to book two bicycles for Saturday morning. Staff: Sure! May I have your surname? '
                        'Customer: It is Bennett, B E N N E T T. Staff: And what hotel are you staying at? Customer: The Cedar Hotel on Bridge Street. '
                        'Staff: Which type of bike would you prefer? We have city, mountain, and electric models. '
                        'Customer: We plan to ride along the river trail, so electric bikes would be great. '
                        'Staff: That costs twenty-four pounds per bike for a full day. Would you like helmets and a basket? '
                        'Customer: Helmets are free, right? Yes, and adding a front basket is only three pounds extra. Customer: Let us add a basket! '
                        'Staff: What time will you pick them up? Customer: Around nine thirty. '
                        'Staff: Great, please bring your driving licence as a security deposit, and we will also give you a free printed map of the valley.'
                    ),
                },
            },
        )
        for idx, before, after, accepted in [
            (1, 'Customer surname:', '', ['bennett']),
            (2, 'Booking day:', 'morning.', ['saturday']),
            (3, 'Hotel name: The', 'Hotel.', ['cedar']),
            (4, 'Street name:', 'Street.', ['bridge']),
            (5, 'Chosen bike type:', 'bikes.', ['electric']),
            (6, 'Full-day rental price: £', 'per bike.', ['24', 'twenty-four']),
            (7, 'Extra accessory added: front', '.', ['basket']),
            (8, 'Accessory fee: £', '.', ['3', 'three']),
            (9, 'Pick-up time: 9:', 'AM.', ['30', 'thirty']),
            (10, 'Free item included: printed', 'of the valley.', ['map']),
        ]:
            self._upsert_q(p1, idx, Question.QuestionType.GAP_FILL, f'Q{idx}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        # Part 2: Q11-20
        p2, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=2,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 2 — Coastal Wildlife Reserve (Q11–20)',
                'duration_minutes': 8,
                'instructions': 'Answer Q11–15 (A–C) and label the reserve map for Q16–20 (A–G). Recording plays ONCE ONLY.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'map_id': 'greenfield_park',
                    'audio_script': (
                        'Part Two. Questions eleven to twenty. Good afternoon and welcome to Oakbay Wildlife Reserve! '
                        'Established in nineteen eighty-five, the reserve protects over three hundred species of coastal birds. '
                        'Guided ranger walks start every hour on the hour from the main visitor deck. '
                        'Visitors are asked not to bring dogs onto the trails so nesting birds remain undisturbed. '
                        'The outdoor photography hide is open year-round and completely free with your entry ticket. '
                        'On rainy afternoons, families enjoy our interactive ocean cinema showing twenty-minute documentaries. '
                        'Now look at your reserve map. Entering from the South Gate, look to the bottom-right corner—that is our Visitor Centre. '
                        'Walking north along the east side, the middle-right area is the Seal Viewing Deck. '
                        'Up in the top-right corner beside the pine woods is the Ranger Station. '
                        'Directly across in the top-center is the Butterfly Dome. '
                        'And in the bottom-left corner near the entrance is the Bicycle Parking Area.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q11. When was Oakbay Wildlife Reserve established?', ['In 1975', 'In 1985', 'In 1995'], 1),
            (2, 'Q12. How often do guided ranger walks depart?', ['Every 30 minutes', 'Every hour', 'Twice a day'], 1),
            (3, 'Q13. Why are dogs not permitted on the trails?', ['To protect nesting birds', 'Because of narrow bridges', 'Due to high temperatures'], 0),
            (4, 'Q14. What is the cost of using the photography hide?', ['£5 per hour', 'Free with entry ticket', 'Members only'], 1),
            (5, 'Q15. How long are the documentaries at the ocean cinema?', ['10 minutes', '20 minutes', '45 minutes'], 1),
        ]:
            self._upsert_q(p2, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        letters_ag = list('ABCDEFG')
        for idx, prompt, ans in [
            (6, 'Q16. [Map] Visitor Centre', 'G'),
            (7, 'Q17. [Map] Seal Viewing Deck', 'F'),
            (8, 'Q18. [Map] Ranger Station', 'A'),
            (9, 'Q19. [Map] Butterfly Dome', 'C'),
            (10, 'Q20. [Map] Bicycle Parking Area', 'D'),
        ]:
            self._upsert_q(p2, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ag, 'correct_index': letters_ag.index(ans), 'display': 'select'})

        # Part 3: Q21-30
        p3, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=3,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 3 — Sustainable Packaging Study (Q21–30)',
                'duration_minutes': 8,
                'instructions': 'Answer Q21–25 (A–C) and match each material (Q26–30) to feature A–G.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'headings_title': 'Material Features (A – G)',
                    'headings': [
                        {'letter': 'A', 'text': 'Dissolves safely in warm water within minutes'},
                        {'letter': 'B', 'text': 'Made from agricultural straw waste'},
                        {'letter': 'C', 'text': 'Grown from mushroom roots to cushion fragile electronics'},
                        {'letter': 'D', 'text': 'Heavier to transport than plastic alternatives'},
                        {'letter': 'E', 'text': 'Requires industrial heat to break down properly'},
                        {'letter': 'F', 'text': 'Cannot be used for cold beverages'},
                        {'letter': 'G', 'text': 'Banned in European supermarkets'},
                    ],
                    'audio_script': (
                        'Part Three. Questions twenty-one to thirty. Omar and Elena are reviewing their packaging dissertation with Dr. Patel. '
                        'Elena: We surveyed four hundred supermarket shoppers to see whether eco-labels actually influence buying habits. '
                        'Omar: Over seventy percent said they preferred paper wraps, yet only thirty percent were willing to pay extra for them. '
                        'Dr. Patel: Did you test durability in humid storage? Elena: Yes, that was our main laboratory surprise—several starch bags tore easily after forty-eight hours of moisture. '
                        'Dr. Patel: Make sure you include a clear recommendation for small cafés in your final chapter. '
                        'Now let us summarize the five materials. First, Seaweed Film dissolves safely in warm water within minutes. '
                        'Second, Mycelium Foam is grown from mushroom roots to cushion fragile electronics. '
                        'Third, Wheat-Pulp Trays are made from agricultural straw waste. '
                        'Fourth, Glass Jars are infinitely recyclable but heavier to transport than plastic alternatives. '
                        'Fifth, PLA Bioplastic looks clear like normal plastic yet requires industrial heat to break down properly.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q21. How many supermarket shoppers did Omar and Elena survey?', ['100', '400', '700'], 1),
            (2, 'Q22. What percentage of shoppers were willing to pay extra for eco-packaging?', ['30%', '50%', '70%'], 0),
            (3, 'Q23. What surprised the students during laboratory humidity testing?', ['Glass cracked in cold air', 'Starch bags tore easily after 48 hours', 'Paper lasted longer than metal'], 1),
            (4, 'Q24. What does Dr. Patel advise adding to the final chapter?', ['More chemical formulas', 'A recommendation for small cafés', 'A history of glassmaking'], 1),
            (5, 'Q25. Which material is described as infinitely recyclable?', ['Seaweed film', 'Glass jars', 'PLA bioplastic'], 1),
        ]:
            self._upsert_q(p3, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        for idx, prompt, ans in [
            (6, 'Q26. [Matching] Seaweed Film', 'A'),
            (7, 'Q27. [Matching] Mycelium Foam', 'C'),
            (8, 'Q28. [Matching] Wheat-Pulp Trays', 'B'),
            (9, 'Q29. [Matching] Glass Jars', 'D'),
            (10, 'Q30. [Matching] PLA Bioplastic', 'E'),
        ]:
            self._upsert_q(p3, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ag, 'correct_index': letters_ag.index(ans), 'display': 'select'})

        # Part 4: Q31-40
        p4, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=4,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 4 — The Ancient Salt Trade (Q31–40)',
                'duration_minutes': 8,
                'instructions': 'Complete the history lecture notes (Q31–40). Write ONE WORD ONLY.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'audio_script': (
                        'Part Four. Questions thirty-one to forty. Welcome to today’s economic history lecture on the global salt trade. '
                        'Long before modern refrigerators existed, salt was vital because it preserved meat and fish for winter months. '
                        'In ancient Rome, soldiers were sometimes paid an allowance to buy salt, giving rise to the English word salary. '
                        'Across West Africa, desert caravans carried massive salt slabs by camel from Saharan mines to bustling markets in Timbuktu, where salt was traded for gold. '
                        'In Europe, coastal towns such as Venice grew wealthy by evaporating shallow seawater in sunny ponds. '
                        'Governments frequently imposed heavy taxes on salt because every household needed it daily. '
                        'In medieval China, engineers drilled deep bamboo wells to pump salty brine from underground reservoirs. '
                        'Today, only a small fraction of global salt production is used in cooking; most is consumed by the chemical industry and for melting winter ice on highways.'
                    ),
                },
            },
        )
        for idx, qnum, before, after, accepted in [
            (1, 31, 'Before refrigerators, salt was essential to preserve meat and', '.', ['fish']),
            (2, 32, 'Roman soldiers’ salt allowance inspired the English word', '.', ['salary']),
            (3, 33, 'Saharan salt slabs were carried across the desert by', '.', ['camel', 'camels']),
            (4, 34, 'In Timbuktu, salt was commonly traded for', '.', ['gold']),
            (5, 35, 'Venice produced salt by evaporating shallow', 'in sunny ponds.', ['seawater', 'water']),
            (6, 36, 'Governments collected heavy', 'on salt sales.', ['taxes', 'tax']),
            (7, 37, 'Medieval Chinese engineers drilled deep', 'wells for brine.', ['bamboo']),
            (8, 38, 'Only a small share of modern salt is used in', '.', ['cooking']),
            (9, 39, 'Most salt today goes to the', 'industry.', ['chemical']),
            (10, 40, 'Salt is also spread on winter highways to melt', '.', ['ice']),
        ]:
            self._upsert_q(p4, idx, Question.QuestionType.GAP_FILL, f'Q{qnum}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

    def _seed_listening_3(self):
        exam, _ = Exam.objects.update_or_create(
            id='ielts-listening-3',
            defaults={
                'slug': 'ielts-listening-3',
                'title': 'IELTS Academic Listening — Test 3 (40 savol)',
                'exam_family': Exam.ExamFamily.IELTS,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'Band 4.0 – 9.0',
                'language': 'english',
                'description': 'Rasmiy IELTS Listening (4 Part, 40 savol, 32 daq, 1× audio): Maple Hostel Booking, Hillside Adventure Park Map, Sleep Study va Ancient Roman Concrete.',
                'duration_minutes': 32,
                'is_active': True,
                'sort_order': 4,
                'meta_json': {'badge': '40 savol • 32 daq', 'skill': 'listening'},
            },
        )

        # Part 1: Q1-10
        p1, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=1,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 1 — Maple Youth Hostel Booking (Q1–10)',
                'duration_minutes': 8,
                'instructions': 'Complete the hostel booking form (Q1–10). Write ONE WORD AND/OR A NUMBER. Recording plays ONCE ONLY.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'audio_script': (
                        'Part One. Questions one to ten. Receptionist: Maple Youth Hostel, good afternoon! '
                        'Guest: Hi, I would like to reserve a private twin room for three nights starting on the fourteenth of July. '
                        'Receptionist: Let me check... yes, we have a room on the second floor overlooking the garden. May I take your surname? '
                        'Guest: Sure, it is Patel, P A T E L. Receptionist: And your nationality? Guest: Canadian. '
                        'Receptionist: The room rate is forty-five pounds per night, including continental breakfast and high-speed Wi-Fi. '
                        'Guest: Do you have a guest kitchen? Receptionist: Yes, it stays open until eleven PM. '
                        'Guest: Wonderful! Could you also arrange an airport shuttle? Receptionist: Certainly, the shuttle costs twelve pounds per person. '
                        'Guest: One last thing—I have a peanut allergy, so could you inform the breakfast staff? Receptionist: Absolutely, noted!'
                    ),
                },
            },
        )
        for idx, before, after, accepted in [
            (1, 'Guest surname:', '', ['patel']),
            (2, 'Nationality:', '', ['canadian']),
            (3, 'Check-in date: 14th of', '.', ['july']),
            (4, 'Length of stay:', 'nights.', ['3', 'three']),
            (5, 'Room floor: The', 'floor.', ['second', '2nd', '2']),
            (6, 'Room view: Overlooking the', '.', ['garden']),
            (7, 'Nightly rate: £', 'including breakfast.', ['45', 'forty-five']),
            (8, 'Guest kitchen closes at', 'PM.', ['11', 'eleven']),
            (9, 'Airport shuttle cost: £', 'per person.', ['12', 'twelve']),
            (10, 'Dietary note:', 'allergy.', ['peanut', 'peanuts']),
        ]:
            self._upsert_q(p1, idx, Question.QuestionType.GAP_FILL, f'Q{idx}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        # Part 2: Q11-20
        p2, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=2,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 2 — Hillside Adventure Park (Q11–20)',
                'duration_minutes': 8,
                'instructions': 'Answer Q11–15 (A–C) and label the park map for Q16–20 (A–G). Recording plays ONCE ONLY.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'map_id': 'greenfield_park',
                    'audio_script': (
                        'Part Two. Questions eleven to twenty. Welcome to Hillside Adventure Park! '
                        'All climbing and zip-line participants must attend a ten-minute safety briefing before strapping on a harness. '
                        'For safety reasons, open-toed sandals are not allowed on any treetop course; closed trainers are required. '
                        'Our junior climbing zone is specially designed for children aged six to eleven. '
                        'Lockers near the ticket booth are operated with a refundable one-pound coin. '
                        'Groups of ten or more visitors receive a twenty percent discount when booking online. '
                        'Now let us check the map. From the South Gate, look to the top-left corner overlooking the river—that is the Kayak Launch. '
                        'Below it on the middle-left is the Archery Range. '
                        'In the top-center is the Climbing Wall. '
                        'On the middle-right across from the Central Fountain is the First Aid Post. '
                        'And in the bottom-left corner is the Equipment Hire Desk.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q11. How long is the mandatory safety briefing?', ['5 minutes', '10 minutes', '20 minutes'], 1),
            (2, 'Q12. What footwear is required on treetop courses?', ['Closed trainers', 'Rubber sandals', 'Hiking boots only'], 0),
            (3, 'Q13. Which age group is the junior climbing zone for?', ['3 to 5', '6 to 11', '12 to 16'], 1),
            (4, 'Q14. How do the lockers operate?', ['Mobile app QR code', 'Refundable £1 coin', 'Free with wristband'], 1),
            (5, 'Q15. What discount is offered for online groups of 10 or more?', ['10%', '20%', '30%'], 1),
        ]:
            self._upsert_q(p2, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        letters_ag = list('ABCDEFG')
        for idx, prompt, ans in [
            (6, 'Q16. [Map] Kayak Launch', 'E'),
            (7, 'Q17. [Map] Archery Range', 'B'),
            (8, 'Q18. [Map] Climbing Wall', 'C'),
            (9, 'Q19. [Map] First Aid Post', 'F'),
            (10, 'Q20. [Map] Equipment Hire Desk', 'D'),
        ]:
            self._upsert_q(p2, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ag, 'correct_index': letters_ag.index(ans), 'display': 'select'})

        # Part 3: Q21-30
        p3, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=3,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 3 — Memory & Study Techniques Seminar (Q21–30)',
                'duration_minutes': 8,
                'instructions': 'Answer Q21–25 (A–C) and match each study technique (Q26–30) to finding A–G.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'headings_title': 'Research Findings (A – G)',
                    'headings': [
                        {'letter': 'A', 'text': 'Best for long-term retention over several weeks'},
                        {'letter': 'B', 'text': 'Gives a false sense of mastery with low exam gains'},
                        {'letter': 'C', 'text': 'Helps students spot gaps by teaching the concept aloud'},
                        {'letter': 'D', 'text': 'Works best when mixing different problem types in one session'},
                        {'letter': 'E', 'text': 'Improves visual recall for complex timelines and diagrams'},
                        {'letter': 'F', 'text': 'Only useful for mathematics'},
                        {'letter': 'G', 'text': 'Requires expensive lab software'},
                    ],
                    'audio_script': (
                        'Part Three. Questions twenty-one to thirty. Chloe and Daniel discuss their cognitive psychology experiment with Professor Green. '
                        'Chloe: We recruited sixty first-year undergraduates and split them into five study groups for two weeks. '
                        'Daniel: Every participant took the same surprise recall quiz seven days after studying. '
                        'Professor Green: What was the clearest takeaway? Chloe: Passive re-reading felt easiest to students, yet produced the lowest quiz scores! '
                        'Daniel: We also noticed students who slept fewer than six hours scored nearly twenty-five percent lower regardless of method. '
                        'Professor Green: Excellent—remember to explain how you randomized the groups in your methodology section. '
                        'Let us summarize the five methods. First, Spaced Repetition proved best for long-term retention over several weeks. '
                        'Second, Highlighting gave a false sense of mastery with low exam gains. '
                        'Third, the Feynman Method helped students spot gaps by teaching the concept aloud. '
                        'Fourth, Interleaving worked best when mixing different problem types in one session. '
                        'Fifth, Mind Mapping improved visual recall for complex timelines and diagrams.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q21. How many undergraduates took part in the study?', ['30', '60', '120'], 1),
            (2, 'Q22. When did participants take the surprise recall quiz?', ['The same evening', 'Seven days later', 'One month later'], 1),
            (3, 'Q23. Which method gave the lowest quiz scores despite feeling easy?', ['Spaced repetition', 'Passive re-reading', 'Mind mapping'], 1),
            (4, 'Q24. How did sleeping under six hours affect quiz scores?', ['Scores dropped by nearly 25%', 'It had no measurable effect', 'Scores improved slightly'], 0),
            (5, 'Q25. What does Professor Green ask them to clarify in the methodology?', ['The room temperature', 'How groups were randomized', 'The textbook prices'], 1),
        ]:
            self._upsert_q(p3, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        for idx, prompt, ans in [
            (6, 'Q26. [Matching] Spaced Repetition', 'A'),
            (7, 'Q27. [Matching] Highlighting', 'B'),
            (8, 'Q28. [Matching] Feynman Method', 'C'),
            (9, 'Q29. [Matching] Interleaving', 'D'),
            (10, 'Q30. [Matching] Mind Mapping', 'E'),
        ]:
            self._upsert_q(p3, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ag, 'correct_index': letters_ag.index(ans), 'display': 'select'})

        # Part 4: Q31-40
        p4, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=4,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 4 — Ancient Roman Concrete Engineering (Q31–40)',
                'duration_minutes': 8,
                'instructions': 'Complete the engineering lecture notes (Q31–40). Write ONE WORD ONLY.',
                'config_json': {
                    'tts_lang': 'en-GB',
                    'audio_repeats': 1,
                    'audio_script': (
                        'Part Four. Questions thirty-one to forty. Today’s civil engineering lecture asks why ancient Roman harbors still stand after two thousand years while modern concrete often crumbles within decades. '
                        'The secret lies in the Roman recipe: builders mixed lime with volcanic ash gathered near Naples. '
                        'When seawater seeped into underwater walls, it triggered a chemical reaction that grew interlocking crystals, making the structure even stronger over time. '
                        'Recent microscope scans also revealed tiny white lime chunks that researchers once dismissed as poor mixing. '
                        'In fact, whenever small cracks form, rainwater dissolves those lime pockets and automatically seals the gap—a process called self-healing. '
                        'Modern Portland cement relies on steel bars for reinforcement, which rust when exposed to salt and moisture. '
                        'Furthermore, manufacturing modern cement generates roughly eight percent of global carbon emissions. '
                        'Civil engineers hope reviving Roman formulas will extend bridge lifespans and dramatically cut industrial pollution.'
                    ),
                },
            },
        )
        for idx, qnum, before, after, accepted in [
            (1, 31, 'Roman harbors have survived for more than two thousand', '.', ['years']),
            (2, 32, 'Roman builders mixed lime with volcanic', '.', ['ash']),
            (3, 33, 'Seawater reactions grew interlocking', 'inside walls.', ['crystals']),
            (4, 34, 'Microscopes found tiny white', 'chunks in the concrete.', ['lime']),
            (5, 35, 'When cracks appear,', 'dissolves lime to seal the gap.', ['rainwater', 'water']),
            (6, 36, 'Modern concrete uses', 'bars for reinforcement.', ['steel']),
            (7, 37, 'Steel reinforcement tends to', 'when exposed to salt.', ['rust']),
            (8, 38, 'Modern cement causes about 8% of global', 'emissions.', ['carbon']),
            (9, 39, 'Reviving Roman concrete could lengthen', 'lifespans.', ['bridge', 'bridges']),
            (10, 40, 'New formulas aim to sharply cut industrial', '.', ['pollution']),
        ]:
            self._upsert_q(p4, idx, Question.QuestionType.GAP_FILL, f'Q{qnum}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

    def _seed_reading_exam(self, exam_id, title, desc, sort_order, p1_data, p2_data, p3_data):
        exam, _ = Exam.objects.update_or_create(
            id=exam_id,
            defaults={
                'slug': exam_id,
                'title': title,
                'exam_family': Exam.ExamFamily.IELTS,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'Band 4.0 – 9.0',
                'language': 'english',
                'description': desc,
                'duration_minutes': 60,
                'is_active': True,
                'sort_order': sort_order,
                'meta_json': {'badge': '40 savol • 60 daq', 'skill': 'reading'},
            },
        )

        # PASSAGE 1: Q1-13 (7 TFNG + 6 Gap-Fill)
        s1, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=1,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': f"Passage 1 — {p1_data['title']} (Q1–13)",
                'duration_minutes': 20,
                'instructions': 'Answer Q1–7 (TRUE / FALSE / NOT GIVEN) and complete Q8–13 using ONE WORD ONLY from the passage.',
                'config_json': {'passage': {'title': p1_data['title'], 'paragraphs': p1_data['paragraphs']}},
            },
        )
        tfng = ['TRUE', 'FALSE', 'NOT GIVEN']
        for idx, (prompt, ans) in enumerate(p1_data['tfng'], start=1):
            self._upsert_q(s1, idx, Question.QuestionType.MCQ, f'Q{idx}. {prompt}', {'options': tfng, 'correct_index': tfng.index(ans)})
        for offset, (before, after, accepted) in enumerate(p1_data['gaps'], start=8):
            self._upsert_q(s1, offset, Question.QuestionType.GAP_FILL, f'Q{offset}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        # PASSAGE 2: Q14-26 (6 Headings i-viii + 4 MCQ + 3 Gap-Fill)
        roman = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii']
        s2, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=2,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': f"Passage 2 — {p2_data['title']} (Q14–26)",
                'duration_minutes': 20,
                'instructions': 'Match headings (i–viii) to Paragraphs A–F (Q14–19), answer Q20–23 (A–D), and complete Q24–26 (ONE WORD ONLY).',
                'config_json': {
                    'headings_title': 'List of Headings (i – viii)',
                    'headings': [{'letter': code, 'text': txt} for code, txt in p2_data['headings']],
                    'passage': {
                        'title': p2_data['title'],
                        'paragraphs': [f"Paragraph {ltr}: {txt}" for ltr, txt in p2_data['paragraphs']],
                    },
                },
            },
        )
        for idx, (ltr, ans_code) in enumerate(p2_data['heading_answers'], start=1):
            self._upsert_q(s2, idx, Question.QuestionType.MCQ, f'Q{13 + idx}. Choose the best heading for Paragraph {ltr}:', {'options': roman, 'correct_index': roman.index(ans_code), 'display': 'select'})
        for idx, (prompt, opts, correct) in enumerate(p2_data['mcqs'], start=7):
            self._upsert_q(s2, idx, Question.QuestionType.MCQ, f'Q{13 + idx}. {prompt}', {'options': opts, 'correct_index': correct})
        for idx, (before, after, accepted) in enumerate(p2_data['gaps'], start=11):
            self._upsert_q(s2, idx, Question.QuestionType.GAP_FILL, f'Q{13 + idx}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        # PASSAGE 3: Q27-40 (6 YNNG + 4 C1 MCQ + 4 Gap-Fill)
        s3, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=3,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': f"Passage 3 — {p3_data['title']} (Q27–40)",
                'duration_minutes': 20,
                'instructions': 'Answer Q27–32 (YES / NO / NOT GIVEN), Q33–36 (A–D), and complete Q37–40 (ONE WORD ONLY).',
                'config_json': {'passage': {'title': p3_data['title'], 'paragraphs': p3_data['paragraphs']}},
            },
        )
        ynng = ['YES', 'NO', 'NOT GIVEN']
        for idx, (prompt, ans) in enumerate(p3_data['ynng'], start=1):
            self._upsert_q(s3, idx, Question.QuestionType.MCQ, f'Q{26 + idx}. {prompt}', {'options': ynng, 'correct_index': ynng.index(ans)})
        for idx, (prompt, opts, correct) in enumerate(p3_data['mcqs'], start=7):
            self._upsert_q(s3, idx, Question.QuestionType.MCQ, f'Q{26 + idx}. {prompt}', {'options': opts, 'correct_index': correct})
        for idx, (before, after, accepted) in enumerate(p3_data['gaps'], start=11):
            self._upsert_q(s3, idx, Question.QuestionType.GAP_FILL, f'Q{26 + idx}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

    def _seed_reading_1(self):
        self._seed_reading_exam(
            exam_id='ielts-reading-1',
            title='IELTS Academic Reading — Test 1 (40 savol)',
            desc='Rasmiy IELTS Academic Reading (3 Passage, 40 savol, 60 daq): Vertical Farming, Polynesian Navigation va Decision Fatigue.',
            sort_order=5,
            p1_data={
                'title': 'The Rise of Vertical Farming in Mega-Cities',
                'paragraphs': [
                    'As the global urban population climbs toward seven billion by mid-century, feeding dense mega-cities without destroying remaining forests has become one of agriculture’s greatest puzzles. Traditional open-field farming depends heavily on predictable rainfall, vast stretches of fertile land, and long refrigerated supply chains that waste nearly a third of fresh produce before it ever reaches supermarket shelves.',
                    'Vertical farming offers a radically different blueprint. Inside converted warehouses or purpose-built glass towers, crops are grown in stacked layers reaching ten or more stories high. Rather than relying on soil, most indoor facilities use hydroponics—a method in which plant roots rest in nutrient-rich water—or aeroponics, where roots hang in the air and receive a fine mist of minerals. Because water is continuously filtered and recirculated, vertical farms consume up to ninety-five percent less water than conventional fields.',
                    'Equally transformative is the use of tunable LED lights. By adjusting red and blue wavelengths to match each plant’s exact photosynthetic needs, engineers can accelerate harvest cycles dramatically; lettuce that takes sixty days outdoors can be harvested in just three weeks indoors. Sealed climate rooms also eliminate the need for chemical pesticides, since insects and fungal spores cannot enter the facility.',
                    'Despite these achievements, vertical farming is not yet a universal solution. Electricity bills for artificial lighting and climate control remain steep, making staple grain crops like wheat, rice, and maize economically unviable indoors. Consequently, commercial operators currently focus on high-margin leafy greens, culinary herbs, and strawberries sold within kilometers of where they are grown. Even critics, however, acknowledge that as renewable solar and wind energy grow cheaper, indoor farms will play an increasingly vital role in urban food security.',
                ],
                'tfng': [
                    ('Nearly one-third of fresh produce is lost during traditional long-distance transport before reaching shops.', 'TRUE'),
                    ('Vertical farms require large areas of rich natural soil inside multi-story buildings.', 'FALSE'),
                    ('Hydroponic systems were first invented by Japanese engineers in the 1980s.', 'NOT GIVEN'),
                    ('Indoor vertical farms can reduce water usage by as much as 95 percent compared to open fields.', 'TRUE'),
                    ('Indoor lettuce takes longer to grow under LED lights than it does in outdoor fields.', 'FALSE'),
                    ('Sealed indoor farms still rely heavily on chemical pesticides to stop insects.', 'FALSE'),
                    ('Staple crops such as wheat and rice are currently too costly to grow profitably inside vertical farms.', 'TRUE'),
                ],
                'gaps': [
                    ('In aeroponics, hanging plant roots are sprayed with a fine', 'of minerals.', ['mist']),
                    ('Engineers tune red and blue', 'of LED light to speed up growth.', ['wavelengths']),
                    ('Indoors, fresh', 'can be harvested in only three weeks.', ['lettuce']),
                    ('High', 'costs for lighting remain the main financial barrier.', ['electricity']),
                    ('Commercial farms focus on herbs, leafy greens, and', '.', ['strawberries']),
                    ('Cheaper solar and', 'power will help expand indoor farming.', ['wind']),
                ],
            },
            p2_data={
                'title': 'How Ancient Polynesians Navigated the Pacific',
                'headings': [
                    ('i', 'Reading ocean swells through the hull of a canoe'),
                    ('ii', 'Why European explorers doubted Polynesian origins'),
                    ('iii', 'A modern voyage that proved ancient skills worked'),
                    ('iv', 'Using the rising and setting points of stars as a compass'),
                    ('v', 'The hidden role of iron magnets in early canoes'),
                    ('vi', 'Spotting distant islands via clouds and seabirds'),
                    ('vii', 'An extraordinary achievement across the largest ocean'),
                    ('viii', 'Why Pacific islands were abandoned in the 1400s'),
                ],
                'paragraphs': [
                    ('A', 'More than a thousand years before European ships dared cross the Atlantic with magnetic compasses, Polynesian wayfinders systematically explored and settled a vast oceanic triangle stretching from Hawaii to New Zealand and Easter Island. Covering over sixteen million square kilometers of open Pacific water in double-hulled wooden canoes, they achieved one of humanity’s greatest navigational feats without a single metal instrument or paper chart.'),
                    ('B', 'At night, master navigators relied on an intricate mental star compass memorized during decades of apprenticeship. Because stars near the equator rise and set at predictable points along the horizon, a trained wayfinder could steer accurately by following a sequence of rising stars—switching smoothly to the next star on the same path as the first climbed too high into the sky.'),
                    ('C', 'When thick clouds hid the night sky, navigators turned to the ocean itself. Distant storms generate long, steady swells that travel thousands of kilometers in consistent directions. By sitting quietly inside the canoe and feeling how multiple swell patterns rocked the timber hull beneath them, wayfinders could maintain their heading even in complete darkness.'),
                    ('D', 'Finding a tiny low-lying island from fifty kilometers away required sharp observation of nature. Land-nesting seabirds such as terns fly out to fish at dawn and return directly to shore at dusk. Similarly, stationary green-tinted clouds often hovered above coral lagoons, reflecting turquoise water upward onto their undersides long before the island itself appeared on the horizon.'),
                    ('E', 'During the twentieth century, several Western historians skeptically claimed that Polynesians had merely drifted accidentally on ocean currents rather than planning deliberate voyages. These critics argued that without written mathematics or sextants, purposeful two-way travel across thousands of miles of open sea was impossible.'),
                    ('F', 'In 1976, the Polynesian Voyaging Society settled the debate decisively. Guided by Micronesian master navigator Mau Piailug, the traditional double-hulled canoe Hokulea sailed over four thousand kilometers from Hawaii to Tahiti using zero modern instruments. The triumph sparked a proud cultural revival of non-instrument wayfinding across the Pacific that thrives to this day.'),
                ],
                'heading_answers': [('A', 'vii'), ('B', 'iv'), ('C', 'i'), ('D', 'vi'), ('E', 'ii'), ('F', 'iii')],
                'mcqs': [
                    ('How did Polynesian navigators continue steering when their guiding star rose too high?', ['They waited until dawn to resume sailing', 'They switched to the next star rising at the same horizon point', 'They dropped a weighted rope to measure depth', 'They consulted carved wooden maps'], 1),
                    ('What created the steady ocean swells that wayfinders felt through their canoes?', ['Undersea volcanic eruptions', 'Migrations of large whales', 'Distant storms across the ocean', 'Daily changes in moon gravity'], 2),
                    ('Why did some clouds look slightly green to experienced navigators?', ['Because turquoise lagoon water reflected upward onto them', 'Because volcanic ash tinted the air', 'Because dense rainforests released green pollen', 'Because sea algae drifted into the sky'], 0),
                    ('What did the 1976 voyage of the Hokulea prove?', ['That Polynesian settlement happened purely by accident', 'That modern compasses were secretly used in ancient times', 'That canoes could not survive open-ocean winds', 'That intentional long-distance navigation without instruments was genuinely possible'], 3),
                ],
                'gaps': [
                    ('Polynesians sailed across the Pacific in double-hulled wooden', '.', ['canoes']),
                    ('Seabirds like', 'flew out at dawn and returned to land at dusk.', ['terns']),
                    ('In 1976, navigator Mau Piailug guided Hokulea from Hawaii to', '.', ['tahiti']),
                ],
            },
            p3_data={
                'title': 'The Psychology of Decision Fatigue in the Digital Age',
                'paragraphs': [
                    'Every morning before many office workers even finish breakfast, they have already made dozens of micro-decisions: which notifications to open, which news headlines to ignore, what playlist to stream, and how to reply to overnight messages. Behavioral psychologists warn that while individual choices feel trivial, our cognitive stamina behaves like a finite muscle that steadily weakens with continuous use—a phenomenon known as decision fatigue.',
                    'Classic studies illustrate how dramatically mental depletion alters human judgment. In one widely cited investigation of parole hearings, researchers observed that judges granted favorable rulings far more frequently early in the morning and immediately after lunch breaks, whereas late-afternoon cases overwhelmingly ended in default denials. When mental energy runs low, the brain instinctively favors the safest, lowest-effort option—often procrastination or avoiding any change at all.',
                    'Modern digital platforms inadvertently amplify this exhaustion through what sociologists call the "paradox of choice." Streaming services display thousands of films, online stores offer forty variations of an identical kettle, and work chats demand rapid replies across ten channels simultaneously. Far from liberating consumers, endless options frequently trigger anxiety and post-purchase regret, because people obsess over the alternatives they rejected.',
                    'Fortunately, high-performing professionals have developed practical shields against cognitive overload. By automating routine choices—such as preparing weekly meal plans, setting fixed morning routines, or batching emails into two scheduled windows—individuals preserve precious willpower for creative strategy and complex problem-solving. In an era obsessed with maximizing options, true productivity increasingly belongs to those who deliberately design simpler daily boundaries.',
                ],
                'ynng': [
                    ('The writer believes that small morning digital choices do not consume any real mental energy.', 'NO'),
                    ('In the parole study, judges were more likely to approve requests right after meal breaks than late in the afternoon.', 'YES'),
                    ('When people suffer from decision fatigue, they tend to take bold, high-risk actions.', 'NO'),
                    ('Older adults experience less decision fatigue on smartphones than teenagers do.', 'NOT GIVEN'),
                    ('Having thousands of online options can actually increase consumer anxiety and regret.', 'YES'),
                    ('According to the author, intentionally limiting routine choices helps protect willpower for complex work.', 'YES'),
                ],
                'mcqs': [
                    ('Why does the author compare cognitive stamina to a muscle in the first paragraph?', ['To show that it can be measured with hospital equipment', 'To emphasize that it becomes tired after repeated use', 'To argue that physical exercise cures all stress', 'To suggest that only athletes avoid fatigue'], 1),
                    ('What is the main point of the "paradox of choice" in paragraph three?', ['More choices always make shoppers happier', 'Online stores should stop selling kitchen appliances', 'Too many options can overwhelm people and reduce satisfaction', 'Streaming platforms have fewer movies than cinemas'], 2),
                    ('Which habit is mentioned as a practical way to reduce decision fatigue?', ['Checking work emails every five minutes', 'Deleting all digital calendars permanently', 'Working late into the night without breaks', 'Grouping email replies into two fixed time slots'], 3),
                    ('What is the writer’s overall conclusion in the final sentence?', ['Simplifying daily boundaries boosts genuine productivity', 'Technology should be banned from modern offices', 'Consumers must compare every product before buying', 'Decision fatigue cannot be managed by individuals'], 0),
                ],
                'gaps': [
                    ('Exhausted brains often choose', 'or stick to the status quo.', ['procrastination']),
                    ('Endlessly comparing rejected alternatives leads to post-purchase', '.', ['regret']),
                    ('Automating routine habits preserves valuable', 'for creative tasks.', ['willpower']),
                    ('Productive people intentionally create simpler daily', '.', ['boundaries']),
                ],
            },
        )

    def _seed_reading_2(self):
        self._seed_reading_exam(
            exam_id='ielts-reading-2',
            title='IELTS Academic Reading — Test 2 (40 savol)',
            desc='Rasmiy IELTS Academic Reading (3 Passage, 40 savol, 60 daq): Desert Windcatchers, Migratory Birds va The Economics of Attention.',
            sort_order=6,
            p1_data={
                'title': 'Desert Windcatchers: Passive Cooling Across Centuries',
                'paragraphs': [
                    'Long before electric air conditioners hummed inside glass office towers, builders across Iran and Central Asia cooled desert homes using tall clay chimneys known as windcatchers, or badgirs. Rising gracefully above flat rooftops in historic cities like Yazd, these towers captured cooler breezes high above the hot street and directed them downward into living rooms.',
                    'The physics behind a windcatcher is remarkably elegant. When wind blows against the tower’s open vents, positive pressure pushes fresh air down the shaft, while stale warm air escapes through vents on the opposite side. In many grand houses, engineers paired windcatchers with underground water canals called qanats; passing over cool subterranean streams dropped indoor temperatures by up to twelve degrees Celsius without consuming a single watt of electricity.',
                    'Even on completely windless summer afternoons, the towers continued working like solar chimneys. Thick adobe walls absorbed heat slowly throughout the day, warming air near the top of the shaft so it rose upward and pulled cooler shaded courtyard air through the rooms below.',
                    'During the twentieth century, cheap fossil fuels led developers to abandon traditional cooling in favor of mechanical compressors. Today, however, as global heatwaves strain urban power grids, modern architects are reviving windcatcher geometry inside university campuses and eco-hospitals.',
                ],
                'tfng': [
                    ('Windcatchers were originally designed to capture cooler air above hot desert streets.', 'TRUE'),
                    ('Pairing windcatchers with underground qanat water canals required electric pumps.', 'FALSE'),
                    ('Yazd was the very first city in history to build glass skyscrapers.', 'NOT GIVEN'),
                    ('Windcatchers could lower indoor temperatures by up to 12 degrees Celsius.', 'TRUE'),
                    ('Windcatchers stopped functioning completely whenever there was no wind.', 'FALSE'),
                    ('Cheap fossil fuels contributed to the decline of traditional windcatchers in the 1900s.', 'TRUE'),
                    ('Modern architects are completely ignoring windcatcher principles today.', 'FALSE'),
                ],
                'gaps': [
                    ('Windcatchers are also traditionally known as', '.', ['badgirs']),
                    ('Underground water canals used for cooling are called', '.', ['qanats']),
                    ('Thick', 'walls absorbed heat slowly throughout the day.', ['adobe']),
                    ('On calm days, windcatchers acted like solar', '.', ['chimneys']),
                    ('Global', 'are currently putting heavy strain on urban power grids.', ['heatwaves']),
                    ('Modern architects are adapting windcatchers for campuses and', '.', ['eco-hospitals', 'hospitals']),
                ],
            },
            p2_data={
                'title': 'How Migratory Birds Navigate Across Continents',
                'headings': [
                    ('i', 'Sensing Earth’s magnetic field through specialized eye proteins'),
                    ('ii', 'The danger of artificial night lighting in modern cities'),
                    ('iii', 'Following coastlines, mountain ridges, and rivers'),
                    ('iv', 'Why songbirds never fly during autumn'),
                    ('v', 'Epic seasonal journeys spanning thousands of kilometers'),
                    ('vi', 'Using the sun and rotating constellations as celestial guides'),
                    ('vii', 'How young birds inherit genetic flight directions'),
                    ('viii', 'Why bird wings grow longer in winter'),
                ],
                'paragraphs': [
                    ('A', 'Every spring and autumn, billions of birds undertake astonishing seasonal migrations across oceans, deserts, and mountain ranges. The Arctic tern travels nearly seventy thousand kilometers each year between polar summers, while tiny songbirds weighing less than twenty grams cross the entire Sahara Desert nonstop.'),
                    ('B', 'Daytime migrants rely heavily on a sun compass combined with an internal circadian clock that adjusts for the sun’s hourly movement across the sky. Nocturnal flyers, meanwhile, learn to locate the stationary North Star by watching how surrounding star patterns rotate overhead during their first summer.'),
                    ('C', 'Biophysicists recently uncovered an even more extraordinary ability called magnetoreception. Proteins named cryptochromes inside a bird’s retina react to blue light in ways that allow the animal to literally visualize the angle of Earth’s invisible magnetic field lines.'),
                    ('D', 'Remarkably, many juvenile birds migrate completely alone without experienced parents to lead them. Controlled aviary experiments show that hand-raised warblers still flutter eagerly toward their species’ exact inherited compass bearing when autumn arrives, proving that initial direction and duration are encoded in DNA.'),
                    ('E', 'Closer to their destinations, experienced travelers switch to familiar visual landmarks. Major river valleys, mountain passes, and dramatic coastlines act as natural highways that guide flocks reliably back to the very same nesting tree year after year.'),
                    ('F', 'Unfortunately, brightly lit urban skyscrapers now pose a grave threat to night-flying flocks. Artificial glare disorients celestial and magnetic navigation, causing millions of birds to circle illuminated towers until exhausted. Simple "Lights Out" campaigns during peak migration weeks have already cut collisions dramatically.'),
                ],
                'heading_answers': [('A', 'v'), ('B', 'vi'), ('C', 'i'), ('D', 'vii'), ('E', 'iii'), ('F', 'ii')],
                'mcqs': [
                    ('How far does the Arctic tern travel every year?', ['7,000 kilometers', '70,000 kilometers', '20,000 kilometers', '170,000 kilometers'], 1),
                    ('What role do cryptochrome proteins play in bird migration?', ['They warm the bird’s feathers', 'They help birds detect Earth’s magnetic field', 'They store extra fat for desert flights', 'They protect eyes from sandstorms'], 1),
                    ('What did experiments with hand-raised juvenile warblers demonstrate?', ['Young birds cannot migrate without parents', 'Initial flight direction is genetically inherited', 'Birds only follow coastlines', 'Warblers migrate exclusively during the day'], 1),
                    ('How have cities reduced bird collisions with skyscrapers?', ['By painting windows black', 'By running "Lights Out" campaigns during migration peaks', 'By installing loud speakers on rooftops', 'By cutting down park trees'], 1),
                ],
                'gaps': [
                    ('Daytime migrants pair a sun compass with an internal circadian', '.', ['clock']),
                    ('Cryptochromes are light-sensitive proteins inside a bird’s', '.', ['retina']),
                    ('Rivers and coastlines act as visual', 'near nesting sites.', ['landmarks']),
                ],
            },
            p3_data={
                'title': 'The Economics of Attention in a Connected World',
                'paragraphs': [
                    'Half a century ago, Nobel laureate Herbert Simon observed that a wealth of information inevitably creates a poverty of attention. In the twenty-first century, his insight has become the central engine of the digital economy: because human waking hours are strictly limited, technology platforms compete fiercely to capture every spare second of focus.',
                    'To maximize engagement, social media feeds rely on variable-reward algorithms—the same psychological mechanism found in slot machines. Pulling down to refresh might reveal a boring update or an exciting viral clip, releasing small bursts of dopamine that keep users scrolling long after they intended to stop.',
                    'Economists warn that constant fragmentation carries steep hidden costs. Cognitive studies show that after a brief phone interruption, workers require an average of twenty-three minutes to regain deep concentration. Across entire industries, shallow multitasking erodes original research, thoughtful writing, and long-term strategic planning.',
                    'In response, a growing "deep work" movement is reshaping workplace norms. Forward-thinking teams now protect silent morning blocks without chat alerts and measure output by meaningful results rather than instant reply speed. Ultimately, reclaiming deliberate attention may prove the defining skill of the information age.',
                ],
                'ynng': [
                    ('Herbert Simon predicted that abundant information would make human attention scarcer.', 'YES'),
                    ('Variable-reward feeds work on a similar psychological principle to slot machines.', 'YES'),
                    ('Checking a phone briefly only costs workers about thirty seconds of lost focus.', 'NO'),
                    ('European governments have passed laws banning all workplace chat apps.', 'NOT GIVEN'),
                    ('Shallow multitasking harms original research and long-term planning.', 'YES'),
                    ('The author believes replying instantly to messages is the best measure of productivity.', 'NO'),
                ],
                'mcqs': [
                    ('Why do digital platforms compete so intensely for human attention?', ['Because electricity is free', 'Because human waking hours are strictly finite', 'Because books are no longer printed', 'Because internet speeds are slow'], 1),
                    ('What chemical is released by unpredictable feed updates?', ['Insulin', 'Melatonin', 'Dopamine', 'Adrenaline'], 2),
                    ('How long does it take on average to regain deep focus after an interruption?', ['2 minutes', '10 minutes', '23 minutes', '60 minutes'], 2),
                    ('What workplace practice is praised in the final paragraph?', ['Keeping chat notifications on 24/7', 'Protecting silent morning blocks for deep work', 'Holding hourly status meetings', 'Eliminating written reports'], 1),
                ],
                'gaps': [
                    ('Herbert Simon noted that abundant information creates a poverty of', '.', ['attention']),
                    ('Unpredictable updates trigger small bursts of', 'in the brain.', ['dopamine']),
                    ('Constant shallow', 'damages thoughtful writing and strategy.', ['multitasking']),
                    ('Progressive teams protect silent morning', 'without chat alerts.', ['blocks']),
                ],
            },
        )

    def _seed_reading_3(self):
        self._seed_reading_exam(
            exam_id='ielts-reading-3',
            title='IELTS Academic Reading — Test 3 (40 savol)',
            desc='Rasmiy IELTS Academic Reading (3 Passage, 40 savol, 60 daq): Geothermal Iceland, The Printing Press va Deep-Sea Hydrothermal Vents.',
            sort_order=7,
            p1_data={
                'title': 'How Geothermal Energy Powers Modern Iceland',
                'paragraphs': [
                    'Sitting directly atop the Mid-Atlantic Ridge where two tectonic plates slowly pull apart, Iceland is one of the most volcanically active islands on Earth. Rather than viewing subterranean heat merely as a geological hazard, Icelandic engineers harnessed it during the twentieth century to transform one of Europe’s poorest nations into a pioneer of clean energy.',
                    'Today, roughly ninety percent of Icelandic homes are heated by naturally hot groundwater piped directly beneath city streets. Even sidewalks in central Reykjavik remain snow-free during harsh Arctic winters thanks to warm return water circulating under the pavement. Meanwhile, high-pressure steam turbines generate a quarter of the country’s electricity alongside abundant hydropower.',
                    'Geothermal abundance has also reshaped local agriculture. Inside brightly lit glass greenhouses heated by natural steam, farmers grow ripe tomatoes, cucumbers, and even bananas just below the Arctic Circle, sharply reducing reliance on imported winter produce.',
                    'Although few countries share Iceland’s volcanic geology, next-generation closed-loop drilling technologies are now enabling engineers in Kenya, Turkey, and the United States to tap deep rock heat far away from active volcanoes.',
                ],
                'tfng': [
                    ('Iceland sits on the Mid-Atlantic Ridge where two tectonic plates are moving apart.', 'TRUE'),
                    ('Only about ten percent of Icelandic homes use geothermal heating today.', 'FALSE'),
                    ('Warm return water pipes help keep sidewalks in central Reykjavik free of snow.', 'TRUE'),
                    ('Iceland exports most of its greenhouse tomatoes to Japan.', 'NOT GIVEN'),
                    ('Icelandic farmers are unable to grow tomatoes indoors during winter.', 'FALSE'),
                    ('Geothermal steam turbines and hydropower together supply Iceland’s electricity.', 'TRUE'),
                    ('Closed-loop drilling allows geothermal energy to be tapped away from active volcanoes.', 'TRUE'),
                ],
                'gaps': [
                    ('Iceland lies directly on top of the Mid-Atlantic', '.', ['ridge']),
                    ('Warm water circulates under Reykjavik', 'to melt winter snow.', ['sidewalks', 'pavement']),
                    ('Steam turbines generate electricity alongside abundant', '.', ['hydropower']),
                    ('Heated glass', 'allow farmers to grow tomatoes and bananas.', ['greenhouses']),
                    ('Closed-loop', 'is expanding geothermal projects to Kenya and Turkey.', ['drilling']),
                    ('New systems can tap deep', 'heat far from active volcanoes.', ['rock']),
                ],
            },
            p2_data={
                'title': 'The Printing Press and the Birth of Mass Literacy',
                'headings': [
                    ('i', 'Why hand-copied manuscripts were rare and costly'),
                    ('ii', 'Standardizing national languages and spelling'),
                    ('iii', 'Gutenberg’s mechanical breakthrough with movable metal type'),
                    ('iv', 'Why wooden blocks replaced paper in the 1800s'),
                    ('v', 'Accelerating scientific collaboration across Europe'),
                    ('vi', 'Rapid spread of workshops and falling book prices'),
                    ('vii', 'Political tension and early attempts at censorship'),
                    ('viii', 'How newspapers invented modern photography'),
                ],
                'paragraphs': [
                    ('A', 'Before the mid-fifteenth century, every book in Europe was painstakingly copied by hand onto parchment or paper by scribes working in monasteries. Producing a single Bible could take a skilled monk more than a year, leaving libraries affordable only for kings, nobles, and wealthy universities.'),
                    ('B', 'Around 1450 in Mainz, goldsmith Johannes Gutenberg combined oil-based ink, a modified wine screw press, and durable movable metal letters cast from an alloy of lead and tin. Unlike carved wooden blocks that wore out quickly, individual metal letters could be rearranged in hours to print entirely new pages.'),
                    ('C', 'Within five decades, printing presses operated in over two hundred European towns, producing an estimated twenty million volumes. As book prices plunged by more than eighty percent, merchants, artisans, and curious townspeople began buying pamphlets, travel guides, and poetry for the first time.'),
                    ('D', 'Mass printing transformed science forever. Astronomers, botanists, and physicians could suddenly publish identical diagrams and data tables across borders, allowing distant researchers to verify experiments, spot errors, and build cumulatively on one another’s discoveries.'),
                    ('E', 'Printing also reshaped everyday speech. Previously, neighboring valleys spoke wildly different regional dialects with no uniform spelling. Printers aiming to sell books nationwide gradually favored standardized grammar and dictionaries, laying the foundation for modern national languages.'),
                    ('F', 'Not everyone welcomed the flood of inexpensive pamphlets. Monarchs and church authorities quickly realized that unlicensed ideas could spread faster than riders on horseback, prompting early licensing laws and lists of banned books that rarely succeeded in stopping underground presses.'),
                ],
                'heading_answers': [('A', 'i'), ('B', 'iii'), ('C', 'vi'), ('D', 'v'), ('E', 'ii'), ('F', 'vii')],
                'mcqs': [
                    ('Why were books so expensive before 1450?', ['Paper was banned by kings', 'Every book had to be copied slowly by hand', 'Ink could only be imported from Asia', 'Monasteries refused to sell books'], 1),
                    ('What advantage did Gutenberg’s metal letters have over wooden blocks?', ['They were lighter to carry', 'They were durable and could be rearranged rapidly', 'They did not require any ink', 'They printed in full color automatically'], 1),
                    ('How did printing accelerate scientific progress?', ['By eliminating the need for experiments', 'By sharing identical diagrams and data for researchers to verify', 'By replacing Latin with mathematics', 'By funding royal observatories'], 1),
                    ('How did authorities react to the rapid spread of printed pamphlets?', ['They distributed free presses to every village', 'They introduced licensing laws and lists of banned books', 'They stopped collecting taxes on paper', 'They closed all universities'], 1),
                ],
                'gaps': [
                    ('Gutenberg adapted a wine screw', 'and oil-based ink.', ['press']),
                    ('Within fifty years, book prices dropped by over eighty', '.', ['percent']),
                    ('Nationwide printing encouraged uniform grammar and', '.', ['dictionaries']),
                ],
            },
            p3_data={
                'title': 'Life Without Sunlight: Deep-Sea Hydrothermal Vents',
                'paragraphs': [
                    'For generations, biology textbooks taught an unshakable rule: all complex ecosystems on Earth ultimately depend on sunlight and photosynthesis. That certainty shattered in 1977 when the deep-diving submersible Alvin descended two and a half kilometers beneath the Pacific near the Galápagos Islands and discovered thriving oases of giant tube worms clustered around scorching underwater mineral chimneys.',
                    'Known as hydrothermal vents, these chimneys form where cold ocean water seeps into cracks in the seabed, gets superheated by magma to over three hundred fifty degrees Celsius, and erupts back into the sea loaded with dissolved sulfur and iron. Despite crushing pressure and total darkness, specialized bacteria thrive by converting hydrogen sulfide into organic nutrients—a process called chemosynthesis.',
                    'These microscopic bacteria form the base of an astonishing food web. Two-meter-long red tube worms lack mouths and stomachs entirely; instead, they house billions of symbiotic bacteria inside specialized organs, feeding them dissolved minerals from vent water in exchange for sugars.',
                    'Beyond rewriting Earth’s ecological rules, hydrothermal vents have energized astrobiology. Because moons such as Europa and Enceladus harbor salty liquid oceans beneath thick icy crusts, planetary scientists now suspect similar seafloor vents could sustain microbial life far beyond the reach of the sun.',
                ],
                'ynng': [
                    ('Before 1977, biologists widely believed all complex ecosystems required sunlight.', 'YES'),
                    ('The submersible Alvin discovered hydrothermal vents in shallow coastal waters.', 'NO'),
                    ('Chemosynthetic bacteria use hydrogen sulfide to produce organic nutrients.', 'YES'),
                    ('Giant tube worms hunt small fish using sharp teeth.', 'NO'),
                    ('Astrobiologists have already confirmed living fish on Jupiter’s moon Europa.', 'NOT GIVEN'),
                    ('The writer believes hydrothermal vents expand where scientists look for life in space.', 'YES'),
                ],
                'mcqs': [
                    ('What was revolutionary about the 1977 Alvin discovery?', ['It found sunken gold treasure', 'It proved complex ecosystems can thrive without sunlight', 'It mapped the highest mountain on Earth', 'It discovered freshwater springs in the desert'], 1),
                    ('How do vent bacteria produce food in total darkness?', ['Through photosynthesis', 'Through chemosynthesis using hydrogen sulfide', 'By absorbing starlight', 'By eating sinking wood'], 1),
                    ('How do giant red tube worms obtain nutrition?', ['By filtering plankton through their mouths', 'Through symbiotic bacteria living inside their bodies', 'By absorbing sunlight at the surface', 'By digesting volcanic rocks directly'], 1),
                    ('Why are icy moons like Europa and Enceladus exciting to astrobiologists?', ['They have warm sandy beaches', 'They may contain subsurface oceans with seafloor vents', 'They orbit closer to the sun than Earth', 'They have thick oxygen atmospheres'], 1),
                ],
                'gaps': [
                    ('Cold seawater is superheated beneath the seabed by', '.', ['magma']),
                    ('Vent bacteria create food through a process called', '.', ['chemosynthesis']),
                    ('Giant tube worms lack both mouths and', '.', ['stomachs']),
                    ('Moons like Europa hide liquid oceans under thick icy', '.', ['crusts']),
                ],
            },
        )

    def _seed_writing_all(self):
        tests = [
            {
                'id': 'ielts-writing-1',
                'sort_order': 8,
                'title': 'IELTS Academic Writing — Test 1 (Line Graph & Remote Work)',
                'desc': 'Rasmiy IELTS Academic Writing (60 daq): Task 1 (Line Graph, 150+ so‘z, 1/3 ball) va Task 2 (Essay, 250+ so‘z, 2/3 ball). AI tahlil, highlight va Model Answer.',
                't1_title': 'Academic Task 1 — Line Graph Report',
                't1_chart': 'renewable_line_chart',
                't1_prompt': (
                    'The line graph shows the percentage of total electricity generated from renewable sources in four countries '
                    '(Germany, Spain, Japan, Uzbekistan) between 2010 and 2024.\n\n'
                    'Summarise the information by selecting and reporting the main features, and make comparisons where relevant. (Write at least 150 words.)'
                ),
                't2_title': 'Academic Task 2 — Opinion Essay',
                't2_prompt': (
                    'Many companies now allow employees to work remotely from home instead of commuting to a traditional office every day.\n\n'
                    'Do the advantages of this trend outweigh the disadvantages?\n\n'
                    'Give reasons for your answer and include any relevant examples from your own knowledge or experience. (Write at least 250 words.)'
                ),
            },
            {
                'id': 'ielts-writing-2',
                'sort_order': 9,
                'title': 'IELTS Academic Writing — Test 2 (Bar Chart & Public Transport)',
                'desc': 'Rasmiy IELTS Academic Writing (60 daq): Task 1 (Grouped Bar Chart, 150+ so‘z) va Task 2 (Discussion Essay, 250+ so‘z). AI bilan baholash.',
                't1_title': 'Academic Task 1 — Grouped Bar Chart',
                't1_chart': 'enrolments_bar_chart',
                't1_prompt': (
                    'The bar chart compares the number of international students enrolled in four academic fields '
                    '(Computer Science, Business, Medicine, Languages) in 2015 and 2025.\n\n'
                    'Summarise the information by selecting and reporting the main features, and make comparisons where relevant. (Write at least 150 words.)'
                ),
                't2_title': 'Academic Task 2 — Discussion Essay',
                't2_prompt': (
                    'Some people believe governments should invest mainly in free public transport to reduce urban traffic congestion, '
                    'while others think building wider roads is more effective.\n\n'
                    'Discuss both views and give your own opinion. (Write at least 250 words.)'
                ),
            },
            {
                'id': 'ielts-writing-3',
                'sort_order': 10,
                'title': 'IELTS Academic Writing — Test 3 (Data Table & AI in Education)',
                'desc': 'Rasmiy IELTS Academic Writing (60 daq): Task 1 (Water Use Table, 150+ so‘z) va Task 2 (AI in Education Essay, 250+ so‘z). AI bilan baholash.',
                't1_title': 'Academic Task 1 — Data Table Report',
                't1_chart': 'water_usage_table',
                't1_prompt': (
                    'The table compares average daily household water consumption per person across four categories in City A (2005 and 2025) and City B (2025).\n\n'
                    'Summarise the information by selecting and reporting the main features, and make comparisons where relevant. (Write at least 150 words.)'
                ),
                't2_title': 'Academic Task 2 — Advantages & Disadvantages Essay',
                't2_prompt': (
                    'Artificial intelligence tools are increasingly used by university students to research topics and edit academic essays.\n\n'
                    'To what extent do you think this development is positive or negative for higher education? (Write at least 250 words.)'
                ),
            },
        ]

        for wt in tests:
            exam, _ = Exam.objects.update_or_create(
                id=wt['id'],
                defaults={
                    'slug': wt['id'],
                    'title': wt['title'],
                    'exam_family': Exam.ExamFamily.IELTS,
                    'exam_type': Exam.ExamType.SECTION,
                    'level_code': 'Band 4.0 – 9.0',
                    'language': 'english',
                    'description': wt['desc'],
                    'duration_minutes': 60,
                    'is_active': True,
                    'sort_order': wt['sort_order'],
                    'meta_json': {'badge': '2 Task • 60 daq', 'skill': 'writing'},
                },
            )
            s1, _ = ExamSection.objects.update_or_create(
                exam=exam, order_no=1,
                defaults={
                    'skill': ExamSection.Skill.WRITING,
                    'title': 'Task 1 (1/3 ball • 150+ so‘z)',
                    'duration_minutes': 20,
                    'instructions': 'Grafik/jadval ma’lumotlarini tahlil qilib, kamida 150 ta so‘z yozing (~20 daqiqa).',
                    'config_json': {
                        'chart_id': wt['t1_chart'],
                        'passage': {'title': wt['t1_title'], 'paragraphs': [wt['t1_prompt']]},
                    },
                },
            )
            self._upsert_q(
                s1, 1, Question.QuestionType.WRITING,
                wt['t1_prompt'],
                {'min_words': 150, 'target_label': '150+ so‘z'},
                points=10,
            )

            s2, _ = ExamSection.objects.update_or_create(
                exam=exam, order_no=2,
                defaults={
                    'skill': ExamSection.Skill.WRITING,
                    'title': 'Task 2 (2/3 ball • 250+ so‘z)',
                    'duration_minutes': 40,
                    'instructions': 'Akademik esse yozing (kamida 250 ta so‘z, ~40 daqiqa).',
                    'config_json': {
                        'passage': {'title': wt['t2_title'], 'paragraphs': [wt['t2_prompt']]},
                    },
                },
            )
            self._upsert_q(
                s2, 1, Question.QuestionType.WRITING,
                wt['t2_prompt'],
                {'min_words': 250, 'target_label': '250+ so‘z'},
                points=20,
            )

    def _seed_speaking_all(self):
        tests = [
            {
                'id': 'ielts-speaking-1',
                'sort_order': 11,
                'title': 'IELTS Speaking — Test 1 (Books & Learning)',
                'desc': 'Rasmiy 3 qismli IELTS Speaking (Part 1 Interview, Part 2 Cue Card + Qoralama, Part 3 Discussion). Doiraviy taymer + Groq Whisper + AI Band tahlil.',
                'p1': [
                    'Do you work or are you a student at the moment?',
                    'What do you enjoy most about your current studies or job?',
                    'Do you prefer reading printed books or reading on a screen? Why?',
                    'How do you usually spend your weekends when you want to relax?',
                ],
                'p2_topic': 'Describe a book or article that had a strong influence on you.',
                'p2_bullets': [
                    'what the book or article was about',
                    'when and why you read it',
                    'what key lessons or ideas you learned from it',
                    'and explain why it influenced you so strongly.',
                ],
                'p3': [
                    'Why do you think fewer young people read long novels today compared to twenty years ago?',
                    'Can short online articles or videos ever replace deep reading of full books?',
                    'Should schools focus more on teaching critical thinking rather than memorizing facts?',
                    'How might artificial intelligence change the way people learn new knowledge in the future?',
                ],
            },
            {
                'id': 'ielts-speaking-2',
                'sort_order': 12,
                'title': 'IELTS Speaking — Test 2 (Travel & Cities)',
                'desc': 'Rasmiy 3 qismli IELTS Speaking: Hometown & Travel, Memorable Journey Cue Card va Tourism & Modern Cities Discussion.',
                'p1': [
                    'Where is your hometown, and what is it famous for?',
                    'Has your city changed much over the last five years?',
                    'Do you enjoy travelling to new places alone or with friends?',
                    'What kind of public transport do you use most often?',
                ],
                'p2_topic': 'Describe a memorable journey or trip you took recently.',
                'p2_bullets': [
                    'where you went and how you travelled there',
                    'who you went with',
                    'what interesting things happened during the trip',
                    'and explain why this journey remains so memorable to you.',
                ],
                'p3': [
                    'What are the main economic benefits and drawbacks of international tourism for historic cities?',
                    'How can governments encourage tourists to travel more responsibly?',
                    'Do you think virtual reality will ever reduce people’s desire to travel physically?',
                    'What makes a modern city comfortable and healthy to live in?',
                ],
            },
            {
                'id': 'ielts-speaking-3',
                'sort_order': 13,
                'title': 'IELTS Speaking — Test 3 (Technology & Skills)',
                'desc': 'Rasmiy 3 qismli IELTS Speaking: Daily Tech Habits, Useful Skill Cue Card va Future of Work & Automation Discussion.',
                'p1': [
                    'What piece of technology do you use most every day?',
                    'Do you think people spend too much time looking at screens?',
                    'What practical skill would you like to learn this year?',
                    'Do you prefer learning new skills from videos or from a live teacher?',
                ],
                'p2_topic': 'Describe a useful practical skill that you learned recently.',
                'p2_bullets': [
                    'what the skill is',
                    'how and where you learned it',
                    'what challenges you faced while practising it',
                    'and explain how this skill helps you in your daily life or career.',
                ],
                'p3': [
                    'Which practical skills do you think will be most valuable in the job market ten years from now?',
                    'Should schools teach financial literacy and coding to all students?',
                    'Why do some adults find it harder to pick up new technologies than teenagers?',
                    'How can workers adapt as automation replaces repetitive office tasks?',
                ],
            },
        ]

        for st in tests:
            exam, _ = Exam.objects.update_or_create(
                id=st['id'],
                defaults={
                    'slug': st['id'],
                    'title': st['title'],
                    'exam_family': Exam.ExamFamily.IELTS,
                    'exam_type': Exam.ExamType.SECTION,
                    'level_code': 'Band 4.0 – 9.0',
                    'language': 'english',
                    'description': st['desc'],
                    'duration_minutes': 14,
                    'is_active': True,
                    'sort_order': st['sort_order'],
                    'meta_json': {'badge': '3 Part • 14 daq', 'skill': 'speaking'},
                },
            )

            s1, _ = ExamSection.objects.update_or_create(
                exam=exam, order_no=1,
                defaults={
                    'skill': ExamSection.Skill.SPEAKING,
                    'title': 'Part 1 — Introduction & Interview (30s)',
                    'duration_minutes': 4,
                    'instructions': 'Answer 4 personal questions (30 seconds each).',
                    'config_json': {'prep_sec': 5, 'speak_sec': 30},
                },
            )
            for idx, q_text in enumerate(st['p1'], start=1):
                self._upsert_q(s1, idx, Question.QuestionType.SPEAKING_PROMPT, q_text, {'prep_sec': 5, 'speak_sec': 30}, points=5)

            s2, _ = ExamSection.objects.update_or_create(
                exam=exam, order_no=2,
                defaults={
                    'skill': ExamSection.Skill.SPEAKING,
                    'title': 'Part 2 — Cue Card / Long Turn (2 min)',
                    'duration_minutes': 4,
                    'instructions': '1 minute to prepare notes, 2 minutes to speak continuously.',
                    'config_json': {
                        'cue_card_topic': st['p2_topic'],
                        'bullets': st['p2_bullets'],
                        'prep_sec': 60,
                        'speak_sec': 120,
                    },
                },
            )
            self._upsert_q(
                s2, 1, Question.QuestionType.SPEAKING_PROMPT,
                st['p2_topic'] + ' (' + '; '.join(st['p2_bullets']) + ')',
                {'prep_sec': 60, 'speak_sec': 120},
                points=15,
            )

            s3, _ = ExamSection.objects.update_or_create(
                exam=exam, order_no=3,
                defaults={
                    'skill': ExamSection.Skill.SPEAKING,
                    'title': 'Part 3 — Two-Way Discussion (45s)',
                    'duration_minutes': 6,
                    'instructions': 'Answer 4 analytical discussion questions (45 seconds each).',
                    'config_json': {'prep_sec': 5, 'speak_sec': 45},
                },
            )
            for idx, q_text in enumerate(st['p3'], start=1):
                self._upsert_q(s3, idx, Question.QuestionType.SPEAKING_PROMPT, q_text, {'prep_sec': 5, 'speak_sec': 45}, points=7.5)

    def _seed_full_mocks(self):
        for n in (1, 2, 3):
            Exam.objects.update_or_create(
                id=f'ielts-full-mock-{n}',
                defaults={
                    'slug': f'ielts-full-mock-{n}',
                    'title': f'IELTS Academic Full Mock — Test {n} (4 ta ko‘nikma)',
                    'exam_family': Exam.ExamFamily.IELTS,
                    'exam_type': Exam.ExamType.MOCK,
                    'level_code': 'Band 4.0 – 9.0',
                    'language': 'english',
                    'description': (
                        f'Rasmiy 4 bosqichli IELTS Academic Full Mock #{n}: '
                        '1) Listening (40 savol, 1× audio), 2) Reading (40 savol), 3) Writing (2 Task, AI), '
                        '4) Speaking (3 Part, doiraviy taymer + AI) va Overall Band hisoboti.'
                    ),
                    'duration_minutes': 166,
                    'is_active': True,
                    'sort_order': n,
                    'meta_json': {
                        'badge': 'Full Mock • 166 daq',
                        'skill': 'full',
                        'stages': [
                            {'skill': 'listening', 'exam_id': f'ielts-listening-{n}', 'title': 'Listening', 'meta': '4 Part • 40 savol • 32 daq', 'icon': '🎧'},
                            {'skill': 'reading', 'exam_id': f'ielts-reading-{n}', 'title': 'Reading', 'meta': '3 Passage • 40 savol • 60 daq', 'icon': '📖'},
                            {'skill': 'writing', 'exam_id': f'ielts-writing-{n}', 'title': 'Writing', 'meta': '2 Task (150+ / 250+) • 60 daq', 'icon': '✍️'},
                            {'skill': 'speaking', 'exam_id': f'ielts-speaking-{n}', 'title': 'Speaking', 'meta': '3 Part (Cue Card) • 14 daq', 'icon': '🎤'},
                        ],
                    },
                },
            )
