from pathlib import Path
from html import escape as E
import json

root = Path(__file__).parent
urls = ('https://www.musicaltarsulat.at/', 'https://www.vipach.at/', 'https://www.becsiszelet.at/', 'https://www.diaszporaterkep.hu/')
config = json.loads((root / 'links.json').read_text()) if (root / 'links.json').exists() else {}
langs = {'hu': ('','hu','Magyar'), 'de': ('de-at/','de-AT','Deutsch'), 'en': ('en/','en','English')}
origin = config.get('base', 'https://ukkv.vipach.at/').rstrip('/')+'/'
name = 'Ungarischer Kunst und Kultur Verein • Wien'
countries = {
'hu': {
 'tag':'Bécs · Ausztria · Alakuló egyesület',
 'title':['Magyar gyökerek.','Közös horizont.'],
 'lead':'A magyar művészetből, kultúrából és közösségi tapasztalatból indulunk. Bécsben olyan teret szeretnénk teremteni, ahol különböző korosztályok, nyelvek és alkotói nézőpontok találkoznak.',
 'description':'Bécsben alakuló kulturális egyesület. Magyar művészet, közösségi tanulás és nemzetközi együttműködés.',
 'nav':['Küldetés','Projektek','Akik építik'],
 'cta':'Ismerje meg a projekteket',
 'about_tag':'01 / Miért jövünk létre?',
 'about_title':'Kultúra, amit együtt élünk meg.',
 'about':'Ausztria őshonos magyar népcsoportja és a magyar diaszpóra más-más közösségi tapasztalatokat hoz. Az UKKV célja, hogy ezek kapcsolódhassanak egymáshoz és Bécs nemzetközi kulturális életéhez. A magyar háttér a kiindulópontunk, nem a részvétel feltétele.',
 'pillars':[
 ('Művészet és tanulás','A zene, tánc, ének, fotográfia, grafika, művészettörténet és a digitális, köztük AI-val támogatott művészet gyerekeknek és felnőtteknek is nyithat új utakat.'),
 ('Közösségek összekötése','A Bécsi Magyar Iskolával és a Központi Szövetséggel való együttműködésben kulturális és oktatási programokat, valamint online kommunikációt és digitális felületeket szeretnénk támogatni.'),
 ('Önálló működés','Az egyesület saját programokat is tervez. A feltételek teljesülése esetén önállóan is pályázhat; a terv nem jelent megítélt támogatást vagy hivatalos közhasznúsági elismerést.')],
 'projects_tag':'02 / A közös munka',
 'projects_title':'Kapcsolódások és kezdeményezések',
 'projects_intro':'A már működő, önálló projektek mellett olyan kezdeményezéseket is bemutatunk, amelyek még alakulnak. A saját oldalukon mindig az adott projekt közzétett információi az irányadók.',
 'project_info':[
 ('Színpad','maMUT · Bécsi Magyar Musical Társulat','Zenés színház, ahol a magyar nyelv és a közös alkotás élő gyakorlattá válik. A próbától az előadásig a történetmesélés, az ének és a színpadi jelenlét kap teret.'),
 ('Fotográfia és kiállítás','VIPACH · Vienna Photo Art & Creative Hub','Kortárs fotográfiai és vizuális művészeti közeg Bécsben. Kiállítások és alkotói találkozások, amelyek párbeszédet indítanak kép, művész és közönség között.'),
 ('Magazin','Bécsi Szelet','Magyar nyelvű bécsi magazin német nyelvű tartalmakkal is. Helyi történeteken, kulturális programokon és közösségi híreken keresztül teszi érthetőbbé a várost. A kiadó a Központi Szövetség.'),
 ('Digitális térkép','DÖR · Diaszpóra Ökoszisztéma Rendszer','A magyar közösségek, programok és tanulási lehetőségek kereshető térképe. A cél, hogy egy család vagy szervezet gyorsan megtalálja a neki fontos hivatalos forrást.'),
 ('Ifjúság','Be Smart Kids Club','Olyan fiataloknak szóló kezdeményezés, amely a digitális készségeket közösségi feladatokkal köti össze. A résztvevők kipróbálhatják, hogyan vihető tovább a diaszpóra egyesületeinek munkája.'),
 ('Kiállítási terv','Art Without Borders Vienna','Tervezett bécsi kiállítássorozat és digitális galéria. Különböző országok Bécsben működő művészeit és kulturális, diplomáciai szereplőit hívná párbeszédre. Az önálló weboldal később készül.')],
 'team_tag':'03 / Felelősség',
 'team_title':'Akik építik',
 'team_text':'Az alakuló egyesületben a tisztségek az alapítási tervezet szerint szerepelnek. Az egyesületi feladatok elkülönülnek az önálló szakmai és kereskedelmi tevékenységektől.',
 'anna_role':'A tervezet szerinti elnök',
 'anna':'Hierholcz Anna 2024-ben alapította a maMUT társulatot, amelynek művészeti vezetője. A bécsi Art Rotation képzésein musicalénekléssel és színpadi, illetve filmes szerepformálással foglalkozott. A Bécsi Magyar Iskolában musicalfoglalkozást is vezet.',
 'norbi_role':'A tervezet szerinti pénztáros',
 'norbi':'Bánhalmi Norbert fotográfus és a VIPACH alapítója. A tervezet szerint az egyesület pénzügyi nyilvántartásáért és beszámolási feladataiért felel.',
 'learn':'A projektről', 'elsewhere':'Megnyitás más nyelven', 'hungarian':'Megnyitás magyarul', 'soon':'Önálló oldal később',
 'first':'maMUT · Társulat', 'second':'Bécsi Magyar Iskola · Tanárok',
 'footer':'Alakuló kulturális kezdeményezés. Ez a bemutatkozás nem nyilvántartási igazolás és nem támogatási felhívás.',
 'privacy':'Az oldal nem használ analitikát vagy hirdetési sütit. A külső oldalakon azok saját adatvédelmi feltételei érvényesek.',
 'skip':'Ugrás a tartalomra'},
'de': {
 'tag':'Wien · Österreich · Verein in Gründung',
 'title':['Ungarische Wurzeln.','Ein gemeinsamer Horizont.'],
 'lead':'Wir gehen von ungarischer Kunst, Kultur und Gemeinschaftserfahrung aus. In Wien wollen wir einen Ort schaffen, an dem Generationen, Sprachen und künstlerische Perspektiven zusammenkommen.',
 'description':'Ein Kulturverein in Gründung in Wien. Ungarische Kunst, gemeinsames Lernen und internationaler Austausch.',
 'nav':['Unser Anliegen','Projekte','Verantwortung'], 'cta':'Projekte kennenlernen',
 'about_tag':'01 / Warum es uns braucht', 'about_title':'Kultur, die wir gemeinsam erleben.',
 'about':'Die autochthone ungarische Volksgruppe und die ungarische Diaspora in Österreich bringen unterschiedliche Erfahrungen mit. UKKV möchte sie untereinander und mit dem internationalen Kulturleben Wiens verbinden. Unser ungarischer Hintergrund ist Ausgangspunkt, keine Voraussetzung für die Teilnahme.',
 'pillars':[
 ('Kunst und Vermittlung','Musik, Tanz, Gesang, Fotografie, Grafik, Kunstgeschichte und digitale, auch KI-gestützte Kunst eröffnen Kindern und Erwachsenen neue Zugänge.'),
 ('Gemeinschaften verbinden','Wir möchten mit der Ungarischen Schule in Wien und dem Zentralverband ungarischer Vereine zusammenarbeiten: bei Bildungs- und Kulturprojekten ebenso wie bei Kommunikation, digitalen Angeboten und deren Betreuung.'),
 ('Eigenständig arbeiten','Der Verein plant eigene Vorhaben und kann, sobald die Voraussetzungen erfüllt sind, selbst Förderanträge stellen. Das Konzept bedeutet weder eine Förderzusage noch eine behördliche Anerkennung als gemeinnützig.')],
 'projects_tag':'02 / Was uns verbindet', 'projects_title':'Projekte und Initiativen',
 'projects_intro':'Bestehende eigenständige Projekte stehen hier neben geplanten Vorhaben. Maßgeblich für Veranstaltungen und Angebote sind die Informationen auf den jeweiligen Projektseiten.',
 'project_info':[
 ('Bühne','maMUT · Ungarische Musicalgruppe in Wien','Musiktheater als gemeinsamer, lebendiger Zugang zur ungarischen Sprache. Von der Probe bis zur Aufführung geht es um Geschichten, Gesang und Präsenz auf der Bühne.'),
 ('Fotografie und Ausstellung','VIPACH · Vienna Photo Art & Creative Hub','Ein Wiener Raum für zeitgenössische Fotografie und visuelle Kunst. Ausstellungen und Begegnungen bringen Werke, Kunstschaffende und Publikum miteinander ins Gespräch.'),
 ('Magazin','Bécsi Szelet','Ein Wiener Magazin mit ungarischen und deutschen Beiträgen. Lokale Geschichten, Kulturtermine und Nachrichten öffnen einen Zugang zum Leben in der Stadt. Herausgeber ist der Zentralverband.'),
 ('Digitale Karte','DÖR · Diaszpóra Ökoszisztéma Rendszer','Eine durchsuchbare Karte zu ungarischen Gemeinschaften, Veranstaltungen und Bildungsangeboten. Familien und Organisationen sollen die jeweils passende offizielle Quelle schnell finden.'),
 ('Jugend','Be Smart Kids Club','Die Initiative verbindet digitale Kompetenzen junger Menschen mit Aufgaben für die Gemeinschaft. So können Jugendliche erproben, wie sie die Arbeit von Vereinen in der Diaspora mitgestalten und weiterführen.'),
 ('Ausstellungsprojekt in Planung','Art Without Borders Vienna','Eine geplante Wiener Ausstellungsreihe und digitale Galerie. Sie soll hier tätige Kunstschaffende sowie Kultur- und Diplomatievertretungen aus verschiedenen Ländern zum Austausch einladen. Eine eigene Website ist vorgesehen.')],
 'team_tag':'03 / Wer Verantwortung übernimmt', 'team_title':'Wer den Verein aufbaut',
 'team_text':'Die Funktionen entsprechen dem Gründungsentwurf. Vereinsaufgaben bleiben von eigenständiger beruflicher oder gewerblicher Tätigkeit getrennt.',
 'anna_role':'Vorgesehene Obfrau',
 'anna':'Anna Hierholcz gründete 2024 die Musicalgruppe maMUT und leitet sie künstlerisch. Bei Art Rotation Wien absolvierte sie Kurse in Musicalgesang sowie in Rollenentwicklung für Bühne und Film. Sie leitet auch eine Musicalgruppe an der Ungarischen Schule in Wien.',
 'norbi_role':'Vorgesehener Kassier',
 'norbi':'Norbert Bánhalmi ist Fotograf und Gründer von VIPACH. Laut Entwurf soll er im Verein die Finanzaufzeichnungen und die Berichterstattung übernehmen.',
 'learn':'Zum Projekt', 'elsewhere':'In anderer Sprache öffnen', 'hungarian':'Auf Ungarisch öffnen', 'soon':'Eigene Seite in Planung',
 'first':'maMUT · Ensemble', 'second':'Ungarische Schule in Wien · Lehrkräfte',
 'footer':'Kulturinitiative in Gründung. Diese Vorstellung ist weder ein Registerauszug noch ein Förderaufruf.',
 'privacy':'Diese Website setzt keine Analyse- oder Werbe-Cookies ein. Für externe Seiten gelten deren eigene Datenschutzinformationen.',
 'skip':'Zum Inhalt springen'},
'en': {
 'tag':'Vienna · Austria · Association in formation',
 'title':['Hungarian roots.','A shared horizon.'],
 'lead':'We start with Hungarian art, culture and community experience. In Vienna, we want to create a place where generations, languages and artistic perspectives meet.',
 'description':'A Vienna cultural association in formation, bringing Hungarian art, shared learning and international exchange together.',
 'nav':['Our purpose','Projects','People'], 'cta':'Explore the projects',
 'about_tag':'01 / Why we are forming', 'about_title':'Culture we experience together.',
 'about':'Austria’s autochthonous Hungarian minority and the Hungarian diaspora bring different experiences of community life. UKKV aims to connect them with one another and with Vienna’s international cultural life. Our Hungarian background is the starting point, not a condition for taking part.',
 'pillars':[
 ('Arts and learning','Music, dance, singing, photography, graphic art, art history and digital practice, including AI-assisted art, can open new doors for children and adults.'),
 ('Connecting communities','We aim to support the Hungarian School in Vienna and the Central Association of Hungarian Organisations with cultural and educational projects, online communication and digital platforms.'),
 ('Working independently','The association plans its own programmes and may apply independently for grants when it meets the relevant conditions. The proposal does not imply funding or official recognition as a charity.')],
 'projects_tag':'02 / What brings us together', 'projects_title':'Projects and initiatives',
 'projects_intro':'Established independent projects sit alongside work still in development. Each project’s own site remains the source for its programmes and event information.',
 'project_info':[
 ('On stage','maMUT · Hungarian Musical Theatre in Vienna','Music theatre gives the Hungarian language a place in shared creative practice. Rehearsals and performances bring together storytelling, singing and stagecraft.'),
 ('Photography and exhibitions','VIPACH · Vienna Photo Art & Creative Hub','A Vienna space for contemporary photography and visual art. Exhibitions and encounters invite conversation between artists, their work and the people who come to see it.'),
 ('Magazine','Bécsi Szelet','A Vienna magazine with Hungarian and German articles. Local stories, cultural events and community news offer a way into the life of the city. It is published by the Central Association.'),
 ('Digital map','DÖR · Hungarian Diaspora Map','A searchable map of Hungarian communities, events and learning opportunities. It helps families and organisations find the right official source quickly.'),
 ('Young people','Be Smart Kids Club','The initiative connects young people’s digital skills with practical community work. Participants can explore how to carry forward the work of diaspora associations.'),
 ('Proposed exhibition series','Art Without Borders Vienna','A planned Vienna exhibition series and digital gallery. It would bring together artists based in Vienna and cultural and diplomatic representatives of different countries. A dedicated website is planned.')],
 'team_tag':'03 / Who takes responsibility', 'team_title':'The people building it',
 'team_text':'The roles shown reflect the founding proposal. Work for the association is kept separate from independent professional or commercial activity.',
 'anna_role':'Proposed chair',
 'anna':'Anna Hierholcz founded the maMUT musical theatre group in 2024 and serves as its artistic director. At Art Rotation Vienna she took courses in musical theatre singing and role development for stage and screen. She also leads a musical theatre group at the Hungarian School in Vienna.',
 'norbi_role':'Proposed treasurer',
 'norbi':'Norbert Bánhalmi is a photographer and the founder of VIPACH. Under the proposal, he would be responsible for the association’s financial records and reporting.',
 'learn':'Visit project', 'elsewhere':'Open in another language', 'hungarian':'Open in Hungarian', 'soon':'Dedicated website planned',
 'first':'maMUT · Ensemble', 'second':'Hungarian School in Vienna · Teachers',
 'footer':'A cultural initiative in formation. This overview is not a registration certificate or a call for funding.',
 'privacy':'This site does not use advertising or analytics cookies. External sites have their own privacy information.',
 'skip':'Skip to content'}
}

