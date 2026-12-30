/* ==========================================================================
   EduSphere — MARKAZIY HOLAT OMBORI (STORE.JS)
   Foydalanuvchi, tema, bildirishnomalar va imtihon natijalari.
   ========================================================================== */

(function (App) {
  const STORAGE_KEY = 'edusphere_db_v7';
  const SESSION_KEY = 'edusphere_session_v6';
  const THEME_KEY = 'edusphere_theme_v1';

  function todayLocalStr() {
    const now = new Date();
    return `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(
      now.getDate()
    ).padStart(2, '0')}`;
  }

  class EduStore {
    constructor() {
      this.listeners = [];
      this.state = this.loadState();
      this.currentUserId = this.loadSession();
      this.theme = localStorage.getItem(THEME_KEY) || 'light';
      this.applyTheme(this.theme);
    }

    loadState() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (parsed && parsed.version === App.MOCK_DATA.version && parsed.users) {
            parsed.examAttempts = parsed.examAttempts || [];
            return parsed;
          }
        }
      } catch (e) {
        console.warn('LocalStorage o‘qishda xatolik, boshlang‘ich baza yuklanmoqda:', e);
      }
      const fresh = JSON.parse(JSON.stringify(App.MOCK_DATA));
      this.saveState(fresh);
      return fresh;
    }

    saveState(nextState = this.state) {
      this.state = nextState;
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(this.state));
      } catch (e) {
        console.error('LocalStorage saqlashda xatolik:', e);
      }
      this.notify();
    }

    loadSession() {
      const savedId = localStorage.getItem(SESSION_KEY);
      if (savedId && this.state.users.some((u) => u.id === savedId)) {
        return savedId;
      }
      const defaultStudent = this.state.users.find((u) => u.role === 'student');
      return defaultStudent ? defaultStudent.id : this.state.users[0].id;
    }

    setCurrentUser(userId) {
      const user = this.state.users.find((u) => u.id === userId);
      if (!user) return false;
      this.currentUserId = user.id;
      localStorage.setItem(SESSION_KEY, user.id);
      this.notify();
      return true;
    }

    getCurrentUser() {
      return this.state.users.find((u) => u.id === this.currentUserId) || this.state.users[0];
    }

    switchRoleDemo(role) {
      const target = this.state.users.find((u) => u.role === role);
      if (target) {
        this.setCurrentUser(target.id);
        return target;
      }
      return null;
    }

    getStudents() {
      return this.state.users.filter((u) => u.role === 'student');
    }

    getUserById(id) {
      return this.state.users.find((u) => u.id === id) || null;
    }

    addUser(userPayload) {
      const handleBase = (userPayload.name || 'user')
        .toLowerCase()
        .replace(/[^a-z0-9]+/g, '_')
        .replace(/^_|_$/g, '');

      const newUser = {
        id: 'usr-' + userPayload.role.slice(0, 4) + '-' + Date.now(),
        handle: '@' + (handleBase.slice(0, 14) || 'user'),
        avatarColor: '#FF5733',
        joinedAt: todayLocalStr(),
        ...userPayload
      };

      this.state.users.push(newUser);
      this.saveState();
      return newUser;
    }

    updateUser(userId, patch) {
      const user = this.state.users.find((u) => u.id === userId);
      if (!user) return null;
      Object.assign(user, patch);
      this.saveState();
      return user;
    }

    clearExamAttempts(studentId) {
      const uid = studentId || (this.getCurrentUser() && this.getCurrentUser().id);
      this.state.examAttempts = (this.state.examAttempts || []).filter((a) => a.studentId !== uid);
      this.saveState();
    }

    addNotification(notif) {
      this.state.notifications = this.state.notifications || [];
      this.state.notifications.unshift({
        id: 'not-' + Date.now() + '-' + Math.floor(Math.random() * 100),
        read: false,
        time: 'Hozirgina',
        ...notif
      });
    }

    getNotificationsForCurrentUser() {
      const user = this.getCurrentUser();
      if (!user) return [];
      return (this.state.notifications || []).filter((n) => {
        if (n.targetUserId) return n.targetUserId === user.id;
        if (n.targetRole) return n.targetRole === user.role;
        return false;
      });
    }

    markAllNotificationsRead() {
      const myNotifs = this.getNotificationsForCurrentUser();
      myNotifs.forEach((n) => {
        n.read = true;
      });
      this.saveState();
    }

    getStudentExamAttempts(studentId) {
      const uid = studentId || (this.getCurrentUser() && this.getCurrentUser().id);
      return (this.state.examAttempts || []).filter((a) => a.studentId === uid);
    }

    saveExamAttempt(payload) {
      const user = this.getCurrentUser();
      if (!user) return null;
      this.state.examAttempts = this.state.examAttempts || [];
      const attempt = {
        id: 'exa-' + Date.now(),
        studentId: user.id,
        date: todayLocalStr(),
        ...payload
      };
      this.state.examAttempts.unshift(attempt);

      // Agar o'quvchi darajasi yangilansa profilga ham aks ettiramiz
      if (user.role === 'student' && payload.overallLabel) {
        if (payload.examType === 'cefr') {
          user.level = `${payload.overallLabel} — ${payload.overallSub || ''}`.trim();
        }
      }
      this.saveState();
      return attempt;
    }

    applyTheme(theme) {
      this.theme = theme;
      document.documentElement.setAttribute('data-theme', theme);
      localStorage.setItem(THEME_KEY, theme);
    }

    toggleTheme() {
      const next = this.theme === 'dark' ? 'light' : 'dark';
      this.applyTheme(next);
      this.notify();
      return next;
    }

    subscribe(fn) {
      this.listeners.push(fn);
      return () => {
        this.listeners = this.listeners.filter((l) => l !== fn);
      };
    }

    notify() {
      this.listeners.forEach((fn) => fn(this.state, this.getCurrentUser()));
    }
  }

  App.utils = {
    formatCurrency(amount) {
      return new Intl.NumberFormat('uz-UZ').format(amount || 0) + ' so‘m';
    },
    getInitials(name) {
      return (name || 'ES')
        .split(' ')
        .filter(Boolean)
        .slice(0, 2)
        .map((w) => w[0].toUpperCase())
        .join('');
    },
    roleLabel(role) {
      const map = { student: 'O‘quvchi' };
      return map[role] || role;
    },
    todayStr: todayLocalStr,
    escapeHtml(str) {
      return String(str || '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    },
    avatarHtml(user) {
      if (user && user.avatarPhoto) {
        return `<img src="${this.escapeHtml(user.avatarPhoto)}" alt="${this.escapeHtml(user.name || '')}" class="avatar-photo-img">`;
      }
      return this.escapeHtml((user && user.avatar) || this.getInitials(user && user.name));
    }
  };

  App.store = new EduStore();
})(window.EduSphere = window.EduSphere || {});
