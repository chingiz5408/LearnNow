/* ============================================================================
   EDUSPHERE — RASMIY CEFR (MULTILEVEL) LISTENING SIMULYATORI
   O'zbekiston CEFR Listening rasmiy standarti (6 ta Part, 40 ta savol, 40 daq):
   • Part 1 (Q1–8):   Short Utterances / Mini-dialogues (MCQ A, B, C)
   • Part 2 (Q9–14):  Form / Note Gap-Fill (ONE WORD AND/OR A NUMBER)
   • Part 3 (Q15–20): Speaker Matching (6 Speakers → A–H)
   • Part 4 (Q21–26): Map / Plan Labelling (Inline SVG Map A–H)
   • Part 5 (Q27–34): Extended Extracts (4 Extracts × 2 MCQ A, B, C)
   • Part 6 (Q35–40): Academic Lecture Note Completion (ONE WORD ONLY)
   • Audio nazorati: O'quvchi audioni to'xtata/pauza qila olmaydi; har bir Part
     audiosi avtomatik 2 martadan qo'yib beriladi (1-tinglash / 2 -> 2-tinglash / 2).
   • To'liq oyna (full-viewport), 40:00 doiraviy taymer (#174D3A -> oxirgi 5 daq sariq).
   ============================================================================ */

(function (App) {
  'use strict';

  const CEFR_LISTENING_TESTS = [
    {
      id: 'cefr-l-1',
      shortTitle: 'Test 1 • Multilevel Listening',
      title: 'CEFR Listening — Test 1 (40 savol)',
      parts: [
        /* ---------------- PART 1: Q1-8 (8 MCQ) ---------------- */
        {
          num: 1,
          title: 'Part 1 — Short Utterances',
          instruction:
            'You will hear 8 short sentences or mini-dialogues. Choose the best answer (A, B, or C) for each question. You will hear the recording TWICE.',
          type: 'mcq',
          audioDurationSec: 46,
          audioScript:
            'Part One. Questions one to eight. Question one. Excuse me, does this bus go to the central railway station? No, you need bus number forty-two from across the street. Question two. Would you like me to help you carry those heavy boxes upstairs? That would be wonderful, thank you so much! Question three. Have you seen my umbrella anywhere? I thought I left it by the door. Oh, I put it in the hallway cupboard so it would dry. Question four. What time does the museum close on Sundays? Usually at six, but today there is a special evening exhibition until eight. Question five. Did you enjoy the Italian restaurant last night? The pasta was delicious, though we had to wait thirty minutes for a table. Question six. I am afraid I cannot attend Friday morning meeting because of a dentist appointment. No problem, I will send you the summary notes afterwards. Question seven. How are you getting to the airport tomorrow? My brother offered to drive me since the train is under repair. Question eight. Could you turn down the music a little bit? I am trying to finish my essay. Sorry about that, I will put my headphones on right away.',
          questions: [
            {
              q: 1,
              prompt: 'What does the speaker advise the passenger to do?',
              options: [
                'Stay on the current bus until the station',
                'Take bus number 42 from the opposite side',
                'Walk to the central railway station'
              ],
              answer: 1
            },
            {
              q: 2,
              prompt: 'How does the second speaker react to the offer?',
              options: [
                'Politely refuses because the boxes are light',
                'Asks to leave the boxes downstairs',
                'Gratefully accepts the help'
              ],
              answer: 2
            },
            {
              q: 3,
              prompt: 'Where is the umbrella now?',
              options: [
                'Inside the hallway cupboard',
                'Right next to the front door',
                'Outside on the balcony'
              ],
              answer: 0
            },
            {
              q: 4,
              prompt: 'When does the museum close today?',
              options: ['At 6:00 PM', 'At 7:00 PM', 'At 8:00 PM'],
              answer: 2
            },
            {
              q: 5,
              prompt: 'What was the only negative thing about the restaurant?',
              options: [
                'The pasta was too salty',
                'Waiting half an hour for a table',
                'The waiters were unfriendly'
              ],
              answer: 1
            },
            {
              q: 6,
              prompt: 'Why will the speaker miss Friday’s meeting?',
              options: [
                'They have a dentist appointment',
                'They are travelling abroad',
                'They have to write summary notes'
              ],
              answer: 0
            },
            {
              q: 7,
              prompt: 'How will the person travel to the airport tomorrow?',
              options: ['By train', 'By taxi', 'By car with their brother'],
              answer: 2
            },
            {
              q: 8,
              prompt: 'What will the second speaker do next?',
              options: [
                'Turn off the computer',
                'Wear headphones while listening',
                'Move to another room'
              ],
              answer: 1
            }
          ]
        },

        /* ---------------- PART 2: Q9-14 (6 GAP FILL) ---------------- */
        {
          num: 2,
          title: 'Part 2 — Form Completion',
          instruction:
            'You will hear an announcement about a weekend Botanical Garden Tour. Write ONE WORD AND/OR A NUMBER for each gap (9–14). You will hear the recording TWICE.',
          type: 'gapfill',
          audioDurationSec: 44,
          audioScript:
            'Part Two. Questions nine to fourteen. Welcome everyone to the Tashkent Botanical Garden Autumn Guided Tour! Our tour takes place every Saturday morning, starting promptly at nine thirty from the East Gate. The regular adult ticket costs twenty-five thousand soums, while university students pay only fifteen thousand soums upon showing their student card. During the two-hour walk, our senior botanist, Mr. Karimov, will introduce over forty rare species of trees, including Japanese maple and ancient oak. Halfway through the tour, we will stop at the Greenhouse Pavilion where visitors can enjoy complimentary green tea and local honey. Please remember to wear comfortable walking shoes and bring a reusable bottle, as plastic cups are not sold inside the park. To reserve your place, send a message to our Telegram channel or call our office before Friday afternoon.',
          contextHeading: 'TASHKENT BOTANICAL GARDEN — AUTUMN GUIDED TOUR',
          rows: [
            { q: 9, before: 'Tour day: Every', after: 'morning.', accepted: ['saturday'] },
            { q: 10, before: 'Meeting point: The', after: 'Gate at 09:30.', accepted: ['east'] },
            { q: 11, before: 'Student ticket price:', after: 'thousand soums.', accepted: ['15', 'fifteen'] },
            { q: 12, before: 'Guide’s surname: Mr.', after: '(senior botanist).', accepted: ['karimov'] },
            { q: 13, before: 'Refreshment stop: The', after: 'Pavilion (free tea & honey).', accepted: ['greenhouse'] },
            { q: 14, before: 'Visitors should bring a reusable', after: '.', accepted: ['bottle'] }
          ]
        },

        /* ---------------- PART 3: Q15-20 (6 SPEAKER MATCHING) ---------------- */
        {
          num: 3,
          title: 'Part 3 — Speaker Matching',
          instruction:
            'You will hear 6 people talking about learning a foreign language. Match each speaker (15–20) with the statement (A–H) that best describes them. There are TWO extra letters you do not need.',
          type: 'matching',
          audioDurationSec: 52,
          audioScript:
            'Part Three. Questions fifteen to twenty. Speaker One: I started learning German three years ago because I wanted to apply for a master degree in Munich. Passing the B2 exam completely changed my academic path. Speaker Two: Honestly, I never enjoyed textbooks. What helped me most was watching Korean dramas every evening and repeating dialogues out loud until my pronunciation sounded natural. Speaker Three: At first I was terrified of making grammar mistakes in front of others. Joining a weekly speaking club taught me that fluency matters much more than perfection. Speaker Four: My company recently opened a branch in Dubai, so my manager offered to sponsor Arabic classes for staff who deal with international clients. Speaker Five: I travel solo every summer, and I believe learning even basic phrases shows respect to local people and makes every journey far more meaningful. Speaker Six: I use a flashcard app on the metro for twenty minutes every morning. Small daily habits work much better for me than cramming once a week.',
          optionsList: [
            { letter: 'A', text: 'Learns mainly by watching films and mimicking speech' },
            { letter: 'B', text: 'Needed the language to study at a foreign university' },
            { letter: 'C', text: 'Finds short daily mobile practice the most effective' },
            { letter: 'D', text: 'Was encouraged to learn by their employer for work' },
            { letter: 'E', text: 'Overcame the fear of speaking through a group club' },
            { letter: 'F', text: 'Learns languages to connect with locals while travelling' },
            { letter: 'G', text: 'Prefers hiring a private native tutor at home' },
            { letter: 'H', text: 'Stopped learning because the grammar was too hard' }
          ],
          questions: [
            { q: 15, label: 'Speaker 1', answer: 'B' },
            { q: 16, label: 'Speaker 2', answer: 'A' },
            { q: 17, label: 'Speaker 3', answer: 'E' },
            { q: 18, label: 'Speaker 4', answer: 'D' },
            { q: 19, label: 'Speaker 5', answer: 'F' },
            { q: 20, label: 'Speaker 6', answer: 'C' }
          ]
        },

        /* ---------------- PART 4: Q21-26 (6 MAP LABELLING — YO'NALISH BO'YICHA TOPISH) ---------------- */
        {
          num: 4,
          title: 'Part 4 — Map Labelling',
          instruction:
            'You will hear a campus coordinator explaining the layout of the EduSphere Language Center. Listen to the directions and match each place (21–26) to the correct letter (A–H) on the map.',
          type: 'map',
          audioDurationSec: 52,
          audioScript:
            'Part Four. Questions twenty-one to twenty-six. Welcome to the EduSphere Language Center! Let me guide you through our floor plan. As you walk in through the Main Entrance at the bottom, you will see the Reception Desk straight ahead. If you turn immediately left into the bottom-left corner, you will find our Student Cafe, where you can grab coffee between lessons. Walking north up the left corridor, directly above the cafe, is the Audio Library, equipped with forty listening booths. Now, going back to the entrance and turning right into the bottom-right corner room, that is our Speaking Club Lounge. From the Reception Desk, if you walk straight north past the green Courtyard in the middle, the large room in the top-left corner is our Main Exam Hall where official mock tests are held. Opposite it, in the top-right corner of the building, is the Teachers Office. Finally, right in the top center—directly between the Main Exam Hall and the Teachers Office—you will see the Computer Lab.',
          letters: ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'],
          questions: [
            { q: 21, label: 'Student Café', answer: 'C' },
            { q: 22, label: 'Audio Library', answer: 'F' },
            { q: 23, label: 'Speaking Club Lounge', answer: 'A' },
            { q: 24, label: 'Main Exam Hall', answer: 'E' },
            { q: 25, label: 'Teachers’ Office', answer: 'B' },
            { q: 26, label: 'Computer Lab', answer: 'H' }
          ]
        },

        /* ---------------- PART 5: Q27-34 (8 MCQ - 4 EXTRACTS) ---------------- */
        {
          num: 5,
          title: 'Part 5 — Extended Extracts',
          instruction:
            'You will hear 4 short extracts (2 questions per extract). For questions 27–34, choose the best answer (A, B, or C). You will hear each recording TWICE.',
          type: 'mcq',
          audioDurationSec: 58,
          audioScript:
            'Part Five. Questions twenty-seven to thirty-four. Extract One: A radio interview with a young architect about green buildings. Host: Why are rooftop gardens becoming so popular in modern cities? Architect: Beyond looking attractive, rooftop gardens absorb rainwater and naturally cool down the building in summer, cutting air-conditioning bills by up to twenty percent. Extract Two: Two students discussing an upcoming science exhibition. Student A: Have we finished the poster for our solar car model? Student B: Almost, but the printer ran out of ink, so I emailed the file to the copy shop near the library and we can pick it up at four. Extract Three: A podcast about remote work. Speaker: Many people assume working from home automatically increases productivity. However, our survey of five hundred employees showed that without clear boundaries between work and rest, burnout actually rises within six months. Extract Four: A librarian explaining the new digital archive. Librarian: Starting this Monday, all historical newspapers from nineteen twenty to nineteen eighty can be searched online for free. You only need to log in with your library membership number to download high-resolution pages.',
          questions: [
            {
              q: 27,
              extract: 'Extract 1 — Green Buildings',
              prompt: 'What is one main practical benefit of rooftop gardens?',
              options: [
                'They lower summer cooling costs',
                'They double the building’s rental price',
                'They eliminate the need for elevators'
              ],
              answer: 0
            },
            {
              q: 28,
              extract: 'Extract 1 — Green Buildings',
              prompt: 'By how much can air-conditioning bills be reduced?',
              options: ['Up to 10%', 'Up to 50%', 'Up to 20%'],
              answer: 2
            },
            {
              q: 29,
              extract: 'Extract 2 — Science Exhibition',
              prompt: 'Why couldn’t the students print the poster themselves?',
              options: [
                'The computer crashed',
                'The printer ran out of ink',
                'They forgot the USB drive'
              ],
              answer: 1
            },
            {
              q: 30,
              extract: 'Extract 2 — Science Exhibition',
              prompt: 'When will they collect the printed poster?',
              options: ['At 4:00 PM', 'At 2:00 PM', 'Tomorrow morning'],
              answer: 0
            },
            {
              q: 31,
              extract: 'Extract 3 — Remote Work',
              prompt: 'How many employees took part in the survey?',
              options: ['200', '1,000', '500'],
              answer: 2
            },
            {
              q: 32,
              extract: 'Extract 3 — Remote Work',
              prompt: 'What risk does the speaker highlight about working from home?',
              options: [
                'Higher commuting expenses',
                'Burnout when work and rest are not separated',
                'Lack of internet access'
              ],
              answer: 1
            },
            {
              q: 33,
              extract: 'Extract 4 — Digital Archive',
              prompt: 'Which period of newspapers is now available online?',
              options: ['1920 to 1980', '1900 to 1950', '1980 to 2020'],
              answer: 0
            },
            {
              q: 34,
              extract: 'Extract 4 — Digital Archive',
              prompt: 'What do users need in order to download pages?',
              options: [
                'A credit card payment',
                'Special permission from the director',
                'A library membership number'
              ],
              answer: 2
            }
          ]
        },

        /* ---------------- PART 6: Q35-40 (6 LECTURE NOTE COMPLETION) ---------------- */
        {
          num: 6,
          title: 'Part 6 — Academic Lecture Notes',
          instruction:
            'You will hear part of a university lecture about Silk Road Architecture. Complete the lecture notes below (35–40) using ONE WORD ONLY for each gap.',
          type: 'gapfill',
          audioDurationSec: 48,
          audioScript:
            'Part Six. Questions thirty-five to forty. Today we examine how ancient Silk Road cities like Samarkand and Bukhara designed buildings that survived extreme desert climates for centuries. First, builders relied heavily on baked brick, which stored heat during freezing winter nights and kept interiors remarkably cool in summer. Second, almost every major madrasa was built around a central courtyard featuring a small water pool to increase humidity. Third, the famous turquoise domes were not merely decorative; their curved shape reflected harsh sunlight away from the roof. Inside the walls, clever wind towers captured high breezes and directed fresh air downward into living spaces. Historians also note that caravanserais along trade routes served not only as inns for merchants, but as centers for exchanging mathematics, astronomy, and medicine. Today, modern sustainable architects are studying these traditional techniques to reduce global energy consumption.',
          contextHeading: 'LECTURE NOTES: SILK ROAD ARCHITECTURE & CLIMATE DESIGN',
          rows: [
            { q: 35, before: 'Primary building material used for thermal insulation: baked', after: '.', accepted: ['brick', 'bricks'] },
            { q: 36, before: 'Madrasas were centered around a', after: 'with a water pool.', accepted: ['courtyard'] },
            { q: 37, before: 'Curved turquoise', after: 'helped reflect strong summer sunlight.', accepted: ['domes', 'dome'] },
            { q: 38, before: 'Wind', after: 'channelled cool breezes down into rooms.', accepted: ['towers', 'tower'] },
            { q: 39, before: 'Caravanserais hosted travelling', after: 'and scientific exchange.', accepted: ['merchants', 'merchant'] },
            { q: 40, before: 'Modern architects study these methods to lower', after: 'consumption.', accepted: ['energy'] }
          ]
        }
      ]
    }
  ];

  const TOTAL_SECONDS = 40 * 60; // 40 daqiqa
  const WARN_SECONDS = 5 * 60; // Oxirgi 5 daqiqa sariq

  let mountContainer = null;
  let onExitCallback = null;
  let onCompleteCallback = null;
  let activeTest = null;
  let viewPartIdx = 0; // 0..5 ko'rilayotgan Part
  let audioPartIdx = 0; // 0..5 hozir ijro etilayotgan Part audiosi
  let audioPlayCount = 1; // 1 yoki 2 (har bir Part 2 marta qo'yiladi)
  let audioState = 'playing'; // 'playing' | 'gap' | 'finished_all'
  let audioProgressPct = 0;
  let audioElapsedSec = 0;
  let gapLeftSec = 0;
  let audioVolume = 0.9;

  let remainingSec = TOTAL_SECONDS;
  let examTimerId = null;
  let audioTickId = null;
  let gapTimerId = null;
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

  function playChime(freq = 740, durMs = 180) {
    try {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (!AudioCtx) return;
      const ctx = new AudioCtx();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.value = freq;
      gain.gain.value = 0.08 * audioVolume;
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
    if (audioTickId) {
      clearInterval(audioTickId);
      audioTickId = null;
    }
    if (gapTimerId) {
      clearInterval(gapTimerId);
      gapTimerId = null;
    }
    stopTTS();
  }

  function cleanupAll() {
    if (examTimerId) {
      clearInterval(examTimerId);
      examTimerId = null;
    }
    stopAudioTimers();
    document.body.style.overflow = '';
  }

  /* ========================================================================
     TO'XTATIB BO'LMAYDIGAN AUDIO ENGINE (HAR BIR PART 2 MARTADAN)
     ======================================================================== */
  function startPartAudio(partIdx, playNum) {
    stopAudioTimers();
    if (!activeTest || partIdx >= activeTest.parts.length) {
      audioState = 'finished_all';
      audioProgressPct = 100;
      updateAudioBarDOM();
      return;
    }

    audioPartIdx = partIdx;
    audioPlayCount = playNum;
    audioState = 'playing';
    audioElapsedSec = 0;
    audioProgressPct = 0;

    const part = activeTest.parts[partIdx];
    const dur = part.audioDurationSec || 45;

    playChime(playNum === 1 ? 740 : 880, 160);
    updateAudioBarDOM();

    // Real Web Speech API (en-GB) — o'quvchi pauza qila olmaydi
    if (window.speechSynthesis && part.audioScript) {
      try {
        const utter = new SpeechSynthesisUtterance(part.audioScript);
        utter.lang = 'en-GB';
        utter.rate = 0.96;
        utter.volume = audioVolume;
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
    if (audioPlayCount === 1) {
      // 1-tinglash tugadi -> 4 soniya tanaffus -> avtomatik 2-tinglash!
      audioState = 'gap';
      gapLeftSec = 4;
      updateAudioBarDOM();
      gapTimerId = setInterval(() => {
        gapLeftSec -= 1;
        updateAudioBarDOM();
        if (gapLeftSec <= 0) {
          clearInterval(gapTimerId);
          gapTimerId = null;
          startPartAudio(audioPartIdx, 2);
        }
      }, 1000);
    } else {
      // 2-tinglash ham tugadi -> keyingi Part ga avtomatik o'tamiz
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
            startPartAudio(nextIdx, 1);
          }
        }, 1000);
      } else {
        audioState = 'finished_all';
        audioProgressPct = 100;
        updateAudioBarDOM();
      }
    }
  }

  function updateAudioBarDOM() {
    const statusEl = document.getElementById('cefr-l-audio-status');
    const progEl = document.getElementById('cefr-l-audio-fill');
    const eqEl = document.getElementById('cefr-l-eq');
    if (statusEl) {
      if (audioState === 'finished_all') {
        statusEl.innerHTML = `<strong>✓ Barcha 6 ta Part audiosi 2 martadan qo‘yib berildi</strong> • Javoblaringizni tekshirib yakunlang`;
      } else if (audioState === 'gap') {
        const nextMsg =
          audioPlayCount === 1
            ? `Part ${audioPartIdx + 1} (2-tinglash)`
            : `Part ${audioPartIdx + 2} (1-tinglash)`;
        statusEl.innerHTML = `⏳ <strong>${nextMsg}</strong> ${gapLeftSec} soniyadan keyin boshlanadi...`;
      } else {
        statusEl.innerHTML = `🔊 <strong>Part ${audioPartIdx + 1} audiosi ijro etilmoqda</strong> • <span class="cefr-l-play-badge">${audioPlayCount}-tinglash / 2</span>`;
      }
    }
    if (progEl) {
      progEl.style.width = `${audioProgressPct}%`;
    }
    if (eqEl) {
      eqEl.classList.toggle('is-playing', audioState === 'playing');
    }
  }

  function updateTimerDOM() {
    const timeEl = document.getElementById('cefr-l-timer-text');
    const ringEl = document.getElementById('cefr-l-timer-ring');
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

  function isAnswered(qNum) {
    const val = answers[qNum];
    if (val === undefined || val === null) return false;
    if (typeof val === 'string') return val.trim().length > 0;
    return true;
  }

  function getPartQuestionNums(part) {
    if (part.type === 'gapfill') return part.rows.map((r) => r.q);
    return part.questions.map((q) => q.q);
  }

  function updateNavBadgesDOM() {
    activeTest.parts.forEach((p, idx) => {
      const qNums = getPartQuestionNums(p);
      const done = qNums.filter(isAnswered).length;
      const el = document.querySelector(`[data-l-part-cnt="${idx}"]`);
      if (el) el.textContent = `${done}/${qNums.length}`;
    });
    for (let q = 1; q <= 40; q++) {
      const dot = document.querySelector(`[data-l-qdot="${q}"]`);
      if (dot) dot.classList.toggle('is-answered', isAnswered(q));
    }
    const totalDone = Array.from({ length: 40 }, (_, i) => i + 1).filter(isAnswered).length;
    const totalEl = document.getElementById('cefr-l-total-ans');
    if (totalEl) totalEl.textContent = `${totalDone} / 40 javob`;
  }

  function renderCampusMapSVG() {
    return `
      <svg viewBox="0 0 560 320" class="cefr-l-map-svg" role="img" aria-label="EduSphere Language Center Map">
        <rect x="8" y="8" width="544" height="304" rx="14" fill="#FBF9F4" stroke="#D6CFC2" stroke-width="2"/>
        <!-- Top Row Rooms: E (top-left), H (top-center), B (top-right) -->
        <rect x="24" y="24" width="165" height="90" rx="10" fill="#E8EEFF" stroke="#2456F5" stroke-width="1.5"/>
        <text x="106" y="75" text-anchor="middle" font-size="22" font-weight="800" fill="#2456F5">E</text>
        <rect x="205" y="24" width="150" height="90" rx="10" fill="#E4F5E9" stroke="#174D3A" stroke-width="1.5"/>
        <text x="280" y="75" text-anchor="middle" font-size="22" font-weight="800" fill="#174D3A">H</text>
        <rect x="371" y="24" width="165" height="90" rx="10" fill="#FEF3C7" stroke="#D97706" stroke-width="1.5"/>
        <text x="453" y="75" text-anchor="middle" font-size="22" font-weight="800" fill="#B45309">B</text>

        <!-- Middle Corridor & Courtyard: F (mid-left), G (mid-right) -->
        <rect x="24" y="130" width="130" height="72" rx="10" fill="#F3E8FF" stroke="#7C3AED" stroke-width="1.5"/>
        <text x="89" y="172" text-anchor="middle" font-size="22" font-weight="800" fill="#6D28D9">F</text>

        <rect x="176" y="132" width="208" height="68" rx="12" fill="#ECFDF5" stroke="#6EE7B7" stroke-dasharray="5 4" stroke-width="1.5"/>
        <text x="280" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="#047857">COURTYARD</text>

        <rect x="406" y="130" width="130" height="72" rx="10" fill="#F3F4F6" stroke="#9CA3AF" stroke-width="1.5"/>
        <text x="471" y="172" text-anchor="middle" font-size="22" font-weight="800" fill="#4B5563">G</text>

        <!-- Bottom Row Rooms: C (bottom-left), A (bottom-right) -->
        <rect x="24" y="218" width="130" height="76" rx="10" fill="#FFEDD5" stroke="#EA580C" stroke-width="1.5"/>
        <text x="89" y="262" text-anchor="middle" font-size="22" font-weight="800" fill="#C2410C">C</text>

        <rect x="196" y="222" width="168" height="44" rx="8" fill="#FFFFFF" stroke="#A8A29E" stroke-width="1.5"/>
        <text x="280" y="249" text-anchor="middle" font-size="12" font-weight="800" fill="#44403C">RECEPTION DESK</text>
        <text x="280" y="294" text-anchor="middle" font-size="12" font-weight="800" fill="#174D3A">▲ MAIN ENTRANCE ▲</text>

        <rect x="406" y="218" width="130" height="76" rx="10" fill="#DBEAFE" stroke="#2563EB" stroke-width="1.5"/>
        <text x="471" y="262" text-anchor="middle" font-size="22" font-weight="800" fill="#1D4ED8">A</text>

        <!-- Extra corner label D -->
        <circle cx="385" cy="244" r="14" fill="#F3F4F6" stroke="#9CA3AF"/>
        <text x="385" y="249" text-anchor="middle" font-size="13" font-weight="800" fill="#4B5563">D</text>
      </svg>
    `;
  }

  function renderPartBody(part) {
    const esc = App.utils.escapeHtml;

    if (part.type === 'mcq') {
      let lastExtract = '';
      return `
        <div class="list-stack" style="gap:14px;">
          ${part.questions
            .map((item) => {
              const extBanner =
                item.extract && item.extract !== lastExtract
                  ? `<div class="cefr-l-extract-banner">${esc(item.extract)}</div>`
                  : '';
              if (item.extract) lastExtract = item.extract;
              return `
                ${extBanner}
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
                        data-l-mcq-q="${item.q}"
                        data-l-mcq-idx="${idx}"
                      >
                        <span class="cefr-l-opt-letter">${String.fromCharCode(65 + idx)}</span>
                        <span>${esc(opt)}</span>
                      </button>
                    `
                      )
                      .join('')}
                  </div>
                </article>
              `;
            })
            .join('')}
        </div>
      `;
    }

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
                    data-l-gap-q="${row.q}"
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

    if (part.type === 'matching') {
      return `
        <div class="cefr-l-split-grid">
          <div class="cefr-l-qcard" style="padding:22px;">
            <div class="cefr-eyebrow" style="margin-bottom:12px;">OPTIONS (A – H)</div>
            <div class="list-stack" style="gap:10px;">
              ${part.optionsList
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

          <div class="cefr-l-qcard" style="padding:22px;">
            <div class="cefr-eyebrow" style="margin-bottom:12px;">MATCH EACH SPEAKER</div>
            <div class="list-stack" style="gap:12px;">
              ${part.questions
                .map(
                  (item) => `
                <div class="cefr-l-match-row">
                  <div style="display:flex;align-items:center;gap:10px;">
                    <span class="cefr-l-qnum">${item.q}</span>
                    <strong style="font-size:14px;">${esc(item.label)}</strong>
                  </div>
                  <select class="cefr-l-select" data-l-select-q="${item.q}">
                    <option value="">Tanlang...</option>
                    ${part.optionsList
                      .map(
                        (o) =>
                          `<option value="${o.letter}" ${answers[item.q] === o.letter ? 'selected' : ''}>${o.letter}</option>`
                      )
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

    if (part.type === 'map') {
      return `
        <div class="cefr-l-split-grid">
          <div class="cefr-l-qcard" style="padding:20px;">
            <div class="cefr-eyebrow" style="margin-bottom:10px;">FLOOR PLAN (A – H)</div>
            ${renderCampusMapSVG()}
          </div>

          <div class="cefr-l-qcard" style="padding:22px;">
            <div class="cefr-eyebrow" style="margin-bottom:12px;">LABEL THE PLACES (21 – 26)</div>
            <div class="list-stack" style="gap:12px;">
              ${part.questions
                .map(
                  (item) => `
                <div class="cefr-l-match-row">
                  <div style="display:flex;align-items:center;gap:10px;">
                    <span class="cefr-l-qnum">${item.q}</span>
                    <strong style="font-size:14px;">${esc(item.label)}</strong>
                  </div>
                  <select class="cefr-l-select" data-l-select-q="${item.q}">
                    <option value="">Harf...</option>
                    ${part.letters
                      .map(
                        (lt) =>
                          `<option value="${lt}" ${answers[item.q] === lt ? 'selected' : ''}>${lt}</option>`
                      )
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
        <!-- 1. YUQORI RASMIY PANEL -->
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="cefr-l-exit-btn" title="Imtihondan chiqish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#78716C;text-transform:uppercase;">
                LISTENING • PART ${part.num} / 6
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
                    data-l-part-tab="${idx}"
                  >
                    <span>Part ${p.num}</span>
                    <small data-l-part-cnt="${idx}">${done}/${qNums.length}</small>
                    ${isPlayingPart ? '<i class="cefr-l-live-dot" title="Audio ijro etilmoqda"></i>' : ''}
                  </button>
                `;
              })
              .join('')}
          </div>

          <div style="display:flex;align-items:center;gap:10px;">
            <div class="cefr-w-mini-timer" title="Qolgan umumiy vaqt (40 daqiqa)">
              <svg width="46" height="46" viewBox="0 0 46 46">
                <circle cx="23" cy="23" r="${r}" fill="#FFFFFF" stroke="#EAE4D7" stroke-width="3.5"></circle>
                <circle
                  id="cefr-l-timer-ring"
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
              <span id="cefr-l-timer-text" style="color:${isWarn ? '#CA8A04' : '#111827'};">${formatMMSS(remainingSec)}</span>
            </div>

            <button type="button" class="btn btn-sm cefr-w-submit-btn" id="cefr-l-finish-btn">
              ✓ Yakunlash
            </button>
          </div>
        </header>

        <!-- 2. RASMIY AUDIO PANELI -->
        <div class="cefr-l-audio-strip">
          <div class="cefr-l-audio-inner">
            <div style="display:flex;align-items:center;gap:12px;flex:1;min-width:240px;">
              <div id="cefr-l-eq" class="cefr-l-eq ${audioState === 'playing' ? 'is-playing' : ''}" aria-hidden="true">
                <span></span><span></span><span></span><span></span>
              </div>
              <div style="flex:1;min-width:0;">
                <div id="cefr-l-audio-status" style="font-size:13px;color:#111827;margin-bottom:6px;"></div>
                <div class="cefr-l-audio-track">
                  <div id="cefr-l-audio-fill" class="cefr-l-audio-fill" style="width:${audioProgressPct}%;"></div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 3. ASOSIY SAVOLLAR MAYDONI -->
        <div class="cefr-l-main">
          <div class="cefr-l-part-banner">
            <div>
              <span class="cefr-w-part-pill">Part ${part.num}</span>
              <h2 class="cefr-l-part-title">${esc(part.title)}</h2>
              <p class="cefr-l-part-desc">${esc(part.instruction)}</p>
            </div>
            <span id="cefr-l-total-ans" class="cefr-w-word-pill ${totalDone === 40 ? 'is-ok' : ''}">${totalDone} / 40 javob</span>
          </div>

          ${renderPartBody(part)}

          <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:20px;flex-wrap:wrap;">
            <button type="button" class="btn btn-outline btn-sm" id="cefr-l-prev-part" ${viewPartIdx === 0 ? 'disabled' : ''}>
              ← Oldingi Part
            </button>
            ${
              viewPartIdx < 5
                ? `<button type="button" class="btn btn-primary btn-sm" id="cefr-l-next-part">Part ${viewPartIdx + 2} ga o‘tish →</button>`
                : `<button type="button" class="btn btn-sm cefr-w-submit-btn" id="cefr-l-bottom-finish">✓ Barcha 40 savolni yakunlash</button>`
            }
          </div>
        </div>

        <!-- 4. PASTKI 1–40 SAVOL NAVIGATORI -->
        <footer class="cefr-l-bottom-nav">
          <div class="cefr-l-qdots">
            ${Array.from({ length: 40 }, (_, i) => i + 1)
              .map((qNum) => {
                const pIdx = activeTest.parts.findIndex((p) => getPartQuestionNums(p).includes(qNum));
                const isCurPart = pIdx === viewPartIdx;
                return `
                  <button
                    type="button"
                    class="cefr-l-qdot ${isAnswered(qNum) ? 'is-answered' : ''} ${isCurPart ? 'is-current' : ''}"
                    data-l-qdot="${qNum}"
                    data-l-qpart="${pIdx}"
                  >${qNum}</button>
                `;
              })
              .join('')}
          </div>
        </footer>
      </section>
    `;

    updateAudioBarDOM();

    // Hodisalar
    document.getElementById('cefr-l-exit-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-l-finish-btn')?.addEventListener('click', finishCefrListening);
    document.getElementById('cefr-l-bottom-finish')?.addEventListener('click', finishCefrListening);

    mountContainer.querySelectorAll('[data-l-part-tab]').forEach((btn) => {
      btn.addEventListener('click', () => {
        viewPartIdx = Number(btn.dataset.lPartTab);
        renderStage();
      });
    });

    document.getElementById('cefr-l-prev-part')?.addEventListener('click', () => {
      if (viewPartIdx > 0) {
        viewPartIdx -= 1;
        renderStage();
      }
    });
    document.getElementById('cefr-l-next-part')?.addEventListener('click', () => {
      if (viewPartIdx < activeTest.parts.length - 1) {
        viewPartIdx += 1;
        renderStage();
      }
    });

    mountContainer.querySelectorAll('[data-l-qdot]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const targetPart = Number(btn.dataset.lQpart);
        if (targetPart !== viewPartIdx) {
          viewPartIdx = targetPart;
          renderStage();
        }
      });
    });

    // MCQ javoblar
    mountContainer.querySelectorAll('[data-l-mcq-q]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const q = Number(btn.dataset.lMcqQ);
        const idx = Number(btn.dataset.lMcqIdx);
        answers[q] = idx;
        mountContainer.querySelectorAll(`[data-l-mcq-q="${q}"]`).forEach((b) => {
          b.classList.toggle('selected', Number(b.dataset.lMcqIdx) === idx);
        });
        updateNavBadgesDOM();
      });
    });

    // Gap-fill javoblar
    mountContainer.querySelectorAll('[data-l-gap-q]').forEach((inp) => {
      inp.addEventListener('input', () => {
        const q = Number(inp.dataset.lGapQ);
        answers[q] = inp.value;
        updateNavBadgesDOM();
      });
    });

    // Matching / Map selectlar
    mountContainer.querySelectorAll('[data-l-select-q]').forEach((sel) => {
      sel.addEventListener('change', () => {
        const q = Number(sel.dataset.lSelectQ);
        answers[q] = sel.value;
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

      if (p.type === 'mcq') {
        p.questions.forEach((item) => {
          const picked = answers[item.q];
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            part: p.num,
            section: `Part ${p.num}`,
            prompt: `${item.q}. ${item.prompt}`,
            picked: picked !== undefined ? String.fromCharCode(65 + picked) : '—',
            pickedText: picked !== undefined ? `${String.fromCharCode(65 + picked)}) ${item.options[picked]}` : 'Belgilanmagan',
            correct: String.fromCharCode(65 + item.answer),
            correctText: `${String.fromCharCode(65 + item.answer)}) ${item.options[item.answer]}`,
            ok
          });
        });
      } else if (p.type === 'gapfill') {
        p.rows.forEach((row) => {
          const raw = String(answers[row.q] || '').trim().toLowerCase();
          const ok = raw.length > 0 && row.accepted.includes(raw);
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: row.q,
            part: p.num,
            section: `Part ${p.num}`,
            prompt: `${row.q}. ${row.before} ___ ${row.after}`,
            picked: answers[row.q] ? String(answers[row.q]).trim() : '—',
            pickedText: answers[row.q] ? String(answers[row.q]).trim() : 'Yozilmagan',
            correct: row.accepted[0],
            correctText: row.accepted[0],
            ok
          });
        });
      } else {
        p.questions.forEach((item) => {
          const picked = String(answers[item.q] || '').trim().toUpperCase();
          const ok = picked === item.answer;
          if (ok) { pCorrect++; totalCorrect++; }
          detailedReview.push({
            q: item.q,
            part: p.num,
            section: `Part ${p.num}`,
            prompt: `${item.q}. ${item.label}`,
            picked: picked || '—',
            pickedText: picked || 'Tanlanmagan',
            correct: item.answer,
            correctText: item.answer,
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

  function finishCefrListening() {
    cleanupAll();
    const { totalCorrect, partBreakdown, detailedReview } = gradeTest();
    // 40 savol -> rasmiy 75 ballik CEFR shkalasi
    const pts = Math.round((totalCorrect / 40) * 75);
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
        skill: 'listening',
        pts,
        cefrCode,
        cefrSub,
        correct: totalCorrect,
        total: 40,
        scorePct: Math.round((totalCorrect / 40) * 100)
      });
      return;
    }

    const savedAttempt = App.store.saveExamAttempt({
      examId: 'cefr-level',
      examTitle: activeTest ? activeTest.title : 'CEFR Listening Mock',
      examType: 'cefr',
      recCourseId: cefrCode === 'B2' || cefrCode === 'C1' ? 'crs-6' : 'crs-1',
      overallLabel: `${cefrCode} (${pts} ball)`,
      overallSub: cefrSub,
      scorePct: Math.round((totalCorrect / 40) * 100),
      correctCnt: totalCorrect,
      totalQs: 40,
      skills: {
        listening: Math.round((totalCorrect / 40) * 100)
      },
      review: detailedReview
    });

    App.toast(`CEFR Listening yakunlandi! Natija: ${totalCorrect}/40 (${cefrCode} — ${pts}/75 ball)`, 'success');
    renderSummary(savedAttempt, pts, cefrCode, cefrSub, totalCorrect, partBreakdown, detailedReview);
  }

  function renderSummary(attempt, pts, cefrCode, cefrSub, totalCorrect, partBreakdown, detailedReview) {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <div style="max-width:940px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="cefr-l-sum-back">
            ${App.icon('arrowLeft')} Imtihon kutubxonasiga qaytish
          </button>
          <span class="badge badge-primary">CEFR Multilevel Listening (40 savol • 75 ball)</span>
        </div>

        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">✓ Barcha 6 ta Part tekshirildi</span>
            <h1 style="font-size:var(--text-xl);color:#FFFFFF;margin:0 0 6px;">${esc(activeTest.title)}</h1>
            <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.84);margin:0;">
              ${esc(cefrSub)} • To‘g‘ri javoblar: ${totalCorrect} / 40 (${Math.round((totalCorrect / 40) * 100)}%)
            </p>
          </div>
          <div class="exam-score-circle">
            <strong>${esc(cefrCode)}</strong>
            <span>${pts} / 75 ball</span>
          </div>
        </section>

        <!-- PARTLAR BO'YICHA NATIJA -->
        <section class="card" style="padding:20px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 14px;">📊 6 ta Part bo‘yicha natijalar</h2>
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

        <!-- 40 TA SAVOL JAVOBLAR KALITI -->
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
          <button type="button" class="btn btn-outline" id="cefr-l-sum-retry">↻ Qayta topshirish</button>
          <button type="button" class="btn btn-primary" id="cefr-l-sum-done">Kutubxonaga qaytish</button>
        </div>
      </div>
    `;

    document.getElementById('cefr-l-sum-back')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('cefr-l-sum-done')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('cefr-l-sum-retry')?.addEventListener('click', () => {
      launch(mountContainer, 0, onExitCallback);
    });
  }

  function renderPreCheck() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;
    let soundTested = false;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-precheck-shell">
        <div class="cefr-precheck-card">
          <div class="cefr-precheck-icon">🎧</div>
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">CEFR MULTILEVEL • LISTENING</div>
          <h1 class="cefr-precheck-title">${esc(activeTest.shortTitle)}</h1>
          <p class="cefr-precheck-sub">
            Imtihonni boshlashdan oldin karnay yoki quloqchiningiz to‘g‘ri ishlayotganini tekshirib oling.
          </p>

          <div class="cefr-precheck-facts">
            <div><strong>6 ta Part</strong><span>40 ta savol</span></div>
            <div><strong>40 daqiqa</strong><span>Umumiy vaqt</span></div>
            <div><strong>2 marta</strong><span>Har bir audio</span></div>
          </div>

          <div class="cefr-hw-box">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;">
              <div>
                <strong style="font-size:14px;color:#111827;display:block;">🔊 Karnay / Quloqchinni tekshirish</strong>
                <span id="cefr-l-hw-status" style="font-size:12px;color:#78716C;">
                  Sinov ovozini eshitib, aniqligini tasdiqlang
                </span>
              </div>
              <button type="button" class="btn btn-outline btn-sm" id="cefr-l-test-speaker-btn">
                ▶ Ovozni sinab ko‘rish
              </button>
            </div>
          </div>

          <ul class="cefr-precheck-rules">
            <li>Har bir Part audiosi avtomatik <strong>2 martadan</strong> qo‘yib beriladi.</li>
            <li>Imtihon boshlangach audio to‘xtatilmaydi — barcha savollarni diqqat bilan kuzatib boring.</li>
          </ul>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="cefr-l-pre-cancel">← Orqaga</button>
            <button type="button" class="btn cefr-w-submit-btn" id="cefr-l-pre-start">Imtihonni boshlash →</button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('cefr-l-test-speaker-btn')?.addEventListener('click', () => {
      const statusEl = document.getElementById('cefr-l-hw-status');
      const btn = document.getElementById('cefr-l-test-speaker-btn');
      stopTTS();
      playChime(820, 180);
      soundTested = true;
      if (statusEl) {
        statusEl.textContent = '✓ Sinov ovozi ijro etilmoqda — ovoz tiniq eshitilyaptimi?';
        statusEl.style.color = '#174D3A';
      }
      if (btn) btn.textContent = '↻ Qayta sinash';
      if (window.speechSynthesis) {
        try {
          const u = new SpeechSynthesisUtterance(
            'This is a sound check for your CEFR Listening exam. If you hear this clearly, click Start Exam.'
          );
          u.lang = 'en-GB';
          u.rate = 0.96;
          window.speechSynthesis.speak(u);
        } catch (e) {}
      }
    });

    document.getElementById('cefr-l-pre-cancel')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-l-pre-start')?.addEventListener('click', () => {
      stopTTS();
      renderStage();
      startPartAudio(0, 1);
      examTimerId = setInterval(() => {
        remainingSec -= 1;
        updateTimerDOM();
        if (remainingSec <= 0) {
          cleanupAll();
          App.toast('40 daqiqa vaqt tugadi! Listening javoblaringiz avtomatik tekshirildi.', 'warning');
          finishCefrListening();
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
    activeTest = CEFR_LISTENING_TESTS[testIndex % CEFR_LISTENING_TESTS.length];
    viewPartIdx = 0;
    audioPartIdx = 0;
    audioPlayCount = 1;
    audioState = 'playing';
    audioProgressPct = 0;
    remainingSec = TOTAL_SECONDS;
    answers = {};

    renderPreCheck();
  }

  App.cefrListening = { launch, cleanupAll };
})(window.EduSphere = window.EduSphere || {});
