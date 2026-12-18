"""Public UKKV identity, contact channels and website privacy, in three languages."""
from html import escape as E

NAME = 'Ungarischer Kunst und Kultur Verein • Wien'
OFFICE = 'office@ukkv.at'
ADDRESS = 'Schwedenplatz 2 / Laurenzenberg 5, Top 8–9, 1010 Wien, Österreich'
ROUTES = {'hu':'impresszum-adatvedelem/','de':'de-at/impressum-datenschutz/','en':'en/legal-privacy/'}
PROJECT_CONTACTS = (
    ('maMUT', 'mammut@ukkv.at'),
    ('VIPACH', 'vipach@ukkv.at'),
    ('Bécsi Szelet', 'becsiszelet@ukkv.at'),
    ('DÖR', 'dor@ukkv.at'),
    ('Be Smart Kids Club', 'besmartkids@ukkv.at'),
    ('Art Without Borders Vienna', 'artwithoutborders@ukkv.at'),
)
LABELS = {'hu':'Impresszum és adatvédelem','de':'Impressum und Datenschutz','en':'Legal notice and privacy'}
FORM_LABELS = {'hu':'Részletes adatkezelési tájékoztató','de':'Ausführliche Datenschutzinformation','en':'Full privacy notice'}
PROVIDER_LINKS = (
    ('GitHub', 'https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement'),
    ('Google', 'https://policies.google.com/privacy'),
    ('Cloudflare', 'https://www.cloudflare.com/privacypolicy/'),
    ('Österreichische Datenschutzbehörde', 'https://dsb.gv.at/'),
)
TEXT = {
 'hu': {
  'summary':'A bécsi UKKV weboldalának felelősei, hivatalos elérhetőségei és az adatkezelés szabályai a kapcsolatfelvételnél.',
  'status':'Az UKKV egyesület alapítása folyamatban van. ZVR-szám még nincs. Az oldal nem állítja, hogy az egyesület nyilvántartásba vétele megtörtént.',
  'identity':('Ki felel ezért a weboldalért?', 'A weboldal tartalmáért és az itt beérkező megkeresések kezeléséért az alapítás alatt álló UKKV nevében Hierholcz Anna és Bánhalmi Norbert felel. Ők az adatvédelemmel kapcsolatos kérdések kapcsolattartói is.'),
  'channels':('Melyik címre írjak?', 'Általános, tagsági vagy adatvédelmi kérdéshez használja a központi címet. Az alábbi e-mail-címek az UKKV-nál az adott témához tartozó megkereséseknek szólnak. A külön projektoldalakon indított regisztrációra az ott megnevezett szervező tájékoztatója vonatkozik.'),
  'blocks': [
   ('Milyen adatokat használunk?', 'Ha ír nekünk, a nevét, e-mail-címét és üzenetét kezeljük. Az űrlap emellett a kiválasztott címzettet, projektet és az ügy típusát is továbbítja. Ezekből tudjuk, kinek kell megválaszolnia a levelet. Az e-mail-címre az űrlap automatikus átvételi visszaigazolást küld. Az adatok megadása önkéntes, de a cím és az üzenet nélkül nem tudunk válaszolni. Kérjük, ne küldjön érzékeny adatot.'),
   ('Miért kezeljük, és meddig őrizzük meg?', 'A megkeresés kezelése és a visszaélések elleni védelem jogos érdekünk (GDPR 6. cikk (1) f) pont). A kérésére tett, szerződést megelőző lépés vagy szerződés teljesítése esetén a 6. cikk (1) b) pontja alkalmazandó. Az üzenetet az ügy lezárásához és szükség esetén a kapcsolódó igények tisztázásához szükséges ideig tartjuk meg. Kötelező megőrzés esetén a vonatkozó határidő irányadó.'),
   ('Ki férhet hozzá?', 'A megkeresést az ügyben illetékes munkatársak kezelik. Az oldal a GitHub Pages szolgáltatáson fut. A nyilvános űrlap a Google Apps Script és Google Workspace segítségével küld levelet. Az Ön által elindított ellenőrzéshez a Cloudflare Turnstile technikai adatokat dolgoz fel. A szolgáltatók adatkezelési és nemzetközi adattovábbítási feltételei az alábbi linkeken érhetők el.'),
   ('Mi történik külső tartalmak megnyitásakor?', 'Az UKKV ezen a weboldalon nem használ hirdetési vagy analitikai sütiket. A YouTube-lejátszó csak külön kérésre töltődik be, ekkor kapcsolat létesül a Google szolgáltatásával. A térkép, a LinkedIn, a WhatsApp és a külön projektoldalak megnyitását követően az adott szolgáltató vagy szervező tájékoztatója érvényes.'),
   ('Milyen jogai vannak?', 'Kérhet hozzáférést, helyesbítést és a feltételek fennállásakor törlést, korlátozást vagy adathordozhatóságot. A jogos érdeken alapuló kezelés ellen tiltakozhat. Írjon az office@ukkv.at címre, vagy forduljon az osztrák adatvédelmi hatósághoz (Datenschutzbehörde). Az űrlap nem hoz automatizált, Önre nézve joghatással járó döntést.'),
  ],
  'sources':'Szolgáltatói tájékoztatók és panasz',
 },
 'de': {
  'summary':'Verantwortliche, offizielle Kontaktadressen und Informationen zum Datenschutz bei Anfragen an UKKV Wien.',
  'status':'Der Verein befindet sich in Gründung. Eine ZVR-Zahl liegt noch nicht vor. Diese Website bestätigt keine Eintragung.',
  'identity':('Wer ist für diese Website verantwortlich?', 'Für die Inhalte dieser Website und die Bearbeitung der hier eingehenden Anfragen sind Anna Hierholcz und Norbert Bánhalmi für die Gründungsinitiative UKKV verantwortlich. Sie sind auch die Ansprechpersonen für Datenschutzanliegen.'),
  'channels':('An welche Adresse soll ich schreiben?', 'Für allgemeine Anliegen, Mitgliedschaft oder Datenschutz verwenden Sie bitte die zentrale Adresse. Die Projektadressen unten sind Anlaufstellen für Anfragen an UKKV zum jeweiligen Thema. Bei einer Anmeldung auf einer eigenen Projektseite gelten die Informationen der dort genannten Veranstalter:innen.'),
  'blocks': [
   ('Welche Daten verarbeiten wir?', 'Wenn Sie uns schreiben, verarbeiten wir Ihren Namen, Ihre E-Mail-Adresse und Ihre Nachricht. Das Formular übermittelt außerdem die gewählten Empfänger:innen, das Projekt und die Art des Anliegens. Damit leiten wir Ihre Nachricht intern an die richtige Stelle. Das Formular sendet eine automatische Eingangsbestätigung per E-Mail. Die Angaben sind freiwillig; ohne Adresse und Nachricht können wir nicht antworten. Bitte übermitteln Sie keine sensiblen Daten.'),
   ('Wozu und wie lange?', 'Die Bearbeitung von Anfragen und der Schutz vor Missbrauch liegen in unserem berechtigten Interesse (Art. 6 Abs. 1 lit. f DSGVO). Wenn Sie vorvertragliche Maßnahmen verlangen oder die Verarbeitung zur Vertragserfüllung erforderlich ist, gilt Art. 6 Abs. 1 lit. b DSGVO. Wir bewahren Anfragen so lange auf, wie es für die Erledigung und gegebenenfalls für die Klärung damit verbundener Ansprüche erforderlich ist. Gesetzliche Aufbewahrungspflichten gehen vor.'),
   ('Wer erhält die Daten?', 'Die zuständigen Personen bearbeiten das Anliegen. GitHub Pages stellt die Website bereit. Google Apps Script und Google Workspace übernehmen den Versand aus dem Kontaktformular. Wenn Sie die Überprüfung starten, verarbeitet Cloudflare Turnstile technische Daten zum Schutz vor Missbrauch. Die Anbieter informieren über ihre Datenverarbeitung und die Voraussetzungen für internationale Übermittlungen in den unten verlinkten Hinweisen.'),
   ('Was passiert bei externen Inhalten?', 'UKKV verwendet auf dieser Website keine Analyse- oder Werbe-Cookies. Der YouTube-Player lädt erst auf Wunsch und stellt dann eine Verbindung zu Google her. Beim Öffnen von Karten, LinkedIn, WhatsApp oder externen Projektseiten gelten die Datenschutzinformationen des jeweiligen Anbieters oder Veranstalters.'),
   ('Welche Rechte haben Sie?', 'Sie haben das Recht auf Auskunft und Berichtigung und, unter den gesetzlichen Voraussetzungen, auf Löschung, Einschränkung oder Datenübertragbarkeit. Einer Verarbeitung aufgrund berechtigter Interessen können Sie widersprechen. Schreiben Sie an office@ukkv.at oder wenden Sie sich an die österreichische Datenschutzbehörde. Das Formular trifft keine automatisierten Entscheidungen mit rechtlicher Wirkung für Sie.'),
  ],
  'sources':'Datenschutzhinweise der Anbieter und Beschwerdemöglichkeit',
 },
 'en': {
  'summary':'Who runs the UKKV Wien website, official contact addresses, and how we handle personal data when you get in touch.',
  'status':'The association is in formation. A ZVR registration number has not yet been issued. This site does not confirm registration.',
  'identity':('Who is responsible for this website?', 'Anna Hierholcz and Norbert Bánhalmi are responsible for this website and the handling of messages received here on behalf of the UKKV initiative in formation. They are also the points of contact for privacy enquiries.'),
  'channels':('Which address should I use?', 'Use the general address for office, membership or privacy enquiries. The project email addresses below are UKKV contact channels for those topics. Registrations on a separate project website are covered by the notice of the organiser named there.'),
  'blocks': [
   ('What information do we use?', 'When you contact us, we handle your name, email address and message. The form also passes on your choice of recipient, project and enquiry type so we can direct the message to the right person. The form automatically emails you an acknowledgement. Giving us these details is voluntary, but we need an address and message to reply. Please do not send sensitive information.'),
   ('Why do we use it, and how long do we keep it?', 'Handling enquiries and preventing misuse are our legitimate interests (GDPR Article 6(1)(f)). Article 6(1)(b) applies if you ask us to take steps before entering a contract or if processing is necessary to perform a contract. We keep enquiries for as long as needed to resolve them and, where necessary, to address related claims. Statutory retention duties take precedence.'),
   ('Who receives the data?', 'The people responsible for your enquiry handle it. GitHub Pages hosts this site. Google Apps Script and Google Workspace are used to send email from the form. When you start verification, Cloudflare Turnstile processes technical data to prevent abuse. The links below explain the providers’ data handling and conditions for international transfers.'),
   ('What happens when I open external content?', 'UKKV does not use advertising or analytics cookies on this site. The YouTube player loads only on request, which connects you to Google. When you open a map, LinkedIn, WhatsApp or a separate project site, the relevant service or organiser provides its own privacy notice.'),
   ('What rights do you have?', 'You can request access, rectification and, where the applicable conditions are met, erasure, restriction or data portability. You can object to processing based on legitimate interests. Email office@ukkv.at, or complain to the Austrian Data Protection Authority. The form does not make automated decisions with legal effects for you.'),
  ],
  'sources':'Provider notices and complaints',
 },
}

