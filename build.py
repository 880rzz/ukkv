from pathlib import Path
from html import escape as E
import json
import re
from hashlib import sha256
from urllib.parse import urlsplit
from past_events import EVENTS
from topic_variants import TopicVariants
from public_trust import NAME, OFFICE, PROJECT_CONTACTS, ROUTES as trust_routes, LABELS as trust_labels, TEXT as trust_text, privacy_link, render_trust
from contact_pages import generated_marker, render_contact, render_popup, routes as contact_routes

root = Path(__file__).parent
topics = TopicVariants(root / "assets" / "topic")
pages = []

def write_page(target, html):
    pages.append((target, html))

def asset_version(name):
    return sha256((root / 'assets' / name).read_bytes()).hexdigest()[:10]

style_version = asset_version("site.css")
bridge_style_version = asset_version("cultural-bridge.css")
logo_version = asset_version("ukkv-logo.svg")
urls = ('https://www.musicaltarsulat.at/', 'https://www.vipach.at/', 'https://www.becsiszelet.at/', 'https://www.diaszporaterkep.hu/')
config = json.loads((root / 'links.json').read_text()) if (root / 'links.json').exists() else {}
langs = {'hu': ('','hu','Magyar'), 'de': ('de-at/','de-AT','Deutsch'), 'en': ('en/','en','English')}
# The release switch stays absent by default. See README before enabling.
contact_active = config.get('contact_enabled') is True


def contact_assets(prefix):
    return (
        f'<link rel="stylesheet" href="{prefix}assets/ukkv-contact.css?v={asset_version("ukkv-contact.css")}">'
        f'<script defer src="{prefix}assets/ukkv-contact-config.js?v={asset_version("ukkv-contact-config.js")}"></script>'
        f'<script defer src="{prefix}assets/ukkv-contact.js?v={asset_version("ukkv-contact.js")}"></script>'
    )

# Meaningful labels are always visible; line icons are decorative.
nav_paths = {
 'home': '<path d="m3.5 10 8.5-6.5 8.5 6.5M6 9v11h12V9m-8 11v-6h4v6"/>',
 'what-we-do': '<path d="M4 20V8l8-5 8 5v12M4 20h16M8 20v-7m4 7v-7m4 7v-7"/>',
 'past-events': '<path d="M4 12a8 8 0 1 1 2.34 5.66M4 12V6m0 6h6m2-4v4l2.5 2.5"/>',
 'events': '<rect x="4" y="6" width="16" height="14" rx="2"/><path d="M4 10h16M8 4v4m8-4v4m-7 6h2m2 0h2m-6 3h2"/>',
 'purpose': '<circle cx="12" cy="12" r="8"/><path d="m15.4 8.6-2 4.8-4.8 2 2-4.8 4.8-2Z"/>',
 'projects': '<rect x="3.5" y="6" width="17" height="14" rx="2"/><path d="M3.5 9.5h17M8 6V4m8 2V4m-7 11 2 2 4-4"/>',
 'people': '<circle cx="10" cy="8" r="3"/><path d="M4 19v-1a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v1m.5-13a3 3 0 0 1 0 6m4.5 7v-1a4 4 0 0 0-3-3.9"/>',
 'press': '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 8h8m-8 4h3m-3 4h8m-2-4h2"/>',
 'articles': '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 8h8m-8 4h3m-3 4h8m-2-4h2"/>',
 'documentation': '<path d="M8 5H6a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-4l-2-2H8Z"/><path d="M8 12h8m-8 4h5"/>'
}

def nav_icon(key):
    return f'<svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{nav_paths[key]}</svg>'


project_nav_labels = {
 'hu': ('Zenés színház és magyar nyelvű előadások Bécsben.', 'Kortárs fotográfia és kiállítások Bécsben.', 'Bécsi történetek, kultúra és közösségi hírek.', 'Magyar közösségek, programok és tanulási lehetőségek térképe.', 'Digitális készségek és közösségi feladatok fiataloknak.', 'Tervezett nemzetközi kiállítássorozat és digitális galéria.'),
 'de': ('Musiktheater und ungarischsprachige Aufführungen in Wien.', 'Zeitgenössische Fotografie und Ausstellungen in Wien.', 'Wiener Geschichten, Kultur und Neuigkeiten aus der Gemeinschaft.', 'Karte ungarischer Gemeinschaften, Veranstaltungen und Bildungsangebote.', 'Digitale Kompetenzen und Gemeinschaftsarbeit für Jugendliche.', 'Geplante internationale Ausstellungsreihe und digitale Galerie.'),
 'en': ('Musical theatre and Hungarian-language performances in Vienna.', 'Contemporary photography and exhibitions in Vienna.', 'Vienna stories, culture and community news.', 'A map of Hungarian communities, events and learning opportunities.', 'Digital skills and community work for young people.', 'A planned international exhibition series and digital gallery.'),
}


def section_navigation(code, items, destinations=None, project_base=''):
    destinations = destinations or {}
    links = []
    for key, label in items:
        icon = nav_icon(key)
        if key == 'projects':
            caret = '<svg class="nav-caret" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="m3.5 6 4.5 4 4.5-4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
            projects = ''.join(
                f'<li><a href="{href(project_base+f"#project-{i}")}"><strong>{E(project[1])}</strong><small>{E(description)}</small></a></li>'
                for i, (project, description) in enumerate(zip(countries[code]['project_info'], project_nav_labels[code]),1)
            )
            links.append(f'<details class="nav-projects"><summary>{icon}<span>{E(label)}</span>{caret}</summary><ul class="nav-project-list">{projects}</ul></details>')
        else:
            links.append(f'<a href="{href(destinations.get(key, "#" + key))}">{icon}<span>{E(label)}</span></a>')
    return ''.join(links)


menu_labels = {'hu':('Menü megnyitása','Menü bezárása'),
               'de':('Menü öffnen','Menü schließen'),
               'en':('Open navigation menu','Close navigation menu')}
nav_titles = {'hu':'Oldalszakaszok','de':'Abschnitte','en':'Page sections'}
upcoming_titles = {'hu':'Közelgő események','de':'Kommende Veranstaltungen','en':'Upcoming events'}
founder_titles = {'hu':'Alapítók','de':'Gründungsteam','en':'Founders'}
project_titles = {'hu':'Projektjeink','de':'Unsere Projekte','en':'Our projects'}

def language_switch(code, routes, prefix):
    return ''.join(f'<a lang="{locale}" hreflang="{locale}" href="{href(prefix+routes[key])}" aria-label="{key.upper()} · {E(label)}"'
                   + (' aria-current="page"' if key==code else '') + f'>{key.upper()}</a>'
                   for key,(_,locale,label) in langs.items())


def site_navigation(code, links):
    open_label, close_label = menu_labels[code]
    return (f'<button type="button" class="site-menu-toggle" aria-controls="site-sections" aria-expanded="false" aria-label="{E(open_label)}" data-open-label="{E(open_label)}" data-close-label="{E(close_label)}">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.55" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M4 7.5h16M4 12h16M4 16.5h16"/></svg></button>'
            f'<nav id="site-sections" class="site-nav" aria-label="{E(nav_titles[code])}">{links}</nav>')

lola_url = 'https://www.magyariskola.at/event-details/lola-alomkepei-becsi-magyar-musical-tarsulat-mamut'
lola_start = '2027-01-24T14:30:00+01:00'
lola = {
    'hu': ('Színház · maMUT', 'Lola álomképei', 'A Bécsi Magyar Musical Társulat <strong>magyar nyelvű zenés előadása</strong>. Lola rajzai megelevenednek, és egy kalózhajótól egy virágos faluig vezetik a nézőket.',
           '2027. január 24., vasárnap', 'Hasznos tudnivalók', 'Kapunyitás 14:00-kor, beengedés a nézőtérre 14:20-kor. A helyeket érkezési sorrendben lehet elfoglalni. Az előadáson 3 év alatti gyermekek nem vehetnek részt. Rendezte: Hierholcz Anna.',
           'Jegyek és regisztráció az iskola oldalán'),
    'de': ('Theater · maMUT', 'Lolas Traumwelten', 'Das Wiener Ungarische Musicalensemble erzählt eine <strong>musikalische Geschichte auf Ungarisch</strong>. Lolas Zeichnungen werden lebendig und führen vom Piratenschiff bis in ein blühendes Dorf.',
           'Sonntag, 24. Jänner 2027', 'Gut zu wissen', 'Einlass ab 14:00 Uhr, Einlass in den Zuschauerraum ab 14:20 Uhr. Freie Platzwahl nach Reihenfolge der Ankunft. Kinder unter drei Jahren können die Vorstellung nicht besuchen. Regie: Anna Hierholcz.',
           'Tickets und Anmeldung auf der Schulseite'),
    'en': ('Theatre · maMUT', 'Lola’s Dreamworlds', 'The Hungarian Musical Theatre Company Vienna presents a <strong>musical in Hungarian</strong>. Lola’s drawings come to life, taking the audience from a pirate ship to a village in bloom.',
           'Sunday, 24 January 2027', 'Good to know', 'Doors open at 14:00 and the auditorium opens at 14:20. Seats are taken in order of arrival. Children under three cannot attend the performance. Directed by Anna Hierholcz.',
           'Tickets and registration on the school website')
}
event_archive = json.loads((root / 'past-event-media.json').read_text(encoding='utf-8'))


def vipach_exhibitions_url(code):
    return event_archive['sources']['spontan'][code] + '#exhibitions'


def upcoming_event(code, prefix):
    category, title, lead, day, more, details, _ = lola[code]
    follow_up = event_archive['lola'][{'hu': 0, 'de': 1, 'en': 2}[code]]
    poster_lang = 'de-at' if code == 'de' else 'hu'
    stem = f'{prefix}assets/events/lola-alomkepei-2027-{poster_lang}'
    poster_alt,credit,button= {
        'hu': ('A Lola álomképei című előadás hivatalos plakátja', 'Plakát: Bécsi Magyar Iskola', 'Jegyek és regisztráció'),
        'de': ('Offizielles Plakat zur Aufführung Lolas Traumwelten', 'Plakat: Wiener Ungarische Schule', 'Tickets und Anmeldung'),
        'en': ('Official poster for Lola’s Dreamworlds, in Hungarian', 'Poster: Vienna Hungarian School', 'Tickets and registration'),
    }[code]
    poster_source = 'https://freiebuehnewien.at/vorstellungen/lolas-traumwelten/' if code=='de' else lola_url
    return (f'<article class="next-event" id="lola"{topics.mark("event-lola", "stage")} aria-labelledby="lola-heading">'
            f'<figure class="event-poster"><img src="{stem}-480.webp" srcset="{stem}-480.webp 480w, {stem}-960.webp 960w" '
            f'sizes="(max-width: 680px) calc(100vw - 4.5rem), (max-width: 1200px) 40vw, 480px" width="480" height="480" alt="{E(poster_alt)}" loading="lazy" decoding="async">'
            f'<figcaption><a href="{href(poster_source)}">{E(credit)}{arrow}</a></figcaption></figure>'
            f'<div class="event-copy"><p class="eyebrow">{E(category)}</p>'
            f'<h3 id="lola-heading">{E(title)}</h3><p class="event-brief">{lead}</p><p class="event-brief">{E(follow_up)}</p>'
            f'<div class="event-facts"><strong><time datetime="{lola_start}">{E(day)} · 14:30–16:30</time></strong><span>Freie Bühne Wien · Wiedner Hauptstraße 60B, 1040 Wien</span></div>'
            + reading_fold(more, f'<p>{E(details)}</p>')
            + f'<a class="event-registration" href="{href(lola_url)}">{E(button)}{arrow}</a></div></article>')


def art_summary(description, code):
    return f'<p class="art-category-description">{emphasis(description,code,profile=True)}</p>'

