#!/usr/bin/env python3
"""
Erzeugt die Landingpages Günzburg, Ichenhausen, Krumbach und Zusmarshausen
aus der Vorlage zahnarzt-burgau/index.html.

Pro Ort eigenständig: Title, Meta-Description, H1-Unterzeile, Hero-Text, Hero-Bild,
Leistungstext und -bild, FAQ (Neupatienten, Einzugsgebiet, Angstpatienten),
Kontakttext, Alt-/Title-Texte, Open Graph, strukturierte Daten (areaServed),
Footer-Markierung der aktuellen Seite.

Das FAQ-JSON-LD wird auf allen fünf Seiten aus dem sichtbaren FAQ-Text erzeugt,
damit beide immer identisch sind.

Aufruf:  python3 tools/build-orte.py /pfad/zu/originalbildern
"""
import html
import json
import re
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from orte_content import CONTENT, focus_section, extra_faq

ROOT = Path(__file__).resolve().parent.parent
SRC_IMG = Path(sys.argv[1]) if len(sys.argv) > 1 else None
DIR = lambda slug: f"zahnarzt-{slug}"   # Ordner = URL: sanadens.de/zahnarzt-<ort>/
TEMPLATE = (ROOT / "zahnarzt-burgau/index.html").read_text(encoding="utf-8")

A8 = "A8-Ausfahrt 69 „Burgau/Jettingen-Scheppach“"

