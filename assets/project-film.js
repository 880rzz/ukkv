(() => {
  document.querySelectorAll('[data-vipach-film]').forEach(film => {
    const frame = film.querySelector('[data-film-frame]');
    const poster = film.querySelector('[data-film-poster]');
    const load = film.querySelector('[data-film-load]');
    const close = film.querySelector('[data-film-close]');
    const template = film.querySelector('template');
    if (!frame || !poster || !load || !close || !template) return;
    let embed;
    try {
      embed = new URL(film.dataset.embed);
    } catch { return; }
    if (embed.origin !== 'https://www.youtube-nocookie.com' ||
        !/^\/embed\/[a-zA-Z0-9_-]{11}$/.test(embed.pathname)) return;

    load.hidden = false;
    load.addEventListener('click', () => {
      if (frame.querySelector('iframe')) return;
      const player = template.content.querySelector('iframe')?.cloneNode();
      if (!player) return;
      player.src = embed.href;
      frame.append(player);
      poster.hidden = true;
      load.hidden = true;
      close.hidden = false;
      player.focus({preventScroll:true});
    });
    close.addEventListener('click', () => {
      frame.querySelector('iframe')?.remove();
      poster.hidden = false;
      load.hidden = false;
      close.hidden = true;
      load.focus({preventScroll:true});
    });
  });
})();
