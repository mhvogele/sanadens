# lp-api – Google-Bewertungen

`google-reviews.php` holt über die **Places API (New)** Gesamtnote, Anzahl und bis zu 5 Bewertungen
(Google wählt sie nach Relevanz aus), speichert sie 24 h in `cache/` und gibt sie als JSON aus.
Die Landingpages und WordPress laden nur diese Datei vom eigenen Server – kein Google-Skript im Browser.

## Einrichtung
1. In der Google Cloud Console „Places API (New)“ aktivieren, API-Key anlegen,
   auf diese API und die IP-Adresse des Webservers beschränken.
2. Place ID von SanaDens ermitteln.
3. `config.sample.php` nach `config.php` kopieren und beides eintragen (`config.php` ist in `.gitignore`).
4. Ordner `lp-api/` liegt in `zahnarzt/` (mit hochladen), `cache/` muss für PHP beschreibbar sein.
5. Test: `https://sanadens.de/zahnarzt/lp-api/google-reviews.php` muss JSON liefern.

## In WordPress nutzen
Den Abschnitt `<section class="reviews" data-reviews-src="../lp-api/google-reviews.php">…</section>`
aus `zahnarzt/burgau/index.html` in einen Block „Individuelles HTML“ kopieren und `zahnarzt/lp-assets/css/style.css`
sowie `zahnarzt/lp-assets/js/main.js` einbinden (oder nur die Abschnitte „Google-Bewertungen“ daraus übernehmen).

## Musterdaten (solange nicht eingerichtet)
Fehlt `config.php` oder enthält sie noch Platzhalter, liefert `google-reviews.php` den Inhalt von
`sample-reviews.json` (markiert mit `"sample": true`) statt eines Fehlers. `main.js` zeigt diese
Musterdaten nur außerhalb von sanadens.de an (Namen „Muster A.“ usw., Texte beginnen mit „Musterbewertung:“).
Auf der Live-Domain wird der Bewertungsabschnitt stattdessen ausgeblendet, damit nie erfundene
Bewertungen öffentlich erscheinen.

## Hinweise
- Texte nicht kürzen oder verändern, Quelle „Google“ und Autorennamen mit Link sichtbar lassen.
- Profilbilder der Verfasser werden bewusst nicht geladen (wären Anfragen an Google-Server).
- Nutzungsbedingungen der Places API zum Zwischenspeichern vor dem Livegang prüfen.
