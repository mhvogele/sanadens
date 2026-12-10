#!/usr/bin/env python3
"""
Erzeugt neupatienten/index.html (URL: sanadens.de/neupatienten/).

Gemeinsame Teile (Favicon, Topbar, Header, Seitenleiste, Bewertungen, Kontaktkarten,
Footer, Praxis-JSON-LD) werden aus der Vorlage zahnarzt-burgau/index.html übernommen.
So wirken Korrekturen an der Burgau-Seite nach erneutem Aufruf auch hier.

Das FAQ-JSON-LD wird aus dem sichtbaren FAQ-Text erzeugt, damit beide identisch sind.

Aufruf:  python3 tools/build-neupatienten.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TPL = (ROOT / "zahnarzt-burgau/index.html").read_text(encoding="utf-8")
OUT = ROOT / "neupatienten/index.html"

URL = "https://sanadens.de/neupatienten/"
BOOK = "https://termin.teemer.de/calendar/E52763053EAFC8A92F50293CA57422AA"
TEL = "tel:+4982253093633"
TEL_TXT = "08225 – 30 93 633"
MAIL = "info@sanadens.de"
SPRITE = "../lp-assets/img/sprite.svg"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=SanaDens+Hauptstra%C3%9Fe+106+89343+Jettingen-Scheppach"
BOOK_A = f'<a href="{BOOK}" target="_blank" rel="noopener"><strong>Online-Terminbuchung</strong></a>'
TEL_A = f'<a href="{TEL}"><strong>08225/3093633</strong></a>'


def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="{SPRITE}#{name}"/></svg>'


ARROW = icon("i-arrow")

TITLE = "Neupatienten – Zahnarzt Jettingen-Scheppach | SanaDens"
META = ("Neupatienten willkommen: So läuft Ihr erster Termin bei SanaDens in Jettingen-Scheppach ab, "
        "was Sie mitbringen und wie Sie einfach online buchen.")
HERO = "neupatienten-zahnarztpraxis-sanadens-empfang"
OG_IMG = f"{URL}img/{HERO}-og.jpg"
OG_ALT = "Empfangsbereich der Zahnarztpraxis SanaDens im Gesundheitszentrum Jettingen-Scheppach"


def cut(pattern, flags=re.S):
    m = re.search(pattern, TPL, flags)
    if not m:
        raise SystemExit(f"Vorlage: Abschnitt nicht gefunden: {pattern[:60]}")
    return m.group(0)


# ---------------------------------------------------------------------------
# Inhalte
# ---------------------------------------------------------------------------
STEPS = [
    ("Termin vereinbaren",
     f"Buchen Sie Ihren ersten Termin über unsere {BOOK_A}, rufen Sie uns an oder schreiben Sie uns eine E-Mail. "
     "Wenn Sie Beschwerden haben oder sich mehr Zeit für ein Gespräch wünschen, sagen Sie uns das gerne gleich dazu."),
    ("Ankommen und Anamnese",
     "Am Empfang nehmen wir Ihre Daten auf. Mit einem kurzen Fragebogen erfassen wir Ihre allgemeine Gesundheit, "
     "Medikamente und Allergien, damit wir Ihre Behandlung sicher planen können."),
    ("Gründliche Untersuchung",
     "Wir untersuchen Zähne, Zahnfleisch, Kiefergelenk und Mundschleimhaut. Wenn nötig, ergänzen wir den Befund "
     "mit einer strahlungsarmen digitalen Röntgenaufnahme."),
    ("Befund und Behandlungsplan",
     "Im Anschluss erklären wir Ihnen den Befund verständlich und besprechen die möglichen Behandlungsschritte, "
     "Alternativen und Kosten. Sie entscheiden in Ruhe, wie es weitergeht."),
]

BRING = [
    ("Elektronische Gesundheitskarte (eGK)", "oder Ihre Versicherungsdaten als Privatpatient"),
    ("Medikamentenplan", "wenn Sie regelmäßig Medikamente einnehmen, am besten den aktuellen Plan Ihrer Hausarztpraxis"),
    ("Bonusheft", "damit wir Ihre Vorsorgeuntersuchungen weiter eintragen können"),
    ("Allergie-, Implantat- oder Herzpass", "falls vorhanden"),
    ("Unterlagen Ihrer bisherigen Praxis", "zum Beispiel aktuelle Röntgenbilder oder Befunde, wenn Sie diese zur Hand haben"),
]

ANGST_POINTS = [
    "Kennenlerntermin ohne Behandlung",
    "Jeder Schritt wird vorher erklärt",
    "Vereinbartes Handzeichen für Pausen",
    "Sie bestimmen das Tempo",
]

# (Name, URL auf der WordPress-Seite) – Reihenfolge und Bezeichnungen wie auf den Orts-Seiten
SERVICES = [
    ("Zahnreinigung", "https://sanadens.de/l-zahnreinigung/"),
    ("Implantate", "https://sanadens.de/implantante/"),
    ("Bleaching / Zahnaufhellung", "https://sanadens.de/zahnaufhellung/"),
    ("Zahnfüllungen", "https://sanadens.de/zahnfuellungen/"),
    ("Zahnersatz", "https://sanadens.de/zahnersatz/"),
    ("Zahnersatz in EINER Sitzung", "https://sanadens.de/zahnersatz-eine-sitzung/"),
    ("Kinderzahnheilkunde", "https://sanadens.de/kinderzahnheilkunde/"),
    ("Parodontitis", "https://sanadens.de/paradontitis/"),
    ("Wurzelkanalbehandlung", "https://sanadens.de/wurzelkanal-behandlung/"),
    ("Angstpatienten", "https://sanadens.de/behandlung-von-angstpatienten/"),
    ("Digitales Röntgen", "https://sanadens.de/digitales-roentgen/"),
    ("Kiefergelenk-Beschwerden", "https://sanadens.de/kiefergelenkbeschwerden/"),
]

# Bildreihe im Behandlungsspektrum: (Datei-Stamm, Leistung, URL, Alt-Text, Bildunterschrift)
PF_IMAGES = [
    ("parodontitis-beratung-zahnarzt-jettingen-scheppach-sanadens", "Parodontitis", "https://sanadens.de/paradontitis/",
     "Mitarbeiterin der Zahnarztpraxis SanaDens erklärt einem Patienten im Behandlungsstuhl anhand einer Bildtafel die Parodontitis",
     "Verständliche Beratung zur Parodontitis-Behandlung"),
    ("zahnersatz-zahnfarbe-bestimmen-zahnarzt-jettingen-scheppach-sanadens", "Zahnersatz", "https://sanadens.de/zahnersatz/",
     "Zahnfarbbestimmung mit einem Farbring für passgenauen Zahnersatz in der Zahnarztpraxis SanaDens",
     "Zahnersatz in der passenden Zahnfarbe"),
    ("kinderzahnarzt-jettingen-scheppach-sanadens-zahnputztraining", "Kinderzahnheilkunde", "https://sanadens.de/kinderzahnheilkunde/",
     "Zahnarzt bei SanaDens zeigt einem Jungen im Behandlungsstuhl an einem Gebissmodell das richtige Zähneputzen",
     "Zahnputztraining in der Kinderzahnheilkunde"),
]

# (Frage, Antwort-HTML). Die Antwort darf Links und <strong> enthalten; fürs JSON-LD werden Tags entfernt.
FAQ = [
    ("Nehmen Sie aktuell neue Patientinnen und Patienten auf?",
     f"Ja. Wir nehmen Neupatientinnen und Neupatienten jeden Alters auf, aus Jettingen-Scheppach ebenso wie aus Burgau, Günzburg, "
     f"Ichenhausen, Krumbach, Zusmarshausen und der ganzen Region. Einen ersten Termin vereinbaren Sie am einfachsten über unsere "
     f"{BOOK_A} oder telefonisch unter {TEL_A}."),
    ("Wie vereinbare ich meinen ersten Termin?",
     f"Sie haben drei Möglichkeiten: online über unsere {BOOK_A}, rund um die Uhr und mit freier Terminwahl, telefonisch unter "
     f"{TEL_A} während unserer Öffnungszeiten oder per E-Mail an <a href=\"mailto:{MAIL}\"><strong>{MAIL}</strong></a>. "
     "Auf E-Mail-Anfragen melden wir uns schnellstmöglich zurück."),
    ("Ich habe akute Zahnschmerzen. Bekomme ich als Neupatient trotzdem einen Termin?",
     f"Bitte rufen Sie uns bei akuten Beschwerden direkt unter {TEL_A} an, statt online zu buchen. So können wir einschätzen, "
     "wie dringend die Behandlung ist, und gemeinsam mit Ihnen einen passenden Termin finden. Außerhalb unserer Öffnungszeiten "
     "hilft Ihnen der <a href=\"https://sanadens.de/zahnaerztlicher-notdienst/\">zahnärztliche Notdienst</a> weiter."),
    ("Was muss ich zum ersten Termin mitbringen?",
     "Bitte bringen Sie Ihre elektronische Gesundheitskarte (eGK) mit. Wenn Sie regelmäßig Medikamente einnehmen, benötigen wir "
     "Ihren aktuellen Medikamentenplan. Hilfreich sind außerdem Ihr Bonusheft, ein Allergie-, Implantat- oder Herzpass sowie "
     "aktuelle Röntgenbilder oder Befunde Ihrer bisherigen Zahnarztpraxis, falls vorhanden."),
    ("Wie lange dauert der erste Termin?",
     "Für den ersten Besuch planen wir bewusst mehr Zeit ein als für eine normale Kontrolle, damit Anamnese, Untersuchung und "
     "Gespräch nicht unter Zeitdruck stattfinden. Kommen Sie am besten ein paar Minuten früher, damit Sie den Anamnesebogen "
     "in Ruhe ausfüllen können."),
    ("Behandeln Sie gesetzlich und privat Versicherte?",
     "Ja, bei uns sind gesetzlich und privat Versicherte gleichermaßen willkommen. Bevor eine Behandlung beginnt, die über die "
     "Kassenleistung hinausgeht, besprechen wir die Kosten transparent mit Ihnen. Auf Wunsch informieren wir Sie auch über "
     "Möglichkeiten zur <a href=\"https://sanadens.de/finanzierung/\">Finanzierung</a>."),
    ("Ich war lange nicht beim Zahnarzt oder habe Angst vor der Behandlung. Bin ich bei Ihnen richtig?",
     "Ja. Viele Menschen kommen nach einer längeren Pause zu uns, und das ist kein Problem. Wir beginnen mit einem Gespräch und "
     "einer Untersuchung, ohne dass gleich behandelt wird, erklären jeden Schritt und richten uns nach Ihrem Tempo. Mehr dazu "
     "lesen Sie auf unserer Seite zur <a href=\"https://sanadens.de/behandlung-von-angstpatienten/\">Behandlung von Angstpatienten</a>."),
    ("Behandeln Sie auch Kinder?",
     "Ja, ganze Familien sind bei uns willkommen. Kinder können ab dem ersten Milchzahn zur Kontrolle kommen. Wir gehen behutsam vor "
     "und erklären alles kindgerecht. Mehr dazu auf unserer Seite zur "
     "<a href=\"https://sanadens.de/kinderzahnheilkunde/\">Kinderzahnheilkunde</a>."),
    ("Wo finde ich die Praxis und gibt es Parkplätze?",
     f"Unsere Praxis liegt im 2. OG des Gesundheitszentrums in Jettingen-Scheppach, direkt neben dem EDEKA und nur wenige Minuten "
     f"von der A8-Ausfahrt 69 „Burgau/Jettingen-Scheppach“ entfernt. Die Räume sind per Aufzug "
     f"<a href=\"https://sanadens.de/barrierefreie-praxis/\">barrierefrei erreichbar</a>, rund um das Gebäude stehen 185 kostenlose "
     f"Parkplätze zur Verfügung. Adresse: <a href=\"{MAPS}\" target=\"_blank\" rel=\"noopener\"><strong>SanaDens – Praxis für "
     f"Zahnmedizin, Hauptstraße 106, 89343 Jettingen-Scheppach</strong></a>."),
]


# ---------------------------------------------------------------------------
# Bausteine aus der Vorlage
# ---------------------------------------------------------------------------
favicon = cut(r'<link rel="icon"[^>]*>')
chrome = cut(r'<a class="skip-link".*?<main id="inhalt">')
reviews = cut(r'<section class="reviews".*?</section>')
contact_cards = cut(r'<div class="contact-cards">.*?</div>\s*</div>\s*</section>')
contact_cards = re.sub(r'\s*</div>\s*</section>$', "", contact_cards)  # nur der Kartenblock
footer = cut(r'<!-- ============ FOOTER.*?</footer>')
footer = footer.replace(' aria-current="page"', "")

praxis = json.loads(cut(r'<script type="application/ld\+json" id="praxis-ld">(.*?)</script>').split(">", 1)[1].rsplit("</script>", 1)[0])
praxis["image"] = OG_IMG
praxis["areaServed"] = [{"@type": "City", "name": n} for n in
                        ["Jettingen-Scheppach", "Burgau", "Günzburg", "Ichenhausen", "Krumbach", "Zusmarshausen"]]


praxis["availableService"] = [{"@type": "MedicalProcedure", "name": n, "url": u} for n, u in SERVICES]


def strip_tags(s):
    s = re.sub(r"<br\s*/?>", " ", s)
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


faq_ld = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in FAQ],
}
page_ld = {
    "@context": "https://schema.org",
    "@type": "WebPage",
    "@id": URL,
    "url": URL,
    "name": TITLE,
    "description": META,
    "inLanguage": "de-DE",
    "about": {"@id": "https://sanadens.de/#praxis"},
    "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMG, "width": 1200, "height": 630, "caption": OG_ALT},
    "image": [
        {"@type": "ImageObject", "url": f"{URL}img/{f}-1200.webp", "width": 1200, "height": 900,
         "caption": cap, "description": alt, "contentLocation": {"@id": "https://sanadens.de/#praxis"}}
        for f, _, _, alt, cap in PF_IMAGES
    ],
    "breadcrumb": {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Startseite", "item": "https://sanadens.de/"},
            {"@type": "ListItem", "position": 2, "name": "Neupatienten", "item": URL},
        ],
    },
}


def ld(obj, id_):
    return f'  <script type="application/ld+json" id="{id_}">\n{json.dumps(obj, ensure_ascii=False, indent=2)}\n  </script>'


# ---------------------------------------------------------------------------
# Seiteninhalt
# ---------------------------------------------------------------------------
cta_row = f'''<div class="cta-row">
            <a class="btn btn-teal" href="{BOOK}" target="_blank" rel="noopener">{icon("i-calendar")}Termin online buchen</a>
            <a class="btn btn-ghost" href="{TEL}">{icon("i-phone")}{TEL_TXT}</a>
            <a class="btn btn-ghost" href="mailto:{MAIL}">{icon("i-mail")}E-Mail schreiben</a>
          </div>'''

steps_html = "\n".join(
    f'''          <li class="step">
            <span class="step-num" aria-hidden="true">{i}</span>
            <h3>{t}</h3>
            <p>{p}</p>
          </li>''' for i, (t, p) in enumerate(STEPS, 1))

bring_html = "\n".join(
    f'            <li>{icon("i-check")}<span><strong>{t}</strong> {d}</span></li>' for t, d in BRING)

angst_html = "\n".join(
    f'            <li>{icon("sd-mark")}{p}</li>' for p in ANGST_POINTS)

pf_html = "\n".join(
    f'          <li><a href="{u}">{icon("sd-mark")}{n}</a></li>' for n, u in SERVICES)

pf_figs = "\n".join(
    f'''          <li><a class="pf-fig" href="{u}">
            <img src="img/{f}-800.webp" srcset="img/{f}-480.webp 480w, img/{f}-800.webp 800w, img/{f}-1200.webp 1200w" sizes="(max-width: 760px) calc(100vw - 40px), (max-width: 1320px) 31vw, 410px" width="1200" height="900" loading="lazy" decoding="async" alt="{alt}" title="{name} – SanaDens Praxis für Zahnmedizin, Jettingen-Scheppach">
            <span class="pf-cap"><span class="pf-cap-name">{name}</span><span class="pf-cap-text">{cap}</span></span>
          </a></li>''' for f, name, u, alt, cap in PF_IMAGES)

faq_html = "\n".join(
    f'''        <details class="faq-item" name="faq"{" open" if i == 0 else ""}>
          <summary><h3>{q}</h3><span class="faq-icon" aria-hidden="true"></span></summary>
          <div class="faq-answer"><p>{a}</p></div>
        </details>''' for i, (q, a) in enumerate(FAQ))

hero_srcset = ", ".join(f"img/{HERO}-{w}.webp {w}w" for w in (800, 1400, 1920))
ANGST = "angstpatienten-zahnarztpraxis-sanadens"
angst_srcset = ", ".join(f"img/{ANGST}-{w}.webp {w}w" for w in (400, 560, 720))

page = f'''<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <!-- Vor dem Livegang entfernen -->
  <meta name="robots" content="noindex, follow">
  <!-- Erzeugt mit tools/build-neupatienten.py – Änderungen bitte dort vornehmen -->
  <title>{TITLE}</title>
  <meta name="description" content="{META}">
  <link rel="canonical" href="{URL}">
  <meta property="og:title" content="{TITLE}">
  <meta property="og:description" content="{META}">
  <meta property="og:site_name" content="SanaDens">
  <meta name="twitter:card" content="summary_large_image">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="de_DE">
  <meta property="og:url" content="{URL}">
  <meta property="og:image" content="{OG_IMG}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{OG_ALT}">
  <meta name="theme-color" content="#3a3a3a">
  {favicon}
  <link rel="preload" href="../lp-assets/fonts/roboto-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" as="image" imagesrcset="{hero_srcset}" imagesizes="100vw" fetchpriority="high">
  <link rel="stylesheet" href="../lp-assets/css/style.css">
  <script>document.documentElement.classList.add('js');</script>
{ld(praxis, "praxis-ld")}
{ld(page_ld, "page-ld")}
{ld(faq_ld, "faq-ld")}
</head>
<body class="page-np">
  {chrome}
    <section class="hero" aria-labelledby="hero-title">
      <img class="hero-img" src="img/{HERO}-1400.webp" srcset="{hero_srcset}" sizes="100vw" width="1920" height="1080" fetchpriority="high" alt="{OG_ALT}" title="Willkommen bei SanaDens – Praxis für Zahnmedizin">
      <div class="wrap hero-inner">
        <div class="hero-content">
          <p class="hero-badge">Neupatienten willkommen</p>
          <h1 id="hero-title">
            <span class="h1-main">Neu bei SanaDens?</span>
            <span class="h1-sub">Ihr erster Termin in unserer Praxis für Zahnmedizin in Jettingen-Scheppach</span>
          </h1>
          <p class="hero-text">Ob Sie neu in der Region sind, Ihre bisherige Praxis wechseln möchten oder schon länger keinen Zahnarzttermin mehr hatten: Wir nehmen neue Patientinnen und Patienten auf und nehmen uns beim ersten Besuch bewusst Zeit für Sie. Hier erfahren Sie, wie Ihr erster Termin abläuft und was Sie mitbringen sollten.</p>
          {cta_row}
        </div>
      </div>
    </section>

    <section class="steps" aria-labelledby="steps-title">
      <div class="wrap">
        <p class="eyebrow">Ablauf</p>
        <h2 id="steps-title" class="sec-title">So läuft Ihr erster Termin ab</h2>
        <p class="sec-intro">In vier Schritten vom ersten Kontakt zum Behandlungsplan, transparent und ohne Zeitdruck.</p>
        <ol class="steps-list">
{steps_html}
        </ol>
        <p class="steps-cta"><a class="btn btn-hl" href="{BOOK}" target="_blank" rel="noopener">{icon("i-calendar")}Ersten Termin online buchen</a></p>
      </div>
    </section>

    <section class="bring" aria-labelledby="bring-title">
      <div class="wrap bring-grid">
        <div class="focus-head">
          <p class="eyebrow">Gut vorbereitet</p>
          <h2 id="bring-title">Was Sie zum ersten Termin mitbringen</h2>
          <span class="focus-line" aria-hidden="true"></span>
          <p class="bring-note">Kommen Sie am besten ein paar Minuten früher. Dann können Sie den Anamnesebogen in Ruhe ausfüllen.</p>
        </div>
        <ul class="check-list">
{bring_html}
        </ul>
      </div>
    </section>

    <section class="services angst" aria-labelledby="angst-title">
      <div class="wrap services-grid">
        <div class="services-text">
          <p class="eyebrow">Angstpatienten</p>
          <h2 id="angst-title">Zahnmedizin in Ihrem Tempo</h2>
          <p class="services-intro">Viele Menschen gehen mit einem mulmigen Gefühl zum Zahnarzt, manche haben den Besuch deshalb länger aufgeschoben. Das ist kein Grund, sich zu schämen. Bei uns beginnt der erste Termin auf Wunsch mit einem Kennenlernen: Wir hören zu, untersuchen behutsam und erklären verständlich, was wir sehen.</p>
          <p class="services-intro">Erst wenn Sie sich gut informiert fühlen, planen wir gemeinsam die nächsten Schritte. So wird aus dem Zahnarztbesuch eine Routine, die Ihre Zahngesundheit langfristig erhält.</p>
          <ul class="services-list">
{angst_html}
          </ul>
          <a class="btn btn-hl" href="https://sanadens.de/behandlung-von-angstpatienten/">Mehr zur Behandlung von Angstpatienten {ARROW}</a>
        </div>
        <figure class="services-img">
          <img src="img/{ANGST}-720.webp" srcset="{angst_srcset}" sizes="(max-width: 760px) calc(100vw - 40px), (max-width: 1024px) 520px, 34vw" width="720" height="900" loading="lazy" decoding="async" alt="Mitarbeiterin der Zahnarztpraxis SanaDens im ruhigen Gespräch mit einer Patientin im Behandlungsstuhl" title="Zeit für Ihre Fragen – das Team von SanaDens">
        </figure>
      </div>
    </section>

    <section class="portfolio" aria-labelledby="pf-title">
      <div class="wrap">
        <p class="eyebrow">Leistungen</p>
        <h2 id="pf-title" class="sec-title">Unser Behandlungsspektrum</h2>
        <p class="sec-intro">Von der Vorsorge bis zum Zahnersatz: In unserer Praxis finden Sie moderne Zahnmedizin für die ganze Familie unter einem Dach.</p>
        <ul class="pf-figs">
{pf_figs}
        </ul>
        <ul class="services-list pf-list">
{pf_html}
        </ul>
        <p class="pf-cta"><a class="btn btn-hl" href="https://sanadens.de/#services">Alle Leistungen ansehen {ARROW}</a></p>
      </div>
    </section>

    {reviews}

    <!-- FAQ: wird zusammen mit dem JSON-LD im <head> aus tools/build-neupatienten.py erzeugt -->
    <section class="faq" aria-labelledby="faq-title">
      <div class="wrap">
        <p class="eyebrow">FAQ</p>
        <h2 id="faq-title">Fragen zur Patientenaufnahme</h2>
        <p class="faq-intro">Die wichtigsten Antworten für Ihren Start bei SanaDens.</p>
        <div class="faq-list">
{faq_html}
        </div>
      </div>
    </section>

    <section class="contact" aria-labelledby="contact-title">
      <div class="wrap contact-grid">
        <div class="contact-head">
          <p class="eyebrow">Kontakt</p>
          <h2 id="contact-title">Wir freuen uns auf Sie</h2>
          <span class="contact-line" aria-hidden="true"></span>
          <div class="contact-text">
            <p>Vereinbaren Sie Ihren ersten Termin so, wie es für Sie am einfachsten ist: <a href="{BOOK}" target="_blank" rel="noopener"><strong>online in wenigen Klicks</strong></a>, telefonisch während unserer Öffnungszeiten oder per E-Mail. Haben Sie vorab Fragen zur Aufnahme oder zu einer Behandlung, beantworten wir diese gerne.</p>
            <p>Unsere Praxis liegt im Gesundheitszentrum Jettingen-Scheppach, wenige Minuten von der A8-Ausfahrt 69 entfernt. Direkt am Haus stehen 185 kostenlose Parkplätze bereit.</p>
          </div>
          <a class="btn btn-hl contact-cta" href="{BOOK}" target="_blank" rel="noopener">{icon("i-calendar")}Termin online buchen</a>
        </div>
        {contact_cards}
      </div>
    </section>
  </main>

  {footer}

  <script src="../lp-assets/js/main.js" defer></script>
</body>
</html>
'''

OUT.parent.mkdir(exist_ok=True)
OUT.write_text(page, encoding="utf-8")
print(f"geschrieben: {OUT.relative_to(ROOT)}  (Title {len(TITLE)} Zeichen, Description {len(META)} Zeichen)")
