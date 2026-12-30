/* ==========================================================================
   EduSphere — KIRISH VA RO'YXATDAN O'TISH MODULI (AUTH.JS)
   O'quvchi kirishi va ro'yxatdan o'tishi.
   ========================================================================== */

(function (App) {
  let activeTab = 'login'; // 'login' | 'student'

  function openAuthModal(tab = 'login') {
    activeTab = tab;
    renderAuthModal();
    const overlay = document.getElementById('auth-modal');
    if (overlay) overlay.classList.add('open');
  }

  function closeAuthModal() {
    const overlay = document.getElementById('auth-modal');
    if (overlay) overlay.classList.remove('open');
  }

  function renderAuthModal() {
    const body = document.getElementById('auth-modal-body');
    if (!body) return;

    body.innerHTML = `
      <div class="modal-header">
        <div style="display:flex;align-items:center;gap:12px;">
          <div class="brand-logo-wrap" style="border:1px solid var(--border-color);box-shadow:none;">
            <img src="assets/logo.jpg" alt="EduSphere">
          </div>
          <div>
            <h3 style="font-size:var(--text-lg);">EduSphere Hisob</h3>
            <p class="card-subtitle">Kirish yoki yangi hisob ochish</p>
          </div>
        </div>
        <button class="icon-btn" id="close-auth-btn" title="Yopish">${App.icon('close')}</button>
      </div>

      <div class="tabs">
        <button class="tab-btn ${activeTab === 'login' ? 'active' : ''}" data-auth-tab="login">Kirish</button>
        <button class="tab-btn ${activeTab === 'student' ? 'active' : ''}" data-auth-tab="student">O‘quvchi</button>
      </div>

      ${activeTab === 'login' ? renderLoginTab() : ''}
      ${activeTab === 'student' ? renderStudentRegisterTab() : ''}
    `;

    bindAuthEvents();
  }

  function renderLoginTab() {
    return `
      <!-- 10-soniyalik Telegram / Telefon orqali tezkor kirish (parolsiz) -->
      <div style="margin-bottom:16px;">
        <button type="button" class="btn btn-primary" id="tg-quick-login-btn" style="width:100%;margin-bottom:12px;background:#229ED9;border-color:#229ED9;">
          ✈️ Telegram orqali 1 klikda kirish
        </button>

        <form id="phone-quick-login-form" style="padding:14px;border-radius:var(--radius-md);background:var(--bg-surface-alt);border:1px solid var(--border-color);">
          <div class="form-group" style="margin-bottom:10px;">
            <label class="form-label">Telefon raqam (parolsiz, SMS kod bilan)</label>
            <input class="form-input" type="tel" id="login-phone" placeholder="+998 90 123 45 67" required>
          </div>
          <div class="form-group" id="sms-code-group" style="display:none;margin-bottom:10px;">
            <label class="form-label">4 xonali SMS kod (demo: istalgan 4 raqam)</label>
            <input class="form-input" type="text" id="login-sms-code" placeholder="1234" maxlength="4">
          </div>
          <button type="submit" class="btn btn-accent btn-sm" id="phone-login-submit" style="width:100%;">
            Kod yuborish (10 soniya)
          </button>
        </form>
      </div>
    `;
  }

  function renderStudentRegisterTab() {
    return `
      <form id="student-register-form">
        <div class="form-group">
          <label class="form-label">To‘liq ism-familiya</label>
          <input class="form-input" type="text" id="stud-name" placeholder="Masalan: Alisher Valiyev" required>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label class="form-label">Email</label>
            <input class="form-input" type="email" id="stud-email" placeholder="alisher@mail.uz" required>
          </div>
          <div class="form-group">
            <label class="form-label">Parol</label>
            <input class="form-input" type="password" id="stud-pass" placeholder="Kamida 4 belgi" minlength="3" required>
          </div>
        </div>
        <div class="form-group">
          <label class="form-label">Hozirgi bilim darajangiz</label>
          <select class="form-select" id="stud-level">
            <option value="Boshlang‘ich (Beginner)">Boshlang‘ich (Beginner)</option>
            <option value="O‘rta (Intermediate)">O‘rta (Intermediate)</option>
            <option value="Yuqori (Advanced)">Yuqori (Advanced)</option>
          </select>
        </div>
        <button type="submit" class="btn btn-primary" style="width:100%;">
          O‘quvchi sifatida ro‘yxatdan o‘tish
        </button>
      </form>
    `;
  }

  function bindAuthEvents() {
    document.getElementById('close-auth-btn')?.addEventListener('click', closeAuthModal);

    document.querySelectorAll('[data-auth-tab]').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeTab = btn.dataset.authTab;
        renderAuthModal();
      });
    });

    // Telegram 1-klik kirish (Demo)
    document.getElementById('tg-quick-login-btn')?.addEventListener('click', () => {
      const user = App.store.switchRoleDemo('student');
      if (user) {
        closeAuthModal();
        App.toast(`✈️ Telegram orqali kirildi: ${user.name}`, 'success');
      }
    });

    // Telefon raqam + SMS kod bilan 10-soniyalik kirish
    document.getElementById('phone-quick-login-form')?.addEventListener('submit', (e) => {
      e.preventDefault();
      const phone = (document.getElementById('login-phone')?.value || '').trim();
      const codeGroup = document.getElementById('sms-code-group');
      const codeInp = document.getElementById('login-sms-code');
      const submitBtn = document.getElementById('phone-login-submit');
      if (!phone) return;

      if (codeGroup && codeGroup.style.display === 'none') {
        codeGroup.style.display = 'block';
        if (submitBtn) submitBtn.textContent = 'Tasdiqlash va kirish';
        if (codeInp) codeInp.focus();
        App.toast(`${phone} raqamiga 4 xonali SMS kod yuborildi (demo: 1234)`, 'info');
        return;
      }

      const code = (codeInp?.value || '').trim();
      if (code.length < 4) {
        App.toast('4 xonali SMS kodni kiriting (masalan: 1234)', 'warning');
        return;
      }

      const user = App.store.switchRoleDemo('student');
      if (user) {
        closeAuthModal();
        App.toast(`Xush kelibsiz, ${user.name}! (${phone})`, 'success');
      }
    });

    // Student Register
    document.getElementById('student-register-form')?.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('stud-name').value.trim();
      const email = document.getElementById('stud-email').value.trim().toLowerCase();
      const password = document.getElementById('stud-pass').value;
      const level = document.getElementById('stud-level').value;

      if (App.store.state.users.some((u) => u.email.toLowerCase() === email)) {
        App.toast('Bu email allaqachon ro‘yxatdan o‘tgan!', 'warning');
        return;
      }

      const newStudent = App.store.addUser({
        name,
        email,
        password,
        role: 'student',
        avatar: App.utils.getInitials(name),
        level
      });

      App.store.setCurrentUser(newStudent.id);
      closeAuthModal();
      App.toast(`Tabriklaymiz! O‘quvchi hisobingiz yaratildi.`, 'success');
    });
  }

  App.auth = {
    openAuthModal,
    closeAuthModal
  };
})(window.EduSphere = window.EduSphere || {});
