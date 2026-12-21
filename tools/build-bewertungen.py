#!/usr/bin/env python3
"""
Schreibt die fest eingetragenen Bewertungen aus tools/bewertungen.json in den Abschnitt
"Bewertungen" aller Seiten (fünf Ortsseiten und Neupatienten).

Nur echte Bewertungen im Originalwortlaut eintragen, nichts kürzen oder umformulieren.
Ohne Einträge zeigt der Abschnitt nur Überschrift und Link zu Google.

bewertungen.json:
  stand        "Dezember 2026" (Pflicht, sobald Bewertungen, Note oder Anzahl eingetragen sind)
  note/anzahl  optional, z. B. 4.8 und 87 (beide zusammen oder beide null)
  bewertungen  Liste aus {"name": "...", "sterne": 5, "datum": "November 2026", "text": "..."}

Die Live-Anbindung an Google liegt im Branch feature/google-bewertungen-api.

Aufruf:  python3 tools/build-bewertungen.py
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPRITE = "../lp-assets/img/sprite.svg"
d = json.loads((ROOT / "tools/bewertungen.json").read_text(encoding="utf-8"))
items, note, anzahl, stand = d["bewertungen"], d["note"], d["anzahl"], d["stand"]

if (note is None) != (anzahl is None):
    sys.exit("note und anzahl bitte beide eintragen oder beide auf null lassen")
if (items or note is not None) and not stand:
    sys.exit('Bitte "stand" eintragen, z. B. "Dezember 2026"')
for i in items:
    if not (i["name"].strip() and i["text"].strip() and i["sterne"] in (1, 2, 3, 4, 5)):
        sys.exit(f"Unvollständiger Eintrag: {i}")


def esc(t):
    return html.escape(t.strip(), quote=True)


def stars(n):
    return "".join(f'<svg aria-hidden="true"><use href="{SPRITE}#{"i-star" if k < round(n) else "i-star-o"}"/></svg>' for k in range(5))


def card(i):
    datum = f'<p class="review-date">{esc(i["datum"])}</p>' if i.get("datum") else ""
    return f"""
          <li class="review">
            <div class="review-head"><span class="review-avatar" aria-hidden="true">{esc(i["name"])[0].upper()}</span>
              <div><p class="review-author">{esc(i["name"])}</p>{datum}</div></div>
            <p class="stars" role="img" aria-label="{i["sterne"]} von 5 Sternen">{stars(i["sterne"])}</p>
            <p class="review-text">{esc(i["text"])}</p>
          </li>"""


score = "" if note is None else f"""
          <p class="reviews-score">
            <span class="score-num">{f"{note:.1f}".replace(".", ",")}</span>
            <span class="stars" aria-hidden="true">{stars(note)}</span>
            <span class="score-count">von 5 Sternen aus {anzahl} Bewertungen auf Google (Stand {esc(stand)})</span>
          </p>"""
liste = "" if not items else f"""
        <ul class="reviews-list{f' is-{len(items)}' if len(items) in (5, 6) else ''}">{"".join(card(i) for i in items)}
        </ul>"""
quelle = "" if not items else f"""
          <p class="reviews-source">Quelle: Google. Von uns ausgewählte Bewertungen, Stand {esc(stand)}.</p>"""


def fill(sec):
    sec = sec.replace(' data-reviews-src="/lp-api/google-reviews.php"', "")
    sec = re.sub(r'\n *<p class="reviews-score".*?(?:</span>)\s*</p>', "", sec, flags=re.S)
    sec = re.sub(r'\n *<ul class="reviews-list.*?</ul>', "", sec, flags=re.S)
    sec = re.sub(r'\n *<p class="reviews-source".*?</p>', "", sec, flags=re.S)
    sec, a = re.subn(r'(</h2>\n *</div>)(\n *</div>)', lambda m: m[1] + score + m[2] + liste, sec, count=1)
    sec, b = re.subn(r'(<div class="reviews-foot">)', lambda m: m[1] + quelle, sec, count=1)
    assert a == b == 1, "Aufbau des Abschnitts hat sich geändert"
    return sec


for f in sorted(ROOT.glob("zahnarzt-*/index.html")):
    p = f.read_text(encoding="utf-8")
    p, n = re.subn(r'<section class="reviews".*?</section>', lambda m: fill(m[0]), p, flags=re.S)
    assert n == 1, f
    f.write_text(p, encoding="utf-8")
    print("geschrieben:", f.relative_to(ROOT))
# Neupatienten-Seite übernimmt den Abschnitt aus der Burgau-Seite
subprocess.run([sys.executable, str(ROOT / "tools/build-neupatienten.py")], check=True)
print(len(items), "Bewertungen eingetragen")
