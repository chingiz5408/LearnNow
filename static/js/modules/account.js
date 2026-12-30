/* ==========================================================================
   EduSphere — HISOB SAHIFASI (ACCOUNT.JS)
   Sahifa markupasi: pages/account.html
   Bu faylda faqat zarur JS: ma'lumotni joylash va hodisalar.
   ========================================================================== */

(function (App) {
  async function loadTemplate() {
    const res = await fetch('/static/pages/account.html', { cache: 'no-cache' });
    if (!res.ok) throw new Error('Hisob sahifasi yuklanmadi');
    return res.text();
  }

  async function render(container) {
    const esc = App.utils.escapeHtml;
    const user = App.store.getCurrentUser();
    const attempts = App.store.getStudentExamAttempts(user.id);
    const unread = App.store.getNotificationsForCurrentUser().filter((n) => !n.read).length;
    const isDark = App.store.theme === 'dark';

    try {
      container.innerHTML = await loadTemplate();
    } catch (err) {
      container.innerHTML = `<div class="card"><p style="color:var(--danger);">Sahifa yuklanmadi. Iltimos, loyihani lokal server orqali oching.</p></div>`;
      console.error(err);
      return;
    }

    // Profil sarlavhasi
    const avatar = document.getElementById('acc-avatar');
    if (avatar) {
      avatar.style.background = user.avatarColor || '#FF5733';
      avatar.innerHTML = App.utils.avatarHtml(user);
    }
    const setText = (id, val) => { const el = document.getElementById(id); if (el) el.textContent = val; };
    setText('acc-display-name', user.name || '');
    setText('acc-display-handle', user.handle || '@' + user.role);
    setText('acc-display-role', App.utils.roleLabel(user.role));
    setText('acc-stat-tests', String(attempts.length));
    setText('acc-stat-joined', user.joinedAt || '—');

    const level = document.getElementById('acc-display-level');
    if (level) {
      if (user.level) { level.textContent = user.level; level.style.display = ''; }
      else { level.style.display = 'none'; }
    }

    // Forma qiymatlari
    const setVal = (id, val) => { const el = document.getElementById(id); if (el) el.value = val || ''; };
    setVal('acc-name', user.name);
    setVal('acc-handle', user.handle);
    setVal('acc-email', user.email);

    // Ko'rinish tugmalari
    const lightBtn = document.getElementById('acc-theme-light');
    const darkBtn = document.getElementById('acc-theme-dark');
    if (lightBtn) {
      lightBtn.innerHTML = `${App.icon('sun')} Yorug‘`;
      lightBtn.classList.toggle('active', !isDark);
    }
    if (darkBtn) {
      darkBtn.innerHTML = `${App.icon('moon')} Qorong‘i`;
      darkBtn.classList.toggle('active', isDark);
    }

    // Bildirishnomalar
    setText('acc-notif-sub', unread ? `${unread} ta o‘qilmagan xabar bor` : 'Barcha xabarlar o‘qilgan');
    const badge = document.getElementById('acc-notif-badge');
    if (badge) {
      badge.textContent = String(unread);
      badge.style.display = unread ? '' : 'none';
    }
    const markRead = document.getElementById('acc-mark-read');
    if (markRead) markRead.disabled = unread === 0;

    // O'chirish tugmasi
    const clearBtn = document.getElementById('acc-clear');
    if (clearBtn) {
      clearBtn.innerHTML = `${App.icon('trash')} Barcha natijalarni o‘chirish`;
      clearBtn.disabled = attempts.length === 0;
    }

    bind(container, user);
  }

  function bind(container, user) {
    document.getElementById('acc-profile-form')?.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('acc-name').value.trim();
      let handle = document.getElementById('acc-handle').value.trim();
      const email = document.getElementById('acc-email').value.trim();
      if (name.length < 2) {
        App.toast('Ism-familiyani to‘liq kiriting', 'danger');
        return;
      }
      if (email && !/^\S+@\S+\.\S+$/.test(email)) {
        App.toast('Elektron pochta noto‘g‘ri kiritilgan', 'danger');
        return;
      }
      if (handle && !handle.startsWith('@')) handle = '@' + handle;
      App.store.updateUser(user.id, {
        name,
        handle: handle || user.handle,
        email,
        avatar: App.utils.getInitials(name)
      });
      App.toast('Profil ma’lumotlari saqlandi', 'success');
    });

    document.getElementById('acc-password-form')?.addEventListener('submit', (e) => {
      e.preventDefault();
      const oldP = document.getElementById('acc-pass-old').value;
      const newP = document.getElementById('acc-pass-new').value;
      const repP = document.getElementById('acc-pass-rep').value;
      if (oldP !== user.password) {
        App.toast('Joriy parol noto‘g‘ri', 'danger');
        return;
      }
      if (newP.length < 3) {
        App.toast('Yangi parol kamida 3 ta belgidan iborat bo‘lsin', 'danger');
        return;
      }
      if (newP !== repP) {
        App.toast('Yangi parollar mos kelmadi', 'danger');
        return;
      }
      App.store.updateUser(user.id, { password: newP });
      e.target.reset();
      App.toast('Parol muvaffaqiyatli yangilandi', 'success');
    });

    container.querySelectorAll('[data-acc-theme]').forEach((btn) => {
      btn.addEventListener('click', () => {
        if (btn.dataset.accTheme !== App.store.theme) App.store.toggleTheme();
      });
    });

    document.getElementById('acc-mark-read')?.addEventListener('click', () => {
      App.store.markAllNotificationsRead();
      App.toast('Barcha bildirishnomalar o‘qildi', 'success');
    });

    document.getElementById('acc-switch')?.addEventListener('click', () => {
      App.auth.openAuthModal('login');
    });

    document.getElementById('acc-clear')?.addEventListener('click', () => {
      if (!window.confirm('Barcha topshirilgan testlar natijalari o‘chiriladi. Davom etasizmi?')) return;
      App.store.clearExamAttempts(user.id);
      App.toast('Natijalar o‘chirildi', 'info');
    });
  }

  App.account = { render };
  App.router.registerRoute('account', render);
})(window.EduSphere = window.EduSphere || {});

