(() => {
  // Everything renders normally before this enhancement, including no-JS visits.
  if (!('IntersectionObserver' in window) || !window.matchMedia('(prefers-reduced-motion: no-preference)').matches) return;
  const targets = document.querySelectorAll([
    '.section-intro', '.pillars > article', '.mission-quote', '.projects > article',
    '.business', '.people > article', '.archive-teasers > article',
    '.gallery-reference', '.press-list > li'
  ].join(','));
  const reveal = new IntersectionObserver((entries, observer) => {
    for (const {target, isIntersecting} of entries) {
      if (!isIntersecting) continue;
      observer.unobserve(target);
      // Do not move an item if keyboard focus is already inside it.
      if (!target.matches(':focus-within')) target.classList.add('motion-in');
    }
  }, {rootMargin:'0px 0px -24px 0px',threshold:0});
  targets.forEach(target => reveal.observe(target));
})();
