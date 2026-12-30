/* ==========================================================================
   EduSphere — DASHBOARD SAHIFASI (DASHBOARD.JS)
   Sahifa markupasi: pages/dashboard.html
   Bu faylda faqat zarur JS: ma'lumotni hisoblash, HTMLga joylash va hodisalar.
   ========================================================================== */

(function (App) {
  const SKILLS = [
    { key: 'reading', label: 'Reading' },
    { key: 'listening', label: 'Listening' },
    { key: 'writing', label: 'Writing' },
    { key: 'speaking', label: 'Speaking' }
  ];
  const WEEKDAYS = ['Yak', 'Dush', 'Sesh', 'Chor', 'Pay', 'Jum', 'Shan'];

  function skillOf(att) {
    const raw = `${att.cefrSkill || ''} ${att.ieltsSkill || ''} ${att.examTitle || ''}`;
    const m = /reading|listening|writing|speaking/i.exec(raw);
    return m ? m[0].toLowerCase() : null;
  }

  function dateKey(d) {
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  }

  function lastSevenDays(attempts) {
    const days = [];
    for (let i = 6; i >= 0; i--) {
      const d = new Date();
      d.setDate(d.getDate() - i);
      const key = dateKey(d);
      days.push({
        key,
        label: WEEKDAYS[d.getDay()],
        count: attempts.filter((a) => a.date === key).length,
        today: i === 0
      });
    }
    return days;
  }

  function greeting() {
    const h = new Date().getHours();
    if (h < 5) return 'Xayrli tun';
    if (h < 12) return 'Xayrli tong';
    if (h < 18) return 'Xayrli kun';
    return 'Xayrli kech';
  }

  async function loadTemplate() {
    const res = await fetch('/static/pages/dashboard.html', { cache: 'no-cache' });
    if (!res.ok) throw new Error('Dashboard sahifasi yuklanmadi');
    return res.text();
  }

  async function render(container) {
    const esc = App.utils.escapeHtml;
    const user = App.store.getCurrentUser();
    const attempts = App.store.getStudentExamAttempts(user.id);
    const total = attempts.length;
    const scored = attempts.filter((a) => typeof a.scorePct === 'number');
    const avg = scored.length ? Math.round(scored.reduce((s, a) => s + a.scorePct, 0) / scored.length) : 0;
    const best = scored.length ? Math.max(...scored.map((a) => a.scorePct)) : 0;
    const days = lastSevenDays(attempts);
    const weekTotal = days.reduce((s, d) => s + d.count, 0);
    const maxDay = Math.max(1, ...days.map((d) => d.count));
    const firstName = (user.name || '').split(' ')[0] || 'Do‘st';

    const skillStats = SKILLS.map((sk) => {
      const list = scored.filter((a) => skillOf(a) === sk.key);
      return {
        ...sk,
        count: list.length,
        avg: list.length ? Math.round(list.reduce((s, a) => s + a.scorePct, 0) / list.length) : 0
      };
    });

    const recent = attempts.slice(0, 5);

    try {
      container.innerHTML = await loadTemplate();
    } catch (err) {
      container.innerHTML = `<div class="card"><p style="color:var(--danger);">Sahifa yuklanmadi. Iltimos, loyihani lokal server orqali oching.</p></div>`;
      console.error(err);
      return;
    }

    // Dinamik qiymatlarni HTMLga joylash
    const set = (id, value) => { const el = document.getElementById(id); if (el) el.textContent = value; };
    set('dash-greeting', greeting());
    set('dash-first-name', firstName);
    set('dash-level', user.level || 'Aniqlanmagan');
    set('dash-kpi-total', String(total));
    set('dash-kpi-total-note', `Bu hafta: ${weekTotal} ta`);
    set('dash-kpi-avg', total ? avg + '%' : '—');
    set('dash-kpi-best', total ? best + '%' : '—');
    set('dash-kpi-days', days.filter((d) => d.count > 0).length + ' / 7');
    set('dash-week-total', weekTotal + ' ta');

    const sub = document.getElementById('dash-hero-sub');
    if (sub) {
      sub.innerHTML = total
        ? `Siz hozircha <strong>${total} ta</strong> test topshirgansiz. Bu hafta ${weekTotal} ta urinish — davom eting!`
        : 'Hali birorta test topshirmagansiz. Birinchi sinov imtihonini boshlab, darajangizni aniqlang.';
    }

    // KPI ikonkalari
    const icons = { 'dash-icon-total': 'fileText', 'dash-icon-avg': 'chart', 'dash-icon-best': 'trophy', 'dash-icon-days': 'calendar' };
    Object.keys(icons).forEach((id) => {
      const el = document.getElementById(id);
      if (el) el.innerHTML = App.icon(icons[id]);
    });

    // Haftalik faollik diagrammasi
    const bars = document.getElementById('dash-bars');
    if (bars) {
      bars.innerHTML = days
        .map(
          (d) => `
        <div class="dash-bar-col ${d.today ? 'today' : ''}">
          <span class="dash-bar-val">${d.count || ''}</span>
          <div class="dash-bar-track"><div class="dash-bar-fill" style="height:${d.count ? Math.max(12, Math.round((d.count / maxDay) * 100)) : 4}%;"></div></div>
          <span class="dash-bar-label">${d.label}</span>
        </div>`
        )
        .join('');
    }

    // Ko'nikmalar
    const skillsEl = document.getElementById('dash-skills');
    if (skillsEl) {
      skillsEl.innerHTML = skillStats
        .map(
          (sk) => `
        <div class="dash-skill">
          <div class="dash-skill-top">
            <span>${sk.label}</span>
            <span>${sk.count ? sk.avg + '%' : '—'}</span>
          </div>
          <div class="progress-track"><div class="progress-fill ${sk.avg >= 65 ? 'success' : ''}" style="width:${sk.avg}%;"></div></div>
          <span class="dash-skill-meta">${sk.count ? sk.count + ' ta test' : 'Hali topshirilmagan'}</span>
        </div>`
        )
        .join('');
    }

    // So'nggi natijalar
    const recentEl = document.getElementById('dash-recent');
    const allBtn = document.getElementById('dash-all-results');
    if (allBtn) allBtn.style.display = total ? '' : 'none';
    if (recentEl) {
      recentEl.innerHTML = recent.length
        ? `<div class="list-stack">
            ${recent
              .map(
                (a) => `
              <button type="button" class="list-item dash-recent" data-dash-attempt="${esc(a.id)}">
                <div style="min-width:0;flex:1;text-align:left;">
                  <div class="list-item-title">${esc(a.examTitle)}</div>
                  <div class="list-item-meta">${esc(a.date)}${a.overallSub ? ' • ' + esc(a.overallSub) : ''}</div>
                </div>
                <span class="badge ${a.scorePct >= 65 ? 'badge-lime' : 'badge-primary'}">${esc(a.overallLabel || (a.scorePct || 0) + '%')}</span>
              </button>`
              )
              .join('')}
          </div>`
        : `<div class="dash-empty">
            <div class="dash-empty-icon">📊</div>
            <strong>Hali natijalar yo‘q</strong>
            <p>Imtihonlar bo‘limidan sinov testini topshiring — natijalar va tahlil shu yerda ko‘rinadi.</p>
            <button type="button" class="btn btn-primary btn-sm" id="dash-empty-go">Imtihon tanlash →</button>
          </div>`;
    }

    // Hodisalar
    const toHub = () => App.exams.openView({ type: 'hub', lang: 'Barchasi' });
    const toResults = () => App.exams.openView({ type: 'results' });
    document.getElementById('dash-go-exams')?.addEventListener('click', toHub);
    document.getElementById('dash-empty-go')?.addEventListener('click', toHub);
    document.getElementById('dash-go-results')?.addEventListener('click', toResults);
    document.getElementById('dash-all-results')?.addEventListener('click', toResults);
    container.querySelectorAll('[data-dash-attempt]').forEach((el) => {
      el.addEventListener('click', () => App.exams.openResultByAttempt(el.dataset.dashAttempt));
    });
  }

  App.dashboard = { render };
  App.router.registerRoute('dashboard', render);
})(window.EduSphere = window.EduSphere || {});