def art_categories(code):
    labels = {
      'hu': ('Művészeti területeink', 'Négy terület. Közös kulturális horizont.', 'Művészet és közösség', [
        ('Színház','maMUT · Bécsi Magyar Musical Társulat','Zenés színház, közös alkotás, élő történetek. A maMUT próbáin és előadásain a magyar nyelv a színpad természetes része. Ismerje meg a társulat munkáját.','#project-1','További információ'),
        ('Fotózás','VIPACH · Vienna Photo Art & Creative Hub','Kortárs fotográfia Bécsben. Kiállítások, képek és találkozások alkotók és közönség között.','#project-2','További információ'),
        ('Képzőművészet','Art Without Borders Vienna','Nemzetközi művészeket összekapcsoló, tervezett kiállítási és digitális galériaprojekt.','#project-6','További információ'),
        ('Közösség és digitális projektek','Bécsi Szelet · DÖR · Be Smart Kids Club','Közösségi magazin, digitális tájékozódás és fiatalokat támogató készségfejlesztés.','#project-3','További információ')]),
      'de': ('Unsere Kunstbereiche', 'Vier Bereiche. Ein gemeinsamer kultureller Horizont.', 'Kunst und Gemeinschaft', [
        ('Theater','maMUT · Ungarisches Musicalensemble Wien','Musiktheater, gemeinsames Gestalten und lebendige Geschichten. Bei Proben und Aufführungen wird Ungarisch ganz selbstverständlich zur Bühnensprache. Entdecken Sie die Arbeit des Ensembles.','#project-1','Mehr erfahren'),
        ('Fotografie','VIPACH · Vienna Photo Art & Creative Hub','Zeitgenössische Fotografie in Wien. Ausstellungen, Bilder und Begegnungen zwischen Kunstschaffenden und Publikum.','#project-2','Mehr erfahren'),
        ('Bildende Kunst','Art Without Borders Vienna','Ein geplantes Ausstellungs- und Digitalgalerieprojekt, das internationale Kunstschaffende verbindet.','#project-6','Mehr erfahren'),
        ('Gemeinschaft & digitale Projekte','Bécsi Szelet · DÖR · Be Smart Kids Club','Community-Magazin, digitale Orientierung und Kompetenzförderung für junge Menschen.','#project-3','Mehr erfahren')]),
      'en': ('Our artistic fields', 'Four disciplines. One shared cultural horizon.', 'Art and community', [
        ('Theatre','maMUT · Hungarian Musical Theatre Company Vienna','Musical theatre, creative collaboration and live storytelling. At maMUT rehearsals and performances, Hungarian becomes a natural part of the stage. Discover the company’s work.','#project-1','Discover more'),
        ('Photography','VIPACH · Vienna Photo Art & Creative Hub','Contemporary photography in Vienna. Exhibitions, images and encounters between artists and audiences.','#project-2','Discover more'),
        ('Visual arts','Art Without Borders Vienna','A planned exhibition and digital gallery project connecting artists internationally.','#project-6','Discover more'),
        ('Community & digital projects','Bécsi Szelet · DÖR · Be Smart Kids Club','A community magazine, digital orientation and skills initiatives for young people.','#project-3','Discover more')])
    }
    title, subtitle, eyebrow, items = labels[code]
    icons = [
      '<svg class="art-category-icon" viewBox="0 0 120 120" fill="none" aria-hidden="true"><path d="M25 35c0-12 10-21 22-21 6 0 10 3 13 8 3-5 8-8 14-8 12 0 21 9 21 21 0 20-18 37-35 52C43 72 25 55 25 35Z"/><path d="M37 39c7-5 14-5 23 0 9-5 16-5 23 0M43 52l9 4m25-4-9 4M48 68l12 7 12-7"/></svg>',
      '<svg class="art-category-icon" viewBox="0 0 120 120" fill="none" aria-hidden="true"><path d="M20 39h80v54H20z"/><path d="M35 39l7-13h36l7 13M44 66a16 16 0 1 0 32 0 16 16 0 0 0-32 0Z"/><path d="M87 49h4"/></svg>',
      '<svg class="art-category-icon" viewBox="0 0 120 120" fill="none" aria-hidden="true"><path d="M60 17c24 0 43 18 43 41 0 19-14 34-32 34h-8c-5 0-8-4-6-9l4-9c2-5-2-9-7-8-17 2-37-8-37-26 0-13 18-23 43-23Z"/><circle cx="39" cy="43" r="4"/><circle cx="59" cy="33" r="4"/><circle cx="79" cy="44" r="4"/></svg>',
      '<svg class="art-category-icon" viewBox="0 0 120 120" fill="none" aria-hidden="true"><circle cx="44" cy="42" r="14"/><circle cx="82" cy="47" r="11"/><path d="M17 96c2-20 12-30 27-30s25 10 27 30M70 72c17-5 30 5 33 23"/></svg>'
    ]
    cards = ''.join(f'<article class="art-category art-category--{i}"{topics.mark(f"art-{i}", ("stage", "lens", "gallery", "network")[i-1])}><div class="art-category-top"><span class="art-category-number">0{i}</span><span class="art-category-kicker">{E(eyebrow)}</span></div><h3 class="art-category-title">{E(item[0])}</h3><p class="art-category-project">{E(item[1])}</p>{art_summary(item[2],code)}<a href="{item[3]}" class="art-category-link">{E(item[4])} <span aria-hidden="true">↗</span></a></article>' for i, item in enumerate(items, 1))
    return f'<section class="art-categories" id="what-we-do"{topics.mark("home-arts", "crossing")} aria-labelledby="art-categories-title"><div class="shell"><div class="art-categories-heading"><p class="eyebrow">UKKV / {E(eyebrow)}</p><h2 id="art-categories-title">{E(title)}</h2><p>{E(subtitle)}</p></div><div class="art-category-grid">{cards}</div></div></section>'

origin = config.get('base', 'https://www.ukkv.at/').rstrip('/')+'/'
name = NAME
profiles = json.loads((root / 'profile.json').read_text(encoding='utf-8'))
countries = {
'hu': {
 'tag':'Bécs · Művészet és közösség',
 'title':['Magyar gyökerek.', 'Közös horizont.'],
 'lead':'Egy próbateremben, egy kiállításon vagy egy megtalált hétvégi programon kezdődhet. Az UKKV az ausztriai őshonos magyar közösség, a diaszpóra és Bécs nemzetközi közönsége között teremt alkalmat a találkozásra.',
 'description':'Az UKKV küldetése: összekötni Ausztria őshonos magyar közösségét, a magyar diaszpórát és Bécs nemzetközi kulturális életét.',
 'nav':['Küldetés', 'Projektek', 'Alapítók'],
 'cta':'Ismerje meg a projekteket',
 'about_tag':'01 / Kik vagyunk',
 'about_title':'Kik vagyunk',
 'about':'A burgenlandi magyar közösségek, az újonnan érkező családok és a bécsi alkotók különböző tapasztalatokat hoznak. Az UKKV azért dolgozik, hogy ezekből közös programok és együttműködések szülessenek.',
 'pillars':[('A család nem tudja, hol kezdje.', 'A DÖR térképén település szerint kereshet magyar közösségeket, oktatást és programokat. A Bécsi Szelet helyi történetekkel és kulturális hírekkel segít eligazodni.'), ('A gyerek érti a magyart, de ritkán használja.', 'A maMUT próbáin a nyelv a közös alkotás része. A Be Smart Kids Club a digitális készségeket közösségi feladatokhoz köti, hogy a fiatalok szerepet vállalhassanak a diaszpóra szervezeteiben.'), ('Az alkotó nehezen jut el új közönséghez.', 'A VIPACH kiállításai példát adnak arra, hogyan találkozhatnak művészek és nézők. Az Art Without Borders Vienna következő lépésként több országból hívna alkotókat és kulturális képviseleteket.')],
 'projects_tag':'02 / A közös munka',
 'projects_title':'Hol lehet bekapcsolódni?',
 'projects_intro':'A már elérhető, önálló projektek és a következő lépések egy helyen. Az aktuális programokat és a részvételi feltételeket az adott projekt oldalán találja.',
 'project_info':[
 ('Színpad','maMUT · Bécsi Magyar Musical Társulat','Zenés színház, ahol a magyar nyelv és a közös alkotás élő gyakorlattá válik. A próbától az előadásig a történetmesélés, az ének és a színpadi jelenlét kap teret.'),
 ('Fotográfia és kiállítás','VIPACH · Vienna Photo Art & Creative Hub','Kortárs fotográfiai és vizuális művészeti közeg Bécsben. Kiállítások és alkotói találkozások, amelyek párbeszédet indítanak kép, művész és közönség között.'),
 ('Magazin','Bécsi Szelet','Magyar nyelvű bécsi magazin német nyelvű tartalmakkal is. Helyi történeteken, kulturális programokon és közösségi híreken keresztül teszi érthetőbbé a várost. A kiadó a Központi Szövetség.'),
 ('Digitális térkép','DÖR · Diaszpóra Ökoszisztéma Rendszer','A magyar közösségek, programok és tanulási lehetőségek kereshető térképe. A cél, hogy egy család vagy szervezet gyorsan megtalálja a neki fontos hivatalos forrást.'),
 ('Ifjúság','Be Smart Kids Club','Olyan fiataloknak szóló kezdeményezés, amely a digitális készségeket közösségi feladatokkal köti össze. A résztvevők kipróbálhatják, hogyan vihető tovább a diaszpóra egyesületeinek munkája.'),
 ('Kiállítási terv','Art Without Borders Vienna','Tervezett bécsi kiállítássorozat és digitális galéria. Különböző országok Bécsben működő művészeit és kulturális, diplomáciai szereplőit hívná párbeszédre. Az önálló weboldal később készül.')],
 'team_tag':'03 / Alapítói portrék',
 'team_title':'Két pálya, közös ügy.',
 'team_text':'Anna a színpad és a művészeti nevelés, Norbert a fotográfia és a közösségi technológia felől érkezik. Az alapítói szerepek mellett megmutatjuk azt a munkát is, amelyre az UKKV épít.',
 'anna_role':'Alapító · elnöki feladatkör',
 'anna':'Hierholcz Anna a budapesti Balett Intézet növendékeként kezdett, első színpadi fellépése az Erkel Színházban volt. A bécsi Art Rotation műhelyben musicaléneklést és színpadi, illetve filmes szerepformálást tanult. Játszott a Svung Bécsi Magyar Színházban, és az improvizáció felé is nyitott a bécsi Flash Theaterben.',
 'norbi_role':'Alapító · pénztárosi feladatkör',
 'norbi':'Bánhalmi Norbert 1999 óta foglalkozik fotográfiával. Informatikai háttérrel indult, 2006-ban létrehozta a HIPStudiót, később a New York Institute of Photography képzésén tanult. Bécs és Budapest között dolgozik; portréiban és dokumentarista munkáiban az identitás és a közösségi emlékezet foglalkoztatja.',
 'learn':'A projektről', 'elsewhere':'Megnyitás más nyelven', 'hungarian':'Megnyitás magyarul', 'soon':'Önálló oldal később',
 'first':'maMUT · Társulat', 'second':'Bécsi Magyar Iskola · Tanárok',
 'footer':'Magyar művészet, közösségi tanulás és nemzetközi párbeszéd.',
 'anna_more':'2024-ben létrehozta a maMUT-ot, amelynek művészeti vezetője. A Bécsi Magyar Iskolában musicalfoglalkozást vezet; a Lola álomképei rendezőjeként a gyerekekkel végzett színpadi munka is megismerhető. A Bécsi Egyetemen szerzett közgazdasági végzettsége a szervezési és kommunikációs munkáját is segíti.',
 'norbi_more':'A VIPACH alapítójaként kortárs fotográfiai kiállításoknak teremt teret. A Bécsi Magyar Iskolában gyerekekkel és felnőttekkel dolgozik: azt tanítja, hogyan lesz a technikából saját látásmód és a képből történet. Az UKKV pénztárosi feladatköre a pénzügyi nyilvántartás és a beszámolás.',
 'legal':'Az egyesület nyilvántartásba vételét ez az oldal nem igazolja.',
 'privacy':'Az oldal nem használ analitikát vagy hirdetési sütit. A külső oldalakon azok saját adatvédelmi feltételei érvényesek.',
 'skip':'Ugrás a tartalomra'},
'de': {
 'tag':'Wien · Kunst und Gemeinschaft',
 'title':['Ungarische Wurzeln.', 'Ein gemeinsamer Horizont.'],
 'lead':'Wir verbinden die autochthone ungarische Volksgruppe in Österreich, die ungarische Diaspora und Wiens internationales Publikum. Auf der Bühne, in Ausstellungen und im Netz zeigen wir, wo Menschen gemeinsam gestalten, lernen und einander begegnen können.',
 'description':'UKKV verbindet die autochthone ungarische Volksgruppe in Österreich, die ungarische Diaspora und das internationale Kulturleben Wiens.',
 'nav':['Unser Anliegen', 'Projekte', 'Gründungsteam'], 'cta':'Projekte kennenlernen',
 'about_tag':'01 / Wer wir sind', 'about_title':'Wer wir sind',
 'about':'Ungarische Gemeinschaften im Burgenland, neu zugezogene Familien und Wiener Kunstschaffende bringen unterschiedliche Erfahrungen mit. UKKV arbeitet daran, daraus gemeinsame Vorhaben zu entwickeln.',
 'pillars':[('Familien wissen nicht, wo sie anfangen sollen.', 'Auf der DÖR-Karte finden sie nach Ort ungarische Gemeinschaften, Bildungsangebote und Veranstaltungen. Das Magazin Bécsi Szelet bietet Orientierung mit Geschichten und Kulturhinweisen aus Wien.'), ('Kinder verstehen Ungarisch, sprechen es aber selten.', 'Bei maMUT gehört die Sprache zum gemeinsamen Theaterspiel. Der Be Smart Kids Club verbindet digitale Fertigkeiten mit konkreten Aufgaben, über die Jugendliche in Diasporavereinen mitwirken können.'), ('Kunstschaffende erreichen schwer ein neues Publikum.', 'VIPACH zeigt mit seinen Ausstellungen, wie Kunstschaffende und Publikum zusammenkommen. Art Without Borders Vienna soll im nächsten Schritt Kunstschaffende und Kulturvertretungen mehrerer Länder einladen.')],
 'projects_tag':'02 / Was uns verbindet', 'projects_title':'Wo Sie mitmachen können',
 'projects_intro':'Hier finden Sie eigenständige, bereits zugängliche Projekte und geplante Vorhaben. Aktuelle Termine und Teilnahmebedingungen stehen auf den jeweiligen Projektseiten.',
 'project_info':[
 ('Bühne','maMUT · Ungarische Musicalgruppe in Wien','Musiktheater als gemeinsamer, lebendiger Zugang zur ungarischen Sprache. Von der Probe bis zur Aufführung geht es um Geschichten, Gesang und Präsenz auf der Bühne.'),
 ('Fotografie und Ausstellung','VIPACH · Vienna Photo Art & Creative Hub','Ein Wiener Raum für zeitgenössische Fotografie und visuelle Kunst. Ausstellungen und Begegnungen bringen Werke, Kunstschaffende und Publikum miteinander ins Gespräch.'),
 ('Magazin','Bécsi Szelet','Ein Wiener Magazin mit ungarischen und deutschen Beiträgen. Lokale Geschichten, Kulturtermine und Nachrichten öffnen einen Zugang zum Leben in der Stadt. Herausgeber ist der Zentralverband.'),
 ('Digitale Karte','DÖR · Diaszpóra Ökoszisztéma Rendszer','Eine durchsuchbare Karte zu ungarischen Gemeinschaften, Veranstaltungen und Bildungsangeboten. Familien und Organisationen sollen die jeweils passende offizielle Quelle schnell finden.'),
 ('Jugend','Be Smart Kids Club','Die Initiative verbindet digitale Kompetenzen junger Menschen mit Aufgaben für die Gemeinschaft. So können Jugendliche erproben, wie sie die Arbeit von Vereinen in der Diaspora mitgestalten und weiterführen.'),
 ('Ausstellungsprojekt in Planung','Art Without Borders Vienna','Eine geplante Wiener Ausstellungsreihe und digitale Galerie. Sie soll hier tätige Kunstschaffende sowie Kultur- und Diplomatievertretungen aus verschiedenen Ländern zum Austausch einladen. Eine eigene Website ist vorgesehen.')],
 'team_tag':'03 / Gründungsteam', 'team_title':'Zwei Wege, ein gemeinsames Anliegen.',
 'team_text':'Anna bringt Erfahrung von der Bühne und aus der Kunstvermittlung mit; Norbert verbindet Fotografie und digitale Gemeinschaftsprojekte. Ihre bisherige Arbeit zeigt, worauf UKKV aufbaut.',
 'anna_role':'Mitgründerin · Aufgaben der Obfrau',
 'anna':'Anna Hierholcz begann am Budapester Ballettinstitut und trat erstmals im Erkel-Theater auf. Bei Art Rotation Wien vertiefte sie Musicalgesang und Rollengestaltung für Bühne und Film. Sie spielte am ungarischen Theater Svung in Wien und widmete sich am Flash Theater auch der Improvisation.',
 'norbi_role':'Mitgründer · Aufgaben des Kassiers',
 'norbi':'Norbert Bánhalmi arbeitet seit 1999 mit Fotografie. Er kommt aus der Informatik, gründete 2006 HIPStúdió und absolvierte später eine Ausbildung am New York Institute of Photography. Er arbeitet zwischen Wien und Budapest und beschäftigt sich in Porträts und dokumentarischen Arbeiten mit Identität und gemeinschaftlicher Erinnerung.',
 'learn':'Zum Projekt', 'elsewhere':'In anderer Sprache öffnen', 'hungarian':'Auf Ungarisch öffnen', 'soon':'Eigene Seite in Planung',
 'first':'maMUT · Ensemble', 'second':'Ungarische Schule in Wien · Lehrkräfte',
 'footer':'Ungarische Kunst, gemeinsames Lernen und internationaler Dialog.',
 'anna_more':'2024 gründete sie die Musicalgruppe maMUT, die sie künstlerisch leitet. An der Ungarischen Schule in Wien betreut sie eine Musicalgruppe; ihre Arbeit mit Kindern auf der Bühne zeigt sich etwa in der Regie von Lola álomképei. Ihr wirtschaftswissenschaftlicher Abschluss an der Universität Wien ergänzt ihre künstlerische Erfahrung um Organisation und Kommunikation.',
 'norbi_more':'Als Gründer von VIPACH schafft er Raum für zeitgenössische Fotoausstellungen. An der Ungarischen Schule in Wien arbeitet er mit Kindern und Erwachsenen und vermittelt, wie aus Technik ein eigener Blick und aus Bildern Geschichten werden. Zur Aufgabe des Kassiers gehören Finanzaufzeichnungen und Berichterstattung.',
 'legal':'Diese Website ist kein Nachweis der Vereinseintragung.',
 'privacy':'Diese Website setzt keine Analyse- oder Werbe-Cookies ein. Für externe Seiten gelten deren eigene Datenschutzinformationen.',
 'skip':'Zum Inhalt springen'},
'en': {
 'tag':'Vienna · Art and community',
 'title':['Hungarian roots.', 'A shared horizon.'],
 'lead':'We bring Austria’s historic Hungarian minority, the Hungarian diaspora and Vienna’s international public together. On stage, in galleries and online, we help people find places to make art, learn and meet.',
 'description':'UKKV connects Austria’s historic Hungarian minority and the Hungarian diaspora with Vienna’s international cultural life.',
 'nav':['Mission', 'Projects', 'Founders'], 'cta':'Explore the projects',
 'about_tag':'01 / Who we are', 'about_title':'Who we are',
 'about':'Hungarian communities in Burgenland, newly arrived families and artists in Vienna bring different experiences. UKKV works to turn those experiences into shared projects.',
 'pillars':[('Families don’t know where to start.', 'On the DÖR map, they can search by location for Hungarian communities, learning opportunities and events. Bécsi Szelet helps readers find their way through Vienna with local stories and cultural news.'), ('Children understand Hungarian but rarely use it.', 'At maMUT rehearsals, the language is part of making theatre together. Be Smart Kids Club connects digital skills with practical tasks that help young people take a role in diaspora organisations.'), ('Artists struggle to reach new audiences.', 'VIPACH exhibitions show how artists can meet new audiences. The next step, Art Without Borders Vienna, would invite artists and cultural representatives from several countries to take part.')],
 'projects_tag':'02 / What brings us together', 'projects_title':'Where to get involved',
 'projects_intro':'Explore independent projects already open to the public and see what is planned next. Visit each project’s own site for dates and ways to take part.',
 'project_info':[
 ('On stage','maMUT · Hungarian Musical Theatre in Vienna','Music theatre gives the Hungarian language a place in shared creative practice. Rehearsals and performances bring together storytelling, singing and stagecraft.'),
 ('Photography and exhibitions','VIPACH · Vienna Photo Art & Creative Hub','A Vienna space for contemporary photography and visual art. Exhibitions and encounters invite conversation between artists, their work and the people who come to see it.'),
 ('Magazine','Bécsi Szelet','A Vienna magazine with Hungarian and German articles. Local stories, cultural events and community news offer a way into the life of the city. It is published by the Central Association.'),
 ('Digital map','DÖR · Hungarian Diaspora Map','A searchable map of Hungarian communities, events and learning opportunities. It helps families and organisations find the right official source quickly.'),
 ('Young people','Be Smart Kids Club','The initiative connects young people’s digital skills with practical community work. Participants can explore how to carry forward the work of diaspora associations.'),
 ('Proposed exhibition series','Art Without Borders Vienna','A planned Vienna exhibition series and digital gallery. It would bring together artists based in Vienna and cultural and diplomatic representatives of different countries. A dedicated website is planned.')],
 'team_tag':'03 / Founders', 'team_title':'Two paths, one shared purpose.',
 'team_text':'Anna comes from theatre and arts education. Norbert combines photography with digital community work. Their track records show what UKKV is building on.',
 'anna_role':'Co-founder · chair responsibilities',
 'anna':'Anna Hierholcz began at the Budapest Ballet Institute and first performed at the Erkel Theatre. At Art Rotation Vienna she studied musical theatre singing and role development for stage and screen. She performed with Vienna’s Hungarian theatre company Svung and explored improvisation with Flash Theater.',
 'norbi_role':'Co-founder · treasurer responsibilities',
 'norbi':'Norbert Bánhalmi has worked in photography since 1999. He began in information technology, founded HIPStúdió in 2006 and later trained at the New York Institute of Photography. He works between Vienna and Budapest. His portrait and documentary work explores identity and collective memory.',
 'learn':'Visit project', 'elsewhere':'Open in another language', 'hungarian':'Open in Hungarian', 'soon':'Dedicated website planned',
 'first':'maMUT · Ensemble', 'second':'Hungarian School in Vienna · Teachers',
 'footer':'Hungarian art, shared learning and international dialogue.',
 'anna_more':'In 2024 she founded maMUT, where she is artistic director. She leads a musical theatre group at the Hungarian School in Vienna; her direction of Lola álomképei is an example of her work with children on stage. Her economics degree from the University of Vienna complements her artistic experience with skills in organisation and communication.',
 'norbi_more':'As the founder of VIPACH, he creates space for contemporary photography exhibitions. At the Hungarian School in Vienna, he teaches children and adults how to turn technical skills into a point of view and images into stories. The treasurer’s remit covers financial records and reporting.',
 'legal':'This website does not confirm registration of the association.',
 'privacy':'This site does not use advertising or analytics cookies. External sites have their own privacy information.',
 'skip':'Skip to content'}
}

