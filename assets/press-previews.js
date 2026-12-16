(() => {
  for (const image of document.querySelectorAll('.press-image img')) {
    const hide = () => { const figure = image.closest('figure'); if (figure) figure.hidden = true; };
    image.addEventListener('error', hide, {once:true});
    if (image.complete && !image.naturalWidth) hide();
  }
})();
