(() => {
  // All content is visible without enhancement. Readable elements animate only on first view.
  if (!('IntersectionObserver' in window) || !('matchMedia' in window)) return;
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  const completed = new WeakSet();
  const targets = new Map();
  const variants = {
    surface: '.art-category, .project-fold, .people > article, .archive-teasers > article, .next-event, .mission-quote, .profile-opening, .profile-participation, .gallery-reference, .business, .press-list > li',
    heading: '.section-intro :is(h1,h2), .art-categories-heading h2, .art-category-title, .project-summary-title, .founder-profile h3, .event-copy h3, .profile-chapter h3, .archive-teasers h3, .press-list h3',
    copy: '.section-intro p, .art-categories-heading p, .art-category-description, .project-detail > p, .event-brief, .founder-lead, .profile-copy > p, .profile-chapter > p, .profile-path dd, .profile-status, .mission-quote blockquote, .press-summary, .reading-fold-content > p, .pillar-detail p',
    icon: 'main :is(.section-icon,.line-motif,.quote-mark), .art-category-number, .pillar-toggle',
    rule: '.section-intro',
    image: '.press-image img, .event-poster img, .people .portrait'
  };
  Object.entries(variants).forEach(([variant, selector]) => {
    document.querySelectorAll(selector).forEach(element => {
      if (!targets.has(element)) targets.set(element, variant);
    });
  });
  let observer = null;
  let generation = 0;
  function refresh() {
    generation++;
    observer?.disconnect();
    observer = null;
    if (preference.matches) return;
    const current = generation;
    observer = new IntersectionObserver((entries, instance) => {
      if (current !== generation || preference.matches) return;
      for (const {target, isIntersecting} of entries) {
        if (!isIntersecting) continue;
        instance.unobserve(target);
        completed.add(target);
        if (!target.matches(':focus-within') && !target.closest(':focus-visible')) {
          target.classList.add('motion-' + targets.get(target));
        }
      }
    }, {rootMargin:'0px 0px -24px 0px',threshold:0.01});
    targets.forEach((variant, element) => {
      if (!completed.has(element)) observer.observe(element);
    });
  }
  if (preference.addEventListener) preference.addEventListener('change', refresh);
  else preference.addListener?.(refresh);
  refresh();
})();