def href(value):
    return E(value, quote=True)

arrow = '<svg aria-hidden="true" focusable="false" width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M3.3 12.7 12.7 3.3M5.2 3.3h7.5v7.5" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def brand_metadata(code, canonical, title, description, archive=False, founder=None, page_type=None):
    locale = langs[code][1]
    locales = {'hu': 'hu_HU', 'de': 'de_AT', 'en': 'en_GB'}
    identity = origin + '#ukkv'
    address = {'@type': 'PostalAddress', 'streetAddress': 'Schwedenplatz 2 / Laurenzenberg 5, Top 8–9',
               'postalCode': '1010', 'addressCountry': 'AT', 'addressLocality': 'Wien'}
    organization = {
        '@type': 'Organization', '@id': identity, 'name': name,
        'alternateName': ['UKKV Wien', 'UKKV'],
        'url': origin, 'description': profiles[code]['description'], 'email': OFFICE,
        'address': address,
        'areaServed': {'@type': 'Country', 'name': 'Austria'},
        'contactPoint': {
            '@type': 'ContactPoint', 'contactType': 'general enquiries',
            'email': OFFICE, 'availableLanguage': ['hu', 'de-AT', 'en'],
            'url': origin + (contact_routes[code].lstrip('/') if contact_active else trust_routes[code]),
        },
        'logo': {'@type': 'ImageObject', 'url': origin + 'assets/ukkv-logo.svg'},
        'sameAs': ['https://www.linkedin.com/company/ukkv/'],
        'location': {'@type': 'Place', 'name': profiles[code]['location'],
            'address': address},
    }
    page = {
        '@type': page_type or ('CollectionPage' if archive else 'AboutPage'), '@id': canonical + '#page',
        'url': canonical, 'name': title, 'description': description, 'inLanguage': locale,
        'isPartOf': {'@id': origin + '#website'},
        'about' if archive else 'mainEntity': {'@id': identity},
    }
    website = {'@type': 'WebSite', '@id': origin + '#website', 'url': origin,
        'name': 'UKKV Wien', 'inLanguage': [l for _,l,_ in langs.values()], 'about': {'@id': identity}}
    graph = [organization, website, page]
    if canonical == origin + langs[code][0]:
        project = {
            '@type': 'Project', '@id': 'https://business.vipach.at/#service',
            'name': 'VIPACH for Business', 'url': 'https://business.vipach.at/',
            'description': {'hu': 'Az alapítás alatt álló UKKV Wien alapítói csapatának digitális kezdeményezése magyar vállalkozások ausztriai piacra lépéséhez, a VIPACH Form felülettel. A jogi üzemeltetés és adatkezelés átadásának igazolása még hátravan.', 'en': 'A digital initiative of the founding team of UKKV Wien, an association in formation, supporting Hungarian businesses entering Austria, together with VIPACH Form. Transfer of legal operation and data processing remains to be verified.', 'de': 'Eine digitale Initiative des Gründungsteams von UKKV Wien, einem Verein in Gründung, für den Markteintritt ungarischer Unternehmen in Österreich, gemeinsam mit VIPACH Form. Die Übertragung der rechtlichen Trägerschaft und Datenverarbeitung ist noch zu bestätigen.'}[code],
            'areaServed': {'@type': 'Country', 'name': 'Austria'},
        }
        page['mentions'] = {'@id': project['@id']}
        graph.append(project)
    if founder:
        record = founder_records[founder]
        main_id = origin + founder_routes[founder]['hu'] + '#person'
        person = {'@type':'Person', '@id':main_id, 'name':record['name'],
                  'url':canonical, 'image':origin + 'assets/' + founder + '.webp',
                  'description':description}
        page.update({'@type':'ProfilePage','mainEntity':{'@id':main_id},
                     'citation':[source[1] for source in record['sources'].values()]})
        graph.append(person)
    data = json.dumps({'@context': 'https://schema.org', '@graph': graph},
                      ensure_ascii=False).replace('<', '\\u003c')
    og = origin + 'assets/ukkv-social-kozepen-16x9.jpg'
    others = "".join(f'<meta property="og:locale:alternate" content="{v}">' for k,v in locales.items() if k != code)
    return f'''<meta property="og:type" content="website">
<meta property="og:site_name" content="UKKV Wien">
<meta property="og:title" content="{href(title)}"><meta property="og:description" content="{href(description)}">
<meta property="og:url" content="{href(canonical)}"><meta property="og:locale" content="{locales[code]}">
{others}<meta property="og:image" content="{og}"><meta property="og:image:width" content="1600"><meta property="og:image:height" content="900">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:alt" content="{href(name)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{href(title)}"><meta name="twitter:description" content="{href(description)}"><meta name="twitter:image" content="{og}"><meta name="twitter:image:alt" content="{href(name)}">
<script type="application/ld+json">{data}</script>'''

reading_labels = {
    'hu': ('Részletesen a küldetésünkről', 'Bővebben a szakmai háttérről'),
    'de': ('Mehr über unser Anliegen', 'Mehr zum beruflichen Werdegang'),
    'en': ('More about our mission', 'More on professional background'),
}

def reading_fold(label, content):
    return f'''<details class="reading-fold">
<summary><span>{E(label)}</span><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m6 9 6 6 6-6"/></svg></summary>
<div class="reading-fold-content">{content}</div>
</details>'''

founder_interviews = {
    'anna': {
        'url': 'https://rolunk.at/magazin/sokan-mondjak-hogy-a-magyarok-nem-osszetartoak-szeretnem-bebizonyitani-hogy-ez-nem-igy-van/',
        'source': 'Rólunk.at', 'year': 2025,
        'hu': ('Közös interjú', 'Hogyan fogott össze a Bécsi Magyar Iskola?', 'Hierholcz Anna, Bajka Kinga Csengele és Bánhalmi Norbert a közösségi finanszírozásról és arról, hogyan kapcsolódtak be új emberek az iskola életébe.'),
        'de': ('Gruppeninterview', 'Wie die Wiener Ungarische Schule zusammenhält', 'Anna Hierholcz, Kinga Csengele Bajka und Norbert Bánhalmi erzählen, wie sie gemeinsam Geld für die Schule sammelten und neue Menschen für das Schulleben gewannen.'),
        'en': ('Group interview', 'How the Vienna Hungarian School came together', 'Anna Hierholcz, Kinga Csengele Bajka and Norbert Bánhalmi discuss crowdfunding and how it brought new people into the school community.'),
    },
    'norbert': {
        'url': 'https://zarido.hu/muvesz-az-uzlet-mogott-1-resz/',
        'source': 'Záridő Fotós Magazin', 'year': 2021,
        'hu': ('Életútinterjú', 'Művész az üzlet mögött: New York', 'Bánhalmi Norbert a fotográfusi pályájáról és arról mesél, hogyan változtatta meg a szemléletét New York.'),
        'de': ('Porträtinterview', 'Der Künstler hinter dem Geschäft: New York', 'Norbert Bánhalmi spricht über seinen Weg in die Fotografie und darüber, wie New York seinen künstlerischen Blick geprägt hat.'),
        'en': ('Career interview', 'The artist behind the business: New York', 'Norbert Bánhalmi talks about his path into photography and how New York shaped the way he sees his work.'),
    },
}

def founder_interview(code, person):
    entry = founder_interviews[person]
    kind, title, description = entry[code]
    language = {'hu': 'magyarul', 'de': 'auf Ungarisch', 'en': 'in Hungarian'}[code]
    return f'''<aside class="founder-interview"{topics.mark(f"interview-{person}", "portrait")}>
<div class="founder-interview-meta">{E(kind)} · {E(entry['source'])} · {entry['year']} · {E(language)}</div>
<a class="source" href="{href(entry['url'])}" hreflang="hu">{E(title)}{arrow}</a>
<p>{E(description)}</p>
</aside>'''

def founder_background(code, text):
    return reading_fold(reading_labels[code][1], f'<p>{emphasis(text, code, profile=True)}</p>')


