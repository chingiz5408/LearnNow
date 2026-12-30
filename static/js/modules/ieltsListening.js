/* ============================================================================
   EDUSPHERE — RASMIY COMPUTER-DELIVERED IELTS LISTENING SIMULYATORI
   Rasmiy IELTS Academic Listening standarti (4 ta Part, 40 ta savol, 32 daq):
   • Audio nazorati: Har bir Part audiosi FAQAT 1 MARTA qo'yib beriladi
     (to'xtatib/pauza qilib bo'lmaydi).
   • Part 1 (Q1–10):  Everyday Dialogue — Form Completion (ONE WORD AND/OR A NUMBER)
   • Part 2 (Q11–20): Everyday Monologue — 5 MCQ (A–C) + 5 Map Labelling (SVG A–G)
   • Part 3 (Q21–30): Academic Discussion — 5 MCQ (A–C) + 5 Matching (A–G)
   • Part 4 (Q31–40): Academic Lecture — Note Completion (ONE WORD ONLY)
   • Rasmiy Band 3.5 – 9.0 konvertatsiyasi, to'liq oyna (full-viewport),
     #174D3A -> oxirgi 5 daq sariq (#EAB308) taymer va karnay tekshiruvi.
   ============================================================================ */

(function (App) {
  'use strict';

  const IELTS_LISTENING_TESTS = [
    {
      id: 'ielts-l-1',
      shortTitle: 'IELTS Listening • Test 1',
      title: 'IELTS Listening — Test 1 (40 savol)',
      parts: [
        /* ---------------- PART 1: Q1-10 (FORM COMPLETION) ---------------- */
        {
          num: 1,
          title: 'Part 1 — Westgate Community Sports Club',
          instruction:
            'You will hear a phone conversation between a receptionist and a woman registering for a sports club. Complete the form below (1–10). Write ONE WORD AND/OR A NUMBER for each answer. You will hear the recording ONCE ONLY.',
          type: 'gapfill',
          audioDurationSec: 56,
          audioScript:
            'Part One. Questions one to ten. Receptionist: Good morning, Westgate Community Sports Club, how can I help you? Caller: Hi, I would like to register for a membership, please. Receptionist: Certainly! Could I take your surname first? Caller: Yes, it is Henderson, spelled H E N D E R S O N. Receptionist: Thank you, Ms. Henderson. And your street address? Caller: I live at forty-eight Maple Road. Receptionist: Great, and what is your postcode? Caller: It is WG4 8LP. Receptionist: Got it. Could I also have a contact phone number? Caller: Sure, zero seven seven, four two nine, eight one zero five. Receptionist: Now, which membership package are you interested in? We have Bronze, Silver, and Gold. Caller: I mainly want access to the swimming pool and fitness studio, so Silver sounds ideal. Receptionist: Wonderful. Do you prefer morning or evening classes? Caller: Evening sessions suit me best, especially on Tuesdays. Receptionist: We have a popular yoga class every Tuesday at seven thirty. Would you like to add a locker? It costs only six pounds per month. Caller: Yes, please! Receptionist: Do you have any medical conditions we should note? Caller: Just mild asthma, nothing serious. Receptionist: Noted. And finally, how did you hear about Westgate Club? Caller: A colleague at my office recommended it. Receptionist: Fantastic, your membership card will be ready on Friday!',
          contextHeading: 'WESTGATE COMMUNITY SPORTS CLUB — REGISTRATION FORM',
          rows: [
            { q: 1, before: 'Applicant’s surname: Ms.', after: '', accepted: ['henderson'] },
            { q: 2, before: 'Street address: 48', after: 'Road.', accepted: ['maple'] },
            { q: 3, before: 'Postcode: WG4', after: '', accepted: ['8lp'] },
            { q: 4, before: 'Chosen membership package:', after: 'tier.', accepted: ['silver'] },
            { q: 5, before: 'Main facilities wanted: swimming pool and', after: 'studio.', accepted: ['fitness'] },
            { q: 6, before: 'Preferred day for classes: every', after: 'evening.', accepted: ['tuesday', 'tuesdays'] },
            { q: 7, before: 'Class she plans to attend:', after: 'at 7:30 PM.', accepted: ['yoga'] },
            { q: 8, before: 'Monthly locker fee: £', after: 'per month.', accepted: ['6', 'six'] },
            { q: 9, before: 'Medical note: mild', after: '.', accepted: ['asthma'] },
            { q: 10, before: 'Heard about the club from a', after: 'at work.', accepted: ['colleague'] }
          ]
        },

        /* ---------------- PART 2: Q11-20 (5 MCQ + 5 MAP LABELLING) ---------------- */
        {
          num: 2,
          title: 'Part 2 — Greenfield Heritage Park',
          instruction:
            'You will hear a park guide welcoming visitors to Greenfield Heritage Park. Answer questions 11–15 (A, B, or C) and label the park map for questions 16–20 (A–G). You will hear the recording ONCE ONLY.',
          type: 'part2_mixed',
          audioDurationSec: 60,
          audioScript:
            'Part Two. Questions eleven to twenty. Welcome everyone to Greenfield Heritage Park! Originally opened as a private botanical estate in eighteen ninety-two, the park was donated to the city in nineteen fifty-four so local families could enjoy its historic gardens free of charge. Our main gates stay open daily until seven thirty in the evening during summer months. If you do not wish to walk up the hill, an electric shuttle bus departs every twenty minutes from the visitor gate and stops at all major viewpoints. Holders of a student ID receive a fifteen percent discount at the Lakeview Cafe. For families planning several visits this year, our annual pass is the best value because it also includes free parking on weekends. Now, please look at your park map so I can point out key locations. Starting from the South Gate at the bottom, walk straight up the Main Path toward the Central Fountain. Immediately to your left in the bottom-left corner is the Sculpture Garden. If you continue north past the Sculpture Garden along the west side, that open green area on the middle-left is the Picnic Meadow. Now look to the right of the South Gate in the bottom-right corner—that building is our Gift Shop. Moving up to the top-left corner overlooking the river, you will find the Birdwatching Tower. Finally, in the top-right corner beside the pine woods is the Historic Greenhouse.',
          mcqQuestions: [
            {
              q: 11,
              prompt: 'When was Greenfield Park first donated to the public?',
              options: ['In 1892', 'In 1954', 'In 1974'],
              answer: 1
            },
            {
              q: 12,
              prompt: 'What time do the main park gates close in summer?',
              options: ['At 7:30 PM', 'At 6:00 PM', 'At 8:30 PM'],
              answer: 0
            },
            {
              q: 13,
              prompt: 'How often does the electric shuttle bus leave the visitor gate?',
              options: ['Every 10 minutes', 'Every 15 minutes', 'Every 20 minutes'],
              answer: 2
            },
            {
              q: 14,
              prompt: 'Who is eligible for a 15% discount at Lakeview Café?',
              options: [
                'Visitors showing a student ID',
                'Anyone arriving before noon',
                'Bicycle riders only'
              ],
              answer: 0
            },
            {
              q: 15,
              prompt: 'What extra benefit is included in the annual family pass?',
              options: [
                'Free guided boat tours',
                'Free weekend parking',
                'Complimentary lunch vouchers'
              ],
              answer: 1
            }
          ],
          mapLetters: ['A', 'B', 'C', 'D', 'E', 'F', 'G'],
          mapQuestions: [
            { q: 16, label: 'Sculpture Garden', answer: 'D' },
            { q: 17, label: 'Picnic Meadow', answer: 'B' },
            { q: 18, label: 'Gift Shop', answer: 'G' },
            { q: 19, label: 'Birdwatching Tower', answer: 'E' },
            { q: 20, label: 'Historic Greenhouse', answer: 'A' }
          ]
        },

        /* ---------------- PART 3: Q21-30 (5 MCQ + 5 MATCHING) ---------------- */
        {
          num: 3,
          title: 'Part 3 — Urban Micro-Forests Research',
          instruction:
            'You will hear two students, Liam and Maya, discussing their research project on urban micro-forests with their tutor. Answer questions 21–25 (A, B, or C) and match features (A–G) to the 5 city sites (26–30).',
          type: 'part3_mixed',
          audioDurationSec: 60,
          audioScript:
            'Part Three. Questions twenty-one to thirty. Tutor: Liam and Maya, how is your urban micro-forests dissertation progressing? Maya: Really well! We originally planned to compare twelve European cities, but you advised narrowing the scope, so we focused on five local neighborhood plots instead. Liam: For data collection, we measured soil temperature and bird species every fortnight rather than relying solely on satellite images, which gave us far richer insights. Tutor: What surprised you most in your findings? Maya: Honestly, how rapidly biodiversity rebounded—even tiny plots no larger than a tennis court attracted twenty native insect species within eighteen months. Liam: Our biggest challenge was getting reliable funding records from local councils, as several documents were incomplete. Tutor: Before next Friday’s seminar, I recommend adding a short cost-benefit chart so the panel can immediately see maintenance savings. Now let us review the five sites you studied. First, Riverside Plot stood out because local schoolchildren planted every sapling there. Second, Station Square impressed us by reducing nearby traffic noise by nearly five decibels. Third, Old Mill Yard was unique for using recycled rainwater barrels for irrigation. Fourth, Eastgate Corner became a popular outdoor reading space after benches were added. Finally, North Park Strip suffered initial soil dryness until wood-chip mulch was applied.',
          mcqQuestions: [
            {
              q: 21,
              prompt: 'Why did Liam and Maya narrow their project to five local plots?',
              options: [
                'They ran out of travel budget',
                'Their tutor advised a more focused scope',
                'European data was unavailable in English'
              ],
              answer: 1
            },
            {
              q: 22,
              prompt: 'How did the students collect their main environmental data?',
              options: [
                'By conducting fortnightly on-site measurements',
                'By using satellite photos exclusively',
                'By interviewing park visitors online'
              ],
              answer: 0
            },
            {
              q: 23,
              prompt: 'What surprised Maya the most about the micro-forests?',
              options: [
                'How expensive the saplings were',
                'How slowly the trees grew in winter',
                'How quickly native insect biodiversity recovered'
              ],
              answer: 2
            },
            {
              q: 24,
              prompt: 'What was the students’ biggest research difficulty?',
              options: [
                'Incomplete funding records from local councils',
                'Broken temperature sensors',
                'Unfavorable spring weather'
              ],
              answer: 0
            },
            {
              q: 25,
              prompt: 'What does the tutor suggest adding before Friday’s seminar?',
              options: [
                'More photographs of insects',
                'A short cost-benefit chart',
                'A longer historical introduction'
              ],
              answer: 1
            }
          ],
          matchOptions: [
            { letter: 'A', text: 'Uses recycled rainwater barrels for irrigation' },
            { letter: 'B', text: 'Planted entirely by local schoolchildren' },
            { letter: 'C', text: 'Needed wood-chip mulch to solve soil dryness' },
            { letter: 'D', text: 'Noticeably reduced nearby traffic noise' },
            { letter: 'E', text: 'Became a popular outdoor reading area with benches' },
            { letter: 'F', text: 'Was closed permanently due to road construction' },
            { letter: 'G', text: 'Funded by an international wildlife charity' }
          ],
          matchQuestions: [
            { q: 26, label: 'Riverside Plot', answer: 'B' },
            { q: 27, label: 'Station Square', answer: 'D' },
            { q: 28, label: 'Old Mill Yard', answer: 'A' },
            { q: 29, label: 'Eastgate Corner', answer: 'E' },
            { q: 30, label: 'North Park Strip', answer: 'C' }
          ]
        },

        /* ---------------- PART 4: Q31-40 (ACADEMIC LECTURE NOTE COMPLETION) ---------------- */
        {
          num: 4,
          title: 'Part 4 — Bioluminescence in Marine Life',
          instruction:
            'You will hear part of a marine biology lecture about bioluminescence in deep-sea creatures. Complete the notes below (31–40). Write ONE WORD ONLY for each answer.',
          type: 'gapfill',
          audioDurationSec: 60,
          audioScript:
            'Part Four. Questions thirty-one to forty. Good morning. Today’s marine biology lecture explores bioluminescence—the remarkable ability of living organisms to produce their own light. Unlike ordinary light bulbs, which waste energy as heat, biological light is a cold chemical reaction. It occurs when a molecule called luciferin reacts with oxygen inside specialized cells. Remarkably, scientists estimate that over seventy percent of deep-sea species use some form of bioluminescence. Because sunlight cannot penetrate below two hundred meters, most ocean glow appears in blue wavelengths, which travel farthest through clear seawater. Marine animals deploy light for several survival strategies. First, predators such as the anglerfish dangle a glowing lure to attract curious prey in pitch darkness. Second, certain squids release a bright cloud of luminous fluid to confuse attackers while escaping. Third, hatchetfish use counter-illumination along their bellies to match faint light from above, making their shadow invisible to hunters below. Beyond ecology, bioluminescence has revolutionized modern medicine. Researchers now insert glowing proteins from jellyfish into laboratory cells to track tumor growth in real time. Engineers are also studying glowing bacteria to design sustainable street lamps that require zero electricity. Understanding these deep-ocean mechanisms reminds us how much innovation still awaits discovery beneath the waves.',
          contextHeading: 'LECTURE NOTES: DEEP-SEA BIOLUMINESCENCE',
          rows: [
            { q: 31, before: 'Unlike bulbs, biological light produces almost no wasted', after: '.', accepted: ['heat'] },
            { q: 32, before: 'The light reaction occurs when luciferin mixes with', after: '.', accepted: ['oxygen'] },
            { q: 33, before: 'Sunlight cannot reach deeper than 200', after: '.', accepted: ['meters', 'metres'] },
            { q: 34, before: 'Most marine glow appears in', after: 'wavelengths that travel farthest.', accepted: ['blue'] },
            { q: 35, before: 'Anglerfish use a glowing lure to attract', after: 'in darkness.', accepted: ['prey'] },
            { q: 36, before: 'Some squids release glowing fluid to confuse', after: '.', accepted: ['attackers', 'predators'] },
            { q: 37, before: 'Hatchetfish glow underneath to hide their', after: 'from hunters below.', accepted: ['shadow'] },
            { q: 38, before: 'Glowing proteins from', after: 'are used in medical cell tracking.', accepted: ['jellyfish'] },
            { q: 39, before: 'Engineers study glowing', after: 'to create eco-friendly street lights.', accepted: ['bacteria'] },
            { q: 40, before: 'Future biological lamps could operate without any', after: '.', accepted: ['electricity'] }
          ]
        }
      ]
    }
  ];

  const TOTAL_SECONDS = 32 * 60; // 30 daqiqa audio + 2 daqiqa tekshirish
  const WARN_SECONDS = 5 * 60;

  let mountContainer = null;
  let onExitCallback = null;
  let onCompleteCallback = null;
  let activeTest = null;
  let viewPartIdx = 0; // 0..3
  let audioPartIdx = 0; // 0..3
  let audioState = 'playing'; // 'playing' | 'gap' | 'finished_all'
  let audioProgressPct = 0;
  let audioElapsedSec = 0;
  let gapLeftSec = 0;

  let remainingSec = TOTAL_SECONDS;
  let examTimerId = null;
  let audioTickId = null;
  let gapTimerId = null;
  let answers = {};

  function rawToIeltsBand(correct) {
    if (correct >= 39) return 9.0;
    if (correct >= 37) return 8.5;
    if (correct >= 35) return 8.0;
    if (correct >= 32) return 7.5;
    if (correct >= 30) return 7.0;
    if (correct >= 26) return 6.5;
    if (correct >= 23) return 6.0;
    if (correct >= 18) return 5.5;
    if (correct >= 16) return 5.0;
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

  function playChime(freq = 780, durMs = 170) {
    try {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (!AudioCtx) return;
      const ctx = new AudioCtx();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.value = freq;
      gain.gain.value = 0.08;
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + durMs / 1000);
      setTimeout(() => {
        try { ctx.close(); } catch (e) {}
      }, durMs + 100);
    } catch (e) {}
  }

  function stopTTS() {
    if (window.speechSynthesis) {
      try { window.speechSynthesis.cancel(); } catch (e) {}
    }
  }

  function stopAudioTimers() {
    if (audioTickId) { clearInterval(audioTickId); audioTickId = null; }
    if (gapTimerId) { clearInterval(gapTimerId); gapTimerId = null; }
    stopTTS();
  }

  function cleanupAll() {
    if (examTimerId) { clearInterval(examTimerId); examTimerId = null; }
    stopAudioTimers();
    document.body.style.overflow = '';
  }

  /* ========================================================================
     IELTS 1× AUDIO ENGINE (HAR BIR PART FAQAT 1 MARTA QO'YIB BERILADI)
     ======================================================================== */
  function startPartAudio(partIdx) {
    stopAudioTimers();
    if (!activeTest || partIdx >= activeTest.parts.length) {
      audioState = 'finished_all';
      audioProgressPct = 100;
      updateAudioBarDOM();
      return;
    }

    audioPartIdx = partIdx;
    audioState = 'playing';
    audioElapsedSec = 0;
    audioProgressPct = 0;

    const part = activeTest.parts[partIdx];
    const dur = part.audioDurationSec || 55;

    playChime(780, 160);
    updateAudioBarDOM();

    if (window.speechSynthesis && part.audioScript) {
      try {
        const utter = new SpeechSynthesisUtterance(part.audioScript);
        utter.lang = 'en-GB';
        utter.rate = 0.96;
        window.speechSynthesis.speak(utter);
      } catch (e) {}
    }

    audioTickId = setInterval(() => {
      audioElapsedSec += 0.5;
      audioProgressPct = Math.min(100, Math.round((audioElapsedSec / dur) * 100));
      updateAudioBarDOM();

      if (audioElapsedSec >= dur) {
        clearInterval(audioTickId);
        audioTickId = null;
        stopTTS();
        onPartAudioFinished();
      }
    }, 500);
  }

  function onPartAudioFinished() {
    const nextIdx = audioPartIdx + 1;
    if (nextIdx < activeTest.parts.length) {
      audioState = 'gap';
      gapLeftSec = 5;
      updateAudioBarDOM();
      gapTimerId = setInterval(() => {
        gapLeftSec -= 1;
        updateAudioBarDOM();
        if (gapLeftSec <= 0) {
          clearInterval(gapTimerId);
          gapTimerId = null;
          if (viewPartIdx === audioPartIdx) {
            viewPartIdx = nextIdx;
            renderStage();
          }
          startPartAudio(nextIdx);
        }
      }, 1000);
    } else {
      audioState = 'finished_all';
      audioProgressPct = 100;
      updateAudioBarDOM();
    }
  }

  function updateAudioBarDOM() {
    const statusEl = document.getElementById('ielts-l-audio-status');
    const progEl = document.getElementById('ielts-l-audio-fill');
    const eqEl = document.getElementById('ielts-l-eq');
    if (statusEl) {
      if (audioState === 'finished_all') {
        statusEl.innerHTML = `<strong>✓ Barcha 4 ta Part audiosi yakunlandi</strong> • Javoblaringizni tekshiring (+2 daqiqa)`;
      } else if (audioState === 'gap') {
        statusEl.innerHTML = `⏳ <strong>Part ${audioPartIdx + 2}</strong> ${gapLeftSec} soniyadan keyin boshlanadi...`;
      } else {
        statusEl.innerHTML = `🔊 <strong>Part ${audioPartIdx + 1} audiosi ijro etilmoqda</strong> • <span class="cefr-l-play-badge">1 marta tinglash (IELTS)</span>`;
      }
    }
    if (progEl) progEl.style.width = `${audioProgressPct}%`;
    if (eqEl) eqEl.classList.toggle('is-playing', audioState === 'playing');
  }

  function updateTimerDOM() {
    const timeEl = document.getElementById('ielts-l-timer-text');
    const ringEl = document.getElementById('ielts-l-timer-ring');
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

  function getPartQuestionNums(part) {
    if (part.type === 'gapfill') return part.rows.map((r) => r.q);
    if (part.type === 'part2_mixed') {
      return [...part.mcqQuestions.map((q) => q.q), ...part.mapQuestions.map((q) => q.q)];
    }
    if (part.type === 'part3_mixed') {
      return [...part.mcqQuestions.map((q) => q.q), ...part.matchQuestions.map((q) => q.q)];
    }
    return [];
  }

  function isAnswered(qNum) {
    const val = answers[qNum];
    if (val === undefined || val === null) return false;
    if (typeof val === 'string') return val.trim().length > 0;
    return true;
  }

  function updateNavBadgesDOM() {
    activeTest.parts.forEach((p, idx) => {
      const qNums = getPartQuestionNums(p);
      const done = qNums.filter(isAnswered).length;
      const el = document.querySelector(`[data-il-part-cnt="${idx}"]`);
      if (el) el.textContent = `${done}/${qNums.length}`;
    });
    for (let q = 1; q <= 40; q++) {
      const dot = document.querySelector(`[data-il-qdot="${q}"]`);
      if (dot) dot.classList.toggle('is-answered', isAnswered(q));
    }
    const totalDone = Array.from({ length: 40 }, (_, i) => i + 1).filter(isAnswered).length;
    const totalEl = document.getElementById('ielts-l-total-ans');
    if (totalEl) totalEl.textContent = `${totalDone} / 40 javob`;
  }

  function renderParkMapSVG() {
    return `
      <svg viewBox="0 0 560 320" class="cefr-l-map-svg" role="img" aria-label="Greenfield Heritage Park Map">
        <rect x="8" y="8" width="544" height="304" rx="14" fill="#F4FBF6" stroke="#C6E4D1" stroke-width="2"/>
        <!-- River top-left -->
        <path d="M 16 42 Q 110 18, 220 34 T 420 26" fill="none" stroke="#93C5FD" stroke-width="10" stroke-linecap="round" opacity="0.65"/>
        <text x="120" y="25" font-size="10.5" font-weight="800" fill="#2563EB">RIVER</text>

        <!-- Top Row: E (top-left), C (top-center), A (top-right) -->
        <rect x="24" y="48" width="150" height="72" rx="10" fill="#E8EEFF" stroke="#2456F5" stroke-width="1.5"/>
        <text x="99" y="92" text-anchor="middle" font-size="22" font-weight="800" fill="#2456F5">E</text>

        <rect x="205" y="48" width="150" height="62" rx="10" fill="#F3F4F6" stroke="#9CA3AF" stroke-width="1.5"/>
        <text x="280" y="86" text-anchor="middle" font-size="22" font-weight="800" fill="#4B5563">C</text>

        <rect x="386" y="48" width="150" height="72" rx="10" fill="#E4F5E9" stroke="#174D3A" stroke-width="1.5"/>
        <text x="461" y="92" text-anchor="middle" font-size="22" font-weight="800" fill="#174D3A">A</text>
        <text x="461" y="38" text-anchor="middle" font-size="10.5" font-weight="800" fill="#15803D">🌲 PINE WOODS</text>

        <!-- Middle Row: B (mid-left), Central Fountain, F (mid-right) -->
        <rect x="24" y="136" width="140" height="66" rx="10" fill="#DCFCE7" stroke="#16A34A" stroke-width="1.5"/>
        <text x="94" y="176" text-anchor="middle" font-size="22" font-weight="800" fill="#15803D">B</text>

        <circle cx="280" cy="170" r="34" fill="#DBEAFE" stroke="#2563EB" stroke-width="1.5"/>
        <text x="280" y="167" text-anchor="middle" font-size="10" font-weight="800" fill="#1D4ED8">CENTRAL</text>
        <text x="280" y="180" text-anchor="middle" font-size="10" font-weight="800" fill="#1D4ED8">FOUNTAIN</text>

        <rect x="396" y="136" width="140" height="66" rx="10" fill="#F3F4F6" stroke="#9CA3AF" stroke-width="1.5"/>
        <text x="466" y="176" text-anchor="middle" font-size="22" font-weight="800" fill="#4B5563">F</text>

        <!-- Bottom Row: D (bottom-left), South Gate, G (bottom-right) -->
        <rect x="24" y="218" width="140" height="74" rx="10" fill="#FEF3C7" stroke="#D97706" stroke-width="1.5"/>
        <text x="94" y="262" text-anchor="middle" font-size="22" font-weight="800" fill="#B45309">D</text>

        <line x1="280" y1="206" x2="280" y2="275" stroke="#A8A29E" stroke-width="4" stroke-dasharray="6 4"/>
        <text x="280" y="294" text-anchor="middle" font-size="12" font-weight="800" fill="#174D3A">▲ SOUTH GATE (MAIN PATH) ▲</text>

        <rect x="396" y="218" width="140" height="74" rx="10" fill="#FFEDD5" stroke="#EA580C" stroke-width="1.5"/>
        <text x="466" y="262" text-anchor="middle" font-size="22" font-weight="800" fill="#C2410C">G</text>
      </svg>
    `;
  }

  function renderPartBody(part) {
    const esc = App.utils.escapeHtml;

    if (part.type === 'gapfill') {
      return `
        <article class="cefr-l-qcard" style="padding:26px;">
          <div class="cefr-l-note-heading">${esc(part.contextHeading)}</div>
          <div class="list-stack" style="gap:14px;margin-top:16px;">
            ${part.rows
              .map(
                (row) => `
              <div class="cefr-l-gap-row">
                <span class="cefr-l-qnum">${row.q}</span>
                <div class="cefr-l-gap-line">
                  <span>${esc(row.before)}</span>
                  <input
                    type="text"
                    class="cefr-l-gap-input"
                    data-il-gap-q="${row.q}"
                    value="${esc(answers[row.q] || '')}"
                    placeholder="Javob (${row.q})..."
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
        </article>
      `;
    }

    if (part.type === 'part2_mixed') {
      return `
        <div class="cefr-l-extract-banner" style="margin-top:0;margin-bottom:12px;">Questions 11–15 • Multiple Choice (A, B, C)</div>
        <div class="list-stack" style="gap:12px;margin-bottom:22px;">
          ${part.mcqQuestions
            .map(
              (item) => `
            <article class="cefr-l-qcard">
              <div class="cefr-l-qhead">
                <span class="cefr-l-qnum">${item.q}</span>
                <strong>${esc(item.prompt)}</strong>
              </div>
              <div class="cefr-l-opt-list">
                ${item.options
                  .map(
                    (opt, idx) => `
                  <button
                    type="button"
                    class="cefr-l-opt-btn ${answers[item.q] === idx ? 'selected' : ''}"
                    data-il-mcq-q="${item.q}"
                    data-il-mcq-idx="${idx}"
                  >
                    <span class="cefr-l-opt-letter">${String.fromCharCode(65 + idx)}</span>
                    <span>${esc(opt)}</span>
                  </button>
                `
                  )
                  .join('')}
              </div>
            </article>
          `
            )
            .join('')}
        </div>

        <div class="cefr-l-extract-banner" style="margin-bottom:12px;">Questions 16–20 • Map Labelling (A – G)</div>
        <div class="cefr-l-split-grid">
          <div class="cefr-l-qcard" style="padding:18px;">
            <div class="cefr-eyebrow" style="margin-bottom:10px;">GREENFIELD HERITAGE PARK MAP</div>
            ${renderParkMapSVG()}
          </div>
          <div class="cefr-l-qcard" style="padding:20px;">
            <div class="cefr-eyebrow" style="margin-bottom:12px;">LABEL PLACES (16 – 20)</div>
            <div class="list-stack" style="gap:10px;">
              ${part.mapQuestions
                .map(
                  (item) => `
                <div class="cefr-l-match-row">
                  <div style="display:flex;align-items:center;gap:10px;">
                    <span class="cefr-l-qnum">${item.q}</span>
                    <strong style="font-size:14px;">${esc(item.label)}</strong>
                  </div>
                  <select class="cefr-l-select" data-il-select-q="${item.q}">
                    <option value="">Harf...</option>
                    ${part.mapLetters
                      .map((lt) => `<option value="${lt}" ${answers[item.q] === lt ? 'selected' : ''}>${lt}</option>`)
                      .join('')}
                  </select>
                </div>
              `
                )
                .join('')}
            </div>
          </div>
        </div>
      `;
    }

    if (part.type === 'part3_mixed') {
      return `
        <div class="cefr-l-extract-banner" style="margin-top:0;margin-bottom:12px;">Questions 21–25 • Academic Discussion (A, B, C)</div>
        <div class="list-stack" style="gap:12px;margin-bottom:22px;">
          ${part.mcqQuestions
            .map(
              (item) => `
            <article class="cefr-l-qcard">
              <div class="cefr-l-qhead">
                <span class="cefr-l-qnum">${item.q}</span>
                <strong>${esc(item.prompt)}</strong>
              </div>
              <div class="cefr-l-opt-list">
                ${item.options
                  .map(
                    (opt, idx) => `
                  <button
                    type="button"
                    class="cefr-l-opt-btn ${answers[item.q] === idx ? 'selected' : ''}"
                    data-il-mcq-q="${item.q}"
                    data-il-mcq-idx="${idx}"
                  >
                    <span class="cefr-l-opt-letter">${String.fromCharCode(65 + idx)}</span>
                    <span>${esc(opt)}</span>
                  </button>
                `
                  )
                  .join('')}
              </div>
            </article>
          `
            )
            .join('')}
        </div>

        <div class="cefr-l-extract-banner" style="margin-bottom:12px;">Questions 26–30 • Feature Matching (A – G)</div>
        <div class="cefr-l-split-grid">
          <div class="cefr-l-qcard" style="padding:20px;">
            <div class="cefr-eyebrow" style="margin-bottom:10px;">FEATURES (A – G)</div>
            <div class="list-stack" style="gap:9px;">
              ${part.matchOptions
                .map(
                  (o) => `
                <div class="cefr-l-match-opt">
                  <span class="cefr-l-opt-letter">${o.letter}</span>
                  <span>${esc(o.text)}</span>
                </div>
              `
                )
                .join('')}
            </div>
          </div>
          <div class="cefr-l-qcard" style="padding:20px;">
            <div class="cefr-eyebrow" style="margin-bottom:12px;">MATCH EACH SITE (26 – 30)</div>
            <div class="list-stack" style="gap:10px;">
              ${part.matchQuestions
                .map(
                  (item) => `
                <div class="cefr-l-match-row">
                  <div style="display:flex;align-items:center;gap:10px;">
                    <span class="cefr-l-qnum">${item.q}</span>
                    <strong style="font-size:14px;">${esc(item.label)}</strong>
                  </div>
                  <select class="cefr-l-select" data-il-select-q="${item.q}">
                    <option value="">Tanlang...</option>
                    ${part.matchOptions
                      .map((o) => `<option value="${o.letter}" ${answers[item.q] === o.letter ? 'selected' : ''}>${o.letter}</option>`)
                      .join('')}
                  </select>
                </div>
              `
                )
                .join('')}
            </div>
          </div>
        </div>
      `;
    }

    return '';
  }

  function renderStage() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;
    const part = activeTest.parts[viewPartIdx];
    const totalDone = Array.from({ length: 40 }, (_, i) => i + 1).filter(isAnswered).length;

    const r = 19;
    const circ = 2 * Math.PI * r;
    const frac = Math.max(0, Math.min(1, remainingSec / TOTAL_SECONDS));
    const dashOffset = circ * (1 - frac);
    const ringColor = getRingColor();
    const isWarn = remainingSec > 0 && remainingSec <= WARN_SECONDS;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-listening-shell">
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="ielts-l-exit-btn" title="Imtihondan chiqish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#78716C;text-transform:uppercase;">
                IELTS LISTENING • PART ${part.num} / 4
              </div>
              <div style="font-size:15px;font-weight:800;color:#111827;">${esc(activeTest.shortTitle)}</div>
            </div>
          </div>

          <div class="cefr-l-part-tabs">
            ${activeTest.parts
              .map((p, idx) => {
                const qNums = getPartQuestionNums(p);
                const done = qNums.filter(isAnswered).length;
                const isPlayingPart = audioState !== 'finished_all' && audioPartIdx === idx;
                return `
                  <button
                    type="button"
                    class="cefr-l-part-tab ${viewPartIdx === idx ? 'active' : ''}"
                    data-il-part-tab="${idx}"
                  >
                    <span>Part ${p.num}</span>
                    <small data-il-part-cnt="${idx}">${done}/${qNums.length}</small>
                    ${isPlayingPart ? '<i class="cefr-l-live-dot" title="Audio ijro etilmoqda"></i>' : ''}
                  </button>
                `;
              })
              .join('')}
          </div>

          <div style="display:flex;align-items:center;gap:10px;">
            <div class="cefr-w-mini-timer" title="Qolgan umumiy vaqt (32 daqiqa)">
              <svg width="46" height="46" viewBox="0 0 46 46">
                <circle cx="23" cy="23" r="${r}" fill="#FFFFFF" stroke="#EAE4D7" stroke-width="3.5"></circle>
                <circle
                  id="ielts-l-timer-ring"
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
              <span id="ielts-l-timer-text" style="color:${isWarn ? '#CA8A04' : '#111827'};">${formatMMSS(remainingSec)}</span>
            </div>

            <button type="button" class="btn btn-sm cefr-w-submit-btn" id="ielts-l-finish-btn">
              ✓ Yakunlash
            </button>
          </div>
        </header>

        <!-- 1× RASMIY IELTS AUDIO PANELI -->
        <div class="cefr-l-audio-strip">
          <div class="cefr-l-audio-inner">
            <div style="display:flex;align-items:center;gap:12px;flex:1;min-width:240px;">
              <div id="ielts-l-eq" class="cefr-l-eq ${audioState === 'playing' ? 'is-playing' : ''}" aria-hidden="true">
                <span></span><span></span><span></span><span></span>
              </div>
              <div style="flex:1;min-width:0;">
                <div id="ielts-l-audio-status" style="font-size:13px;color:#111827;margin-bottom:6px;"></div>
                <div class="cefr-l-audio-track">
                  <div id="ielts-l-audio-fill" class="cefr-l-audio-fill" style="width:${audioProgressPct}%;"></div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="cefr-l-main">
          <div class="cefr-l-part-banner">
            <div>
              <span class="cefr-w-part-pill">Part ${part.num} • Questions ${(part.num - 1) * 10 + 1}–${part.num * 10}</span>
              <h2 class="cefr-l-part-title">${esc(part.title)}</h2>
              <p class="cefr-l-part-desc">${esc(part.instruction)}</p>
            </div>
            <span id="ielts-l-total-ans" class="cefr-w-word-pill ${totalDone === 40 ? 'is-ok' : ''}">${totalDone} / 40 javob</span>
          </div>

          ${renderPartBody(part)}

          <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:20px;flex-wrap:wrap;">
            <button type="button" class="btn btn-outline btn-sm" id="ielts-l-prev-part" ${viewPartIdx === 0 ? 'disabled' : ''}>
              ← Oldingi Part
            </button>
            ${
              viewPartIdx < 3
                ? `<button type="button" class="btn btn-primary btn-sm" id="ielts-l-next-part">Part ${viewPartIdx + 2} ga o‘tish →</button>`
                : `<button type="button" class="btn btn-sm cefr-w-submit-btn" id="ielts-l-bottom-finish">✓ Barcha 40 savolni yakunlash</button>`
            }
          </div>
        </div>

        <footer class="cefr-l-bottom-nav">
          <div class="cefr-l-qdots">
            ${Array.from({ length: 40 }, (_, i) => i + 1)
              .map((qNum) => {
                const pIdx = Math.floor((qNum - 1) / 10);
                return `
                  <button
                    type="button"
                    class="cefr-l-qdot ${isAnswered(qNum) ? 'is-answered' : ''} ${pIdx === viewPartIdx ? 'is-current' : ''}"
                    data-il-qdot="${qNum}"
                    data-il-qpart="${pIdx}"
                  >${qNum}</button>
                `;
              })
              .join('')}
          </div>
        </footer>
      </section>
    `;

    updateAudioBarDOM();

    document.getElementById('ielts-l-exit-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('ielts-l-finish-btn')?.addEventListener('click', finishIeltsListening);
    document.getElementById('ielts-l-bottom-finish')?.addEventListener('click', finishIeltsListening);

    mountContainer.querySelectorAll('[data-il-part-tab]').forEach((btn) => {
      btn.addEventListener('click', () => {
        viewPartIdx = Number(btn.dataset.ilPartTab);
        renderStage();
      });
    });

    document.getElementById('ielts-l-prev-part')?.addEventListener('click', () => {
      if (viewPartIdx > 0) { viewPartIdx -= 1; renderStage(); }
    });
    document.getElementById('ielts-l-next-part')?.addEventListener('click', () => {
      if (viewPartIdx < 3) { viewPartIdx += 1; renderStage(); }
    });

    mountContainer.querySelectorAll('[data-il-qdot]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const targetPart = Number(btn.dataset.ilQpart);
        if (targetPart !== viewPartIdx) {
          viewPartIdx = targetPart;
          renderStage();
        }
      });
    });

    mountContainer.querySelectorAll('[data-il-mcq-q]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const q = Number(btn.dataset.ilMcqQ);
        const idx = Number(btn.dataset.ilMcqIdx);
        answers[q] = idx;
        mountContainer.querySelectorAll(`[data-il-mcq-q="${q}"]`).forEach((b) => {
          b.classList.toggle('selected', Number(b.dataset.ilMcqIdx) === idx);
        });
        updateNavBadgesDOM();
      });
    });

    mountContainer.querySelectorAll('[data-il-gap-q]').forEach((inp) => {
      inp.addEventListener('input', () => {
        answers[Number(inp.dataset.ilGapQ)] = inp.value;
        updateNavBadgesDOM();
      });
    });

    mountContainer.querySelectorAll('[data-il-select-q]').forEach((sel) => {
      sel.addEventListener('change', () => {
        answers[Number(sel.dataset.ilSelectQ)] = sel.value;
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

      if (p.type === 'gapfill') {
        p.rows.forEach((row) => {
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
      } else if (p.type === 'part2_mixed') {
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
        p.mapQuestions.forEach((item) => {
          const picked = String(answers[item.q] || '').trim().toUpperCase();
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            section: `Part ${p.num}`,
            prompt: `${item.q}. Map: ${item.label}`,
            picked: picked || '—',
            pickedText: picked || 'Tanlanmagan',
            correct: item.answer,
            correctText: item.answer,
            ok
          });
        });
      } else if (p.type === 'part3_mixed') {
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
        p.matchQuestions.forEach((item) => {
          const picked = String(answers[item.q] || '').trim().toUpperCase();
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            section: `Part ${p.num}`,
            prompt: `${item.q}. Site: ${item.label}`,
            picked: picked || '—',
            pickedText: picked || 'Tanlanmagan',
            correct: item.answer,
            correctText: item.answer,
            ok
          });
        });
      }

      partBreakdown.push({ part: p.num, title: p.title, correct: pCorrect, total: qNums.length });
    });

    return { totalCorrect, partBreakdown, detailedReview };
  }

  function finishIeltsListening() {
    cleanupAll();
    const { totalCorrect, partBreakdown, detailedReview } = gradeTest();
    const band = rawToIeltsBand(totalCorrect);
    const bandSub =
      band >= 8.0
        ? 'Very Good / Expert User'
        : band >= 7.0
          ? 'Good User'
          : band >= 6.0
            ? 'Competent User'
            : 'Modest / Limited User';

    if (onCompleteCallback) {
      onCompleteCallback({
        skill: 'listening',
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
      ieltsSkill: 'listening',
      examTitle: activeTest ? activeTest.title : 'IELTS Listening Mock',
      examType: 'ielts',
      recCourseId: 'crs-6',
      overallLabel: `Band ${band.toFixed(1)}`,
      overallSub: bandSub,
      scorePct: Math.round((totalCorrect / 40) * 100),
      correctCnt: totalCorrect,
      totalQs: 40,
      skills: { listening: band },
      review: detailedReview
    });

    App.toast(`IELTS Listening yakunlandi! Natija: Band ${band.toFixed(1)} (${totalCorrect}/40)`, 'success');
    renderSummary(savedAttempt, band, bandSub, totalCorrect, partBreakdown, detailedReview);
  }

  function renderSummary(attempt, band, bandSub, totalCorrect, partBreakdown, detailedReview) {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <div style="max-width:940px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="il-sum-back">
            ${App.icon('arrowLeft')} Imtihon kutubxonasiga qaytish
          </button>
          <span class="badge badge-primary">IELTS Academic Listening (40 savol • Band 0–9)</span>
        </div>

        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">✓ Barcha 4 ta Part tekshirildi</span>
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
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 14px;">📊 4 ta Part bo‘yicha natijalar</h2>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;">
            ${partBreakdown
              .map(
                (pb) => `
              <div style="padding:12px 14px;border-radius:12px;background:var(--bg-surface-alt);border:1px solid var(--border-color);display:flex;align-items:center;justify-content:space-between;gap:10px;">
                <strong style="font-size:13px;">${esc(pb.title)}</strong>
                <span class="cefr-w-word-pill ${pb.correct >= 6 ? 'is-ok' : ''}">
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
          <button type="button" class="btn btn-outline" id="il-sum-retry">↻ Qayta topshirish</button>
          <button type="button" class="btn btn-primary" id="il-sum-done">Kutubxonaga qaytish</button>
        </div>
      </div>
    `;

    document.getElementById('il-sum-back')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('il-sum-done')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('il-sum-retry')?.addEventListener('click', () => {
      launch(mountContainer, 0, onExitCallback);
    });
  }

  function renderPreCheck() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-precheck-shell">
        <div class="cefr-precheck-card">
          <div class="cefr-precheck-icon">🎧</div>
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">IELTS ACADEMIC • LISTENING</div>
          <h1 class="cefr-precheck-title">${esc(activeTest.shortTitle)}</h1>
          <p class="cefr-precheck-sub">
            Imtihonni boshlashdan oldin karnay yoki quloqchiningizni tekshirib oling.
          </p>

          <div class="cefr-precheck-facts">
            <div><strong>4 ta Part</strong><span>40 ta savol</span></div>
            <div><strong>32 daqiqa</strong><span>30 + 2 daq tekshirish</span></div>
            <div><strong>1 marta</strong><span>Audio faqat 1×</span></div>
          </div>

          <div class="cefr-hw-box">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;">
              <div>
                <strong style="font-size:14px;color:#111827;display:block;">🔊 Karnay / Quloqchinni tekshirish</strong>
                <span id="ielts-l-hw-status" style="font-size:12px;color:#78716C;">
                  Sinov ovozini eshitib, aniqligini tasdiqlang
                </span>
              </div>
              <button type="button" class="btn btn-outline btn-sm" id="ielts-l-test-speaker-btn">
                ▶ Ovozni sinab ko‘rish
              </button>
            </div>
          </div>

          <ul class="cefr-precheck-rules">
            <li>IELTS qoidasiga ko‘ra har bir Part audiosi <strong>FAQAT 1 MARTA</strong> qo‘yib beriladi.</li>
            <li>Part 1 (Forma), Part 2 (MCQ + Xarita), Part 3 (Akademik dialog), Part 4 (Ma’ruza).</li>
          </ul>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="ielts-l-pre-cancel">← Orqaga</button>
            <button type="button" class="btn cefr-w-submit-btn" id="ielts-l-pre-start">Imtihonni boshlash →</button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('ielts-l-test-speaker-btn')?.addEventListener('click', () => {
      const statusEl = document.getElementById('ielts-l-hw-status');
      const btn = document.getElementById('ielts-l-test-speaker-btn');
      stopTTS();
      playChime(820, 180);
      if (statusEl) {
        statusEl.textContent = '✓ Sinov ovozi ijro etilmoqda — ovoz tiniq eshitilyaptimi?';
        statusEl.style.color = '#174D3A';
      }
      if (btn) btn.textContent = '↻ Qayta sinash';
      if (window.speechSynthesis) {
        try {
          const u = new SpeechSynthesisUtterance(
            'This is a sound check for your IELTS Listening test. If you hear this clearly, click Start Exam.'
          );
          u.lang = 'en-GB';
          u.rate = 0.96;
          window.speechSynthesis.speak(u);
        } catch (e) {}
      }
    });

    document.getElementById('ielts-l-pre-cancel')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('ielts-l-pre-start')?.addEventListener('click', () => {
      stopTTS();
      renderStage();
      startPartAudio(0);
      examTimerId = setInterval(() => {
        remainingSec -= 1;
        updateTimerDOM();
        if (remainingSec <= 0) {
          cleanupAll();
          App.toast('32 daqiqa vaqt tugadi! IELTS Listening javoblaringiz avtomatik tekshirildi.', 'warning');
          finishIeltsListening();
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
    activeTest = IELTS_LISTENING_TESTS[testIndex % IELTS_LISTENING_TESTS.length];
    viewPartIdx = 0;
    audioPartIdx = 0;
    audioState = 'playing';
    audioProgressPct = 0;
    remainingSec = TOTAL_SECONDS;
    answers = {};
    renderPreCheck();
  }

  App.ieltsListening = { launch, cleanupAll };
})(window.EduSphere = window.EduSphere || {});