def href(value):
    return E(value, quote=True)

arrow = '<svg aria-hidden="true" focusable="false" width="15" height="15" viewBox="0 0 16 16" fill="none"><path d="M3.3 12.7 12.7 3.3M5.2 3.3h7.5v7.5" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def make(code):
    path, locale, langname = langs[code]
    d = countries[code]
    prefix = '../' if path else './'
    canonical = origin+path
    navanchors = ['purpose','projects','people']
    navigation = ''.join(f'<a href="#{key}">{E(label)}</a>' for key,label in zip(navanchors,d['nav']))
    switch = ''.join(f'<a lang="{other_locale}" hreflang="{other_locale}" href="{prefix}{other_path}"'+(' aria-current="page"' if k==code else '')+f'>{E(other_name)}</a>' for k,(other_path,other_locale,other_name) in langs.items())
    tags = ''.join(f'<link rel="alternate" hreflang="{loc}" href="{href(origin+p)}">\n' for p,loc,_ in langs.values())
    pillars = ''.join(f'<article><h3>{E(title)}</h3><p>{E(desc)}</p></article>' for title,desc in d['pillars'])
    slug={'hu':'hu','de':'de','en':'en'}[code]
    defaults=[(urls[0],code != 'hu'),(urls[1],code != 'hu'),(urls[2],code != 'hu'),(urls[3],False),(None,False),(None,False)]
    projects=[]
    spont={'hu':'https://exhibition.vipach.at/hu/spontan-2026/','de':'https://exhibition.vipach.at/de/spontan-2026/','en':'https://exhibition.vipach.at/spontan-2026/'}[code]
    spont_label={'hu':'SPONTÁN · Kiállítási archívum','de':'SPONTÁN · Ausstellungsarchiv','en':'SPONTÁN · Exhibition archive'}[code]
    business_href={'hu':'https://business.vipach.at/','de':'https://business.vipach.at/de-at/','en':'https://business.vipach.at/en/'}[code]
    business_note={
      'hu':'Önálló, üzleti tevékenységként működik, nem az UKKV programja.',
      'de':'Eigenständiges gewerbliches Angebot, kein Programm des UKKV.',
      'en':'An independently operated commercial service, not a UKKV programme.',
    }[code]
    school_href={'hu':'https://tanarok.magyariskola.at/#hierholcz-anna','de':'https://tanarok.magyariskola.at/de/#hierholcz-anna','en':'https://tanarok.magyariskola.at/en/#hierholcz-anna'}[code]
    for i, (kind, title, note) in enumerate(d['project_info']):
        selected=config.get('projects',{}).get(str(i),{}).get(slug)
        url, other=selected if selected else defaults[i]
        label=({
          'hu': ['Megnézem a társulatot','Egy korábbi kiállítás','Tovább a magazinhoz','Megnyitom a térképet','Projektbemutató a DÖR-ben'],
          'de': ['Zum Ensemble','Eine frühere Ausstellung','Zum Magazin','Karte auf Ungarisch öffnen','Projektinfo auf Ungarisch'],
          'en': ['Ensemble page in Hungarian','A past exhibition','Magazine in Hungarian','Open the map in Hungarian','Project note in Hungarian'],
        }[code][i] if url else '')
        link = f'<a class="source" href="{href(url)}">{E(label)}{arrow}</a>' if url else f'<span class="status">{E(d["soon"])}</span>' 
        if i==1:
            link += f'<a class="source" href="{href(spont)}">{E(spont_label)}{arrow}</a>'
        projects.append(f'<article class="project"><div class="project-top"><span class="project-no">{i+1:02d}</span><span class="tag">{E(kind)}</span></div><h3>{E(title)}</h3><p>{E(note)}</p>{link}</article>')
    anna_name='Hierholcz Anna' if code=='hu' else 'Anna Hierholcz'
    norbi_name='Bánhalmi Norbert' if code=='hu' else 'Norbert Bánhalmi'
    anna_source=config.get('team',{}).get(slug,'https://www.musicaltarsulat.at/tarsulat')
    norbi_source=config.get('vipach_team',{}).get(slug,'https://www.vipach.at/')
    html=f'''<!doctype html>
<html lang="{locale}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(name)} | {E(d["title"][0].rstrip("."))}</title>
<meta name="description" content="{href(d["description"])}">
<link rel="canonical" href="{href(canonical)}">
{tags}<link rel="alternate" hreflang="x-default" href="{href(origin)}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(name)}"><meta property="og:description" content="{href(d["description"])}"><meta property="og:url" content="{href(canonical)}">
<link rel="icon" href="{prefix}assets/ukkv-monogram.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}assets/site.css">
</head><body>
<a class="skip" href="#content">{E(d["skip"])}</a>
<header><div class="shell head">
<a class="brand" href="{prefix}{path}"><img src="{prefix}assets/ukkv-monogram.svg" width="43" height="43" alt=""><span><strong>UKKV <i>Wien</i></strong><small>Ungarischer Kunst und Kultur Verein</small></span></a>
<nav class="site-nav" aria-label="{E({'hu':'Oldalszakaszok','de':'Abschnitte','en':'Page sections'}[code])}">{navigation}</nav>
<nav class="languages" aria-label="{E({'hu':'Nyelvek','de':'Sprachen','en':'Languages'}[code])}">{switch}</nav>
</div></header>
<main id="content">
<section class="hero"><div class="shell hero-grid">
<div class="hero-copy"><p class="eyebrow">{E(d['tag'])}</p>
<h1>{E(d['title'][0])}<br><em>{E(d['title'][1])}</em></h1>
<p class="intro">{E(d['lead'])}</p>
<a class="hero-button" href="#projects">{E(d['cta'])}<span aria-hidden="true">↓</span></a></div>
<div class="hero-art" aria-hidden="true"><img src="{prefix}assets/horizon.svg" width="500" height="530" alt=""><span>UKKV / WIEN</span></div>
</div></section>
<section class="section" id="purpose"><div class="shell"><p class="eyebrow">{E(d['about_tag'])}</p>
<div class="split"><h2>{E(d['about_title'])}</h2><p>{E(d['about'])}</p></div><div class="pillars">{pillars}</div></div></section>
<section class="section section-projects" id="projects"><div class="shell"><p class="eyebrow">{E(d['projects_tag'])}</p>
<div class="split"><h2>{E(d['projects_title'])}</h2><p>{E(d['projects_intro'])}</p></div>
<div class="projects">{''.join(projects)}</div>
<aside class="business"><a class="source" href="{href(business_href)}">VIPACH for Business{arrow}</a><p>{E(business_note)}</p></aside>
</div></section>
<section class="section" id="people"><div class="shell"><p class="eyebrow">{E(d['team_tag'])}</p>
<div class="split"><h2>{E(d['team_title'])}</h2><p>{E(d['team_text'])}</p></div>
<div class="people">
<article><p class="tag">{E(d['anna_role'])}</p><h3>{E(anna_name)}</h3><p>{E(d['anna'])}</p><div class="references"><a class="source" href="{href(anna_source)}">{E(d['first'])}{arrow}</a><a class="source" href="{href(school_href)}">{E(d['second'])}{arrow}</a></div></article>
<article><p class="tag">{E(d['norbi_role'])}</p><h3>{E(norbi_name)}</h3><p>{E(d['norbi'])}</p><div class="references"><a class="source" href="{href(norbi_source)}">{E("VIPACH" if code=="hu" else "BANHALMI Photography")}{arrow}</a></div></article>
</div></div></section>
</main>
<footer><div class="shell foot"><div><img class="brand-lockup" src="{prefix}assets/ukkv-logo.svg" width="172" height="105" alt="{E(name)}"><p>{E(d['footer'])}</p></div><p>{E(d['privacy'])}</p></div></footer>
</body></html>'''
    target = root / path / 'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(html+'\n', encoding='utf-8')

for code in langs: make(code)