def founder_bio(code, text):
    first = re.split(r'(?<=[.!?])\s+', text.strip(), maxsplit=1)[0]
    if len(first) > 155:
        first = first[:152].rsplit(' ', 1)[0].rstrip(' ,;:') + '…'
    labels = {'hu': 'Teljes életrajz', 'de': 'Vollständige Biografie', 'en': 'Full biography'}
    content = f'<p>{emphasis(text, code, profile=True)}</p>'
    return f'<p class="founder-lead">{emphasis(first, code, profile=True)}</p>{reading_fold(labels[code], content)}'
def expanded_profile(code, prefix):
    p = profiles[code]
    photo_alt = {
        'hu': 'Hierholcz Anna és Bánhalmi Norbert közös portréja egy faburkolatú teremben.',
        'de': 'Hierholcz Anna und Norbert Bánhalmi in einem holzgetäfelten Saal.',
        'en': 'Hierholcz Anna and Norbert Bánhalmi in a wood-panelled hall.',
    }[code]
    intro = ''.join(f'<p>{emphasis(paragraph, code, profile=True)}</p>' for paragraph in p['intro'])
    work_families = {"stage":"stage","compass":"bridge","people":"network","frame":"gallery","spark":"learning"}
    work = ''.join(f'<div class="profile-chapter"{topics.mark(f"home-work-{icon}", work_families[icon])}><h3>{section_label(title, icon)}</h3><p>{emphasis(body, code, profile=True)}</p></div>'
                   for icon,(title,body) in zip(('stage','compass','people','frame','spark'), p['work'], strict=True))
    detail = f'<div class="profile-work">{work}</div>'
    path_families = ("network","learning","crossing","bridge")
    audiences = ''.join(f'<div class="profile-path"{topics.mark(f"home-audience-{i+1}", path_families[i % len(path_families)])}><dt>{E(title)}</dt><dd>{emphasis(body, code, profile=True)}</dd></div>'
                        for i,(title,body) in enumerate(p['audiences']))
    return f'''<div class="profile-overview" aria-labelledby="profile-heading">
<header class="profile-opening"{topics.mark("home-profile-opening", "bridge")}>
<h3 id="profile-heading">{section_label(p['heading'], 'globe')}</h3>
<figure class="profile-bridge-photo">
<img src="{prefix}assets/kulturalis-hid-kozos-portre-480.webp"
 srcset="{prefix}assets/kulturalis-hid-kozos-portre-480.webp 480w, {prefix}assets/kulturalis-hid-kozos-portre-880.webp 880w"
 sizes="(max-width: 640px) calc(100vw - 3.25rem), (max-width: 680px) calc(100vw - 5rem), (max-width: 1272px) 44vw, 35rem"
 width="480" height="360" alt="{E(photo_alt)}" loading="lazy" decoding="async">
</figure>
<div class="profile-copy">{intro}
{reading_fold(reading_labels[code][0], detail)}
</div>
</header>
<div class="profile-participation" id="participation"{topics.mark("home-participation", "network")} aria-labelledby="participation-heading">
<h3 id="participation-heading">{section_label(p['join'], 'people')}</h3>
<dl>{audiences}</dl>
</div>
</div>'''

press_ui={'hu': ('Sajtó', '04 / Sajtóarchívum', 'Sajtómegjelenések', 'Egy előadás, egy fotókiállítás vagy egy iskolai összefogás kívülről másképp látszik. Itt olvasható, hogyan számolt be a sajtó Hierholcz Anna és Bánhalmi Norbert bécsi munkájáról. Külön találhatók azok a cikkek, amelyekben a kép az ő hozzájárulásuk.', 'Képi jóváírás', 'Eredeti cikk', 'A címeket a megjelenés eredeti nyelvén közöljük.'), 'de': ('Presse', '04 / Pressearchiv', 'In den Medien', 'Was bleibt von einer Aufführung, einer Ausstellung oder einer gemeinsamen Aktion an der Schule? Hier finden Sie Medienberichte über die Wiener Arbeit von Anna Hierholcz und Norbert Bánhalmi. Beiträge, zu denen sie Fotos beigesteuert haben, stehen in einer eigenen Sammlung.', 'Bildnachweis', 'Originalbeitrag', 'Die Titel stehen in der Sprache des jeweiligen Originals.'), 'en': ('Press', '04 / Press archive', 'In the press', 'What did a reporter notice at a performance, a photo exhibition or a school fundraiser? This archive brings together coverage of Anna Hierholcz and Norbert Bánhalmi’s work in Vienna. Articles they contributed photographs to are collected separately.', 'Visual credit', 'Original article', 'Headlines are shown in the language in which they were published.')}
references_ui={
 'hu': {'jump':'Fotós referenciák','tag':'05 / Közösségi dokumentáció','title':'Közösségek képekben','intro':'A fotók megőrzik a magyar közösségek eseményeit és megmutatják a munkájukat. Az alábbi cikkekben nem az alapítók a főszereplők: a fotóikkal járultak hozzá a beszámolókhoz.',
 'gallery':'VIPACH × BANHALMI Photography a Flickrön','gallery_note':'A nyilvános fotóarchívumban a bécsi magyar közösségi eseményektől, táncházaktól és iskolai jubileumoktól a koncerteken, kiállításokon és megemlékezéseken át a nemzetközi, diplomáciai, üzleti és sportrendezvényekig többféle album található.',
 'gallery_context':'Az archívum a VIPACH és a BANHALMI Photography munkáit is bemutatja. Az albumok különböző szervezők eseményeit dokumentálják; nem mind UKKV-programok.',
 'examples':('A bécsi Magyar Iskolaegyesület centenáriuma','Bécsi Magyar Táncháztalálkozó','SPONTÁN fotókiállítás','AmCham üzleti reggeli'),
 'more':'A sajtóban közölt fotók'},
 'de': {'jump':'Fotoreferenzen','tag':'05 / Dokumentation für Gemeinschaften','title':'Gemeinschaften in Bildern','intro':'Fotos halten Veranstaltungen fest und machen die Arbeit ungarischer Gemeinschaften sichtbar. Die Beiträge unten zeigen Fotos der Gründungsmitglieder, handeln aber nicht in erster Linie von ihnen.',
 'gallery':'VIPACH × BANHALMI Photography auf Flickr','gallery_note':'Das öffentliche Fotoarchiv reicht von Veranstaltungen der ungarischen Gemeinschaft in Wien, Tanzhäusern und Schuljubiläen über Konzerte, Ausstellungen und Gedenkveranstaltungen bis zu internationalen, diplomatischen, Wirtschafts- und Sportveranstaltungen.',
 'gallery_context':'Das Archiv zeigt auch Arbeiten von VIPACH und BANHALMI Photography. Die Alben dokumentieren Veranstaltungen verschiedener Veranstalter; nicht alle sind Programme des UKKV.',
 'examples':('100 Jahre Ungarischer Schulverein in Wien','Ungarisches Tanzhaustreffen in Wien','Fotoausstellung SPONTÁN','AmCham Business Breakfast'),
 'more':'In Medien veröffentlichte Fotos'},
 'en': {'jump':'Photography references','tag':'05 / Community documentation','title':'Communities in pictures','intro':'Photographs document Hungarian community events and show the work behind them. The articles below feature the founders’ photography without being primarily about the founders.',
 'gallery':'VIPACH × BANHALMI Photography on Flickr','gallery_note':'The public photo archive ranges from Hungarian community events, folk dance gatherings and school anniversaries in Vienna to concerts, exhibitions, commemorations, and international, diplomatic, business and sports events.',
 'gallery_context':'The archive includes work by VIPACH and BANHALMI Photography. The albums document events organised by different groups, not all of them UKKV programmes.',
 'examples':('Vienna Hungarian School Association centenary','Vienna Hungarian Dance House Festival','SPONTÁN photography exhibition','AmCham Business Breakfast'),
 'more':'Photography featured in the media'},
}
flickr_examples=('72177720336845983','72177720336826772','72177720336906215','72177720337275719')
archive_paths={'hu':'sajto/','de':'de-at/presse/','en':'en/press/'}
founder_routes = {
    'anna': {'hu':'alapitok/hierholcz-anna/', 'de':'de-at/gruendung/anna-hierholcz/', 'en':'en/founders/anna-hierholcz/'},
    'norbert': {'hu':'alapitok/banhalmi-norbert/', 'de':'de-at/gruendung/norbert-banhalmi/', 'en':'en/founders/norbert-banhalmi/'},
}
founder_records = json.loads((root / 'founders.json').read_text(encoding='utf-8'))
founder_ui = {
    'hu': ('Részletes adatlap','Vissza az alapítókhoz','Az adatlapon','Források és további olvasnivaló','A másik alapító','Sajtóarchívum','Alapítói portré','Közvetlenül a forrásokhoz','A főoldalra'),
    'de': ('Ausführliches Profil','Zurück zum Gründungsteam','Auf dieser Seite','Quellen und weiterführende Links','Das andere Gründungsprofil','Pressearchiv','Gründungsporträt','Zu den Quellen','Zur Startseite'),
    'en': ('Read the full profile','Back to the founders','On this page','Sources and further reading','The other founder','Press archive','Founder profile','Jump to sources','Back to home'),
}

archive_ui={
 'hu': ('Sajtóarchívum','Megnyitom a sajtóarchívumot','Megnézem a fotós referenciákat','Vissza a főoldalra','cikk és beszámoló','fotós referencia'),
 'de': ('Pressearchiv','Pressearchiv öffnen','Fotoreferenzen ansehen','Zur Startseite','Beiträge und Berichte','Fotoreferenzen'),
 'en': ('Press archive','Open the press archive','Explore photography references','Back to the homepage','articles and reports','photography references'),
}
years={
 'hu': ('Alapítva: 2024', 'Fotóklubként indult: 2024', 'Alapítva: 2023', 'Nyilvános fejlesztés: 2026', 'A program indulása: 2026', 'Tervezett projekt · még nem indult'),
 'de': ('Gegründet 2024', 'Als Fotoklub gestartet: 2024', 'Gegründet 2023', 'Öffentliche Entwicklung seit 2026', 'Programmstart 2026', 'In Planung · noch nicht gestartet'),
 'en': ('Founded in 2024', 'Started as a photo club in 2024', 'Founded in 2023', 'Public development began in 2026', 'Programme launched in 2026', 'Planned · not yet launched'),
}
project_details=json.loads((root/'project-details.json').read_text(encoding='utf-8'))

project_images={
 'hu': ('mamut','vipach-hero','becsi-hu','dor','besmart','awb-hu'),
 'de': ('mamut','vipach-hero','becsi-de','dor','besmart','awb-de'),
 'en': ('mamut','vipach-hero','becsi-hu','dor','besmart','awb-en'),
}
concept_caption={'hu':'AI-látványterv, nem megvalósult helyszín.','de':'KI-Visualisierung, kein bestehender Ausstellungsort.','en':'AI concept rendering, not an actual venue.'}

project_dimensions={
    'mamut':(960,581), 'vipach-hero':(960,536), 'becsi-hu':(960,540),
    'becsi-de':(960,540), 'dor':(960,504), 'besmart':(960,540), 'business':(960,504),
    'awb-hu':(1200,630), 'awb-de':(1200,630), 'awb-en':(1200,630),
}

def project_preview(prefix, key, *, note=''):
    width,height=project_dimensions[key]
    caption=f'<figcaption class="sr-only">{E(note)}</figcaption>' if note else ''
    return f'<figure class="project-media"><img src="{prefix}assets/projects/{E(key)}.webp" width="{width}" height="{height}" alt="" loading="lazy" decoding="async">{caption}</figure>'
def mamut_stage(prefix, code):
    alt = {
        'hu':'Együtt a színpadon. A maMUT társulata jelmezben, felemelt kézzel a színpadon.',
        'de':'Gemeinsam auf der Bühne. Das maMUT-Ensemble in Kostümen, mit erhobenen Händen.',
        'en':'Together on stage. The maMUT ensemble in costume, with their hands raised.',
    }[code]
    return (f'<figure class="project-media project-mamut-stage"><picture>'
            f'<source media="(max-width: 640px)" srcset="{prefix}assets/projects/mamut-stage-mobile.webp" width="720" height="900">'
            f'<img src="{prefix}assets/projects/mamut-stage-wide.webp" width="1200" height="675" alt="{E(alt)}" loading="lazy" decoding="async">'
            '</picture></figure>')


def vipach_film(prefix, code):
    locales = {
        'hu': ('VIPACH bemutatkozó film', 'Videó betöltése (YouTube)', 'Lejátszó bezárása', 'hu'),
        'de': ('VIPACH: der Clubfilm', 'Video laden (YouTube)', 'Player schließen', 'de'),
        'en': ('VIPACH club film', 'Load video (YouTube)', 'Close player', 'en'),
    }
    title,load,close,lang=locales[code]
    embed=f'https://www.youtube-nocookie.com/embed/Yl-cWe3HSBM?playsinline=1&rel=0&hl={lang}'
    return f"""<figure class="vipach-project-film" data-vipach-film data-embed="{href(embed)}" aria-label="{E(title)}">
<div class="vipach-film-frame" data-film-frame>
<img src="{prefix}assets/projects/vipach-hero.webp" width="960" height="536" alt="" loading="lazy" decoding="async" data-film-poster>
<button type="button" class="vipach-film-load" data-film-load hidden>
<svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true" focusable="false"><path d="m7 4 9 6-9 6z" fill="currentColor"/></svg>{E(load)}</button>
</div>
<div class="vipach-film-actions"><button type="button" class="vipach-film-close" data-film-close hidden>{E(close)}</button></div>
<template><iframe title="{E(title)}" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></template>
</figure>"""


vipach_note={
 'hu':'2026 óta VIPACH néven működik.', 'de':'Seit 2026 unter dem Namen VIPACH.', 'en':'Known as VIPACH since 2026.',
}
sources={'rolunk':'Rólunk.at','naplo':'Bécsi Napló','orf':'ORF Magyarok','vfn':'Vienna Family Network'}
people_names={'hu':{'anna':'Hierholcz Anna','norbert':'Bánhalmi Norbert'},'de':{'anna':'Anna Hierholcz','norbert':'Norbert Bánhalmi'},'en':{'anna':'Anna Hierholcz','norbert':'Norbert Bánhalmi'}}
press=json.loads((root/'press.json').read_text(encoding='utf-8'))
press_images=json.loads((root/'press-previews.json').read_text(encoding='utf-8'))
preview_hosts={
 'rolunk': {'rolunk.at','www.rolunk.at'},
 'orf': {'ibs.orf.at','oekastatic.orf.at','assets.orf.at','volksgruppen.orf.at'},
 'naplo': {'static.wixstatic.com','www.becsinaplo.at','www.becsinaplo.eu'},
 'vfn': {'mcusercontent.com','cdn-images.mailchimp.com','gallery.mailchimp.com'},
}
preview_ui={
 'hu': ('A kiadó előképe', 'A legtöbb előkép közvetlenül a kiadók oldalairól töltődik be.'),
 'de': ('Vorschaubild des Mediums', 'Die meisten Vorschaubilder werden direkt von den jeweiligen Medien geladen.'),
 'en': ('Publisher’s preview', 'Most preview images load directly from the respective publishers.'),
}