ORTE = {
    "guenzburg": {
        "name": "Günzburg",
        "ortsteile": ["Deffingen", "Denzingen", "Leinheim", "Nornheim", "Reisensburg", "Riedhausen", "Wasserburg"],
        "meta": "Zahnarzt für Günzburg: SanaDens – Praxis für Zahnmedizin nimmt Neupatienten aus Günzburg und Umgebung auf. Über die A8 schnell erreichbar, kostenlose Parkplätze.",
        "hero_text": "Wir nehmen Neupatientinnen und Neupatienten auf, aus Günzburg, Deffingen, Denzingen, Leinheim, Nornheim, Reisensburg, Riedhausen und Wasserburg ebenso wie aus dem übrigen Landkreis. Unsere Praxis im Gesundheitszentrum Jettingen-Scheppach erreichen Sie von Günzburg aus bequem über die A8 bis zur Ausfahrt 69 Burgau/Jettingen-Scheppach, mit 185 kostenlosen Parkplätzen direkt am Haus.",
        "hero_src": ("566699ad-image.jpg", None),
        "hero_slug": "zahnarztpraxis-guenzburg-jettingen-scheppach-empfang",
        "hero_alt": "Empfangstresen der Zahnarztpraxis SanaDens im Gesundheitszentrum Jettingen-Scheppach, gut erreichbar aus Günzburg",
        "services_intro": "Ob professionelle Zahnreinigung, Implantat oder Zahnersatz in einer Sitzung: Patientinnen und Patienten aus Günzburg finden in unserer Praxis in Jettingen-Scheppach ein breites Spektrum moderner Zahnmedizin unter einem Dach.",
        "svc_src": ("abf71158-image.jpg", 300),
        "svc_slug": "zahnersatz-guenzburg-alexander-eurich-sanadens",
        "svc_alt": "Zahnarzt Alexander Eurich plant Zahnersatz digital am Bildschirm, Zahnarztpraxis SanaDens für Patienten aus Günzburg",
        "svc_title": "Zahnarzt Alexander Eurich – digitale Planung von Zahnersatz",
        "caption": ("SanaDens – Alexander Eurich", "Zahnarzt, Inhaber"),
        "faq_area": "Viele unserer Patientinnen und Patienten kommen aus Günzburg und den Stadtteilen Deffingen, Denzingen, Leinheim, Nornheim, Reisensburg, Riedhausen und Wasserburg. Von Günzburg aus fahren Sie über die A8 bis zur " + A8 + " und sind schnell bei uns, direkt am Haus stehen 185 kostenlose Parkplätze bereit. Auch aus Burgau, Ichenhausen, Krumbach und Zusmarshausen ist die Praxis gut erreichbar. Patientinnen und Patienten aus dem weiteren Raum zwischen Ulm und Augsburg sind bei uns ebenso herzlich willkommen.",
        "contact": "Von Günzburg aus erreichen Sie unsere Praxis bequem über die A8: Fahren Sie bis zur Ausfahrt 69 Burgau/Jettingen-Scheppach, direkt am Gesundheitszentrum stehen 185 kostenlose Parkplätze bereit.",
    },
    "ichenhausen": {
        "name": "Ichenhausen",
        "ortsteile": ["Autenried", "Deubach", "Hochwang", "Oxenbronn", "Rieden an der Kötz"],
        "meta": "Zahnarzt für Ichenhausen: SanaDens – Praxis für Zahnmedizin nimmt Neupatienten auf, auch Familien mit Kindern. 185 kostenlose Parkplätze direkt an der Praxis.",
        "hero_text": "Wir nehmen Neupatientinnen und Neupatienten auf, aus Ichenhausen, Autenried, Deubach, Hochwang, Oxenbronn und Rieden an der Kötz ebenso wie aus der ganzen Umgebung. Unsere Praxis im Gesundheitszentrum Jettingen-Scheppach erreichen Sie bequem über die Landstraße, mit 185 kostenlosen Parkplätzen direkt am Haus.",
        "hero_src": ("1769f150-image.jpg", None),
        "hero_slug": "zahnarztpraxis-ichenhausen-jettingen-scheppach-behandlungszimmer",
        "hero_alt": "Helles Behandlungszimmer der Zahnarztpraxis SanaDens in Jettingen-Scheppach, Zahnarzt für Patienten aus Ichenhausen",
        "services_intro": "Für Familien aus Ichenhausen bieten wir alles unter einem Dach: von der Kinderzahnheilkunde über die professionelle Zahnreinigung bis zum Zahnersatz in einer Sitzung, in unserer Praxis in Jettingen-Scheppach.",
        "svc_src": ("38a15f9e-image.jpg", 120),
        "svc_slug": "kinderzahnarzt-ichenhausen-alexander-eurich-sanadens",
        "svc_alt": "Zahnarzt Alexander Eurich zeigt einem Kind das richtige Zähneputzen, Kinderzahnheilkunde für Familien aus Ichenhausen",
        "svc_title": "Zahnarzt Alexander Eurich – Kinderzahnheilkunde bei SanaDens",
        "caption": ("SanaDens – Alexander Eurich", "Zahnarzt, Inhaber"),
        "faq_area": "Viele unserer Patientinnen und Patienten kommen aus Ichenhausen und den Stadtteilen Autenried, Deubach, Hochwang, Oxenbronn und Rieden an der Kötz. Über die Landstraße erreichen Sie unsere Praxis in Jettingen-Scheppach schnell, direkt am Haus stehen 185 kostenlose Parkplätze bereit. Auch aus Burgau, Günzburg, Krumbach und Zusmarshausen kommen viele Patientinnen und Patienten zu uns, ebenso aus dem weiteren Raum zwischen Ulm und Augsburg.",
        "contact": "Von Ichenhausen aus erreichen Sie unsere Praxis bequem über die Landstraße, direkt am Gesundheitszentrum stehen 185 kostenlose Parkplätze bereit.",
    },
    "krumbach": {
        "name": "Krumbach",
        "ortsteile": ["Attenhausen", "Billenhausen", "Edenhausen", "Hohenraunau", "Niederraunau"],
        "nachbarorte": ["Thannhausen", "Neuburg an der Kammel", "Ursberg"],
        "meta": "Zahnarzt für Krumbach: SanaDens – Praxis für Zahnmedizin nimmt Neupatienten auf und nimmt sich Zeit, auch für Angstpatienten. 185 kostenlose Parkplätze.",
        "hero_text": "Wir nehmen Neupatientinnen und Neupatienten auf, aus Krumbach, Attenhausen, Billenhausen, Edenhausen, Hohenraunau, Niederraunau, Thannhausen, Neuburg an der Kammel und Ursberg ebenso wie aus der ganzen Umgebung. Unsere Praxis im Gesundheitszentrum Jettingen-Scheppach erreichen Sie bequem über die Landstraße, mit 185 kostenlosen Parkplätzen direkt am Haus.",
        "hero_src": ("20b2714d-image.jpg", None),
        "hero_slug": "zahnarztpraxis-krumbach-jettingen-scheppach-praxisflur",
        "hero_alt": "Praxisflur mit Blick ins Behandlungszimmer der Zahnarztpraxis SanaDens, Zahnarzt für Patienten aus Krumbach",
        "services_intro": "Von der einfühlsamen Behandlung für Angstpatienten bis zum Zahnersatz in einer Sitzung: Für Patientinnen und Patienten aus Krumbach bietet unsere Praxis in Jettingen-Scheppach ein breites Spektrum moderner Zahnmedizin unter einem Dach.",
        "svc_src": ("d29e45f1-image.jpg", 300),
        "svc_slug": "angstpatienten-krumbach-zahnarztpraxis-sanadens",
        "svc_alt": "Mitarbeiterin der Zahnarztpraxis SanaDens im ruhigen Gespräch mit einer Patientin im Behandlungsstuhl, einfühlsame Zahnmedizin für Patienten aus Krumbach",
        "svc_title": "Zeit für Ihre Fragen – das Team von SanaDens",
        "caption": ("Zeit für Ihre Fragen", "Das Team von SanaDens"),
        "faq_area": "Viele unserer Patientinnen und Patienten kommen aus Krumbach und den Stadtteilen Attenhausen, Billenhausen, Edenhausen, Hohenraunau und Niederraunau sowie aus den Nachbarorten Thannhausen, Neuburg an der Kammel und Ursberg. Über die Landstraße erreichen Sie unsere Praxis in Jettingen-Scheppach gut, direkt am Haus stehen 185 kostenlose Parkplätze bereit. Auch aus Burgau, Günzburg, Ichenhausen und Zusmarshausen kommen viele Patientinnen und Patienten zu uns, ebenso aus dem weiteren Raum zwischen Ulm und Augsburg.",
        "contact": "Aus Krumbach erreichen Sie unsere Praxis bequem über die Landstraße, direkt am Gesundheitszentrum stehen 185 kostenlose Parkplätze bereit.",
    },
    "zusmarshausen": {
        "name": "Zusmarshausen",
        "ortsteile": ["Gabelbach", "Steinekirch", "Streitheim", "Wollbach", "Wörleschwang"],
        "meta": "Zahnarzt für Zusmarshausen: SanaDens – Praxis für Zahnmedizin nimmt Neupatienten auf. Über die A8 schnell erreichbar, 185 kostenlose Parkplätze am Haus.",
        "hero_text": "Wir nehmen Neupatientinnen und Neupatienten auf, aus Zusmarshausen, Gabelbach, Steinekirch, Streitheim, Wollbach und Wörleschwang ebenso wie aus dem westlichen Landkreis Augsburg. Unsere Praxis im Gesundheitszentrum Jettingen-Scheppach erreichen Sie über die A8 bis zur Ausfahrt 69 Burgau/Jettingen-Scheppach, mit 185 kostenlosen Parkplätzen direkt am Haus.",
        "hero_src": ("92353287-image.jpg", None),
        "hero_slug": "zahnarztpraxis-zusmarshausen-jettingen-scheppach-empfang",
        "hero_alt": "Empfangsbereich der Zahnarztpraxis SanaDens im Gesundheitszentrum Jettingen-Scheppach, über die A8 schnell erreichbar aus Zusmarshausen",
        "services_intro": "Ob Implantat, Zahnersatz in einer Sitzung oder professionelle Zahnreinigung: Patientinnen und Patienten aus Zusmarshausen und dem westlichen Landkreis Augsburg finden in unserer Praxis in Jettingen-Scheppach ein breites Spektrum moderner Zahnmedizin unter einem Dach.",
        "svc_src": ("f512891d-image.jpg", 330),
        "svc_slug": "implantate-zahnersatz-zusmarshausen-beratung-sanadens",
        "svc_alt": "Zahnmodelle mit Implantaten und Zahnersatz bei der Beratung in der Zahnarztpraxis SanaDens, Zahnarzt für Patienten aus Zusmarshausen",
        "svc_title": "Beratung zu Implantaten und Zahnersatz am Modell",
        "caption": ("Beratung am Modell", "Implantate und Zahnersatz"),
        "faq_area": "Viele unserer Patientinnen und Patienten kommen aus Zusmarshausen und Ortsteilen wie Gabelbach, Steinekirch, Streitheim, Wollbach und Wörleschwang. Über die A8 in Richtung Ulm sind Sie bis zur " + A8 + " schnell bei uns, direkt am Haus stehen 185 kostenlose Parkplätze bereit. Auch aus Burgau, Günzburg, Ichenhausen und Krumbach kommen viele Patientinnen und Patienten zu uns, ebenso aus dem weiteren Raum zwischen Ulm und Augsburg.",
        "contact": "Von Zusmarshausen aus erreichen Sie unsere Praxis bequem über die A8 in Richtung Ulm: Fahren Sie bis zur Ausfahrt 69 Burgau/Jettingen-Scheppach, direkt am Gesundheitszentrum stehen 185 kostenlose Parkplätze bereit.",
    },
}


