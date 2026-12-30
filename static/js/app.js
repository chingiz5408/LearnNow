/* ==========================================================================
   EduSphere — ASOSIY ILOVA ISHGA TUSHIRUVCHISI (APP.JS)
   Topbar, Sidebar, Qidiruv, Profil chipi, Bildirishnomalar va Tema boshqaruvi.
   ========================================================================== */

(function (App) {
  function initApp() {
    bindShellEvents();
    syncChromeUI();

    App.store.subscribe(() => {
      syncChromeUI();
      App.router.renderSidebar();
      App.router.renderCurrentView();
    });

    App.router.navigate('dashboard');
  }

  function syncChromeUI() {
    const user = App.store.getCurrentUser();
    const state = App.store.state;
    const initials = user.avatar || App.utils.getInitials(user.name);
    const avatarBg = user.avatarColor || 'var(--brand-accent)';

    // Sidebar foydalanuvchi kartochkasi
    const sbAvatar = document.getElementById('sidebar-user-avatar');
    const sbName = document.getElementById('sidebar-user-name');
    const sbRole = document.getElementById('sidebar-user-role');
    if (sbAvatar) {
      sbAvatar.textContent = initials;
      sbAvatar.style.background = avatarBg;
    }
    if (sbName) sbName.textContent = user.name;
    if (sbRole) sbRole.textContent = App.utils.roleLabel(user.role);

    // Topbar profil chipi
    const tbAvatar = document.getElementById('topbar-user-avatar');
    const tbName = document.getElementById('topbar-user-name');
    const tbHandle = document.getElementById('topbar-user-handle');
    if (tbAvatar) {
      tbAvatar.textContent = initials;
      tbAvatar.style.background = avatarBg;
    }
    if (tbName) tbName.textContent = user.name;
    if (tbHandle) tbHandle.textContent = user.handle || '@' + user.role;

    // Tema ikonkasini yangilash
    const themeBtn = document.getElementById('theme-toggle-btn');
    if (themeBtn) {
      themeBtn.innerHTML = App.store.theme === 'dark' ? App.icon('sun') : App.icon('moon');
      themeBtn.title = App.store.theme === 'dark' ? 'Yorug‘ rejimga o‘tish' : 'Qorong‘i rejimga o‘tish';
    }

    // Foydalanuvchiga bog'langan bildirishnomalar
    const myNotifications = App.store.getNotificationsForCurrentUser();
    const unreadCount = myNotifications.filter((n) => !n.read).length;
    const dot = document.getElementById('notif-dot');
    if (dot) dot.style.display = unreadCount > 0 ? 'block' : 'none';

    const notifList = document.getElementById('notif-list');
    if (notifList) {
      notifList.innerHTML = myNotifications.length
        ? myNotifications
            .slice(0, 6)
            .map(
              (n) => `
            <div style="padding:10px 12px;border-radius:var(--radius-sm);background:${
              n.read ? 'transparent' : 'var(--brand-primary-soft)'
            };margin-bottom:6px;">
              <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:2px;">
                <strong style="font-size:var(--text-xs);">${App.utils.escapeHtml(n.title)}</strong>
                <span style="font-size:11px;color:var(--text-muted);">${App.utils.escapeHtml(n.time)}</span>
              </div>
              <p style="font-size:var(--text-xs);color:var(--text-secondary);">${App.utils.escapeHtml(n.message)}</p>
            </div>
          `
            )
            .join('')
        : '<p style="font-size:var(--text-xs);color:var(--text-muted);padding:8px;">Bildirishnomalar yo‘q</p>';
    }
  }

  function bindShellEvents() {
    document.getElementById('collapse-sidebar-btn')?.addEventListener('click', () => {
      document.getElementById('sidebar')?.classList.toggle('collapsed');
    });

    const openMobile = () => {
      document.getElementById('sidebar')?.classList.add('mobile-open');
      document.getElementById('sidebar-backdrop')?.classList.add('open');
    };
    const closeMobile = () => {
      document.getElementById('sidebar')?.classList.remove('mobile-open');
      document.getElementById('sidebar-backdrop')?.classList.remove('open');
    };
    document.getElementById('mobile-menu-btn')?.addEventListener('click', openMobile);
    document.getElementById('sidebar-backdrop')?.addEventListener('click', closeMobile);

    document.getElementById('theme-toggle-btn')?.addEventListener('click', () => {
      const next = App.store.toggleTheme();
      App.toast(next === 'dark' ? 'Qorong‘i rejim yoqildi' : 'Yorug‘ rejim yoqildi', 'info');
    });

    document.getElementById('open-settings-btn')?.addEventListener('click', () => {
      App.router.navigate('account');
    });
    document.getElementById('open-auth-btn')?.addEventListener('click', () => {
      App.auth.openAuthModal('login');
    });
    document.getElementById('auth-modal')?.addEventListener('click', (e) => {
      if (e.target.id === 'auth-modal') App.auth.closeAuthModal();
    });
    document.getElementById('course-preview-modal')?.addEventListener('click', (e) => {
      if (e.target.id === 'course-preview-modal') {
        document.getElementById('course-preview-modal')?.classList.remove('open');
      }
    });

    const notifBtn = document.getElementById('notif-btn');
    const notifPanel = document.getElementById('notif-panel');
    notifBtn?.addEventListener('click', (e) => {
      e.stopPropagation();
      notifPanel?.classList.toggle('open');
    });
    document.getElementById('mark-read-btn')?.addEventListener('click', () => {
      App.store.markAllNotificationsRead();
      App.toast('Barcha bildirishnomalar o‘qildi', 'success');
    });
    document.addEventListener('click', (e) => {
      if (notifPanel && !notifPanel.contains(e.target) && e.target !== notifBtn) {
        notifPanel.classList.remove('open');
      }
    });
  }

  App.openSettings = () => App.router.navigate('account');
  document.addEventListener('DOMContentLoaded', initApp);
})(window.EduSphere = window.EduSphere || {});
