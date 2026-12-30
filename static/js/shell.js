/* EduSphere — faqat shell (tema, menyu, bildirishnomalar, toast).
   Sahifa navigatsiyasi to‘liq Django URL’lar orqali amalga oshiriladi. */
(function () {
  'use strict';

  var MOON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  var SUN = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';

  function initTheme() {
    var btn = document.getElementById('theme-toggle-btn');
    if (!btn) return;
    var saved = localStorage.getItem('edusphere-theme');
    if (saved === 'dark' || saved === 'light') {
      document.documentElement.dataset.theme = saved;
    }
    function paint() {
      var dark = document.documentElement.dataset.theme === 'dark';
      btn.innerHTML = dark ? SUN : MOON;
      btn.title = dark ? 'Yorug‘ rejimga o‘tish' : 'Qorong‘i rejimga o‘tish';
    }
    paint();
    btn.addEventListener('click', function () {
      var dark = document.documentElement.dataset.theme === 'dark';
      var next = dark ? 'light' : 'dark';
      document.documentElement.dataset.theme = next;
      localStorage.setItem('edusphere-theme', next);
      paint();
    });
  }

  function initSidebar() {
    var sidebar = document.getElementById('sidebar');
    var backdrop = document.getElementById('sidebar-backdrop');

    document.getElementById('collapse-sidebar-btn')?.addEventListener('click', function () {
      sidebar?.classList.toggle('collapsed');
    });

    function openMobile() {
      sidebar?.classList.add('mobile-open');
      backdrop?.classList.add('open');
    }
    function closeMobile() {
      sidebar?.classList.remove('mobile-open');
      backdrop?.classList.remove('open');
    }

    document.getElementById('mobile-menu-btn')?.addEventListener('click', openMobile);
    backdrop?.addEventListener('click', closeMobile);
    sidebar?.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', closeMobile);
    });
  }

  function initNotifications() {
    var btn = document.getElementById('notif-btn');
    var panel = document.getElementById('notif-panel');
    if (!btn || !panel) return;

    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      panel.classList.toggle('open');
    });
    document.addEventListener('click', function (e) {
      if (!panel.contains(e.target) && e.target !== btn) {
        panel.classList.remove('open');
      }
    });
  }

  function initToast() {
    window.EduSphere = window.EduSphere || {};
    window.EduSphere.toast = function (message, type) {
      var container = document.getElementById('toast-container');
      if (!container) return;
      var el = document.createElement('div');
      el.className = 'toast ' + (type || 'info');
      el.textContent = message;
      container.appendChild(el);
      window.setTimeout(function () { el.remove(); }, 3500);
    };
  }

  function init() {
    initTheme();
    initSidebar();
    initNotifications();
    initToast();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