def press_preview(row, code, prefix):
    if row['source'] == 'vfn' and row['url'] == 'https://mailchi.mp/viennafamilynetwork.com/vfn-november-newsletter-5147620':
        return (
            f'<figure class="press-image press-image-vfn"><img src="{prefix}assets/press/vfn-bring-out-the-woman.webp" '
            f'alt="" width="960" height="540" loading="lazy" decoding="async">'
            f'<figcaption>Vienna Family Network · VIPACH</figcaption></figure>'
        )
    image = press_images.get(row['url'])
    if not image:
        return ''
    parsed=urlsplit(image)
    if parsed.scheme!='https' or parsed.hostname not in preview_hosts[row['source']] or parsed.username or parsed.password:
        raise ValueError(f"Untrusted press preview for {row['url']}")
    return (
        f'<figure class="press-image"><img src="{href(image)}" alt="" width="720" height="405" '
        f'loading="lazy" decoding="async" referrerpolicy="no-referrer">'
        f'<figcaption>{E(preview_ui[code][0])} · {E(sources[row["source"]])}</figcaption></figure>'
    )


def press_cards(code, prefix, *, visual_only=False):
    out=[]
    for row in sorted((p for p in press if bool(p.get('credit')) == visual_only), key=lambda x:(x['date'],x['title']), reverse=True):
        date=row['date']
        pretty=row.get('label',{}).get(code)
        if not pretty:
            y,m,*days=date.split('-')
            pretty = (f'{y}. {m}. {days[0]}.' if code=='hu' else f'{days[0]}.{m}.{y}' if code=='de' else f'{int(days[0])} '+('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m)-1])+f' {y}') if days else date
        names=' · '.join(people_names[code][x] for x in row['people'])
        label=f" · {E(press_ui[code][4])}" if row.get('credit') else ''
        title_lang=E(row.get('lang','hu'))
        source=E(sources[row['source']])
        url=href(row['url'])
        key = ('documentation-' if visual_only else 'press-') + topics.fingerprint(row['url'],row['date'],row['title'])
        family = 'gallery' if visual_only else 'editorial'
        out.append(f'<li{topics.mark(key,family)}><article>{press_preview(row, code, prefix)}<p class="press-meta"><time datetime="{E(date)}">{E(pretty)}</time><span>{source}{label}</span></p><h3 lang="{title_lang}">{E(row["title"])}</h3><p class="press-names">{E(names)}</p><p class="press-summary">{E(row.get(code) or row["hu"])}</p><a class="source" href="{url}" aria-label="{E(press_ui[code][5]+": "+row["title"])}">{E(press_ui[code][5])}{arrow}</a></article></li>')
    return ''.join(out)

# Original, deliberately quiet line motifs. Decorative SVGs do not duplicate labels.
motifs={
 'compass':'<circle cx="12" cy="12" r="8.5"/><path d="m15.7 8.3-2.1 5.3-5.3 2.1 2.1-5.3 5.3-2.1Z"/>',
 'spark':'<path d="M12 2.8c.65 5.55 3.65 8.55 9.2 9.2-5.55.65-8.55 3.65-9.2 9.2-.65-5.55-3.65-8.55-9.2-9.2 5.55-.65 8.55-3.65 9.2-9.2Z"/>',
 'frame':'<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="m4 16 5.3-5.1 3.3 3.5 2.8-2.5 4.7 4.6"/><circle cx="15.3" cy="9" r="1"/>',
 'quote':'<path d="M4.6 12.2c0-3.6 2-6 5-7.3M4.6 12.2H10v5.3H4.6zM14 12.2c0-3.6 2-6 5-7.3M14 12.2h5.4v5.3H14z"/>',
 'mail':'<rect x="3.5" y="6" width="17" height="12" rx="1.5"/><path d="m4.5 7.5 7.5 5.3 7.5-5.3"/>',
 'stage':'<path d="M4 19h16M6 17V6h12v11M6 6c1 4.5 3.2 7 6 8 2.8-1 5-3.5 6-8"/>',
 'camera':'<path d="M3.5 8h4l1.5-2h6l1.5 2h4v11h-17z"/><circle cx="12" cy="13.5" r="3.2"/>',
 'paper':'<path d="M5 4h11l3 3v13H5zM15.5 4.5V8H19M8 11h8m-8 3h8m-8 3h5"/>',
 'globe':'<circle cx="12" cy="12" r="8.5"/><ellipse cx="12" cy="12" rx="3.8" ry="8.5"/><path d="M4 12h16"/>',
 'terminal':'<rect x="3.5" y="5" width="17" height="14" rx="2"/><path d="m7 9 2.5 3L7 15m5 0h4"/>',
}

def motif(name, css='line-motif'):
    return f'<svg class="{css}" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{motifs[name]}</svg>'

def project_email(address, project, code):
    label = {
        'hu': f'{address} – e-mail a következő projekthez: {project}',
        'de': f'{address} – E-Mail an {project}',
        'en': f'{address} – email {project}',
    }[code]
    return (f'<a class="project-email" href="mailto:{href(address)}" aria-label="{href(label)}">'
            f'{motif("mail", "project-email-icon")}<span>{E(address)}</span></a>')


important={
 'hu': ('őshonos magyar közösségét','magyar diaszpórát','bécsi alkotók','alkotni, tanulni és találkozni','nem kell magyarul beszélni','település szerint','közös alkotás része','közösségi feladatokhoz','új közönséghez','kortárs fotográfiai','művészeti nevelés','digitális közösségi','Flickr'),
 'de': ('autochthone ungarische Volksgruppe','ungarische Diaspora','Wiener Kunstschaffende','gestalten, lernen und einander begegnen','keine Voraussetzung','nach Ort','gemeinsamen Theaterspiel','konkreten Aufgaben','ein neues Publikum','zeitgenössische Fotoausstellungen','Kunstvermittlung','digitale Gemeinschaftsprojekte','Flickr'),
 'en': ('historic Hungarian minority','Hungarian diaspora','artists in Vienna','make art, learn and meet','do not have to speak Hungarian','search by location','part of making theatre','practical tasks','new audiences','contemporary photography','arts education','digital community work','Flickr'),
}
profile_terms={'hu': ('magyarul játszhat színházat', 'ausztriai őshonos magyar közösség', 'burgenlandi magyarok', 'a részvételhez nem feltétel', 'ének, a tánc, a színház, a fotográfia és a grafika', 'nyilvános, forrásalapú DÖR-térképen', 'önálló kulturális célokat', 'tervezett kiállítássorozat és digitális galéria', 'Előre tisztázzuk, ki felel a programért', 'célcsoportot, felelőst és költségvetést', 'célhoz kötött támogatás', 'egyszeri önkéntes feladatot', 'musicaléneklést', 'maMUT-ot', 'a VIPACH alapítójaként', 'kortárs fotográfiai kiállításoknak', '1999 óta foglalkozik fotográfiával', 'pénzügyi nyilvántartás és a beszámolás', 'önálló projektek és a következő lépések', 'fotóval járultak hozzá'), 'de': ('auf Ungarisch Theater spielen', 'autochthone ungarische Volksgruppe', 'burgenländischen Ungarinnen und Ungarn', 'keine Voraussetzung für die Teilnahme', 'Gesang, Tanz, Theater, Fotografie und Grafik', 'öffentliche, quellenbasierte Diaspora-Karte DÖR', 'eigenständigen Kulturzweck', 'Wiener Ausstellungsreihe und digitale Galerie geplant', 'Zuständigkeit, Sprache, Kosten, Teilnahmebedingungen und Bildrechte', 'Zielgruppe, Zuständigkeit und Budget', 'zweckgebundene Unterstützung', 'klar umrissene freiwillige Aufgabe', 'Musicalgesang und Rollengestaltung', 'maMUT', 'arbeitet seit 1999 mit Fotografie', 'Fotoausstellungen', 'Finanzaufzeichnungen', 'eigenständigen Projekte', 'Fotos beigesteuert'), 'en': ('do theatre in Hungarian', 'Austria’s historic Hungarian minority', 'Hungarian communities in Burgenland', 'not a condition of participation', 'Singing, dance, theatre, photography and graphic design', 'public, source-based map', 'its own cultural aims', 'proposed exhibition series and digital gallery', 'who is responsible', 'purpose, audience, lead and budget', 'support earmarked for a specific purpose', 'one-off volunteer task', 'musical theatre singing and role development', 'founded maMUT', 'has worked in photography since 1999', 'contemporary photography exhibitions', 'financial records and reporting', 'projects and what comes next', 'their photography')}
mission_quote={
 'hu': ('A részvételhez nem kell magyarul beszélni.', 'Az UKKV küldetése', 'Magyar gyökerekből indulunk. A közös munka nyitott mindenkinek.'),
 'de': ('Ungarischkenntnisse sind keine Voraussetzung für die Teilnahme.', 'Unser Anliegen bei UKKV', 'Wir gehen von ungarischen Wurzeln aus. Gemeinsames Gestalten steht allen offen.'),
 'en': ('You do not have to speak Hungarian to take part.', 'The UKKV mission', 'Our roots are Hungarian. Everyone is welcome to take part.'),
}

def section_label(title, icon):
    symbol = motif(icon, 'section-icon') if icon in motifs else f'<svg class="section-icon" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{nav_paths[icon]}</svg>'
    return f'{symbol}<span>{E(title)}</span>'

def emphasis(value, code, *, profile=False):
    if profile:
        phrases = sorted(set(profile_terms[code] + important[code]), key=lambda term:(-len(term), term))
        match = re.compile("|".join(re.escape(term) for term in phrases), re.IGNORECASE)
        parts, end = [], 0
        for hit in list(match.finditer(value))[:2]:
            parts.extend((E(value[end:hit.start()]), f"<strong>{E(hit[0])}</strong>"))
            end = hit.end()
        return "".join(parts) + E(value[end:])
    safe=E(value)
    for phrase in important[code]:
        escaped=E(phrase)
        if escaped in safe:
            return safe.replace(escaped,f'<strong>{escaped}</strong>',1)
    return safe


def footer_brand(prefix, code):
    return (f'<div><img class="brand-lockup" src="{prefix}assets/ukkv-logo.svg?v={logo_version}" '
            f'width="172" height="105" alt="{E(name)}">'
            '<p class="footer-brand-name"><strong>UKKV Wien</strong></p>'
            f'<p class="footer-brand-caption">{E(countries[code]["footer"])}</p></div>')


def video_privacy(code):
    label, copy = {
        'hu':('Külső videók','A YouTube-lejátszó csak külön kérésre töltődik be. Ilyenkor a kapcsolat a YouTube (Google) szolgáltatásához jön létre, amelyre a szolgáltató adatkezelési szabályai vonatkoznak.'),
        'de':('Externe Videos','Der YouTube-Player wird erst auf Wunsch geladen. Dann wird eine Verbindung zum Dienst YouTube (Google) hergestellt; es gelten die Datenschutzbestimmungen des Anbieters.'),
        'en':('External videos','The YouTube player loads only when requested. This connects to YouTube (Google), whose privacy terms apply.'),
    }[code]
    return f'<details class="footer-video-privacy"><summary>{E(label)}</summary><p>{E(copy)}</p></details>'


def office_address(code):
    label={
     'hu':'Székhely és kézbesítési cím',
     'de':'Vereinssitz und Zustellanschrift',
     'en':'Seat and correspondence address',
    }[code]
    floor={'hu':'1. emelet','de':'1. Stock','en':'first floor'}[code]
    email_label = {'hu':'Központi e-mail', 'de':'Zentrale E-Mail', 'en':'General enquiries'}[code]
    mail_icon = '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>'
    return (
        f'<address class="office-address"><strong>{E(label)}</strong><a class="footer-office-map" href="https://share.google/EyPcN0LddCmUdFeU8"><span>Schwedenplatz 2 / Laurenzerberg 5<br>{E(floor)}, Top 8–9, 1010 Wien</span>{arrow}</a></address>'
        f'<a class="footer-office-email" href="mailto:{E(OFFICE)}">{mail_icon}'
        f'<span><small>{E(email_label)}</small><strong>{E(OFFICE)}</strong></span></a>'
    )

quick_links_ui = {
    'hu': ('Hírek / Kapcsolat', 'Velünk történt', 'Friss hírek a LinkedInen', 'Írj nekünk WhatsAppon'),
    'de': ('Aktuelles / Kontakt', 'Aktuelles aus dem Verein', 'Neuigkeiten auf LinkedIn', 'Schreiben Sie uns auf WhatsApp'),
    'en': ('News / Contact', 'What we’ve been up to', 'Latest news on LinkedIn', 'Message us on WhatsApp'),
}

def quick_links(code, prefix, include_form=True):
    label, news, news_note, contact = quick_links_ui[code]
    map_label = {'hu': 'Cím és térkép', 'de': 'Adresse und Karte', 'en': 'Address and map'}[code]
    map_pin = '<svg aria-hidden="true" focusable="false" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M19 10c0 5-7 10-7 10s-7-5-7-10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2.25"/></svg>'
    bubble = '<svg aria-hidden="true" focusable="false" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11.5a7.9 7.9 0 0 1-8 7.8 8.3 8.3 0 0 1-3.2-.6L4 20l1.2-4.1A7.6 7.6 0 0 1 4 11.5a8 8 0 0 1 16 0Z"/><path d="M9 11.5h6"/></svg>'
    chevron = '<svg class="quick-chevron" aria-hidden="true" focusable="false" width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="m4 10 4-4 4 4"/></svg>'
    people = (('Bánhalmi Norbert', '4367761655592'), ('Hierholcz Anna', '4367761950337'))
    links = ''.join(
        f'<li><a href="https://wa.me/{phone}" target="_blank" rel="noopener noreferrer">{bubble}<span>{E(person)}<small>WhatsApp</small></span>{arrow}</a></li>'
        for person, phone in people
    )
    community_title, vipach_group, musical_group = {
        'hu': ('Facebook-közösségek', 'VIPACH fotóközösség', 'Bécsi Magyar Musical Társulat'),
        'de': ('Facebook-Communitys', 'VIPACH-Fotocommunity', 'Ungarisches Musicalensemble Wien'),
        'en': ('Facebook communities', 'VIPACH photography community', 'Vienna Hungarian Musical Company'),
    }[code]
    communities = (
        ('https://www.facebook.com/groups/vipach', vipach_group, 'camera'),
        ('https://www.facebook.com/groups/musicaltarsulat', musical_group, 'stage'),
    )
    community_links = ''.join(
        f'<li><a href="{href(url)}" target="_blank" rel="noopener noreferrer">{motif(icon)}<span>{E(group)}</span>{arrow}</a></li>'
        for url, group, icon in communities
    )
    with_form = contact_active and include_form
    panel_classes = 'quick-panel quick-panel--contact' if with_form else 'quick-panel'
    launch, contact_form = render_popup(code, bubble) if with_form else ('', '')
    if with_form:
        contact_form = contact_form.replace('<div class="quick-contact-body">', f'<div class="quick-contact-body"{topics.mark("quick-form","dialogue")}>', 1)
    assets = contact_assets(prefix) + '\n' if with_form else ''
    return f"""<details class="quick-links">
<summary>{bubble}<span>{E(label)}</span>{chevron}</summary>
<div class="{panel_classes}"{topics.mark("quick-panel", "dialogue")}>
<div class="quick-panel-options">
<a class="quick-news" href="https://www.linkedin.com/company/ukkv/posts" target="_blank" rel="noopener noreferrer">{motif('globe')}<span>{E(news)}<small>{E(news_note)}</small></span>{arrow}</a>
{launch}<p>{E(contact)}</p>
<ul>{links}
<li><a href="https://share.google/TSLPUZDTeayfkx1oy" target="_blank" rel="noopener noreferrer">{map_pin}<span>{E(map_label)}<small>Schwedenplatz 2 / Laurenzerberg 5, 1010 Wien</small></span>{arrow}</a></li>
</ul>
<section class="quick-communities"{topics.mark("quick-community", "network")} aria-labelledby="quick-community-heading">
<h2 id="quick-community-heading">{E(community_title)}</h2>
<ul>{community_links}</ul>
</section>
</div></div>{contact_form}</details>
{assets}<script defer src="{prefix}assets/quick-links.js"></script>
<script defer src="{prefix}assets/motion.js?v={asset_version('motion.js')}"></script>
<script defer src="{prefix}assets/project-film.js?v={asset_version('project-film.js')}"></script>"""

def shared_header(code, routes, *, on_home=False):
    """Render the same navigation on every page, with localized destinations."""
    path = langs[code][0]
    home = '/' + path
    home_label, purpose, arts, events, press = {
        'hu': ('Főoldal', 'Kik vagyunk', 'Művészeti területeink', 'Közelgő eseményeink', 'Sajtómegjelenéseink'),
        'de': ('Startseite', 'Wer wir sind', 'Kunstbereiche', 'Kommende Veranstaltungen', 'Presseberichte'),
        'en': ('Home', 'Who we are', 'Artistic fields', 'Upcoming events', 'Press coverage'),
    }[code]
    items = [
        ('home', home_label), ('purpose', purpose), ('what-we-do', arts),
        ('events', events), ('past-events', past_ui[code][0]),
        ('projects', project_titles[code]), ('people', founder_titles[code]), ('press', press),
    ]
    home_base = '' if on_home else home
    destinations = {key: home_base + '#' + key for key in ('purpose', 'what-we-do', 'events', 'people')}
    destinations.update(home=home, press='/' + archive_paths[code], **{'past-events': '/' + past_paths[code]})
    menu = site_navigation(code, section_navigation(code, items, destinations, project_base=home_base))
    switch = language_switch(code, routes, '/')
    lang_label = {'hu': 'Nyelvek', 'de': 'Sprachen', 'en': 'Languages'}[code]
    return f"""<header class="site-header"><div class="shell head">
<a class="brand" href="{home}"><img src="/assets/ukkv-monogram.svg" width="43" height="43" alt=""><span><strong>UKKV <i>Wien</i></strong><small>Ungarischer Kunst und Kultur Verein</small></span></a>
<nav class="languages" aria-label="{E(lang_label)}">{switch}</nav>
{menu}
</div></header>
<script defer src="/assets/menu.js?v={asset_version('menu.js')}"></script>"""


def make(code):
    path, locale, langname = langs[code]
    d = countries[code]
    refs = references_ui[code]
    ar = archive_ui[code]
    quote,quote_credit,quote_note = mission_quote[code]
    archive = archive_paths[code]
    prefix = '../' if path else './'
    canonical = origin+path
    tags = ''.join(f'<link rel="alternate" hreflang="{loc}" href="{href(origin+p)}">\n' for p,loc,_ in langs.values())
    label = {'hu':'Kihívás','de':'Herausforderung','en':'The challenge'}[code]
    pillars = ''.join(f'<details class="pillar-fold"{topics.mark(f"pillar-{i}", ("bridge", "learning", "network")[i-1])}><summary><span class="pillar-number">{i:02d}</span><span class="pillar-title">{E(title)}</span><span class="pillar-toggle" aria-hidden="true">＋</span></summary><div class="pillar-detail"><p>{emphasis(desc,code)}</p></div></details>' for i,(icon,(title,desc)) in enumerate(zip(('compass','spark','frame'),d['pillars']),1))
    slug={'hu':'hu','de':'de','en':'en'}[code]
    defaults=[(urls[0],code != 'hu'),(urls[1],code != 'hu'),(urls[2],code != 'hu'),(urls[3],False),(None,False),(None,False)]
    projects=[]
    exhibitions_url = vipach_exhibitions_url(code)
    exhibitions_label={'hu':'VIPACH · Kiállítások','de':'VIPACH · Ausstellungen','en':'VIPACH · Exhibitions'}[code]
    business_href={'hu':'https://business.vipach.at/','de':'https://business.vipach.at/de-at/','en':'https://business.vipach.at/en/'}[code]
    business_note={
      'hu':'Az alapítás alatt álló UKKV Wien alapítói csapatának digitális kezdeményezése magyar vállalkozások ausztriai piacra lépéséhez, a VIPACH Form felülettel. A jogi üzemeltetés és adatkezelés átadásának igazolása még hátravan.',
      'de':'Eine digitale Initiative des Gründungsteams von UKKV Wien, einem Verein in Gründung, für den Markteintritt ungarischer Unternehmen in Österreich, gemeinsam mit VIPACH Form. Die Übertragung der rechtlichen Trägerschaft und Datenverarbeitung ist noch zu bestätigen.',
      'en':'A digital initiative of the founding team of UKKV Wien, an association in formation, supporting Hungarian businesses entering Austria, together with VIPACH Form. Transfer of legal operation and data processing remains to be verified.',
    }[code]
    school_href={'hu':'https://tanarok.magyariskola.at/#hierholcz-anna','de':'https://tanarok.magyariskola.at/de/#hierholcz-anna','en':'https://tanarok.magyariskola.at/en/#hierholcz-anna'}[code]
    norbi_school_href=school_href.replace('#hierholcz-anna','#banhalmi-norbert')
    for i, (kind, title, note) in enumerate(d['project_info']):
        selected=config.get('projects',{}).get(str(i),{}).get(slug)
        url, other=selected if selected else defaults[i]
        label=({
          'hu': ['Megnézem a társulatot','VIPACH · Főoldal','Tovább a magazinhoz','Megnyitom a térképet','Projektbemutató a DÖR-ben'],
          'de': ['Zum Ensemble','VIPACH · Startseite','Zum Magazin','Karte auf Ungarisch öffnen','Projektinfo auf Ungarisch'],
          'en': ['Ensemble page in Hungarian','VIPACH · Homepage','Magazine in Hungarian','Open the map in Hungarian','Project note in Hungarian'],
        }[code][i] if url else '')
        link = f'<a class="source" href="{href(url)}">{E(label)}{arrow}</a>' if url else f'<span class="status">{E(d["soon"])}</span>' 
        if i==1:
            link += f'<a class="source" href="{href(exhibitions_url)}" hreflang="{locale}">{E(exhibitions_label)}{arrow}</a>'
        paragraphs = ''.join(f'<p>{emphasis(text,code,profile=True)}</p>' for text in project_details[code][i])
        _, inbox = PROJECT_CONTACTS[i]
        preview=(mamut_stage(prefix,code) if i==0 else '' if i==1 else
                 project_preview(prefix,project_images[code][i],note=concept_caption[code] if i==5 else ''))
        topic = topics.mark(f"project-{i+1}", ("stage", "lens", "editorial", "globe", "learning", "crossing")[i])
        fold_open = (f'<article class="project project-fold project-video-card" id="project-{i+1}"{topic}>{vipach_film(prefix,code)}<details data-project-details>' if i==1
                     else f'<details class="project project-fold" id="project-{i+1}"{topic}>')
        fold_end = '</details></article>' if i==1 else '</details>'
        projects.append(f'<div class="project-card-shell">{fold_open}<summary>{preview}<div class="project-top"><span class="project-no">{motif(("stage","camera","paper","globe","terminal","frame")[i])}{i+1:02d}</span><span class="tag">{E(kind)}</span></div><span class="project-summary-title">{E(title)} <span class="project-year">{E(years[code][i])}</span></span><span class="project-open-label">{E({"hu":"Részletek","de":"Details","en":"Discover"}[code])} <span aria-hidden="true">↗</span></span></summary><div class="project-detail"><p class="project-detail-lead">{emphasis(note,code)}</p>{paragraphs}<div class="project-actions">{link}</div></div>{fold_end}<div class="project-mail-row">{project_email(inbox,title,code)}</div></div>')
    anna_name='Hierholcz Anna' if code=='hu' else 'Anna Hierholcz'
    norbi_name='Bánhalmi Norbert' if code=='hu' else 'Norbert Bánhalmi'
    anna_source=config.get('team',{}).get(slug,'https://www.musicaltarsulat.at/tarsulat')
    norbi_source=config.get('vipach_team',{}).get(slug,'https://www.vipach.at/')
    html=f'''<!doctype html>
<html lang="{locale}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(profiles[code]["title"])}</title>
<meta name="description" content="{href(profiles[code]["description"])}">
<link rel="canonical" href="{href(canonical)}">
{tags}<link rel="alternate" hreflang="x-default" href="{href(origin)}">
{brand_metadata(code, canonical, profiles[code]["title"], profiles[code]["description"])}
<link rel="icon" href="{prefix}assets/ukkv-favicon-48.png" type="image/png" sizes="48x48">
<link rel="icon" href="{prefix}assets/ukkv-favicon.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="{prefix}assets/ukkv-apple-touch-180.png" sizes="180x180">
<meta name="theme-color" content="#5c315e">
<link rel="stylesheet" href="{prefix}assets/site.css?v={style_version}">
<link rel="stylesheet" href="{prefix}assets/cultural-bridge.css?v={bridge_style_version}">
<link rel="stylesheet" href="{prefix}assets/project-contacts.css?v={asset_version('project-contacts.css')}">
<link rel="stylesheet" href="{prefix}assets/past-events.css?v={asset_version("past-events.css")}">
</head><body>
<a class="skip" href="#content">{E(d["skip"])}</a>
{shared_header(code, {k: v[0] for k,v in langs.items()}, on_home=True)}
<main id="content">
<section class="hero"{topics.mark("home-hero", "bridge")}><div class="shell hero-grid">
<div class="hero-copy"><p class="eyebrow">{E(d['tag'])}</p>
<h1>{E(d['title'][0])}<br><span class="hero-horizon">{E(d['title'][1])}</span></h1>
<p class="intro">{emphasis(d['lead'],code,profile=True)}</p>
<a class="hero-button" href="#projects">{E(d['cta'])}<span aria-hidden="true">↓</span></a></div>
<figure class="hero-art">
<svg class="hero-ornament hero-ornament--spark" viewBox="0 0 32 32" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.15" aria-hidden="true" focusable="false"><path stroke-linecap="round" stroke-linejoin="round" d="M5 11V5h6m10 0h6v6m0 10v6h-6m-10 0H5v-6m6-5h10m-5-5v10"/></svg>
<svg class="hero-ornament hero-ornament--orbit" viewBox="0 0 32 32" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.15" aria-hidden="true" focusable="false"><g transform="rotate(-32 16 16)"><ellipse cx="16" cy="16" rx="13" ry="5"/><path d="M10 15a6 6 0 1 1 12 0"/></g><circle cx="23" cy="8" r="1.6" fill="currentColor" stroke="none"/></svg>
<img src="{prefix}assets/ukkv-hero-logo.svg?v={asset_version("ukkv-hero-logo.svg")}" width="1520" height="930" alt="{E(name)}"></figure>
</div></section>
{art_categories(code)}
<section class="section events-section" id="events"{topics.mark("home-events", "calendar")} aria-labelledby="events-heading"><div class="shell">
<div class="section-intro events-intro"><p class="eyebrow">{E({'hu':'ESEMÉNYEK','de':'VERANSTALTUNGEN','en':'EVENTS'}[code])}</p>
<h2 id="events-heading">{section_label({'hu':'Közelgő eseményeink','de':'Kommende Veranstaltungen','en':'Upcoming events'}[code], 'spark')}</h2></div>
<div class="events-calendar">{upcoming_event(code,prefix)}</div>
<a class="source past-archive-entry" href="{prefix}{past_paths[code]}">{nav_icon("past-events")}{E(past_ui[code][0])}</a></div></section>
<section class="section" id="purpose"{topics.mark("home-purpose", "bridge")}><div class="shell"><div class="section-intro"><p class="eyebrow">{E(d['about_tag'])}</p>
<div class="split"><h2>{section_label(d['about_title'], 'compass')}</h2><p>{emphasis(d['about'], code, profile=True)}</p></div></div>
{expanded_profile(code,prefix)}
<div class="pillars">{pillars}</div>
<figure class="mission-quote"{topics.mark("home-mission-quote", "bridge")}>{motif('quote','quote-mark')}<div><blockquote><p>{E(quote)}</p></blockquote><figcaption>{E(quote_credit)}</figcaption></div><p class="quote-note">{E(quote_note)}</p></figure>
</div></section>
<section class="section section-projects" id="projects"{topics.mark("home-projects", "network")}><div class="shell"><div class="section-intro"><p class="eyebrow">{E(d['projects_tag'])}</p>
<div class="split"><h2>{section_label(d['projects_title'], 'frame')}</h2><p>{emphasis(d['projects_intro'], code, profile=True)}</p></div></div>
<div class="projects">{''.join(projects)}</div>
<aside class="business"{topics.mark("home-business", "crossing")}>{project_preview(prefix,"business")}<div><a class="source" href="{href(business_href)}">VIPACH for Business{arrow}</a><p>{E(business_note)}</p>{project_email("business@ukkv.at","VIPACH for Business",code)}</div></aside>
</div></section>
<section class="section" id="people"{topics.mark("home-people", "portrait")}><div class="shell"><div class="section-intro"><p class="eyebrow">{E(d['team_tag'])}</p>
<div class="split"><h2>{section_label(d['team_title'], 'people')}</h2><p>{emphasis(d['team_text'], code, profile=True)}</p></div></div>
<div class="people">
{founder_card(code, 'anna', prefix)}
{founder_card(code, 'norbert', prefix)}
</div></div></section>

<section class="section press-section" id="press"{topics.mark("home-press", "editorial")} aria-labelledby="press-heading"><div class="shell">
<div class="section-intro"><p class="eyebrow">{E({'hu': '04 / Sajtómegjelenéseink', 'de': '04 / Presseberichte', 'en': '04 / Press coverage'}[code])}</p>
<div class="split"><h2 id="press-heading">{section_label({'hu':'Sajtómegjelenéseink','de':'Presseberichte','en':'Press coverage'}[code], 'paper')}</h2><p>{emphasis(press_ui[code][3], code, profile=True)}</p></div></div>
<div class="archive-teasers">
<article{topics.mark("home-press-teaser", "editorial")}><h3>{motif("paper")}{E(press_ui[code][2])}</h3><p>{sum(not x.get('credit') for x in press)} {E(ar[4])}</p><a class="source" href="{prefix}{archive}">{E(ar[1])}</a></article>
<article id="documentation"{topics.mark("home-documentation-teaser", "archive")}><h3>{motif("camera")}{E(refs['title'])}</h3><p>{sum(bool(x.get('credit')) for x in press)} {E(ar[5])}</p><a class="source" href="{prefix}{archive}#documentation">{E(ar[2])}</a></article>
</div></div></section>
</main>
<footer><div class="shell foot">{footer_brand(prefix,code)}<div><p>{E(d['legal'])}</p><p>{E(d['privacy'])}</p>{video_privacy(code)}{office_address(code)}{privacy_link(code)}</div></div></footer>
{quick_links(code, prefix)}
</body></html>'''
    target = root / path / 'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    write_page(target, html+'\n')


def make_archive(code):
    path, locale, _ = langs[code]
    archive = archive_paths[code]
    prefix = '../' * len(Path(archive).parts)
    canonical = origin+archive
    d= countries[code]
    pr,refs,ar=press_ui[code],references_ui[code],archive_ui[code]
    gallery_tag, album_list, gallery_cta = {
        'hu': ('Fotóarchívum', 'Válogatás az albumokból', 'Összes album a Flickrön'),
        'de': ('Fotoarchiv', 'Ausgewählte Alben', 'Alle Alben auf Flickr'),
        'en': ('Photo archive', 'Selected albums', 'All albums on Flickr'),
    }[code]
    example_links=''.join(
        f'<li><a class="source" href="https://www.flickr.com/photos/vipach/albums/{album}/"><span class="album-index" aria-hidden="true">{i:02}</span><span>{E(label)}</span>{arrow}</a></li>'
        for i,(album,label) in enumerate(zip(flickr_examples,refs['examples']),1)
    )
    alternates = ''.join(f'<link rel="alternate" hreflang="{other}" href="{href(origin+archive_paths[k])}">\n' for k,(_, other, _) in langs.items())
    html=f'''<!doctype html>
<html lang="{locale}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(ar[0])} | {E(name)}</title>
<meta name="description" content="{href(pr[3])}">
<link rel="canonical" href="{href(canonical)}">
{alternates}<link rel="alternate" hreflang="x-default" href="{href(origin+archive_paths["hu"])}">
{brand_metadata(code, canonical, ar[0] + " | UKKV Wien", pr[3], archive=True)}
<link rel="icon" href="{prefix}assets/ukkv-favicon-48.png" type="image/png" sizes="48x48">
<link rel="icon" href="{prefix}assets/ukkv-favicon.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="{prefix}assets/ukkv-apple-touch-180.png" sizes="180x180">
<meta name="theme-color" content="#5c315e">
<link rel="stylesheet" href="{prefix}assets/site.css?v={style_version}">
</head><body>
<a class="skip" href="#content">{E(d["skip"])}</a>
{shared_header(code, archive_paths)}
<main id="content">
<section class="section press-section archive-page" id="articles"{topics.mark("archive-articles", "editorial")} aria-labelledby="archive-heading"><div class="shell">
<a class="source archive-back" href="{prefix}{path}#press"><span aria-hidden="true">←</span> {E(ar[3])}</a>
<div class="section-intro"><div class="split"><h1 id="archive-heading">{E(ar[0])}</h1><p>{E(pr[3])}</p></div></div>
<p class="press-note">{E(pr[6])} {E(preview_ui[code][1])}</p>
<a class="source press-jump" href="#documentation">{E(refs['jump'])}<span aria-hidden="true">↓</span></a>
<ol class="press-list">{press_cards(code, prefix)}</ol>
</div></section>
<section class="section documentation" id="documentation"{topics.mark("archive-documentation", "archive")} aria-labelledby="documentation-heading"><div class="shell">
<div class="section-intro"><p class="eyebrow">{E(refs['tag'])}</p>
<div class="split"><h2 id="documentation-heading">{section_label(refs['title'], 'camera')}</h2><p>{emphasis(refs['intro'], code, profile=True)}</p></div></div>
<aside class="gallery-reference"{topics.mark("archive-gallery-reference", "gallery")} aria-labelledby="gallery-title">
<div class="gallery-intro">
<p class="eyebrow">{motif('camera')}{E(gallery_tag)}</p>
<h3 id="gallery-title">VIPACH × BANHALMI Photography</h3>
<p>{emphasis(refs['gallery_note'],code)}</p><p>{E(refs['gallery_context'])}</p>
<a class="source gallery-all" href="https://www.flickr.com/photos/vipach/albums">{E(gallery_cta)}{arrow}</a>
</div>
<div class="gallery-album-list"><h4>{E(album_list)}</h4><ul class="gallery-examples">{example_links}</ul></div>
</aside>
<h3 class="documentation-list-title">{E(refs['more'])}</h3>
<ol class="press-list">{press_cards(code, prefix, visual_only=True)}</ol>
</div></section>
</main>
<footer><div class="shell foot">{footer_brand(prefix,code)}<div><p>{E(d['privacy'])} {E(preview_ui[code][1])}</p>{office_address(code)}{privacy_link(code)}</div></div></footer>
{quick_links(code, prefix)}
<script defer src="{prefix}assets/press-previews.js"></script>
</body></html>'''
    target=root/archive/'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    write_page(target, html+'\n')

def founder_name(code, key):
    return founder_records[key]['name_hu' if code == 'hu' else 'name']


def founder_card(code, key, prefix):
    record = founder_records[key]
    local = record[code]
    anchor = record['anchor']
    details_label = founder_ui[code][0]
    return (f'<article id="{anchor}"{topics.mark(f"person-{key}", "portrait")} aria-labelledby="{anchor}-heading"><div class="founder-profile">'
            f'<img class="portrait" src="{prefix}assets/{key}.webp" width="432" height="434" alt="" loading="lazy" decoding="async">'
            f'<h3 id="{anchor}-heading">{E(founder_name(code,key))}</h3><p class="tag">{E(local["role"])}</p></div>'
            f'<p class="founder-lead">{emphasis(local["intro"], code, profile=True)}</p>'
            f'<p class="founder-card-note">{emphasis(local["contribution"], code, profile=True)}</p>'
            f'<div class="references"><a class="source" href="{prefix}{founder_routes[key][code]}">{E(details_label)}{arrow}</a></div></article>')


# Published work lines: Anna (maMUT team/contact pages) and Norbert (VIPACH imprint).
founder_contacts = {
    'anna': ('anna@ukkv.at', '+4367661950337', '+43 676 619 50337'),
    'norbert': ('norbert@ukkv.at', '+4367761655592', '+43 677 616 55592'),
}
founder_contact_ui = {
    'hu': ('Kapcsolat', 'E-mail', 'Telefon'),
    'de': ('Kontakt', 'E-Mail', 'Telefon'),
    'en': ('Contact', 'Email', 'Phone'),
}


def founder_contact(code, key):
    email, tel, number = founder_contacts[key]
    title, email_label, tel_label = founder_contact_ui[code]
    return (f'<section class="founder-profile-contact"{topics.mark(f"profile-{key}-contact", "dialogue")} aria-labelledby="founder-contact-heading">'
            f'<h2 id="founder-contact-heading" class="eyebrow">{E(title)}</h2>'
            '<div class="founder-related founder-contact-links">'
            f'<a class="source" href="mailto:{href(email)}"><span>{E(email_label)}:</span> {E(email)}</a>'
            f'<a class="source" href="tel:{href(tel)}"><span>{E(tel_label)}:</span> {E(number)}</a>'
            '</div></section>')


def make_founder(code, key):
    route = founder_routes[key][code]
    path, locale, _ = langs[code]
    prefix = '../' * route.count('/')
    canonical = origin+route
    record = founder_records[key]
    local = record[code]
    ui = founder_ui[code]
    d = countries[code]
    other = 'norbert' if key == 'anna' else 'anna'
    full_name = founder_name(code,key)
    title = f'{full_name} | {ui[6]} | UKKV Wien'
    summary = local['intro']
    alternates = ''.join(f'<link rel="alternate" hreflang="{lang}" href="{href(origin+founder_routes[key][k])}">\n' for k,(_,lang,_) in langs.items())
    numbers = {skey: i for i,skey in enumerate(record['sources'],1)}
    toc = ''.join(f'<li><a href="#{cid}">{E(heading)}</a></li>' for cid,heading,_,_ in local['chapters'])
    def chapter(row):
        cid,heading,paras,refs = row
        body = ''.join(f'<p>{emphasis(paragraph,code,profile=True)}</p>' for paragraph in paras)
        source_label = {'hu':'Forrás','de':'Quelle','en':'Source'}[code]
        sources = ''.join(f'<a href="#source-{n}" aria-label="[{n}] {source_label}: {E(record["sources"][r][0])}">[{n}]</a>' for r in refs for n in [numbers[r]])
        theme = {"szinpad":"stage","mamut":"stage","rendezes":"stage","foto":"lens",
                 "kiallitas":"gallery","kozosseg":"network","digitalis":"network","ukkv":"bridge",
                 "becs":"bridge","emlekezet":"archive"}.get(cid,"portrait")
        return f'<section class="founder-chapter" id="{cid}"{topics.mark(f"profile-{key}-{cid}",theme)} aria-labelledby="{cid}-title"><h2 id="{cid}-title">{E(heading)}</h2>{body}<p class="founder-chapter-sources">{sources}</p></section>'
    chapters = ''.join(map(chapter,local['chapters']))
    sources = ''.join(f'<li id="source-{numbers[r]}"><a class="source" href="{href(link)}">{E(short)}{arrow}</a><p>{E(local["source_notes"][r])}</p></li>' for r,(short,link) in record['sources'].items())
    html=f"""<!doctype html>
<html lang="{locale}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{href(summary)}">
<link rel="canonical" href="{href(canonical)}">
{alternates}<link rel="alternate" hreflang="x-default" href="{href(origin+founder_routes[key]['hu'])}">
{brand_metadata(code,canonical,title,summary,founder=key)}
<link rel="icon" href="{prefix}assets/ukkv-favicon-48.png" type="image/png" sizes="48x48">
<link rel="icon" href="{prefix}assets/ukkv-favicon.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="{prefix}assets/ukkv-apple-touch-180.png" sizes="180x180">
<meta name="theme-color" content="#5c315e"><link rel="stylesheet" href="{prefix}assets/site.css?v={style_version}">
<link rel="stylesheet" href="{prefix}assets/founder-contact.css?v={asset_version('founder-contact.css')}">
</head><body>
<a class="skip" href="#content">{E(d['skip'])}</a>
{shared_header(code, founder_routes[key])}
<main id="content" class="founder-page">
<header class="shell founder-page-hero"{topics.mark(f"profile-{key}-hero", "portrait")}>
<div class="founder-page-copy">
<a class="source founder-back" href="{prefix}{path}#people"><span aria-hidden="true">←</span> {E(ui[1])}</a>
<p class="eyebrow">{E(local['role'])}</p><h1>{E(full_name)}</h1>
<p class="founder-subheading">{E(local['subtitle'])}</p>
<p class="founder-dek">{emphasis(summary,code,profile=True)}</p>
{founder_contact(code,key)}
</div><figure class="founder-page-portrait"><img src="{prefix}assets/{key}.webp" width="432" height="434" alt="{E(full_name)}" fetchpriority="high" decoding="async"></figure>
</header>
<div class="shell founder-page-body">
<nav class="founder-toc"{topics.mark(f"profile-{key}-toc", "archive")} aria-label="{E(ui[2])}"><h2>{E(ui[2])}</h2><ol>{toc}</ol><a class="source" href="#sources">{E(ui[7])} <span aria-hidden="true">↓</span></a></nav>
<div class="founder-narrative">{chapters}
<section class="founder-source-list"{topics.mark(f"profile-{key}-sources", "archive")} id="sources" aria-labelledby="sources-heading"><h2 id="sources-heading">{E(ui[3])}</h2><ol>{sources}</ol></section>
<nav class="founder-related"{topics.mark(f"profile-{key}-related", "dialogue")} aria-label="{E(ui[4])}"><a class="source" href="{prefix}{founder_routes[other][code]}">{E(ui[4])}: {E(founder_name(code,other))}{arrow}</a><a class="source" href="{prefix}{archive_paths[code]}">{E(ui[5])}{arrow}</a></nav>
</div></div></main>
<footer><div class="shell foot">{footer_brand(prefix,code)}<div><p>{E(d['legal'])}</p><p>{E(d['privacy'])}</p>{office_address(code)}{privacy_link(code)}</div></div></footer>
{quick_links(code,prefix)}
</body></html>"""
    target = root / route / 'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    write_page(target, html+'\n')


past_paths = {'hu':'multbeli-esemenyek/', 'de':'de-at/vergangene-veranstaltungen/', 'en':'en/past-events/'}
past_ui = {
    'hu': ('Múltbéli események', 'Színpadon, kiállítóteremben és a városban: válogatás Hierholcz Anna és Bánhalmi Norbert korábbi programjaiból.', 'Az archívum az alapítók és szakmai közösségeik munkáját mutatja be. A megjelölt programok nem feltétlenül az UKKV saját rendezvényei.', 'Eredeti eseményoldal', 'Évek', 'További eseményarchívumok', 'Bécs', 'Főoldal'),
    'de': ('Vergangene Veranstaltungen', 'Auf der Bühne, im Ausstellungsraum und in der Stadt: ausgewählte frühere Veranstaltungen mit Anna Hierholcz und Norbert Bánhalmi.', 'Das Archiv zeigt die Arbeit des Gründungsteams und seiner Projektgemeinschaften. Die genannten Veranstaltungen wurden nicht notwendigerweise vom UKKV organisiert.', 'Zur ursprünglichen Veranstaltungsseite', 'Jahre', 'Weitere Veranstaltungsarchive', 'Wien', 'Startseite'),
    'en': ('Past events', 'On stage, in galleries and around the city: selected past events involving Anna Hierholcz and Norbert Bánhalmi.', 'This archive records work by the founders and their project communities. The events listed here were not necessarily organised by UKKV.', 'Original event page', 'Years', 'More event archives', 'Vienna', 'Home'),
}
past_months = {
    'hu': 'január február március április május június július augusztus szeptember október november december'.split(),
    'de': 'Jänner Februar März April Mai Juni Juli August September Oktober November Dezember'.split(),
    'en': 'January February March April May June July August September October November December'.split(),
}


def past_date(code, iso):
    year, month, *day = iso.split('-')
    month = past_months[code][int(month)-1]
    if not day:
        return f'{year}. {month}' if code == 'hu' else f'{month} {year}'
    if code == 'hu':
        return f'{year}. {month} {int(day[0])}.'
    separator = '. ' if code == 'de' else ' '
    return f'{int(day[0])}{separator}{month} {year}'


def make_past_events(code):
    path, locale, _ = langs[code]
    route = past_paths[code]
    prefix = '../' * route.count('/')
    canonical = origin+route
    title,description,note,cta,years_label,sources_label,city,home = past_ui[code]
    d = countries[code]
    lang_index = {'hu':0, 'de':1, 'en':2}[code]
    alternates = ''.join(f'<link rel="alternate" hreflang="{other}" href="{href(origin+past_paths[k])}">\n' for k,(_,other,_) in langs.items())
    years = {}
    cover_labels = {'hu': 'Eredeti borító', 'de': 'Originales Titelbild', 'en': 'Original cover'}
    illustration_labels = {'hu': 'UKKV-illusztráció · nem korabeli borító', 'de': 'UKKV-Illustration · kein historisches Titelbild', 'en': 'UKKV illustration · not the original cover'}
    report_labels = {'hu': 'Beszámoló', 'de': 'Zum Bericht', 'en': 'Read the report'}
    rows = [*EVENTS, *event_archive['extra']]
    for slug,start,end,person,icon,programme,venue,url,*local in sorted(rows,key=lambda row: row[1],reverse=True):
        event,role,summary = local[lang_index]
        localized = event_archive['sources'].get(slug, {})
        source_url = localized.get(code, localized.get('hu', url))
        source_language = code if code in localized else 'hu'
        if source_language == 'de' and source_url.startswith('https://exhibition.vipach.at/'):
            source_language = 'de-AT'
        language_hint = (' ' + {'de': '(auf Ungarisch)', 'en': '(in Hungarian)'}[code]
                         if source_language == 'hu' and code != 'hu' else '')
        date = f'<time datetime="{start}">{E(past_date(code,start))}</time>'
        if end:
            date += f' <span aria-hidden="true">–</span> <time datetime="{end}">{E(past_date(code,end))}</time>'
        place = 'Online' if venue == 'online' else venue if slug == 'fotozz-haver-budapest' else f'{venue} · {city}'
        details = event_archive['details'][slug][lang_index]
        cover = ''
        if slug in event_archive['covers']:
            img, credit_to, *kind = event_archive['covers'][slug]
            illustrated = kind == ['illustration']
            shown = prefix+img if illustrated else (
                f'{img}/v1/fit/w_960,h_720,al_c,q_85/{img.rsplit("/",1)[-1]}'
                if img.startswith('https://static.wixstatic.com/media/') else img
            )
            caption = illustration_labels[code] if illustrated else f'{cover_labels[code]}: {credit_to}'
            image_label = report_labels[code] if illustrated else cover_labels[code]
            alt = '' if illustrated else f'{cover_labels[code]}: {event}'
            dimensions = ' width="960" height="600"' if illustrated else ''
            cover = (f'<figure class="past-cover"><a href="{href(source_url)}" hreflang="{source_language}" aria-label="{href(image_label + ": " + event + language_hint)}">'
                     f'<img src="{href(shown)}" alt="{href(alt)}"{dimensions} loading="lazy" decoding="async" referrerpolicy="no-referrer"></a>'
                     f'<figcaption>{E(caption)}</figcaption></figure>')
        source_cta = (report_labels[code] if slug in {'musical-mesek-kincses-sziget','fotozz-haver-budapest'} else cta) + language_hint
        founder = founder_name(code,person)
        credit = f'<a href="{prefix}{founder_routes[person][code]}">{E(founder)}</a> · {E(role)}'
        theme = {"boszorkanycica":"stage","olumposzi-eposz":"stage","musical-mesek-kincses-sziget":"stage",
                 "prater-fotoklub":"lens","fotozz-haver-budapest":"lens","spontan":"gallery","eletem-kepe":"gallery",
                 "as-i-like-it-austria":"gallery","varosi-cimlapsztori":"editorial","be-smart-kids-club":"learning",
                 "elemek-tanca":"movement"}.get(slug,"calendar")
        years.setdefault(start[:4],[]).append(f'''
<li{topics.mark(f"event-{slug}",theme)}><article class="past-card" id="{slug}" aria-labelledby="{slug}-title">
{cover}<p class="eyebrow">{motif(icon)}{E(programme)}</p>
<p class="past-date">{date} · {E(place)}</p>
<h3 id="{slug}-title">{E(event)}</h3><p>{E(summary)}</p><p>{E(details)}</p>
<p class="past-credit">{credit}</p>
<a class="source" href="{href(source_url)}" hreflang="{source_language}" aria-label="{href(source_cta + ': ' + event)}">{E(source_cta)}{arrow}</a>
</article></li>''')
    jumps = ''.join(f'<a href="#year-{year}">{year}</a>' for year in years)
    sections = ''.join(f'<section class="past-year" id="year-{year}"{topics.mark(f"event-year-{year}", "calendar")} aria-labelledby="heading-{year}"><h2 id="heading-{year}">{year}</h2><ol class="press-list past-grid">{"".join(cards)}</ol></section>' for year,cards in years.items())
    html = f'''<!doctype html>
<html lang="{locale}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)} | UKKV Wien</title><meta name="description" content="{href(description)}">
<link rel="canonical" href="{href(canonical)}">
{alternates}<link rel="alternate" hreflang="x-default" href="{href(origin+past_paths["hu"])}">
{brand_metadata(code,canonical,title+" | UKKV Wien",description,archive=True)}
<link rel="icon" href="{prefix}assets/ukkv-favicon.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="{prefix}assets/ukkv-apple-touch-180.png" sizes="180x180">
<meta name="theme-color" content="#5c315e">
<link rel="stylesheet" href="{prefix}assets/site.css?v={style_version}">
<link rel="stylesheet" href="{prefix}assets/past-events.css?v={asset_version("past-events.css")}">
</head><body>
<a class="skip" href="#content">{E(d["skip"])}</a>
{shared_header(code, past_paths)}
<main id="content"><section class="section archive-page past-events" aria-labelledby="past-heading"><div class="shell">
<a class="source archive-back" href="{prefix}{path}#events"><span aria-hidden="true">←</span> {E(upcoming_titles[code])}</a>
<div class="section-intro past-event-intro"{topics.mark("events-archive-intro", "archive")}><p class="eyebrow">UKKV Wien · {E({'hu':'Archívum','de':'Archiv','en':'Archive'}[code])}</p>
<h1 id="past-heading">{section_label(title,'frame')}</h1><p>{E(description)}</p><p class="press-note">{E(note)}</p></div>
<nav class="past-jumps" aria-label="{href(years_label)}">{jumps}</nav>
{sections}
<nav class="past-archive-sources" aria-label="{href(sources_label)}">
<a class="source" href="https://www.magyariskola.at/multbeli-esemenyek">{E({'hu':'Bécsi Magyar Iskola · eseményarchívum','de':'Wiener Ungarische Schule · Veranstaltungsarchiv','en':'Vienna Hungarian School · event archive'}[code])}{arrow}</a>
<a class="source" href="{href(vipach_exhibitions_url(code))}" hreflang="{locale}">VIPACH · {E({'hu':'kiállítások','de':'Ausstellungen','en':'exhibitions'}[code])}{arrow}</a>
</nav></div></section></main>
<footer><div class="shell foot">{footer_brand(prefix,code)}<div><p>{E(d['privacy'])}</p>{office_address(code)}{privacy_link(code)}</div></div></footer>
{quick_links(code,prefix)}
</body></html>'''
    target = root / route / 'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    write_page(target, html+'\n')


trust_labels_contact = {'hu':'Kapcsolat','de':'Kontakt','en':'Contact'}
contact_descriptions = {
  'hu':'Kapcsolat az UKKV Wien bécsi kulturális kezdeményezéssel: projektek, programok, tagság, önkéntesség és együttműködés. E-mail: office@ukkv.at.',
  'de':'Kontakt zu UKKV Wien für Projekte, Veranstaltungen, Mitgliedschaft, Ehrenamt und Zusammenarbeit. E-Mail: office@ukkv.at.',
  'en':'Contact UKKV Wien about projects, events, membership, volunteering, or working together. Email: office@ukkv.at.',
}

def make_trust(code):
    path = trust_routes[code]
    canonical = origin + path
    title = trust_labels[code] + ' | UKKV Wien'
    description = trust_text[code]['summary']
    locale = langs[code][1]
    alternates = ''.join(f'<link rel="alternate" hreflang="{other}" href="{href(origin+trust_routes[k])}">' for k,(_, other, _) in langs.items())
    alternates += f'<link rel="alternate" hreflang="x-default" href="{href(origin+trust_routes["hu"])}">'
    metadata = brand_metadata(code, canonical, title, description, page_type='WebPage')
    content = render_trust(code, motif('globe'), office_address(code), topics.mark)
    target = root/path/'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    write_page(target, f'''<!doctype html>
<html lang="{locale}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{href(description)}">
<link rel="canonical" href="{href(canonical)}">{alternates}
{metadata}
<link rel="stylesheet" href="/assets/site.css?v={style_version}">
<link rel="stylesheet" href="/assets/legal.css?v={asset_version('legal.css')}">
<link rel="icon" href="/assets/ukkv-favicon.svg" type="image/svg+xml">
</head><body><a class="skip" href="#content">{E(countries[code]['skip'])}</a>
{shared_header(code, trust_routes)}<main id="content">{content}</main>
<footer><div class="shell foot">{footer_brand('/',code)}<div>{office_address(code)}{privacy_link(code)}</div></div></footer>
{quick_links(code,'/')}</body></html>
''')

def make_contact(code):
    d=countries[code]
    localized_paths={k:v.lstrip('/') for k,v in contact_routes.items()}
    head=f'''<a class="skip" href="#content">{E(d["skip"])}</a>
{shared_header(code, localized_paths)}'''
    foot=f'''<footer><div class="shell foot">{footer_brand('/',code)}<div><p>{E(d['privacy'])}</p>{office_address(code)}{privacy_link(code)}</div></div>
<div class="shell contact-footer-links">{quick_links(code,'/',include_form=False)}</div></footer>'''
    target=root/localized_paths[code]/'index.html'
    if target.exists() and generated_marker not in target.read_text(encoding="utf-8")[:160]:
        raise ValueError(f"Refusing to overwrite an existing contact page: {target}")
    target.parent.mkdir(parents=True,exist_ok=True)
    canonical = origin + localized_paths[code]
    metadata = brand_metadata(code, canonical, trust_labels_contact[code] + ' | UKKV Wien',
                              contact_descriptions[code], page_type='ContactPage')
    html = render_contact(code,head,foot,style_version,origin,contact_assets('/'),
                          contact_descriptions[code],metadata)
    for cls, key in (("section contact-section", "contact-page"), ("contact-card", "contact-form")):
        html = html.replace(f'class="{cls}"', f'class="{cls}"{topics.mark(key, "dialogue")}', 1)
    write_page(target, html+'\n')


for code in langs:
    make(code)
    make_trust(code)
    if contact_active:
        make_contact(code)
    else:
        stale_contact=root/contact_routes[code].lstrip("/")/"index.html"
        if stale_contact.exists() and generated_marker in stale_contact.read_text(encoding="utf-8")[:160]:
            stale_contact.unlink()
            if not any(stale_contact.parent.iterdir()):
                stale_contact.parent.rmdir()
    make_past_events(code)
    make_archive(code)
    for key in founder_routes:
        make_founder(code,key)

variants_name = "topic-variants.css"
(root / "assets" / variants_name).write_text(topics.render(), encoding="utf-8")
variants_version = asset_version(variants_name)
for target, html in pages:
    stylesheet = f'<link rel="stylesheet" href="/assets/{variants_name}?v={variants_version}">'
    target.write_text(html.replace("</head>", stylesheet+"</head>", 1), encoding="utf-8")

site_paths = (
    {k: p for k, (p, _, _) in langs.items()},
    archive_paths,
    past_paths,
    trust_routes,
    *founder_routes.values(),
    *([{k:v.lstrip('/') for k,v in contact_routes.items()}] if contact_active else []),
)
sitemap_rows = []
for group in site_paths:
    for path in group.values():
        alternates = ''.join(f'<xhtml:link rel="alternate" hreflang="{locale}" href="{href(origin+group[k])}"/>' for k, (_,locale,_) in langs.items())
        alternates += f'<xhtml:link rel="alternate" hreflang="x-default" href="{href(origin+group["hu"])}"/>'
        sitemap_rows.append(f'<url><loc>{href(origin+path)}</loc>{alternates}</url>')
sitemap_header = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
(root / 'sitemap.xml').write_text(sitemap_header + '\n' + '\n'.join(sitemap_rows) + '\n</urlset>\n', encoding='utf-8')
(root / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {origin}sitemap.xml\n', encoding='utf-8')
