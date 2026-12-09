# Sanadens – Lokale Landingpages

Fünf Landingpages, eine pro Ort. Gemeinsame Technik, eigenständige Inhalte.

| Ort | Ordner |
|---|---|
| Burgau | `zahnarzt/burgau/` |
| Krumbach | `zahnarzt/krumbach/` |
| Ichenhausen | `zahnarzt/ichenhausen/` |
| Günzburg | `zahnarzt/guenzburg/` |
| Zusmarshausen | `zahnarzt/zusmarshausen/` |

## Struktur

Alles, was auf den Server kommt, liegt in **einem Ordner `zahnarzt/`**:

- `zahnarzt/lp-assets/` – gemeinsames CSS, JS, Fonts und Bilder für alle Seiten
- `zahnarzt/<ort>/index.html` – die Landingpage des Ortes
- `zahnarzt/<ort>/img/` – ortsspezifische Bilder
- `zahnarzt/lp-api/` – Google-Bewertungen (PHP)
- `zahnarzt/lp-sitemap.xml` – Sitemap der Landingpages

Nicht auf den Server: `tools/`, `README.md`, `BEST-PRACTICES.md`.

## Einbindung in WordPress

Der Ordner `zahnarzt/` wird komplett in den Webroot der Sanadens-WordPress-Seite gelegt. Die Seiten sind dann unter `https://sanadens.de/zahnarzt/burgau/` usw. erreichbar. Details siehe [BEST-PRACTICES.md](BEST-PRACTICES.md#1-einbindung-in-wordpress).

## Arbeitsweise mit Git

- `dev` ist der Arbeitsbranch. Alle Änderungen werden direkt dort committet und gepusht.
- `main` ist der freigegebene Stand. Nur nach Abnahme wird `dev` in `main` gemergt, und nur `main` wird auf den Server deployt.
- Vorschau des aktuellen Arbeitsstands: https://raw.githack.com/mhvogele/sanadens/dev/zahnarzt/burgau/index.html (Ortsordner im Link austauschen)

## SEO-Hinweis

Ausführliche Regeln und die Checkliste vor dem Merge: [BEST-PRACTICES.md](BEST-PRACTICES.md).


Jede Seite braucht eigenständigen Text, Title und Meta-Description sowie echte lokale Bezüge. Nur den Ortsnamen auszutauschen reicht nicht (Gefahr: Doorway Pages / Duplicate Content).
