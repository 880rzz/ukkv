"""One contact form for the shared floating panel and the full-width routes."""
from html import escape as E
from public_trust import OFFICE, FORM_LABELS, privacy_link

texts = {
 'hu': ('kapcsolat','Kapcsolat','Írj nekünk','Válaszd ki, kinek és melyik projekt kapcsán írsz. Az üzenet elküldéséről automatikus visszaigazolást küldünk. Ha nem találod, ellenőrizd a levélszemét mappát is.','Címzett','Projekt','A megkeresés célja','Név','E-mail-cím','Üzenet','Üzenet küldése','Kérjük, válassz','Központi iroda','Hierholcz Anna','Bánhalmi Norbert','Egyéb','Tájékoztatás','Esemény vagy részvétel','Tagság vagy önkéntesség','Együttműködés vagy támogatás','Sajtó','Az űrlap jelenleg nem küld üzenetet. Közvetlenül itt érhetsz el minket:','Az adatokat az UKKV Wien az üzeneted kezelésére használja. Az űrlap a Google Apps Script segítségével küldi a levelet, a Cloudflare Turnstile a visszaélések ellen védi a beküldést. Kérjük, ne adj meg érzékeny adatot.','Főoldal'),
 'de': ('de-at/kontakt','Kontakt','Schreiben Sie uns','Wählen Sie, an wen und zu welchem Projekt Sie schreiben möchten. Sie erhalten eine automatische Bestätigung. Schauen Sie gegebenenfalls auch im Spam-Ordner nach.','Empfänger:in','Projekt','Anliegen','Name','E-Mail-Adresse','Nachricht','Nachricht senden','Bitte auswählen','Geschäftsstelle','Anna Hierholcz','Norbert Bánhalmi','Sonstiges','Auskunft','Veranstaltung oder Teilnahme','Mitgliedschaft oder Ehrenamt','Zusammenarbeit oder Förderung','Presse','Das Formular versendet derzeit keine Nachrichten. Sie erreichen uns direkt unter:','UKKV Wien verarbeitet Ihre Angaben zur Bearbeitung Ihrer Nachricht. Der Versand läuft über Google Apps Script, Cloudflare Turnstile schützt das Formular vor Missbrauch. Bitte übermitteln Sie keine sensiblen Daten.','Startseite'),
 'en': ('en/contact','Contact','Write to us','Choose who you are writing to and which project your message is about. We will email you a confirmation. Please check your spam folder if you do not see it.','Recipient','Project','Reason for contacting us','Name','Email address','Message','Send message','Please select','General office','Anna Hierholcz','Norbert Bánhalmi','Other','General enquiry','Event or participation','Membership or volunteering','Partnership or support','Press','The form is not currently sending messages. You can email us directly at:','UKKV Wien uses your details to respond to your message. Google Apps Script sends the email and Cloudflare Turnstile protects the form from abuse. Please do not include sensitive information.','Home'),
}
actions = {
 'hu': ('Kapcsolatfelvételi űrlap', 'Ellenőrzés indítása', 'Az ellenőrzés betöltése…', 'Az ellenőrzés sikerült. Elküldheted az üzeneted.', 'Az ellenőrzés megszakadt. Próbáld újra, vagy írj közvetlenül az irodának.', 'Közvetlen e-mail:'),
 'de': ('Kontaktformular', 'Überprüfung starten', 'Die Überprüfung wird geladen…', 'Überprüfung abgeschlossen. Sie können Ihre Nachricht senden.', 'Die Überprüfung ist fehlgeschlagen. Versuchen Sie es erneut oder schreiben Sie direkt an die Geschäftsstelle.', 'Direkte E-Mail:'),
 'en': ('Contact form', 'Start verification', 'Loading verification…', 'Verification complete. You can now send your message.', 'Verification failed. Try again or email the office directly.', 'Email us directly:'),
}
routes={k:'/'+v[0]+'/' for k,v in texts.items()}
langs={'hu':'hu','de':'de-AT','en':'en'}
generated_marker="<!-- UKKV generated contact route -->"

def opts(placeholder, items):
    return '<option value="" selected disabled>'+E(placeholder)+'</option>'+''.join(f'<option value="{E(k)}">{E(v)}</option>' for k,v in items)

