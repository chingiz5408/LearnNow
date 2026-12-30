from django.core.management.base import BaseCommand

from exams.models import Exam, ExamSection, Question


class Command(BaseCommand):
    help = "CEFR Reading (Test 2, 3), Listening (Test 2, 3) va Full Mock (Test 2, 3) imtihonlarini bazaga yuklaydi."

    def handle(self, *args, **options):
        self._seed_reading_2()
        self._seed_reading_3()
        self._seed_listening_2()
        self._seed_listening_3()
        self._seed_full_mock('cefr-full-mock-2', 'CEFR Multilevel Full Mock — Test 2 (4 ta ko‘nikma)', 2, 2)
        self._seed_full_mock('cefr-full-mock-3', 'CEFR Multilevel Full Mock — Test 3 (4 ta ko‘nikma)', 3, 3)
        self.stdout.write(
            self.style.SUCCESS(
                "CEFR Reading (Test 2-3), Listening (Test 2-3) va Full Mock (Test 2-3) muvaffaqiyatli yuklandi!"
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

    def _seed_reading_2(self):
        exam, _ = Exam.objects.update_or_create(
            id='cefr-reading-2',
            defaults={
                'slug': 'cefr-reading-2',
                'title': 'CEFR Multilevel Reading — Test 2 (35 savol)',
                'exam_family': Exam.ExamFamily.CEFR,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'B1 – C1',
                'language': 'english',
                'description': 'Rasmiy CEFR Reading (5 Part, 35 savol, 60 daq): Bees Dance, Youth Programs, Bilingual Brains, Solar Villages va Microplastics.',
                'duration_minutes': 60,
                'is_active': True,
                'sort_order': 10,
                'meta_json': {'badge': '35 savol • 60 daq', 'skill': 'reading'},
            },
        )

        # Part 1: Q1-6
        p1, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=1,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 1 — Gap-Fill Text (Q1–6)',
                'duration_minutes': 10,
                'instructions': 'Read the text. Fill in each gap (1–6) with ONE WORD ONLY from the rest of the text.',
                'config_json': {
                    'passage': {
                        'title': 'How Honeybees Communicate Through Dance',
                        'paragraphs': [
                            'Honeybees live in large colonies where teamwork is essential for survival. Whenever a scout bee discovers a rich patch of flowers, she flies back to the hive to inform the other workers. Instead of using sound alone, she performs a remarkable movement known as the waggle (1) _____.',
                            'During this dance, the bee walks in a figure-eight pattern while shaking her abdomen. The angle of her movement shows the exact (2) _____ of the flowers relative to the sun. If the food source is very far away, the bee shakes for a longer (3) _____ of time so that her sisters know how much energy the flight will take.',
                            'Other bees gather closely around the dancer and touch her with their antennae to sense the vibrations and smell the (4) _____ of the nectar she collected. Within minutes, dozens of workers leave the (5) _____ and fly straight toward the new meadow. Scientists admire this system because even tiny insects can share complex (6) _____ accurately.',
                        ],
                    }
                },
            },
        )
        for idx, before, after, accepted in [
            (1, 'known as the waggle', '.', ['dance']),
            (2, 'shows the exact', 'of the flowers relative to the sun.', ['direction', 'angle']),
            (3, 'shakes for a longer', 'of time so that her sisters know...', ['period', 'amount', 'length']),
            (4, 'smell the', 'of the nectar she collected.', ['scent', 'smell', 'nectar']),
            (5, 'dozens of workers leave the', 'and fly straight toward...', ['hive']),
            (6, 'can share complex', 'accurately.', ['information', 'messages']),
        ]:
            self._upsert_q(p1, idx, Question.QuestionType.GAP_FILL, f'Gap {idx}: {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        # Part 2: Q7-14
        letters_aj = list('ABCDEFGHIJ')
        p2, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=2,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 2 — Information Matching (Q7–14)',
                'duration_minutes': 12,
                'instructions': 'Match each student (Q7–14) with the most suitable summer program (A–J). Two letters are extra.',
                'config_json': {
                    'info_title': 'Youth Summer Programs & Workshops (A – J)',
                    'info_texts': [
                        {'letter': 'A', 'title': 'Young Journalists Newsroom', 'body': 'Learn how to interview local experts, fact-check articles, and publish a weekly digital magazine. Runs Monday to Thursday mornings.'},
                        {'letter': 'B', 'title': 'Green City Gardening Initiative', 'body': 'Spend sunny mornings planting trees and native flowers in neighborhood parks. Free lunch and eco-volunteer certificate provided.'},
                        {'letter': 'C', 'title': 'Web Design & UI Bootcamp', 'body': 'Build modern responsive websites from scratch using HTML, CSS, and Figma. No prior coding experience needed; laptops provided.'},
                        {'letter': 'D', 'title': 'Classical Guitar Summer Academy', 'body': 'Daily afternoon acoustic guitar lessons with conservatory instructors, ending with a live family concert at the end of July.'},
                        {'letter': 'E', 'title': 'Culinary Arts & Pastry Lab', 'body': 'Hands-on baking and healthy cooking classes for teens who want to master bread, desserts, and international street food.'},
                        {'letter': 'F', 'title': 'First Aid & Lifeguard Training', 'body': 'Certified Red Crescent trainers teach emergency response, CPR, and pool safety skills. Open to ages 16+ who can swim 200 meters.'},
                        {'letter': 'G', 'title': 'Startup Pitch & Finance Camp', 'body': 'Work in teams to design a business plan, manage a virtual budget, and pitch your startup idea to real investors on Friday.'},
                        {'letter': 'H', 'title': 'Evening Watercolor & Sketch Club', 'body': 'Relaxed outdoor painting sessions in historic courtyards from 18:00 to 20:00. All brushes, paper, and paints included.'},
                        {'letter': 'I', 'title': 'Olympic Swimming Conditioning', 'body': 'High-intensity morning lap training strictly for competitive swimmers preparing for regional championships.'},
                        {'letter': 'J', 'title': 'Amateur Astronomy Night Camp', 'body': 'Weekend trips outside the city to observe planets and meteor showers through professional telescopes with university physicists.'},
                    ],
                },
            },
        )
        for idx, prompt, ans in [
            (1, 'Q7. Kamola loves writing stories and wants to learn how to interview people and create an online magazine.', 'A'),
            (2, 'Q8. Timur dreams of launching his own company and wants practice presenting a business idea to investors.', 'G'),
            (3, 'Q9. Lola works part-time during the day and wants a relaxing evening art class where materials are supplied.', 'H'),
            (4, 'Q10. Sherzod is fascinated by stars and planets and wants to use real telescopes away from city lights.', 'J'),
            (5, 'Q11. Malika is a strong swimmer aged 17 who wants an official emergency rescue and CPR certificate.', 'F'),
            (6, 'Q12. Rustam has never coded before but wants to create his own website using laptops provided by the school.', 'C'),
            (7, 'Q13. Ziyoda enjoys cooking at home and wants to learn professional pastry and international recipes.', 'E'),
            (8, 'Q14. Bobur wants to volunteer outdoors in nature and earn a certificate while helping make his city greener.', 'B'),
        ]:
            self._upsert_q(p2, idx, Question.QuestionType.MCQ, prompt, {'options': letters_aj, 'correct_index': letters_aj.index(ans), 'display': 'select'})

        # Part 3: Q15-20
        letters_ah = list('ABCDEFGH')
        p3, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=3,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 3 — Matching Headings (Q15–20)',
                'duration_minutes': 12,
                'instructions': 'Match each paragraph (Q15–20) with the best heading (A–H). Two headings are extra.',
                'config_json': {
                    'headings_title': 'Headings — The Science of Bilingual Brains (A – H)',
                    'headings': [
                        {'letter': 'A', 'text': 'Faster recovery and protection in older age'},
                        {'letter': 'B', 'text': 'Why children mix words without being confused'},
                        {'letter': 'C', 'text': 'Stronger focus and switching between tasks'},
                        {'letter': 'D', 'text': 'Why grammar books are no longer printed'},
                        {'letter': 'E', 'text': 'How two languages stay active at the same time'},
                        {'letter': 'F', 'text': 'Benefits of learning a new language as an adult'},
                        {'letter': 'G', 'text': 'Economic advantages for global companies'},
                        {'letter': 'H', 'text': 'Growing empathy and cultural perspective'},
                    ],
                },
            },
        )
        for idx, prompt, ans in [
            (1, 'Q15. Brain scans reveal that when a bilingual person speaks one language, the second language does not switch off. Both vocabularies remain awake simultaneously, forcing the brain to select the right word constantly.', 'E'),
            (2, 'Q16. Because bilingual speakers practice filtering out the unused language every day, their executive control network grows stronger. Psychologists find they often switch between complex mental tasks more smoothly than monolinguals.', 'C'),
            (3, 'Q17. Parents sometimes worry when toddlers combine words from two languages in one sentence. Linguists explain that this "code-switching" is actually a smart communication strategy, not a sign of delayed speech.', 'B'),
            (4, 'Q18. Understanding two linguistic systems also trains learners to see situations from another person’s point of view. Studies show bilingual children frequently recognize what a listener knows or does not know earlier in life.', 'H'),
            (5, 'Q19. You do not need to grow up bilingual to enjoy cognitive gains. Adults who start studying a foreign language in their thirties or forties still form dense new neural pathways and sharpen working memory.', 'F'),
            (6, 'Q20. Perhaps the most encouraging discovery comes from medical clinics: lifelong bilinguals often experience symptoms of age-related memory decline four to five years later than people who speak only one language.', 'A'),
        ]:
            self._upsert_q(p3, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ah, 'correct_index': letters_ah.index(ans), 'display': 'select'})

        # Part 4: Q21-29
        p4, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=4,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 4 — Long Passage (Q21–29)',
                'duration_minutes': 14,
                'instructions': 'Read the passage. Answer Q21–24 (A–D) and Q25–29 (TRUE / FALSE / NO INFORMATION).',
                'config_json': {
                    'passage': {
                        'title': 'The Solar-Powered Villages of Central Asia',
                        'paragraphs': [
                            'With more than three hundred sunny days every year, Central Asia possesses some of the richest solar energy potential on the planet. For decades, however, remote mountain and desert villages relied on expensive diesel generators or fragile overhead power lines that frequently failed during winter storms.',
                            'Over the past five years, community-led microgrid projects have transformed daily life in dozens of rural settlements. By installing shared solar panels on school roofs and connecting them to lithium battery banks, engineers have created reliable local electricity networks that operate independently from distant urban power plants.',
                            'The social impact has been immediate. Rural clinics can now refrigerate vaccines around the clock without fear of sudden blackouts, while students study comfortably under bright LED lamps after sunset. Local farmers have also replaced noisy fuel pumps with solar-powered drip irrigation, saving both money and scarce groundwater.',
                            'To ensure long-term success, project organizers train young residents from each village as certified solar technicians. Rather than waiting days for outside specialists to arrive, these local technicians inspect panels, clean desert dust from glass surfaces, and repair wiring within hours.',
                        ],
                    }
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q21. Why did remote villages previously struggle with electricity?', ['They had too few sunny days', 'Diesel generators were costly and power lines failed in storms', 'Local residents refused to use electricity', 'Rivers froze for ten months each year'], 1),
            (2, 'Q22. Where are the shared solar panels commonly installed?', ['On top of local school roofs', 'Inside underground tunnels', 'Floating on desert lakes', 'Along international highways'], 0),
            (3, 'Q23. How have rural clinics benefited from the microgrids?', ['They doubled their building size', 'They can keep vaccines refrigerated continuously', 'They no longer need doctors', 'They export electricity to Europe'], 1),
            (4, 'Q24. How do organizers guarantee the systems stay well maintained?', ['By flying engineers from abroad every week', 'By replacing all batteries every month', 'By training local youth as certified solar technicians', 'By shutting down grids during summer'], 2),
        ]:
            self._upsert_q(p4, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        tfni = ['TRUE', 'FALSE', 'NO INFORMATION']
        for idx, prompt, ans in [
            (5, 'Q25. Central Asia enjoys over 300 days of sunshine annually.', 'TRUE'),
            (6, 'Q26. The solar microgrids still depend completely on urban power plants to work.', 'FALSE'),
            (7, 'Q27. Farmers using solar drip irrigation save both money and groundwater.', 'TRUE'),
            (8, 'Q28. Every household pays a fixed monthly fee of 50 dollars for the microgrid.', 'NO INFORMATION'),
            (9, 'Q29. Local technicians must wait several days for outside experts to clean dust off panels.', 'FALSE'),
        ]:
            self._upsert_q(p4, idx, Question.QuestionType.MCQ, prompt, {'options': tfni, 'correct_index': tfni.index(ans)})

        # Part 5: Q30-35
        p5, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=5,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 5 — Academic Passage C1 (Q30–35)',
                'duration_minutes': 12,
                'instructions': 'Complete the summary (Q30–33) with ONE WORD ONLY from the text, then answer Q34–35.',
                'config_json': {
                    'passage': {
                        'title': 'Microplastics in Freshwater Ecosystems',
                        'paragraphs': [
                            'While ocean plastic pollution has dominated environmental headlines for years, hydrologists now warn that rivers and lakes carry equally alarming concentrations of microplastics—synthetic fragments smaller than five millimeters. These particles enter freshwater systems through urban stormwater runoff, degraded packaging, and microscopic fibers shed during household laundry cycles.',
                            'Once suspended in river water, microplastics are easily mistaken for plankton by small fish and aquatic insects. Although plastics themselves pass through some organisms without immediate toxicity, their porous surfaces act like chemical sponges, absorbing heavy metals and agricultural pesticides from surrounding water before entering the wider food web.',
                            'Encouragingly, engineers are developing practical interception technologies. Simple microfiber filters fitted inside washing machines can capture up to eighty percent of synthetic lint before it reaches sewage pipes. Meanwhile, several municipalities are restoring natural reed wetlands along riverbanks, whose dense root systems trap floating debris while purifying runoff water.',
                            'Researchers emphasize that technological filters alone cannot solve the problem unless manufacturers also redesign everyday textiles and packaging using truly biodegradable materials.',
                        ],
                    }
                },
            },
        )
        for idx, qlabel, before, after, accepted in [
            (1, 'Q30', 'Microplastics are synthetic fragments smaller than five', '.', ['millimeters', 'millimetres']),
            (2, 'Q31', 'Tiny synthetic fibers enter rivers during household', 'cycles.', ['laundry']),
            (3, 'Q32', 'Microplastic surfaces absorb heavy metals and agricultural', '.', ['pesticides']),
            (4, 'Q33', 'Natural', 'wetlands trap floating debris along riverbanks.', ['reed']),
        ]:
            self._upsert_q(p5, idx, Question.QuestionType.GAP_FILL, f'{qlabel}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        for idx, prompt, opts, correct in [
            (5, 'Q34. Why are microplastics described as "chemical sponges"?', ['They dissolve instantly in rainwater', 'They absorb harmful metals and pesticides from water', 'They produce oxygen for aquatic plants', 'They soften hard river rocks'], 1),
            (6, 'Q35. What do researchers conclude in the final paragraph?', ['Washing machine filters alone are completely sufficient', 'Freshwater rivers cannot be cleaned anymore', 'Both capture technology and biodegradable product redesign are necessary', 'Synthetic textiles should be banned overnight without alternatives'], 2),
        ]:
            self._upsert_q(p5, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

    def _seed_reading_3(self):
        exam, _ = Exam.objects.update_or_create(
            id='cefr-reading-3',
            defaults={
                'slug': 'cefr-reading-3',
                'title': 'CEFR Multilevel Reading — Test 3 (35 savol)',
                'exam_family': Exam.ExamFamily.CEFR,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'B1 – C1',
                'language': 'english',
                'description': 'Rasmiy CEFR Reading (5 Part, 35 savol, 60 daq): Music & Focus, Exhibitions, Urban Parks, Ulugh Beg Observatory va Habit Formation.',
                'duration_minutes': 60,
                'is_active': True,
                'sort_order': 11,
                'meta_json': {'badge': '35 savol • 60 daq', 'skill': 'reading'},
            },
        )

        # Part 1: Q1-6
        p1, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=1,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 1 — Gap-Fill Text (Q1–6)',
                'duration_minutes': 10,
                'instructions': 'Fill in each gap (1–6) with ONE WORD ONLY from the rest of the text.',
                'config_json': {
                    'passage': {
                        'title': 'Why Instrumental Music Helps Students Focus',
                        'paragraphs': [
                            'Many students put on headphones before opening their textbooks, hoping that music will block out noisy cafés or crowded dormitories. Psychologists agree that steady background music can improve mood and reduce (1) _____ during long study sessions.',
                            'However, not every playlist works equally well. Songs with loud lyrics compete with the brain’s language center, making it harder to read complex chapters or write an (2) _____. For this reason, researchers recommend calm instrumental tracks such as piano or soft acoustic (3) _____.',
                            'Volume also matters: keeping the sound gentle allows your (4) _____ to stay on the task while masking sudden distractions like slamming doors. Interestingly, listening to the same quiet (5) _____ whenever you study can train your mind to enter a focused state faster. Still, when memorizing brand-new formulas, brief periods of complete (6) _____ often work best.',
                        ],
                    }
                },
            },
        )
        for idx, before, after, accepted in [
            (1, 'improve mood and reduce', 'during long study sessions.', ['stress', 'distractions']),
            (2, 'harder to read complex chapters or write an', '.', ['essay']),
            (3, 'calm instrumental tracks such as piano or soft acoustic', '.', ['guitar', 'music']),
            (4, 'allows your', 'to stay on the task...', ['brain', 'mind', 'focus']),
            (5, 'listening to the same quiet', 'whenever you study...', ['playlist', 'music', 'tracks']),
            (6, 'brief periods of complete', 'often work best.', ['silence', 'quiet']),
        ]:
            self._upsert_q(p1, idx, Question.QuestionType.GAP_FILL, f'Gap {idx}: {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        # Part 2: Q7-14
        letters_aj = list('ABCDEFGHIJ')
        p2, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=2,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 2 — Information Matching (Q7–14)',
                'duration_minutes': 12,
                'instructions': 'Match each visitor (Q7–14) to the best exhibition or venue (A–J). Two letters are extra.',
                'config_json': {
                    'info_title': 'Weekend Museums & Cultural Exhibitions (A – J)',
                    'info_texts': [
                        {'letter': 'A', 'title': 'Ancient Silk & Textiles Gallery', 'body': 'Displays 18th-century handwoven ikat robes and suzani embroidery. Free audio guides available in Uzbek, Russian, and English.'},
                        {'letter': 'B', 'title': 'Interactive Science & Physics Dome', 'body': 'Touchscreen experiments, optical illusions, and live electricity shows designed especially for curious children and families.'},
                        {'letter': 'C', 'title': 'Contemporary Architecture Pavilion', 'body': 'Scale models and blueprints of eco-friendly skyscrapers and futuristic metro stations. Guided Q&A with local architects on Saturday.'},
                        {'letter': 'D', 'title': 'Rare Manuscripts & Calligraphy Hall', 'body': 'View medieval astronomy treatises and illuminated poetry books under climate-controlled glass. Photography is strictly prohibited.'},
                        {'letter': 'E', 'title': 'Open-Air Vintage Car Show', 'body': 'Over sixty restored classic cars from the 1950s–1980s parked in Central Park. Free entry, live jazz band, and food trucks.'},
                        {'letter': 'F', 'title': 'Modern Digital Art Projection Room', 'body': 'Floor-to-ceiling 360-degree animated light projections paired with ambient electronic music. Ideal for dramatic photos and reels.'},
                        {'letter': 'G', 'title': 'Botanical Bonsai & Orchid Show', 'body': 'Peaceful greenhouse exhibition of miniature trees and rare tropical orchids, with gardening tips for apartment balconies.'},
                        {'letter': 'H', 'title': 'Independent Short Film Festival', 'body': 'Screenings of award-winning 15-minute documentaries by young Central Asian directors, followed by audience discussions.'},
                        {'letter': 'I', 'title': 'National Coins & Numismatics Vault', 'body': 'Gold and silver coins from the Kushan Empire to the Timurid era, showing how ancient trade routes shaped currency.'},
                        {'letter': 'J', 'title': 'Extreme Mountaineering Photo Expo', 'body': 'Dramatic large-format photographs from 7,000-meter Pamir expeditions, plus gear talks by veteran climbers.'},
                    ],
                },
            },
        )
        for idx, prompt, ans in [
            (1, 'Q7. Farrukh wants to bring his 9-year-old daughter to a fun place where kids can touch science experiments.', 'B'),
            (2, 'Q8. Nigora is studying urban design and wants to ask real architects about eco-friendly buildings.', 'C'),
            (3, 'Q9. Otabek loves classic automobiles and wants a free outdoor event with music and snacks.', 'E'),
            (4, 'Q10. Sevara is a fashion student interested in traditional embroidery with an English audio guide.', 'A'),
            (5, 'Q11. Jahongir wants to watch short documentaries and talk with young filmmakers afterwards.', 'H'),
            (6, 'Q12. Munira enjoys growing plants on her apartment balcony and wants to see rare orchids.', 'G'),
            (7, 'Q13. Alisher is a history buff researching ancient Timurid silver coins and trade currencies.', 'I'),
            (8, 'Q14. Diyora wants an immersive digital light show where taking creative videos is encouraged.', 'F'),
        ]:
            self._upsert_q(p2, idx, Question.QuestionType.MCQ, prompt, {'options': letters_aj, 'correct_index': letters_aj.index(ans), 'display': 'select'})

        # Part 3: Q15-20
        letters_ah = list('ABCDEFGH')
        p3, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=3,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 3 — Matching Headings (Q15–20)',
                'duration_minutes': 12,
                'instructions': 'Match each paragraph (Q15–20) with the most suitable heading (A–H). Two headings are extra.',
                'config_json': {
                    'headings_title': 'Headings — How Urban Parks Transform City Life (A – H)',
                    'headings': [
                        {'letter': 'A', 'text': 'Cooling down overheated city neighborhoods'},
                        {'letter': 'B', 'text': 'Boosting mental health and lowering stress'},
                        {'letter': 'C', 'text': 'Why skyscrapers cost more to paint'},
                        {'letter': 'D', 'text': 'Encouraging daily exercise for all ages'},
                        {'letter': 'E', 'text': 'Protecting streets from heavy rain floods'},
                        {'letter': 'F', 'text': 'Bringing diverse neighbors together'},
                        {'letter': 'G', 'text': 'Raising local business and café foot traffic'},
                        {'letter': 'H', 'text': 'Replacing public buses with bicycles'},
                    ],
                },
            },
        )
        for idx, prompt, ans in [
            (1, 'Q15. Concrete roads and dark rooftops trap sunlight all afternoon, turning busy districts into sweltering heat islands. Shade from mature park trees and moisture from grass can drop surrounding air temperatures by up to four degrees.', 'A'),
            (2, 'Q16. Even a fifteen-minute walk past green trees noticeably lowers cortisol, the body’s primary stress hormone. Hospital studies show patients recover faster simply by looking out onto leafy courtyards.', 'B'),
            (3, 'Q17. Free jogging paths, outdoor pull-up bars, and smooth cycling loops remove financial barriers to fitness. From early-morning senior walkers to evening runners, parks make movement part of everyday life.', 'D'),
            (4, 'Q18. Unlike paved parking lots that send rainwater rushing into overloaded drains, park soil and deep tree roots act like natural sponges, absorbing heavy downpours and preventing street flooding.', 'E'),
            (5, 'Q19. Green spaces serve as democratic living rooms where families, students, chess players, and retirees share benches and playgrounds, strengthening community trust across generations.', 'F'),
            (6, 'Q20. Well-maintained parks also energize nearby economies: bakeries, bookshops, and small cafés located along green boulevards consistently attract higher weekend visitor numbers.', 'G'),
        ]:
            self._upsert_q(p3, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ah, 'correct_index': letters_ah.index(ans), 'display': 'select'})

        # Part 4: Q21-29
        p4, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=4,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 4 — Long Passage (Q21–29)',
                'duration_minutes': 14,
                'instructions': 'Read the passage. Answer Q21–24 (A–D) and Q25–29 (TRUE / FALSE / NO INFORMATION).',
                'config_json': {
                    'passage': {
                        'title': 'Ulugh Beg’s Observatory in Samarkand',
                        'paragraphs': [
                            'In the 1420s, the Timurid ruler and astronomer Mirzo Ulugh Beg constructed one of the grandest scientific centers of the medieval world on a rocky hill outside Samarkand. Unlike rulers remembered primarily for military conquests, Ulugh Beg personally taught mathematics at his madrasa and gathered leading scholars such as Al-Kashi and Ali Qushji.',
                            'At the heart of the three-story circular observatory stood a colossal marble sextant with a radius of forty meters. Because telescopes had not yet been invented, astronomers relied on the immense size of this curved arc—half buried underground to prevent vibrations—to measure the exact altitude of the sun and stars through a narrow roof opening.',
                            'Using decades of patient naked-eye observations, Ulugh Beg’s team compiled the Zij-i-Sultani, a star catalogue mapping 1,018 stars with unprecedented precision. Astonishingly, they calculated the length of the sidereal year as 365 days, 6 hours, 10 minutes, and 8 seconds—within less than one minute of modern atomic-clock measurements.',
                            'After Ulugh Beg’s death in 1449, the observatory fell into ruin and its exact location was forgotten for centuries. In 1908, archaeologist Vasily Vyatkin rediscovered the buried marble trench, preserving a monument that still inspires astronomers around the globe.',
                        ],
                    }
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q21. When was Ulugh Beg’s observatory built?', ['In the 1320s', 'In the 1420s', 'In the 1620s', 'In 1908'], 1),
            (2, 'Q22. Why was half of the giant marble sextant built underground?', ['To hide it from visitors', 'To protect it from vibrations and increase accuracy', 'To store drinking water', 'Because there was no stone above ground'], 1),
            (3, 'Q23. How accurate was Ulugh Beg’s calculation of the sidereal year?', ['Off by two full days', 'Off by nearly an hour', 'Within less than one minute of modern measurements', 'Based on European telescope charts'], 2),
            (4, 'Q24. Who rediscovered the buried observatory ruins in 1908?', ['Ali Qushji', 'Al-Kashi', 'Vasily Vyatkin', 'A local farmer'], 2),
        ]:
            self._upsert_q(p4, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        tfni = ['TRUE', 'FALSE', 'NO INFORMATION']
        for idx, prompt, ans in [
            (5, 'Q25. Ulugh Beg personally taught mathematics at his madrasa.', 'TRUE'),
            (6, 'Q26. Astronomers at the observatory used imported brass telescopes.', 'FALSE'),
            (7, 'Q27. The Zij-i-Sultani star catalogue recorded over one thousand stars.', 'TRUE'),
            (8, 'Q28. The marble used for the sextant was brought from Italy.', 'NO INFORMATION'),
            (9, 'Q29. The observatory remained open and active throughout the 18th century.', 'FALSE'),
        ]:
            self._upsert_q(p4, idx, Question.QuestionType.MCQ, prompt, {'options': tfni, 'correct_index': tfni.index(ans)})

        # Part 5: Q30-35
        p5, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=5,
            defaults={
                'skill': ExamSection.Skill.READING,
                'title': 'Part 5 — Academic Passage C1 (Q30–35)',
                'duration_minutes': 12,
                'instructions': 'Complete the summary (Q30–33) using ONE WORD ONLY from the text, then answer Q34–35.',
                'config_json': {
                    'passage': {
                        'title': 'The Psychology of Habit Formation',
                        'paragraphs': [
                            'Behavioral neuroscientists estimate that more than forty percent of our daily actions are not conscious decisions, but automatic habits. Habits free up precious mental energy by allowing the basal ganglia—a deep region of the brain—to execute familiar routines like tying shoelaces or brewing morning tea on autopilot.',
                            'Every habit follows a three-step neurological loop: a cue that triggers the brain, a routine behavior, and a reward that signals the brain to remember the pattern. When people try to build a new study habit purely through willpower, they often fail because willpower fades rapidly under fatigue or stress.',
                            'A far more reliable strategy is "habit stacking"—attaching a small new behavior to an existing daily anchor, such as reviewing ten English flashcards immediately after brushing your teeth. Equally important is shaping the physical environment: leaving a book on your pillow makes reading effortless, whereas keeping a smartphone on the desk invites endless scrolling.',
                            'Contrary to the popular myth that any habit forms in exactly twenty-one days, longitudinal university studies show the real timeline ranges widely from eighteen to over two hundred days depending on the complexity of the task.',
                        ],
                    }
                },
            },
        )
        for idx, qlabel, before, after, accepted in [
            (1, 'Q30', 'Automatic habits save valuable mental', 'every day.', ['energy']),
            (2, 'Q31', 'A habit loop consists of a cue, a routine, and a', '.', ['reward']),
            (3, 'Q32', 'Relying only on', 'often fails when a person feels stressed.', ['willpower']),
            (4, 'Q33', 'Linking a new action to an existing routine is called habit', '.', ['stacking']),
        ]:
            self._upsert_q(p5, idx, Question.QuestionType.GAP_FILL, f'{qlabel}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        for idx, prompt, opts, correct in [
            (5, 'Q34. Why does the author mention leaving a book on your pillow?', ['To show that reading causes insomnia', 'To illustrate how environment design supports good habits', 'To argue against buying e-books', 'To criticize cluttered bedrooms'], 1),
            (6, 'Q35. What does research reveal about the "21-day habit" rule?', ['It is scientifically proven for every human action', 'It is a myth; real habit formation varies widely by task complexity', 'It applies only to physical sports', 'Habits never take longer than two weeks'], 1),
        ]:
            self._upsert_q(p5, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

    def _seed_listening_2(self):
        exam, _ = Exam.objects.update_or_create(
            id='cefr-listening-2',
            defaults={
                'slug': 'cefr-listening-2',
                'title': 'CEFR Multilevel Listening — Test 2 (40 savol)',
                'exam_family': Exam.ExamFamily.CEFR,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'B1 – C1',
                'language': 'english',
                'description': 'Rasmiy CEFR Listening (6 Part, 40 savol, 40 daq): Everyday Dialogues, Samarkand Train Tour, Career Choices, Campus Map, 4 Extracts va Aral Sea Lecture.',
                'duration_minutes': 40,
                'is_active': True,
                'sort_order': 12,
                'meta_json': {'badge': '40 savol • 40 daq', 'skill': 'listening'},
            },
        )

        # Part 1: Q1-8
        l1, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=1,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 1 — Short Utterances (Q1–8)',
                'duration_minutes': 6,
                'instructions': 'Listen to 8 short dialogues and choose A, B, or C.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part One. Questions one to eight. '
                        'Question one. Excuse me, is this seat next to the window taken? Not at all, please go ahead and sit down. '
                        'Question two. Have you submitted your biology lab report yet? I finished writing it, but I need to check the bibliography before five o clock. '
                        'Question three. Why is the main road closed this morning? The city is hosting an international charity marathon until noon. '
                        'Question four. Would you like a paper receipt or an email copy? An email copy is fine, I am trying to use less paper. '
                        'Question five. Did you manage to fix your bicycle tire? Actually, the chain was broken too, so I left it at the repair shop near the metro. '
                        'Question six. What did you think of the new documentary about mountain snow leopards? The camera work was breathtaking, even though the narration was a bit slow. '
                        'Question seven. Are we still meeting at the coffee shop at three? Could we push it back thirty minutes? My seminar just ran late. '
                        'Question eight. Do I need to bring my own tennis racket to the trial lesson? Do not worry, the sports club lends rackets and balls to beginners for free.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q1. What does the woman say about the window seat?', ['It is reserved for her friend', 'The passenger is welcome to sit there', 'It is broken'], 1),
            (2, 'Q2. What does the student still need to do before submitting the report?', ['Write the conclusion', 'Check the bibliography', 'Print two copies'], 1),
            (3, 'Q3. Why is the main road closed this morning?', ['Because of road construction', 'Because of a charity marathon', 'Because of heavy snow'], 1),
            (4, 'Q4. Why does the customer choose an email receipt?', ['To save paper', 'Because the printer is broken', 'To share it with an accountant'], 0),
            (5, 'Q5. Where is the speaker’s bicycle now?', ['In their garage', 'At the repair shop near the metro', 'At university'], 1),
            (6, 'Q6. What did the speaker praise most about the documentary?', ['The fast narration', 'The breathtaking camera work', 'The background music'], 1),
            (7, 'Q7. What time does the speaker suggest meeting instead?', ['At 2:30', 'At 3:30', 'At 4:00'], 1),
            (8, 'Q8. What does the club provide for free to beginners?', ['Tennis shoes', 'Rackets and balls', 'Private lockers'], 1),
        ]:
            self._upsert_q(l1, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        # Part 2: Q9-14
        l2, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=2,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 2 — Form Completion (Q9–14)',
                'duration_minutes': 6,
                'instructions': 'Listen to the Samarkand Heritage Express Tour announcement. Write ONE WORD AND/OR A NUMBER (Q9–14).',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Two. Questions nine to fourteen. Welcome aboard the Samarkand Heritage Express Day Tour! '
                        'Our high-speed train departs from Tashkent North Station every Sunday at seven fifteen in the morning. '
                        'All tour passengers should meet our coordinator, Ms. Yunusova, beside Platform Four twenty minutes before departure. '
                        'The complete day package costs three hundred thousand soums and includes return train tickets, museum passes, and traditional plov for lunch. '
                        'Our first historical stop in Samarkand will be Registan Square, followed by a guided walk through the bustling Siab Bazaar where you can buy fresh almonds and dried apricots. '
                        'In the afternoon, we will visit a traditional silk carpet workshop before returning to the station at six thirty. '
                        'Please carry your original passport for train boarding.'
                    ),
                },
            },
        )
        for idx, qlabel, before, after, accepted in [
            (1, 'Q9', 'Departure day: Every', 'at 07:15.', ['sunday']),
            (2, 'Q10', 'Tour coordinator: Ms.', '.', ['yunusova']),
            (3, 'Q11', 'Meeting location: Beside Platform', '.', ['4', 'four']),
            (4, 'Q12', 'Lunch included: Traditional', '.', ['plov']),
            (5, 'Q13', 'Afternoon visit: Traditional silk', 'workshop.', ['carpet']),
            (6, 'Q14', 'Required document for boarding: Original', '.', ['passport']),
        ]:
            self._upsert_q(l2, idx, Question.QuestionType.GAP_FILL, f'{qlabel}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        # Part 3: Q15-20
        letters_ah = list('ABCDEFGH')
        l3, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=3,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 3 — Speaker Matching (Q15–20)',
                'duration_minutes': 7,
                'instructions': 'Listen to 6 speakers talking about choosing a career. Match each speaker (Q15–20) to A–H.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Three. Questions fifteen to twenty. '
                        'Speaker One: I originally studied accounting, but during an internship I realized I loved solving coding puzzles, so I retrained as a software engineer. '
                        'Speaker Two: Growing up, my grandmother was a village doctor, and watching her help neighbors every day inspired me to enter medical school. '
                        'Speaker Three: For me, the biggest priority was working outdoors rather than sitting at a desk, which is why I became an environmental geologist. '
                        'Speaker Four: I chose aviation engineering because my high school physics teacher noticed my talent and encouraged me to apply for a scholarship. '
                        'Speaker Five: Honestly, I wanted a profession that allows me to work remotely from any country while earning a stable income as a graphic designer. '
                        'Speaker Six: Teaching teenagers brings me genuine joy; seeing a shy student finally speak confidently is more rewarding than any bonus.'
                    ),
                    'headings_title': 'Career Motivation Statements (A – H)',
                    'headings': [
                        {'letter': 'A', 'text': 'Was inspired by a family member’s dedication'},
                        {'letter': 'B', 'text': 'Switched fields after discovering a new passion during an internship'},
                        {'letter': 'C', 'text': 'Values geographic freedom and remote work flexibility'},
                        {'letter': 'D', 'text': 'Followed the advice and encouragement of a school teacher'},
                        {'letter': 'E', 'text': 'Wanted an active job outside an office environment'},
                        {'letter': 'F', 'text': 'Finds emotional satisfaction in helping young learners grow'},
                        {'letter': 'G', 'text': 'Chose the job purely because it was close to home'},
                        {'letter': 'H', 'text': 'Regrets not starting a restaurant business earlier'},
                    ],
                },
            },
        )
        for idx, prompt, ans in [
            (1, 'Q15. Speaker 1', 'B'),
            (2, 'Q16. Speaker 2', 'A'),
            (3, 'Q17. Speaker 3', 'E'),
            (4, 'Q18. Speaker 4', 'D'),
            (5, 'Q19. Speaker 5', 'C'),
            (6, 'Q20. Speaker 6', 'F'),
        ]:
            self._upsert_q(l3, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ah, 'correct_index': letters_ah.index(ans), 'display': 'select'})

        # Part 4: Q21-26
        l4, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=4,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 4 — Map Labelling (Q21–26)',
                'duration_minutes': 7,
                'instructions': 'Listen to the renovated Campus Book Festival map directions and match Q21–26 to letters A–H.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'map_id': 'edusphere_campus',
                    'audio_script': (
                        'Part Four. Questions twenty-one to twenty-six. Welcome to our Annual Book Festival! '
                        'Enter through the Main Entrance at the bottom and pass the Reception Desk. '
                        'Immediately to your right in the bottom-right corner is the Children’s Story Corner. '
                        'Just north of that, in the middle-right room across from the Courtyard, you will find the Poetry Stage. '
                        'Moving all the way to the top-right corner room, we have set up the Author Signing Hall. '
                        'In the top-center room right between the two top corners is the Used Book Exchange. '
                        'On the opposite side, in the top-left corner, is the Digital E-Book Exhibition. '
                        'Finally, heading south down the left side, the bottom-left corner room is the Coffee and Pastry Stand.'
                    ),
                },
            },
        )
        for idx, prompt, ans in [
            (1, 'Q21. Children’s Story Corner', 'A'),
            (2, 'Q22. Poetry Stage', 'G'),
            (3, 'Q23. Author Signing Hall', 'B'),
            (4, 'Q24. Used Book Exchange', 'H'),
            (5, 'Q25. Digital E-Book Exhibition', 'E'),
            (6, 'Q26. Coffee and Pastry Stand', 'C'),
        ]:
            self._upsert_q(l4, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ah, 'correct_index': letters_ah.index(ans), 'display': 'select'})

        # Part 5: Q27-34
        l5, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=5,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 5 — Extended Extracts (Q27–34)',
                'duration_minutes': 8,
                'instructions': 'Listen to 4 extracts (2 questions each) and choose A, B, or C.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Five. Questions twenty-seven to thirty-four. '
                        'Extract One: City transport update. This year, our city added two hundred electric buses to the busiest commuter routes. Because they produce zero exhaust fumes and run almost silently, passenger satisfaction rose by thirty-five percent. '
                        'Extract Two: Two friends talking about a coding bootcamp. Alex: Did you finish the twelve-week Python course? Sara: Yes! The hardest part was the final team project, where we built a hospital booking app in just four days. '
                        'Extract Three: Nutritionist on morning radio. Skipping breakfast might save ten minutes, yet eating a balanced meal with oats, eggs, or yogurt stabilizes blood sugar and prevents mid-morning energy crashes. '
                        'Extract Four: Local theater announcement. Due to popular demand, our weekend classical music concert has been moved from the small hall to the Symphony Palace, and student tickets remain half price.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q27. [Extract 1] How many electric buses were added this year?', ['50', '200', '350'], 1),
            (2, 'Q28. [Extract 1] By how much did passenger satisfaction rise?', ['15%', '35%', '50%'], 1),
            (3, 'Q29. [Extract 2] How long was Sara’s Python course?', ['4 weeks', '12 weeks', '24 weeks'], 1),
            (4, 'Q30. [Extract 2] What did Sara’s team build for their final project?', ['A weather website', 'A hospital booking app', 'A mobile game'], 1),
            (5, 'Q31. [Extract 3] What benefit of a balanced breakfast does the nutritionist mention?', ['It stabilizes blood sugar', 'It guarantees weight loss in a week', 'It replaces lunch'], 0),
            (6, 'Q32. [Extract 3] Which food is mentioned as a healthy breakfast option?', ['Fried pastries', 'Oats, eggs, or yogurt', 'Energy drinks'], 1),
            (7, 'Q33. [Extract 4] Why was the concert moved to Symphony Palace?', ['Due to popular demand', 'Because of a roof leak', 'Because of bad weather'], 0),
            (8, 'Q34. [Extract 4] What discount do students receive?', ['Free entry', 'Half price', '10% off'], 1),
        ]:
            self._upsert_q(l5, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        # Part 6: Q35-40
        l6, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=6,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 6 — Academic Lecture Notes (Q35–40)',
                'duration_minutes': 6,
                'instructions': 'Listen to the lecture on Aral Sea Green Belts and write ONE WORD ONLY (Q35–40).',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Six. Questions thirty-five to forty. Today we look at large-scale ecological restoration on the dried seabed of the Aral Sea. '
                        'For decades, strong desert winds lifted millions of tons of salty dust into the atmosphere, harming nearby farmland and human health. '
                        'To stabilize the loose sand, ecologists began planting vast forests of saxaul, a hardy native shrub capable of surviving extreme drought. '
                        'Each mature saxaul bush can anchor up to four tons of soil with its deep roots. '
                        'Workers use both airplanes and tractors to scatter seeds across hundreds of thousands of hectares every winter. '
                        'Over time, these green belts also create shelter for returning wildlife such as desert foxes and migratory birds. '
                        'Environmentalists view the project as a powerful model for fighting desertification worldwide.'
                    ),
                },
            },
        )
        for idx, qlabel, before, after, accepted in [
            (1, 'Q35', 'Desert winds previously carried millions of tons of salty', '.', ['dust']),
            (2, 'Q36', 'Ecologists plant a hardy native shrub called', '.', ['saxaul']),
            (3, 'Q37', 'Each mature bush anchors up to four tons of', '.', ['soil', 'sand']),
            (4, 'Q38', 'Airplanes and tractors scatter', 'every winter.', ['seeds', 'seed']),
            (5, 'Q39', 'Green belts provide shelter for returning', '.', ['wildlife', 'birds', 'foxes']),
            (6, 'Q40', 'The project serves as a global model against', '.', ['desertification']),
        ]:
            self._upsert_q(l6, idx, Question.QuestionType.GAP_FILL, f'{qlabel}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

    def _seed_listening_3(self):
        exam, _ = Exam.objects.update_or_create(
            id='cefr-listening-3',
            defaults={
                'slug': 'cefr-listening-3',
                'title': 'CEFR Multilevel Listening — Test 3 (40 savol)',
                'exam_family': Exam.ExamFamily.CEFR,
                'exam_type': Exam.ExamType.SECTION,
                'level_code': 'B1 – C1',
                'language': 'english',
                'description': 'Rasmiy CEFR Listening (6 Part, 40 savol, 40 daq): Office & Study Dialogues, Tech Fair, Fitness Speakers, Campus Map, 4 Extracts va Hydroponics Lecture.',
                'duration_minutes': 40,
                'is_active': True,
                'sort_order': 13,
                'meta_json': {'badge': '40 savol • 40 daq', 'skill': 'listening'},
            },
        )

        # Part 1: Q1-8
        l1, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=1,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 1 — Short Utterances (Q1–8)',
                'duration_minutes': 6,
                'instructions': 'Listen to 8 short dialogues and choose A, B, or C.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part One. Questions one to eight. '
                        'Question one. Excuse me, where can I return these library books? Just drop them into the green return box outside the main doors. '
                        'Question two. Are you joining us for football tonight? I would love to, but I sprained my ankle yesterday so I need to rest. '
                        'Question three. How much is the jacket in the window? It was eighty dollars, though today everything in the winter collection is twenty percent off. '
                        'Question four. Did our flight to Istanbul get delayed? No, it is still on time, but the boarding gate changed from twelve to nineteen. '
                        'Question five. Could you recommend a quiet place to study near here? The botanical café on the corner has fast Wi-Fi and plenty of power outlets. '
                        'Question six. Why did you leave the lecture early? I got an urgent call from my sister because she locked her keys inside her apartment. '
                        'Question seven. Have you tried the new online banking app? Yes, transferring money takes seconds now, although setting up the password took a while. '
                        'Question eight. When will the exam results be posted? The coordinator promised to publish them on the student portal by Thursday afternoon.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q1. Where should the student put the returned books?', ['On the librarian’s desk', 'In the green box outside the main doors', 'In the basement'], 1),
            (2, 'Q2. Why can’t the man play football tonight?', ['He has an exam', 'He sprained his ankle', 'He forgot his boots'], 1),
            (3, 'Q3. What discount applies to the winter jacket today?', ['10% off', '20% off', '50% off'], 1),
            (4, 'Q4. What changed about the Istanbul flight?', ['The departure time', 'The boarding gate number', 'The airline'], 1),
            (5, 'Q5. Why does the speaker recommend the botanical café?', ['Free cakes', 'Fast Wi-Fi and power outlets', '24-hour opening'], 1),
            (6, 'Q6. Why did the student leave the lecture early?', ['To help their sister with locked keys', 'Because they felt sick', 'To catch a train'], 0),
            (7, 'Q7. What took a while with the new banking app?', ['Downloading it', 'Setting up the password', 'Checking the balance'], 1),
            (8, 'Q8. When will exam results be published?', ['Monday morning', 'Wednesday night', 'Thursday afternoon'], 2),
        ]:
            self._upsert_q(l1, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        # Part 2: Q9-14
        l2, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=2,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 2 — Form Completion (Q9–14)',
                'duration_minutes': 6,
                'instructions': 'Listen to the Tashkent Tech Innovation Fair announcement. Write ONE WORD AND/OR A NUMBER (Q9–14).',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Two. Questions nine to fourteen. Welcome to the Tashkent Tech Innovation Fair! '
                        'The exhibition opens this Friday at ten o clock inside the Central Pavilion. '
                        'Entry is completely free for university students who register online before Thursday evening. '
                        'More than ninety startups will showcase breakthroughs in robotics, clean energy, and educational software. '
                        'At two o clock in the afternoon, keynote speaker Dr. Rahimov will deliver a talk on ethical artificial intelligence. '
                        'Visitors can also join a live drone racing competition in the outdoor arena at four. '
                        'Complimentary Wi-Fi is available throughout the venue using the password Future Twenty Six.'
                    ),
                },
            },
        )
        for idx, qlabel, before, after, accepted in [
            (1, 'Q9', 'Opening day: This', 'at 10:00.', ['friday']),
            (2, 'Q10', 'Venue: The Central', '.', ['pavilion']),
            (3, 'Q11', 'Number of startups exhibiting: More than', '.', ['90', 'ninety']),
            (4, 'Q12', 'Keynote speaker: Dr.', '.', ['rahimov']),
            (5, 'Q13', 'Outdoor competition at 4:00 PM: Live', 'racing.', ['drone']),
            (6, 'Q14', 'Deadline for free student registration:', 'evening.', ['thursday']),
        ]:
            self._upsert_q(l2, idx, Question.QuestionType.GAP_FILL, f'{qlabel}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

        # Part 3: Q15-20
        letters_ah = list('ABCDEFGH')
        l3, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=3,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 3 — Speaker Matching (Q15–20)',
                'duration_minutes': 7,
                'instructions': 'Listen to 6 speakers talking about staying fit. Match each speaker (Q15–20) to A–H.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Three. Questions fifteen to twenty. '
                        'Speaker One: I used to quit every gym after two weeks, until I started cycling to work every morning—now exercise is built into my commute. '
                        'Speaker Two: Swimming three times a week completely cured my back pain without putting heavy pressure on my joints. '
                        'Speaker Three: I follow fifteen-minute bodyweight workout videos in my living room because I do not have time to travel to a fitness center. '
                        'Speaker Four: Joining a local running club kept me accountable; knowing my friends are waiting at six AM gets me out of bed. '
                        'Speaker Five: I wear a step counter watch and simply aim for ten thousand brisk steps every day while listening to audiobooks. '
                        'Speaker Six: Weekend mountain hiking gives me both a serious leg workout and a peaceful break from screens.'
                    ),
                    'headings_title': 'Fitness Habits (A – H)',
                    'headings': [
                        {'letter': 'A', 'text': 'Exercises at home using short online videos'},
                        {'letter': 'B', 'text': 'Combines daily commuting with physical exercise'},
                        {'letter': 'C', 'text': 'Relies on a group of friends to stay motivated'},
                        {'letter': 'D', 'text': 'Chose a low-impact sport to relieve physical pain'},
                        {'letter': 'E', 'text': 'Tracks daily walking goals while enjoying audiobooks'},
                        {'letter': 'F', 'text': 'Prefers outdoor weekend climbs to escape technology'},
                        {'letter': 'G', 'text': 'Hires a personal trainer every weekday'},
                        {'letter': 'H', 'text': 'Stopped exercising after moving to a new city'},
                    ],
                },
            },
        )
        for idx, prompt, ans in [
            (1, 'Q15. Speaker 1', 'B'),
            (2, 'Q16. Speaker 2', 'D'),
            (3, 'Q17. Speaker 3', 'A'),
            (4, 'Q18. Speaker 4', 'C'),
            (5, 'Q19. Speaker 5', 'E'),
            (6, 'Q20. Speaker 6', 'F'),
        ]:
            self._upsert_q(l3, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ah, 'correct_index': letters_ah.index(ans), 'display': 'select'})

        # Part 4: Q21-26
        l4, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=4,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 4 — Map Labelling (Q21–26)',
                'duration_minutes': 7,
                'instructions': 'Listen to the Open Day Campus Tour and match Q21–26 to letters A–H.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'map_id': 'edusphere_campus',
                    'audio_script': (
                        'Part Four. Questions twenty-one to twenty-six. Welcome to University Open Day! '
                        'From the Main Entrance at the bottom, walk past Reception and look immediately left into the bottom-left corner: that is the Admissions Helpdesk. '
                        'Right above it, in the middle-left room, is our Robotics Demo Lab. '
                        'Continue to the top-left corner room to visit the International Scholarships Office. '
                        'Directly in the top center, overlooking the Courtyard, is the Student Media Studio. '
                        'In the top-right corner, you will find the Career Counseling Center. '
                        'And finally, down in the bottom-right corner near the entrance is the Welcome Lounge with free refreshments.'
                    ),
                },
            },
        )
        for idx, prompt, ans in [
            (1, 'Q21. Admissions Helpdesk', 'C'),
            (2, 'Q22. Robotics Demo Lab', 'F'),
            (3, 'Q23. International Scholarships Office', 'E'),
            (4, 'Q24. Student Media Studio', 'H'),
            (5, 'Q25. Career Counseling Center', 'B'),
            (6, 'Q26. Welcome Lounge', 'A'),
        ]:
            self._upsert_q(l4, idx, Question.QuestionType.MCQ, prompt, {'options': letters_ah, 'correct_index': letters_ah.index(ans), 'display': 'select'})

        # Part 5: Q27-34
        l5, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=5,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 5 — Extended Extracts (Q27–34)',
                'duration_minutes': 8,
                'instructions': 'Listen to 4 extracts (2 questions each) and choose A, B, or C.',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Five. Questions twenty-seven to thirty-four. '
                        'Extract One: Urban cycling report. After building forty kilometers of protected bike lanes, daily bicycle trips doubled within eighteen months and traffic accidents dropped noticeably. '
                        'Extract Two: Interview with a Rishtan ceramic artist. My family has practiced blue glaze pottery for seven generations. Every bowl is still painted freehand using natural plant ash pigments. '
                        'Extract Three: Sleep researcher podcast. Checking bright social media feeds in bed tricks the brain into thinking it is daytime, delaying melatonin release by nearly an hour. '
                        'Extract Four: Astronomy club notice. Tonight’s stargazing session on the university roof starts at nine PM. Please bring a warm jacket, as telescopes are already set up.'
                    ),
                },
            },
        )
        for idx, prompt, opts, correct in [
            (1, 'Q27. [Extract 1] How many kilometers of protected bike lanes were built?', ['18 km', '40 km', '80 km'], 1),
            (2, 'Q28. [Extract 1] What happened to daily bicycle trips?', ['They stayed the same', 'They doubled', 'They dropped'], 1),
            (3, 'Q29. [Extract 2] For how many generations has the artist’s family made pottery?', ['Three', 'Five', 'Seven'], 2),
            (4, 'Q30. [Extract 2] What materials are used for the traditional pigments?', ['Natural plant ash', 'Imported plastic dyes', 'Oil paints'], 0),
            (5, 'Q31. [Extract 3] What hormone is delayed by using phones in bed?', ['Adrenaline', 'Melatonin', 'Insulin'], 1),
            (6, 'Q32. [Extract 3] By how long is that hormone delayed?', ['Ten minutes', 'Nearly an hour', 'Four hours'], 1),
            (7, 'Q33. [Extract 4] Where does tonight’s stargazing session take place?', ['In the city park', 'On the university roof', 'Inside the library'], 1),
            (8, 'Q34. [Extract 4] What should students bring?', ['Their own telescope', 'A warm jacket', 'A printed ticket'], 1),
        ]:
            self._upsert_q(l5, idx, Question.QuestionType.MCQ, prompt, {'options': opts, 'correct_index': correct})

        # Part 6: Q35-40
        l6, _ = ExamSection.objects.update_or_create(
            exam=exam, order_no=6,
            defaults={
                'skill': ExamSection.Skill.LISTENING,
                'title': 'Part 6 — Academic Lecture Notes (Q35–40)',
                'duration_minutes': 6,
                'instructions': 'Listen to the lecture on Hydroponic Farming and write ONE WORD ONLY (Q35–40).',
                'config_json': {
                    'tts_lang': 'en-US',
                    'audio_script': (
                        'Part Six. Questions thirty-five to forty. In today’s agriculture seminar, we explore hydroponics—a method of growing plants without any soil. '
                        'Instead, plant roots sit directly in mineral-rich water that circulates continuously through closed pipes. '
                        'Because water is recycled rather than evaporating into open fields, hydroponic greenhouses use up to ninety percent less water. '
                        'Automated sensors monitor acidity and nutrient levels every minute, enabling crops like lettuce and strawberries to grow twice as fast. '
                        'Since the indoor environment is sealed, pests cannot easily enter, which eliminates the need for toxic sprays. '
                        'The main obstacle remains electricity for artificial lighting, though pairing greenhouses with solar panels is rapidly lowering costs.'
                    ),
                },
            },
        )
        for idx, qlabel, before, after, accepted in [
            (1, 'Q35', 'Hydroponics is a method of growing crops without any', '.', ['soil']),
            (2, 'Q36', 'Plant roots grow in mineral-rich', '.', ['water']),
            (3, 'Q37', 'Automated', 'monitor acidity and nutrients every minute.', ['sensors']),
            (4, 'Q38', 'Crops such as lettuce and', 'grow twice as fast.', ['strawberries']),
            (5, 'Q39', 'Sealed indoor greenhouses keep out', 'without toxic sprays.', ['pests']),
            (6, 'Q40', 'Pairing greenhouses with', 'panels lowers electricity costs.', ['solar']),
        ]:
            self._upsert_q(l6, idx, Question.QuestionType.GAP_FILL, f'{qlabel}. {before} _____ {after}', {'before': before, 'after': after, 'accepted': accepted, 'input_mode': 'text'})

    def _seed_full_mock(self, exam_id, title, test_num, sort_order):
        full_exam, _ = Exam.objects.update_or_create(
            id=exam_id,
            defaults={
                'slug': exam_id,
                'title': title,
                'exam_family': Exam.ExamFamily.CEFR,
                'exam_type': Exam.ExamType.MOCK,
                'level_code': 'B1 – C1 • 75 ball',
                'language': 'english',
                'description': (
                    f'Rasmiy CEFR Multilevel Full Mock #{test_num}: '
                    '1) Listening (40 savol), 2) Reading (35 savol), 3) Writing (3 topshiriq, AI), 4) Speaking (4 Part, AI).'
                ),
                'duration_minutes': 175,
                'is_active': True,
                'sort_order': sort_order,
                'meta_json': {
                    'badge': 'Full Mock • 175 daq',
                    'skill': 'full',
                    'stages': [
                        {'skill': 'listening', 'exam_id': f'cefr-listening-{test_num}', 'title': 'Listening', 'meta': '6 Part • 40 savol • 40 daq', 'icon': '🎧'},
                        {'skill': 'reading', 'exam_id': f'cefr-reading-{test_num}', 'title': 'Reading', 'meta': '5 Part • 35 savol • 60 daq', 'icon': '📖'},
                        {'skill': 'writing', 'exam_id': f'cefr-writing-{test_num}', 'title': 'Writing', 'meta': '3 topshiriq • 60 daq', 'icon': '✍️'},
                        {'skill': 'speaking', 'exam_id': f'cefr-speaking-{test_num}', 'title': 'Speaking', 'meta': '4 Part • ~15 daq', 'icon': '🎤'},
                    ],
                },
            },
        )
        source_ids = [
            (f'cefr-listening-{test_num}', '🎧 Listening'),
            (f'cefr-reading-{test_num}', '📖 Reading'),
            (f'cefr-writing-{test_num}', '✍️ Writing'),
            (f'cefr-speaking-{test_num}', '🎤 Speaking'),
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
                    self._upsert_q(dst_sec, q.order_no, q.q_type, q.prompt, q.payload_json, points=q.points)
                next_order += 1
