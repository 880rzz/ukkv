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
  const panel=view?.closest('.quick-panel');
  const dock=panel?.closest('.quick-links');
  const options=panel?.querySelector('.quick-panel-options');
  const launcher=options?.querySelector('.contact-launch');
  const heading=view?.querySelector('h2');
  const close=view?.querySelector('.quick-contact-close');
  if (dock&&options&&launcher&&heading&&close) {
    launcher.setAttribute('aria-controls',view.id);
    launcher.setAttribute('aria-expanded','false');
    function switchView(show, restore=true) {
      view.hidden=!show;
      options.hidden=show;
      dock.toggleAttribute('data-contact-form-open',show);
      launcher.setAttribute('aria-expanded',String(show));
      panel.scrollTop=0;
      if (restore) (show ? heading : launcher).focus({preventScroll:true});
    }
    launcher.addEventListener('click',e=>{
      if (e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey) return;
      e.preventDefault();
      switchView(true);
    });
    close.addEventListener('click',()=>switchView(false));
    dock.addEventListener('toggle',()=>{ if (!dock.open&&!view.hidden) switchView(false,false); });
    dock.addEventListener('keydown',e=>{
      if (view.hidden||e.defaultPrevented) return;
      if (e.key==='Escape') {
        e.preventDefault();
        e.stopPropagation();
        switchView(false);
        return;
      }
      if (e.key!=='Tab'||!matchMedia('(max-width:680px)').matches) return;
      const targets=[...view.querySelectorAll('button:not(:disabled), select:not(:disabled), input:not([type=hidden]), textarea:not(:disabled), a[href], summary, iframe')]
        .filter(el=>el.tabIndex>=0&&el.getClientRects().length);
      const target=e.shiftKey ? targets.at(-1) : targets[0];
      if (target&&((e.shiftKey&&document.activeElement===heading)||document.activeElement===(e.shiftKey ? targets[0] : targets.at(-1)))) {
        e.preventDefault();
        target.focus();
      }
    });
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