def render_form(lang, compact=False):
    _,_,heading,intro,recipient,project,purpose,name,email,message,send,choose,office,anna,norbert,other,q,event,member,partner,press,disabled,privacy,_=texts[lang]
    _,verify,loading,ready,error,direct=actions[lang]
    if compact:
        choose={'hu':'Válassz…','de':'Auswählen…','en':'Select…'}[lang]
    keys=opts(choose,[('office',office),('anna',anna),('norbert',norbert)])
    projects=opts(choose,[('ukkv','UKKV'),('mamut','maMUT'),('vipach','VIPACH'),('szelet','Bécsi Szelet'),('dor','DÖR'),('bsk','Be Smart Kids Club'),('awb','Art Without Borders'),('other',other)])
    purposes=opts(choose,[('question',q),('event',event),('membership',member),('partnership',partner),('press',press),('other',other)])
    compact_intro={'hu':'E-mailben visszaigazoljuk az üzeneted. Nézd meg a levélszemét mappát is.',
                   'de':'Wir bestätigen Ihre Nachricht per E-Mail. Prüfen Sie auch den Spam-Ordner.',
                   'en':'We’ll confirm by email. Please check your spam folder too.'}[lang]
    direction=f'<p class="contact-intro">{E(compact_intro)}</p>' if compact else ''
    privacy_note = f'<p class="contact-note" id="contact-privacy">{E(privacy)} {privacy_link(lang, FORM_LABELS[lang])}</p>'
    if compact:
        privacy_label={'hu':'Adatkezelés','de':'Datenschutz','en':'Privacy'}[lang]
        privacy_note=f'<details class="contact-privacy"><summary>{E(privacy_label)}</summary>{privacy_note}</details>'
    footnote=f'<p class="contact-direct">{E(direct)} <a href="mailto:{E(OFFICE)}">{E(OFFICE)}</a></p>{privacy_note}'
    if compact:
        footnote=f'<div class="contact-footnote">{footnote}</div>'
    return f"""<div class="contact-card">
{direction}<p class="contact-notice" id="contact-unavailable">{E(disabled)}</p>
<form method="post" class="ukkv-contact-form" aria-label="{E(heading)}" aria-describedby="contact-privacy"
  data-loading="{E(loading)}" data-verified="{E(ready)}" data-error="{E(error)}">
<fieldset disabled hidden><div class="contact-fields">
<label>{E(recipient)}<select name="recipient" required>{keys}</select></label>
<label>{E(project)}<select name="project" required>{projects}</select></label>
<label>{E(purpose)}<select name="purpose" required>{purposes}</select></label>
<label>{E(name)}<input name="name" autocomplete="name" maxlength="100" required></label>
<label>{E(email)}<input name="email" type="email" autocomplete="email" maxlength="200" required></label>
<label class="contact-wide">{E(message)}<textarea name="message" rows="4" minlength="10" maxlength="4000" required></textarea></label>
</div><div hidden><input name="website" value="" tabindex="-1" autocomplete="off"></div>
<input type="hidden" name="lang" value="{lang}"><input type="hidden" name="request_id">
<div class="contact-actions">
  <button type="button" class="contact-verify">{E(verify)}</button>
  <div class="contact-verification" hidden></div>
  <p class="contact-status" role="status" aria-live="polite"></p>
  <button type="submit" class="contact-submit" disabled>{E(send)}</button>
</div>
</fieldset></form>
{footnote}</div>"""

def render_popup(lang, icon):
    form_label,*_=actions[lang]
    close={'hu':'Vissza az elérhetőségekhez','de':'Zurück zu den Kontaktdaten','en':'Back to contact options'}[lang]
    cross='<svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="m6 6 12 12M18 6 6 18"/></svg>'
    return (
        f'<a class="contact-launch" href="{E(routes[lang])}">{icon}<span>{E(form_label)}</span>'
        '<svg aria-hidden="true" focusable="false" width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="m6 4 4 4-4 4"/></svg></a>',
        f"""<dialog class="quick-contact" id="quick-contact-form" aria-labelledby="quick-contact-title">
<header class="quick-contact-head">
<div class="quick-contact-title"><span class="quick-contact-symbol">{icon}</span>
<div><p class="quick-contact-kicker">UKKV Wien</p><h2 id="quick-contact-title" tabindex="-1">{E(form_label)}</h2></div></div>
<button class="quick-contact-close" type="button" aria-label="{E(close)}">{cross}</button></header>
<div class="quick-contact-body">{render_form(lang,compact=True)}</div>
</dialog>"""
    )

def render_contact(lang,shared_header,shared_footer,style_version,origin,assets,description,metadata):
    _,title,heading,intro,*_=texts[lang]
    base=origin.rstrip("/")
    alternates=''.join(f'<link rel="alternate" hreflang="{locale}" href="{E(base+routes[k])}">' for k,locale in langs.items())
    canonical=base+routes[lang]
    return f"""<!doctype html>{generated_marker}
<html lang="{langs[lang]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)} | UKKV Wien</title><meta name="description" content="{E(description)}">{metadata}<link rel="canonical" href="{E(canonical)}">{alternates}<link rel="alternate" hreflang="x-default" href="{E(base+routes['hu'])}"><link rel="icon" href="/assets/ukkv-favicon.svg" type="image/svg+xml"><meta name="theme-color" content="#5c315e"><link rel="stylesheet" href="/assets/site.css?v={style_version}">{assets}</head><body>
{shared_header}
<main id="content"><section class="section contact-section"><div class="shell"><div class="section-intro contact-heading"><p class="eyebrow">{E(title)} · UKKV Wien</p><h1>{E(heading)}</h1><p>{E(intro)}</p></div>
{render_form(lang)}</div></section></main>
{shared_footer}</body></html>"""
