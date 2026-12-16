(() => {
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.querySelector('.site-menu-toggle');
    const nav = document.getElementById('site-sections');
    if (!button || !nav) return;
    const header = button.closest('.site-header');
    const projects = nav.querySelector('.nav-projects');
    const openProject = hash => {
      if (!/^#project-[1-6]$/.test(hash)) return;
      const target = document.getElementById(hash.slice(1));
      const details = target?.matches("details") ? target : target?.querySelector("[data-project-details]");
      if (details instanceof HTMLDetailsElement) details.open = true;
    };
    openProject(location.hash);
    window.addEventListener('hashchange', () => openProject(location.hash));
    function set(open, restore = false) {
      nav.classList.toggle('is-open', open);
      button.setAttribute('aria-expanded', String(open));
      button.setAttribute('aria-label', open ? button.dataset.closeLabel : button.dataset.openLabel);
      if (!open && projects) projects.open = false;
      if (restore) button.focus({preventScroll:true});
    }
    button.addEventListener('click', () => set(button.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && nav.classList.contains('is-open')) {
        event.preventDefault();
        set(false, true);
      }
    });
    document.addEventListener('click', event => {
      if (nav.classList.contains('is-open') && !header.contains(event.target)) set(false);
    });
    nav.addEventListener('click', event => {
      if (!event.target.closest('a')) return;
      const link = event.target.closest('a');
      const hash = link.getAttribute('href');
      set(false);
      if (hash?.startsWith('#')) {
        openProject(hash);
        const target = document.getElementById(hash.slice(1));
        const focusTarget = target?.matches('details') ? target.querySelector('summary') : target;
        if (focusTarget) {
          if (!focusTarget.matches('summary') && !focusTarget.hasAttribute('tabindex')) focusTarget.setAttribute('tabindex','-1');
          focusTarget.focus({preventScroll:true});
        }
      }
    });
    document.documentElement.classList.add('menu-ready');
  }, {once:true});
})();
