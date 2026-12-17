(() => {
  const form=document.querySelector('.ukkv-contact-form');
  const c=window.UKKV_CONTACT;
  const fields=form?.querySelector('fieldset');
  const submit=form?.querySelector('.contact-submit');
  const verify=form?.querySelector('.contact-verify');
  const widget=form?.querySelector('.contact-verification');
  const status=form?.querySelector('.contact-status');
  const notice=document.querySelector('#contact-unavailable');
  if (!c||!form||!fields||!submit||!verify||!widget||!status||!notice||
      !window.crypto?.getRandomValues||
      !/^https:\/\/script\.google\.com\/(?:a\/macros\/ukkv\.at|macros)\/s\/[a-zA-Z0-9_-]+\/exec$/.test(c.endpoint)||
      !/^[a-zA-Z0-9_-]{12,100}$/.test(c.sitekey)) return;

  let ready=false, sent=false, pending=false, script=null, widgetId=null, timer=0, generation=0;
  form.action=c.endpoint;
  form.elements.request_id.value=Array.from(crypto.getRandomValues(new Uint8Array(16)),n=>n.toString(16).padStart(2,'0')).join('');
  fields.hidden=false;
  fields.disabled=false;
  notice.hidden=true;

  const view=form.closest('.quick-contact');
  const dock=view?.closest('.quick-links');
  const panel=dock?.querySelector('.quick-panel');
  const launcher=panel?.querySelector('.contact-launch');
  const heading=view?.querySelector('h2');
  const close=view?.querySelector('.quick-contact-close');
  const surface=view?.querySelector('.quick-contact-body');
  if (dock&&launcher&&heading&&close&&surface&&typeof view.showModal==='function') {
    launcher.setAttribute('aria-controls',view.id);
    launcher.setAttribute('aria-expanded','false');
    launcher.setAttribute('aria-haspopup','dialog');
    function restoreOptions() {
      dock.removeAttribute('data-contact-form-open');
      launcher.setAttribute('aria-expanded','false');
      if (dock.open) launcher.focus({preventScroll:true});
    }
    launcher.addEventListener('click',e=>{
      if (e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||!dock.open||view.open) return;
      try { view.showModal(); } catch { return; }
      e.preventDefault();
      dock.setAttribute('data-contact-form-open','');
      launcher.setAttribute('aria-expanded','true');
      surface.scrollTop=0;
      heading.focus({preventScroll:true});
    });
    close.addEventListener('click',()=>view.close());
    // Leave Escape to the native dialog instead of closing the underlying news dock.
    view.addEventListener('keydown',e=>{ if (e.key==='Escape') e.stopPropagation(); });
    view.addEventListener('close',restoreOptions);
    dock.addEventListener('toggle',()=>{ if (!dock.open&&view.open) view.close(); });
  }

  function fail() {
    clearTimeout(timer);
    generation++;
    ready=false;
    pending=false;
    const restore=widget.contains(document.activeElement);
    verify.removeAttribute('aria-disabled');
    verify.hidden=false;
    submit.disabled=true;
    widget.hidden=true;
    status.textContent=form.dataset.error;
    if (restore) verify.focus({preventScroll:true});
  }

  function render(g) {
    if (g!==generation) return;
    try {
      if (widgetId!==null) window.turnstile.remove(widgetId);
      widget.hidden=false;
      widgetId=window.turnstile.render(widget,{
        sitekey:c.sitekey,action:'ukkv_contact',size:'compact',retry:'never',
        'refresh-expired':'never','refresh-timeout':'never',
        callback(token) {
          if (g!==generation || typeof token!=='string' || token.length<10) return;
          clearTimeout(timer);
          ready=true;
          pending=false;
          submit.disabled=false;
          if (document.activeElement===verify || widget.contains(document.activeElement)) {
            submit.focus({preventScroll:true});
          }
          verify.hidden=true;
          if (view) widget.hidden=true;
          status.textContent=form.dataset.verified;
        },
        'expired-callback':()=>{ if (g===generation) fail(); },
        'timeout-callback':()=>{ if (g===generation) fail(); },
        'error-callback':()=>{ if (g===generation) fail(); },
      });
    } catch { fail(); }
  }

  // No third-party request until the visitor chooses to start verification.
  verify.addEventListener('click',()=>{
    if (ready||pending||sent) return;
    pending=true;
    const g=++generation;
    verify.setAttribute('aria-disabled','true');
    status.textContent=form.dataset.loading;
    if (window.turnstile) { render(g); return; }
    if (script) script.remove();
    window.onUkkvContactVerification=()=>{
      if (g===generation) {
        clearTimeout(timer);
        render(g);
      }
    };
    script=document.createElement('script');
    script.src='https://challenges.cloudflare.com/turnstile/v0/api.js?onload=onUkkvContactVerification&render=explicit';
    script.async=true;
    script.addEventListener('error',()=>{ if (g===generation) fail(); },{once:true});
    timer=window.setTimeout(()=>{ if (g===generation) fail(); },15000);
    document.head.appendChild(script);
  });

  form.addEventListener('submit',e=>{
    const token=form.elements['cf-turnstile-response']?.value;
    if (!ready||sent||!token||!form.checkValidity()) { e.preventDefault(); return; }
    sent=true;
    submit.disabled=true;
  });
  // A visitor going back from the receipt must run a fresh verification.
  // Keep the original request id to preserve server-side duplicate protection.
  window.addEventListener('pageshow',e=>{
    if (e.persisted&&sent) { sent=false; fail(); }
  });
})();
