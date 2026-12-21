<?php
/**
 * SanaDens – Google-Bewertungen über die Places API (New)
 *
 * Holt Gesamtnote, Anzahl und bis zu 5 Bewertungen (Google liefert sie nach Relevanz)
 * bei jeder Anfrage live und gibt sie als JSON aus.
 * Bewusst KEIN Zwischenspeicher: Die EWR-Bedingungen der Places API erlauben das Speichern nur
 * für Koordinaten, nicht für Bewertungen. Die Kosten begrenzt das Tageslimit in der
 * Google Cloud Console, main.js fragt außerdem erst beim Scrollen zum Abschnitt an.
 * Die Landingpages und WordPress laden nur diese Datei vom eigenen Server:
 * kein Google-Skript im Browser, keine IP-Weitergabe an Google beim Seitenbesuch.
 *
 * Einrichtung: config.sample.php nach config.php kopieren und API-Key + Place ID eintragen.
 */
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
header('Cache-Control: no-store');

// Noch nicht eingerichtet (config.php fehlt oder enthält Platzhalter) → Musterdaten statt Fehler.
// Die Musterdaten sind mit "sample": true markiert; main.js zeigt sie nur außerhalb der Live-Domain
// und dann mit sichtbarem Hinweis an, auf sanadens.de wird der Abschnitt stattdessen ausgeblendet.
$cfgFile = __DIR__ . '/config.php';
$cfg     = is_file($cfgFile) ? require $cfgFile : [];
if (empty($cfg['api_key']) || empty($cfg['place_id'])
    || str_starts_with((string)$cfg['api_key'], 'HIER_') || str_starts_with((string)$cfg['place_id'], 'HIER_')) {
    echo (string)file_get_contents(__DIR__ . '/sample-reviews.json');
    exit;
}

// 1) Place Details (New) abrufen – nur die benötigten Felder (Field Mask hält die Kosten niedrig)
$url = 'https://places.googleapis.com/v1/places/' . rawurlencode($cfg['place_id'])
     . '?languageCode=de&regionCode=DE';
$headers = [
    'X-Goog-Api-Key: ' . $cfg['api_key'],
    'X-Goog-FieldMask: rating,userRatingCount,googleMapsUri,reviews',
];

$raw = false;
if (function_exists('curl_init')) {
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_HTTPHEADER     => $headers,
        CURLOPT_TIMEOUT        => 8,
    ]);
    $raw = curl_exec($ch);
    curl_close($ch);
} else {
    $ctx = stream_context_create(['http' => [
        'method' => 'GET', 'header' => implode("\r\n", $headers), 'timeout' => 8, 'ignore_errors' => true,
    ]]);
    $raw = @file_get_contents($url, false, $ctx);
}

$data = $raw ? json_decode((string)$raw, true) : null;

// 2) Google nicht erreichbar, Tageslimit erreicht oder Key ungültig → 503.
//    main.js zeigt dann nur Überschrift und Link zu Google. Der Grund steht im Fehlerprotokoll des Servers.
if (!is_array($data) || isset($data['error'])) {
    error_log('SanaDens google-reviews: ' . ($data['error']['status'] ?? 'keine Antwort von Google'));
    http_response_code(503);
    echo '{"error":"unavailable"}';
    exit;
}

// 3) Auf das Nötige reduzieren. Texte werden nicht verändert (Vorgabe von Google).
$reviews = array_map(static fn(array $r): array => [
    'author'    => $r['authorAttribution']['displayName'] ?? '',
    'authorUri' => $r['authorAttribution']['uri'] ?? '',
    'rating'    => (int)($r['rating'] ?? 0),
    'text'      => $r['text']['text'] ?? ($r['originalText']['text'] ?? ''),
    'time'      => $r['publishTime'] ?? '',
    'relative'  => $r['relativePublishTimeDescription'] ?? '',
], $data['reviews'] ?? []);

// Neueste zuerst anzeigen (Google wählt die 5 nach Relevanz aus)
usort($reviews, static fn(array $a, array $b): int => strcmp($b['time'], $a['time']));

echo json_encode([
    'rating'  => $data['rating'] ?? null,
    'count'   => $data['userRatingCount'] ?? 0,
    'mapsUri' => $data['googleMapsUri'] ?? '',
    'reviews' => array_slice($reviews, 0, 5),
], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
