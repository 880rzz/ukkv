(() => {
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.querySelector('.site-menu-toggle');
    const nav = document.getElementById('site-sections');
    if (!button || !nav) return;
    const header = button.closest('.site-header');
    const small = matchMedia('(max-width: 860px)');
    function set(open, restore = false) {
      nav.classList.toggle('is-open', open);
      button.setAttribute('aria-expanded', String(open));
      button.setAttribute('aria-label', open ? button.dataset.closeLabel : button.dataset.openLabel);
      if (restore) button.focus({preventScroll:true});
    }
    button.addEventListener('click', () => set(button.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && small.matches && nav.classList.contains('is-open')) {
        event.preventDefault();
        set(false, true);
      }
    });
    document.addEventListener('click', event => {
      if (small.matches && nav.classList.contains('is-open') && !header.contains(event.target)) set(false);
    });
    nav.addEventListener('click', event => {
      if (!small.matches || !event.target.closest('a')) return;
      const link = event.target.closest('a');
      const hash = link.getAttribute('href');
      set(false);
      if (hash?.startsWith('#')) {
        const target = document.getElementById(hash.slice(1));
        if (target) {
          if (!target.hasAttribute('tabindex')) target.setAttribute('tabindex','-1');
          target.focus({preventScroll:true});
        }
      }
    });
    small.addEventListener('change', () => set(false, small.matches && nav.contains(document.activeElement)));
    document.documentElement.classList.add('menu-ready');
  }, {once:true});
})();
