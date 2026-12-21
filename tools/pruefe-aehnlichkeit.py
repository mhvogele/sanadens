#!/usr/bin/env python3
"""
Misst, wie ähnlich sich die fünf Ortsseiten sind: Anteil gleicher 5-Wort-Folgen im Haupttext
(ohne Header, Footer und Bewertungen), bezogen auf die kürzere der beiden Seiten. Ziel: höchstens 35 %.

Aufruf:  python3 tools/pruefe-aehnlichkeit.py
"""
import html
import itertools
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX = 35


def folgen(f):
    s = re.search(r"<main.*?</main>", f.read_text(encoding="utf-8"), re.S)[0]
    s = re.sub(r'<section class="reviews".*?</section>|<svg.*?</svg>|<!--.*?-->', " ", s, flags=re.S)
    w = re.findall(r"\w+", html.unescape(re.sub(r"<[^>]+>", " ", s)).lower())
    return {tuple(w[i:i + 5]) for i in range(len(w) - 4)}


S = {f.parent.name: folgen(f) for f in sorted(ROOT.glob("zahnarzt-*/index.html"))}
hoch = 0
for a, b in itertools.combinations(S, 2):
    v = 100 * len(S[a] & S[b]) / min(len(S[a]), len(S[b]))
    hoch = max(hoch, v)
    print(f"{a:24} {b:24} {v:5.1f} %")
print(f"Höchster Wert: {hoch:.1f} % (Ziel: höchstens {MAX} %)")
sys.exit(hoch > MAX)
