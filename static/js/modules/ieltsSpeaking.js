/* ============================================================================
   EDUSPHERE — RASMIY IELTS SPEAKING SIMULYATORI (PART 1, PART 2 CUE CARD, PART 3)
   Rasmiy IELTS Speaking standarti (11–14 daqiqa, Band 0.0 – 9.0):
   • Imtihondan oldin to'liq oynali Mikrofon tekshiruvi (jonli indikator + sinov yozuv)
   • Part 1 (Introduction & Interview): 4 ta shaxsiy savol (har biri 30 soniya javob)
   • Part 2 (Cue Card / Long Turn): Mavzu kartochkasi + 1 daqiqa tayyorlanish
     (jonli Qoralama daftarchasi bilan!) + 2 daqiqa uzluksiz gapirish
   • Part 3 (Two-Way Discussion): Part 2 mavzusiga oid 4 ta chuqur tahliliy savol (45s)
   • Doiraviy taymer: #174D3A -> oxirgi 5 soniyada sariq (#EAB308)
   ============================================================================ */

(function (App) {
  'use strict';

  const IELTS_SPEAKING_TESTS = [
    {
      id: 'ielts-s-1',
      shortTitle: 'IELTS Speaking • Test 1',
      title: 'IELTS Speaking — Test 1 (Books & Learning)',
      part1: {
        intro:
          'Good afternoon. Welcome to the IELTS Speaking test. In Part One, I am going to ask you a few general questions about yourself, your studies or work, and your daily habits.',
        questions: [
          'Do you work or are you a student at the moment?',
          'What do you enjoy most about your current studies or job?',
          'Do you prefer reading printed books or reading on a screen? Why?',
          'How do you usually spend your weekends when you want to relax?'
        ]
      },
      part2: {
        intro:
          'Now we move on to Part Two. I am going to give you a topic card, and I would like you to talk about it for one to two minutes. Before you speak, you have one minute to think and make notes.',
        topic: 'Describe a book or article that had a strong influence on you.',
        bullets: [
          'what the book or article was about',
          'when and why you read it',
          'what key lessons or ideas you learned from it',
          'and explain why it influenced you so strongly.'
        ]
      },
      part3: {
        intro:
          'Thank you. Now in Part Three, I would like to discuss a few more general and abstract questions related to reading, education, and technology.',
        questions: [
          'Why do you think fewer young people read long novels today compared to twenty years ago?',
          'Can short online articles or videos ever replace deep reading of full books?',
          'Should schools focus more on teaching critical thinking rather than memorizing facts?',
          'How might artificial intelligence change the way people learn new knowledge in the future?'
        ]
      }
    },
    {
      id: 'ielts-s-2',
      shortTitle: 'IELTS Speaking • Test 2',
      title: 'IELTS Speaking — Test 2 (Travel & Cities)',
      part1: {
        intro:
          'Good afternoon. Welcome to the IELTS Speaking test. In Part One, let us start with a few short questions about your hometown and travel preferences.',
        questions: [
          'Where is your hometown, and what is it famous for?',
          'Has your city changed much over the last five years?',
          'Do you enjoy travelling to new places alone or with friends?',
          'What kind of public transport do you use most often?'
        ]
      },
      part2: {
        intro:
          'Now in Part Two, I will give you a Cue Card. You have one minute to prepare and write brief notes, and then you will speak for up to two minutes.',
        topic: 'Describe a memorable journey or trip you took recently.',
        bullets: [
          'where you went and how you travelled there',
          'who you went with',
          'what interesting things happened during the trip',
          'and explain why this journey remains so memorable to you.'
        ]
      },
      part3: {
        intro:
          'Thank you. Let us move to Part Three to discuss broader questions about tourism, cities, and the environment.',
        questions: [
          'What are the main economic benefits and drawbacks of international tourism for historic cities?',
          'How can governments encourage tourists to travel more responsibly?',
          'Do you think virtual reality will ever reduce people’s desire to travel physically?',
          'What makes a modern city comfortable and healthy to live in?'
        ]
      }
    }
  ];

  let mountContainer = null;
  let onExitCallback = null;
  let onCompleteCallback = null;
  let activeTest = null;
  let steps = [];
  let stepIndex = 0;
  let phase = 'listen'; // 'listen' | 'prepare' | 'speak'
  let phaseTotalSec = 0;
  let phaseLeftSec = 0;
  let timerId = null;
  let listenTimeoutId = null;
  let cueCardNotes = '';
  let lastSavedNote = '';
  let recordings = [];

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

  function roundHalfBand(val) {
    return Math.round(val * 2) / 2;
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
      setTimeout(() => { try { ctx.close(); } catch (e) {} }, durMs + 120);
    } catch (e) {}
  }

  function stopTTS() {
    if (listenTimeoutId) { clearTimeout(listenTimeoutId); listenTimeoutId = null; }
    if (window.speechSynthesis) { try { window.speechSynthesis.cancel(); } catch (e) {} }
  }

  function stopTimer() {
    if (timerId) { clearInterval(timerId); timerId = null; }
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
    // Part 1
    list.push({ kind: 'intro', part: '1', eyebrow: 'KIRISH', heading: 'Part 1 — Introduction & Interview', text: test.part1.intro, ttsText: test.part1.intro });
    test.part1.questions.forEach((q, idx) => {
      list.push({
        kind: 'q1',
        part: '1',
        qNum: idx + 1,
        qTotal: test.part1.questions.length,
        eyebrow: `PART 1 • SAVOL ${idx + 1} / ${test.part1.questions.length}`,
        question: q,
        prepSec: 0,
        speakSec: 30,
        ttsText: q
      });
    });

    // Part 2 (Cue Card + 1:00 Notes + 2:00 Speak)
    list.push({ kind: 'intro', part: '2', eyebrow: 'KIRISH', heading: 'Part 2 — Cue Card (Long Turn)', text: test.part2.intro, ttsText: test.part2.intro });
    list.push({
      kind: 'cue',
      part: '2',
      qNum: 1,
      qTotal: 1,
      eyebrow: 'PART 2 • CUE CARD',
      topic: test.part2.topic,
      bullets: test.part2.bullets,
      prepSec: 60,
      speakSec: 120,
      ttsText: `${test.part2.topic} You should say: ${test.part2.bullets.join(', ')}. You now have one minute to prepare.`
    });

    // Part 3 (Two-Way Discussion)
    list.push({ kind: 'intro', part: '3', eyebrow: 'KIRISH', heading: 'Part 3 — Two-Way Discussion', text: test.part3.intro, ttsText: test.part3.intro });
    test.part3.questions.forEach((q, idx) => {
      list.push({
        kind: 'q3',
        part: '3',
        qNum: idx + 1,
        qTotal: test.part3.questions.length,
        eyebrow: `PART 3 • SAVOL ${idx + 1} / ${test.part3.questions.length}`,
        question: q,
        prepSec: 0,
        speakSec: 45,
        ttsText: q
      });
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
        if (listenTimeoutId) { clearTimeout(listenTimeoutId); listenTimeoutId = null; }
        onDone();
      };
      const utter = new SpeechSynthesisUtterance(text);
      utter.lang = 'en-GB';
      utter.rate = 0.96;
      utter.onend = doneOnce;
      utter.onerror = doneOnce;
      window.speechSynthesis.speak(utter);
      const fallbackMs = Math.min(18000, Math.max(3000, text.length * 66));
      listenTimeoutId = setTimeout(doneOnce, fallbackMs);
    } else {
      listenTimeoutId = setTimeout(onDone, 2200);
    }
  }

  function getRingColor() {
    if (phase === 'listen') return '#174D3A';
    if (phaseTotalSec > 5 && phaseLeftSec > 0 && phaseLeftSec <= 5) return '#EAB308';
    return '#174D3A';
  }

  function updateRingDOM() {
    const timeEl = document.getElementById('ielts-s-ring-time');
    const ringColor = getRingColor();
    const isWarn = phase !== 'listen' && phaseTotalSec > 5 && phaseLeftSec > 0 && phaseLeftSec <= 5;
    if (timeEl) {
      timeEl.textContent = phase === 'listen' ? (steps[stepIndex]?.kind === 'intro' ? '0:00' : '--') : formatTimer(phaseLeftSec);
      timeEl.style.color = isWarn ? '#CA8A04' : '#111827';
    }
    const circle = document.getElementById('ielts-s-ring-progress');
    if (circle && phaseTotalSec > 0) {
      const r = 74;
      const circ = 2 * Math.PI * r;
      const frac = Math.max(0, Math.min(1, phaseLeftSec / phaseTotalSec));
      circle.style.strokeDashoffset = String(circ * (1 - frac));
      circle.setAttribute('stroke', ringColor);
    }
  }

  function runCurrentStep() {
    stopTimer();
    stopTTS();
    const step = steps[stepIndex];
    if (!step) {
      finishIeltsSpeaking();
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
      } else if (step.prepSec > 0) {
        startPreparePhase(step);
      } else {
        startSpeakPhase(step);
      }
    });
  }

  function startPreparePhase(step) {
    stopTimer();
    stopTTS();
    phase = 'prepare';
    phaseTotalSec = step.prepSec;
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
        mediaRecorder.ondataavailable = (e) => { if (e.data && e.data.size > 0) audioChunks.push(e.data); };
        mediaRecorder.start();
      }
    } catch (e) {}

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
    const promptText = step.question || step.topic || '';
    const label = `Part ${step.part}${step.qTotal > 1 ? ` — Savol ${step.qNum}` : ' — Cue Card'}`;

    const finalizeAndAdvance = (audioUrl) => {
      recordings.push({
        part: step.part,
        label,
        prompt: promptText,
        durationSec: elapsedSec,
        audioUrl: audioUrl || ''
      });
      lastSavedNote = `${label} javobi saqlandi ✓`;
      stopMicStream();
      stepIndex += 1;
      runCurrentStep();
    };

    if (mediaRecorder && mediaRecorder.state !== 'inactive') {
      const rec = mediaRecorder;
      rec.onstop = () => {
        try {
          const blob = new Blob(audioChunks, { type: rec.mimeType || 'audio/webm' });
          finalizeAndAdvance(URL.createObjectURL(blob));
        } catch (e) {
          finalizeAndAdvance('');
        }
      };
      try { rec.stop(); } catch (e) { finalizeAndAdvance(''); }
    } else {
      finalizeAndAdvance('');
    }
  }

  function renderStage() {
    if (!mountContainer) return;
    const esc = App.utils.escapeHtml;
    const step = steps[stepIndex];
    if (!step) return;

    const partsOrder = ['1', '2', '3'];
    const currentPartIdx = partsOrder.indexOf(step.part);
    const overallPct = Math.round(((stepIndex + 1) / steps.length) * 100);

    const r = 74;
    const circ = 2 * Math.PI * r;
    const frac = phaseTotalSec > 0 ? Math.max(0, Math.min(1, phaseLeftSec / phaseTotalSec)) : 0;
    const dashOffset = phase === 'listen' ? circ : circ * (1 - frac);
    const ringColor = getRingColor();
    const isWarn = phase !== 'listen' && phaseTotalSec > 5 && phaseLeftSec > 0 && phaseLeftSec <= 5;
    const listenDone = phase === 'prepare' || phase === 'speak';

    let leftCardHtml = '';
    if (step.kind === 'intro') {
      leftCardHtml = `
        <div class="cefr-eyebrow">${esc(step.eyebrow)}</div>
        <h1 class="cefr-serif-title" style="margin-bottom:16px;">${esc(step.heading)}</h1>
        <p class="cefr-intro-text">${esc(step.text)}</p>
      `;
    } else if (step.kind === 'cue') {
      leftCardHtml = `
        <div class="cefr-eyebrow">${esc(step.eyebrow)}</div>
        <div style="padding:20px 22px;border-radius:16px;background:#FBF9F4;border:1.5px solid #E5DFD2;margin-bottom:16px;">
          <h1 class="cefr-serif-title" style="font-size:clamp(1.3rem,2.1vw,1.65rem);margin-bottom:12px;">${esc(step.topic)}</h1>
          <div style="font-size:12.5px;font-weight:700;color:#57534E;margin-bottom:8px;">You should say:</div>
          <ul style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:6px;font-family:Georgia,serif;font-size:15px;color:#1F2937;">
            ${step.bullets.map((b) => `<li>${esc(b)}</li>`).join('')}
          </ul>
        </div>
        <div>
          <label style="display:block;font-size:11.5px;font-weight:800;color:#174D3A;text-transform:uppercase;letter-spacing:0.06em;margin-bottom:6px;">
            📝 Qoralama daftarchasi (Cue Card Notes — gapirganda ham ko‘rinib turadi)
          </label>
          <textarea
            id="ielts-s-cue-notes"
            class="form-textarea"
            style="min-height:92px;background:#FFFFFF;border:1.5px solid #E5DFD2;font-size:13.5px;"
            placeholder="Tayanch so‘zlar va g‘oyalaringizni shu yerga qisqacha yozib oling..."
          >${esc(cueCardNotes)}</textarea>
        </div>
      `;
    } else {
      leftCardHtml = `
        <div class="cefr-eyebrow">${esc(step.eyebrow)}</div>
        <h1 class="cefr-serif-title">${esc(step.question)}</h1>
      `;
    }

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell">
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="ielts-s-exit-btn" title="Imtihondan chiqish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#78716C;text-transform:uppercase;">
                IELTS SPEAKING • PART ${esc(step.part)}
              </div>
              <div style="font-size:15px;font-weight:800;color:#111827;">${esc(activeTest.shortTitle)}</div>
            </div>
          </div>

          <div class="cefr-part-pills">
            ${partsOrder
              .map((p, idx) => {
                const isDone = idx < currentPartIdx;
                const isAct = idx === currentPartIdx;
                let pillLabel = `Part ${p}`;
                if (isDone) pillLabel = `Part ${p} ✓`;
                else if (isAct && step.qNum && step.qTotal > 1) pillLabel = `Part ${p} <small>${step.qNum}/${step.qTotal}</small>`;
                return `<span class="cefr-part-pill ${isDone ? 'done' : isAct ? 'active' : ''}">${pillLabel}</span>`;
              })
              .join('')}
          </div>

          <div style="display:flex;align-items:center;gap:8px;">
            ${step.qNum ? `<span class="cefr-q-counter">${step.qNum} / ${step.qTotal}</span>` : ''}
          </div>
          <div class="cefr-header-progress"><span style="width:${overallPct}%;"></span></div>
        </header>

        <div class="cefr-stage-grid">
          <article class="cefr-left-card">${leftCardHtml}</article>

          <aside class="cefr-right-card">
            <div class="cefr-phase-pills">
              <span class="cefr-phase-pill ${phase === 'listen' ? 'active' : listenDone ? 'done' : ''}">
                ${listenDone ? '✓ ' : ''}Tinglang
              </span>
              ${
                step.prepSec > 0
                  ? `<span class="cefr-phase-pill ${phase === 'prepare' ? 'active' : phase === 'speak' ? 'done' : ''}">
                       ${phase === 'speak' ? '✓ ' : ''}Tayyorlaning
                     </span>`
                  : ''
              }
              <span class="cefr-phase-pill ${phase === 'speak' ? 'active speaking' : ''}">Gapiring</span>
            </div>

            <div class="cefr-ring-wrap">
              <svg width="176" height="176" viewBox="0 0 176 176">
                <circle cx="88" cy="88" r="${r}" fill="none" stroke="#EAE4D7" stroke-width="9"></circle>
                <circle
                  id="ielts-s-ring-progress"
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
                  style="transition:stroke 260ms ease,stroke-dashoffset 260ms linear;"
                ></circle>
              </svg>
              <div class="cefr-ring-center">
                <strong id="ielts-s-ring-time" style="color:${isWarn ? '#CA8A04' : '#111827'};">
                  ${phase === 'listen' ? (step.kind === 'intro' ? '0:00' : '--') : formatTimer(phaseLeftSec)}
                </strong>
                <span>${phase === 'speak' ? '🎤 yozilmoqda' : 'soniya qoldi'}</span>
              </div>
            </div>

            ${lastSavedNote ? `<div class="cefr-saved-note">${esc(lastSavedNote)}</div>` : ''}

            <div style="margin-top:auto;padding-top:18px;width:100%;display:flex;justify-content:center;">
              ${
                phase === 'listen'
                  ? `<button type="button" class="btn btn-outline btn-sm" id="ielts-s-skip-btn">
                       ${step.kind === 'intro' ? 'Boshlash →' : step.prepSec > 0 ? 'Tayyorlanishga o‘tish →' : '🎤 Gapirishni boshlash →'}
                     </button>`
                  : phase === 'prepare'
                    ? `<button type="button" class="btn btn-primary btn-sm" id="ielts-s-skip-btn">
                         🎤 Hozir gapirishni boshlash →
                       </button>`
                    : `<button type="button" class="btn btn-accent btn-sm" id="ielts-s-skip-btn">
                         ✓ Javobni yakunlash va keyingisi →
                       </button>`
              }
            </div>
          </aside>
        </div>
      </section>
    `;

    document.getElementById('ielts-s-cue-notes')?.addEventListener('input', (e) => {
      cueCardNotes = e.target.value;
    });

    document.getElementById('ielts-s-exit-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('ielts-s-skip-btn')?.addEventListener('click', () => {
      if (phase === 'listen') {
        stopTTS();
        if (step.kind === 'intro') {
          playBeep(760, 140);
          stepIndex += 1;
          runCurrentStep();
        } else if (step.prepSec > 0) {
          startPreparePhase(step);
        } else {
          startSpeakPhase(step);
        }
      } else if (phase === 'prepare') {
        startSpeakPhase(step);
      } else if (phase === 'speak') {
        completeSpeakPhase(step);
      }
    });
  }

  function finishIeltsSpeaking() {
    cleanupAll();
    const totalSec = recordings.reduce((s, r) => s + (r.durationSec || 0), 0);
    const band = roundHalfBand(Math.min(8.5, Math.max(5.0, 5.0 + totalSec / 65)));
    const bandSub = band >= 7.0 ? 'Good User' : band >= 6.0 ? 'Competent User' : 'Modest User';

    if (onCompleteCallback) {
      onCompleteCallback({
        skill: 'speaking',
        band,
        bandSub,
        speakingSec: totalSec,
        recordingsCount: recordings.length,
        scorePct: Math.round((band / 9) * 100)
      });
      return;
    }

    const savedAttempt = App.store.saveExamAttempt({
      examId: 'ielts-full',
      ieltsSkill: 'speaking',
      examTitle: activeTest ? activeTest.title : 'IELTS Speaking Mock',
      examType: 'ielts',
      recCourseId: 'crs-6',
      overallLabel: `Band ${band.toFixed(1)}`,
      overallSub: bandSub,
      scorePct: Math.round((band / 9) * 100),
      speakingSec: totalSec,
      skills: { speaking: band }
    });

    App.toast(`IELTS Speaking yakunlandi! Taxminiy natija: Band ${band.toFixed(1)}`, 'success');
    renderSummary(savedAttempt, band, bandSub);
  }

  function renderSummary(attempt, band, bandSub) {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <div style="max-width:900px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="is-sum-back">
            ${App.icon('arrowLeft')} Imtihon kutubxonasiga qaytish
          </button>
          <span class="badge badge-primary">IELTS Speaking (Part 1, 2, 3 • Band 0–9)</span>
        </div>

        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">✓ Barcha 3 ta Part yakunlandi</span>
            <h1 style="font-size:var(--text-xl);color:#FFFFFF;margin:0 0 6px;">${esc(activeTest.title)}</h1>
            <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.84);margin:0;">
              ${esc(bandSub)} • Jami yozilgan javoblar: ${recordings.length} ta (${formatTimer(attempt.speakingSec)})
            </p>
          </div>
          <div class="exam-score-circle">
            <strong>${band.toFixed(1)}</strong>
            <span>IELTS Band</span>
          </div>
        </section>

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
                    ? `<button type="button" class="btn btn-outline btn-sm" data-play-is-rec="${i}">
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
          <button type="button" class="btn btn-outline" id="is-sum-retry">↻ Qayta topshirish</button>
        </div>
      </div>
    `;

    document.getElementById('is-sum-back')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('is-sum-retry')?.addEventListener('click', () => {
      launch(mountContainer, 0, onExitCallback);
    });
    mountContainer.querySelectorAll('[data-play-is-rec]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const idx = Number(btn.dataset.playIsRec);
        if (playingRecAudio) { try { playingRecAudio.pause(); } catch (e) {} playingRecAudio = null; }
        if (playingRecIdx === idx) {
          playingRecIdx = null;
          renderSummary(attempt, band, bandSub);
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
            renderSummary(attempt, band, bandSub);
          };
          a.play().catch(() => {});
          renderSummary(attempt, band, bandSub);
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
      if (testRaf) { cancelAnimationFrame(testRaf); testRaf = null; }
      if (testStream) { try { testStream.getTracks().forEach((t) => t.stop()); } catch (e) {} testStream = null; }
      if (testAudioCtx) { try { testAudioCtx.close(); } catch (e) {} testAudioCtx = null; }
    };

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-precheck-shell">
        <div class="cefr-precheck-card">
          <div class="cefr-precheck-icon">🎙</div>
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">IELTS ACADEMIC • SPEAKING</div>
          <h1 class="cefr-precheck-title">${esc(activeTest.shortTitle)}</h1>
          <p class="cefr-precheck-sub">
            Imtihonni boshlashdan oldin mikrofoningiz to‘g‘ri ishlayotganini tekshirib oling.
          </p>

          <div class="cefr-precheck-facts">
            <div><strong>3 ta Part</strong><span>Intervyu • Cue Card • Bahs</span></div>
            <div><strong>11–14 daq</strong><span>Rasmiy vaqt</span></div>
            <div><strong>Band 0–9</strong><span>IELTS shkala</span></div>
          </div>

          <div class="cefr-hw-box">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:10px;">
              <div>
                <strong style="font-size:14px;color:#111827;display:block;">🎙 Mikrofonni tekshirish</strong>
                <span id="ielts-s-mic-status" style="font-size:12px;color:#78716C;">
                  Tugmani bosib 3 soniya gapiring va ovoz darajasini tekshiring
                </span>
              </div>
              <div style="display:flex;gap:8px;flex-wrap:wrap;">
                <button type="button" class="btn btn-outline btn-sm" id="ielts-s-test-mic-btn">🎙 Mikrofonni sinab ko‘rish</button>
                <button type="button" class="btn btn-outline btn-sm" id="ielts-s-play-clip-btn" style="display:none;">▶ O‘z ovozingizni tinglash</button>
              </div>
            </div>
            <div class="cefr-mic-meter-track">
              <div id="ielts-s-mic-meter" class="cefr-mic-meter-fill" style="width:0%;"></div>
            </div>
          </div>

          <ul class="cefr-precheck-rules">
            <li><strong>Part 1</strong>: 4 ta shaxsiy intervyu savoli • <strong>Part 2</strong>: Cue Card (1 daq qoralama + 2 daq nutq).</li>
            <li><strong>Part 3</strong>: Part 2 mavzusiga oid 4 ta chuqur tahliliy muhokama savoli.</li>
          </ul>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="ielts-s-pre-cancel">← Orqaga</button>
            <button type="button" class="btn cefr-w-submit-btn" id="ielts-s-pre-start">Imtihonni boshlash →</button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('ielts-s-test-mic-btn')?.addEventListener('click', async () => {
      const statusEl = document.getElementById('ielts-s-mic-status');
      const meterEl = document.getElementById('ielts-s-mic-meter');
      const playBtn = document.getElementById('ielts-s-play-clip-btn');
      const testBtn = document.getElementById('ielts-s-test-mic-btn');
      stopMicTest();

      try {
        if (statusEl) { statusEl.textContent = '🔴 3 soniya gapiring...'; statusEl.style.color = '#174D3A'; }
        testStream = await navigator.mediaDevices.getUserMedia({ audio: true });
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (AudioCtx) {
          testAudioCtx = new AudioCtx();
          const src = testAudioCtx.createMediaStreamSource(testStream);
          const analyser = testAudioCtx.createAnalyser();
          analyser.fftSize = 256;
          src.connect(analyser);
          const data = new Uint8Array(analyser.frequencyBinCount);
          const tick = () => {
            analyser.getByteFrequencyData(data);
            const avg = data.reduce((a, b) => a + b, 0) / data.length;
            if (meterEl) meterEl.style.width = `${Math.min(100, Math.round(avg * 2.2))}%`;
            testRaf = requestAnimationFrame(tick);
          };
          tick();
        }
        if (window.MediaRecorder) {
          const chunks = [];
          const rec = new MediaRecorder(testStream);
          rec.ondataavailable = (e) => { if (e.data && e.data.size > 0) chunks.push(e.data); };
          rec.onstop = () => {
            stopMicTest();
            if (meterEl) meterEl.style.width = '100%';
            testClipUrl = URL.createObjectURL(new Blob(chunks, { type: rec.mimeType || 'audio/webm' }));
            if (statusEl) { statusEl.textContent = '✓ Mikrofon soz! O‘z ovozingizni tinglashingiz mumkin.'; statusEl.style.color = '#174D3A'; }
            if (playBtn) playBtn.style.display = 'inline-flex';
            if (testBtn) testBtn.textContent = '↻ Qayta sinash';
          };
          rec.start();
          setTimeout(() => { if (rec.state !== 'inactive') { try { rec.stop(); } catch (e) {} } }, 3000);
        }
      } catch (e) {
        stopMicTest();
        if (statusEl) { statusEl.textContent = 'Mikrofon ruxsati berilmadi — baribir imtihonni boshlashingiz mumkin.'; statusEl.style.color = '#B45309'; }
      }
    });

    document.getElementById('ielts-s-play-clip-btn')?.addEventListener('click', () => {
      if (testClipUrl) new Audio(testClipUrl).play().catch(() => {});
    });
    document.getElementById('ielts-s-pre-cancel')?.addEventListener('click', () => {
      stopMicTest();
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('ielts-s-pre-start')?.addEventListener('click', () => {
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
    activeTest = IELTS_SPEAKING_TESTS[testIndex % IELTS_SPEAKING_TESTS.length];
    steps = buildSteps(activeTest);
    stepIndex = 0;
    cueCardNotes = '';
    lastSavedNote = '';
    recordings = [];
    renderPreCheck();
  }

  App.ieltsSpeaking = { launch, cleanupAll };
})(window.EduSphere = window.EduSphere || {});
