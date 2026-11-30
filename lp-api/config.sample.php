<?php
// Kopieren nach config.php (wird nicht in Git eingecheckt) und ausfüllen.
return [
    // API-Key aus der Google Cloud Console, beschränkt auf "Places API (New)"
    // und auf die IP-Adresse des Webservers.
    'api_key'   => 'HIER_API_KEY',
    // Place ID von SanaDens, z. B. über https://developers.google.com/maps/documentation/places/web-service/place-id
    'place_id'  => 'HIER_PLACE_ID',
    // Zwischenspeicher in Sekunden (86400 = 1 Tag)
    'cache_ttl' => 86400,
];
