/* ==========================================================================
   EduSphere — MARSHRUTIZATOR VA MENYU ARXITEKTURASI (ROUTER.JS)
   Rolga qarab menyularni shakllantirish va modullararo o'tish.
   ========================================================================== */

(function (App) {
  const NAV_SECTIONS = [
    {
      title: 'Asosiy',
      items: [
        { id: 'dashboard', label: 'Dashboard', icon: 'dashboard', roles: ['student'], mobile: true },
        { id: 'exams', label: 'Imtihonlar', icon: 'fileText', roles: ['student'], mobile: true, view: { type: 'hub', lang: 'Barchasi' } },
        { id: 'results', label: 'Natijalarim', icon: 'chart', roles: ['student'], mobile: true, view: { type: 'results' } }
      ]
    },
    {
      title: 'Shaxsiy',
      items: [
        { id: 'account', label: 'Hisob', icon: 'users', roles: ['student'], mobile: true }
      ]
    }
  ];

  const routes = {};
  let currentRoute = 'dashboard';

  function registerRoute(routeId, renderFn) {
    routes[routeId] = renderFn;
  }

  function navigate(routeId) {
    const user = App.store.getCurrentUser();
    // Agar ushbu rolga ruxsat bo'lmasa dashboardga qaytaramiz (natijalar sahifasi 'exams' marshrutida ochiladi)
    const allItems = NAV_SECTIONS.flatMap((s) => s.items);
    const meta = allItems.find((i) => i.id === routeId);
    if (!meta || !meta.roles.includes(user.role)) {
      currentRoute = 'dashboard';
    } else {
      currentRoute = routeId;
    }

    if (currentRoute !== 'exams' && App.exams && App.exams.cleanupActivity) App.exams.cleanupActivity();

    renderSidebar();
    renderCurrentView();
    // Mobil menyuni yopish
    document.getElementById('sidebar')?.classList.remove('mobile-open');
    document.getElementById('sidebar-backdrop')?.classList.remove('open');
  }

  function isItemActive(item) {
    // Imtihonlar va Natijalarim — 'exams' marshrutining ichki ko'rinishlari
    if (item.view) {
      if (currentRoute !== 'exams' || !App.exams || !App.exams.getView) return false;
      const v = App.exams.getView();
      const inResults = v.mode === 'results_list' || v.mode === 'result';
      return item.view.type === 'results' ? inResults : !inResults;
    }
    return currentRoute === item.id;
  }

  function itemIconHtml(item) {
    if (item.flag && App.exams && App.exams.getFlagSvg) {
      const svg = App.exams.getFlagSvg(item.flag);
      if (svg) return svg.replace('width="26" height="18"', 'width="20" height="14"');
    }
    return App.icon(item.icon || 'book');
  }

  function handleItemClick(item) {
    if (item.view && App.exams && App.exams.openView) {
      App.exams.openView(item.view);
      return;
    }
    navigate(item.id);
  }

  function renderSidebar() {
    const navEl = document.getElementById('sidebar-nav');
    const user = App.store.getCurrentUser();
    if (!navEl || !user) return;

    navEl.innerHTML = NAV_SECTIONS.map((section) => {
      const visibleItems = section.items.filter(
        (item) =>
          item.roles.includes(user.role) &&
          !(Array.isArray(item.hiddenForRoles) && item.hiddenForRoles.includes(user.role))
      );
      if (!visibleItems.length) return '';
      return `
        <div class="nav-section">
          <div class="nav-section-title">${section.title}</div>
          ${visibleItems
            .map((item) => {
              const isActive = isItemActive(item);
              const itemLabel = item.label;
              return `
                <button class="nav-item ${isActive ? 'active' : ''}" data-route="${item.id}" title="${itemLabel}">
                  <span class="nav-icon">${itemIconHtml(item)}</span>
                  <span class="nav-item-label">${itemLabel}</span>
                </button>
              `;
            })
            .join('')}
        </div>
      `;
    }).join('');

    navEl.querySelectorAll('[data-route]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const item = NAV_SECTIONS.flatMap((s) => s.items).find((i) => i.id === btn.dataset.route);
        if (item) handleItemClick(item);
      });
    });

    // Mobil Pastki Tab Bar (Telegram uslubida)
    const bottomBar = document.getElementById('mobile-bottom-bar');
    if (bottomBar) {
      const mobileItems = NAV_SECTIONS.flatMap((s) => s.items).filter(
        (item) => item.mobile && item.roles.includes(user.role)
      );
      bottomBar.innerHTML = mobileItems
        .map((item) => {
          const isActive = isItemActive(item);
          const itemLabel = item.label;
          return `
            <button type="button" class="mobile-tab-btn ${isActive ? 'active' : ''}" data-mobile-route="${item.id}">
              <span class="mobile-tab-icon">${itemIconHtml(item)}</span>
              <span class="mobile-tab-label">${itemLabel}</span>
            </button>
          `;
        })
        .join('');

      bottomBar.querySelectorAll('[data-mobile-route]').forEach((btn) => {
        btn.addEventListener('click', () => {
          const item = NAV_SECTIONS.flatMap((s) => s.items).find((i) => i.id === btn.dataset.mobileRoute);
          if (item) handleItemClick(item);
        });
      });
    }

    const titleEl = document.getElementById('topbar-route-title');
    if (titleEl) {
      const activeItem = NAV_SECTIONS.flatMap((s) => s.items).find((i) => i.roles.includes(user.role) && isItemActive(i));
      titleEl.textContent = activeItem ? activeItem.label : 'Dashboard';
    }
  }

  function renderCurrentView() {
    const container = document.getElementById('main-content');
    if (!container) return;
    const handler = routes[currentRoute];
    if (handler) {
      const result = handler(container);
      // Sahifa moduli async bo'lishi mumkin (HTML fayldan yuklanadi)
      if (result && typeof result.catch === 'function') {
        result.catch((err) => console.error('Sahifani render qilishda xatolik:', err));
      }
    }
  }

  App.router = {
    registerRoute,
    navigate,
    renderSidebar,
    renderCurrentView,
    getCurrentRoute: () => currentRoute
  };
})(window.EduSphere = window.EduSphere || {});
