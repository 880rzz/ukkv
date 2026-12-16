(() => {
  const panel = document.querySelector('.quick-links');
  if (!panel) return;
  const trigger = panel.querySelector('summary');

  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape' || event.defaultPrevented || !panel.open) return;
    const restoreFocus = panel.contains(document.activeElement);
    panel.open = false;
    if (restoreFocus) trigger.focus();
  });
  document.addEventListener('click', (event) => {
    if (panel.open && !panel.contains(event.target)) panel.open = false;
  });
})();