def sub1(pattern, repl, s, flags=re.S):
    """Genau eine Ersetzung, sonst Abbruch (schützt vor stillen Fehlern)."""
    new, n = re.subn(pattern, lambda m: repl, s, count=1, flags=flags)
    if n != 1:
        raise SystemExit(f"Muster nicht gefunden: {pattern[:80]}")
    return new


def faq_jsonld(page):
    """FAQ-JSON-LD aus dem sichtbaren FAQ-HTML neu erzeugen."""
    items = re.findall(r'<details class="faq-item"[^>]*>\s*<summary><h3>(.*?)</h3>.*?<div class="faq-answer">(.*?)</div>', page, re.S)
    ents = []
    for q, a in items:
        a = re.sub(r"</p>\s*<p>", " ", a)
        a = re.sub(r":\s*<br\s*/?>", ": ", a)
        a = re.sub(r"<br\s*/?>", ", ", a)
        a = html.unescape(re.sub(r"<[^>]+>", "", a))
        a = re.sub(r"\s+", " ", a).strip()
        ents.append({"@type": "Question", "name": html.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": a}})
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ents}
    block = json.dumps(ld, ensure_ascii=False, indent=2)
    return re.sub(r'(<script type="application/ld\+json" id="faq-ld">\n).*?(\n  </script>)',
                  lambda m: m.group(1) + block + m.group(2), page, count=1, flags=re.S)


def apply_local(p, slug):
    """Schwerpunkt-Abschnitt, Lage, Verkehrsanbindung und Zusatzfrage pro Ort."""
    c = CONTENT[slug]
    sec = focus_section(c)
    if '<section class="focus"' in p:
        p = sub1(r'<section class="focus".*?</section>', sec, p)
    else:
        p = sub1(r'(?=<section class="reviews")', sec + "\n\n    ", p)
    fq = extra_faq(c)
    if 'id="faq-ort"' in p:
        p = sub1(r'<details class="faq-item" name="faq" id="faq-ort">.*?</details>', fq, p)
    else:
        p = sub1(r'(?=<details class="faq-item" name="faq">\s*<summary><h3>Ich habe Angst)', fq + "\n        ", p)
    p, k = re.subn(r'(Wo befindet sich die Praxis\?</h3>.*?<div class="faq-answer"><p>).*?(</p>)',
                   lambda m: m.group(1) + c["lage"] + m.group(2), p, count=1, flags=re.S)
    assert k == 1
    p, k = re.subn(r'(Wie ist die Verkehrsanbindung\?</h3>.*?<div class="faq-answer"><p>).*?(</p>)',
                   lambda m: m.group(1) + c["verkehr"] + m.group(2), p, count=1, flags=re.S)
    assert k == 1
    return p


def make_images(slug, cfg):
    out = ROOT / DIR(slug) / "img"
    out.mkdir(parents=True, exist_ok=True)
    (out / ".gitkeep").unlink(missing_ok=True)
    if SRC_IMG is None:
        return
    # Hero
    src = Image.open(SRC_IMG / cfg["hero_src"][0]).convert("RGB")
    widths = [w for w in (800, 1400, 1920) if w <= src.width] or [src.width]
    if src.width < 1400:
        widths = [800, src.width]
    for w in widths:
        r = src.resize((w, round(src.height * w / src.width)), Image.LANCZOS)
        r.save(out / f"{cfg['hero_slug']}-{w}.webp", "WEBP", quality=72 if w < 1400 else 64, method=6)
    og = src.resize((1200, round(src.height * 1200 / src.width)), Image.LANCZOS)
    top = max(0, (og.height - 630) // 2)
    og.crop((0, top, 1200, top + 630)).save(out / f"{cfg['hero_slug']}-og.jpg", "JPEG", quality=80, optimize=True, progressive=True)
    cfg["_hero_widths"] = widths
    cfg["_hero_h"] = round(src.height * max(widths) / src.width)
    # Leistungsbild 4:5
    s2 = Image.open(SRC_IMG / cfg["svc_src"][0]).convert("RGB")
    x = cfg["svc_src"][1]
    c = s2.crop((x, 0, x + round(s2.height * 0.8), s2.height))
    for w in (400, 560, 720):
        c.resize((w, round(w * 1.25)), Image.LANCZOS).save(out / f"{cfg['svc_slug']}-{w}.webp", "WEBP", quality=76, method=6)


def build(slug, cfg):
    n = cfg["name"]
    p = apply_local(TEMPLATE, slug)
    title = f"Zahnarzt {n} – SanaDens Praxis für Zahnmedizin"
    url = f"https://sanadens.de/{DIR(slug)}/"
    hero = cfg["hero_slug"]
    widths = cfg.get("_hero_widths", [800, 1400, 1920])
    srcset = ", ".join(f"img/{hero}-{w}.webp {w}w" for w in widths)
    mid = widths[1] if len(widths) > 2 else widths[-1]

    # Kopf
    p = sub1(r"<title>.*?</title>", f"<title>{title}</title>", p)
    p = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"', lambda m: m.group(1) + cfg["meta"] + '"', p)
    p = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">', p)
    p = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', p)
    p = sub1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', p)
    p = re.sub(r'("@id": |"url": )"https://sanadens\.de/zahnarzt-burgau/', lambda m: m.group(1) + '"' + url, p)
    p = re.sub(r'https://sanadens\.de/zahnarzt-burgau/img/[^"]+-og\.jpg', f"https://sanadens.de/{DIR(slug)}/img/{hero}-og.jpg", p)
    p = sub1(r'<meta property="og:image:alt" content="[^"]*">', f'<meta property="og:image:alt" content="{cfg["hero_alt"]}">', p)
    p = sub1(r'<link rel="preload" as="image" imagesrcset="[^"]*"', f'<link rel="preload" as="image" imagesrcset="{srcset}"', p)

    # Strukturierte Daten: Einzugsgebiet
    m = re.search(r'(<script type="application/ld\+json" id="praxis-ld">\n)(.*?)(\n  </script>)', p, re.S)
    ld = json.loads(m.group(2))
    ld["areaServed"] = [{"@type": "City", "name": n}] + [{"@type": "Place", "name": o} for o in cfg["ortsteile"]] + [{"@type": "City", "name": o} for o in cfg.get("nachbarorte", [])]
    p = p[:m.start(2)] + json.dumps(ld, ensure_ascii=False, indent=2) + p[m.end(2):]

    # Hero
    hh = cfg.get("_hero_h", 1080)
    p = sub1(r'<img class="hero-img"[^>]*>',
             f'<img class="hero-img" src="img/{hero}-{mid}.webp" srcset="{srcset}" sizes="100vw" width="{max(widths)}" height="{hh}" fetchpriority="high" alt="{cfg["hero_alt"]}" title="SanaDens – Ihre Zahnarztpraxis für {n} und Umgebung">', p)
    p = sub1(r'<span class="h1-sub">[^<]*</span>', f'<span class="h1-sub">Zahnärztliche Versorgung für {n} und Umgebung</span>', p)
    p = sub1(r'<p class="hero-text">[^<]*</p>', f'<p class="hero-text">{cfg["hero_text"]}</p>', p)

    # Leistungen
    p = sub1(r'<h2 id="services-title">[^<]*</h2>', f'<h2 id="services-title">Moderne Zahnmedizin für {n} und Umgebung</h2>', p)
    p = sub1(r'<p class="services-intro">[^<]*</p>', f'<p class="services-intro">{cfg["services_intro"]}</p>', p)
    sv = cfg["svc_slug"]
    p = sub1(r'(<figure class="services-img">\s*)<img[^>]*>',
             f'<figure class="services-img">\n          <img src="img/{sv}-720.webp" srcset="img/{sv}-400.webp 400w, img/{sv}-560.webp 560w, img/{sv}-720.webp 720w" sizes="(max-width: 760px) calc(100vw - 40px), (max-width: 1024px) 520px, 34vw" width="720" height="900" loading="lazy" decoding="async" alt="{cfg["svc_alt"]}" title="{cfg["svc_title"]}">', p)
    p = sub1(r'<figcaption>.*?</figcaption>', f'<figcaption><span class="cap-name">{cfg["caption"][0]}</span><span class="cap-role">{cfg["caption"][1]}</span></figcaption>', p)

    # FAQ
    p = p.replace("Patientinnen und Patienten aus Burgau und Umgebung.</p>", f"Patientinnen und Patienten aus {n} und Umgebung.</p>")
    p = p.replace("auf, auch aus Burgau und Umgebung.", f"auf, auch aus {n} und Umgebung.")
    p, k = re.subn(r'(In welchem Einzugsgebiet behandelt ihr Patienten\?</h3>.*?<div class="faq-answer"><p>)[^<]*(</p>)',
                   lambda mm: mm.group(1) + cfg["faq_area"] + mm.group(2), p, count=1, flags=re.S)
    assert k == 1, "FAQ Einzugsgebiet nicht gefunden"
    p = p.replace("Wenn Sie aus Burgau oder Umgebung kommen", f"Wenn Sie aus {n} oder Umgebung kommen")

    # Kontakt
    p = sub1(r"<p>Von Burgau aus erreichen Sie unsere Praxis[^<]*</p>", f"<p>{cfg['contact']}</p>", p)

    # Footer: aktuelle Seite
    p = p.replace(' aria-current="page">', ">")
    p = p.replace(f'<li><a href="{url}">', f'<li><a href="{url}" aria-current="page">')

    p = faq_jsonld(p)

    # Kontrolle: Burgau darf nur noch in festen Bezügen vorkommen
    rest = [l for l in re.findall(r"[^\n]*Burgau[^\n]*", p)
            if not re.search(r"Ausfahrt 69|A8-Ausfahrt|Zahnarzt für Burgau</a>|Nähe von Burgau|aus Burgau, |Burgau, Günzburg|Burgau, Ichenhausen", l)]
    if rest:
        raise SystemExit(f"{slug}: unerwartete Burgau-Erwähnungen:\n" + "\n".join(rest))

    (ROOT / DIR(slug) / "index.html").write_text(p, encoding="utf-8")
    print(f"{slug}: ok")


if __name__ == "__main__":
    # Burgau: nur FAQ-JSON-LD mit dem sichtbaren Text abgleichen
    TEMPLATE = faq_jsonld(apply_local(TEMPLATE, "burgau"))
    (ROOT / "zahnarzt-burgau/index.html").write_text(TEMPLATE, encoding="utf-8")
    for slug, cfg in ORTE.items():
        make_images(slug, cfg)
        build(slug, cfg)
