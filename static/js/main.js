(() => {
  // ==============================
  // MOBILE NAVIGATION
  // ==============================
  const menuButton = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.primary-nav');

  if (menuButton && nav) {
    menuButton.addEventListener('click', () => {
      const isOpen = nav.classList.toggle('open');
      menuButton.setAttribute('aria-expanded', String(isOpen));
      menuButton.setAttribute(
        'aria-label',
        isOpen ? 'Close navigation' : 'Open navigation'
      );
    });

    nav.querySelectorAll('a').forEach(link =>
      link.addEventListener('click', () => {
        nav.classList.remove('open');
        menuButton.setAttribute('aria-expanded', 'false');
        menuButton.setAttribute('aria-label', 'Open navigation');
      })
    );
  }

  // ==============================
  // DARK / LIGHT THEME
  // ==============================
  const themeButton = document.querySelector('.theme-toggle');
  const themeIcon = document.querySelector('.theme-icon');
  const storedTheme = localStorage.getItem('athira-theme');

  if (storedTheme !== 'light') {
    document.documentElement.dataset.theme = 'dark';
  } else {
    delete document.documentElement.dataset.theme;
  }

  const updateThemeButton = () => {
    const dark = document.documentElement.dataset.theme === 'dark';

    if (themeIcon) themeIcon.textContent = dark ? '☀' : '☾';

    if (themeButton) {
      themeButton.setAttribute(
        'aria-label',
        dark ? 'Switch to light theme' : 'Switch to dark theme'
      );
    }
  };

  updateThemeButton();

  themeButton?.addEventListener('click', () => {
    const dark = document.documentElement.dataset.theme !== 'dark';

    if (dark) {
      document.documentElement.dataset.theme = 'dark';
    } else {
      delete document.documentElement.dataset.theme;
    }

    localStorage.setItem('athira-theme', dark ? 'dark' : 'light');
    updateThemeButton();
  });

  // ==============================
  // PROJECT FILTERING
  // ==============================
  const filterButtons = document.querySelectorAll('.filter-button');
  const projectCards = document.querySelectorAll('.project-card');

  filterButtons.forEach(button =>
    button.addEventListener('click', () => {
      const filter = button.dataset.filter;

      filterButtons.forEach(item => {
        const active = item === button;
        item.classList.toggle('active', active);
        item.setAttribute('aria-pressed', String(active));
      });

      projectCards.forEach(card => {
        card.hidden =
          filter !== 'all' && card.dataset.category !== filter;
      });
    })
  );

  // ==============================
  // FOOTER COPYRIGHT YEAR
  // ==============================
  const year = document.getElementById('year');

  if (year) {
    year.textContent = new Date().getFullYear();
  }

})();
