<?php
/**
 * SanaDens – Google-Bewertungen über die Places API (New)
 *
 * Holt Gesamtnote, Anzahl und bis zu 5 Bewertungen (Google liefert sie nach Relevanz),
 * speichert das Ergebnis 24 h zwischen und gibt es als JSON aus.
 * Die Landingpages und WordPress laden nur diese Datei vom eigenen Server:
 * kein Google-Skript im Browser, keine IP-Weitergabe an Google beim Seitenbesuch.
 *
 * Einrichtung: config.sample.php nach config.php kopieren und API-Key + Place ID eintragen.
 */
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');

// Noch nicht eingerichtet (config.php fehlt oder enthält Platzhalter) → Musterdaten statt Fehler.
// Die Musterdaten sind mit "sample": true markiert; main.js zeigt sie nur außerhalb der Live-Domain
// und dann mit sichtbarem Hinweis an, auf sanadens.de wird der Abschnitt stattdessen ausgeblendet.
$cfgFile = __DIR__ . '/config.php';
$cfg     = is_file($cfgFile) ? require $cfgFile : [];
if (empty($cfg['api_key']) || empty($cfg['place_id'])
    || str_starts_with((string)$cfg['api_key'], 'HIER_') || str_starts_with((string)$cfg['place_id'], 'HIER_')) {
    header('Cache-Control: no-store');
    echo (string)file_get_contents(__DIR__ . '/sample-reviews.json');
    exit;
}

$cacheFile = __DIR__ . '/cache/google-reviews.json';
$ttl       = (int)($cfg['cache_ttl'] ?? 86400);

function send(string $json, int $maxAge = 3600): void {
    header('Cache-Control: public, max-age=' . $maxAge);
    echo $json;
    exit;
}

// 1) Frischer Cache vorhanden → direkt ausliefern
if (is_file($cacheFile) && time() - filemtime($cacheFile) < $ttl) {
    send((string)file_get_contents($cacheFile));
}

// 2) Place Details (New) abrufen – nur die benötigten Felder (Field Mask hält die Kosten niedrig)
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

// 3) Fehler → letzten Stand aus dem Cache nehmen, sonst leere Antwort
if (!is_array($data) || isset($data['error'])) {
    if (is_file($cacheFile)) {
        send((string)file_get_contents($cacheFile), 600);
    }
    http_response_code(503);
    send('{"error":"unavailable"}', 60);
}

// 4) Auf das Nötige reduzieren. Texte werden nicht verändert (Vorgabe von Google).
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

$out = json_encode([
    'rating'  => $data['rating'] ?? null,
    'count'   => $data['userRatingCount'] ?? 0,
    'mapsUri' => $data['googleMapsUri'] ?? '',
    'reviews' => array_slice($reviews, 0, 5),
    'fetched' => gmdate('c'),
], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);

if (!is_dir(dirname($cacheFile))) {
    @mkdir(dirname($cacheFile), 0755, true);
}
@file_put_contents($cacheFile, (string)$out, LOCK_EX);

send((string)$out);