def privacy_link(code, label=None):
    return f'<a class="source" href="/{ROUTES[code]}">{E(label or LABELS[code])}</a>'

def render_trust(code, heading_icon, address, topic_mark):
    t = TEXT[code]
    identity, explanation = t['identity']
    channels, channel_copy = t['channels']
    contacts = ''.join(f'<li><strong>{E(project)}</strong>: <a href="mailto:{E(email)}">{E(email)}</a></li>' for project,email in PROJECT_CONTACTS)
    section_families = ("privacy","dialogue","archive","privacy","network","privacy","privacy","privacy")
    sections = ''.join(f'<section{topic_mark(f"legal-clause-{i+1}",section_families[i % len(section_families)])}><h2>{E(q)}</h2><p>{E(a)}</p></section>'
                       for i,(q,a) in enumerate(t['blocks']))
    providers = ''.join(f'<li><a href="{E(url)}" rel="noopener noreferrer">{E(label)}</a></li>' for label,url in PROVIDER_LINKS)
    return f'''<section class="section legal-section"{topic_mark("legal-page","privacy")}><div class="shell">
<div class="section-intro"><p class="eyebrow">UKKV Wien</p><h1>{E(LABELS[code])}</h1><p>{E(t['summary'])}</p></div>
<article class="card legal-copy"{topic_mark("legal-overview","privacy")}><section{topic_mark("legal-identity","network")}><h2>{heading_icon}{E(identity)}</h2><p><strong>{E(NAME)}</strong></p><p>{E(t['status'])}</p><p>{E(explanation)}</p>{address}</section>
<section{topic_mark("legal-channels","dialogue")}><h2>{E(channels)}</h2><p>{E(channel_copy)}</p><ul>{contacts}</ul></section>{sections}
<section{topic_mark("legal-sources","archive")}><h2>{E(t['sources'])}</h2><ul>{providers}</ul></section></article></div></section>'''

