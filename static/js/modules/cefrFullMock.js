/* ============================================================================
   EDUSPHERE — RASMIY CEFR (MULTILEVEL) FULL MOCK TEST ORKESTRATORI
   Barcha 4 ta rasmiy bo'limni ketma-ket to'liq oynada o'tkazadi:
   1. Listening (6 Part • 40 savol • 40 daq)
   2. Reading   (5 Part • 35 savol • 60 daq)
   3. Writing   (2 Part • 3 topshiriq • 60 daq)
   4. Speaking  (4 qism • 1.1, 1.2, 2, 3 • ~15 daq)
   Yakunda rasmiy 75 ballik CEFR Multilevel umumiy natija sertifikati va
   ustozga tekshirtirish integratsiyasi taqdim etiladi.
   ============================================================================ */

(function (App) {
  'use strict';

  const STAGES = [
    {
      key: 'listening',
      num: 1,
      icon: '🎧',
      title: 'Listening',
      meta: '6 Part • 40 savol • 40 daq',
      mod: () => App.cefrListening
    },
    {
      key: 'reading',
      num: 2,
      icon: '📖',
      title: 'Reading',
      meta: '5 Part • 35 savol • 60 daq',
      mod: () => App.cefrReading
    },
    {
      key: 'writing',
      num: 3,
      icon: '✍️',
      title: 'Writing',
      meta: '2 Part (1.1, 1.2, 2) • 60 daq',
      mod: () => App.cefrWriting
    },
    {
      key: 'speaking',
      num: 4,
      icon: '🎙',
      title: 'Speaking',
      meta: '4 qism (1.1, 1.2, 2, 3) • ~15 daq',
      mod: () => App.cefrSpeaking
    }
  ];

  let mountContainer = null;
  let onExitCallback = null;
  let currentTestIdx = 0;
  let stageResults = {};

  function cleanupAll() {
    App.cefrListening?.cleanupAll?.();
    App.cefrReading?.cleanupAll?.();
    App.cefrWriting?.cleanupAll?.();
    App.cefrSpeaking?.cleanupAll?.();
    document.body.style.overflow = '';
  }

  function renderWelcome() {
    if (!mountContainer) return;
    document.body.style.overflow = 'hidden';

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-precheck-shell">
        <div class="cefr-precheck-card" style="max-width:680px;">
          <div class="cefr-precheck-icon">🏆</div>
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">RASMIY CEFR MULTILEVEL • FULL MOCK TEST</div>
          <h1 class="cefr-precheck-title">CEFR Full Mock Test ${currentTestIdx + 1}</h1>
          <p class="cefr-precheck-sub">
            Haqiqiy imtihon tartibida barcha 4 ta ko‘nikmani ketma-ket topshiring va rasmiy 75 ballik umumiy CEFR darajangizni oling.
          </p>

          <div class="cefr-fm-roadmap">
            ${STAGES.map(
              (st) => `
              <div class="cefr-fm-step-card">
                <span class="cefr-fm-step-num">${st.num}</span>
                <div style="min-width:0;">
                  <strong style="font-size:14px;color:#111827;display:block;">${st.icon} ${st.title}</strong>
                  <span style="font-size:11.5px;color:#78716C;">${st.meta}</span>
                </div>
              </div>
            `
            ).join('')}
          </div>

          <ul class="cefr-precheck-rules">
            <li>Har bir bo‘lim oldidan qurilma (karnay/mikrofon) va qoidalar tekshiruvi chiqadi.</li>
            <li>Barcha 4 bo‘lim yakunlangach <strong>Listening, Reading, Writing va Speaking</strong> bo‘yicha umumiy 75 ballik sertifikat shakllanadi.</li>
          </ul>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="cefr-fm-cancel">← Orqaga</button>
            <button type="button" class="btn cefr-w-submit-btn" id="cefr-fm-start">
              1-bo‘lim: Listeningni boshlash →
            </button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('cefr-fm-cancel')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-fm-start')?.addEventListener('click', () => {
      runStage(0);
    });
  }

  function renderTransition(completedIdx) {
    if (!mountContainer) return;
    document.body.style.overflow = 'hidden';
    const doneStage = STAGES[completedIdx];
    const nextStage = STAGES[completedIdx + 1];
    const res = stageResults[doneStage.key];

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-precheck-shell">
        <div class="cefr-precheck-card" style="max-width:640px;">
          <div class="cefr-precheck-icon">✓</div>
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">
            FULL MOCK TEST • ${completedIdx + 1} / 4 BO‘LIM YAKUNLANDI
          </div>
          <h1 class="cefr-precheck-title">${doneStage.icon} ${doneStage.title} yakunlandi!</h1>
          <p class="cefr-precheck-sub">
            Ushbu bo‘lim bo‘yicha dastlabki natijangiz saqlandi: <strong>${res.pts} / 75 ball (${res.cefrCode})</strong>.
            Endi keyingi bo‘limga o‘tishingiz mumkin.
          </p>

          <div class="cefr-fm-roadmap">
            ${STAGES.map((st, idx) => {
              const r = stageResults[st.key];
              const isDone = idx <= completedIdx;
              const isNext = idx === completedIdx + 1;
              return `
                <div class="cefr-fm-step-card ${isDone ? 'is-done' : isNext ? 'is-next' : ''}">
                  <span class="cefr-fm-step-num">${isDone ? '✓' : st.num}</span>
                  <div style="min-width:0;">
                    <strong style="font-size:13.5px;color:#111827;display:block;">${st.icon} ${st.title}</strong>
                    <span style="font-size:11.5px;color:${isDone ? '#174D3A' : '#78716C'};font-weight:${isDone ? '700' : '500'};">
                      ${isDone && r ? `${r.pts}/75 (${r.cefrCode})` : st.meta}
                    </span>
                  </div>
                </div>
              `;
            }).join('')}
          </div>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="cefr-fm-tr-exit">Imtihondan chiqish</button>
            <button type="button" class="btn cefr-w-submit-btn" id="cefr-fm-tr-next">
              ${nextStage.num}-bo‘lim: ${nextStage.title} →
            </button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('cefr-fm-tr-exit')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('cefr-fm-tr-next')?.addEventListener('click', () => {
      runStage(completedIdx + 1);
    });
  }

  function runStage(idx) {
    const st = STAGES[idx];
    const mod = st && st.mod ? st.mod() : null;
    if (!mod) {
      cleanupAll();
      if (onExitCallback) onExitCallback();
      return;
    }

    mod.launch(
      mountContainer,
      currentTestIdx,
      () => {
        cleanupAll();
        if (onExitCallback) onExitCallback();
      },
      (result) => {
        stageResults[st.key] = result;
        if (idx < STAGES.length - 1) {
          renderTransition(idx);
        } else {
          finishFullMock();
        }
      }
    );
  }

  function finishFullMock() {
    cleanupAll();
    const esc = App.utils.escapeHtml;
    const l = stageResults.listening || { pts: 0, cefrCode: 'A2', scorePct: 0 };
    const r = stageResults.reading || { pts: 0, cefrCode: 'A2', scorePct: 0 };
    const w = stageResults.writing || { pts: 0, cefrCode: 'A2', scorePct: 0, combinedText: '', totalWords: 0 };
    const s = stageResults.speaking || { pts: 0, cefrCode: 'A2', scorePct: 0, speakingSec: 0 };

    const overallPts = Math.round((l.pts + r.pts + w.pts + s.pts) / 4);
    const overallCode = overallPts >= 65 ? 'C1' : overallPts >= 51 ? 'B2' : overallPts >= 38 ? 'B1' : 'A2';
    const overallSub =
      overallCode === 'C1'
        ? 'Advanced (65–75 ball)'
        : overallCode === 'B2'
          ? 'Upper-Intermediate (51–64 ball)'
          : overallCode === 'B1'
            ? 'Intermediate (38–50 ball)'
            : 'Elementary';

    const savedAttempt = App.store.saveExamAttempt({
      examId: 'cefr-level',
      examTitle: `CEFR Full Mock Test ${currentTestIdx + 1}`,
      examType: 'cefr',
      recCourseId: overallCode === 'B2' || overallCode === 'C1' ? 'crs-6' : 'crs-1',
      overallLabel: `${overallCode} (${overallPts} ball)`,
      overallSub,
      scorePct: Math.round((overallPts / 75) * 100),
      writingText: w.combinedText || '',
      writingWordCount: w.totalWords || 0,
      speakingSec: s.speakingSec || 0,
      skills: {
        listening: l.scorePct,
        reading: r.scorePct,
        writing: w.scorePct,
        speaking: s.scorePct
      }
    });

    App.toast(`CEFR Full Mock yakunlandi! Umumiy daraja: ${overallCode} (${overallPts}/75 ball)`, 'success');

    const rows = [
      { icon: '🎧', name: 'Listening (40 savol)', pts: l.pts, code: l.cefrCode, detail: `${l.correct ?? 0}/40 to‘g‘ri` },
      { icon: '📖', name: 'Reading (35 savol)', pts: r.pts, code: r.cefrCode, detail: `${r.correct ?? 0}/35 to‘g‘ri` },
      { icon: '✍️', name: 'Writing (3 topshiriq)', pts: w.pts, code: w.cefrCode, detail: `${w.totalWords ?? 0} so‘z yozildi` },
      { icon: '🎙', name: 'Speaking (4 qism)', pts: s.pts, code: s.cefrCode, detail: `${s.recordingsCount ?? 0} ta javob` }
    ];

    mountContainer.innerHTML = `
      <div style="max-width:940px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="cefr-fm-sum-back">
            ${App.icon('arrowLeft')} Imtihon kutubxonasiga qaytish
          </button>
          <span class="badge badge-primary">CEFR Multilevel Full Mock Sertifikati (75 ball)</span>
        </div>

        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">🏆 Barcha 4 ta ko‘nikma yakunlandi</span>
            <h1 style="font-size:var(--text-xl);color:#FFFFFF;margin:0 0 6px;">CEFR Full Mock Test ${currentTestIdx + 1}</h1>
            <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.86);margin:0;">
              Rasmiy 75 ballik shkala bo‘yicha umumiy natija: <strong>${esc(overallSub)}</strong>
            </p>
          </div>
          <div class="exam-score-circle">
            <strong>${esc(overallCode)}</strong>
            <span>${overallPts} / 75 ball</span>
          </div>
        </section>

        <section class="card" style="padding:22px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 16px;">📊 4 ta ko‘nikma kesimidagi natijalar</h2>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;">
            ${rows
              .map((row) => {
                const pct = Math.min(100, Math.round((row.pts / 75) * 100));
                return `
                <div style="padding:16px;border-radius:16px;background:var(--bg-surface-alt);border:1px solid var(--border-color);">
                  <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:8px;">
                    <strong style="font-size:14px;">${row.icon} ${esc(row.name)}</strong>
                    <span class="cefr-w-word-pill ${row.pts >= 51 ? 'is-ok' : ''}">
                      <strong>${row.pts}/75 (${row.code})</strong>
                    </span>
                  </div>
                  <div class="cefr-mic-meter-track" style="margin-bottom:6px;">
                    <div class="cefr-mic-meter-fill" style="width:${pct}%;"></div>
                  </div>
                  <div style="font-size:12px;color:var(--text-secondary);">${esc(row.detail)}</div>
                </div>
              `;
              })
              .join('')}
          </div>
        </section>

        <div style="display:flex;justify-content:flex-end;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline" id="cefr-fm-sum-retry">↻ Qayta topshirish</button>
        </div>
      </div>
    `;

    document.getElementById('cefr-fm-sum-back')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('cefr-fm-sum-retry')?.addEventListener('click', () => {
      launch(mountContainer, currentTestIdx, onExitCallback);
    });
  }

  function launch(container, testIndex = 0, onExit = null) {
    cleanupAll();
    mountContainer = container;
    onExitCallback = onExit;
    currentTestIdx = testIndex;
    stageResults = {};
    renderWelcome();
  }

  App.cefrFullMock = { launch, cleanupAll };
})(window.EduSphere = window.EduSphere || {});
