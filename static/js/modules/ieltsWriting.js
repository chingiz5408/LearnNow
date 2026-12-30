/* ============================================================================
   EDUSPHERE — RASMIY COMPUTER-DELIVERED IELTS ACADEMIC WRITING SIMULYATORI
   Rasmiy IELTS Academic Writing standarti (60 daqiqa, 2 ta Task, Band 0–9):
   • Task 1 (~20 daq • kamida 150 so'z • 1/3 ball): Haqiqiy SVG akademik grafik tahlili
   • Task 2 (~40 daq • kamida 250 so'z • 2/3 ball): Akademik esse (Opinion / Discussion)
   To'liq oyna (full-viewport), 60:00 doiraviy taymer (#174D3A -> oxirgi 5 daq sariq),
   jonli so'z hisoblagich va ustozga tekshirtirish integratsiyasi.
   ============================================================================ */

(function (App) {
  'use strict';

  function renderRenewableLineChartSVG() {
    return `
      <svg viewBox="0 0 540 280" style="width:100%;height:auto;display:block;" role="img" aria-label="Renewable Electricity Generation 2010-2024">
        <rect x="0" y="0" width="540" height="280" rx="12" fill="#FBF9F4"/>
        <text x="270" y="24" text-anchor="middle" font-size="13" font-weight="800" fill="#111827">
          Renewable Electricity Share (% of Total), 2010 – 2024
        </text>
        <!-- Gridlines Y: 0%, 20%, 40%, 60% -->
        <line x1="56" y1="224" x2="508" y2="224" stroke="#D6CFC2" stroke-width="1.2"/>
        <line x1="56" y1="170" x2="508" y2="170" stroke="#EAE4D7" stroke-dasharray="4 4"/>
        <line x1="56" y1="116" x2="508" y2="116" stroke="#EAE4D7" stroke-dasharray="4 4"/>
        <line x1="56" y1="62" x2="508" y2="62" stroke="#EAE4D7" stroke-dasharray="4 4"/>
        <text x="46" y="228" text-anchor="end" font-size="10.5" fill="#78716C">0%</text>
        <text x="46" y="174" text-anchor="end" font-size="10.5" fill="#78716C">20%</text>
        <text x="46" y="120" text-anchor="end" font-size="10.5" fill="#78716C">40%</text>
        <text x="46" y="66" text-anchor="end" font-size="10.5" fill="#78716C">60%</text>

        <!-- X Axis Labels: 2010, 2014, 2018, 2022, 2024 -->
        <text x="80" y="244" text-anchor="middle" font-size="10.5" font-weight="700" fill="#44403C">2010</text>
        <text x="182" y="244" text-anchor="middle" font-size="10.5" font-weight="700" fill="#44403C">2014</text>
        <text x="284" y="244" text-anchor="middle" font-size="10.5" font-weight="700" fill="#44403C">2018</text>
        <text x="386" y="244" text-anchor="middle" font-size="10.5" font-weight="700" fill="#44403C">2022</text>
        <text x="488" y="244" text-anchor="middle" font-size="10.5" font-weight="700" fill="#44403C">2024</text>

        <!-- Germany (#174D3A): 17% -> 26% -> 38% -> 46% -> 56% -->
        <polyline fill="none" stroke="#174D3A" stroke-width="3" points="80,178 182,154 284,121 386,100 488,73"/>
        <circle cx="80" cy="178" r="4" fill="#174D3A"/><circle cx="182" cy="154" r="4" fill="#174D3A"/>
        <circle cx="284" cy="121" r="4" fill="#174D3A"/><circle cx="386" cy="100" r="4" fill="#174D3A"/><circle cx="488" cy="73" r="4" fill="#174D3A"/>

        <!-- Spain (#2456F5): 31% -> 37% -> 39% -> 44% -> 52% -->
        <polyline fill="none" stroke="#2456F5" stroke-width="3" points="80,140 182,124 284,119 386,105 488,84"/>
        <circle cx="80" cy="140" r="4" fill="#2456F5"/><circle cx="182" cy="124" r="4" fill="#2456F5"/>
        <circle cx="284" cy="119" r="4" fill="#2456F5"/><circle cx="386" cy="105" r="4" fill="#2456F5"/><circle cx="488" cy="84" r="4" fill="#2456F5"/>

        <!-- Japan (#EA580C): 10% -> 13% -> 18% -> 22% -> 26% -->
        <polyline fill="none" stroke="#EA580C" stroke-width="3" points="80,197 182,189 284,175 386,165 488,154"/>
        <circle cx="80" cy="197" r="4" fill="#EA580C"/><circle cx="182" cy="189" r="4" fill="#EA580C"/>
        <circle cx="284" cy="175" r="4" fill="#EA580C"/><circle cx="386" cy="165" r="4" fill="#EA580C"/><circle cx="488" cy="154" r="4" fill="#EA580C"/>

        <!-- Uzbekistan (#CA8A04): 9% -> 10% -> 11% -> 14% -> 22% -->
        <polyline fill="none" stroke="#CA8A04" stroke-width="3" stroke-dasharray="6 3" points="80,200 182,197 284,194 386,186 488,165"/>
        <circle cx="80" cy="200" r="4" fill="#CA8A04"/><circle cx="182" cy="197" r="4" fill="#CA8A04"/>
        <circle cx="284" cy="194" r="4" fill="#CA8A04"/><circle cx="386" cy="186" r="4" fill="#CA8A04"/><circle cx="488" cy="165" r="4" fill="#CA8A04"/>

        <!-- Legend -->
        <g font-size="11" font-weight="700" fill="#292524">
          <rect x="82" y="258" width="12" height="4" rx="2" fill="#174D3A"/><text x="99" y="264">Germany (56%)</text>
          <rect x="200" y="258" width="12" height="4" rx="2" fill="#2456F5"/><text x="217" y="264">Spain (52%)</text>
          <rect x="302" y="258" width="12" height="4" rx="2" fill="#EA580C"/><text x="319" y="264">Japan (26%)</text>
          <rect x="404" y="258" width="12" height="4" rx="2" fill="#CA8A04"/><text x="421" y="264">Uzbekistan (22%)</text>
        </g>
      </svg>
    `;
  }

  function renderEnrolmentsBarChartSVG() {
    return `
      <svg viewBox="0 0 540 280" style="width:100%;height:auto;display:block;" role="img" aria-label="International Student Enrolments 2015 vs 2025">
        <rect x="0" y="0" width="540" height="280" rx="12" fill="#FBF9F4"/>
        <text x="270" y="24" text-anchor="middle" font-size="13" font-weight="800" fill="#111827">
          International University Enrolments (Thousands), 2015 vs 2025
        </text>
        <line x1="56" y1="220" x2="508" y2="220" stroke="#D6CFC2" stroke-width="1.2"/>
        <line x1="56" y1="168" x2="508" y2="168" stroke="#EAE4D7" stroke-dasharray="4 4"/>
        <line x1="56" y1="116" x2="508" y2="116" stroke="#EAE4D7" stroke-dasharray="4 4"/>
        <line x1="56" y1="64" x2="508" y2="64" stroke="#EAE4D7" stroke-dasharray="4 4"/>
        <text x="46" y="224" text-anchor="end" font-size="10.5" fill="#78716C">0k</text>
        <text x="46" y="172" text-anchor="end" font-size="10.5" fill="#78716C">50k</text>
        <text x="46" y="120" text-anchor="end" font-size="10.5" fill="#78716C">100k</text>
        <text x="46" y="68" text-anchor="end" font-size="10.5" fill="#78716C">150k</text>

        <!-- Computer Science: 45k -> 140k -->
        <rect x="86" y="173" width="32" height="47" rx="5" fill="#94A3B8"/>
        <rect x="122" y="74" width="32" height="146" rx="5" fill="#174D3A"/>
        <text x="120" y="238" text-anchor="middle" font-size="10.5" font-weight="700" fill="#44403C">Computer Sci</text>

        <!-- Business: 95k -> 115k -->
        <rect x="196" y="121" width="32" height="99" rx="5" fill="#94A3B8"/>
        <rect x="232" y="100" width="32" height="120" rx="5" fill="#174D3A"/>
        <text x="230" y="238" text-anchor="middle" font-size="10.5" font-weight="700" fill="#44403C">Business</text>

        <!-- Medicine: 52k -> 84k -->
        <rect x="306" y="166" width="32" height="54" rx="5" fill="#94A3B8"/>
        <rect x="342" y="132" width="32" height="88" rx="5" fill="#174D3A"/>
        <text x="340" y="238" text-anchor="middle" font-size="10.5" font-weight="700" fill="#44403C">Medicine</text>

        <!-- Languages: 60k -> 48k -->
        <rect x="416" y="157" width="32" height="63" rx="5" fill="#94A3B8"/>
        <rect x="452" y="170" width="32" height="50" rx="5" fill="#174D3A"/>
        <text x="450" y="238" text-anchor="middle" font-size="10.5" font-weight="700" fill="#44403C">Languages</text>

        <g font-size="11" font-weight="700" fill="#292524">
          <rect x="192" y="256" width="12" height="10" rx="3" fill="#94A3B8"/><text x="210" y="265">2015</text>
          <rect x="282" y="256" width="12" height="10" rx="3" fill="#174D3A"/><text x="300" y="265">2025</text>
        </g>
      </svg>
    `;
  }

  const IELTS_WRITING_TESTS = [
    {
      id: 'ielts-w-1',
      shortTitle: 'IELTS Writing • Test 1',
      title: 'IELTS Academic Writing — Test 1',
      task1: {
        eyebrow: 'WRITING • TASK 1 (1/3 BALL)',
        recTime: 'Tavsiya etilgan vaqt: ~20 daqiqa',
        title: 'Academic Task 1 — Line Graph Report',
        instruction:
          'The line graph below shows the percentage of total electricity generated from renewable sources in four countries between 2010 and 2024.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.',
        wordNote: 'Write at least 150 words.',
        minWords: 150,
        targetDisplay: '150+',
        chartHtml: renderRenewableLineChartSVG
      },
      task2: {
        eyebrow: 'WRITING • TASK 2 (2/3 BALL)',
        recTime: 'Tavsiya etilgan vaqt: ~40 daqiqa',
        title: 'Academic Task 2 — Essay',
        instruction:
          'Many companies now allow employees to work remotely from home instead of commuting to a traditional office every day.\n\nDo the advantages of this trend outweigh the disadvantages?\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.',
        wordNote: 'Write at least 250 words.',
        minWords: 250,
        targetDisplay: '250+'
      }
    },
    {
      id: 'ielts-w-2',
      shortTitle: 'IELTS Writing • Test 2',
      title: 'IELTS Academic Writing — Test 2',
      task1: {
        eyebrow: 'WRITING • TASK 1 (1/3 BALL)',
        recTime: 'Tavsiya etilgan vaqt: ~20 daqiqa',
        title: 'Academic Task 1 — Grouped Bar Chart',
        instruction:
          'The bar chart below compares the number of international students enrolled in four academic fields in 2015 and 2025.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.',
        wordNote: 'Write at least 150 words.',
        minWords: 150,
        targetDisplay: '150+',
        chartHtml: renderEnrolmentsBarChartSVG
      },
      task2: {
        eyebrow: 'WRITING • TASK 2 (2/3 BALL)',
        recTime: 'Tavsiya etilgan vaqt: ~40 daqiqa',
        title: 'Academic Task 2 — Discussion Essay',
        instruction:
          'Some people believe governments should invest mainly in free public transport to reduce urban traffic congestion, while others think building wider roads is more effective.\n\nDiscuss both views and give your own opinion.',
        wordNote: 'Write at least 250 words.',
        minWords: 250,
        targetDisplay: '250+'
      }
    }
  ];

  const TOTAL_SECONDS = 60 * 60;
  const WARN_SECONDS = 5 * 60;

  let mountContainer = null;
  let onExitCallback = null;
  let onCompleteCallback = null;
  let activeTest = null;
  let activeTaskKey = 'task1'; // 'task1' | 'task2'
  let remainingSec = TOTAL_SECONDS;
  let timerId = null;
  let answers = { task1: '', task2: '' };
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

  function roundHalfBand(val) {
    return Math.round(val * 2) / 2;
  }

  function stopTimer() {
    if (timerId) { clearInterval(timerId); timerId = null; }
  }

  function cleanupAll() {
    stopTimer();
    overviewOpen = false;
    document.body.style.overflow = '';
  }

  function updateTimerDOM() {
    const timeEl = document.getElementById('ielts-w-timer-text');
    const ringEl = document.getElementById('ielts-w-timer-ring');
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
    const task = activeTest[activeTaskKey];
    const wc = countWords(answers[activeTaskKey]);
    const pillEl = document.getElementById('ielts-w-word-pill');
    if (pillEl) {
      const ok = wc >= task.minWords;
      pillEl.className = `cefr-w-word-pill ${ok ? 'is-ok' : ''}`;
      pillEl.innerHTML = `<strong>${wc} so‘z</strong> / ${task.targetDisplay}`;
    }
    const tabEl = document.querySelector(`[data-iw-tab-cnt="${activeTaskKey}"]`);
    if (tabEl) tabEl.textContent = String(wc);
  }

  function renderStage() {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;
    const task = activeTest[activeTaskKey];
    const wc1 = countWords(answers.task1);
    const wc2 = countWords(answers.task2);
    const curWc = activeTaskKey === 'task1' ? wc1 : wc2;
    const curOk = curWc >= task.minWords;

    const r = 19;
    const circ = 2 * Math.PI * r;
    const frac = Math.max(0, Math.min(1, remainingSec / TOTAL_SECONDS));
    const dashOffset = circ * (1 - frac);
    const ringColor = getRingColor();
    const isWarn = remainingSec > 0 && remainingSec <= WARN_SECONDS;

    mountContainer.innerHTML = `
      <section class="cefr-exam-shell cefr-writing-shell">
        <header class="cefr-exam-header">
          <div style="display:flex;align-items:center;gap:12px;">
            <button type="button" class="cefr-circle-btn" id="ielts-w-exit-btn" title="Imtihondan chiqish">
              ${App.icon('chevronLeft')}
            </button>
            <div>
              <div style="font-size:10.5px;font-weight:800;letter-spacing:0.08em;color:#78716C;text-transform:uppercase;">
                ${esc(task.eyebrow)}
              </div>
              <div style="font-size:15px;font-weight:800;color:#111827;">${esc(activeTest.shortTitle)}</div>
            </div>
          </div>

          <div class="cefr-w-tabs">
            <button type="button" class="cefr-w-tab ${activeTaskKey === 'task1' ? 'active' : ''}" data-iw-switch="task1">
              <span>Task 1</span>
              <small data-iw-tab-cnt="task1">${wc1}</small>
            </button>
            <button type="button" class="cefr-w-tab ${activeTaskKey === 'task2' ? 'active' : ''}" data-iw-switch="task2">
              <span>Task 2</span>
              <small data-iw-tab-cnt="task2">${wc2}</small>
            </button>
          </div>

          <div style="display:flex;align-items:center;gap:10px;">
            <div class="cefr-w-mini-timer" title="Qolgan umumiy vaqt (60 daqiqa)">
              <svg width="46" height="46" viewBox="0 0 46 46">
                <circle cx="23" cy="23" r="${r}" fill="#FFFFFF" stroke="#EAE4D7" stroke-width="3.5"></circle>
                <circle
                  id="ielts-w-timer-ring"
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
              <span id="ielts-w-timer-text" style="color:${isWarn ? '#CA8A04' : '#111827'};">${formatMMSS(remainingSec)}</span>
            </div>
            <button type="button" class="cefr-circle-btn" id="ielts-w-overview-btn" title="Topshiriqlar holati">⊞</button>
          </div>
        </header>

        <div class="cefr-w-stage">
          <!-- CHAP USTUN: TOPSHIRIQ + SVG GRAFIK (TASK 1 UCHUN) -->
          <div class="cefr-w-left-col">
            <div style="display:flex;align-items:center;gap:10px;">
              <span class="cefr-w-part-pill">${activeTaskKey === 'task1' ? 'Task 1' : 'Task 2'}</span>
              <span style="font-size:12.5px;font-weight:600;color:#78716C;">${esc(task.recTime)}</span>
            </div>

            <div class="cefr-w-task-card">
              <div class="cefr-eyebrow" style="margin-bottom:8px;">${esc(task.title)}</div>
              <p class="cefr-w-task-body">${esc(task.instruction)}</p>
              <p class="cefr-w-task-wordnote" style="margin-bottom:0;">${esc(task.wordNote)}</p>
            </div>

            ${
              activeTaskKey === 'task1' && typeof task.chartHtml === 'function'
                ? `<div class="cefr-w-task-card" style="padding:16px;">${task.chartHtml()}</div>`
                : ''
            }
          </div>

          <!-- O'NG USTUN: TOZA YOZISH MAYDONI + SO'Z HISOBLAGICH -->
          <div class="cefr-w-right-col">
            <div class="cefr-w-editor-card">
              <textarea
                id="ielts-w-textarea"
                class="cefr-w-textarea"
                placeholder="Javobingizni shu yerga yozing..."
                spellcheck="false"
              >${esc(answers[activeTaskKey])}</textarea>
            </div>

            <div class="cefr-w-editor-footer">
              <span id="ielts-w-word-pill" class="cefr-w-word-pill ${curOk ? 'is-ok' : ''}">
                <strong>${curWc} so‘z</strong> / ${task.targetDisplay}
              </span>
              <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
                ${
                  activeTaskKey === 'task1'
                    ? `<button type="button" class="btn btn-outline btn-sm" id="ielts-w-switch-btn">Task 2 ga o‘tish →</button>`
                    : `<button type="button" class="btn btn-outline btn-sm" id="ielts-w-switch-btn">← Task 1 ga qaytish</button>`
                }
                <button type="button" class="btn btn-sm cefr-w-submit-btn" id="ielts-w-finish-btn">
                  ✓ Yozma ishni yakunlash
                </button>
              </div>
            </div>
          </div>
        </div>

        ${
          overviewOpen
            ? `
          <div class="cefr-w-modal-backdrop" id="ielts-w-modal-backdrop">
            <div class="cefr-w-modal-card">
              <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:14px;">
                <h3 style="margin:0;font-size:17px;font-weight:800;">IELTS Writing holati</h3>
                <button type="button" class="cefr-circle-btn" id="ielts-w-modal-close" style="width:32px;height:32px;font-size:14px;">✕</button>
              </div>
              <div class="list-stack" style="gap:10px;margin-bottom:18px;">
                <button type="button" class="cefr-w-ov-row" data-iw-ov-jump="task1">
                  <div style="text-align:left;">
                    <div style="font-size:13.5px;font-weight:800;color:#111827;">Task 1 — Academic Chart Report</div>
                    <div style="font-size:11.5px;color:#78716C;">Kamida 150 so‘z (1/3 ball)</div>
                  </div>
                  <span class="cefr-w-word-pill ${wc1 >= 150 ? 'is-ok' : ''}"><strong>${wc1} so‘z</strong></span>
                </button>
                <button type="button" class="cefr-w-ov-row" data-iw-ov-jump="task2">
                  <div style="text-align:left;">
                    <div style="font-size:13.5px;font-weight:800;color:#111827;">Task 2 — Academic Essay</div>
                    <div style="font-size:11.5px;color:#78716C;">Kamida 250 so‘z (2/3 ball)</div>
                  </div>
                  <span class="cefr-w-word-pill ${wc2 >= 250 ? 'is-ok' : ''}"><strong>${wc2} so‘z</strong></span>
                </button>
              </div>
              <div style="display:flex;justify-content:flex-end;gap:10px;">
                <button type="button" class="btn btn-outline btn-sm" id="ielts-w-modal-cancel">Davom etish</button>
                <button type="button" class="btn btn-sm cefr-w-submit-btn" id="ielts-w-modal-submit">✓ Imtihonni yakunlash</button>
              </div>
            </div>
          </div>
        `
            : ''
        }
      </section>
    `;

    const textarea = document.getElementById('ielts-w-textarea');
    textarea?.addEventListener('input', () => {
      answers[activeTaskKey] = textarea.value;
      updateWordCountDOM();
    });

    mountContainer.querySelectorAll('[data-iw-switch]').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeTaskKey = btn.dataset.iwSwitch;
        renderStage();
        document.getElementById('ielts-w-textarea')?.focus();
      });
    });

    document.getElementById('ielts-w-switch-btn')?.addEventListener('click', () => {
      activeTaskKey = activeTaskKey === 'task1' ? 'task2' : 'task1';
      renderStage();
      document.getElementById('ielts-w-textarea')?.focus();
    });

    document.getElementById('ielts-w-exit-btn')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('ielts-w-overview-btn')?.addEventListener('click', () => {
      overviewOpen = true;
      renderStage();
    });
    document.getElementById('ielts-w-finish-btn')?.addEventListener('click', finishIeltsWriting);
    document.getElementById('ielts-w-modal-close')?.addEventListener('click', () => { overviewOpen = false; renderStage(); });
    document.getElementById('ielts-w-modal-cancel')?.addEventListener('click', () => { overviewOpen = false; renderStage(); });
    document.getElementById('ielts-w-modal-backdrop')?.addEventListener('click', (e) => {
      if (e.target.id === 'ielts-w-modal-backdrop') { overviewOpen = false; renderStage(); }
    });
    document.getElementById('ielts-w-modal-submit')?.addEventListener('click', finishIeltsWriting);
    mountContainer.querySelectorAll('[data-iw-ov-jump]').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeTaskKey = btn.dataset.iwOvJump;
        overviewOpen = false;
        renderStage();
        document.getElementById('ielts-w-textarea')?.focus();
      });
    });
  }

  function finishIeltsWriting() {
    cleanupAll();
    const wc1 = countWords(answers.task1);
    const wc2 = countWords(answers.task2);
    const totalWords = wc1 + wc2;

    const r1 = Math.min(1, wc1 / 150);
    const r2 = Math.min(1, wc2 / 250);
    const weighted = r1 * (1 / 3) + r2 * (2 / 3);
    const band = roundHalfBand(Math.min(8.0, Math.max(4.0, 4.0 + weighted * 3.5)));
    const bandSub =
      band >= 7.0 ? 'Good User' : band >= 6.0 ? 'Competent User' : 'Modest / Limited User';

    const combinedText = [
      `--- TASK 1 (Academic Report • ${wc1} so'z) ---\n${answers.task1 || '(yozilmagan)'}`,
      `--- TASK 2 (Academic Essay • ${wc2} so'z) ---\n${answers.task2 || '(yozilmagan)'}`
    ].join('\n\n');

    if (onCompleteCallback) {
      onCompleteCallback({
        skill: 'writing',
        band,
        bandSub,
        totalWords,
        combinedText,
        scorePct: Math.round((band / 9) * 100)
      });
      return;
    }

    const savedAttempt = App.store.saveExamAttempt({
      examId: 'ielts-full',
      ieltsSkill: 'writing',
      examTitle: activeTest ? activeTest.title : 'IELTS Academic Writing Mock',
      examType: 'ielts',
      recCourseId: 'crs-6',
      overallLabel: `Band ${band.toFixed(1)}`,
      overallSub: bandSub,
      scorePct: Math.round((band / 9) * 100),
      writingText: combinedText,
      writingWordCount: totalWords,
      skills: { writing: band }
    });

    App.toast(`IELTS Writing yakunlandi! Taxminiy natija: Band ${band.toFixed(1)}`, 'success');
    renderSummary(savedAttempt, band, bandSub, { wc1, wc2, totalWords });
  }

  function renderSummary(attempt, band, bandSub, stats) {
    if (!mountContainer || !activeTest) return;
    const esc = App.utils.escapeHtml;

    mountContainer.innerHTML = `
      <div style="max-width:920px;margin:0 auto;" class="list-stack">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-outline btn-sm" id="iw-sum-back">
            ${App.icon('arrowLeft')} Imtihon kutubxonasiga qaytish
          </button>
          <span class="badge badge-primary">IELTS Academic Writing (Band 0–9)</span>
        </div>

        <section class="exam-result-hero">
          <div>
            <span class="badge badge-lime" style="margin-bottom:8px;">✓ IELTS Writing yakunlandi</span>
            <h1 style="font-size:var(--text-xl);color:#FFFFFF;margin:0 0 6px;">${esc(activeTest.title)}</h1>
            <p style="font-size:var(--text-xs);color:rgba(255,255,255,0.84);margin:0;">
              ${esc(bandSub)} • Jami yozilgan so‘zlar: ${stats.totalWords} ta (Task 1: ${stats.wc1}, Task 2: ${stats.wc2})
            </p>
          </div>
          <div class="exam-score-circle">
            <strong>${band.toFixed(1)}</strong>
            <span>IELTS Band</span>
          </div>
        </section>

        <section class="card" style="padding:20px;">
          <h2 style="font-size:var(--text-md);font-weight:800;margin:0 0 14px;">✍️ Yozgan javoblaringiz</h2>
          <div class="list-stack" style="gap:12px;">
            ${[
              { label: 'Task 1 — Academic Report (1/3 ball)', wc: stats.wc1, req: '150+', ok: stats.wc1 >= 150, text: answers.task1 },
              { label: 'Task 2 — Academic Essay (2/3 ball)', wc: stats.wc2, req: '250+', ok: stats.wc2 >= 250, text: answers.task2 }
            ]
              .map(
                (it) => `
              <div style="padding:14px 16px;border-radius:var(--radius-lg);background:var(--bg-surface-alt);border:1px solid var(--border-color);">
                <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:8px;">
                  <strong style="font-size:13.5px;color:var(--text-primary);">${esc(it.label)}</strong>
                  <span class="cefr-w-word-pill ${it.ok ? 'is-ok' : ''}">
                    <strong>${it.wc} so‘z</strong> / ${it.req} ${it.ok ? '✓' : ''}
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
          <button type="button" class="btn btn-outline" id="iw-sum-retry">↻ Qayta yozish</button>
        </div>
      </div>
    `;

    document.getElementById('iw-sum-back')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });
    document.getElementById('iw-sum-retry')?.addEventListener('click', () => {
      const idx = IELTS_WRITING_TESTS.findIndex((t) => t.id === activeTest.id);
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
          <div class="cefr-eyebrow" style="text-align:center;margin-bottom:6px;">IELTS ACADEMIC • WRITING</div>
          <h1 class="cefr-precheck-title">${esc(activeTest.shortTitle)}</h1>
          <p class="cefr-precheck-sub">
            Imtihonni boshlashni tasdiqlang — 60 daqiqalik taymer va 2 ta IELTS Writing topshirig‘i ochiladi.
          </p>

          <div class="cefr-precheck-facts">
            <div><strong>60 daqiqa</strong><span>Umumiy vaqt</span></div>
            <div><strong>Task 1 (150+)</strong><span>Grafik tahlili • 1/3</span></div>
            <div><strong>Task 2 (250+)</strong><span>Akademik esse • 2/3</span></div>
          </div>

          <ul class="cefr-precheck-rules">
            <li><strong>Task 1 (~20 daq)</strong>: Berilgan grafik/diagrammadagi asosiy trendlarni xolis tahlil qiling (kamida 150 so‘z).</li>
            <li><strong>Task 2 (~40 daq)</strong>: Berilgan mavzu bo‘yicha dalilli akademik esse yozing (kamida 250 so‘z, umumiy balning 2/3 qismi).</li>
          </ul>

          <div class="cefr-precheck-actions">
            <button type="button" class="btn btn-outline" id="ielts-w-pre-cancel">← Orqaga</button>
            <button type="button" class="btn cefr-w-submit-btn" id="ielts-w-pre-start">Imtihonni boshlash →</button>
          </div>
        </div>
      </section>
    `;

    document.getElementById('ielts-w-pre-cancel')?.addEventListener('click', () => {
      cleanupAll();
      if (onExitCallback) onExitCallback();
    });

    document.getElementById('ielts-w-pre-start')?.addEventListener('click', () => {
      renderStage();
      timerId = setInterval(() => {
        remainingSec -= 1;
        updateTimerDOM();
        if (remainingSec <= 0) {
          stopTimer();
          App.toast('60 daqiqa vaqt tugadi! IELTS Writing ishingiz avtomatik saqlandi.', 'warning');
          finishIeltsWriting();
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
    activeTest = IELTS_WRITING_TESTS[testIndex % IELTS_WRITING_TESTS.length];
    activeTaskKey = 'task1';
    remainingSec = TOTAL_SECONDS;
    answers = { task1: '', task2: '' };
    overviewOpen = false;
    renderPreCheck();
  }

  App.ieltsWriting = { launch, cleanupAll };
})(window.EduSphere = window.EduSphere || {});
