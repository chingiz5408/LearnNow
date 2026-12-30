/* ==========================================================================
   EduSphere — RASMIY CEFR (MULTILEVEL) SPEAKING IMTIHON SIMULYATORI
   O'zbekiston Milliy Sertifikat / Multilevel CEFR Speaking formati bilan 1:1:
   - Part 1.1: 3 ta shaxsiy savol (5 soniya tayyorlanish -> 30 soniya javob)
   - Part 1.2: 2 ta rasm qiyoslash + 3 ta savol (5 soniya tayyorlanish -> 40 soniya javob)
   - Part 2:   1 ta rasm + 3 ta umumiy savol (60 soniya tayyorlanish -> 120 soniya javob)
   - Part 3:   Mavzu muhokamasi (FOR / AGAINST jadval, 60 soniya -> 120 soniya javob)
   - Web Speech API savol o'qish, Web Audio API "BEEP" signali, real MediaRecorder
     ovoz yozish va doiraviy SVG taymer (Tinglang -> Tayyorlaning -> Gapiring)
   ========================================================================== */

(function (App) {
  const CEFR_SPEAKING_TESTS = [
    {
      id: 'cefr-spk-1',
      title: 'CEFR Speaking — Test 1',
      part11: {
        intro:
          'Part one. In this part, I am going to ask you three short questions about yourself and your interests. And then, you will see some photos and answer some questions about them. You will have 30 seconds to reply to each question. Begin speaking when you hear this sound.',
        questions: [
          'Can you describe the area where you live?',
          'What do you usually enjoy doing in your free time?',
          'Do you prefer spending weekends with friends or with your family? Why?'
        ]
      },
      part12: {
        intro:
          'Now, look at the two photographs on the screen. I am going to ask you three questions about them. You will have 5 seconds to prepare and 40 seconds to answer each question.',
        photos: ['assets/cefr/study-alone.jpg', 'assets/cefr/study-group.jpg'],
        questions: [
          'Describe what you see in these two pictures and compare the two ways of studying.',
          'What are the advantages of studying on your own?',
          'Why do many students learn better in a group?'
        ]
      },
      part2: {
        intro:
          'Part two. In this part, you will see a photograph and three questions on the screen. You have one minute to prepare and two minutes to speak. Try to answer all three questions together.',
        photo: 'assets/cefr/ambitious-goal.jpg',
        questions: [
          'Describe an ambitious goal that you set for yourself.',
          'How did it affect your personal and your professional life?',
          'Are there any drawbacks to being a very ambitious person?'
        ]
      },
      part3: {
        intro:
          'Part three. Final section of the CEFR speaking exam. In this part, you are going to speak on a topic for two minutes. You can see the topic on the screen and two lists of points related to the topic. Choose two items from each list and give a balanced argument. You have one minute to prepare and two minutes to speak. Begin speaking when you hear this sound.',
        topic: 'Handwriting should still be taught in schools.',
        forPoints: [
          'writing by hand helps children remember what they learn',
          'develops fine motor control and concentration',
          'pen and paper always work, with no battery or signal'
        ],
        againstPoints: [
          'almost all adult work is now done on a keyboard',
          'those hours could be spent on digital skills instead',
          'typing is faster and far easier for everyone to read'
        ]
      }
    },
    {
      id: 'cefr-spk-2',
      title: 'CEFR Speaking — Test 2',
      part11: {
        intro:
          'Part one. In this part, I am going to ask you three short questions about yourself and your daily routine. You will have 30 seconds to reply to each question. Begin speaking when you hear this sound.',
        questions: [
          'What is your favourite meal of the day and why?',
          'How often do you go shopping for fresh food?',
          'What kind of transport do you use most often in your city?'
        ]
      },
      part12: {
        intro:
          'Now, look at the two photographs on the screen. I am going to ask you three questions about them. You will have 5 seconds to prepare and 40 seconds to answer each question.',
        photos: ['assets/practice/test-1.jpg', 'assets/practice/test-2.jpg'],
        questions: [
          'Compare what the people are doing in these two pictures.',
          'Do you prefer eating home-cooked meals or buying ready-made food?',
          'Why are local farmers markets becoming popular again?'
        ]
      },
      part2: {
        intro:
          'Part two. Look at the photograph and three questions on the screen. You have one minute to prepare and two minutes to speak. Answer all three questions together.',
        photo: 'assets/practice/test-3.jpg',
        questions: [
          'Describe a memorable journey you have taken recently.',
          'Who did you travel with and what made the trip special?',
          'How does travelling help people broaden their horizons?'
        ]
      },
      part3: {
        intro:
          'Part three. Final section of the CEFR speaking exam. Speak on the topic for two minutes using points from both lists to give a balanced argument. You have one minute to prepare and two minutes to speak.',
        topic: 'Electric cars should completely replace petrol cars.',
        forPoints: [
          'zero tailpipe emissions reduce urban air pollution',
          'much lower fuel and maintenance costs over time',
          'quieter engines create calmer, healthier city streets'
        ],
        againstPoints: [
          'high upfront purchase price for average families',
          'charging stations are still limited outside big cities',
          'battery production and recycling have environmental costs'
        ]
      }
    },
    {
      id: 'cefr-spk-3',
      title: 'CEFR Speaking — Test 3',
      part11: {
        intro:
          'Part one. In this part, I am going to ask you three short questions about your studies and future plans. You will have 30 seconds to reply to each question. Begin speaking when you hear this sound.',
        questions: [
          'Why did you decide to learn English?',
          'What is the most challenging part of learning a foreign language for you?',
          'Where would you like to live or work in five years?'
        ]
      },
      part12: {
        intro:
          'Now, look at the two photographs on the screen. You will have 5 seconds to prepare and 40 seconds to answer each question.',
        photos: ['assets/cefr/study-alone.jpg', 'assets/practice/test-3.jpg'],
        questions: [
          'Describe and compare the environments shown in these two photos.',
          'How important is it to balance work or study with travel and rest?',
          'What helps you stay focused when you have an important deadline?'
        ]
      },
      part2: {
        intro:
          'Part two. Look at the photograph and three questions on the screen. You have one minute to prepare and two minutes to speak.',
        photo: 'assets/cefr/study-group.jpg',
        questions: [
          'Describe a time when you worked successfully in a team.',
          'What role did you play and what challenges did the group face?',
          'What qualities make someone a great team leader?'
        ]
      },
      part3: {
        intro:
          'Part three. Final section of the CEFR speaking exam. Give a balanced two-minute argument using points from both lists. You have one minute to prepare and two minutes to speak.',
        topic: 'Working from home should become the standard for office jobs.',
        forPoints: [
          'saves hours of daily commuting time and transport costs',
          'allows flexible schedules and better work-life balance',
          'companies can hire talented people from any region'
        ],
        againstPoints: [
          'reduces spontaneous teamwork and mentorship for juniors',
          'can cause social isolation and blurred work-home boundaries',
          'depends heavily on stable home internet and quiet workspace'
        ]
      }
    }
  ];

  // Imtihon bosqichlari ketma-ketligi
  let activeTest = null;
  let steps = [];
  let stepIndex = 0;
  let phase = 'listen'; // 'listen' | 'prepare' | 'speak'
  let phaseTotalSec = 0;
  let phaseLeftSec = 0;
  let timerId = null;
  let listenTimeoutId = null;
  let lastSavedNote = '';
  let recordings = []; // { part, label, prompt, durationSec, audioUrl }
  let onExitCallback = null;
  let onCompleteCallback = null;
  let mountContainer = null;

  // Audio yozib olish holati
  let mediaRecorder = null;
  let mediaStream = null;
  let audioChunks = [];
  let speakStartedAt = 0;
  let playingRecIdx = null;
  let playingRecAudio = null;

  function formatTimer(sec) {
    const s = Math.max(0, Math.floor(Number(sec) || 0));
    const m = Math.floor(s / 60);
    const rem = s % 60;
    return `${m}:${String(rem).padStart(2, '0')}`;
  }

  function playBeep(freq = 880, durMs = 190) {
    try {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (!AudioCtx) return;
      const ctx = new AudioCtx();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.value = freq;
      gain.gain.setValueAtTime(0.14, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + durMs / 1000);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + durMs / 1000);
      setTimeout(() => {
        try { ctx.close(); } catch (e) {}
      }, durMs + 120);
    } catch (e) {}
  }

  function stopTTS() {
    if (listenTimeoutId) {
      clearTimeout(listenTimeoutId);
      listenTimeoutId = null;
    }
    if (window.speechSynthesis) {
      try { window.speechSynthesis.cancel(); } catch (e) {}
    }
  }

  function stopTimer() {
    if (timerId) {
      clearInterval(timerId);
      timerId = null;
    }
  }

  function stopMicStream() {
    if (mediaStream) {
      try { mediaStream.getTracks().forEach((t) => t.stop()); } catch (e) {}
      mediaStream = null;
    }
    mediaRecorder = null;
  }

  function cleanupAll() {
    stopTimer();
    stopTTS();
    if (mediaRecorder && mediaRecorder.state !== 'inactive') {
      try { mediaRecorder.stop(); } catch (e) {}
    }
    stopMicStream();
    if (playingRecAudio) {
      try { playingRecAudio.pause(); } catch (e) {}
      playingRecAudio = null;
    }
    playingRecIdx = null;
    document.body.style.overflow = '';
  }

  function buildSteps(test) {
    const list = [];
    // Part 1.1
    list.push({
      kind: 'intro',
      part: '1.1',
      eyebrow: 'KIRISH',
      heading: 'Part 1.1',
      text: test.part11.intro,
      ttsText: test.part11.intro
    });
    test.part11.questions.forEach((q, idx) => {
      list.push({
        kind: 'q11',
        part: '1.1',
        qNum: idx + 1,
        qTotal: test.part11.questions.length,
        eyebrow: `SAVOL ${idx + 1} / ${test.part11.questions.length}`,
        question: q,
        prepSec: 5,
        speakSec: 30,
        ttsText: q
      });
    });

    // Part 1.2
    list.push({
      kind: 'intro',
      part: '1.2',
      eyebrow: 'KIRISH',
      heading: 'Part 1.2',
      text: test.part12.intro,
      ttsText: test.part12.intro
    });
    test.part12.questions.forEach((q, idx) => {
      list.push({
        kind: 'q12',
        part: '1.2',
        qNum: idx + 1,
        qTotal: test.part12.questions.length,
        eyebrow: `SAVOL ${idx + 1} / ${test.part12.questions.length}`,
        photos: test.part12.photos,
        question: q,
        prepSec: 5,
        speakSec: 40,
        ttsText: q
      });
    });

    // Part 2
    list.push({
      kind: 'intro',
      part: '2',
      eyebrow: 'KIRISH',
      heading: 'Part 2',
      text: test.part2.intro,
      ttsText: test.part2.intro
    });
    list.push({
      kind: 'q2',
      part: '2',
      qNum: 1,
      qTotal: 1,
      eyebrow: 'SAVOL 1 / 1',
      photo: test.part2.photo,
      questions: test.part2.questions,
      prepSec: 60,
      speakSec: 120,
      ttsText: test.part2.questions.join(' ')
    });

    // Part 3
    list.push({
      kind: 'intro',
      part: '3',
      eyebrow: 'KIRISH',
      heading: 'Part 3',
      text: test.part3.intro,
      ttsText: test.part3.intro
    });
    list.push({
      kind: 'q3',
      part: '3',
      qNum: 1,
      qTotal: 1,
      eyebrow: 'SAVOL 1 / 1',
      topic: test.part3.topic,
      forPoints: test.part3.forPoints,
      againstPoints: test.part3.againstPoints,
      prepSec: 60,
      speakSec: 120,
      ttsText: `${test.part3.topic} Choose two items from each list and give a balanced argument.`
    });

    return list;
  }

  function speakPromptThen(text, onDone) {
    stopTTS();
    if (window.speechSynthesis && text) {
      let finished = false;
      const doneOnce = () => {
        if (finished) return;
        finished = true;
        if (listenTimeoutId) {
          clearTimeout(listenTimeoutId);
          listenTimeoutId = null;
        }
        onDone();
      };
      const utter = new SpeechSynthesisUtterance(text);
      utter.lang = 'en-GB';
      utter.rate = 0.96;
      utter.onend = doneOnce;
      utter.onerror = doneOnce;
      window.speechSynthesis.speak(utter);
      // Xavfsizlik taymeri (agar brauzer TTS onend chaqirmasa)
      const fallbackMs = Math.min(18000, Math.max(3200, text.length * 68));
      listenTimeoutId = setTimeout(doneOnce, fallbackMs);
    } else {
      listenTimeoutId = setTimeout(onDone, 2400);
    }
  }

  function runCurrentStep() {
    stopTimer();
    stopTTS();
    const step = steps[stepIndex];
    if (!step) {
      finishCefrSpeaking();
      return;
    }

    phase = 'listen';
    phaseTotalSec = 0;
    phaseLeftSec = 0;
    renderStage();

    speakPromptThen(step.ttsText, () => {
      if (steps[stepIndex] !== step) return;
      if (step.kind === 'intro') {
        playBeep(760, 140);
        stepIndex += 1;
        runCurrentStep();
      } else {
        startPreparePhase(step);
      }
    });
  }

  function startPreparePhase(step) {
    stopTimer();
    stopTTS();
    phase = 'prepare';
    phaseTotalSec = step.prepSec || 5;
    phaseLeftSec = phaseTotalSec;
    renderStage();

    timerId = setInterval(() => {
      phaseLeftSec -= 1;
      updateRingDOM();
      if (phaseLeftSec <= 0) {
        stopTimer();
        startSpeakPhase(step);
      }
    }, 1000);
  }

  async function startSpeakPhase(step) {
    stopTimer();
    stopTTS();
    playBeep(920, 210);
    phase = 'speak';
    phaseTotalSec = step.speakSec || 30;
    phaseLeftSec = phaseTotalSec;
    speakStartedAt = Date.now();
    audioChunks = [];

    try {
      if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder) {
        mediaStream = await navigator.mediaDevices.getUserMedia({ audio: true });
        mediaRecorder = new MediaRecorder(mediaStream);
        mediaRecorder.ondataavailable = (e) => {
          if (e.data && e.data.size > 0) audioChunks.push(e.data);
        };
        mediaRecorder.start();
      }
    } catch (e) {
      // Mikrofon ruxsati bo'lmasa ham simulyator to'liq ishlaydi
    }

    renderStage();

    timerId = setInterval(() => {
      phaseLeftSec -= 1;
      updateRingDOM();
      if (phaseLeftSec <= 0) {
        stopTimer();
        completeSpeakPhase(step);
      }
    }, 1000);
  }

  function completeSpeakPhase(step) {
    stopTimer();
    const elapsedSec = Math.max(1, Math.round((Date.now() - speakStartedAt) / 1000));
    const promptText = step.question || step.topic || (step.questions && step.questions[0]) || '';
    const label = `Part ${step.part}${step.qTotal > 1 ? ` — Savol ${step.qNum}` : ''}`;

    const finalizeAndAdvance = (audioUrl) => {
      recordings.push({
        part: step.part,
        label,
        prompt: promptText,
        durationSec: elapsedSec,
        audioUrl: audioUrl || ''
      });
      lastSavedNote = `${step.qNum || 1}-savol javobi saqlandi ✓`;
      stopMicStream();
      stepIndex += 1;
      runCurrentStep();
    };

    if (mediaRecorder && mediaRecorder.state !== 'inactive') {
      const rec = mediaRecorder;
      rec.onstop = () => {
        try {
          const blob = new Blob(audioChunks, { type: rec.mimeType || 'audio/webm' });
          const url = URL.createObjectURL(blob);
          finalizeAndAdvance(url);
        } catch (e) {
          finalizeAndAdvance('');
        }
      };
      try { rec.stop(); } catch (e) { finalizeAndAdvance(''); }
    } else {
      finalizeAndAdvance('');
    }
  }

  function getRingColor() {
    if (phase === 'listen') return '#174D3A';
    if (phaseTotalSec > 5 && phaseLeftSec > 0 && phaseLeftSec <= 5) return '#EAB308';
    return '#174D3A';
  }

  function updateRingDOM() {
    const timeEl = document.getElementById('cefr-ring-time');
    const ringColor = getRingColor();
    const isWarn = phase !== 'listen' && phaseTotalSec > 5 && phaseLeftSec > 0 && phaseLeftSec <= 5;
    if (timeEl) {
      timeEl.textContent = phase === 'listen' ? (steps[stepIndex]?.kind === 'intro' ? '0:00' : '--') : formatTimer(phaseLeftSec);
      timeEl.style.color = isWarn ? '#CA8A04' : '#111827';
    }
    const circle = document.getElementById('cefr-ring-progress');
    if (circle && phaseTotalSec > 0) {
      const r = 74;
      const circ = 2 * Math.PI * r;
      const frac = Math.max(0, Math.min(1, phaseLeftSec / phaseTotalSec));
      circle.style.strokeDashoffset = String(circ * (1 - frac));
      circle.setAttribute('stroke', ringColor);
    }
  }

  function renderStage() {
    if (!mountContainer) return;
    const esc = App.utils.escapeHtml;
    const step = steps[stepIndex];
    if (!step) return;

    const partsOrder = ['1.1', '1.2', '2', '3'];
    const currentPartIdx = partsOrder.indexOf(step.part);
    const overallPct = Math.round(((stepIndex + 1) / steps.length) * 100);

    const r = 74;
    const circ = 2 * Math.PI * r;
    const frac = phaseTotalSec > 0 ? Math.max(0, Math.min(1, phaseLeftSec / phaseTotalSec)) : 0;
    const dashOffset = phase === 'listen' ? circ : circ * (1 - frac);
    const ringColor = getRingColor();
    const isWarn = phase !== 'listen' && phaseTotalSec > 5 && phaseLeftSec > 0 && phaseLeftSec <= 5;

    let leftCardHtml = '';
    if (step.kind === 'intro') {
      leftCardHtml = `
        <div class="cefr-eyebrow">${esc(step.eyebrow)}</div>
        <h1 class="cefr-serif-title" style="margin-bottom:16px;">${esc(step.heading)}</h1>
        <p class="cefr-intro-text">${esc(step.text)}</p>
      `;
    } else if (step.kind === 'q11') {
      leftCardHtml = `
        <div class="cefr-eyebrow">${esc(step.eyebrow)}</div>
        <h1 class="cefr-serif-title">${esc(step.question)}</h1>
      `;
    } else if (step.kind === 'q12') {
      leftCardHtml = `
        <div class="cefr-eyebrow">${esc(step.eyebrow)}</div>
        <div class="cefr-two-photos">
          ${step.photos
            .map(
              (src, i) => `<img src="${esc(src)}" alt="Picture ${i + 1}" class="cefr-photo-img">`
            )
            .join('')}
        </div>
        <h1 class="cefr-serif-title" style="margin-top:18px;">${esc(step.question)}</h1>
      `;
    } else if (step.kind === 'q2') {
      leftCardHtml = `
        <div class="cefr-eyebrow">${esc(step.eyebrow)}</div>
        <div class="cefr-single-photo-wrap">
          <img src="${esc(step.photo)}" alt="Part 2 Photo" class="cefr-single-photo-img">
        </div>
        <div class="cefr-part2-qs">
          ${step.questions
            .map((q) => `<div class="cefr-serif-q">${esc(q)}</div>`)
            .join('')}
        </div>
      `;
    } else if (step.kind === 'q3') {
      leftCardHtml = `
        <div class="cefr-eyebrow">${esc(step.eyebrow)}</div>
        <h1 class="cefr-serif-title" style="margin-bottom:20px;">${esc(step.topic)}</h1>
        <div class="cefr-debate-table-wrap">
          <table class="cefr-debate-table">
            <thead>
              <tr>
                <th>FOR</th>
                <th>AGAINST</th>
              </tr>
            </thead>
            <tbody>
              ${[0, 1, 2]
                .map(
                  (i) => `
                <tr>
                  <td>${esc(step.forPoints[i] || '')}</td>
                  <td>${esc(step.againstPoints[i] || '')}</td>
                </tr>
              `
                )
                .join('')}
            </tbody>
          </table>
        </div>
      `;
    }

    const listenDone = phase === 'prepare' || phase === 'speak';

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell">
        <!-- 1. YUQORI RASMIY PANEL -->
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="cefr-exit-btn" title="Imtihondan chiqish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#78716C;text-transform:uppercase;">
                SPEAKING • PART ${esc(step.part)}
              </div>
              <div style="font-size:15px;font-weight:800;color:#111827;">CEFR Speaking</div>
            </div>
          </div>

          <div class="cefr-part-pills">
            ${partsOrder
              .map((p, idx) => {
                const isDone = idx < currentPartIdx;
                const isAct = idx === currentPartIdx;
                let pillLabel = p;
                if (isDone) pillLabel = `${p} ✓`;
                else if (isAct && step.qNum) pillLabel = `${p} <small>${step.qNum}/${step.qTotal}</small>`;
                return `<span class="cefr-part-pill ${isDone ? 'done' : isAct ? 'active' : ''}">${pillLabel}</span>`;
              })
              .join('')}
          </div>

          <div style="display:flex;align-items:center;gap:8px;">
            ${
              step.qNum
                ? `<span class="cefr-q-counter">${step.qNum} / ${step.qTotal}</span>`
                : ''
            }
            <button type="button" class="cefr-circle-btn" id="cefr-fullscreen-btn" title="To‘liq ekran">
              ⛶
            </button>
          </div>
          <div class="cefr-header-progress"><span style="width:${overallPct}%;"></span></div>
        </header>

        <!-- 2. 2 USTUNLI ASOSIY SAHNA -->
        <div class="cefr-stage-grid">
          <!-- CHAP KARTA: SAVOL / RASMLAR / FOR-AGAINST JADVAL -->
          <article class="cefr-left-card">
            ${leftCardHtml}
          </article>

          <!-- O'NG KARTA: TINGLANG | TAYYORLANING | GAPIRING + DOIRAVIY TAYMER -->
          <aside class="cefr-right-card">
            <div class="cefr-phase-pills">
              <span class="cefr-phase-pill ${phase === 'listen' ? 'active' : listenDone ? 'done' : ''}">
                ${listenDone ? '✓ ' : ''}Tinglang
              </span>
              <span class="cefr-phase-pill ${phase === 'prepare' ? 'active' : phase === 'speak' ? 'done' : ''}">
                ${phase === 'speak' ? '✓ ' : ''}Tayyorlaning
              </span>
              <span class="cefr-phase-pill ${phase === 'speak' ? 'active speaking' : ''}">
                Gapiring
              </span>
            </div>

            <div class="cefr-ring-wrap">
              <svg width="176" height="176" viewBox="0 0 176 176">
                <circle cx="88" cy="88" r="${r}" fill="none" stroke="#EAE4D7" stroke-width="9"></circle>
                <circle
                  id="cefr-ring-progress"
                  cx="88"
                  cy="88"
                  r="${r}"
                  fill="none"
                  stroke="${ringColor}"
                  stroke-width="9"
                  stroke-linecap="round"
                  stroke-dasharray="${circ}"
                  stroke-dashoffset="${dashOffset}"
                  transform="rotate(-90 88 88)"
                ></circle>
              </svg>
              <div class="cefr-ring-center">
                <strong id="cefr-ring-time" style="color:${isWarn ? '#CA8A04' : '#111827'};">
                  ${phase === 'listen' ? (step.kind === 'intro' ? '0:00' : '--') : formatTimer(phaseLeftSec)}
                </strong>
                <span>${phase === 'speak' ? '🎤 yozilmoqda' : 'soniya qoldi'}</span>
              </div>
            </div>

            ${
              lastSavedNote
                ? `<div class="cefr-saved-note">${esc(lastSavedNote)}</div>`
                : ''
            }

            <!-- TEZKOR BOSHQARUV TUGMASI (KUTMASDAN O'TKAZISH / YAKUNLASH) -->
            <div style="margin-top:auto;padding-top:18px;width:100%;display:flex;justify-content:center;">
              ${
                phase === 'listen'
                  ? `<button type="button" class="btn btn-outline btn-sm" id="cefr-skip-phase-btn">
                       ${step.kind === 'intro' ? 'Boshlash →' : 'Tayyorlanishga o‘tish →'}
                     </button>`
                  : phase === 'prepare'
                    ? `<button type="button" class="btn btn-primary btn-sm" id="cefr-skip-phase-btn">
                         🎤 Hozir gapirishni boshlash →
                       </button>`
                    : `<button type="button" class="btn btn-accent btn-sm" id="cefr-skip-phase-btn">
                         ✓ Javobni yakunlash va keyingisi →
                       </button>`
              }
            </div>
          </aside>
        </div>
      </section>
    `;

    document.getElementById('cefr-exit-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-fullscreen-btn')?.addEventListener('click', () => {
      const shell = mountContainer.querySelector('.cefr-exam-shell');
      if (!document.fullscreenElement && shell && shell.requestFullscreen) {
        shell.requestFullscreen().catch(() => {});
      } else if (document.fullscreenElement && document.exitFullscreen) {
        document.exitFullscreen().catch(() => {});
      }
    });

    document.getElementById('cefr-skip-phase-btn')?.addEventListener('click', () => {
      if (phase === 'listen') {
        stopTTS();
        if (step.kind === 'intro') {
          playBeep(760, 140);
          stepIndex += 1;
          runCurrentStep();
        } else {
          startPreparePhase(step);
        }
      } else if (phase === 'prepare') {
        startSpeakPhase(step);
      } else if (phase === 'speak') {
        completeSpeakPhase(step);
      }
    });
  }

  function finishCefrSpeaking() {
    cleanupAll();
    const totalSec = recordings.reduce((s, r) => s + (r.durationSec || 0), 0);
    // CEFR Speaking 75 ballik tizim (O'zbekiston Multilevel standarti: 38-50 B1, 51-64 B2, 65-75 C1)
    const pts = Math.min(73, Math.max(36, 38 + Math.round(totalSec / 6)));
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
        skill: 'speaking',
        pts,
        cefrCode,
        cefrSub,
        speakingSec: totalSec,
        recordingsCount: recordings.length,
        scorePct: Math.round((pts / 75) * 100)
      });
      return;
    }

    const savedAttempt = App.store.saveExamAttempt({
      examId: 'cefr-level',
      examTitle: activeTest ? activeTest.title : 'CEFR Speaking Mock',
      examType: 'cefr',
      recCourseId: cefrCode === 'B2' || cefrCode === 'C1' ? 'crs-6' : 'crs-1',
      overallLabel: `${cefrCode} (${pts} ball)`,
      overallSub: cefrSub,
      scorePct: Math.round((pts / 75) * 100),
      speakingSec: totalSec,
      skills: {
        fluency: Math.min(96, 58 + Math.round(totalSec / 5)),
        vocabulary: Math.min(94, 60 + Math.round(totalSec / 6)),
        grammar: Math.min(92, 56 + Math.round(totalSec / 6)),
        pronunciation: Math.min(95, 62 + Math.round(totalSec / 5))
      }
    });

    App.toast(`CEFR Speaking yakunlandi! Taxminiy natija: ${cefrCode} (${pts}/75 ball)`, 'success');
    renderSummary(savedAttempt, pts, cefrCode, cefrSub);
  }

  function renderSummary(attempt, pts, cefrCode, cefrSub) {
    if (!mountContainer) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <div style="max-width:900px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="cefr-sum-back-btn">
            ${App.icon('arrowLeft')} Imtihon kutubxonasiga qaytish
          </button>
          <span class="badge badge-primary">CEFR Multilevel Speaking (75 ballik tizim)</span>
        </div>

        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">✓ Barcha 4 ta qism yakunlandi</span>
            <h1 style="font-size:var(--text-xl);color:#FFFFFF;margin:0 0 6px;">${esc(activeTest ? activeTest.title : 'CEFR Speaking')}</h1>
            <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.82);margin:0;">
              ${esc(cefrSub)} • Jami yozilgan javoblar: ${recordings.length} ta (${formatTimer(attempt.speakingSec)})
            </p>
          </div>
          <div class="exam-score-circle">
            <strong>${esc(cefrCode)}</strong>
            <span>${pts} / 75 ball</span>
          </div>
        </section>

        <!-- YOZILGAN BARCHA JAVOBLARNI QAYTA TINGLASH -->
        <section class="card" style="padding:20px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 12px;">🎙 Yozib olingan javoblaringiz (${recordings.length} ta)</h2>
          <div class="list-stack" style="gap:10px;">
            ${recordings
              .map(
                (rec, i) => `
              <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;padding:12px 14px;border-radius:var(--radius-lg);background:var(--bg-surface-alt);border:1px solid var(--border-color);">
                <div style="min-width:0;flex:1;">
                  <div style="display:flex;align-items:center;gap:8px;margin-bottom:3px;">
                    <span class="badge badge-primary" style="font-size:10px;">${esc(rec.label)}</span>
                    <span style="font-size:11px;color:var(--text-muted);">⏱ ${formatTimer(rec.durationSec)}</span>
                  </div>
                  <div style="font-size:12.5px;font-weight:600;color:var(--text-primary);">${esc(rec.prompt)}</div>
                </div>
                ${
                  rec.audioUrl
                    ? `<button type="button" class="btn btn-outline btn-sm" data-play-cefr-rec="${i}">
                         ${playingRecIdx === i ? '⏸ To‘xtatish' : '▶ Tinglash'}
                       </button>`
                    : `<span class="badge badge-dark" style="font-size:10.5px;">Saqlandi ✓</span>`
                }
              </div>
            `
              )
              .join('')}
          </div>
        </section>

        <div style="display:flex;justify-content:flex-end;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline" id="cefr-sum-retry-btn">↻ Qayta topshirish</button>
        </div>
      </div>
    `;

    document.getElementById('cefr-sum-back-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-sum-retry-btn')?.addEventListener('click', () => {
      launch(mountContainer, 0, onExitCallback);
    });

    mountContainer.querySelectorAll('[data-play-cefr-rec]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const idx = Number(btn.dataset.playCefrRec);
        if (playingRecAudio) {
          try { playingRecAudio.pause(); } catch (e) {}
          playingRecAudio = null;
        }
        if (playingRecIdx === idx) {
          playingRecIdx = null;
          renderSummary(attempt, pts, cefrCode, cefrSub);
          return;
        }
        const rec = recordings[idx];
        if (rec && rec.audioUrl) {
          playingRecIdx = idx;
          const a = new Audio(rec.audioUrl);
          playingRecAudio = a;
          a.onended = () => {
            playingRecIdx = null;
            playingRecAudio = null;
            renderSummary(attempt, pts, cefrCode, cefrSub);
          };
          a.play().catch(() => {});
          renderSummary(attempt, pts, cefrCode, cefrSub);
        }
      });
    });
  }

  function renderPreCheck() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;
    let testStream = null;
    let testAudioCtx = null;
    let testRaf = null;
    let testClipUrl = '';

    const stopMicTest = () => {
      if (testRaf) {
        cancelAnimationFrame(testRaf);
        testRaf = null;
      }
      if (testStream) {
        try { testStream.getTracks().forEach((t) => t.stop()); } catch (e) {}
        testStream = null;
      }
      if (testAudioCtx) {
        try { testAudioCtx.close(); } catch (e) {}
        testAudioCtx = null;
      }
    };

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-precheck-shell">
        <div class="cefr-precheck-card">
          <div class="cefr-precheck-icon">🎙</div>
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">CEFR MULTILEVEL • SPEAKING</div>
          <h1 class="cefr-precheck-title">${esc(activeTest.title)}</h1>
          <p class="cefr-precheck-sub">
            Imtihonni boshlashdan oldin mikrofoningiz to‘g‘ri ishlayotganini tekshirib oling.
          </p>

          <div class="cefr-precheck-facts">
            <div><strong>4 ta qism</strong><span>1.1, 1.2, 2, 3</span></div>
            <div><strong>~15 daqiqa</strong><span>Avtomatik taymer</span></div>
            <div><strong>75 ball</strong><span>Rasmiy shkala</span></div>
          </div>

          <div class="cefr-hw-box">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:10px;">
              <div>
                <strong style="font-size:14px;color:#111827;display:block;">🎙 Mikrofonni tekshirish</strong>
                <span id="cefr-s-mic-status" style="font-size:12px;color:#78716C;">
                  Tugmani bosib 3 soniya gapiring va ovoz darajasini tekshiring
                </span>
              </div>
              <div style="display:flex;gap:8px;flex-wrap:wrap;">
                <button type="button" class="btn btn-outline btn-sm" id="cefr-s-test-mic-btn">
                  🎙 Mikrofonni sinab ko‘rish
                </button>
                <button type="button" class="btn btn-outline btn-sm" id="cefr-s-play-clip-btn" style="display:none;">
                  ▶ O‘z ovozingizni tinglash
                </button>
              </div>
            </div>
            <div class="cefr-mic-meter-track">
              <div id="cefr-s-mic-meter" class="cefr-mic-meter-fill" style="width:0%;"></div>
            </div>
          </div>

          <ul class="cefr-precheck-rules">
            <li>Savol o‘qib bo‘lingach <strong>tayyorlanish</strong> va <strong>[BEEP]</strong> signalidan so‘ng <strong>gapirish</strong> boshlanadi.</li>
            <li>Barcha 8 ta javobingiz avtomatik yozib olinadi va yakunda qayta tinglash mumkin bo‘ladi.</li>
          </ul>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="cefr-s-pre-cancel">← Orqaga</button>
            <button type="button" class="btn cefr-w-submit-btn" id="cefr-s-pre-start">Imtihonni boshlash →</button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('cefr-s-test-mic-btn')?.addEventListener('click', async () => {
      const statusEl = document.getElementById('cefr-s-mic-status');
      const meterEl = document.getElementById('cefr-s-mic-meter');
      const playBtn = document.getElementById('cefr-s-play-clip-btn');
      const testBtn = document.getElementById('cefr-s-test-mic-btn');
      stopMicTest();

      if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        if (statusEl) {
          statusEl.textContent = 'Brauzerda mikrofon API topilmadi — imtihonni demo rejimda davom ettirishingiz mumkin.';
          statusEl.style.color = '#B45309';
        }
        return;
      }

      try {
        if (statusEl) {
          statusEl.textContent = '🔴 3 soniya gapiring (masalan: "Hello, my name is...")';
          statusEl.style.color = '#174D3A';
        }
        testStream = await navigator.mediaDevices.getUserMedia({ audio: true });

        // Jonli ovoz darajasi indikatori
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (AudioCtx) {
          testAudioCtx = new AudioCtx();
          const src = testAudioCtx.createMediaStreamSource(testStream);
          const analyser = testAudioCtx.createAnalyser();
          analyser.fftSize = 256;
          src.connect(analyser);
          const data = new Uint8Array(analyser.frequencyBinCount);
          const tickMeter = () => {
            analyser.getByteFrequencyData(data);
            const avg = data.reduce((a, b) => a + b, 0) / data.length;
            if (meterEl) meterEl.style.width = `${Math.min(100, Math.round(avg * 2.2))}%`;
            testRaf = requestAnimationFrame(tickMeter);
          };
          tickMeter();
        }

        // 3 soniyalik sinov yozuvi
        if (window.MediaRecorder) {
          const chunks = [];
          const rec = new MediaRecorder(testStream);
          rec.ondataavailable = (e) => { if (e.data && e.data.size > 0) chunks.push(e.data); };
          rec.onstop = () => {
            stopMicTest();
            if (meterEl) meterEl.style.width = '100%';
            const blob = new Blob(chunks, { type: rec.mimeType || 'audio/webm' });
            testClipUrl = URL.createObjectURL(blob);
            if (statusEl) {
              statusEl.textContent = '✓ Mikrofon soz! O‘z ovozingizni tinglab ko‘rishingiz mumkin.';
              statusEl.style.color = '#174D3A';
            }
            if (playBtn) playBtn.style.display = 'inline-flex';
            if (testBtn) testBtn.textContent = '↻ Qayta sinash';
          };
          rec.start();
          setTimeout(() => {
            if (rec.state !== 'inactive') {
              try { rec.stop(); } catch (e) {}
            }
          }, 3000);
        }
      } catch (e) {
        stopMicTest();
        if (statusEl) {
          statusEl.textContent = 'Mikrofonga ruxsat berilmadi — baribir imtihonni boshlab mashq qilishingiz mumkin.';
          statusEl.style.color = '#B45309';
        }
      }
    });

    document.getElementById('cefr-s-play-clip-btn')?.addEventListener('click', () => {
      if (testClipUrl) {
        const a = new Audio(testClipUrl);
        a.play().catch(() => {});
      }
    });

    document.getElementById('cefr-s-pre-cancel')?.addEventListener('click', () => {
      stopMicTest();
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-s-pre-start')?.addEventListener('click', () => {
      stopMicTest();
      runCurrentStep();
    });
  }

  function launch(container, testIndex = 0, onExit = null, onComplete = null) {
    cleanupAll();
    document.body.style.overflow = 'hidden';
    mountContainer = container;
    onExitCallback = onExit;
    onCompleteCallback = onComplete;
    activeTest = CEFR_SPEAKING_TESTS[testIndex % CEFR_SPEAKING_TESTS.length];
    steps = buildSteps(activeTest);
    stepIndex = 0;
    lastSavedNote = '';
    recordings = [];
    renderPreCheck();
  }

  App.cefrSpeaking = { launch, cleanupAll };
})(window.EduSphere = window.EduSphere || {});
