from django.core.management.base import BaseCommand

from exams.models import Exam, ExamSection, Question


class Command(BaseCommand):
    help = "Rasmiy CEFR (Multilevel) Reading (35 savol) va Listening (40 savol) imtihonlarini bazaga yuklaydi."

    def handle(self, *args, **options):
        self._seed_cefr_reading()
        self._seed_cefr_listening()
        self._seed_cefr_writing()
        self._seed_cefr_speaking()
        self._seed_cefr_full_mock()
        self.stdout.write(
            self.style.SUCCESS(
                "CEFR Reading, Listening, Writing (3), Speaking (3) va Full Mock (86 savol) bazaga muvaffaqiyatli yuklandi!"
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

    def _seed_cefr_reading(self):
        exam, _ = Exam.objects.update_or_create(
            id='cefr-reading-1',
            defaults={
                'slug': 'cefr-reading-1',
                'title': 'CEFR Multilevel Reading — Test 1 (35 savol)',
                'exam_family': Exam.ExamFamily.CEFR,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'B1 – C1',
                'language': 'english',
                'description': (
                    'O‘zbekiston rasmiy CEFR Reading standarti: 5 ta Part, 35 ta savol (Gap-Fill, '
                    'Information Matching, Matching Headings, Long Passage va C1 Academic Passage).'
                ),
                'duration_minutes': 60,
                'is_active': True,
                'sort_order': 2,
                'meta_json': {'badge': '35 savol • 60 daq', 'skill': 'reading'},
            },
        )

        # PART 1: Q1-6 Cloze / Gap-Fill
        p1, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=1,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 1 — Gap-Fill Text (Q1–6)',
                'duration_minutes': 10,
                'instructions': 'Read the text. Fill in each gap (1–6) with ONE WORD ONLY from the rest of the text.',
                'config_json': {
                    'passage': {
                        'title': 'Why Animals Act the Way They Do',
                        'paragraphs': [
                            'Have you ever wondered why animals act the way they do? Their genes play a huge role in shaping their behavior. All the (1) _____ together act like a big book of instructions. They tell the body what to do and the mind how to behave. There are different versions of the same gene; each version comes from (2) _____ parent. These variants can affect things like the color of the eyes or the texture of the hair. They can also (3) _____ memory and how the animals respond to their surroundings. Imagine these variants like having two apps on your phone for doing the same task, like for listening to music.',
                            'But here’s the fascinating part: it’s not just about having these genes. The environment around them can switch these genes on or off. Think about it like using one of the music apps for streaming and the other for listening to downloaded songs. If you have a good internet connection (environment), it is better to use the first app. Where there is poor (4) _____ connection (different environment), you prefer the other (5) _____.',
                            'We call the on- and off-switches epigenetics. This is like an extra layer on top of genes that can also change how animals behave. For instance, when rat moms take care of their babies, it can change how their (6) _____ act when they grow up and become moms themselves. So, the environment plays a big role in behavior, too!',
                        ],
                    }
                },
            },
        )
        p1_rows = [
            (1, 'All the', 'together act like a big book of instructions.', ['genes']),
            (2, 'each version comes from', 'parent.', ['one']),
            (3, 'They can also', 'memory and how the animals respond...', ['affect']),
            (4, 'Where there is poor', 'connection (different environment),', ['internet']),
            (5, 'you prefer the other', '.', ['app']),
            (6, 'it can change how their', 'act when they grow up...', ['babies']),
        ]
        for idx, before, after, accepted in p1_rows:
            self._upsert_q(
                p1,
                idx,
                Question.QuestionType.GAP_FILL,
                f'Gap {idx}: {before} _____ {after}',
                {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'},
            )

        # PART 2: Q7-14 Information Matching (A-J)
        letters_aj = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
        p2, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=2,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 2 — Information Matching (Q7–14)',
                'duration_minutes': 12,
                'instructions': 'Read the 10 weekend courses & clubs (A–J) and match each person (7–14) to the best letter. Two letters are extra.',
                'config_json': {
                    'info_title': 'Weekend Courses & Clubs Directory (A – J)',
                    'info_texts': [
                        {'letter': 'A', 'title': 'Morning Coffee Speaking Club', 'body': 'Meets every Saturday from 09:00 to 11:00 in a central café. Native-level moderators lead casual English discussions for B1–C1 learners. Free coffee included; no grammar drills.'},
                        {'letter': 'B', 'title': 'Junior Robotics & Coding Lab', 'body': 'Designed exclusively for teenagers aged 12–16. Students build programmable mini-robots using Python every Sunday afternoon. All hardware kits are provided free of charge.'},
                        {'letter': 'C', 'title': 'Intensive IELTS Writing Clinic', 'body': 'A focused 4-week workshop for candidates aiming at Band 7.5+. Every participant submits two essays per week and receives line-by-line written feedback from a former examiner.'},
                        {'letter': 'D', 'title': 'Silk Road Photography Walks', 'body': 'Explore historic streets with a professional photojournalist on Sundays. Open to smartphone and DSLR users alike. Learn natural lighting, composition, and street portraits.'},
                        {'letter': 'E', 'title': 'Online German for Medical Staff', 'body': 'Live evening Zoom classes tailored for doctors and nurses planning to work in Germany. Covers hospital vocabulary, patient dialogues, and Goethe B2 exam preparation.'},
                        {'letter': 'F', 'title': 'Traditional Pottery Studio', 'body': 'Relaxing hands-on clay sculpting and wheel-throwing sessions for complete beginners. Take home your own glazed ceramic mug after two sessions. Materials included.'},
                        {'letter': 'G', 'title': 'Public Speaking & Debate Society', 'body': 'Practice persuasive speeches, structured debates, and overcoming stage fright in front of a supportive audience every Friday evening. Ideal for university students and managers.'},
                        {'letter': 'H', 'title': 'Zero-to-Hero Korean Hangul Bootcamp', 'body': 'Start reading and writing Korean in a single weekend! Tailored for absolute beginners with zero prior knowledge. Includes printed workbook and TOPIK 1 roadmap.'},
                        {'letter': 'I', 'title': 'Mountain Hiking & Eco-Clean Group', 'body': 'Early Sunday bus trips to Chimgan mountains for moderate 10 km hikes. Participants enjoy fresh alpine air while helping collect plastic waste along trails.'},
                        {'letter': 'J', 'title': 'Chess Masters Rapid Tournament', 'body': 'Weekly rated rapid chess matches for players with an ELO rating above 1600. Cash prizes for top three finishers; beginners are advised to join our weekday academy instead.'},
                    ],
                },
            },
        )
        p2_qs = [
            (1, 'Q7. Aziza already speaks good English and wants an informal Saturday morning place to chat without studying textbook grammar.', 'A'),
            (2, 'Q8. Dr. Rustam works long hospital shifts and needs flexible online German lessons focused on medical terminology.', 'E'),
            (3, 'Q9. Dilnoza has never studied Korean before and wants to learn the alphabet quickly over one weekend.', 'H'),
            (4, 'Q10. Bekzod gets nervous presenting ideas at university and wants to build confidence speaking in front of groups.', 'G'),
            (5, 'Q11. Madina scored 6.5 in IELTS Writing and needs detailed individual essay corrections from an experienced examiner.', 'C'),
            (6, 'Q12. Sardor loves taking pictures on his phone and wants to learn better outdoor lighting and framing on Sundays.', 'D'),
            (7, 'Q13. Nilufar is looking for a creative, stress-free craft hobby where she can make a handmade cup even as a beginner.', 'F'),
            (8, 'Q14. Jasur wants an active Sunday outdoor trip in nature that also contributes positively to protecting the environment.', 'I'),
        ]
        for idx, prompt, ans_letter in p2_qs:
            self._upsert_q(
                p2,
                idx,
                Question.QuestionType.MCQ,
                prompt,
                {'options': letters_aj, 'correct_index': letters_aj.index(ans_letter), 'display': 'select'},
            )

        # PART 3: Q15-20 Matching Headings (A-H)
        letters_ah = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        p3, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=3,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 3 — Matching Headings (Q15–20)',
                'duration_minutes': 12,
                'instructions': 'Match each numbered paragraph (15–20) with the most suitable heading (A–H). Two headings are extra.',
                'config_json': {
                    'headings_title': 'Headings — How Sleep Shapes Memory and Learning (A – H)',
                    'headings': [
                        {'letter': 'A', 'text': 'Why pulling all-nighters backfires before exams'},
                        {'letter': 'B', 'text': 'The hidden danger of afternoon caffeine'},
                        {'letter': 'C', 'text': 'How the brain sorts and stores new information at night'},
                        {'letter': 'D', 'text': 'Simple evening habits that improve deep rest'},
                        {'letter': 'E', 'text': 'A widespread myth about productive people'},
                        {'letter': 'F', 'text': 'The surprising link between dreaming and creativity'},
                        {'letter': 'G', 'text': 'Why teenagers naturally wake up later'},
                        {'letter': 'H', 'text': 'Short daytime naps as a memory booster'},
                    ],
                },
            },
        )
        p3_qs = [
            (1, 'Q15. For decades, modern hustle culture celebrated high achievers who claimed to survive on only four hours of sleep. Sleeping less was treated as a badge of dedication, while resting for eight hours was unfairly dismissed as laziness. Today, however, neuroscience has completely overturned this outdated belief.', 'E'),
            (2, 'Q16. Far from being an idle shutdown, sleep is an intensely active maintenance period. During deep non-REM sleep, the hippocampus replays newly learned vocabulary and formulas, transferring fragile short-term memories into permanent long-term storage across the cerebral cortex.', 'C'),
            (3, 'Q17. Students often stay awake until 3:00 AM trying to memorize extra chapters before a major test. Yet laboratory studies prove that sleep-deprived brains lose up to 40 percent of their ability to encode new facts, leading to slower recall and careless errors in the exam hall.', 'A'),
            (4, 'Q18. Later in the night, REM sleep—the stage associated with vivid dreams—plays a different role. Instead of merely storing facts, the dreaming brain connects distant ideas in unexpected ways, explaining why musicians, scientists, and writers frequently wake up with breakthroughs to stubborn problems.', 'F'),
            (5, 'Q19. You do not always need a full night to see cognitive gains. Research conducted with university learners showed that a brief 20-minute nap after an intense afternoon study session significantly improved word retention without causing heavy grogginess.', 'H'),
            (6, 'Q20. Improving sleep quality rarely requires expensive supplements. Keeping a consistent bedtime, dimming bright phone screens an hour before bed, and keeping the bedroom slightly cool are proven, effortless steps that help anyone fall asleep faster and wake up sharper.', 'D'),
        ]
        for idx, prompt, ans_letter in p3_qs:
            self._upsert_q(
                p3,
                idx,
                Question.QuestionType.MCQ,
                prompt,
                {'options': letters_ah, 'correct_index': letters_ah.index(ans_letter), 'display': 'select'},
            )

        # PART 4: Q21-29 Long Academic Passage (4 MCQ + 5 TRUE/FALSE/NO INFORMATION)
        p4, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=4,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 4 — Long Academic Passage (Q21–29)',
                'duration_minutes': 14,
                'instructions': 'Read the passage carefully. Answer Q21–24 (A–D) and Q25–29 (TRUE / FALSE / NO INFORMATION).',
                'config_json': {
                    'passage': {
                        'title': 'The Forgotten Art of Samarkand Paper',
                        'paragraphs': [
                            'Long before modern industrial paper mills existed, the ancient city of Samarkand was celebrated across Eurasia for producing the finest writing paper in the world. Historical chronicles trace the craft back to the eighth century, when papermaking techniques arrived along the Silk Road and were rapidly perfected by Central Asian artisans.',
                            'What set Samarkand paper apart from earlier Chinese or Egyptian papyrus was its extraordinary durability and smooth texture. Instead of wood pulp, masters harvested the inner bark of young mulberry trees. The bark was soaked in clear river water for several days, boiled in large cauldrons, and beaten into a silky white paste using wooden hammers powered by waterwheels along the Siab river.',
                            'Once pressed into thin sheets and dried in the sun, each sheet was polished by hand with a smooth agate stone or seashell. This final step closed tiny surface pores, preventing ink from bleeding and allowing calligraphers to erase small mistakes cleanly without tearing the page. Because mulberry fibers naturally resist insects and yellowing, medieval manuscripts written on Samarkand paper remain remarkably legible more than a thousand years later.',
                            'During the nineteenth century, the arrival of cheap factory-made paper caused traditional workshops to vanish almost completely. For over a hundred years, the ancient recipe seemed lost forever. Fortunately, in the 1990s, master craftsman Zarif Mukhtarov and his family revived the traditional water-powered mill in Konigil village near Samarkand. Today, their handmade paper is once again sought after by international art restorers, historians, and calligraphy studios worldwide.',
                        ],
                    }
                },
            },
        )
        p4_mcqs = [
            (1, 'Q21. When did papermaking first become established in Samarkand according to historical records?', ['In the fifth century', 'In the eighth century', 'In the twelfth century', 'In the nineteenth century'], 1),
            (2, 'Q22. What raw material gave Samarkand paper its exceptional strength?', ['Dried cotton leaves', 'Imported Egyptian papyrus', 'The inner bark of young mulberry trees', 'Recycled silk garments'], 2),
            (3, 'Q23. Why did artisans polish the dried sheets with an agate stone or seashell?', ['To add a golden color to the edges', 'To stop ink from spreading and make corrections easier', 'To make the paper lighter for camel transport', 'To perfume the sheets with river minerals'], 1),
            (4, 'Q24. Who played a key role in reviving Samarkand papermaking in the 1990s?', ['A European museum committee', 'Factory owners from Tashkent', 'Master craftsman Zarif Mukhtarov and his family', 'Medieval calligraphy teachers'], 2),
        ]
        for idx, prompt, opts, correct in p4_mcqs:
            self._upsert_q(p4, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        tfni_opts = ['TRUE', 'FALSE', 'NO INFORMATION']
        p4_tfni = [
            (5, 'Q25. Waterwheels along the Siab river were used to power wooden hammers during production.', 'TRUE'),
            (6, 'Q26. Samarkand paper turned yellow quickly when stored for more than a century.', 'FALSE'),
            (7, 'Q27. Zarif Mukhtarov learned the papermaking recipe from his grandfather in Bukhara.', 'NO INFORMATION'),
            (8, 'Q28. Cheap factory-made paper led to the near disappearance of traditional workshops in the 1800s.', 'TRUE'),
            (9, 'Q29. Today, Konigil handmade paper is exported only to neighboring Central Asian countries.', 'FALSE'),
        ]
        for idx, prompt, ans in p4_tfni:
            self._upsert_q(p4, idx, Question.QuestionType.MCQ, prompt, {'options': tfni_opts, 'correct_index': tfni_opts.index(ans)})

        # PART 5: Q30-35 Academic Passage C1 (4 Summary Gap-Fill + 2 MCQ)
        p5, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=5,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 5 — Academic Passage C1 (Q30–35)',
                'duration_minutes': 12,
                'instructions': 'Complete the summary (Q30–33) using ONE WORD ONLY from the text, then answer Q34–35 (A–D).',
                'config_json': {
                    'passage': {
                        'title': 'Artificial Intelligence in Modern Healthcare',
                        'paragraphs': [
                            'Over the past decade, artificial intelligence (AI) has moved from theoretical computer science laboratories straight into hospital wards. One of its most celebrated breakthroughs lies in medical imaging: deep-learning algorithms trained on millions of X-rays and MRI scans can now detect early-stage tumors with accuracy rivaling—and occasionally surpassing—seasoned radiologists. Because algorithms never suffer from fatigue during long night shifts, they serve as an invaluable second pair of eyes.',
                            'Another transformative area is drug discovery. Historically, developing a single new pharmaceutical compound required more than ten years and billions of dollars in trial-and-error laboratory experiments. Modern AI models can predict how protein molecules fold and interact within hours, narrowing thousands of chemical candidates down to the most promising few before clinical testing even begins.',
                            'Yet healthcare leaders caution against viewing AI as a total replacement for human physicians. Algorithms rely heavily on the datasets used to train them; if historical medical records underrepresent certain ethnic groups or rural populations, automated diagnostic tools risk producing biased recommendations. Furthermore, data privacy remains a pressing concern, as hospitals must safeguard sensitive patient files from cyberattacks.',
                            'Most ethicists agree that the healthiest future is one of "augmented intelligence," where machines handle repetitive pattern recognition while doctors focus on empathy, nuanced ethical judgment, and building genuine trust with patients.',
                        ],
                    }
                },
            },
        )
        p5_gaps = [
            (1, 'Q30', 'AI systems assist radiologists in spotting early', 'on X-rays and MRI scans.', ['tumors', 'tumours']),
            (2, 'Q31', 'Unlike human staff on night shifts, algorithms never experience', '.', ['fatigue']),
            (3, 'Q32', 'In drug discovery, AI models predict how', 'molecules interact in just hours.', ['protein']),
            (4, 'Q33', 'Incomplete historical datasets can cause AI tools to give', 'recommendations.', ['biased']),
        ]
        for idx, qlabel, before, after, accepted in p5_gaps:
            self._upsert_q(
                p5,
                idx,
                Question.QuestionType.GAP_FILL,
                f'{qlabel}. {before} _____ {after}',
                {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'},
            )
        p5_mcqs = [
            (5, 'Q34. What does the author mean by "augmented intelligence" in the final paragraph?', [
                'Replacing hospital doctors completely with robots',
                'Combining AI analytical speed with human empathy and judgment',
                'Allowing patients to diagnose themselves without clinics',
                'Training doctors to write computer code from scratch',
            ], 1),
            (6, 'Q35. What is the overall tone of the writer toward AI in healthcare?', [
                'Completely skeptical and opposed to any hospital use',
                'Overly enthusiastic while ignoring all ethical risks',
                'Balanced—recognizing major breakthroughs alongside real limitations',
                'Indifferent and focused mainly on financial profits',
            ], 2),
        ]
        for idx, prompt, opts, correct in p5_mcqs:
            self._upsert_q(p5, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

    def _seed_cefr_listening(self):
        exam, _ = Exam.objects.update_or_create(
            id='cefr-listening-1',
            defaults={
                'slug': 'cefr-listening-1',
                'title': 'CEFR Multilevel Listening — Test 1 (40 savol)',
                'exam_family': Exam.ExamFamily.CEFR,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'B1 – C1',
                'language': 'english',
                'description': (
                    'O‘zbekiston rasmiy CEFR Listening standarti: 6 ta Part, 40 ta savol (Short Utterances, '
                    'Form Completion, Speaker Matching, Map Labelling, Extended Extracts va Academic Lecture Notes).'
                ),
                'duration_minutes': 40,
                'is_active': True,
                'sort_order': 3,
                'meta_json': {'badge': '40 savol • 40 daq', 'skill': 'listening'},
            },
        )

        # PART 1: Q1-8 Short Utterances
        l1, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=1,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 1 — Short Utterances (Q1–8)',
                'duration_minutes': 6,
                'instructions': 'Listen to 8 short dialogues and choose the best answer (A, B, or C).',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part One. Questions one to eight. Question one. Excuse me, does this bus go to the central railway station? '
                        'No, you need bus number forty-two from across the street. Question two. Would you like me to help you carry those heavy boxes upstairs? '
                        'That would be wonderful, thank you so much! Question three. Have you seen my umbrella anywhere? I thought I left it by the door. '
                        'Oh, I put it in the hallway cupboard so it would dry. Question four. What time does the museum close on Sundays? '
                        'Usually at six, but today there is a special evening exhibition until eight. Question five. Did you enjoy the Italian restaurant last night? '
                        'The pasta was delicious, though we had to wait thirty minutes for a table. Question six. I am afraid I cannot attend Friday morning meeting because of a dentist appointment. '
                        'No problem, I will send you the summary notes afterwards. Question seven. How are you getting to the airport tomorrow? '
                        'My brother offered to drive me since the train is under repair. Question eight. Could you turn down the music a little bit? I am trying to finish my essay. '
                        'Sorry about that, I will put my headphones on right away.'
                    ),
                },
            },
        )
        l1_qs = [
            (1, 'Q1. What does the speaker advise the passenger to do?', ['Stay on the current bus until the station', 'Take bus number 42 from the opposite side', 'Walk to the central railway station'], 1),
            (2, 'Q2. How does the second speaker react to the offer?', ['Politely refuses because the boxes are light', 'Asks to leave the boxes downstairs', 'Gratefully accepts the help'], 2),
            (3, 'Q3. Where is the umbrella now?', ['Inside the hallway cupboard', 'Right next to the front door', 'Outside on the balcony'], 0),
            (4, 'Q4. When does the museum close today?', ['At 6:00 PM', 'At 7:00 PM', 'At 8:00 PM'], 2),
            (5, 'Q5. What was the only negative thing about the restaurant?', ['The pasta was too salty', 'Waiting half an hour for a table', 'The waiters were unfriendly'], 1),
            (6, 'Q6. Why will the speaker miss Friday’s meeting?', ['They have a dentist appointment', 'They are travelling abroad', 'They have to write summary notes'], 0),
            (7, 'Q7. How will the person travel to the airport tomorrow?', ['By train', 'By taxi', 'By car with their brother'], 2),
            (8, 'Q8. What will the second speaker do next?', ['Turn off the computer', 'Wear headphones while listening', 'Move to another room'], 1),
        ]
        for idx, prompt, opts, correct in l1_qs:
            self._upsert_q(l1, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        # PART 2: Q9-14 Form Completion (Gap-Fill)
        l2, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=2,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 2 — Form Completion (Q9–14)',
                'duration_minutes': 6,
                'instructions': 'Listen to the Tashkent Botanical Garden announcement. Write ONE WORD AND/OR A NUMBER for each gap (Q9–14).',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Two. Questions nine to fourteen. Welcome everyone to the Tashkent Botanical Garden Autumn Guided Tour! '
                        'Our tour takes place every Saturday morning, starting promptly at nine thirty from the East Gate. '
                        'The regular adult ticket costs twenty-five thousand soums, while university students pay only fifteen thousand soums upon showing their student card. '
                        'During the two-hour walk, our senior botanist, Mr. Karimov, will introduce over forty rare species of trees, including Japanese maple and ancient oak. '
                        'Halfway through the tour, we will stop at the Greenhouse Pavilion where visitors can enjoy complimentary green tea and local honey. '
                        'Please remember to wear comfortable walking shoes and bring a reusable bottle, as plastic cups are not sold inside the park. '
                        'To reserve your place, send a message to our Telegram channel or call our office before Friday afternoon.'
                    ),
                },
            },
        )
        l2_rows = [
            (1, 'Q9', 'Tour day: Every', 'morning.', ['saturday']),
            (2, 'Q10', 'Meeting point: The', 'Gate at 09:30.', ['east']),
            (3, 'Q11', 'Student ticket price:', 'thousand soums.', ['15', 'fifteen']),
            (4, 'Q12', 'Guide’s surname: Mr.', '(senior botanist).', ['karimov']),
            (5, 'Q13', 'Refreshment stop: The', 'Pavilion (free tea & honey).', ['greenhouse']),
            (6, 'Q14', 'Visitors should bring a reusable', '.', ['bottle']),
        ]
        for idx, qlabel, before, after, accepted in l2_rows:
            self._upsert_q(
                l2,
                idx,
                Question.QuestionType.GAP_FILL,
                f'{qlabel}. {before} _____ {after}',
                {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'},
            )

        # PART 3: Q15-20 Speaker Matching (A-H)
        letters_ah = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        l3, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=3,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 3 — Speaker Matching (Q15–20)',
                'duration_minutes': 7,
                'instructions': 'Listen to 6 speakers talking about learning a foreign language and match each speaker (Q15–20) to statement A–H.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Three. Questions fifteen to twenty. Speaker One: I started learning German three years ago because I wanted to apply for a master degree in Munich. Passing the B2 exam completely changed my academic path. '
                        'Speaker Two: Honestly, I never enjoyed textbooks. What helped me most was watching Korean dramas every evening and repeating dialogues out loud until my pronunciation sounded natural. '
                        'Speaker Three: At first I was terrified of making grammar mistakes in front of others. Joining a weekly speaking club taught me that fluency matters much more than perfection. '
                        'Speaker Four: My company recently opened a branch in Dubai, so my manager offered to sponsor Arabic classes for staff who deal with international clients. '
                        'Speaker Five: I travel solo every summer, and I believe learning even basic phrases shows respect to local people and makes every journey far more meaningful. '
                        'Speaker Six: I use a flashcard app on the metro for twenty minutes every morning. Small daily habits work much better for me than cramming once a week.'
                    ),
                    'headings_title': 'Statements (A – H)',
                    'headings': [
                        {'letter': 'A', 'text': 'Learns mainly by watching films and mimicking speech'},
                        {'letter': 'B', 'text': 'Needed the language to study at a foreign university'},
                        {'letter': 'C', 'text': 'Finds short daily mobile practice the most effective'},
                        {'letter': 'D', 'text': 'Was encouraged to learn by their employer for work'},
                        {'letter': 'E', 'text': 'Overcame the fear of speaking through a group club'},
                        {'letter': 'F', 'text': 'Learns languages to connect with locals while travelling'},
                        {'letter': 'G', 'text': 'Prefers hiring a private native tutor at home'},
                        {'letter': 'H', 'text': 'Stopped learning because the grammar was too hard'},
                    ],
                },
            },
        )
        l3_qs = [
            (1, 'Q15. Speaker 1', 'B'),
            (2, 'Q16. Speaker 2', 'A'),
            (3, 'Q17. Speaker 3', 'E'),
            (4, 'Q18. Speaker 4', 'D'),
            (5, 'Q19. Speaker 5', 'F'),
            (6, 'Q20. Speaker 6', 'C'),
        ]
        for idx, prompt, ans_letter in l3_qs:
            self._upsert_q(
                l3,
                idx,
                Question.QuestionType.MCQ,
                prompt,
                {'options': letters_ah, 'correct_index': letters_ah.index(ans_letter), 'display': 'select'},
            )

        # PART 4: Q21-26 Map Labelling (A-H)
        l4, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=4,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 4 — Map Labelling (Q21–26)',
                'duration_minutes': 7,
                'instructions': 'Listen to the EduSphere Language Center floor plan directions and match each place (Q21–26) to letter A–H on the map.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'map_id': 'edusphere_campus',
                    'audio_script': (
                        'Part Four. Questions twenty-one to twenty-six. Welcome to the EduSphere Language Center! Let me guide you through our floor plan. '
                        'As you walk in through the Main Entrance at the bottom, you will see the Reception Desk straight ahead. '
                        'If you turn immediately left into the bottom-left corner, you will find our Student Cafe, where you can grab coffee between lessons. '
                        'Walking north up the left corridor, directly above the cafe, is the Audio Library, equipped with forty listening booths. '
                        'Now, going back to the entrance and turning right into the bottom-right corner room, that is our Speaking Club Lounge. '
                        'From the Reception Desk, if you walk straight north past the green Courtyard in the middle, the large room in the top-left corner is our Main Exam Hall where official mock tests are held. '
                        'Opposite it, in the top-right corner of the building, is the Teachers Office. '
                        'Finally, right in the top center—directly between the Main Exam Hall and the Teachers Office—you will see the Computer Lab.'
                    ),
                },
            },
        )
        l4_qs = [
            (1, 'Q21. Student Café', 'C'),
            (2, 'Q22. Audio Library', 'F'),
            (3, 'Q23. Speaking Club Lounge', 'A'),
            (4, 'Q24. Main Exam Hall', 'E'),
            (5, 'Q25. Teachers’ Office', 'B'),
            (6, 'Q26. Computer Lab', 'H'),
        ]
        for idx, prompt, ans_letter in l4_qs:
            self._upsert_q(
                l4,
                idx,
                Question.QuestionType.MCQ,
                prompt,
                {'options': letters_ah, 'correct_index': letters_ah.index(ans_letter), 'display': 'select'},
            )

        # PART 5: Q27-34 Extended Extracts (8 MCQ)
        l5, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=5,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 5 — Extended Extracts (Q27–34)',
                'duration_minutes': 8,
                'instructions': 'Listen to 4 extracts (2 questions per extract) and choose A, B, or C.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Five. Questions twenty-seven to thirty-four. Extract One: A radio interview with a young architect about green buildings. '
                        'Host: Why are rooftop gardens becoming so popular in modern cities? Architect: Beyond looking attractive, rooftop gardens absorb rainwater and naturally cool down the building in summer, cutting air-conditioning bills by up to twenty percent. '
                        'Extract Two: Two students discussing an upcoming science exhibition. Student A: Have we finished the poster for our solar car model? Student B: Almost, but the printer ran out of ink, so I emailed the file to the copy shop near the library and we can pick it up at four. '
                        'Extract Three: A podcast about remote work. Speaker: Many people assume working from home automatically increases productivity. However, our survey of five hundred employees showed that without clear boundaries between work and rest, burnout actually rises within six months. '
                        'Extract Four: A librarian explaining the new digital archive. Librarian: Starting this Monday, all historical newspapers from nineteen twenty to nineteen eighty can be searched online for free. You only need to log in with your library membership number to download high-resolution pages.'
                    ),
                },
            },
        )
        l5_qs = [
            (1, 'Q27. [Extract 1 — Green Buildings] What is one main practical benefit of rooftop gardens?', ['They lower summer cooling costs', 'They double the building’s rental price', 'They eliminate the need for elevators'], 0),
            (2, 'Q28. [Extract 1 — Green Buildings] By how much can air-conditioning bills be reduced?', ['Up to 10%', 'Up to 50%', 'Up to 20%'], 2),
            (3, 'Q29. [Extract 2 — Science Exhibition] Why couldn’t the students print the poster themselves?', ['The computer crashed', 'The printer ran out of ink', 'They forgot the USB drive'], 1),
            (4, 'Q30. [Extract 2 — Science Exhibition] When will they collect the printed poster?', ['At 4:00 PM', 'At 2:00 PM', 'Tomorrow morning'], 0),
            (5, 'Q31. [Extract 3 — Remote Work] How many employees took part in the survey?', ['200', '1,000', '500'], 2),
            (6, 'Q32. [Extract 3 — Remote Work] What risk does the speaker highlight about working from home?', ['Higher commuting expenses', 'Burnout when work and rest are not separated', 'Lack of internet access'], 1),
            (7, 'Q33. [Extract 4 — Digital Archive] Which period of newspapers is now available online?', ['1920 to 1980', '1900 to 1950', '1980 to 2020'], 0),
            (8, 'Q34. [Extract 4 — Digital Archive] What do users need in order to download pages?', ['A credit card payment', 'Special permission from the director', 'A library membership number'], 2),
        ]
        for idx, prompt, opts, correct in l5_qs:
            self._upsert_q(l5, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        # PART 6: Q35-40 Academic Lecture Notes (Gap-Fill)
        l6, _ = ExamSection.objects.update_or_create(
            exam=exam,
            order_no=6,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 6 — Academic Lecture Notes (Q35–40)',
                'duration_minutes': 6,
                'instructions': 'Listen to the university lecture on Silk Road Architecture. Complete Q35–40 using ONE WORD ONLY.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Six. Questions thirty-five to forty. Today we examine how ancient Silk Road cities like Samarkand and Bukhara designed buildings that survived extreme desert climates for centuries. '
                        'First, builders relied heavily on baked brick, which stored heat during freezing winter nights and kept interiors remarkably cool in summer. '
                        'Second, almost every major madrasa was built around a central courtyard featuring a small water pool to increase humidity. '
                        'Third, the famous turquoise domes were not merely decorative; their curved shape reflected harsh sunlight away from the roof. '
                        'Inside the walls, clever wind towers captured high breezes and directed fresh air downward into living spaces. '
                        'Historians also note that caravanserais along trade routes served not only as inns for merchants, but as centers for exchanging mathematics, astronomy, and medicine. '
                        'Today, modern sustainable architects are studying these traditional techniques to reduce global energy consumption.'
                    ),
                },
            },
        )
        l6_rows = [
            (1, 'Q35', 'Primary building material used for thermal insulation: baked', '.', ['brick', 'bricks']),
            (2, 'Q36', 'Madrasas were centered around a', 'with a water pool.', ['courtyard']),
            (3, 'Q37', 'Curved turquoise', 'helped reflect strong summer sunlight.', ['domes', 'dome']),
            (4, 'Q38', 'Wind', 'channelled cool breezes down into rooms.', ['towers', 'tower']),
            (5, 'Q39', 'Caravanserais hosted travelling', 'and scientific exchange.', ['merchants', 'merchant']),
            (6, 'Q40', 'Modern architects study these methods to lower', 'consumption.', ['energy']),
        ]
        for idx, qlabel, before, after, accepted in l6_rows:
            self._upsert_q(
                l6,
                idx,
                Question.QuestionType.GAP_FILL,
                f'{qlabel}. {before} _____ {after}',
                {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'},
            )

    def _seed_cefr_writing(self):
        writing_tests = [
            {
                'id': 'cefr-writing-1',
                'sort_order': 4,
                'title': 'CEFR Multilevel Writing — Test 1 (Swimming Club)',
                'description': 'O‘zbekiston rasmiy CEFR Writing standarti (60 daq): Task 1.1 (Informal letter ~50 so‘z), Task 1.2 (Formal letter 120–150 so‘z) va Part 2 (Online discussion 180–200 so‘z). AI bilan avtomatik tahlil.',
                'part1_title': 'Message from the Swimming Club Manager',
                'part1_paragraphs': [
                    'You received a message from your swimming club manager:',
                    'Dear Member,\nDue to increased taxes, we are planning to change our pricing system.\n• Do you think we should increase the membership fee?\n• Should we reduce the lesson hours instead?\n• Or should we provide extra training sessions at a higher price?\nPlease share your opinion and suggestions.\nBest wishes,\nThe Swimming Club Manager',
                ],
                't11_prompt': 'Write a short email to your friend who also attends this swimming club. Explain the situation, give your opinion, and suggest the best option. (Write about 50 words.)',
                't12_prompt': 'Write an email to the swimming club manager. Express your opinion, suggest the best option, and give reasons. (Write 120–150 words.)',
                'p2_title': 'Online Discussion Topic',
                'p2_paragraphs': [
                    'You are participating in an online discussion for students. Give your opinion with reasons and examples.',
                    'Question: “Many sports clubs are increasing their prices. Why is this happening, and how does it affect people?”',
                ],
                'p2_prompt': 'Write your response to the online discussion question above with clear reasons and examples. (Write 180–200 words.)',
            },
            {
                'id': 'cefr-writing-2',
                'sort_order': 5,
                'title': 'CEFR Multilevel Writing — Test 2 (City Library)',
                'description': 'Rasmiy CEFR Writing (60 daq): City Library mavzusida Informal letter, Formal letter va Online discussion. AI bilan avtomatik baholash.',
                'part1_title': 'Message from the City Library Director',
                'part1_paragraphs': [
                    'You received a message from your local city library director:',
                    'Dear Reader,\nWe are planning to reorganize our library services next month to save operating costs.\n• Should we close the library earlier on weekdays?\n• Should we introduce a small annual membership fee for borrowing books?\n• Or should we replace some printed books with digital e-books?\nPlease let us know what you think.\nKind regards,\nThe City Library Director',
                ],
                't11_prompt': 'Write a short email to your friend who often studies at the city library with you. Tell them about the changes, share your feelings, and suggest what you both can do. (Write about 50 words.)',
                't12_prompt': 'Write an email to the library director. Share your opinion about the proposed changes, recommend the most suitable option, and explain your reasons clearly. (Write 120–150 words.)',
                'p2_title': 'Online Discussion Forum',
                'p2_paragraphs': [
                    'You are participating in an online discussion forum for university students. Give your opinion with reasons and examples.',
                    'Question: “Will digital books completely replace traditional paper libraries in the future? Give your opinion with reasons and examples.”',
                ],
                'p2_prompt': 'Write your response to the online discussion forum question above. (Write 180–200 words.)',
            },
            {
                'id': 'cefr-writing-3',
                'sort_order': 6,
                'title': 'CEFR Multilevel Writing — Test 3 (English Club)',
                'description': 'Rasmiy CEFR Writing (60 daq): English Club mavzusida Task 1.1, Task 1.2 va Part 2 Essay. AI bilan batafsil tahlil.',
                'part1_title': 'Message from the English Club Coordinator',
                'part1_paragraphs': [
                    'You received a message from your university English Club coordinator:',
                    'Dear Club Member,\nOur English Speaking Club has grown significantly this semester, and our current room is too small.\n• Should we divide members into two separate groups by level?\n• Should we move half of our weekly meetings online?\n• Or should we rent a larger hall on weekends?\nWe would love to hear your thoughts.\nBest regards,\nEnglish Club Coordinator',
                ],
                't11_prompt': 'Write a short message to your classmate who is also in the English Club. Explain the news, say which option you prefer, and ask what they think. (Write about 50 words.)',
                't12_prompt': 'Write a formal email to the English Club coordinator. Explain your view on the problem, suggest the best solution for all members, and support your choice with reasons. (Write 120–150 words.)',
                'p2_title': 'Online Discussion for Language Learners',
                'p2_paragraphs': [
                    'You are participating in an online discussion for language learners. Give your opinion with reasons and examples.',
                    'Question: “Is learning a foreign language online as effective as studying in a traditional classroom? Why or why not?”',
                ],
                'p2_prompt': 'Write your essay answering the online discussion question above. (Write 180–200 words.)',
            },
        ]

        for wt in writing_tests:
            exam, _ = Exam.objects.update_or_create(
                id=wt['id'],
                defaults={
                    'slug': wt['id'],
                    'title': wt['title'],
                    'exam_family': Exam.ExamFamily.CEFR,
                    'exam_type': Exam.ExamType.SECTION,
                    'level_code': 'B1 – C1',
                    'language': 'english',
                    'description': wt['description'],
                    'duration_minutes': 60,
                    'is_active': True,
                    'sort_order': wt['sort_order'],
                    'meta_json': {'badge': '3 task • 60 daq', 'skill': 'writing'},
                },
            )

            s1, _ = ExamSection.objects.update_or_create(
                exam=exam,
                order_no=1,
                defaults={
                    'skill': ExamSection.Skill.WRITING,
                    'title': 'Task 1.1 — Informal Letter (~50 words)',
                    'duration_minutes': 10,
                    'instructions': 'Do‘stingizga qisqa norasmiy xat yozing. Tavsiya etilgan hajm: ~50 so‘z.',
                    'config_json': {
                        'passage': {'title': wt['part1_title'], 'paragraphs': wt['part1_paragraphs']},
                    },
                },
            )
            self._upsert_q(
                s1,
                1,
                Question.QuestionType.WRITING,
                wt['t11_prompt'],
                {'min_words': 45, 'max_words': 70, 'target_label': '~50 so‘z'},
                points=10,
            )

            s2, _ = ExamSection.objects.update_or_create(
                exam=exam,
                order_no=2,
                defaults={
                    'skill': ExamSection.Skill.WRITING,
                    'title': 'Task 1.2 — Formal Letter (120–150 words)',
                    'duration_minutes': 15,
                    'instructions': 'Rasmiy xat yozing va taklifingizni asoslab bering. Tavsiya etilgan hajm: 120–150 so‘z.',
                    'config_json': {
                        'passage': {'title': wt['part1_title'], 'paragraphs': wt['part1_paragraphs']},
                    },
                },
            )
            self._upsert_q(
                s2,
                1,
                Question.QuestionType.WRITING,
                wt['t12_prompt'],
                {'min_words': 120, 'max_words': 150, 'target_label': '120–150 so‘z'},
                points=15,
            )

            s3, _ = ExamSection.objects.update_or_create(
                exam=exam,
                order_no=3,
                defaults={
                    'skill': ExamSection.Skill.WRITING,
                    'title': 'Part 2 — Online Discussion (180–200 words)',
                    'duration_minutes': 35,
                    'instructions': 'Fikringizni aniq sabablar va misollar bilan bayon qiling. Tavsiya etilgan hajm: 180–200 so‘z.',
                    'config_json': {
                        'passage': {'title': wt['p2_title'], 'paragraphs': wt['p2_paragraphs']},
                    },
                },
            )
            self._upsert_q(
                s3,
                1,
                Question.QuestionType.WRITING,
                wt['p2_prompt'],
                {'min_words': 180, 'max_words': 200, 'target_label': '180–200 so‘z'},
                points=25,
            )

    def _seed_cefr_speaking(self):
        speaking_tests = [
            {
                'id': 'cefr-speaking-1',
                'sort_order': 7,
                'title': 'CEFR Multilevel Speaking — Test 1 (Study & Goals)',
                'description': 'Rasmiy 4 qismli CEFR Speaking (Part 1.1, Part 1.2 rasmlar qiyoslash, Part 2 va Part 3 FOR/AGAINST muhokama). Groq Whisper + AI tahlil.',
                'p11_qs': [
                    'Can you describe the area where you live?',
                    'What do you usually enjoy doing in your free time?',
                    'Do you prefer spending weekends with friends or with your family? Why?',
                ],
                'p12_photos': ['/static/assets/cefr/study-alone.jpg', '/static/assets/cefr/study-group.jpg'],
                'p12_qs': [
                    'Describe what you see in these two pictures and compare the two ways of studying.',
                    'What are the advantages of studying on your own?',
                    'Why do many students learn better in a group?',
                ],
                'p2_photos': ['/static/assets/cefr/ambitious-goal.jpg'],
                'p2_prompt': (
                    '1) Describe an ambitious goal that you set for yourself.\n'
                    '2) How did it affect your personal and your professional life?\n'
                    '3) Are there any drawbacks to being a very ambitious person?'
                ),
                'p3_topic': 'Handwriting should still be taught in schools.',
                'p3_for': [
                    'writing by hand helps children remember what they learn',
                    'develops fine motor control and concentration',
                    'pen and paper always work, with no battery or signal',
                ],
                'p3_against': [
                    'almost all adult work is now done on a keyboard',
                    'those hours could be spent on digital skills instead',
                    'typing is faster and far easier for everyone to read',
                ],
            },
            {
                'id': 'cefr-speaking-2',
                'sort_order': 8,
                'title': 'CEFR Multilevel Speaking — Test 2 (Lifestyle & Travel)',
                'description': 'Rasmiy 4 qismli CEFR Speaking: kundalik hayot, rasmlar qiyoslash, sayohat va Electric Cars FOR/AGAINST muhokamasi.',
                'p11_qs': [
                    'What is your favourite meal of the day and why?',
                    'How often do you go shopping for fresh food?',
                    'What kind of transport do you use most often in your city?',
                ],
                'p12_photos': ['/static/assets/practice/test-1.jpg', '/static/assets/practice/test-2.jpg'],
                'p12_qs': [
                    'Compare what the people are doing in these two pictures.',
                    'Do you prefer eating home-cooked meals or buying ready-made food?',
                    'Why are local farmers markets becoming popular again?',
                ],
                'p2_photos': ['/static/assets/practice/test-3.jpg'],
                'p2_prompt': (
                    '1) Describe a memorable journey you have taken recently.\n'
                    '2) Who did you travel with and what made the trip special?\n'
                    '3) How does travelling help people broaden their horizons?'
                ),
                'p3_topic': 'Electric cars should completely replace petrol cars.',
                'p3_for': [
                    'zero tailpipe emissions reduce urban air pollution',
                    'much lower fuel and maintenance costs over time',
                    'quieter engines create calmer, healthier city streets',
                ],
                'p3_against': [
                    'high upfront purchase price for average families',
                    'charging stations are still limited outside big cities',
                    'battery production and recycling have environmental costs',
                ],
            },
            {
                'id': 'cefr-speaking-3',
                'sort_order': 9,
                'title': 'CEFR Multilevel Speaking — Test 3 (Work & Teamwork)',
                'description': 'Rasmiy 4 qismli CEFR Speaking: ta’lim, rasm qiyoslash, jamoaviy ish va Remote Work FOR/AGAINST muhokamasi.',
                'p11_qs': [
                    'Why did you decide to learn English?',
                    'What is the most challenging part of learning a foreign language for you?',
                    'Where would you like to live or work in five years?',
                ],
                'p12_photos': ['/static/assets/cefr/study-alone.jpg', '/static/assets/practice/test-3.jpg'],
                'p12_qs': [
                    'Describe and compare the environments shown in these two photos.',
                    'How important is it to balance work or study with travel and rest?',
                    'What helps you stay focused when you have an important deadline?',
                ],
                'p2_photos': ['/static/assets/cefr/study-group.jpg'],
                'p2_prompt': (
                    '1) Describe a time when you worked successfully in a team.\n'
                    '2) What role did you play and what challenges did the group face?\n'
                    '3) What qualities make someone a great team leader?'
                ),
                'p3_topic': 'Working from home should become the standard for office jobs.',
                'p3_for': [
                    'saves hours of daily commuting time and transport costs',
                    'allows flexible schedules and better work-life balance',
                    'companies can hire talented people from any region',
                ],
                'p3_against': [
                    'reduces spontaneous teamwork and mentorship for juniors',
                    'can cause social isolation and blurred work-home boundaries',
                    'depends heavily on stable home internet and quiet workspace',
                ],
            },
        ]

        for st in speaking_tests:
            exam, _ = Exam.objects.update_or_create(
                id=st['id'],
                defaults={
                    'slug': st['id'],
                    'title': st['title'],
                    'exam_family': Exam.ExamFamily.CEFR,
                    'exam_type': Exam.ExamType.SECTION,
                    'level_code': 'B1 – C1',
                    'language': 'english',
                    'description': st['description'],
                    'duration_minutes': 15,
                    'is_active': True,
                    'sort_order': st['sort_order'],
                    'meta_json': {'badge': '4 Part • 15 daq', 'skill': 'speaking'},
                },
            )

            # Part 1.1: 3 short personal questions (30s each)
            p11, _ = ExamSection.objects.update_or_create(
                exam=exam,
                order_no=1,
                defaults={
                    'skill': ExamSection.Skill.SPEAKING,
                    'title': 'Part 1.1 — Personal Questions (30s)',
                    'duration_minutes': 3,
                    'instructions': 'Har bir savolga 30 soniya ichida javob bering. Mikrofon tugmasini bosib ovozingizni yozib oling.',
                    'config_json': {'prep_sec': 5, 'speak_sec': 30},
                },
            )
            for idx, q_text in enumerate(st['p11_qs'], start=1):
                self._upsert_q(
                    p11,
                    idx,
                    Question.QuestionType.SPEAKING_PROMPT,
                    q_text,
                    {'prep_sec': 5, 'speak_sec': 30},
                    points=5,
                )

            # Part 1.2: 2 photos + 3 questions (40s each)
            p12, _ = ExamSection.objects.update_or_create(
                exam=exam,
                order_no=2,
                defaults={
                    'skill': ExamSection.Skill.SPEAKING,
                    'title': 'Part 1.2 — Picture Comparison (40s)',
                    'duration_minutes': 4,
                    'instructions': 'Chapdagi ikkita rasmga qarang va har bir savolga 40 soniyagacha javob bering.',
                    'config_json': {'photos': st['p12_photos'], 'prep_sec': 5, 'speak_sec': 40},
                },
            )
            for idx, q_text in enumerate(st['p12_qs'], start=1):
                self._upsert_q(
                    p12,
                    idx,
                    Question.QuestionType.SPEAKING_PROMPT,
                    q_text,
                    {'prep_sec': 5, 'speak_sec': 40},
                    points=5,
                )

            # Part 2: 1 photo + 3 combined questions (60s prep -> 120s speak)
            p2, _ = ExamSection.objects.update_or_create(
                exam=exam,
                order_no=3,
                defaults={
                    'skill': ExamSection.Skill.SPEAKING,
                    'title': 'Part 2 — Extended Topic (2 min)',
                    'duration_minutes': 4,
                    'instructions': 'Rasm va 3 ta savolga qarang. 1 daqiqa tayyorlanib, 2 daqiqa davomida uchala savolga birgalikda javob bering.',
                    'config_json': {'photos': st['p2_photos'], 'prep_sec': 60, 'speak_sec': 120},
                },
            )
            self._upsert_q(
                p2,
                1,
                Question.QuestionType.SPEAKING_PROMPT,
                st['p2_prompt'],
                {'prep_sec': 60, 'speak_sec': 120},
                points=15,
            )

            # Part 3: FOR / AGAINST balanced argument (60s prep -> 120s speak)
            p3, _ = ExamSection.objects.update_or_create(
                exam=exam,
                order_no=4,
                defaults={
                    'skill': ExamSection.Skill.SPEAKING,
                    'title': 'Part 3 — FOR / AGAINST Discussion (2 min)',
                    'duration_minutes': 4,
                    'instructions': 'Chapdagi mavzu va FOR/AGAINST bandlaridan foydalanib, 2 daqiqa davomida muvozanatli fikr bildiring.',
                    'config_json': {
                        'debate_topic': st['p3_topic'],
                        'for_points': st['p3_for'],
                        'against_points': st['p3_against'],
                        'prep_sec': 60,
                        'speak_sec': 120,
                    },
                },
            )
            self._upsert_q(
                p3,
                1,
                Question.QuestionType.SPEAKING_PROMPT,
                f"Give a balanced 2-minute argument on the topic: \"{st['p3_topic']}\" (Use points from both FOR and AGAINST lists.)",
                {'prep_sec': 60, 'speak_sec': 120},
                points=15,
            )

    def _seed_cefr_full_mock(self):
        """Rasmiy CEFR Multilevel Full Mock: Listening (40) + Reading (35) + Writing (3) + Speaking (8) = 86 savol."""
        full_exam, _ = Exam.objects.update_or_create(
            id='cefr-full-mock-1',
            defaults={
                'slug': 'cefr-full-mock-1',
                'title': 'CEFR Multilevel Full Mock — Test 1 (4 ta ko‘nikma)',
                'exam_family': Exam.ExamFamily.CEFR,
                'exam_type': Exam.ExamType.MOCK,
                'level_code': 'B1 – C1 • 75 ball',
                'language': 'english',
                'description': (
                    'O‘zbekiston rasmiy CEFR Multilevel to‘liq sinov imtihoni: '
                    '1) Listening (6 Part, 40 savol), 2) Reading (5 Part, 35 savol), '
                    '3) Writing (3 topshiriq, AI tahlil), 4) Speaking (4 Part, AI tahlil).'
                ),
                'duration_minutes': 175,
                'is_active': True,
                'sort_order': 1,
                'meta_json': {
                    'badge': 'Full Mock • 175 daq',
                    'skill': 'full',
                    'stages': [
                        {'skill': 'listening', 'exam_id': 'cefr-listening-1', 'title': 'Listening', 'meta': '6 Part • 40 savol • 40 daq', 'icon': '🎧'},
                        {'skill': 'reading', 'exam_id': 'cefr-reading-1', 'title': 'Reading', 'meta': '5 Part • 35 savol • 60 daq', 'icon': '📖'},
                        {'skill': 'writing', 'exam_id': 'cefr-writing-1', 'title': 'Writing', 'meta': '3 topshiriq • 60 daq', 'icon': '✍️'},
                        {'skill': 'speaking', 'exam_id': 'cefr-speaking-1', 'title': 'Speaking', 'meta': '4 Part • ~15 daq', 'icon': '🎤'},
                    ],
                },
            },
        )

        # Ketma-ketlik: Listening -> Reading -> Writing -> Speaking
        source_ids = [
            ('cefr-listening-1', '🎧 Listening'),
            ('cefr-reading-1', '📖 Reading'),
            ('cefr-writing-1', '✍️ Writing'),
            ('cefr-speaking-1', '🎤 Speaking'),
        ]

        next_order = 1
        for src_id, prefix in source_ids:
            src_sections = ExamSection.objects.filter(exam_id=src_id).prefetch_related('questions').order_by('order_no')
            for src_sec in src_sections:
                dst_sec, _ = ExamSection.objects.update_or_create(
                    exam=full_exam,
                    order_no=next_order,
                    defaults={
                        'skill': src_sec.skill,
                        'title': f'{prefix}: {src_sec.title}',
                        'duration_minutes': src_sec.duration_minutes,
                        'instructions': src_sec.instructions,
                        'config_json': src_sec.config_json,
                    },
                )
                for q in src_sec.questions.all().order_by('order_no'):
                    self._upsert_q(
                        dst_sec,
                        q.order_no,
                        q.q_type,
                        q.prompt,
                        q.payload_json,
                        points=q.points,
                    )
                next_order += 1
