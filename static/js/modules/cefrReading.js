/* ============================================================================
   EDUSPHERE — RASMIY CEFR (MULTILEVEL) READING SIMULYATORI
   O'zbekiston CEFR Reading rasmiy standarti (5 ta Part, 35 ta savol, 60 daq):
   • Part 1 (Q1–6):   Gap-Fill / Cloze Text (ONE WORD ONLY)
   • Part 2 (Q7–14):  Information Matching (8 profiles → 10 short texts A–J)
   • Part 3 (Q15–20): Matching Headings (6 paragraphs → 8 headings A–H)
   • Part 4 (Q21–29): Long Passage — 4 MCQ (A–D) + 5 True/False/No Information
   • Part 5 (Q30–35): Academic Passage — 4 Summary Gap-Fill + 2 C1 MCQ (A–D)
   • To'liq oyna (full-viewport), mustaqil aylanuvchi 2 ustunli split-screen,
     matn shrift kattaligini o'zgartirish (A- / A+), 60:00 doiraviy taymer
     (#174D3A -> oxirgi 5 daq sariq), 1–35 navigator va 75 ballik natija.
   ============================================================================ */

(function (App) {
  'use strict';

  const CEFR_READING_TESTS = [
    {
      id: 'cefr-r-1',
      shortTitle: 'Test 1 • Multilevel Reading',
      title: 'CEFR Reading — Test 1 (35 savol)',
      parts: [
        /* ---------------- PART 1: Q1-6 (GAP FILL FROM THE REST OF THE TEXT — ONE WORD) ---------------- */
        {
          num: 1,
          title: 'Part 1 — Gap-Fill Text',
          instruction:
            'Read the text. Fill in each gap (1–6) with ONE word. You must use a word which is somewhere in the rest of the text.',
          type: 'cloze',
          passageTitle: 'Why Animals Act the Way They Do',
          passageSegments: [
            'Have you ever wondered why animals act the way they do? Their genes play a huge role in shaping their behavior. All the ',
            { q: 1, accepted: ['genes'] },
            ' together act like a big book of instructions. They tell the body what to do and the mind how to behave. There are different versions of the same gene; each version comes from ',
            { q: 2, accepted: ['one'] },
            ' parent. These variants can affect things like the color of the eyes or the texture of the hair. They can also ',
            { q: 3, accepted: ['affect'] },
            ' memory and how the animals respond to their surroundings. Imagine these variants like having two apps on your phone for doing the same task, like for listening to music.\n\nBut here’s the fascinating part: it’s not just about having these genes. The environment around them can switch these genes on or off. Think about it like using one of the music apps for streaming and the other for listening to downloaded songs. If you have a good internet connection (environment), it is better to use the first app. Where there is poor ',
            { q: 4, accepted: ['internet'] },
            ' connection (different environment), you prefer the other ',
            { q: 5, accepted: ['app'] },
            '.\n\nWe call the on- and off-switches epigenetics. This is like an extra layer on top of genes that can also change how animals behave. For instance, when rat moms take care of their babies, it can change how their ',
            { q: 6, accepted: ['babies'] },
            ' act when they grow up and become moms themselves. So, the environment plays a big role in behavior, too!'
          ],
          questions: [
            { q: 1, before: 'All the', after: 'together act like a big book of instructions.', accepted: ['genes'] },
            { q: 2, before: 'each version comes from', after: 'parent.', accepted: ['one'] },
            { q: 3, before: 'They can also', after: 'memory and how the animals respond...', accepted: ['affect'] },
            { q: 4, before: 'Where there is poor', after: 'connection (different environment),', accepted: ['internet'] },
            { q: 5, before: 'you prefer the other', after: '.', accepted: ['app'] },
            { q: 6, before: 'it can change how their', after: 'act when they grow up...', accepted: ['babies'] }
          ]
        },

        /* ---------------- PART 2: Q7-14 (8 MATCHING -> A-J) ---------------- */
        {
          num: 2,
          title: 'Part 2 — Information Matching',
          instruction:
            'Read the descriptions of 10 weekend courses & clubs (A–J) on the left and match them to the 8 people (7–14) on the right. There are TWO extra letters you will not need.',
          type: 'info_matching',
          passageTitle: 'Weekend Courses & Clubs Directory (A – J)',
          letters: ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'],
          texts: [
            {
              letter: 'A',
              title: 'Morning Coffee Speaking Club',
              body: 'Meets every Saturday from 09:00 to 11:00 in a central café. Native-level moderators lead casual English discussions for B1–C1 learners. Free coffee included; no grammar drills.'
            },
            {
              letter: 'B',
              title: 'Junior Robotics & Coding Lab',
              body: 'Designed exclusively for teenagers aged 12–16. Students build programmable mini-robots using Python every Sunday afternoon. All hardware kits are provided free of charge.'
            },
            {
              letter: 'C',
              title: 'Intensive IELTS Writing Clinic',
              body: 'A focused 4-week workshop for candidates aiming at Band 7.5+. Every participant submits two essays per week and receives line-by-line written feedback from a former examiner.'
            },
            {
              letter: 'D',
              title: 'Silk Road Photography Walks',
              body: 'Explore historic streets with a professional photojournalist on Sundays. Open to smartphone and DSLR users alike. Learn natural lighting, composition, and street portraits.'
            },
            {
              letter: 'E',
              title: 'Online German for Medical Staff',
              body: 'Live evening Zoom classes tailored for doctors and nurses planning to work in Germany. Covers hospital vocabulary, patient dialogues, and Goethe B2 exam preparation.'
            },
            {
              letter: 'F',
              title: 'Traditional Pottery Studio',
              body: 'Relaxing hands-on clay sculpting and wheel-throwing sessions for complete beginners. Take home your own glazed ceramic mug after two sessions. Materials included.'
            },
            {
              letter: 'G',
              title: 'Public Speaking & Debate Society',
              body: 'Practice persuasive speeches, structured debates, and overcoming stage fright in front of a supportive audience every Friday evening. Ideal for university students and managers.'
            },
            {
              letter: 'H',
              title: 'Zero-to-Hero Korean Hangul Bootcamp',
              body: 'Start reading and writing Korean in a single weekend! Tailored for absolute beginners with zero prior knowledge. Includes printed workbook and TOPIK 1 roadmap.'
            },
            {
              letter: 'I',
              title: 'Mountain Hiking & Eco-Clean Group',
              body: 'Early Sunday bus trips to Chimgan mountains for moderate 10 km hikes. Participants enjoy fresh alpine air while helping collect plastic waste along trails.'
            },
            {
              letter: 'J',
              title: 'Chess Masters Rapid Tournament',
              body: 'Weekly rated rapid chess matches for players with an ELO rating above 1600. Cash prizes for top three finishers; beginners are advised to join our weekday academy instead.'
            }
          ],
          questions: [
            {
              q: 7,
              prompt: 'Aziza already speaks good English and wants an informal Saturday morning place to chat without studying textbook grammar.',
              answer: 'A'
            },
            {
              q: 8,
              prompt: 'Dr. Rustam works long hospital shifts and needs flexible online German lessons focused on medical terminology.',
              answer: 'E'
            },
            {
              q: 9,
              prompt: 'Dilnoza has never studied Korean before and wants to learn the alphabet quickly over one weekend.',
              answer: 'H'
            },
            {
              q: 10,
              prompt: 'Bekzod gets nervous presenting ideas at university and wants to build confidence speaking in front of groups.',
              answer: 'G'
            },
            {
              q: 11,
              prompt: 'Madina scored 6.5 in IELTS Writing and needs detailed individual essay corrections from an experienced examiner.',
              answer: 'C'
            },
            {
              q: 12,
              prompt: 'Sardor loves taking pictures on his phone and wants to learn better outdoor lighting and framing on Sundays.',
              answer: 'D'
            },
            {
              q: 13,
              prompt: 'Nilufar is looking for a creative, stress-free craft hobby where she can make a handmade cup even as a beginner.',
              answer: 'F'
            },
            {
              q: 14,
              prompt: 'Jasur wants an active Sunday outdoor trip in nature that also contributes positively to protecting the environment.',
              answer: 'I'
            }
          ]
        },

        /* ---------------- PART 3: Q15-20 (MATCHING HEADINGS A-H) ---------------- */
        {
          num: 3,
          title: 'Part 3 — Matching Headings',
          instruction:
            'Read the article below. Match each numbered paragraph (15–20) with the most suitable heading (A–H). There are TWO extra headings you do not need.',
          type: 'headings',
          passageTitle: 'How Sleep Shapes Memory and Learning',
          headings: [
            { letter: 'A', text: 'Why pulling all-nighters backfires before exams' },
            { letter: 'B', text: 'The hidden danger of afternoon caffeine' },
            { letter: 'C', text: 'How the brain sorts and stores new information at night' },
            { letter: 'D', text: 'Simple evening habits that improve deep rest' },
            { letter: 'E', text: 'A widespread myth about productive people' },
            { letter: 'F', text: 'The surprising link between dreaming and creativity' },
            { letter: 'G', text: 'Why teenagers naturally wake up later' },
            { letter: 'H', text: 'Short daytime naps as a memory booster' }
          ],
          paragraphs: [
            {
              q: 15,
              text: 'For decades, modern hustle culture celebrated high achievers who claimed to survive on only four hours of sleep. Sleeping less was treated as a badge of dedication, while resting for eight hours was unfairly dismissed as laziness. Today, however, neuroscience has completely overturned this outdated belief.',
              answer: 'E'
            },
            {
              q: 16,
              text: 'Far from being an idle shutdown, sleep is an intensely active maintenance period. During deep non-REM sleep, the hippocampus replays newly learned vocabulary and formulas, transferring fragile short-term memories into permanent long-term storage across the cerebral cortex.',
              answer: 'C'
            },
            {
              q: 17,
              text: 'Students often stay awake until 3:00 AM trying to memorize extra chapters before a major test. Yet laboratory studies prove that sleep-deprived brains lose up to 40 percent of their ability to encode new facts, leading to slower recall and careless errors in the exam hall.',
              answer: 'A'
            },
            {
              q: 18,
              text: 'Later in the night, REM sleep—the stage associated with vivid dreams—plays a different role. Instead of merely storing facts, the dreaming brain connects distant ideas in unexpected ways, explaining why musicians, scientists, and writers frequently wake up with breakthroughs to stubborn problems.',
              answer: 'F'
            },
            {
              q: 19,
              text: 'You do not always need a full night to see cognitive gains. Research conducted with university learners showed that a brief 20-minute nap after an intense afternoon study session significantly improved word retention without causing heavy grogginess.',
              answer: 'H'
            },
            {
              q: 20,
              text: 'Improving sleep quality rarely requires expensive supplements. Keeping a consistent bedtime, dimming bright phone screens an hour before bed, and keeping the bedroom slightly cool are proven, effortless steps that help anyone fall asleep faster and wake up sharper.',
              answer: 'D'
            }
          ]
        },

        /* ---------------- PART 4: Q21-29 (4 MCQ + 5 TRUE/FALSE/NO INFO) ---------------- */
        {
          num: 4,
          title: 'Part 4 — Long Academic Passage',
          instruction:
            'Read the passage carefully. Answer questions 21–24 by choosing A, B, C, or D, and questions 25–29 by choosing TRUE, FALSE, or NO INFORMATION.',
          type: 'long_mixed',
          passageTitle: 'The Forgotten Art of Samarkand Paper',
          passageParagraphs: [
            'Long before modern industrial paper mills existed, the ancient city of Samarkand was celebrated across Eurasia for producing the finest writing paper in the world. Historical chronicles trace the craft back to the eighth century, when papermaking techniques arrived along the Silk Road and were rapidly perfected by Central Asian artisans.',
            'What set Samarkand paper apart from earlier Chinese or Egyptian papyrus was its extraordinary durability and smooth texture. Instead of wood pulp, masters harvested the inner bark of young mulberry trees. The bark was soaked in clear river water for several days, boiled in large cauldrons, and beaten into a silky white paste using wooden hammers powered by waterwheels along the Siab river.',
            'Once pressed into thin sheets and dried in the sun, each sheet was polished by hand with a smooth agate stone or seashell. This final step closed tiny surface pores, preventing ink from bleeding and allowing calligraphers to erase small mistakes cleanly without tearing the page. Because mulberry fibers naturally resist insects and yellowing, medieval manuscripts written on Samarkand paper remain remarkably legible more than a thousand years later.',
            'During the nineteenth century, the arrival of cheap factory-made paper caused traditional workshops to vanish almost completely. For over a hundred years, the ancient recipe seemed lost forever. Fortunately, in the 1990s, master craftsman Zarif Mukhtarov and his family revived the traditional water-powered mill in Konigil village near Samarkand. Today, their handmade paper is once again sought after by international art restorers, historians, and calligraphy studios worldwide.'
          ],
          mcqQuestions: [
            {
              q: 21,
              prompt: 'When did papermaking first become established in Samarkand according to historical records?',
              options: [
                'In the fifth century',
                'In the eighth century',
                'In the twelfth century',
                'In the nineteenth century'
              ],
              answer: 1
            },
            {
              q: 22,
              prompt: 'What raw material gave Samarkand paper its exceptional strength?',
              options: [
                'Dried cotton leaves',
                'Imported Egyptian papyrus',
                'The inner bark of young mulberry trees',
                'Recycled silk garments'
              ],
              answer: 2
            },
            {
              q: 23,
              prompt: 'Why did artisans polish the dried sheets with an agate stone or seashell?',
              options: [
                'To add a golden color to the edges',
                'To stop ink from spreading and make corrections easier',
                'To make the paper lighter for camel transport',
                'To perfume the sheets with river minerals'
              ],
              answer: 1
            },
            {
              q: 24,
              prompt: 'Who played a key role in reviving Samarkand papermaking in the 1990s?',
              options: [
                'A European museum committee',
                'Factory owners from Tashkent',
                'Master craftsman Zarif Mukhtarov and his family',
                'Medieval calligraphy teachers'
              ],
              answer: 2
            }
          ],
          tfniQuestions: [
            {
              q: 25,
              prompt: 'Waterwheels along the Siab river were used to power wooden hammers during production.',
              answer: 'TRUE'
            },
            {
              q: 26,
              prompt: 'Samarkand paper turned yellow quickly when stored for more than a century.',
              answer: 'FALSE'
            },
            {
              q: 27,
              prompt: 'Zarif Mukhtarov learned the papermaking recipe from his grandfather in Bukhara.',
              answer: 'NO INFORMATION'
            },
            {
              q: 28,
              prompt: 'Cheap factory-made paper led to the near disappearance of traditional workshops in the 1800s.',
              answer: 'TRUE'
            },
            {
              q: 29,
              prompt: 'Today, Konigil handmade paper is exported only to neighboring Central Asian countries.',
              answer: 'FALSE'
            }
          ]
        },

        /* ---------------- PART 5: Q30-35 (4 SUMMARY GAP-FILL + 2 C1 MCQ) ---------------- */
        {
          num: 5,
          title: 'Part 5 — Academic Passage (C1)',
          instruction:
            'Read the academic passage. Complete the summary (30–33) using ONE WORD ONLY from the text, then answer questions 34–35 (A, B, C, or D).',
          type: 'academic_mixed',
          passageTitle: 'Artificial Intelligence in Modern Healthcare',
          passageParagraphs: [
            'Over the past decade, artificial intelligence (AI) has moved from theoretical computer science laboratories straight into hospital wards. One of its most celebrated breakthroughs lies in medical imaging: deep-learning algorithms trained on millions of X-rays and MRI scans can now detect early-stage tumors with accuracy rivaling—and occasionally surpassing—seasoned radiologists. Because algorithms never suffer from fatigue during long night shifts, they serve as an invaluable second pair of eyes.',
            'Another transformative area is drug discovery. Historically, developing a single new pharmaceutical compound required more than ten years and billions of dollars in trial-and-error laboratory experiments. Modern AI models can predict how protein molecules fold and interact within hours, narrowing thousands of chemical candidates down to the most promising few before clinical testing even begins.',
            'Yet healthcare leaders caution against viewing AI as a total replacement for human physicians. Algorithms rely heavily on the datasets used to train them; if historical medical records underrepresent certain ethnic groups or rural populations, automated diagnostic tools risk producing biased recommendations. Furthermore, data privacy remains a pressing concern, as hospitals must safeguard sensitive patient files from cyberattacks.',
            'Most ethicists agree that the healthiest future is one of "augmented intelligence," where machines handle repetitive pattern recognition while doctors focus on empathy, nuanced ethical judgment, and building genuine trust with patients.'
          ],
          summaryRows: [
            {
              q: 30,
              before: 'AI systems assist radiologists in spotting early',
              after: 'on X-rays and MRI scans.',
              accepted: ['tumors', 'tumours']
            },
            {
              q: 31,
              before: 'Unlike human staff on night shifts, algorithms never experience',
              after: '.',
              accepted: ['fatigue']
            },
            {
              q: 32,
              before: 'In drug discovery, AI models predict how',
              after: 'molecules interact in just hours.',
              accepted: ['protein']
            },
            {
              q: 33,
              before: 'Incomplete historical datasets can cause AI tools to give',
              after: 'recommendations.',
              accepted: ['biased']
            }
          ],
          mcqQuestions: [
            {
              q: 34,
              prompt: 'What does the author mean by "augmented intelligence" in the final paragraph?',
              options: [
                'Replacing hospital doctors completely with robots',
                'Combining AI analytical speed with human empathy and judgment',
                'Allowing patients to diagnose themselves without clinics',
                'Training doctors to write computer code from scratch'
              ],
              answer: 1
            },
            {
              q: 35,
              prompt: 'What is the overall tone of the writer toward AI in healthcare?',
              options: [
                'Completely skeptical and opposed to any hospital use',
                'Overly enthusiastic while ignoring all ethical risks',
                'Balanced—recognizing major breakthroughs alongside real limitations',
                'Indifferent and focused mainly on financial profits'
              ],
              answer: 2
            }
          ]
        }
      ]
    }
  ];

  const TOTAL_SECONDS = 60 * 60; // 60 daqiqa
  const WARN_SECONDS = 5 * 60; // Oxirgi 5 daqiqada sariq

  let mountContainer = null;
  let onExitCallback = null;
  let onCompleteCallback = null;
  let activeTest = null;
  let viewPartIdx = 0; // 0..4
  let fontSizePx = 15.5;
  let remainingSec = TOTAL_SECONDS;
  let timerId = null;
  let answers = {}; // { [qNum]: value }

  function formatMMSS(sec) {
    const s = Math.max(0, Math.floor(sec));
    const m = Math.floor(s / 60);
    const rem = s % 60;
    return `${String(m).padStart(2, '0')}:${String(rem).padStart(2, '0')}`;
  }

  function getRingColor() {
    if (remainingSec > 0 && remainingSec <= WARN_SECONDS) return '#EAB308';
    return '#174D3A';
  }

  function stopTimer() {
    if (timerId) {
      clearInterval(timerId);
      timerId = null;
    }
  }

  function cleanupAll() {
    stopTimer();
    document.body.style.overflow = '';
  }

  function getPartQuestionNums(part) {
    if (part.type === 'cloze' || part.type === 'info_matching') return part.questions.map((q) => q.q);
    if (part.type === 'headings') return part.paragraphs.map((p) => p.q);
    if (part.type === 'long_mixed') {
      return [...part.mcqQuestions.map((q) => q.q), ...part.tfniQuestions.map((q) => q.q)];
    }
    if (part.type === 'academic_mixed') {
      return [...part.summaryRows.map((r) => r.q), ...part.mcqQuestions.map((q) => q.q)];
    }
    return [];
  }

  function isAnswered(qNum) {
    const val = answers[qNum];
    if (val === undefined || val === null) return false;
    if (typeof val === 'string') return val.trim().length > 0;
    return true;
  }

  function updateTimerDOM() {
    const timeEl = document.getElementById('cefr-r-timer-text');
    const ringEl = document.getElementById('cefr-r-timer-ring');
    const color = getRingColor();
    const isWarn = remainingSec > 0 && remainingSec <= WARN_SECONDS;
    if (timeEl) {
      timeEl.textContent = formatMMSS(remainingSec);
      timeEl.style.color = isWarn ? '#CA8A04' : '#111827';
    }
    if (ringEl) {
      const r = 19;
      const circ = 2 * Math.PI * r;
      const frac = Math.max(0, Math.min(1, remainingSec / TOTAL_SECONDS));
      ringEl.style.strokeDashoffset = String(circ * (1 - frac));
      ringEl.setAttribute('stroke', color);
    }
  }

  function updateNavBadgesDOM() {
    activeTest.parts.forEach((p, idx) => {
      const qNums = getPartQuestionNums(p);
      const done = qNums.filter(isAnswered).length;
      const el = document.querySelector(`[data-r-part-cnt="${idx}"]`);
      if (el) el.textContent = `${done}/${qNums.length}`;
    });
    for (let q = 1; q <= 35; q++) {
      const dot = document.querySelector(`[data-r-qdot="${q}"]`);
      if (dot) dot.classList.toggle('is-answered', isAnswered(q));
    }
    const totalDone = Array.from({ length: 35 }, (_, i) => i + 1).filter(isAnswered).length;
    const totalEl = document.getElementById('cefr-r-total-ans');
    if (totalEl) totalEl.textContent = `${totalDone} / 35 javob`;
  }

  function renderLeftPassage(part) {
    const esc = App.utils.escapeHtml;

    if (part.type === 'cloze') {
      const html = (part.passageSegments || [])
        .map((seg) => {
          if (typeof seg === 'string') return esc(seg);
          const val = answers[seg.q] ? esc(answers[seg.q]) : '';
          return `<span class="cefr-r-inline-gap" data-r-gap-badge="${seg.q}">(${seg.q}) ${val || '________'}</span>`;
        })
        .join('');
      return `
        <h2 class="cefr-r-passage-title">${esc(part.passageTitle)}</h2>
        <div class="cefr-r-passage-text" style="font-size:${fontSizePx}px;white-space:pre-line;">${html}</div>
      `;
    }

    if (part.type === 'info_matching') {
      return `
        <h2 class="cefr-r-passage-title">${esc(part.passageTitle)}</h2>
        <div class="list-stack" style="gap:12px;">
          ${part.texts
            .map(
              (t) => `
            <div class="cefr-r-notice-card">
              <div style="display:flex;align-items:center;gap:10px;margin-bottom:6px;">
                <span class="cefr-l-qnum" style="border-radius:7px;">${t.letter}</span>
                <strong style="font-size:14.5px;color:#111827;">${esc(t.title)}</strong>
              </div>
              <p style="margin:0;font-size:${fontSizePx - 1}px;line-height:1.6;color:#44403C;">${esc(t.body)}</p>
            </div>
          `
            )
            .join('')}
        </div>
      `;
    }

    if (part.type === 'headings') {
      return `
        <h2 class="cefr-r-passage-title">${esc(part.passageTitle)}</h2>
        <div class="list-stack" style="gap:16px;">
          ${part.paragraphs
            .map(
              (p) => `
            <div class="cefr-r-para-block">
              <div class="cefr-r-para-badge">Paragraph ${p.q}</div>
              <p class="cefr-r-passage-text" style="font-size:${fontSizePx}px;margin:0;">${esc(p.text)}</p>
            </div>
          `
            )
            .join('')}
        </div>
      `;
    }

    // Part 4 & Part 5 long academic passages
    return `
      <h2 class="cefr-r-passage-title">${esc(part.passageTitle)}</h2>
      <div class="list-stack" style="gap:14px;">
        ${part.passageParagraphs
          .map(
            (para) => `<p class="cefr-r-passage-text" style="font-size:${fontSizePx}px;margin:0;">${esc(para)}</p>`
          )
          .join('')}
      </div>
    `;
  }

  function renderRightQuestions(part) {
    const esc = App.utils.escapeHtml;

    if (part.type === 'cloze') {
      return `
        <div class="list-stack" style="gap:12px;">
          ${part.questions
            .map(
              (item) => `
            <div class="cefr-r-qitem">
              <div class="cefr-l-gap-row">
                <span class="cefr-l-qnum">${item.q}</span>
                <div class="cefr-l-gap-line">
                  <span>${esc(item.before)}</span>
                  <input
                    type="text"
                    class="cefr-l-gap-input"
                    style="width:155px;"
                    data-r-text-q="${item.q}"
                    value="${esc(answers[item.q] || '')}"
                    placeholder="Matndan 1 so‘z..."
                    autocomplete="off"
                    spellcheck="false"
                  >
                  <span>${esc(item.after)}</span>
                </div>
              </div>
            </div>
          `
            )
            .join('')}
        </div>
      `;
    }

    if (part.type === 'info_matching') {
      return `
        <div class="list-stack" style="gap:12px;">
          ${part.questions
            .map(
              (item) => `
            <div class="cefr-r-qitem">
              <div style="display:flex;align-items:flex-start;gap:10px;margin-bottom:10px;">
                <span class="cefr-l-qnum">${item.q}</span>
                <div style="font-size:13.5px;line-height:1.5;color:#111827;font-weight:600;">${esc(item.prompt)}</div>
              </div>
              <div style="display:flex;align-items:center;justify-content:flex-end;">
                <select class="cefr-l-select" data-r-select-q="${item.q}">
                  <option value="">Harf tanlang (A–J)...</option>
                  ${part.letters
                    .map(
                      (lt) =>
                        `<option value="${lt}" ${answers[item.q] === lt ? 'selected' : ''}>${lt}</option>`
                    )
                    .join('')}
                </select>
              </div>
            </div>
          `
            )
            .join('')}
        </div>
      `;
    }

    if (part.type === 'headings') {
      return `
        <div class="cefr-r-headings-box" style="margin-bottom:16px;">
          <div class="cefr-eyebrow" style="margin-bottom:10px;">LIST OF HEADINGS (A – H)</div>
          <div class="list-stack" style="gap:7px;">
            ${part.headings
              .map(
                (h) => `
              <div class="cefr-l-match-opt">
                <span class="cefr-l-opt-letter">${h.letter}</span>
                <span>${esc(h.text)}</span>
              </div>
            `
              )
              .join('')}
          </div>
        </div>

        <div class="list-stack" style="gap:10px;">
          ${part.paragraphs
            .map(
              (p) => `
            <div class="cefr-l-match-row">
              <div style="display:flex;align-items:center;gap:10px;">
                <span class="cefr-l-qnum">${p.q}</span>
                <strong style="font-size:13.5px;">Paragraph ${p.q}</strong>
              </div>
              <select class="cefr-l-select" data-r-select-q="${p.q}">
                <option value="">Tanlang...</option>
                ${part.headings
                  .map(
                    (h) =>
                      `<option value="${h.letter}" ${answers[p.q] === h.letter ? 'selected' : ''}>${h.letter}</option>`
                  )
                  .join('')}
              </select>
            </div>
          `
            )
            .join('')}
        </div>
      `;
    }

    if (part.type === 'long_mixed') {
      return `
        <div class="cefr-l-extract-banner" style="margin-top:0;margin-bottom:12px;">Questions 21–24 • Multiple Choice (A–D)</div>
        <div class="list-stack" style="gap:12px;margin-bottom:20px;">
          ${part.mcqQuestions
            .map(
              (item) => `
            <div class="cefr-r-qitem">
              <div class="cefr-l-qhead">
                <span class="cefr-l-qnum">${item.q}</span>
                <strong>${esc(item.prompt)}</strong>
              </div>
              <div class="list-stack" style="gap:7px;">
                ${item.options
                  .map(
                    (opt, idx) => `
                  <button
                    type="button"
                    class="cefr-l-opt-btn ${answers[item.q] === idx ? 'selected' : ''}"
                    data-r-mcq-q="${item.q}"
                    data-r-mcq-idx="${idx}"
                  >
                    <span class="cefr-l-opt-letter">${String.fromCharCode(65 + idx)}</span>
                    <span>${esc(opt)}</span>
                  </button>
                `
                  )
                  .join('')}
              </div>
            </div>
          `
            )
            .join('')}
        </div>

        <div class="cefr-l-extract-banner" style="margin-bottom:12px;">Questions 25–29 • True / False / No Information</div>
        <div class="list-stack" style="gap:12px;">
          ${part.tfniQuestions
            .map(
              (item) => `
            <div class="cefr-r-qitem">
              <div class="cefr-l-qhead">
                <span class="cefr-l-qnum">${item.q}</span>
                <strong>${esc(item.prompt)}</strong>
              </div>
              <div class="cefr-r-tfni-row">
                ${['TRUE', 'FALSE', 'NO INFORMATION']
                  .map(
                    (val) => `
                  <button
                    type="button"
                    class="cefr-r-tfni-btn ${answers[item.q] === val ? 'selected' : ''}"
                    data-r-tfni-q="${item.q}"
                    data-r-tfni-val="${val}"
                  >${val}</button>
                `
                  )
                  .join('')}
              </div>
            </div>
          `
            )
            .join('')}
        </div>
      `;
    }

    if (part.type === 'academic_mixed') {
      return `
        <div class="cefr-l-extract-banner" style="margin-top:0;margin-bottom:12px;">Questions 30–33 • Summary Completion (ONE WORD ONLY)</div>
        <div class="cefr-r-qitem" style="margin-bottom:20px;">
          <div class="list-stack" style="gap:12px;">
            ${part.summaryRows
              .map(
                (row) => `
              <div class="cefr-l-gap-row">
                <span class="cefr-l-qnum">${row.q}</span>
                <div class="cefr-l-gap-line">
                  <span>${esc(row.before)}</span>
                  <input
                    type="text"
                    class="cefr-l-gap-input"
                    style="width:150px;"
                    data-r-text-q="${row.q}"
                    value="${esc(answers[row.q] || '')}"
                    placeholder="1 so‘z..."
                    autocomplete="off"
                    spellcheck="false"
                  >
                  <span>${esc(row.after)}</span>
                </div>
              </div>
            `
              )
              .join('')}
          </div>
        </div>

        <div class="cefr-l-extract-banner" style="margin-bottom:12px;">Questions 34–35 • Academic Inference (A–D)</div>
        <div class="list-stack" style="gap:12px;">
          ${part.mcqQuestions
            .map(
              (item) => `
            <div class="cefr-r-qitem">
              <div class="cefr-l-qhead">
                <span class="cefr-l-qnum">${item.q}</span>
                <strong>${esc(item.prompt)}</strong>
              </div>
              <div class="list-stack" style="gap:7px;">
                ${item.options
                  .map(
                    (opt, idx) => `
                  <button
                    type="button"
                    class="cefr-l-opt-btn ${answers[item.q] === idx ? 'selected' : ''}"
                    data-r-mcq-q="${item.q}"
                    data-r-mcq-idx="${idx}"
                  >
                    <span class="cefr-l-opt-letter">${String.fromCharCode(65 + idx)}</span>
                    <span>${esc(opt)}</span>
                  </button>
                `
                  )
                  .join('')}
              </div>
            </div>
          `
            )
            .join('')}
        </div>
      `;
    }

    return '';
  }

  function renderStage() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;
    const part = activeTest.parts[viewPartIdx];
    const totalDone = Array.from({ length: 35 }, (_, i) => i + 1).filter(isAnswered).length;

    const r = 19;
    const circ = 2 * Math.PI * r;
    const frac = Math.max(0, Math.min(1, remainingSec / TOTAL_SECONDS));
    const dashOffset = circ * (1 - frac);
    const ringColor = getRingColor();
    const isWarn = remainingSec > 0 && remainingSec <= WARN_SECONDS;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-reading-shell">
        <!-- 1. YUQORI RASMIY PANEL -->
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="cefr-r-exit-btn" title="Imtihondan chiqish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#78716C;text-transform:uppercase;">
                READING • PART ${part.num} / 5
              </div>
              <div style="font-size:15px;font-weight:800;color:#111827;">${esc(activeTest.shortTitle)}</div>
            </div>
          </div>

          <div class="cefr-l-part-tabs">
            ${activeTest.parts
              .map((p, idx) => {
                const qNums = getPartQuestionNums(p);
                const done = qNums.filter(isAnswered).length;
                return `
                  <button
                    type="button"
                    class="cefr-l-part-tab ${viewPartIdx === idx ? 'active' : ''}"
                    data-r-part-tab="${idx}"
                  >
                    <span>Part ${p.num}</span>
                    <small data-r-part-cnt="${idx}">${done}/${qNums.length}</small>
                  </button>
                `;
              })
              .join('')}
          </div>

          <div style="display:flex;align-items:center;gap:10px;">
            <div class="cefr-w-mini-timer" title="Qolgan umumiy vaqt (60 daqiqa)">
              <svg width="46" height="46" viewBox="0 0 46 46">
                <circle cx="23" cy="23" r="${r}" fill="#FFFFFF" stroke="#EAE4D7" stroke-width="3.5"></circle>
                <circle
                  id="cefr-r-timer-ring"
                  cx="23"
                  cy="23"
                  r="${r}"
                  fill="none"
                  stroke="${ringColor}"
                  stroke-width="3.5"
                  stroke-linecap="round"
                  stroke-dasharray="${circ}"
                  stroke-dashoffset="${dashOffset}"
                  transform="rotate(-90 23 23)"
                ></circle>
              </svg>
              <span id="cefr-r-timer-text" style="color:${isWarn ? '#CA8A04' : '#111827'};">${formatMMSS(remainingSec)}</span>
            </div>

            <button type="button" class="btn btn-sm cefr-w-submit-btn" id="cefr-r-finish-btn">
              ✓ Yakunlash
            </button>
          </div>
        </header>

        <!-- 2. MUSTAQIL AYLANUVCHI 2 USTUNLI SPLIT-SCREEN (CHAP: MATN | O'NG: SAVOLLAR) -->
        <div class="cefr-r-split">
          <article class="cefr-r-pane cefr-r-passage-pane">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid #EAE4D7;">
              <span class="cefr-w-part-pill">Part ${part.num} • Matn</span>
              <div style="display:flex;align-items:center;gap:6px;">
                <button type="button" class="cefr-r-font-btn" id="cefr-r-font-dec" title="Shriftni kichraytirish">A-</button>
                <button type="button" class="cefr-r-font-btn" id="cefr-r-font-inc" title="Shriftni kattalashtirish">A+</button>
              </div>
            </div>
            ${renderLeftPassage(part)}
          </article>

          <aside class="cefr-r-pane cefr-r-questions-pane">
            <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid #EAE4D7;flex-wrap:wrap;">
              <div>
                <strong style="font-size:15px;color:#111827;display:block;">${esc(part.title)}</strong>
                <span style="font-size:12.5px;color:#57534E;line-height:1.45;display:block;margin-top:2px;">${esc(part.instruction)}</span>
              </div>
              <span id="cefr-r-total-ans" class="cefr-w-word-pill ${totalDone === 35 ? 'is-ok' : ''}">${totalDone} / 35 javob</span>
            </div>

            ${renderRightQuestions(part)}

            <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:18px;padding-top:14px;border-top:1px solid #EAE4D7;">
              <button type="button" class="btn btn-outline btn-sm" id="cefr-r-prev-part" ${viewPartIdx === 0 ? 'disabled' : ''}>
                ← Oldingi Part
              </button>
              ${
                viewPartIdx < 4
                  ? `<button type="button" class="btn btn-primary btn-sm" id="cefr-r-next-part">Part ${viewPartIdx + 2} ga o‘tish →</button>`
                  : `<button type="button" class="btn btn-sm cefr-w-submit-btn" id="cefr-r-bottom-finish">✓ Barcha 35 savolni yakunlash</button>`
              }
            </div>
          </aside>
        </div>

        <!-- 3. PASTKI 1–35 SAVOL NAVIGATORI -->
        <footer class="cefr-l-bottom-nav">
          <div class="cefr-l-qdots">
            ${Array.from({ length: 35 }, (_, i) => i + 1)
              .map((qNum) => {
                const pIdx = activeTest.parts.findIndex((p) => getPartQuestionNums(p).includes(qNum));
                return `
                  <button
                    type="button"
                    class="cefr-l-qdot ${isAnswered(qNum) ? 'is-answered' : ''} ${pIdx === viewPartIdx ? 'is-current' : ''}"
                    data-r-qdot="${qNum}"
                    data-r-qpart="${pIdx}"
                  >${qNum}</button>
                `;
              })
              .join('')}
          </div>
        </footer>
      </section>
    `;

    // Hodisalar
    document.getElementById('cefr-r-exit-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-r-finish-btn')?.addEventListener('click', finishCefrReading);
    document.getElementById('cefr-r-bottom-finish')?.addEventListener('click', finishCefrReading);

    document.getElementById('cefr-r-font-dec')?.addEventListener('click', () => {
      fontSizePx = Math.max(13, fontSizePx - 1.5);
      renderStage();
    });
    document.getElementById('cefr-r-font-inc')?.addEventListener('click', () => {
      fontSizePx = Math.min(21, fontSizePx + 1.5);
      renderStage();
    });

    mountContainer.querySelectorAll('[data-r-part-tab]').forEach((btn) => {
      btn.addEventListener('click', () => {
        viewPartIdx = Number(btn.dataset.rPartTab);
        renderStage();
      });
    });

    document.getElementById('cefr-r-prev-part')?.addEventListener('click', () => {
      if (viewPartIdx > 0) {
        viewPartIdx -= 1;
        renderStage();
      }
    });
    document.getElementById('cefr-r-next-part')?.addEventListener('click', () => {
      if (viewPartIdx < activeTest.parts.length - 1) {
        viewPartIdx += 1;
        renderStage();
      }
    });

    mountContainer.querySelectorAll('[data-r-qdot]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const targetPart = Number(btn.dataset.rQpart);
        if (targetPart !== viewPartIdx) {
          viewPartIdx = targetPart;
          renderStage();
        }
      });
    });

    // Text inputs (Part 1 Cloze & Part 5 Summary)
    mountContainer.querySelectorAll('[data-r-text-q]').forEach((inp) => {
      inp.addEventListener('input', () => {
        const q = Number(inp.dataset.rTextQ);
        answers[q] = inp.value;
        const badge = mountContainer.querySelector(`[data-r-gap-badge="${q}"]`);
        if (badge) {
          const v = inp.value.trim();
          badge.textContent = `(${q}) ${v || '________'}`;
        }
        updateNavBadgesDOM();
      });
    });

    // Selects (Part 2 Info Matching & Part 3 Headings)
    mountContainer.querySelectorAll('[data-r-select-q]').forEach((sel) => {
      sel.addEventListener('change', () => {
        const q = Number(sel.dataset.rSelectQ);
        answers[q] = sel.value;
        updateNavBadgesDOM();
      });
    });

    // MCQ (Part 4 & Part 5)
    mountContainer.querySelectorAll('[data-r-mcq-q]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const q = Number(btn.dataset.rMcqQ);
        const idx = Number(btn.dataset.rMcqIdx);
        answers[q] = idx;
        mountContainer.querySelectorAll(`[data-r-mcq-q="${q}"]`).forEach((b) => {
          b.classList.toggle('selected', Number(b.dataset.rMcqIdx) === idx);
        });
        updateNavBadgesDOM();
      });
    });

    // True / False / No Information (Part 4)
    mountContainer.querySelectorAll('[data-r-tfni-q]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const q = Number(btn.dataset.rTfniQ);
        const val = btn.dataset.rTfniVal;
        answers[q] = val;
        mountContainer.querySelectorAll(`[data-r-tfni-q="${q}"]`).forEach((b) => {
          b.classList.toggle('selected', b.dataset.rTfniVal === val);
        });
        updateNavBadgesDOM();
      });
    });
  }

  function gradeTest() {
    let totalCorrect = 0;
    const partBreakdown = [];
    const detailedReview = [];

    activeTest.parts.forEach((p) => {
      let pCorrect = 0;
      const qNums = getPartQuestionNums(p);

      if (p.type === 'cloze') {
        p.questions.forEach((item) => {
          const raw = String(answers[item.q] || '').trim().toLowerCase();
          const ok = raw.length > 0 && item.accepted.includes(raw);
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            section: `Part ${p.num}`,
            prompt: `${item.q}. ${item.before} ___ ${item.after}`,
            picked: answers[item.q] ? String(answers[item.q]).trim() : '—',
            pickedText: answers[item.q] ? String(answers[item.q]).trim() : 'Yozilmagan',
            correct: item.accepted[0],
            correctText: item.accepted[0],
            ok
          });
        });
      } else if (p.type === 'info_matching') {
        p.questions.forEach((item) => {
          const picked = String(answers[item.q] || '').trim().toUpperCase();
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            section: `Part ${p.num}`,
            prompt: `${item.q}. ${item.prompt}`,
            picked: picked || '—',
            pickedText: picked || 'Tanlanmagan',
            correct: item.answer,
            correctText: item.answer,
            ok
          });
        });
      } else if (p.type === 'headings') {
        p.paragraphs.forEach((para) => {
          const picked = String(answers[para.q] || '').trim().toUpperCase();
          const ok = picked === para.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: para.q,
            section: `Part ${p.num}`,
            prompt: `${para.q}. Paragraph ${para.q} — Sarlavha tanlash`,
            picked: picked || '—',
            pickedText: picked || 'Tanlanmagan',
            correct: para.answer,
            correctText: para.answer,
            ok
          });
        });
      } else if (p.type === 'long_mixed') {
        p.mcqQuestions.forEach((item) => {
          const picked = answers[item.q];
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            section: `Part ${p.num}`,
            prompt: `${item.q}. ${item.prompt}`,
            picked: picked !== undefined ? String.fromCharCode(65 + picked) : '—',
            pickedText: picked !== undefined ? `${String.fromCharCode(65 + picked)}) ${item.options[picked]}` : 'Belgilanmagan',
            correct: String.fromCharCode(65 + item.answer),
            correctText: `${String.fromCharCode(65 + item.answer)}) ${item.options[item.answer]}`,
            ok
          });
        });
        p.tfniQuestions.forEach((item) => {
          const picked = String(answers[item.q] || '').trim().toUpperCase();
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            section: `Part ${p.num}`,
            prompt: `${item.q}. ${item.prompt}`,
            picked: picked === 'NO INFORMATION' ? 'NI' : picked || '—',
            pickedText: picked || 'Belgilanmagan',
            correct: item.answer === 'NO INFORMATION' ? 'NI' : item.answer,
            correctText: item.answer,
            ok
          });
        });
      } else if (p.type === 'academic_mixed') {
        p.summaryRows.forEach((row) => {
          const raw = String(answers[row.q] || '').trim().toLowerCase();
          const ok = raw.length > 0 && row.accepted.includes(raw);
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: row.q,
            section: `Part ${p.num}`,
            prompt: `${row.q}. ${row.before} ___ ${row.after}`,
            picked: answers[row.q] ? String(answers[row.q]).trim() : '—',
            pickedText: answers[row.q] ? String(answers[row.q]).trim() : 'Yozilmagan',
            correct: row.accepted[0],
            correctText: row.accepted[0],
            ok
          });
        });
        p.mcqQuestions.forEach((item) => {
          const picked = answers[item.q];
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            section: `Part ${p.num}`,
            prompt: `${item.q}. ${item.prompt}`,
            picked: picked !== undefined ? String.fromCharCode(65 + picked) : '—',
            pickedText: picked !== undefined ? `${String.fromCharCode(65 + picked)}) ${item.options[picked]}` : 'Belgilanmagan',
            correct: String.fromCharCode(65 + item.answer),
            correctText: `${String.fromCharCode(65 + item.answer)}) ${item.options[item.answer]}`,
            ok
          });
        });
      }

      partBreakdown.push({
        part: p.num,
        title: p.title,
        correct: pCorrect,
        total: qNums.length
      });
    });

    return { totalCorrect, partBreakdown, detailedReview };
  }

  function finishCefrReading() {
    cleanupAll();
    const { totalCorrect, partBreakdown, detailedReview } = gradeTest();
    const pts = Math.round((totalCorrect / 35) * 75);
    const cefrCode = pts >= 65 ? 'C1' : pts >= 51 ? 'B2' : pts >= 38 ? 'B1' : 'A2';
    const cefrSub =
      cefrCode === 'C1'
        ? 'Advanced (65–75 ball)'
        : cefrCode === 'B2'
          ? 'Upper-Intermediate (51–64 ball)'
          : cefrCode === 'B1'
            ? 'Intermediate (38–50 ball)'
            : 'Elementary';

    if (onCompleteCallback) {
      onCompleteCallback({
        skill: 'reading',
        pts,
        cefrCode,
        cefrSub,
        correct: totalCorrect,
        total: 35,
        scorePct: Math.round((totalCorrect / 35) * 100)
      });
      return;
    }

    const savedAttempt = App.store.saveExamAttempt({
      examId: 'cefr-level',
      cefrSkill: 'reading',
      examTitle: activeTest ? activeTest.title : 'CEFR Reading Mock',
      examType: 'cefr',
      recCourseId: cefrCode === 'B2' || cefrCode === 'C1' ? 'crs-6' : 'crs-1',
      overallLabel: `${cefrCode} (${pts} ball)`,
      overallSub: cefrSub,
      scorePct: Math.round((totalCorrect / 35) * 100),
      correctCnt: totalCorrect,
      totalQs: 35,
      rawAnswers: { ...answers },
      skills: {
        reading: Math.round((totalCorrect / 35) * 100)
      },
      review: detailedReview
    });

    App.toast(`CEFR Reading yakunlandi! Natija: ${totalCorrect}/35 (${cefrCode} — ${pts}/75 ball)`, 'success');
    renderSummary(savedAttempt, pts, cefrCode, cefrSub, totalCorrect, partBreakdown, detailedReview);
  }

  function renderSummary(attempt, pts, cefrCode, cefrSub, totalCorrect, partBreakdown, detailedReview) {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <div style="max-width:940px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="cefr-r-sum-back">
            ${App.icon('arrowLeft')} Imtihon kutubxonasiga qaytish
          </button>
          <span class="badge badge-primary">CEFR Multilevel Reading (35 savol • 75 ball)</span>
        </div>

        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">✓ Barcha 5 ta Part tekshirildi</span>
            <h1 style="font-size:var(--text-xl);color:#FFFFFF;margin:0 0 6px;">${esc(activeTest.title)}</h1>
            <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.84);margin:0;">
              ${esc(cefrSub)} • To‘g‘ri javoblar: ${totalCorrect} / 35 (${Math.round((totalCorrect / 35) * 100)}%)
            </p>
          </div>
          <div class="exam-score-circle">
            <strong>${esc(cefrCode)}</strong>
            <span>${pts} / 75 ball</span>
          </div>
        </section>

        <section class="card" style="padding:20px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 14px;">📊 5 ta Part bo‘yicha natijalar</h2>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;">
            ${partBreakdown
              .map(
                (pb) => `
              <div style="padding:12px 14px;border-radius:12px;background:var(--bg-surface-alt);border:1px solid var(--border-color);display:flex;align-items:center;justify-content:space-between;gap:10px;">
                <strong style="font-size:13px;">${esc(pb.title)}</strong>
                <span class="cefr-w-word-pill ${pb.correct >= Math.ceil(pb.total * 0.6) ? 'is-ok' : ''}">
                  <strong>${pb.correct} / ${pb.total}</strong>
                </span>
              </div>
            `
              )
              .join('')}
          </div>
        </section>

        <section class="card" style="padding:20px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 14px;">🔑 Javoblar kaliti (1 – 35)</h2>
          <div class="cefr-l-key-grid">
            ${detailedReview
              .map(
                (r) => `
              <div class="cefr-l-key-cell ${r.ok ? 'is-ok' : 'is-bad'}">
                <span class="cefr-l-key-q">${r.q}</span>
                <span class="cefr-l-key-val">${esc(r.picked)}</span>
                <span class="cefr-l-key-ans">${r.ok ? '✓' : `→ ${esc(r.correct)}`}</span>
              </div>
            `
              )
              .join('')}
          </div>
        </section>

        <div style="display:flex;justify-content:flex-end;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline" id="cefr-r-sum-retry">↻ Qayta topshirish</button>
          <button type="button" class="btn btn-primary" id="cefr-r-sum-done">Kutubxonaga qaytish</button>
        </div>
      </div>
    `;

    document.getElementById('cefr-r-sum-back')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('cefr-r-sum-done')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('cefr-r-sum-retry')?.addEventListener('click', () => {
      launch(mountContainer, 0, onExitCallback);
    });
  }

  function renderPreCheck() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-precheck-shell">
        <div class="cefr-precheck-card">
          <div class="cefr-precheck-icon">📖</div>
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">CEFR MULTILEVEL • READING</div>
          <h1 class="cefr-precheck-title">${esc(activeTest.shortTitle)}</h1>
          <p class="cefr-precheck-sub">
            Imtihonni boshlashni tasdiqlang — 60 daqiqalik taymer va 5 ta Reading bo‘limi ochiladi.
          </p>

          <div class="cefr-precheck-facts">
            <div><strong>5 ta Part</strong><span>35 ta savol</span></div>
            <div><strong>60 daqiqa</strong><span>Umumiy vaqt</span></div>
            <div><strong>75 ball</strong><span>Rasmiy shkala</span></div>
          </div>

          <ul class="cefr-precheck-rules">
            <li><strong>Part 1 (1–6)</strong>: Gap-Fill matn (1 ta so‘z) • <strong>Part 2 (7–14)</strong>: Moslashtirish (A–J).</li>
            <li><strong>Part 3 (15–20)</strong>: Sarlavha tanlash (A–H) • <strong>Part 4 (21–29)</strong>: MCQ + True/False/No Info.</li>
            <li><strong>Part 5 (30–35)</strong>: Akademik xulosa to‘ldirish + C1 tahlil savollari.</li>
          </ul>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="cefr-r-pre-cancel">← Orqaga</button>
            <button type="button" class="btn cefr-w-submit-btn" id="cefr-r-pre-start">Imtihonni boshlash →</button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('cefr-r-pre-cancel')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-r-pre-start')?.addEventListener('click', () => {
      renderStage();
      timerId = setInterval(() => {
        remainingSec -= 1;
        updateTimerDOM();
        if (remainingSec <= 0) {
          cleanupAll();
          App.toast('60 daqiqa vaqt tugadi! Reading javoblaringiz avtomatik tekshirildi.', 'warning');
          finishCefrReading();
        }
      }, 1000);
    });
  }

  function launch(container, testIndex = 0, onExit = null, onComplete = null) {
    cleanupAll();
    document.body.style.overflow = 'hidden';
    mountContainer = container;
    onExitCallback = onExit;
    onCompleteCallback = onComplete;
    activeTest = CEFR_READING_TESTS[testIndex % CEFR_READING_TESTS.length];
    viewPartIdx = 0;
    remainingSec = TOTAL_SECONDS;
    answers = {};
    renderPreCheck();
  }

  /* ========================================================================
     INTERAKTIV SPLIT-SCREEN TAHLIL REJIMI (MATNDA DALILNI BELGILAB KO'RSATISH)
     ======================================================================== */
  const EVIDENCE_PHRASES = {
    1: 'Their genes play a huge role',
    2: 'using one of the music apps',
    3: 'These variants can affect things',
    4: 'If you have a good internet connection',
    5: 'better to use the first app',
    6: 'rat moms take care of their babies',
    21: 'trace the craft back to the eighth century',
    22: 'harvested the inner bark of young mulberry trees',
    23: 'preventing ink from bleeding and allowing calligraphers to erase small mistakes cleanly',
    24: 'master craftsman Zarif Mukhtarov and his family revived the traditional water-powered mill',
    25: 'beaten into a silky white paste using wooden hammers powered by waterwheels along the Siab river',
    26: 'mulberry fibers naturally resist insects and yellowing',
    27: 'in Konigil village near Samarkand',
    28: 'the arrival of cheap factory-made paper caused traditional workshops to vanish almost completely',
    29: 'sought after by international art restorers, historians, and calligraphy studios worldwide',
    30: 'can now detect early-stage tumors with accuracy',
    31: 'Because algorithms never suffer from fatigue during long night shifts',
    32: 'predict how protein molecules fold and interact within hours',
    33: 'automated diagnostic tools risk producing biased recommendations',
    34: 'where machines handle repetitive pattern recognition while doctors focus on empathy, nuanced ethical judgment, and building genuine trust with patients',
    35: 'Yet healthcare leaders caution against viewing AI as a total replacement for human physicians'
  };

  let focusedReviewQ = 1;
  let activeReviewAttempt = null;
  let reviewGradedMap = {}; // { [qNum]: { ok, picked, correct, pickedText, correctText } }

  function highlightEvidenceInText(rawText, qNums) {
    let html = App.utils.escapeHtml(rawText);
    qNums.forEach((q) => {
      const phrase = EVIDENCE_PHRASES[q];
      if (!phrase) return;
      const escapedPhrase = App.utils.escapeHtml(phrase);
      if (html.includes(escapedPhrase)) {
        const isFocus = focusedReviewQ === q;
        html = html.replace(
          escapedPhrase,
          `<mark class="cefr-r-evidence ${isFocus ? 'is-evidence-focus' : ''}" data-r-ev="${q}"><span class="cefr-r-ev-tag">Q${q}</span>${escapedPhrase}</mark>`
        );
      }
    });
    return html;
  }

  function renderReviewLeftPassage(part) {
    const esc = App.utils.escapeHtml;

    if (part.type === 'cloze') {
      const qNums = getPartQuestionNums(part);
      const html = (part.passageSegments || [])
        .map((seg) => {
          if (typeof seg === 'string') return highlightEvidenceInText(seg, qNums);
          const g = reviewGradedMap[seg.q] || { ok: false, correct: seg.accepted[0] };
          const isFocus = focusedReviewQ === seg.q;
          return `<span class="cefr-r-inline-gap ${g.ok ? 'is-rev-ok' : 'is-rev-ans'} ${
            isFocus ? 'is-evidence-focus' : ''
          }">(${seg.q}) ${esc(seg.accepted[0])}</span>`;
        })
        .join('');
      return `
        <h2 class="cefr-r-passage-title">${esc(part.passageTitle)}</h2>
        <div class="cefr-r-passage-text" style="font-size:${fontSizePx}px;white-space:pre-line;">${html}</div>
      `;
    }

    if (part.type === 'info_matching') {
      const focusedItem = part.questions.find((q) => q.q === focusedReviewQ);
      const focusedLetter = focusedItem ? focusedItem.answer : '';
      return `
        <h2 class="cefr-r-passage-title">${esc(part.passageTitle)}</h2>
        <div class="list-stack" style="gap:12px;">
          ${part.texts
            .map((t) => {
              const matchedQs = part.questions.filter((q) => q.answer === t.letter).map((q) => `Q${q.q}`);
              const isFocus = focusedLetter === t.letter;
              return `
                <div class="cefr-r-notice-card ${isFocus ? 'is-evidence-focus' : ''}" data-r-ev-letter="${t.letter}">
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:6px;flex-wrap:wrap;">
                    <div style="display:flex;align-items:center;gap:10px;">
                      <span class="cefr-l-qnum" style="border-radius:7px;">${t.letter}</span>
                      <strong style="font-size:14.5px;color:#111827;">${esc(t.title)}</strong>
                    </div>
                    ${
                      matchedQs.length
                        ? `<span class="cefr-r-ev-pill">📍 ${matchedQs.join(', ')} javobi</span>`
                        : ''
                    }
                  </div>
                  <p style="margin:0;font-size:${fontSizePx - 1}px;line-height:1.6;color:#44403C;">${esc(t.body)}</p>
                </div>
              `;
            })
            .join('')}
        </div>
      `;
    }

    if (part.type === 'headings') {
      return `
        <h2 class="cefr-r-passage-title">${esc(part.passageTitle)}</h2>
        <div class="list-stack" style="gap:16px;">
          ${part.paragraphs
            .map((p) => {
              const isFocus = focusedReviewQ === p.q;
              return `
                <div class="cefr-r-para-block ${isFocus ? 'is-evidence-focus' : ''}" data-r-ev="${p.q}">
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px;">
                    <span class="cefr-r-para-badge" style="margin:0;">Paragraph ${p.q}</span>
                    <span class="cefr-r-ev-pill">📍 To‘g‘ri sarlavha: ${p.answer}</span>
                  </div>
                  <p class="cefr-r-passage-text" style="font-size:${fontSizePx}px;margin:0;">${esc(p.text)}</p>
                </div>
              `;
            })
            .join('')}
        </div>
      `;
    }

    const qNums = getPartQuestionNums(part);
    return `
      <h2 class="cefr-r-passage-title">${esc(part.passageTitle)}</h2>
      <div class="list-stack" style="gap:14px;">
        ${part.passageParagraphs
          .map(
            (para) =>
              `<p class="cefr-r-passage-text" style="font-size:${fontSizePx}px;margin:0;">${highlightEvidenceInText(
                para,
                qNums
              )}</p>`
          )
          .join('')}
      </div>
    `;
  }

  function renderReviewRightQuestions(part) {
    const esc = App.utils.escapeHtml;

    const evBtn = (q) =>
      `<button type="button" class="cefr-r-find-ev-btn ${focusedReviewQ === q ? 'active' : ''}" data-r-focus-q="${q}">📍 Matnda ko‘rsatish</button>`;

    if (part.type === 'cloze') {
      return `
        <div class="list-stack" style="gap:12px;">
          ${part.questions
            .map((item) => {
              const g = reviewGradedMap[item.q] || { ok: false, pickedText: 'Yozilmagan', correctText: item.accepted[0] };
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === item.q ? 'is-rev-focused' : ''}" data-r-qcard="${item.q}">
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;flex-wrap:wrap;">
                    <div style="display:flex;align-items:center;gap:8px;">
                      <span class="cefr-l-qnum" style="background:${g.ok ? '#174D3A' : '#DC2626'};">${item.q}</span>
                      <span style="font-size:13px;color:#1F2937;">${esc(item.before)} <strong>___</strong> ${esc(item.after)}</span>
                    </div>
                    ${evBtn(item.q)}
                  </div>
                  <div style="display:flex;gap:8px;flex-wrap:wrap;font-size:12.5px;">
                    <span class="cefr-r-ans-tag ${g.ok ? 'is-ok' : 'is-bad'}">
                      ${g.ok ? '✓' : '✕'} Sizning javob: <strong>${esc(g.pickedText)}</strong>
                    </span>
                    <span class="cefr-r-ans-tag is-ok">
                      ✓ Matndan olingan so‘z: <strong>${esc(item.accepted[0])}</strong>
                    </span>
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>
      `;
    }

    if (part.type === 'info_matching') {
      return `
        <div class="list-stack" style="gap:12px;">
          ${part.questions
            .map((item) => {
              const g = reviewGradedMap[item.q] || { ok: false, pickedText: 'Tanlanmagan', correctText: item.answer };
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === item.q ? 'is-rev-focused' : ''}" data-r-qcard="${item.q}">
                  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:10px;">
                    <div style="display:flex;align-items:flex-start;gap:10px;">
                      <span class="cefr-l-qnum" style="background:${g.ok ? '#174D3A' : '#DC2626'};">${item.q}</span>
                      <div style="font-size:13.5px;line-height:1.5;color:#111827;font-weight:600;">${esc(item.prompt)}</div>
                    </div>
                  </div>
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
                    <div style="display:flex;gap:8px;flex-wrap:wrap;font-size:12px;">
                      <span class="cefr-r-ans-tag ${g.ok ? 'is-ok' : 'is-bad'}">${g.ok ? '✓' : '✕'} Siz: <strong>${esc(g.pickedText)}</strong></span>
                      <span class="cefr-r-ans-tag is-ok">✓ To‘g‘ri: <strong>${esc(item.answer)}</strong></span>
                    </div>
                    ${evBtn(item.q)}
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>
      `;
    }

    if (part.type === 'headings') {
      return `
        <div class="cefr-r-headings-box" style="margin-bottom:14px;">
          <div class="cefr-eyebrow" style="margin-bottom:8px;">LIST OF HEADINGS (A – H)</div>
          <div class="list-stack" style="gap:6px;">
            ${part.headings
              .map(
                (h) => `
              <div class="cefr-l-match-opt">
                <span class="cefr-l-opt-letter">${h.letter}</span>
                <span>${esc(h.text)}</span>
              </div>
            `
              )
              .join('')}
          </div>
        </div>

        <div class="list-stack" style="gap:10px;">
          ${part.paragraphs
            .map((p) => {
              const g = reviewGradedMap[p.q] || { ok: false, pickedText: 'Tanlanmagan', correctText: p.answer };
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === p.q ? 'is-rev-focused' : ''}" data-r-qcard="${p.q}">
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
                    <div style="display:flex;align-items:center;gap:8px;">
                      <span class="cefr-l-qnum" style="background:${g.ok ? '#174D3A' : '#DC2626'};">${p.q}</span>
                      <strong style="font-size:13.5px;">Paragraph ${p.q}</strong>
                      <span class="cefr-r-ans-tag ${g.ok ? 'is-ok' : 'is-bad'}">${g.ok ? '✓' : '✕'} Siz: <strong>${esc(g.pickedText)}</strong></span>
                      <span class="cefr-r-ans-tag is-ok">✓ To‘g‘ri: <strong>${esc(p.answer)}</strong></span>
                    </div>
                    ${evBtn(p.q)}
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>
      `;
    }

    if (part.type === 'long_mixed') {
      return `
        <div class="cefr-l-extract-banner" style="margin-top:0;margin-bottom:12px;">Questions 21–24 • Multiple Choice (A–D)</div>
        <div class="list-stack" style="gap:12px;margin-bottom:20px;">
          ${part.mcqQuestions
            .map((item) => {
              const g = reviewGradedMap[item.q] || { ok: false };
              const userIdx = answers[item.q];
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === item.q ? 'is-rev-focused' : ''}" data-r-qcard="${item.q}">
                  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:8px;margin-bottom:10px;">
                    <div class="cefr-l-qhead" style="margin-bottom:0;">
                      <span class="cefr-l-qnum" style="background:${g.ok ? '#174D3A' : '#DC2626'};">${item.q}</span>
                      <strong>${esc(item.prompt)}</strong>
                    </div>
                    ${evBtn(item.q)}
                  </div>
                  <div class="list-stack" style="gap:7px;">
                    ${item.options
                      .map((opt, idx) => {
                        const isCorr = idx === item.answer;
                        const isWrongPick = userIdx === idx && !isCorr;
                        return `
                          <div class="cefr-l-opt-btn ${isCorr ? 'is-review-correct' : isWrongPick ? 'is-review-wrong' : ''}" style="cursor:default;">
                            <span class="cefr-l-opt-letter">${String.fromCharCode(65 + idx)}</span>
                            <span style="flex:1;">${esc(opt)}</span>
                            ${isCorr ? '<span style="font-size:11px;font-weight:800;color:#174D3A;">✓ To‘g‘ri</span>' : ''}
                            ${isWrongPick ? '<span style="font-size:11px;font-weight:800;color:#DC2626;">✕ Siz</span>' : ''}
                          </div>
                        `;
                      })
                      .join('')}
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>

        <div class="cefr-l-extract-banner" style="margin-bottom:12px;">Questions 25–29 • True / False / No Information</div>
        <div class="list-stack" style="gap:12px;">
          ${part.tfniQuestions
            .map((item) => {
              const g = reviewGradedMap[item.q] || { ok: false };
              const userVal = String(answers[item.q] || '').toUpperCase();
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === item.q ? 'is-rev-focused' : ''}" data-r-qcard="${item.q}">
                  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:8px;margin-bottom:10px;">
                    <div class="cefr-l-qhead" style="margin-bottom:0;">
                      <span class="cefr-l-qnum" style="background:${g.ok ? '#174D3A' : '#DC2626'};">${item.q}</span>
                      <strong>${esc(item.prompt)}</strong>
                    </div>
                    ${evBtn(item.q)}
                  </div>
                  <div class="cefr-r-tfni-row">
                    ${['TRUE', 'FALSE', 'NO INFORMATION']
                      .map((val) => {
                        const isCorr = val === item.answer;
                        const isWrongPick = userVal === val && !isCorr;
                        return `
                          <div class="cefr-r-tfni-btn ${isCorr ? 'is-review-correct' : isWrongPick ? 'is-review-wrong' : ''}" style="text-align:center;cursor:default;">
                            ${isCorr ? '✓ ' : isWrongPick ? '✕ ' : ''}${val}
                          </div>
                        `;
                      })
                      .join('')}
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>
      `;
    }

    if (part.type === 'academic_mixed') {
      return `
        <div class="cefr-l-extract-banner" style="margin-top:0;margin-bottom:12px;">Questions 30–33 • Summary Completion</div>
        <div class="list-stack" style="gap:10px;margin-bottom:20px;">
          ${part.summaryRows
            .map((row) => {
              const g = reviewGradedMap[row.q] || { ok: false, pickedText: 'Yozilmagan', correctText: row.accepted[0] };
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === row.q ? 'is-rev-focused' : ''}" data-r-qcard="${row.q}">
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;flex-wrap:wrap;">
                    <div style="display:flex;align-items:center;gap:8px;">
                      <span class="cefr-l-qnum" style="background:${g.ok ? '#174D3A' : '#DC2626'};">${row.q}</span>
                      <span style="font-size:13px;color:#1F2937;">${esc(row.before)} <strong>___</strong> ${esc(row.after)}</span>
                    </div>
                    ${evBtn(row.q)}
                  </div>
                  <div style="display:flex;gap:8px;flex-wrap:wrap;font-size:12px;">
                    <span class="cefr-r-ans-tag ${g.ok ? 'is-ok' : 'is-bad'}">${g.ok ? '✓' : '✕'} Siz: <strong>${esc(g.pickedText)}</strong></span>
                    <span class="cefr-r-ans-tag is-ok">✓ To‘g‘ri: <strong>${esc(row.accepted[0])}</strong></span>
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>

        <div class="cefr-l-extract-banner" style="margin-bottom:12px;">Questions 34–35 • Academic Inference (A–D)</div>
        <div class="list-stack" style="gap:12px;">
          ${part.mcqQuestions
            .map((item) => {
              const g = reviewGradedMap[item.q] || { ok: false };
              const userIdx = answers[item.q];
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === item.q ? 'is-rev-focused' : ''}" data-r-qcard="${item.q}">
                  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:8px;margin-bottom:10px;">
                    <div class="cefr-l-qhead" style="margin-bottom:0;">
                      <span class="cefr-l-qnum" style="background:${g.ok ? '#174D3A' : '#DC2626'};">${item.q}</span>
                      <strong>${esc(item.prompt)}</strong>
                    </div>
                    ${evBtn(item.q)}
                  </div>
                  <div class="list-stack" style="gap:7px;">
                    ${item.options
                      .map((opt, idx) => {
                        const isCorr = idx === item.answer;
                        const isWrongPick = userIdx === idx && !isCorr;
                        return `
                          <div class="cefr-l-opt-btn ${isCorr ? 'is-review-correct' : isWrongPick ? 'is-review-wrong' : ''}" style="cursor:default;">
                            <span class="cefr-l-opt-letter">${String.fromCharCode(65 + idx)}</span>
                            <span style="flex:1;">${esc(opt)}</span>
                            ${isCorr ? '<span style="font-size:11px;font-weight:800;color:#174D3A;">✓ To‘g‘ri</span>' : ''}
                            ${isWrongPick ? '<span style="font-size:11px;font-weight:800;color:#DC2626;">✕ Siz</span>' : ''}
                          </div>
                        `;
                      })
                      .join('')}
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>
      `;
    }

    return '';
  }

  function scrollToFocusedEvidence() {
    if (!mountContainer || !activeTest) return;
    const part = activeTest.parts[viewPartIdx];
    let targetEl = mountContainer.querySelector(`[data-r-ev="${focusedReviewQ}"]`);
    if (!targetEl && part && part.type === 'info_matching') {
      const qObj = part.questions.find((q) => q.q === focusedReviewQ);
      if (qObj) targetEl = mountContainer.querySelector(`[data-r-ev-letter="${qObj.answer}"]`);
    }
    if (targetEl) {
      targetEl.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
  }

  function renderReviewStage() {
    if (!mountContainer || !activeTest || !activeReviewAttempt) return;
    const esc = App.utils.escapeHtml;
    const part = activeTest.parts[viewPartIdx];
    const totalOk = Object.values(reviewGradedMap).filter((g) => g.ok).length;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-reading-shell">
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="cefr-rev-back-btn" title="Natijalarimga qaytish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#174D3A;text-transform:uppercase;">
                READING TAHLIL • PART ${part.num} / 5
              </div>
              <div style="font-size:15px;font-weight:800;color:#111827;">${esc(activeReviewAttempt.examTitle)}</div>
            </div>
          </div>

          <div class="cefr-l-part-tabs">
            ${activeTest.parts
              .map((p, idx) => {
                const qNums = getPartQuestionNums(p);
                const okInPart = qNums.filter((q) => reviewGradedMap[q] && reviewGradedMap[q].ok).length;
                return `
                  <button
                    type="button"
                    class="cefr-l-part-tab ${viewPartIdx === idx ? 'active' : ''}"
                    data-rev-part-tab="${idx}"
                  >
                    <span>Part ${p.num}</span>
                    <small>${okInPart}/${qNums.length}</small>
                  </button>
                `;
              })
              .join('')}
          </div>

          <div style="display:flex;align-items:center;gap:10px;">
            <span class="cefr-w-word-pill is-ok" style="font-size:13px;padding:7px 14px;">
              <strong>${esc(activeReviewAttempt.overallLabel)}</strong> • ${totalOk}/35 ✓
            </span>
          </div>
        </header>

        <div class="cefr-r-split">
          <article class="cefr-r-pane cefr-r-passage-pane">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid #EAE4D7;">
              <span class="cefr-w-part-pill">📍 Part ${part.num} • Matndagi dalillar</span>
              <div style="display:flex;align-items:center;gap:6px;">
                <button type="button" class="cefr-r-font-btn" id="cefr-rev-font-dec">A-</button>
                <button type="button" class="cefr-r-font-btn" id="cefr-rev-font-inc">A+</button>
              </div>
            </div>
            ${renderReviewLeftPassage(part)}
          </article>

          <aside class="cefr-r-pane cefr-r-questions-pane">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid #EAE4D7;">
              <div>
                <strong style="font-size:15px;color:#111827;display:block;">${esc(part.title)} — Javoblar tahlili</strong>
                <span style="font-size:12px;color:#57534E;">Savoldagi «📍 Matnda ko‘rsatish» tugmasini bosing — dalil matnda ajratib ko‘rsatiladi</span>
              </div>
            </div>
            ${renderReviewRightQuestions(part)}
          </aside>
        </div>

        <footer class="cefr-l-bottom-nav">
          <div class="cefr-l-qdots">
            ${Array.from({ length: 35 }, (_, i) => i + 1)
              .map((qNum) => {
                const pIdx = activeTest.parts.findIndex((p) => getPartQuestionNums(p).includes(qNum));
                const ok = reviewGradedMap[qNum] && reviewGradedMap[qNum].ok;
                return `
                  <button
                    type="button"
                    class="cefr-l-qdot ${ok ? 'is-rev-dot-ok' : 'is-rev-dot-bad'} ${focusedReviewQ === qNum ? 'is-rev-dot-active' : ''}"
                    data-rev-qdot="${qNum}"
                    data-rev-qpart="${pIdx}"
                  >${qNum}</button>
                `;
              })
              .join('')}
          </div>
        </footer>
      </section>
    `;

    document.getElementById('cefr-rev-back-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('cefr-rev-font-dec')?.addEventListener('click', () => {
      fontSizePx = Math.max(13, fontSizePx - 1.5);
      renderReviewStage();
    });
    document.getElementById('cefr-rev-font-inc')?.addEventListener('click', () => {
      fontSizePx = Math.min(21, fontSizePx + 1.5);
      renderReviewStage();
    });

    mountContainer.querySelectorAll('[data-rev-part-tab]').forEach((btn) => {
      btn.addEventListener('click', () => {
        viewPartIdx = Number(btn.dataset.revPartTab);
        const firstQ = getPartQuestionNums(activeTest.parts[viewPartIdx])[0] || 1;
        focusedReviewQ = firstQ;
        renderReviewStage();
        setTimeout(scrollToFocusedEvidence, 40);
      });
    });

    mountContainer.querySelectorAll('[data-r-focus-q]').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        focusedReviewQ = Number(btn.dataset.rFocusQ);
        renderReviewStage();
        setTimeout(scrollToFocusedEvidence, 40);
      });
    });

    mountContainer.querySelectorAll('[data-r-qcard]').forEach((card) => {
      card.addEventListener('click', () => {
        const q = Number(card.dataset.rQcard);
        if (q && q !== focusedReviewQ) {
          focusedReviewQ = q;
          renderReviewStage();
          setTimeout(scrollToFocusedEvidence, 40);
        } else {
          scrollToFocusedEvidence();
        }
      });
    });

    mountContainer.querySelectorAll('[data-rev-qdot]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const q = Number(btn.dataset.revQdot);
        const pIdx = Number(btn.dataset.revQpart);
        viewPartIdx = pIdx;
        focusedReviewQ = q;
        renderReviewStage();
        setTimeout(scrollToFocusedEvidence, 40);
      });
    });
  }

  function openReview(container, attempt, onExit = null) {
    cleanupAll();
    document.body.style.overflow = 'hidden';
    mountContainer = container;
    onExitCallback = onExit;
    activeReviewAttempt = attempt;
    activeTest = CEFR_READING_TESTS[0];
    answers = (attempt && attempt.rawAnswers) ? { ...attempt.rawAnswers } : {};

    // Agar eski urinishda rawAnswers saqlanmagan bo'lsa, attempt.review dan tiklaymiz
    const { detailedReview } = gradeTest();
    reviewGradedMap = {};
    if (Array.isArray(attempt && attempt.review) && attempt.review.length) {
      attempt.review.forEach((rv, i) => {
        const q = rv.q || i + 1;
        reviewGradedMap[q] = {
          ok: Boolean(rv.ok),
          pickedText: rv.pickedText || rv.picked || '—',
          correctText: rv.correctText || rv.correct || '—'
        };
      });
    } else {
      detailedReview.forEach((rv) => {
        reviewGradedMap[rv.q] = rv;
      });
    }

    viewPartIdx = 0;
    focusedReviewQ = 1;
    renderReviewStage();
    setTimeout(scrollToFocusedEvidence, 60);
  }

  App.cefrReading = { launch, openReview, cleanupAll };
})(window.EduSphere = window.EduSphere || {});
