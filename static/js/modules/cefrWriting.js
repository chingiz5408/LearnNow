/* ============================================================================
   EDUSPHERE — RASMIY CEFR (MULTILEVEL) WRITING SIMULYATORI
   O'zbekiston CEFR Writing rasmiy standarti (60 daqiqa):
   • Part 1 (tavsiya ~25 daq):
       - Task 1.1 — Informal letter (do'stga / tanishga xat, ~50 so'z)
       - Task 1.2 — Formal letter (tashkilot / boshliq / ustozga xat, 120–150 so'z)
   • Part 2 (tavsiya ~35 daq):
       - Online discussion / Essay (mavzu bo'yicha fikr va dalillar, 180–200 so'z)
   To'liq oyna (full-viewport), real 60:00 taymer (#174D3A -> oxirgi 5 daq sariq),
   jonli so'z hisoblagich va ustozga tekshirtirish integratsiyasi.
   ============================================================================ */

(function (App) {
  'use strict';

  const CEFR_WRITING_TESTS = [
    {
      id: 'cefr-w-1',
      shortTitle: 'Test 1 • Swimming Club',
      title: 'CEFR Writing — Test 1 (Swimming Club)',
      part1Context: `You received a message from your swimming club manager:

Dear Member,
Due to increased taxes, we are planning to change our pricing system.
- Do you think we should increase the membership fee?
- Should we reduce the lesson hours instead?
- Or should we provide extra training sessions at a higher price?
Please share your opinion and suggestions.
Best wishes,
The Swimming Club Manager`,
      task11: {
        eyebrow: 'TASK 1.1',
        title: 'Task 1.1 — Informal letter',
        instruction:
          'Write a short email to your friend who also attends this swimming club. Explain the situation, give your opinion, and suggest the best option.',
        wordNote: 'Write about 50 words.',
        reqLabel: 'Talab: ~50 so‘z',
        targetDisplay: '~50',
        minWords: 45,
        maxWords: 70
      },
      task12: {
        eyebrow: 'TASK 1.2',
        title: 'Task 1.2 — Formal letter',
        instruction:
          'Write an email to the swimming club manager. Express your opinion, suggest the best option, and give reasons.',
        wordNote: 'Write 120–150 words.',
        reqLabel: 'Talab: 120–150 so‘z',
        targetDisplay: '120–150',
        minWords: 120,
        maxWords: 150
      },
      part2Context: 'Online discussion. Give your opinion with reasons and examples.',
      part2: {
        eyebrow: 'PART 2',
        title: 'Part 2 — Online discussion',
        instruction:
          'You are participating in an online discussion for students. The question is:\n“Many sports clubs are increasing their prices. Why is this happening, and how does it affect people?”',
        wordNote: 'Write 180–200 words.',
        reqLabel: 'Talab: 180–200 so‘z',
        targetDisplay: '180–200',
        minWords: 180,
        maxWords: 200
      }
    },
    {
      id: 'cefr-w-2',
      shortTitle: 'Test 2 • City Library',
      title: 'CEFR Writing — Test 2 (City Library)',
      part1Context: `You received a message from your local city library director:

Dear Reader,
We are planning to reorganize our library services next month to save operating costs.
- Should we close the library earlier on weekdays?
- Should we introduce a small annual membership fee for borrowing books?
- Or should we replace some printed books with digital e-books?
Please let us know what you think.
Kind regards,
The City Library Director`,
      task11: {
        eyebrow: 'TASK 1.1',
        title: 'Task 1.1 — Informal letter',
        instruction:
          'Write a short email to your friend who often studies at the city library with you. Tell them about the changes, share your feelings, and suggest what you both can do.',
        wordNote: 'Write about 50 words.',
        reqLabel: 'Talab: ~50 so‘z',
        targetDisplay: '~50',
        minWords: 45,
        maxWords: 70
      },
      task12: {
        eyebrow: 'TASK 1.2',
        title: 'Task 1.2 — Formal letter',
        instruction:
          'Write an email to the library director. Share your opinion about the proposed changes, recommend the most suitable option, and explain your reasons clearly.',
        wordNote: 'Write 120–150 words.',
        reqLabel: 'Talab: 120–150 so‘z',
        targetDisplay: '120–150',
        minWords: 120,
        maxWords: 150
      },
      part2Context: 'Online discussion. Give your opinion with reasons and examples.',
      part2: {
        eyebrow: 'PART 2',
        title: 'Part 2 — Online discussion',
        instruction:
          'You are participating in an online discussion forum for university students. The question is:\n“Will digital books completely replace traditional paper libraries in the future? Give your opinion with reasons and examples.”',
        wordNote: 'Write 180–200 words.',
        reqLabel: 'Talab: 180–200 so‘z',
        targetDisplay: '180–200',
        minWords: 180,
        maxWords: 200
      }
    },
    {
      id: 'cefr-w-3',
      shortTitle: 'Test 3 • English Club',
      title: 'CEFR Writing — Test 3 (English Club)',
      part1Context: `You received a message from your university English Club coordinator:

Dear Club Member,
Our English Speaking Club has grown significantly this semester, and our current room is too small.
- Should we divide members into two separate groups by level?
- Should we move half of our weekly meetings online?
- Or should we rent a larger hall on weekends?
We would love to hear your thoughts.
Best regards,
English Club Coordinator`,
      task11: {
        eyebrow: 'TASK 1.1',
        title: 'Task 1.1 — Informal letter',
        instruction:
          'Write a short message to your classmate who is also in the English Club. Explain the news, say which option you prefer, and ask what they think.',
        wordNote: 'Write about 50 words.',
        reqLabel: 'Talab: ~50 so‘z',
        targetDisplay: '~50',
        minWords: 45,
        maxWords: 70
      },
      task12: {
        eyebrow: 'TASK 1.2',
        title: 'Task 1.2 — Formal letter',
        instruction:
          'Write a formal email to the English Club coordinator. Explain your view on the problem, suggest the best solution for all members, and support your choice with reasons.',
        wordNote: 'Write 120–150 words.',
        reqLabel: 'Talab: 120–150 so‘z',
        targetDisplay: '120–150',
        minWords: 120,
        maxWords: 150
      },
      part2Context: 'Online discussion. Give your opinion with reasons and examples.',
      part2: {
        eyebrow: 'PART 2',
        title: 'Part 2 — Online discussion',
        instruction:
          'You are participating in an online discussion for language learners. The question is:\n“Is learning a foreign language online as effective as studying in a traditional classroom? Why or why not?”',
        wordNote: 'Write 180–200 words.',
        reqLabel: 'Talab: 180–200 so‘z',
        targetDisplay: '180–200',
        minWords: 180,
        maxWords: 200
      }
    }
  ];

  const TOTAL_SECONDS = 60 * 60; // 60 daqiqa
  const WARN_SECONDS = 5 * 60; // Oxirgi 5 daqiqada sariq rang

  let mountContainer = null;
  let onExitCallback = null;
  let onCompleteCallback = null;
  let activeTest = null;
  let activeTaskKey = '1.1'; // '1.1' | '1.2' | '2'
  let remainingSec = TOTAL_SECONDS;
  let timerId = null;
  let answers = { '1.1': '', '1.2': '', '2': '' };
  let overviewOpen = false;

  function countWords(text) {
    const trimmed = String(text || '').trim();
    if (!trimmed) return 0;
    return trimmed.split(/\s+/).length;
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
    if (timerId) {
      clearInterval(timerId);
      timerId = null;
    }
  }

  function cleanupAll() {
    stopTimer();
    overviewOpen = false;
    document.body.style.overflow = '';
  }

  function getTaskMeta(key) {
    if (key === '1.1') {
      return {
        headerEyebrow: 'WRITING • TASK 1.1',
        partBadge: 'Part 1',
        recTime: 'Tavsiya etilgan vaqt: ~25 daq',
        ctxLabel: 'XAT',
        ctxText: activeTest.part1Context,
        task: activeTest.task11
      };
    }
    if (key === '1.2') {
      return {
        headerEyebrow: 'WRITING • TASK 1.2',
        partBadge: 'Part 1',
        recTime: 'Tavsiya etilgan vaqt: ~25 daq',
        ctxLabel: 'XAT',
        ctxText: activeTest.part1Context,
        task: activeTest.task12
      };
    }
    return {
      headerEyebrow: 'WRITING • PART 2',
      partBadge: 'Part 2',
      recTime: 'Tavsiya etilgan vaqt: ~35 daq',
      ctxLabel: 'MUHOKAMA',
      ctxText: activeTest.part2Context,
      task: activeTest.part2
    };
  }

  function updateTimerDOM() {
    const timeEl = document.getElementById('cefr-w-timer-text');
    const ringEl = document.getElementById('cefr-w-timer-ring');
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

  function updateWordCountDOM() {
    const meta = getTaskMeta(activeTaskKey);
    const wc = countWords(answers[activeTaskKey]);
    const pillEl = document.getElementById('cefr-w-word-pill');
    if (pillEl) {
      const ok = wc >= meta.task.minWords;
      pillEl.className = `cefr-w-word-pill ${ok ? 'is-ok' : ''}`;
      pillEl.innerHTML = `<strong>${wc} so‘z</strong> / ${meta.task.targetDisplay}`;
    }
    const tabCntEl = document.querySelector(`[data-w-tab-cnt="${activeTaskKey}"]`);
    if (tabCntEl) {
      tabCntEl.textContent = String(wc);
    }
  }

  function renderStage() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;
    const meta = getTaskMeta(activeTaskKey);
    const wc11 = countWords(answers['1.1']);
    const wc12 = countWords(answers['1.2']);
    const wc2 = countWords(answers['2']);
    const curWc = countWords(answers[activeTaskKey]);
    const curOk = curWc >= meta.task.minWords;

    const r = 19;
    const circ = 2 * Math.PI * r;
    const frac = Math.max(0, Math.min(1, remainingSec / TOTAL_SECONDS));
    const dashOffset = circ * (1 - frac);
    const ringColor = getRingColor();
    const isWarn = remainingSec > 0 && remainingSec <= WARN_SECONDS;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-writing-shell">
        <!-- 1. YUQORI RASMIY PANEL -->
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="cefr-w-exit-btn" title="Imtihondan chiqish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#78716C;text-transform:uppercase;">
                ${esc(meta.headerEyebrow)}
              </div>
              <div style="font-size:15px;font-weight:800;color:#111827;">${esc(activeTest.shortTitle)}</div>
            </div>
          </div>

          <div class="cefr-w-tabs">
            <button type="button" class="cefr-w-tab ${activeTaskKey === '1.1' ? 'active' : ''}" data-w-switch="1.1">
              <span>1.1</span>
              <small data-w-tab-cnt="1.1">${wc11}</small>
            </button>
            <button type="button" class="cefr-w-tab ${activeTaskKey === '1.2' ? 'active' : ''}" data-w-switch="1.2">
              <span>1.2</span>
              <small data-w-tab-cnt="1.2">${wc12}</small>
            </button>
            <button type="button" class="cefr-w-tab ${activeTaskKey === '2' ? 'active' : ''}" data-w-switch="2">
              <span>2</span>
              <small data-w-tab-cnt="2">${wc2}</small>
            </button>
          </div>

          <div style="display:flex;align-items:center;gap:10px;">
            <div class="cefr-w-mini-timer" title="Qolgan umumiy vaqt (60 daqiqa)">
              <svg width="46" height="46" viewBox="0 0 46 46">
                <circle cx="23" cy="23" r="${r}" fill="#FFFFFF" stroke="#EAE4D7" stroke-width="3.5"></circle>
                <circle
                  id="cefr-w-timer-ring"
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
              <span id="cefr-w-timer-text" style="color:${isWarn ? '#CA8A04' : '#111827'};">${formatMMSS(remainingSec)}</span>
            </div>

            <button type="button" class="cefr-circle-btn" id="cefr-w-overview-btn" title="Topshiriqlar holati va topshirish">
              ⊞
            </button>
          </div>
        </header>

        <!-- 2. 2 USTUNLI WRITING SAHNASI -->
        <div class="cefr-w-stage">
          <!-- CHAP USTUN: XAT + TOPSHIRIQ -->
          <div class="cefr-w-left-col">
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:14px;">
              <span class="cefr-w-part-pill">${esc(meta.partBadge)}</span>
              <span style="font-size:12.5px;font-weight:600;color:#78716C;">${esc(meta.recTime)}</span>
            </div>

            <div class="cefr-w-letter-card">
              <div class="cefr-eyebrow" style="color:#5B6399;margin-bottom:10px;">${esc(meta.ctxLabel)}</div>
              <div class="cefr-w-letter-text">${esc(meta.ctxText)}</div>
            </div>

            <div class="cefr-w-task-card">
              <div class="cefr-eyebrow" style="margin-bottom:10px;">${esc(meta.task.eyebrow)}</div>
              <h2 class="cefr-w-task-title">${esc(meta.task.title)}</h2>
              <p class="cefr-w-task-body">${esc(meta.task.instruction)}</p>
              <p class="cefr-w-task-wordnote">${esc(meta.task.wordNote)}</p>
              <div class="cefr-w-task-req">${esc(meta.task.reqLabel)}</div>
            </div>
          </div>

          <!-- O'NG USTUN: TOZA YOZISH MAYDONI + SO'Z HISOBLAGICH -->
          <div class="cefr-w-right-col">
            <div class="cefr-w-editor-card">
              <textarea
                id="cefr-w-textarea"
                class="cefr-w-textarea"
                placeholder="Javobingizni shu yerga yozing..."
                spellcheck="false"
              >${esc(answers[activeTaskKey])}</textarea>
            </div>

            <div class="cefr-w-editor-footer">
              <span id="cefr-w-word-pill" class="cefr-w-word-pill ${curOk ? 'is-ok' : ''}">
                <strong>${curWc} so‘z</strong> / ${meta.task.targetDisplay}
              </span>

              <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
                ${
                  activeTaskKey === '1.1'
                    ? `<button type="button" class="btn btn-outline btn-sm" id="cefr-w-next-btn">Task 1.2 ga o‘tish →</button>`
                    : activeTaskKey === '1.2'
                      ? `<button type="button" class="btn btn-outline btn-sm" id="cefr-w-next-btn">Part 2 ga o‘tish →</button>`
                      : ''
                }
                <button type="button" class="btn btn-sm cefr-w-submit-btn" id="cefr-w-finish-btn">
                  ✓ Yozma ishni yakunlash
                </button>
              </div>
            </div>
          </div>
        </div>

        ${
          overviewOpen
            ? `
          <div class="cefr-w-modal-backdrop" id="cefr-w-modal-backdrop">
            <div class="cefr-w-modal-card">
              <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:14px;">
                <h3 style="margin:0;font-size:17px;font-weight:800;">Topshiriqlar holati</h3>
                <button type="button" class="cefr-circle-btn" id="cefr-w-modal-close" style="width:32px;height:32px;font-size:14px;">✕</button>
              </div>
              <div class="list-stack" style="gap:10px;margin-bottom:18px;">
                ${[
                  { k: '1.1', name: 'Task 1.1 — Informal letter', wc: wc11, req: activeTest.task11.targetDisplay, min: activeTest.task11.minWords },
                  { k: '1.2', name: 'Task 1.2 — Formal letter', wc: wc12, req: activeTest.task12.targetDisplay, min: activeTest.task12.minWords },
                  { k: '2', name: 'Part 2 — Online discussion', wc: wc2, req: activeTest.part2.targetDisplay, min: activeTest.part2.minWords }
                ]
                  .map(
                    (row) => `
                  <button type="button" class="cefr-w-ov-row" data-w-ov-jump="${row.k}">
                    <div style="text-align:left;">
                      <div style="font-size:13.5px;font-weight:800;color:#111827;">${esc(row.name)}</div>
                      <div style="font-size:11.5px;color:#78716C;">Talab: ${row.req} so‘z</div>
                    </div>
                    <span class="cefr-w-word-pill ${row.wc >= row.min ? 'is-ok' : ''}">
                      <strong>${row.wc} so‘z</strong>
                    </span>
                  </button>
                `
                  )
                  .join('')}
              </div>
              <div style="display:flex;justify-content:flex-end;gap:10px;">
                <button type="button" class="btn btn-outline btn-sm" id="cefr-w-modal-cancel">Davom etish</button>
                <button type="button" class="btn btn-sm cefr-w-submit-btn" id="cefr-w-modal-submit">✓ Imtihonni yakunlash</button>
              </div>
            </div>
          </div>
        `
            : ''
        }
      </section>
    `;

    // Hodisalar
    const textarea = document.getElementById('cefr-w-textarea');
    textarea?.addEventListener('input', () => {
      answers[activeTaskKey] = textarea.value;
      updateWordCountDOM();
    });

    mountContainer.querySelectorAll('[data-w-switch]').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeTaskKey = btn.dataset.wSwitch;
        renderStage();
        document.getElementById('cefr-w-textarea')?.focus();
      });
    });

    document.getElementById('cefr-w-next-btn')?.addEventListener('click', () => {
      activeTaskKey = activeTaskKey === '1.1' ? '1.2' : '2';
      renderStage();
      document.getElementById('cefr-w-textarea')?.focus();
    });

    document.getElementById('cefr-w-exit-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-w-overview-btn')?.addEventListener('click', () => {
      overviewOpen = true;
      renderStage();
    });

    document.getElementById('cefr-w-finish-btn')?.addEventListener('click', () => {
      finishCefrWriting();
    });

    document.getElementById('cefr-w-modal-close')?.addEventListener('click', () => {
      overviewOpen = false;
      renderStage();
    });
    document.getElementById('cefr-w-modal-cancel')?.addEventListener('click', () => {
      overviewOpen = false;
      renderStage();
    });
    document.getElementById('cefr-w-modal-backdrop')?.addEventListener('click', (e) => {
      if (e.target.id === 'cefr-w-modal-backdrop') {
        overviewOpen = false;
        renderStage();
      }
    });
    document.getElementById('cefr-w-modal-submit')?.addEventListener('click', () => {
      finishCefrWriting();
    });
    mountContainer.querySelectorAll('[data-w-ov-jump]').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeTaskKey = btn.dataset.wOvJump;
        overviewOpen = false;
        renderStage();
        document.getElementById('cefr-w-textarea')?.focus();
      });
    });
  }

  function finishCefrWriting() {
    cleanupAll();
    const wc11 = countWords(answers['1.1']);
    const wc12 = countWords(answers['1.2']);
    const wc2 = countWords(answers['2']);
    const totalWords = wc11 + wc12 + wc2;

    // 75 ballik CEFR Multilevel Writing baholash (taxminiy frontend hisob)
    const s11 = Math.min(1, wc11 / 48);
    const s12 = Math.min(1, wc12 / 120);
    const s2 = Math.min(1, wc2 / 180);
    const ratio = s11 * 0.2 + s12 * 0.35 + s2 * 0.45;
    const pts = Math.min(73, Math.max(25, Math.round(25 + ratio * 46)));
    const cefrCode = pts >= 65 ? 'C1' : pts >= 51 ? 'B2' : pts >= 38 ? 'B1' : 'A2';
    const cefrSub =
      cefrCode === 'C1'
        ? 'Advanced (65–75 ball)'
        : cefrCode === 'B2'
          ? 'Upper-Intermediate (51–64 ball)'
          : cefrCode === 'B1'
            ? 'Intermediate (38–50 ball)'
            : 'Elementary';

    const combinedText = [
      `--- TASK 1.1 (Informal letter • ${wc11} so'z) ---\n${answers['1.1'] || '(yozilmagan)'}`,
      `--- TASK 1.2 (Formal letter • ${wc12} so'z) ---\n${answers['1.2'] || '(yozilmagan)'}`,
      `--- PART 2 (Online discussion • ${wc2} so'z) ---\n${answers['2'] || '(yozilmagan)'}`
    ].join('\n\n');

    if (onCompleteCallback) {
      onCompleteCallback({
        skill: 'writing',
        pts,
        cefrCode,
        cefrSub,
        totalWords,
        combinedText,
        scorePct: Math.round((pts / 75) * 100)
      });
      return;
    }

    const savedAttempt = App.store.saveExamAttempt({
      examId: 'cefr-level',
      examTitle: activeTest ? activeTest.title : 'CEFR Writing Mock',
      examType: 'cefr',
      recCourseId: cefrCode === 'B2' || cefrCode === 'C1' ? 'crs-6' : 'crs-1',
      overallLabel: `${cefrCode} (${pts} ball)`,
      overallSub: cefrSub,
      scorePct: Math.round((pts / 75) * 100),
      writingText: combinedText,
      writingWordCount: totalWords,
      skills: {
        taskAchievement: Math.round(45 + ratio * 50),
        coherence: Math.round(48 + ratio * 46),
        vocabulary: Math.round(46 + ratio * 48),
        grammar: Math.round(44 + ratio * 49)
      }
    });

    App.toast(`CEFR Writing yakunlandi! Taxminiy natija: ${cefrCode} (${pts}/75 ball)`, 'success');
    renderSummary(savedAttempt, pts, cefrCode, cefrSub, { wc11, wc12, wc2, totalWords });
  }

  function renderSummary(attempt, pts, cefrCode, cefrSub, stats) {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    const items = [
      {
        label: 'Task 1.1 — Informal letter',
        wc: stats.wc11,
        target: activeTest.task11.targetDisplay,
        ok: stats.wc11 >= activeTest.task11.minWords,
        text: answers['1.1']
      },
      {
        label: 'Task 1.2 — Formal letter',
        wc: stats.wc12,
        target: activeTest.task12.targetDisplay,
        ok: stats.wc12 >= activeTest.task12.minWords,
        text: answers['1.2']
      },
      {
        label: 'Part 2 — Online discussion',
        wc: stats.wc2,
        target: activeTest.part2.targetDisplay,
        ok: stats.wc2 >= activeTest.part2.minWords,
        text: answers['2']
      }
    ];

    mountContainer.innerHTML = `
      <div style="max-width:920px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="cefr-w-sum-back">
            ${App.icon('arrowLeft')} Imtihon kutubxonasiga qaytish
          </button>
          <span class="badge badge-primary">CEFR Multilevel Writing (75 ballik tizim)</span>
        </div>

        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">✓ Writing imtihoni yakunlandi</span>
            <h1 style="font-size:var(--text-xl);color:#FFFFFF;margin:0 0 6px;">${esc(activeTest.title)}</h1>
            <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.84);margin:0;">
              ${esc(cefrSub)} • Jami yozilgan so‘zlar: ${stats.totalWords} ta (Task 1.1: ${stats.wc11}, Task 1.2: ${stats.wc12}, Part 2: ${stats.wc2})
            </p>
          </div>
          <div class="exam-score-circle">
            <strong>${esc(cefrCode)}</strong>
            <span>${pts} / 75 ball</span>
          </div>
        </section>

        <section class="card" style="padding:20px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 14px;">✍️ Yozgan javoblaringiz (3 ta topshiriq)</h2>
          <div class="list-stack" style="gap:12px;">
            ${items
              .map(
                (it) => `
              <div style="padding:14px 16px;border-radius:var(--radius-lg);background:var(--bg-surface-alt);border:1px solid var(--border-color);">
                <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:8px;">
                  <strong style="font-size:13.5px;color:var(--text-primary);">${esc(it.label)}</strong>
                  <span class="cefr-w-word-pill ${it.ok ? 'is-ok' : ''}">
                    <strong>${it.wc} so‘z</strong> / ${it.target} ${it.ok ? '✓' : ''}
                  </span>
                </div>
                <p style="margin:0;font-size:13px;line-height:1.65;color:var(--text-secondary);white-space:pre-wrap;">
                  ${it.text ? esc(it.text) : '<em>Javob yozilmagan</em>'}
                </p>
              </div>
            `
              )
              .join('')}
          </div>
        </section>

        <div style="display:flex;justify-content:flex-end;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline" id="cefr-w-sum-retry">↻ Qayta yozish</button>
        </div>
      </div>
    `;

    document.getElementById('cefr-w-sum-back')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('cefr-w-sum-retry')?.addEventListener('click', () => {
      const idx = CEFR_WRITING_TESTS.findIndex((t) => t.id === activeTest.id);
      launch(mountContainer, idx >= 0 ? idx : 0, onExitCallback);
    });
  }

  function renderPreCheck() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-precheck-shell">
        <div class="cefr-precheck-card">
          <div class="cefr-precheck-icon">✍️</div>
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">CEFR MULTILEVEL • WRITING</div>
          <h1 class="cefr-precheck-title">${esc(activeTest.shortTitle)}</h1>
          <p class="cefr-precheck-sub">
            Imtihonni boshlashni tasdiqlang — 60 daqiqalik taymer darhol ishga tushadi.
          </p>

          <div class="cefr-precheck-facts">
            <div><strong>60 daqiqa</strong><span>Umumiy vaqt</span></div>
            <div><strong>Part 1 (1.1 & 1.2)</strong><span>~50 + 120–150 so‘z</span></div>
            <div><strong>Part 2</strong><span>180–200 so‘z</span></div>
          </div>

          <ul class="cefr-precheck-rules">
            <li><strong>Task 1.1 (Informal letter)</strong> — do‘st yoki tanishga qisqa xat (~50 so‘z).</li>
            <li><strong>Task 1.2 (Formal letter)</strong> — tashkilot, boshliq yoki ustozga rasmiy xat (120–150 so‘z).</li>
            <li><strong>Part 2 (Online discussion)</strong> — mavzu bo‘yicha fikr va dalillar (180–200 so‘z).</li>
          </ul>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="cefr-w-pre-cancel">← Orqaga</button>
            <button type="button" class="btn cefr-w-submit-btn" id="cefr-w-pre-start">Imtihonni boshlash →</button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('cefr-w-pre-cancel')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-w-pre-start')?.addEventListener('click', () => {
      renderStage();
      timerId = setInterval(() => {
        remainingSec -= 1;
        updateTimerDOM();
        if (remainingSec <= 0) {
          stopTimer();
          App.toast('60 daqiqa vaqt tugadi! Yozma ishingiz avtomatik saqlandi.', 'warning');
          finishCefrWriting();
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
    activeTest = CEFR_WRITING_TESTS[testIndex % CEFR_WRITING_TESTS.length];
    activeTaskKey = '1.1';
    remainingSec = TOTAL_SECONDS;
    answers = { '1.1': '', '1.2': '', '2': '' };
    overviewOpen = false;
    renderPreCheck();
  }

  App.cefrWriting = { launch, cleanupAll };
})(window.EduSphere = window.EduSphere || {});
