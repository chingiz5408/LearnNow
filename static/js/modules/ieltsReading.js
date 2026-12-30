/* ============================================================================
   EDUSPHERE — RASMIY COMPUTER-DELIVERED IELTS ACADEMIC READING SIMULYATORI
   Rasmiy IELTS Academic Reading standarti (3 ta Passage, 40 ta savol, 60 daq):
   • Passage 1 (Q1–13):  TRUE / FALSE / NOT GIVEN (7) + Note Completion (6)
   • Passage 2 (Q14–26): Matching Headings i–viii (6) + MCQ A–D (4) + Summary (3)
   • Passage 3 (Q27–40): YES / NO / NOT GIVEN (6) + C1 MCQ A–D (4) + Summary (4)
   • To'liq oyna (full-viewport), mustaqil aylanuvchi 2 ustunli split-screen,
     A-/A+ shrift, 60:00 doiraviy taymer (#174D3A -> oxirgi 5 daq sariq),
     Band 3.5 – 9.0 konvertatsiyasi va Natijalarimdan ochiladigan dalilli tahlil.
   ============================================================================ */

(function (App) {
  'use strict';

  const IELTS_READING_TESTS = [
    {
      id: 'ielts-r-1',
      shortTitle: 'IELTS Reading • Test 1',
      title: 'IELTS Academic Reading — Test 1 (40 savol)',
      passages: [
        /* ---------------- PASSAGE 1: Q1-13 (7 TFNG + 6 GAP FILL) ---------------- */
        {
          num: 1,
          title: 'Passage 1 — The Rise of Vertical Farming in Mega-Cities',
          instruction:
            'Read Passage 1 carefully. Answer questions 1–7 (TRUE / FALSE / NOT GIVEN) and complete notes 8–13 using ONE WORD ONLY from the passage.',
          type: 'p1_tfng_gap',
          passageTitle: 'The Rise of Vertical Farming in Mega-Cities',
          paragraphs: [
            'As the global urban population climbs toward seven billion by mid-century, feeding dense mega-cities without destroying remaining forests has become one of agriculture’s greatest puzzles. Traditional open-field farming depends heavily on predictable rainfall, vast stretches of fertile land, and long refrigerated supply chains that waste nearly a third of fresh produce before it ever reaches supermarket shelves.',
            'Vertical farming offers a radically different blueprint. Inside converted warehouses or purpose-built glass towers, crops are grown in stacked layers reaching ten or more stories high. Rather than relying on soil, most indoor facilities use hydroponics—a method in which plant roots rest in nutrient-rich water—or aeroponics, where roots hang in the air and receive a fine mist of minerals. Because water is continuously filtered and recirculated, vertical farms consume up to ninety-five percent less water than conventional fields.',
            'Equally transformative is the use of tunable LED lights. By adjusting red and blue wavelengths to match each plant’s exact photosynthetic needs, engineers can accelerate harvest cycles dramatically; lettuce that takes sixty days outdoors can be harvested in just three weeks indoors. Sealed climate rooms also eliminate the need for chemical pesticides, since insects and fungal spores cannot enter the facility.',
            'Despite these achievements, vertical farming is not yet a universal solution. Electricity bills for artificial lighting and climate control remain steep, making staple grain crops like wheat, rice, and maize economically unviable indoors. Consequently, commercial operators currently focus on high-margin leafy greens, culinary herbs, and strawberries sold within kilometers of where they are grown. Even critics, however, acknowledge that as renewable solar and wind energy grow cheaper, indoor farms will play an increasingly vital role in urban food security.'
          ],
          tfngMode: 'TFNG',
          tfngQuestions: [
            { q: 1, prompt: 'Nearly one-third of fresh produce is lost during traditional long-distance transport before reaching shops.', answer: 'TRUE' },
            { q: 2, prompt: 'Vertical farms require large areas of rich natural soil inside multi-story buildings.', answer: 'FALSE' },
            { q: 3, prompt: 'Hydroponic systems were first invented by Japanese engineers in the 1980s.', answer: 'NOT GIVEN' },
            { q: 4, prompt: 'Indoor vertical farms can reduce water usage by as much as 95 percent compared to open fields.', answer: 'TRUE' },
            { q: 5, prompt: 'Indoor lettuce takes longer to grow under LED lights than it does in outdoor fields.', answer: 'FALSE' },
            { q: 6, prompt: 'Sealed indoor farms still rely heavily on chemical pesticides to stop insects.', answer: 'FALSE' },
            { q: 7, prompt: 'Staple crops such as wheat and rice are currently too costly to grow profitably inside vertical farms.', answer: 'TRUE' }
          ],
          gapQuestions: [
            { q: 8, before: 'In aeroponics, hanging plant roots are sprayed with a fine', after: 'of minerals.', accepted: ['mist'] },
            { q: 9, before: 'Engineers tune red and blue', after: 'of LED light to speed up growth.', accepted: ['wavelengths'] },
            { q: 10, before: 'Indoors, fresh', after: 'can be harvested in only three weeks.', accepted: ['lettuce'] },
            { q: 11, before: 'High', after: 'costs for lighting remain the main financial barrier.', accepted: ['electricity'] },
            { q: 12, before: 'Commercial farms focus on herbs, leafy greens, and', after: '.', accepted: ['strawberries'] },
            { q: 13, before: 'Cheaper solar and', after: 'power will help expand indoor farming.', accepted: ['wind'] }
          ]
        },

        /* ---------------- PASSAGE 2: Q14-26 (6 HEADINGS + 4 MCQ + 3 SUMMARY) ---------------- */
        {
          num: 2,
          title: 'Passage 2 — How Ancient Polynesians Navigated the Pacific',
          instruction:
            'Read Passage 2 (Paragraphs A–F). Match headings (i–viii) to paragraphs 14–19, answer questions 20–23 (A–D), and complete summary 24–26 (ONE WORD ONLY).',
          type: 'p2_headings_mcq_gap',
          passageTitle: 'How Ancient Polynesians Navigated the Pacific',
          headings: [
            { code: 'i', text: 'Reading ocean swells through the hull of a canoe' },
            { code: 'ii', text: 'Why European explorers doubted Polynesian origins' },
            { code: 'iii', text: 'A modern voyage that proved ancient skills worked' },
            { code: 'iv', text: 'Using the rising and setting points of stars as a compass' },
            { code: 'v', text: 'The hidden role of iron magnets in early canoes' },
            { code: 'vi', text: 'Spotting distant islands via clouds and seabirds' },
            { code: 'vii', text: 'An extraordinary achievement across the largest ocean' },
            { code: 'viii', text: 'Why Pacific islands were abandoned in the 1400s' }
          ],
          letteredParagraphs: [
            {
              q: 14,
              letter: 'A',
              answer: 'vii',
              text: 'More than a thousand years before European ships dared cross the Atlantic with magnetic compasses, Polynesian wayfinders systematically explored and settled a vast oceanic triangle stretching from Hawaii to New Zealand and Easter Island. Covering over sixteen million square kilometers of open Pacific water in double-hulled wooden canoes, they achieved one of humanity’s greatest navigational feats without a single metal instrument or paper chart.'
            },
            {
              q: 15,
              letter: 'B',
              answer: 'iv',
              text: 'At night, master navigators relied on an intricate mental star compass memorized during decades of apprenticeship. Because stars near the equator rise and set at predictable points along the horizon, a trained wayfinder could steer accurately by following a sequence of rising stars—switching smoothly to the next star on the same path as the first climbed too high into the sky.'
            },
            {
              q: 16,
              letter: 'C',
              answer: 'i',
              text: 'When thick clouds hid the night sky, navigators turned to the ocean itself. Distant storms generate long, steady swells that travel thousands of kilometers in consistent directions. By sitting quietly inside the canoe and feeling how multiple swell patterns rocked the timber hull beneath them, wayfinders could maintain their heading even in complete darkness.'
            },
            {
              q: 17,
              letter: 'D',
              answer: 'vi',
              text: 'Finding a tiny low-lying island from fifty kilometers away required sharp observation of nature. Land-nesting seabirds such as terns fly out to fish at dawn and return directly to shore at dusk. Similarly, stationary green-tinted clouds often hovered above coral lagoons, reflecting turquoise water upward onto their undersides long before the island itself appeared on the horizon.'
            },
            {
              q: 18,
              letter: 'E',
              answer: 'ii',
              text: 'During the twentieth century, several Western historians skeptically claimed that Polynesians had merely drifted accidentally on ocean currents rather than planning deliberate voyages. These critics argued that without written mathematics or sextants, purposeful two-way travel across thousands of miles of open sea was impossible.'
            },
            {
              q: 19,
              letter: 'F',
              answer: 'iii',
              text: 'In 1976, the Polynesian Voyaging Society settled the debate decisively. Guided by Micronesian master navigator Mau Piailug, the traditional double-hulled canoe Hokulea sailed over four thousand kilometers from Hawaii to Tahiti using zero modern instruments. The triumph sparked a proud cultural revival of non-instrument wayfinding across the Pacific that thrives to this day.'
            }
          ],
          mcqQuestions: [
            {
              q: 20,
              prompt: 'How did Polynesian navigators continue steering when their guiding star rose too high?',
              options: [
                'They waited until dawn to resume sailing',
                'They switched to the next star rising at the same horizon point',
                'They dropped a weighted rope to measure depth',
                'They consulted carved wooden maps'
              ],
              answer: 1
            },
            {
              q: 21,
              prompt: 'What created the steady ocean swells that wayfinders felt through their canoes?',
              options: [
                'Undersea volcanic eruptions',
                'Migrations of large whales',
                'Distant storms across the ocean',
                'Daily changes in moon gravity'
              ],
              answer: 2
            },
            {
              q: 22,
              prompt: 'Why did some clouds look slightly green to experienced navigators?',
              options: [
                'Because turquoise lagoon water reflected upward onto them',
                'Because volcanic ash tinted the air',
                'Because dense rainforests released green pollen',
                'Because sea algae drifted into the sky'
              ],
              answer: 0
            },
            {
              q: 23,
              prompt: 'What did the 1976 voyage of the Hokulea prove?',
              options: [
                'That Polynesian settlement happened purely by accident',
                'That modern compasses were secretly used in ancient times',
                'That canoes could not survive open-ocean winds',
                'That intentional long-distance navigation without instruments was genuinely possible'
              ],
              answer: 3
            }
          ],
          gapQuestions: [
            { q: 24, before: 'Polynesians sailed across the Pacific in double-hulled wooden', after: '.', accepted: ['canoes'] },
            { q: 25, before: 'Seabirds like', after: 'flew out at dawn and returned to land at dusk.', accepted: ['terns'] },
            { q: 26, before: 'In 1976, navigator Mau Piailug guided Hokulea from Hawaii to', after: '.', accepted: ['tahiti'] }
          ]
        },

        /* ---------------- PASSAGE 3: Q27-40 (6 YNNG + 4 C1 MCQ + 4 SUMMARY) ---------------- */
        {
          num: 3,
          title: 'Passage 3 — Decision Fatigue in the Digital Age',
          instruction:
            'Read Passage 3 carefully. Answer questions 27–32 (YES / NO / NOT GIVEN), questions 33–36 (A–D), and complete summary 37–40 (ONE WORD ONLY).',
          type: 'p3_ynng_mcq_gap',
          passageTitle: 'The Psychology of Decision Fatigue in the Digital Age',
          paragraphs: [
            'Every morning before many office workers even finish breakfast, they have already made dozens of micro-decisions: which notifications to open, which news headlines to ignore, what playlist to stream, and how to reply to overnight messages. Behavioral psychologists warn that while individual choices feel trivial, our cognitive stamina behaves like a finite muscle that steadily weakens with continuous use—a phenomenon known as decision fatigue.',
            'Classic studies illustrate how dramatically mental depletion alters human judgment. In one widely cited investigation of parole hearings, researchers observed that judges granted favorable rulings far more frequently early in the morning and immediately after lunch breaks, whereas late-afternoon cases overwhelmingly ended in default denials. When mental energy runs low, the brain instinctively favors the safest, lowest-effort option—often procrastination or avoiding any change at all.',
            'Modern digital platforms inadvertently amplify this exhaustion through what sociologists call the "paradox of choice." Streaming services display thousands of films, online stores offer forty variations of an identical kettle, and work chats demand rapid replies across ten channels simultaneously. Far from liberating consumers, endless options frequently trigger anxiety and post-purchase regret, because people obsess over the alternatives they rejected.',
            'Fortunately, high-performing professionals have developed practical shields against cognitive overload. By automating routine choices—such as preparing weekly meal plans, setting fixed morning routines, or batching emails into two scheduled windows—individuals preserve precious willpower for creative strategy and complex problem-solving. In an era obsessed with maximizing options, true productivity increasingly belongs to those who deliberately design simpler daily boundaries.'
          ],
          tfngMode: 'YNNG',
          tfngQuestions: [
            { q: 27, prompt: 'The writer believes that small morning digital choices do not consume any real mental energy.', answer: 'NO' },
            { q: 28, prompt: 'In the parole study, judges were more likely to approve requests right after meal breaks than late in the afternoon.', answer: 'YES' },
            { q: 29, prompt: 'When people suffer from decision fatigue, they tend to take bold, high-risk actions.', answer: 'NO' },
            { q: 30, prompt: 'Older adults experience less decision fatigue on smartphones than teenagers do.', answer: 'NOT GIVEN' },
            { q: 31, prompt: 'Having thousands of online options can actually increase consumer anxiety and regret.', answer: 'YES' },
            { q: 32, prompt: 'According to the author, intentionally limiting routine choices helps protect willpower for complex work.', answer: 'YES' }
          ],
          mcqQuestions: [
            {
              q: 33,
              prompt: 'Why does the author compare cognitive stamina to a muscle in the first paragraph?',
              options: [
                'To show that it can be measured with hospital equipment',
                'To emphasize that it becomes tired after repeated use',
                'To argue that physical exercise cures all stress',
                'To suggest that only athletes avoid fatigue'
              ],
              answer: 1
            },
            {
              q: 34,
              prompt: 'What is the main point of the "paradox of choice" in paragraph three?',
              options: [
                'More choices always make shoppers happier',
                'Online stores should stop selling kitchen appliances',
                'Too many options can overwhelm people and reduce satisfaction',
                'Streaming platforms have fewer movies than cinemas'
              ],
              answer: 2
            },
            {
              q: 35,
              prompt: 'Which habit is mentioned as a practical way to reduce decision fatigue?',
              options: [
                'Checking work emails every five minutes',
                'Deleting all digital calendars permanently',
                'Working late into the night without breaks',
                'Grouping email replies into two fixed time slots'
              ],
              answer: 3
            },
            {
              q: 36,
              prompt: 'What is the writer’s overall conclusion in the final sentence?',
              options: [
                'Simplifying daily boundaries boosts genuine productivity',
                'Technology should be banned from modern offices',
                'Consumers must compare every product before buying',
                'Decision fatigue cannot be managed by individuals'
              ],
              answer: 0
            }
          ],
          gapQuestions: [
            { q: 37, before: 'Exhausted brains often choose', after: 'or stick to the status quo.', accepted: ['procrastination'] },
            { q: 38, before: 'Endlessly comparing rejected alternatives leads to post-purchase', after: '.', accepted: ['regret'] },
            { q: 39, before: 'Automating routine habits preserves valuable', after: 'for creative tasks.', accepted: ['willpower'] },
            { q: 40, before: 'Productive people intentionally create simpler daily', after: '.', accepted: ['boundaries'] }
          ]
        }
      ]
    }
  ];

  /* Dalil jumlalari (ustma-ust tushmaydigan aniq matn bo'laklari) */
  const EVIDENCE_PHRASES = {
    1: 'waste nearly a third of fresh produce before it ever reaches supermarket shelves',
    2: 'Rather than relying on soil, most indoor facilities use hydroponics',
    3: 'method in which plant roots rest in nutrient-rich water',
    4: 'vertical farms consume up to ninety-five percent less water than conventional fields',
    5: 'lettuce that takes sixty days outdoors can be harvested in just three weeks indoors',
    6: 'Sealed climate rooms also eliminate the need for chemical pesticides',
    7: 'making staple grain crops like wheat, rice, and maize economically unviable indoors',
    8: 'receive a fine mist of minerals',
    9: 'adjusting red and blue wavelengths to match each plant’s exact photosynthetic needs',
    10: 'can accelerate harvest cycles dramatically; lettuce',
    11: 'Electricity bills for artificial lighting and climate control remain steep',
    12: 'high-margin leafy greens, culinary herbs, and strawberries',
    13: 'as renewable solar and wind energy grow cheaper',
    20: 'switching smoothly to the next star on the same path as the first climbed too high',
    21: 'Distant storms generate long, steady swells that travel thousands of kilometers',
    22: 'reflecting turquoise water upward onto their undersides',
    23: 'settled the debate decisively',
    24: 'in double-hulled wooden canoes',
    25: 'Land-nesting seabirds such as terns fly out to fish at dawn',
    26: 'sailed over four thousand kilometers from Hawaii to Tahiti',
    27: 'while individual choices feel trivial, our cognitive stamina behaves like a finite muscle',
    28: 'granted favorable rulings far more frequently early in the morning and immediately after lunch breaks',
    29: 'the brain instinctively favors the safest, lowest-effort option',
    30: 'work chats demand rapid replies across ten channels simultaneously',
    31: 'endless options frequently trigger anxiety and post-purchase regret',
    32: 'individuals preserve precious willpower for creative strategy and complex problem-solving',
    33: 'steadily weakens with continuous use—a phenomenon known as decision fatigue',
    34: 'what sociologists call the "paradox of choice."',
    35: 'batching emails into two scheduled windows',
    36: 'true productivity increasingly belongs to those who deliberately design simpler daily boundaries',
    37: 'often procrastination or avoiding any change at all',
    38: 'because people obsess over the alternatives they rejected',
    39: 'setting fixed morning routines',
    40: 'In an era obsessed with maximizing options'
  };

  const TOTAL_SECONDS = 60 * 60; // 60 daqiqa
  const WARN_SECONDS = 5 * 60;

  let mountContainer = null;
  let onExitCallback = null;
  let onCompleteCallback = null;
  let activeTest = null;
  let viewIdx = 0; // 0..2
  let fontSizePx = 15.5;
  let remainingSec = TOTAL_SECONDS;
  let timerId = null;
  let answers = {};

  // Review holati
  let focusedReviewQ = 1;
  let activeReviewAttempt = null;
  let reviewGradedMap = {};

  function rawToIeltsReadingBand(correct) {
    if (correct >= 39) return 9.0;
    if (correct >= 37) return 8.5;
    if (correct >= 35) return 8.0;
    if (correct >= 33) return 7.5;
    if (correct >= 30) return 7.0;
    if (correct >= 27) return 6.5;
    if (correct >= 23) return 6.0;
    if (correct >= 19) return 5.5;
    if (correct >= 15) return 5.0;
    if (correct >= 13) return 4.5;
    if (correct >= 10) return 4.0;
    return 3.5;
  }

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
    if (timerId) { clearInterval(timerId); timerId = null; }
  }

  function cleanupAll() {
    stopTimer();
    document.body.style.overflow = '';
  }

  function getPassageQuestionNums(p) {
    if (p.type === 'p1_tfng_gap') {
      return [...p.tfngQuestions.map((q) => q.q), ...p.gapQuestions.map((q) => q.q)];
    }
    if (p.type === 'p2_headings_mcq_gap') {
      return [
        ...p.letteredParagraphs.map((lp) => lp.q),
        ...p.mcqQuestions.map((q) => q.q),
        ...p.gapQuestions.map((q) => q.q)
      ];
    }
    if (p.type === 'p3_ynng_mcq_gap') {
      return [
        ...p.tfngQuestions.map((q) => q.q),
        ...p.mcqQuestions.map((q) => q.q),
        ...p.gapQuestions.map((q) => q.q)
      ];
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
    const timeEl = document.getElementById('ielts-r-timer-text');
    const ringEl = document.getElementById('ielts-r-timer-ring');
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
    activeTest.passages.forEach((p, idx) => {
      const qNums = getPassageQuestionNums(p);
      const done = qNums.filter(isAnswered).length;
      const el = document.querySelector(`[data-ir-part-cnt="${idx}"]`);
      if (el) el.textContent = `${done}/${qNums.length}`;
    });
    for (let q = 1; q <= 40; q++) {
      const dot = document.querySelector(`[data-ir-qdot="${q}"]`);
      if (dot) dot.classList.toggle('is-answered', isAnswered(q));
    }
    const totalDone = Array.from({ length: 40 }, (_, i) => i + 1).filter(isAnswered).length;
    const totalEl = document.getElementById('ielts-r-total-ans');
    if (totalEl) totalEl.textContent = `${totalDone} / 40 javob`;
  }

  function renderLeftPassage(p) {
    const esc = App.utils.escapeHtml;
    if (p.letteredParagraphs) {
      return `
        <h2 class="cefr-r-passage-title">${esc(p.passageTitle)}</h2>
        <div class="list-stack" style="gap:16px;">
          ${p.letteredParagraphs
            .map(
              (lp) => `
            <div class="cefr-r-para-block">
              <div class="cefr-r-para-badge">Paragraph ${lp.letter} (Question ${lp.q})</div>
              <p class="cefr-r-passage-text" style="font-size:${fontSizePx}px;margin:0;">${esc(lp.text)}</p>
            </div>
          `
            )
            .join('')}
        </div>
      `;
    }
    return `
      <h2 class="cefr-r-passage-title">${esc(p.passageTitle)}</h2>
      <div class="list-stack" style="gap:14px;">
        ${p.paragraphs
          .map((para) => `<p class="cefr-r-passage-text" style="font-size:${fontSizePx}px;margin:0;">${esc(para)}</p>`)
          .join('')}
      </div>
    `;
  }

  function renderRightQuestions(p) {
    const esc = App.utils.escapeHtml;
    const blocks = [];

    if (p.letteredParagraphs) {
      blocks.push(`
        <div class="cefr-l-extract-banner" style="margin-top:0;margin-bottom:10px;">Questions 14–19 • Matching Headings (i – viii)</div>
        <div class="cefr-r-headings-box" style="margin-bottom:12px;">
          <div class="list-stack" style="gap:6px;">
            ${p.headings
              .map(
                (h) => `
              <div class="cefr-l-match-opt">
                <span class="cefr-l-opt-letter">${h.code}</span>
                <span>${esc(h.text)}</span>
              </div>
            `
              )
              .join('')}
          </div>
        </div>
        <div class="list-stack" style="gap:8px;margin-bottom:18px;">
          ${p.letteredParagraphs
            .map(
              (lp) => `
            <div class="cefr-l-match-row">
              <div style="display:flex;align-items:center;gap:10px;">
                <span class="cefr-l-qnum">${lp.q}</span>
                <strong style="font-size:13.5px;">Paragraph ${lp.letter}</strong>
              </div>
              <select class="cefr-l-select" data-ir-select-q="${lp.q}">
                <option value="">Tanlang...</option>
                ${p.headings
                  .map((h) => `<option value="${h.code}" ${answers[lp.q] === h.code ? 'selected' : ''}>${h.code}</option>`)
                  .join('')}
              </select>
            </div>
          `
            )
            .join('')}
        </div>
      `);
    }

    if (p.tfngQuestions) {
      const opts = p.tfngMode === 'YNNG' ? ['YES', 'NO', 'NOT GIVEN'] : ['TRUE', 'FALSE', 'NOT GIVEN'];
      const rangeLbl = `${p.tfngQuestions[0].q}–${p.tfngQuestions[p.tfngQuestions.length - 1].q}`;
      blocks.push(`
        <div class="cefr-l-extract-banner" style="margin-top:0;margin-bottom:10px;">Questions ${rangeLbl} • ${opts.join(' / ')}</div>
        <div class="list-stack" style="gap:10px;margin-bottom:18px;">
          ${p.tfngQuestions
            .map(
              (item) => `
            <div class="cefr-r-qitem">
              <div class="cefr-l-qhead">
                <span class="cefr-l-qnum">${item.q}</span>
                <strong>${esc(item.prompt)}</strong>
              </div>
              <div class="cefr-r-tfni-row">
                ${opts
                  .map(
                    (val) => `
                  <button
                    type="button"
                    class="cefr-r-tfni-btn ${answers[item.q] === val ? 'selected' : ''}"
                    data-ir-tfng-q="${item.q}"
                    data-ir-tfng-val="${val}"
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
      `);
    }

    if (p.mcqQuestions) {
      const rangeLbl = `${p.mcqQuestions[0].q}–${p.mcqQuestions[p.mcqQuestions.length - 1].q}`;
      blocks.push(`
        <div class="cefr-l-extract-banner" style="margin-bottom:10px;">Questions ${rangeLbl} • Multiple Choice (A–D)</div>
        <div class="list-stack" style="gap:10px;margin-bottom:18px;">
          ${p.mcqQuestions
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
                    data-ir-mcq-q="${item.q}"
                    data-ir-mcq-idx="${idx}"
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
      `);
    }

    if (p.gapQuestions) {
      const rangeLbl = `${p.gapQuestions[0].q}–${p.gapQuestions[p.gapQuestions.length - 1].q}`;
      blocks.push(`
        <div class="cefr-l-extract-banner" style="margin-bottom:10px;">Questions ${rangeLbl} • Summary Completion (ONE WORD ONLY)</div>
        <div class="cefr-r-qitem">
          <div class="list-stack" style="gap:12px;">
            ${p.gapQuestions
              .map(
                (row) => `
              <div class="cefr-l-gap-row">
                <span class="cefr-l-qnum">${row.q}</span>
                <div class="cefr-l-gap-line">
                  <span>${esc(row.before)}</span>
                  <input
                    type="text"
                    class="cefr-l-gap-input"
                    style="width:155px;"
                    data-ir-text-q="${row.q}"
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
      `);
    }

    return blocks.join('');
  }

  function renderStage() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;
    const p = activeTest.passages[viewIdx];
    const totalDone = Array.from({ length: 40 }, (_, i) => i + 1).filter(isAnswered).length;

    const r = 19;
    const circ = 2 * Math.PI * r;
    const frac = Math.max(0, Math.min(1, remainingSec / TOTAL_SECONDS));
    const dashOffset = circ * (1 - frac);
    const ringColor = getRingColor();
    const isWarn = remainingSec > 0 && remainingSec <= WARN_SECONDS;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-reading-shell">
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="ielts-r-exit-btn" title="Imtihondan chiqish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#78716C;text-transform:uppercase;">
                IELTS READING • PASSAGE ${p.num} / 3
              </div>
              <div style="font-size:15px;font-weight:800;color:#111827;">${esc(activeTest.shortTitle)}</div>
            </div>
          </div>

          <div class="cefr-l-part-tabs">
            ${activeTest.passages
              .map((ps, idx) => {
                const qNums = getPassageQuestionNums(ps);
                const done = qNums.filter(isAnswered).length;
                return `
                  <button
                    type="button"
                    class="cefr-l-part-tab ${viewIdx === idx ? 'active' : ''}"
                    data-ir-part-tab="${idx}"
                  >
                    <span>Passage ${ps.num}</span>
                    <small data-ir-part-cnt="${idx}">${done}/${qNums.length}</small>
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
                  id="ielts-r-timer-ring"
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
              <span id="ielts-r-timer-text" style="color:${isWarn ? '#CA8A04' : '#111827'};">${formatMMSS(remainingSec)}</span>
            </div>

            <button type="button" class="btn btn-sm cefr-w-submit-btn" id="ielts-r-finish-btn">
              ✓ Yakunlash
            </button>
          </div>
        </header>

        <div class="cefr-r-split">
          <article class="cefr-r-pane cefr-r-passage-pane">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid #EAE4D7;">
              <span class="cefr-w-part-pill">Passage ${p.num} • Matn</span>
              <div style="display:flex;align-items:center;gap:6px;">
                <button type="button" class="cefr-r-font-btn" id="ielts-r-font-dec">A-</button>
                <button type="button" class="cefr-r-font-btn" id="ielts-r-font-inc">A+</button>
              </div>
            </div>
            ${renderLeftPassage(p)}
          </article>

          <aside class="cefr-r-pane cefr-r-questions-pane">
            <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid #EAE4D7;flex-wrap:wrap;">
              <div>
                <strong style="font-size:15px;color:#111827;display:block;">${esc(p.title)}</strong>
                <span style="font-size:12.5px;color:#57534E;line-height:1.45;display:block;margin-top:2px;">${esc(p.instruction)}</span>
              </div>
              <span id="ielts-r-total-ans" class="cefr-w-word-pill ${totalDone === 40 ? 'is-ok' : ''}">${totalDone} / 40 javob</span>
            </div>

            ${renderRightQuestions(p)}

            <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:18px;padding-top:14px;border-top:1px solid #EAE4D7;">
              <button type="button" class="btn btn-outline btn-sm" id="ielts-r-prev" ${viewIdx === 0 ? 'disabled' : ''}>
                ← Oldingi Passage
              </button>
              ${
                viewIdx < 2
                  ? `<button type="button" class="btn btn-primary btn-sm" id="ielts-r-next">Passage ${viewIdx + 2} ga o‘tish →</button>`
                  : `<button type="button" class="btn btn-sm cefr-w-submit-btn" id="ielts-r-bottom-finish">✓ Barcha 40 savolni yakunlash</button>`
              }
            </div>
          </aside>
        </div>

        <footer class="cefr-l-bottom-nav">
          <div class="cefr-l-qdots">
            ${Array.from({ length: 40 }, (_, i) => i + 1)
              .map((qNum) => {
                const pIdx = activeTest.passages.findIndex((ps) => getPassageQuestionNums(ps).includes(qNum));
                return `
                  <button
                    type="button"
                    class="cefr-l-qdot ${isAnswered(qNum) ? 'is-answered' : ''} ${pIdx === viewIdx ? 'is-current' : ''}"
                    data-ir-qdot="${qNum}"
                    data-ir-qpart="${pIdx}"
                  >${qNum}</button>
                `;
              })
              .join('')}
          </div>
        </footer>
      </section>
    `;

    document.getElementById('ielts-r-exit-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('ielts-r-finish-btn')?.addEventListener('click', finishIeltsReading);
    document.getElementById('ielts-r-bottom-finish')?.addEventListener('click', finishIeltsReading);
    document.getElementById('ielts-r-font-dec')?.addEventListener('click', () => {
      fontSizePx = Math.max(13, fontSizePx - 1.5);
      renderStage();
    });
    document.getElementById('ielts-r-font-inc')?.addEventListener('click', () => {
      fontSizePx = Math.min(21, fontSizePx + 1.5);
      renderStage();
    });

    mountContainer.querySelectorAll('[data-ir-part-tab]').forEach((btn) => {
      btn.addEventListener('click', () => {
        viewIdx = Number(btn.dataset.irPartTab);
        renderStage();
      });
    });
    document.getElementById('ielts-r-prev')?.addEventListener('click', () => {
      if (viewIdx > 0) { viewIdx -= 1; renderStage(); }
    });
    document.getElementById('ielts-r-next')?.addEventListener('click', () => {
      if (viewIdx < 2) { viewIdx += 1; renderStage(); }
    });
    mountContainer.querySelectorAll('[data-ir-qdot]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const target = Number(btn.dataset.irQpart);
        if (target !== viewIdx) { viewIdx = target; renderStage(); }
      });
    });

    mountContainer.querySelectorAll('[data-ir-tfng-q]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const q = Number(btn.dataset.irTfngQ);
        const val = btn.dataset.irTfngVal;
        answers[q] = val;
        mountContainer.querySelectorAll(`[data-ir-tfng-q="${q}"]`).forEach((b) => {
          b.classList.toggle('selected', b.dataset.irTfngVal === val);
        });
        updateNavBadgesDOM();
      });
    });
    mountContainer.querySelectorAll('[data-ir-mcq-q]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const q = Number(btn.dataset.irMcqQ);
        const idx = Number(btn.dataset.irMcqIdx);
        answers[q] = idx;
        mountContainer.querySelectorAll(`[data-ir-mcq-q="${q}"]`).forEach((b) => {
          b.classList.toggle('selected', Number(b.dataset.irMcqIdx) === idx);
        });
        updateNavBadgesDOM();
      });
    });
    mountContainer.querySelectorAll('[data-ir-select-q]').forEach((sel) => {
      sel.addEventListener('change', () => {
        answers[Number(sel.dataset.irSelectQ)] = sel.value;
        updateNavBadgesDOM();
      });
    });
    mountContainer.querySelectorAll('[data-ir-text-q]').forEach((inp) => {
      inp.addEventListener('input', () => {
        answers[Number(inp.dataset.irTextQ)] = inp.value;
        updateNavBadgesDOM();
      });
    });
  }

  function gradeTest() {
    let totalCorrect = 0;
    const partBreakdown = [];
    const detailedReview = [];

    activeTest.passages.forEach((p) => {
      let pCorrect = 0;
      const qNums = getPassageQuestionNums(p);

      if (p.letteredParagraphs) {
        p.letteredParagraphs.forEach((lp) => {
          const picked = String(answers[lp.q] || '').trim().toLowerCase();
          const ok = picked === lp.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: lp.q,
            section: `Passage ${p.num}`,
            prompt: `${lp.q}. Paragraph ${lp.letter} — Heading`,
            picked: picked || '—',
            pickedText: picked || 'Tanlanmagan',
            correct: lp.answer,
            correctText: lp.answer,
            ok
          });
        });
      }
      if (p.tfngQuestions) {
        p.tfngQuestions.forEach((item) => {
          const picked = String(answers[item.q] || '').trim().toUpperCase();
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            section: `Passage ${p.num}`,
            prompt: `${item.q}. ${item.prompt}`,
            picked: picked === 'NOT GIVEN' ? 'NG' : picked || '—',
            pickedText: picked || 'Belgilanmagan',
            correct: item.answer === 'NOT GIVEN' ? 'NG' : item.answer,
            correctText: item.answer,
            ok
          });
        });
      }
      if (p.mcqQuestions) {
        p.mcqQuestions.forEach((item) => {
          const picked = answers[item.q];
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            section: `Passage ${p.num}`,
            prompt: `${item.q}. ${item.prompt}`,
            picked: picked !== undefined ? String.fromCharCode(65 + picked) : '—',
            pickedText: picked !== undefined ? `${String.fromCharCode(65 + picked)}) ${item.options[picked]}` : 'Belgilanmagan',
            correct: String.fromCharCode(65 + item.answer),
            correctText: `${String.fromCharCode(65 + item.answer)}) ${item.options[item.answer]}`,
            ok
          });
        });
      }
      if (p.gapQuestions) {
        p.gapQuestions.forEach((row) => {
          const raw = String(answers[row.q] || '').trim().toLowerCase();
          const ok = raw.length > 0 && row.accepted.includes(raw);
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: row.q,
            section: `Passage ${p.num}`,
            prompt: `${row.q}. ${row.before} ___ ${row.after}`,
            picked: answers[row.q] ? String(answers[row.q]).trim() : '—',
            pickedText: answers[row.q] ? String(answers[row.q]).trim() : 'Yozilmagan',
            correct: row.accepted[0],
            correctText: row.accepted[0],
            ok
          });
        });
      }

      partBreakdown.push({ part: p.num, title: p.title, correct: pCorrect, total: qNums.length });
    });

    detailedReview.sort((a, b) => a.q - b.q);
    return { totalCorrect, partBreakdown, detailedReview };
  }

  function finishIeltsReading() {
    cleanupAll();
    const { totalCorrect, partBreakdown, detailedReview } = gradeTest();
    const band = rawToIeltsReadingBand(totalCorrect);
    const bandSub =
      band >= 8.0 ? 'Very Good / Expert User' : band >= 7.0 ? 'Good User' : band >= 6.0 ? 'Competent User' : 'Modest / Limited User';

    if (onCompleteCallback) {
      onCompleteCallback({
        skill: 'reading',
        band,
        bandSub,
        correct: totalCorrect,
        total: 40,
        scorePct: Math.round((totalCorrect / 40) * 100)
      });
      return;
    }

    const savedAttempt = App.store.saveExamAttempt({
      examId: 'ielts-full',
      ieltsSkill: 'reading',
      examTitle: activeTest ? activeTest.title : 'IELTS Academic Reading Mock',
      examType: 'ielts',
      recCourseId: 'crs-6',
      overallLabel: `Band ${band.toFixed(1)}`,
      overallSub: bandSub,
      scorePct: Math.round((totalCorrect / 40) * 100),
      correctCnt: totalCorrect,
      totalQs: 40,
      rawAnswers: { ...answers },
      skills: { reading: band },
      review: detailedReview
    });

    App.toast(`IELTS Reading yakunlandi! Natija: Band ${band.toFixed(1)} (${totalCorrect}/40)`, 'success');
    renderSummary(savedAttempt, band, bandSub, totalCorrect, partBreakdown, detailedReview);
  }

  function renderSummary(attempt, band, bandSub, totalCorrect, partBreakdown, detailedReview) {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <div style="max-width:940px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="ir-sum-back">
            ${App.icon('arrowLeft')} Imtihon kutubxonasiga qaytish
          </button>
          <span class="badge badge-primary">IELTS Academic Reading (40 savol • Band 0–9)</span>
        </div>

        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">✓ Barcha 3 ta Passage tekshirildi</span>
            <h1 style="font-size:var(--text-xl);color:#FFFFFF;margin:0 0 6px;">${esc(activeTest.title)}</h1>
            <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.84);margin:0;">
              ${esc(bandSub)} • To‘g‘ri javoblar: ${totalCorrect} / 40 (${Math.round((totalCorrect / 40) * 100)}%)
            </p>
          </div>
          <div class="exam-score-circle">
            <strong>${band.toFixed(1)}</strong>
            <span>IELTS Band</span>
          </div>
        </section>

        <section class="card" style="padding:20px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 14px;">📊 3 ta Passage bo‘yicha natijalar</h2>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px;">
            ${partBreakdown
              .map(
                (pb) => `
              <div style="padding:12px 14px;border-radius:12px;background:var(--bg-surface-alt);border:1px solid var(--border-color);display:flex;align-items:center;justify-content:space-between;gap:10px;">
                <strong style="font-size:13px;">${esc(pb.title)}</strong>
                <span class="cefr-w-word-pill ${pb.correct >= 8 ? 'is-ok' : ''}">
                  <strong>${pb.correct} / ${pb.total}</strong>
                </span>
              </div>
            `
              )
              .join('')}
          </div>
        </section>

        <section class="card" style="padding:20px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 14px;">🔑 Javoblar kaliti (1 – 40)</h2>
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
          <button type="button" class="btn btn-outline" id="ir-sum-retry">↻ Qayta topshirish</button>
          <button type="button" class="btn cefr-w-submit-btn" id="ir-sum-review">📍 Matnda dalillar bilan tahlil →</button>
        </div>
      </div>
    `;

    document.getElementById('ir-sum-back')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('ir-sum-retry')?.addEventListener('click', () => {
      launch(mountContainer, 0, onExitCallback);
    });
    document.getElementById('ir-sum-review')?.addEventListener('click', () => {
      openReview(mountContainer, attempt, onExitCallback);
    });
  }

  /* ========================================================================
     SPLIT-SCREEN DALILLI TAHLIL REJIMI (openReview)
     ======================================================================== */
  function highlightEvidence(rawText, qNums) {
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

  function renderReviewLeft(p) {
    const esc = App.utils.escapeHtml;
    const qNums = getPassageQuestionNums(p);
    if (p.letteredParagraphs) {
      return `
        <h2 class="cefr-r-passage-title">${esc(p.passageTitle)}</h2>
        <div class="list-stack" style="gap:16px;">
          ${p.letteredParagraphs
            .map((lp) => {
              const isFocus = focusedReviewQ === lp.q;
              return `
                <div class="cefr-r-para-block ${isFocus ? 'is-evidence-focus' : ''}" data-r-ev="${lp.q}">
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px;">
                    <span class="cefr-r-para-badge" style="margin:0;">Paragraph ${lp.letter} (Q${lp.q})</span>
                    <span class="cefr-r-ev-pill">📍 To‘g‘ri sarlavha: ${lp.answer}</span>
                  </div>
                  <p class="cefr-r-passage-text" style="font-size:${fontSizePx}px;margin:0;">${highlightEvidence(lp.text, qNums)}</p>
                </div>
              `;
            })
            .join('')}
        </div>
      `;
    }
    return `
      <h2 class="cefr-r-passage-title">${esc(p.passageTitle)}</h2>
      <div class="list-stack" style="gap:14px;">
        ${p.paragraphs
          .map((para) => `<p class="cefr-r-passage-text" style="font-size:${fontSizePx}px;margin:0;">${highlightEvidence(para, qNums)}</p>`)
          .join('')}
      </div>
    `;
  }

  function renderReviewRight(p) {
    const esc = App.utils.escapeHtml;
    const evBtn = (q) =>
      `<button type="button" class="cefr-r-find-ev-btn ${focusedReviewQ === q ? 'active' : ''}" data-ir-focus-q="${q}">📍 Matnda ko‘rsatish</button>`;
    const blocks = [];

    if (p.letteredParagraphs) {
      blocks.push(`
        <div class="list-stack" style="gap:10px;margin-bottom:18px;">
          ${p.letteredParagraphs
            .map((lp) => {
              const g = reviewGradedMap[lp.q] || { ok: false, pickedText: 'Tanlanmagan', correctText: lp.answer };
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === lp.q ? 'is-rev-focused' : ''}" data-ir-qcard="${lp.q}">
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;">
                    <div style="display:flex;align-items:center;gap:8px;">
                      <span class="cefr-l-qnum" style="background:${g.ok ? '#174D3A' : '#DC2626'};">${lp.q}</span>
                      <strong style="font-size:13.5px;">Paragraph ${lp.letter}</strong>
                      <span class="cefr-r-ans-tag ${g.ok ? 'is-ok' : 'is-bad'}">${g.ok ? '✓' : '✕'} Siz: <strong>${esc(g.pickedText)}</strong></span>
                      <span class="cefr-r-ans-tag is-ok">✓ To‘g‘ri: <strong>${lp.answer}</strong></span>
                    </div>
                    ${evBtn(lp.q)}
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>
      `);
    }

    if (p.tfngQuestions) {
      const opts = p.tfngMode === 'YNNG' ? ['YES', 'NO', 'NOT GIVEN'] : ['TRUE', 'FALSE', 'NOT GIVEN'];
      blocks.push(`
        <div class="list-stack" style="gap:10px;margin-bottom:18px;">
          ${p.tfngQuestions
            .map((item) => {
              const g = reviewGradedMap[item.q] || { ok: false };
              const userVal = String(answers[item.q] || '').toUpperCase();
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === item.q ? 'is-rev-focused' : ''}" data-ir-qcard="${item.q}">
                  <div style="display:flex;align-items:flex-start;justify-content:space-between;gap:8px;margin-bottom:10px;">
                    <div class="cefr-l-qhead" style="margin-bottom:0;">
                      <span class="cefr-l-qnum" style="background:${g.ok ? '#174D3A' : '#DC2626'};">${item.q}</span>
                      <strong>${esc(item.prompt)}</strong>
                    </div>
                    ${evBtn(item.q)}
                  </div>
                  <div class="cefr-r-tfni-row">
                    ${opts
                      .map((val) => {
                        const isCorr = val === item.answer;
                        const isWrong = userVal === val && !isCorr;
                        return `<div class="cefr-r-tfni-btn ${isCorr ? 'is-review-correct' : isWrong ? 'is-review-wrong' : ''}" style="text-align:center;cursor:default;">${isCorr ? '✓ ' : isWrong ? '✕ ' : ''}${val}</div>`;
                      })
                      .join('')}
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>
      `);
    }

    if (p.mcqQuestions) {
      blocks.push(`
        <div class="list-stack" style="gap:10px;margin-bottom:18px;">
          ${p.mcqQuestions
            .map((item) => {
              const g = reviewGradedMap[item.q] || { ok: false };
              const userIdx = answers[item.q];
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === item.q ? 'is-rev-focused' : ''}" data-ir-qcard="${item.q}">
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
                        const isWrong = userIdx === idx && !isCorr;
                        return `
                          <div class="cefr-l-opt-btn ${isCorr ? 'is-review-correct' : isWrong ? 'is-review-wrong' : ''}" style="cursor:default;">
                            <span class="cefr-l-opt-letter">${String.fromCharCode(65 + idx)}</span>
                            <span style="flex:1;">${esc(opt)}</span>
                            ${isCorr ? '<span style="font-size:11px;font-weight:800;color:#174D3A;">✓ To‘g‘ri</span>' : ''}
                            ${isWrong ? '<span style="font-size:11px;font-weight:800;color:#DC2626;">✕ Siz</span>' : ''}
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
      `);
    }

    if (p.gapQuestions) {
      blocks.push(`
        <div class="list-stack" style="gap:10px;">
          ${p.gapQuestions
            .map((row) => {
              const g = reviewGradedMap[row.q] || { ok: false, pickedText: 'Yozilmagan', correctText: row.accepted[0] };
              return `
                <div class="cefr-r-qitem ${focusedReviewQ === row.q ? 'is-rev-focused' : ''}" data-ir-qcard="${row.q}">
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
      `);
    }

    return blocks.join('');
  }

  function scrollToFocusedEvidence() {
    const el = mountContainer && mountContainer.querySelector(`[data-r-ev="${focusedReviewQ}"]`);
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }

  function renderReviewStage() {
    if (!mountContainer || !activeTest || !activeReviewAttempt) return;
    const esc = App.utils.escapeHtml;
    const p = activeTest.passages[viewIdx];
    const totalOk = Object.values(reviewGradedMap).filter((g) => g.ok).length;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-reading-shell">
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="ir-rev-back-btn" title="Natijalarimga qaytish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#174D3A;text-transform:uppercase;">
                IELTS READING TAHLIL • PASSAGE ${p.num} / 3
              </div>
              <div style="font-size:15px;font-weight:800;color:#111827;">${esc(activeReviewAttempt.examTitle)}</div>
            </div>
          </div>

          <div class="cefr-l-part-tabs">
            ${activeTest.passages
              .map((ps, idx) => {
                const qNums = getPassageQuestionNums(ps);
                const okInP = qNums.filter((q) => reviewGradedMap[q] && reviewGradedMap[q].ok).length;
                return `
                  <button type="button" class="cefr-l-part-tab ${viewIdx === idx ? 'active' : ''}" data-ir-rev-tab="${idx}">
                    <span>Passage ${ps.num}</span>
                    <small>${okInP}/${qNums.length}</small>
                  </button>
                `;
              })
              .join('')}
          </div>

          <span class="cefr-w-word-pill is-ok" style="font-size:13px;padding:7px 14px;">
            <strong>${esc(activeReviewAttempt.overallLabel)}</strong> • ${totalOk}/40 ✓
          </span>
        </header>

        <div class="cefr-r-split">
          <article class="cefr-r-pane cefr-r-passage-pane">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid #EAE4D7;">
              <span class="cefr-w-part-pill">📍 Passage ${p.num} • Matndagi dalillar</span>
              <div style="display:flex;align-items:center;gap:6px;">
                <button type="button" class="cefr-r-font-btn" id="ir-rev-fdec">A-</button>
                <button type="button" class="cefr-r-font-btn" id="ir-rev-finc">A+</button>
              </div>
            </div>
            ${renderReviewLeft(p)}
          </article>

          <aside class="cefr-r-pane cefr-r-questions-pane">
            <div style="margin-bottom:14px;padding-bottom:10px;border-bottom:1px solid #EAE4D7;">
              <strong style="font-size:15px;color:#111827;display:block;">${esc(p.title)} — Javoblar tahlili</strong>
              <span style="font-size:12px;color:#57534E;">Savoldagi «📍 Matnda ko‘rsatish» tugmasini bosing — dalil matnda ajratib ko‘rsatiladi</span>
            </div>
            ${renderReviewRight(p)}
          </aside>
        </div>

        <footer class="cefr-l-bottom-nav">
          <div class="cefr-l-qdots">
            ${Array.from({ length: 40 }, (_, i) => i + 1)
              .map((qNum) => {
                const pIdx = activeTest.passages.findIndex((ps) => getPassageQuestionNums(ps).includes(qNum));
                const ok = reviewGradedMap[qNum] && reviewGradedMap[qNum].ok;
                return `
                  <button
                    type="button"
                    class="cefr-l-qdot ${ok ? 'is-rev-dot-ok' : 'is-rev-dot-bad'} ${focusedReviewQ === qNum ? 'is-rev-dot-active' : ''}"
                    data-ir-rev-qdot="${qNum}"
                    data-ir-rev-qpart="${pIdx}"
                  >${qNum}</button>
                `;
              })
              .join('')}
          </div>
        </footer>
      </section>
    `;

    document.getElementById('ir-rev-back-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('ir-rev-fdec')?.addEventListener('click', () => {
      fontSizePx = Math.max(13, fontSizePx - 1.5);
      renderReviewStage();
    });
    document.getElementById('ir-rev-finc')?.addEventListener('click', () => {
      fontSizePx = Math.min(21, fontSizePx + 1.5);
      renderReviewStage();
    });
    mountContainer.querySelectorAll('[data-ir-rev-tab]').forEach((btn) => {
      btn.addEventListener('click', () => {
        viewIdx = Number(btn.dataset.irRevTab);
        focusedReviewQ = getPassageQuestionNums(activeTest.passages[viewIdx])[0] || 1;
        renderReviewStage();
        setTimeout(scrollToFocusedEvidence, 40);
      });
    });
    mountContainer.querySelectorAll('[data-ir-focus-q]').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        focusedReviewQ = Number(btn.dataset.irFocusQ);
        renderReviewStage();
        setTimeout(scrollToFocusedEvidence, 40);
      });
    });
    mountContainer.querySelectorAll('[data-ir-qcard]').forEach((card) => {
      card.addEventListener('click', () => {
        const q = Number(card.dataset.irQcard);
        if (q && q !== focusedReviewQ) {
          focusedReviewQ = q;
          renderReviewStage();
          setTimeout(scrollToFocusedEvidence, 40);
        } else {
          scrollToFocusedEvidence();
        }
      });
    });
    mountContainer.querySelectorAll('[data-ir-rev-qdot]').forEach((btn) => {
      btn.addEventListener('click', () => {
        viewIdx = Number(btn.dataset.irRevQpart);
        focusedReviewQ = Number(btn.dataset.irRevQdot);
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
    activeTest = IELTS_READING_TESTS[0];
    answers = attempt && attempt.rawAnswers ? { ...attempt.rawAnswers } : {};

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
      detailedReview.forEach((rv) => { reviewGradedMap[rv.q] = rv; });
    }

    viewIdx = 0;
    focusedReviewQ = 1;
    renderReviewStage();
    setTimeout(scrollToFocusedEvidence, 60);
  }

  function renderPreCheck() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-precheck-shell">
        <div class="cefr-precheck-card">
          <div class="cefr-precheck-icon">📖</div>
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">IELTS ACADEMIC • READING</div>
          <h1 class="cefr-precheck-title">${esc(activeTest.shortTitle)}</h1>
          <p class="cefr-precheck-sub">
            Imtihonni boshlashni tasdiqlang — 60 daqiqalik taymer va 3 ta akademik matn ochiladi.
          </p>

          <div class="cefr-precheck-facts">
            <div><strong>3 ta Passage</strong><span>40 ta savol</span></div>
            <div><strong>60 daqiqa</strong><span>Umumiy vaqt</span></div>
            <div><strong>Band 0–9</strong><span>IELTS shkala</span></div>
          </div>

          <ul class="cefr-precheck-rules">
            <li><strong>Passage 1 (1–13)</strong>: TRUE/FALSE/NOT GIVEN + Note Completion (ONE WORD ONLY).</li>
            <li><strong>Passage 2 (14–26)</strong>: Matching Headings (i–viii) + MCQ (A–D) + Summary.</li>
            <li><strong>Passage 3 (27–40)</strong>: YES/NO/NOT GIVEN + C1 MCQ (A–D) + Summary.</li>
          </ul>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="ielts-r-pre-cancel">← Orqaga</button>
            <button type="button" class="btn cefr-w-submit-btn" id="ielts-r-pre-start">Imtihonni boshlash →</button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('ielts-r-pre-cancel')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('ielts-r-pre-start')?.addEventListener('click', () => {
      renderStage();
      timerId = setInterval(() => {
        remainingSec -= 1;
        updateTimerDOM();
        if (remainingSec <= 0) {
          cleanupAll();
          App.toast('60 daqiqa vaqt tugadi! IELTS Reading javoblaringiz avtomatik tekshirildi.', 'warning');
          finishIeltsReading();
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
    activeTest = IELTS_READING_TESTS[testIndex % IELTS_READING_TESTS.length];
    viewIdx = 0;
    remainingSec = TOTAL_SECONDS;
    answers = {};
    renderPreCheck();
  }

  App.ieltsReading = { launch, openReview, cleanupAll };
})(window.EduSphere = window.EduSphere || {});
