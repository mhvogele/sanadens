# lp-api – Google-Bewertungen

`google-reviews.php` holt über die **Places API (New)** Gesamtnote, Anzahl und bis zu 5 Bewertungen
(Google wählt sie nach Relevanz aus) und gibt sie als JSON aus. Die Landingpages und WordPress laden
nur diese Datei vom eigenen Server, es läuft kein Google-Skript im Browser.

## Kein Zwischenspeicher
Die Bewertungen werden bei jeder Anfrage live geholt und nirgends gespeichert. Für Kunden im EWR
erlaubt Google das Zwischenspeichern bei der Places API nur für Koordinaten, nicht für Bewertungen
([Bedingungen, Abschnitt Places API](https://cloud.google.com/terms/maps-platform/eea/maps-service-terms)).
Bitte keinen Cache einbauen und `/lp-api/` auch in CDN und Caching-Plugins ausnehmen.

Damit wenige Abrufe anfallen, startet `main.js` die Anfrage erst kurz bevor der Abschnitt sichtbar wird.

## Einrichtung
1. In der Google Cloud Console ein Projekt mit Abrechnungskonto anlegen (Konto der Praxis) und
   „Places API (New)“ aktivieren.
2. **Tageslimit setzen, bevor der Key auf den Server kommt:** „Places API (New)“ → „Kontingente“ →
   „GetPlaceRequest“ pro Tag auf 30, die übrigen Methoden auf 0. So bleibt es bei höchstens 930 Abrufen
   im Monat und damit unter den 1.000 Gratis-Abrufen. Zusätzlich einen Budget-Alarm anlegen
   (er warnt nur, er stoppt nichts).
3. API-Key anlegen, auf „Places API (New)“ und die IP-Adresse des Webservers beschränken.
4. Place ID von SanaDens ermitteln.
5. Auf dem Server `config.sample.php` nach `config.php` kopieren und beides eintragen
   (`config.php` ist in `.gitignore`, der Key gehört nicht in Git).
6. Ordner `lp-api/` in den Webroot hochladen.
7. Test: `https://sanadens.de/lp-api/google-reviews.php` muss JSON ohne `"sample": true` liefern.
   Jeder Aufruf zählt auf das Tageslimit.

## Was Besucher sehen
| Zustand | Anzeige auf sanadens.de |
|---|---|
| Google liefert Bewertungen | Note, Bewertungen, Quelle, Link |
| Tageslimit erreicht, Google nicht erreichbar, Key ungültig (503) | Überschrift und Link „Alle Bewertungen auf Google“ |
| `config.php` fehlt oder enthält Platzhalter | Abschnitt ausgeblendet |
| `lp-api/` nicht hochgeladen (404) | Abschnitt ausgeblendet |

Den Grund für einen 503 schreibt das Skript ins PHP-Fehlerprotokoll des Servers.

## In WordPress nutzen
Den Abschnitt `<section class="reviews" data-reviews-src="/lp-api/google-reviews.php">…</section>`
aus `zahnarzt-burgau/index.html` in einen Block „Individuelles HTML“ kopieren und `lp-assets/css/style.css`
sowie `lp-assets/js/main.js` einbinden (oder nur die Abschnitte „Google-Bewertungen“ daraus übernehmen).

## Musterdaten (solange nicht eingerichtet)
Ohne ausgefüllte `config.php` liefert `google-reviews.php` den Inhalt von `sample-reviews.json`
(markiert mit `"sample": true`). `main.js` zeigt diese Musterdaten nur außerhalb von sanadens.de an
(Namen „Muster A.“ usw., Texte beginnen mit „Musterbewertung:“), damit nie erfundene Bewertungen
öffentlich erscheinen.

## Hinweise
- Texte nicht kürzen oder verändern, Quelle „Google Maps“ und Autorennamen mit Link sichtbar lassen.
- Bewertungen nicht zusammen mit einer eingebetteten Karte zeigen (EWR-Bedingungen).
- Profilbilder der Verfasser werden bewusst nicht geladen (wären Anfragen an Google-Server).
