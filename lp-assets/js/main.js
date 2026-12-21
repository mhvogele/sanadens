// SanaDens – gemeinsames JavaScript für alle Landingpages
(() => {
  // Pfade relativ zu dieser Datei (lp-assets/js/main.js) auflösen, nicht zur Seite –
  // funktioniert dadurch in jedem Ordner und in jeder Vorschau.
  const BASE = document.currentScript ? document.currentScript.src : location.href;
  const asset = p => new URL(p, BASE).href;
  const body = document.body;
  const burger = document.querySelector('.burger');
  const nav = document.getElementById('hauptnavigation');
  const subToggles = [...document.querySelectorAll('.has-sub > .menu-link')];

  /* Untermenüs: per Klick/Tastatur öffnen (Desktop zusätzlich per Hover via CSS) */
  const closeSubs = except => subToggles.forEach(btn => {
    if (btn === except) return;
    btn.setAttribute('aria-expanded', 'false');
    btn.parentElement.classList.remove('open');
  });
  subToggles.forEach(btn => btn.addEventListener('click', () => {
    const open = btn.getAttribute('aria-expanded') !== 'true';
    closeSubs(btn);
    btn.setAttribute('aria-expanded', String(open));
    btn.parentElement.classList.toggle('open', open);
  }));
  document.addEventListener('click', e => { if (!e.target.closest('.has-sub')) closeSubs(); });

  /* Mobiles Menü */
  const header = document.querySelector('.site-header');
  const setMenu = open => {
    // Topbar aus dem Bild scrollen, damit der Header oben andockt und das Menü den Bildschirm füllt
    if (open && scrollY < header.offsetTop) scrollTo({ top: header.offsetTop, behavior: 'instant' });
    body.classList.toggle('nav-open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Menü schließen' : 'Menü öffnen');
    if (!open) closeSubs();
  };
  burger.addEventListener('click', () => setMenu(!body.classList.contains('nav-open')));
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setMenu(false)));

  /* Escape schließt Untermenü bzw. mobiles Menü */
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    const openSub = subToggles.find(b => b.getAttribute('aria-expanded') === 'true');
    if (openSub) { closeSubs(); openSub.focus(); return; }
    if (body.classList.contains('nav-open')) { setMenu(false); burger.focus(); }
  });

  /* Fokus bleibt im offenen mobilen Menü */
  document.addEventListener('keydown', e => {
    if (e.key !== 'Tab' || !body.classList.contains('nav-open')) return;
    const items = [burger, ...nav.querySelectorAll('a, button')].filter(el => el.offsetParent !== null);
    const first = items[0], last = items[items.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });

  /* FAQ: immer nur eine Antwort offen. Moderne Browser erledigen das über name="faq", das hier ist der Fallback für ältere */
  const faqItems = [...document.querySelectorAll('.faq-item')];
  faqItems.forEach(d => d.addEventListener('toggle', () => {
    if (d.open) faqItems.forEach(o => { if (o !== d && o.open) o.open = false; });
  }));

  /* Google-Bewertungen: Daten vom eigenen Server laden und als Karten ausgeben.
     Ohne JavaScript oder ohne Daten bleibt nur der Link „Alle Bewertungen auf Google“ sichtbar. */
  const rv = document.querySelector('.reviews[data-reviews-src]');
  if (rv) {
    const SPRITE = asset('../img/sprite.svg');
    const esc = t => String(t).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const stars = n => Array.from({ length: 5 }, (_, i) =>
      `<svg aria-hidden="true"><use href="${SPRITE}#${i < Math.round(n) ? 'i-star' : 'i-star-o'}"/></svg>`).join('');
    const fmt = new Intl.NumberFormat('de-DE', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
    const date = iso => { const d = new Date(iso); return isNaN(d) ? '' : d.toLocaleDateString('de-DE', { month: 'long', year: 'numeric' }); };
    /* Musterdaten (noch keine Google-Anbindung): nie auf der Live-Domain zeigen, dort Abschnitt ausblenden.
       In Vorschau/Test werden sie mit deutlichem Hinweis angezeigt. */
    const LIVE = /(^|\.)sanadens\.de$/.test(location.hostname);
    const SAMPLE = asset('../../lp-api/sample-reviews.json');
    const getJson = u => fetch(u, { headers: { Accept: 'application/json' } }).then(r => (r.ok ? r.json() : Promise.reject(r.status)));
    getJson(rv.dataset.reviewsSrc)
      .catch(() => (LIVE ? Promise.reject() : getJson(SAMPLE)))
      .then(d => {
        if (!d || !Array.isArray(d.reviews)) return;
        if (d.sample && LIVE) { rv.hidden = true; return; }
        if (d.rating) {
          const sc = rv.querySelector('.reviews-score');
          sc.querySelector('.score-num').textContent = fmt.format(d.rating);
          sc.querySelector('.stars').innerHTML = stars(d.rating);
          sc.querySelector('.score-count').textContent = d.sample ? 'von 5 Sternen (Musterwert)' : `von 5 Sternen aus ${d.count} Bewertungen auf Google`;
          sc.hidden = false;
        }
        if (d.mapsUri) rv.querySelector('.reviews-all').href = d.mapsUri;
        const list = rv.querySelector('.reviews-list');
        list.classList.toggle('is-5', d.reviews.length === 5);
        list.innerHTML = d.reviews.map(r => {
          const name = esc(r.author || 'Google-Nutzer');
          const author = r.authorUri ? `<a href="${esc(r.authorUri)}" target="_blank" rel="noopener nofollow">${name}</a>` : name;
          return `<li class="review">
            <div class="review-head"><span class="review-avatar" aria-hidden="true">${esc((r.author || 'G').trim().charAt(0).toUpperCase())}</span>
              <div><p class="review-author">${author}</p><p class="review-date">${esc(date(r.time) || r.relative)}</p></div></div>
            <p class="stars" role="img" aria-label="${r.rating} von 5 Sternen">${stars(r.rating)}</p>
            <p class="review-text">${esc(r.text)}</p>
          </li>`;
        }).join('');
      })
      .catch(() => { if (LIVE) rv.hidden = true; });
  }

  /* Fest eingetragene Bewertungen: „Weiterlesen“ nur dort, wo der Text wirklich eingeklappt ist.
     Es ist immer nur eine Bewertung aufgeklappt. */
  const longTexts = [...document.querySelectorAll('.reviews:not([data-reviews-src]) .review-text')].map(text => {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'review-more';
    const name = text.closest('.review').querySelector('.review-author').textContent;
    const set = open => {
      text.classList.toggle('is-open', open);
      btn.textContent = open ? 'Weniger anzeigen' : 'Weiterlesen';
      btn.setAttribute('aria-expanded', String(open));
      btn.setAttribute('aria-label', `${btn.textContent}: Bewertung von ${name}`);
    };
    set(false);
    btn.addEventListener('click', () => {
      const open = !text.classList.contains('is-open');
      const card = text.closest('.review');
      const top = card.getBoundingClientRect().top;
      if (open) longTexts.forEach(o => { if (o.text !== text) o.set(false); });
      set(open);
      checkTexts();
      // Schließt sich darüber eine Karte, bleibt die angeklickte trotzdem an ihrer Stelle im Bild
      if (open) scrollBy({ top: card.getBoundingClientRect().top - top, behavior: 'instant' });
    });
    text.after(btn);
    return { text, btn, set };
  });
  const checkTexts = () => longTexts.forEach(({ text, btn }) => {
    if (!text.classList.contains('is-open')) btn.hidden = text.scrollHeight <= text.clientHeight + 1;
  });
  if (longTexts.length) {
    checkTexts();
    addEventListener('resize', checkTexts);
    if (document.fonts) document.fonts.ready.then(checkTexts);
  }

  /* Beim Wechsel auf Desktop-Breite mobiles Menü zurücksetzen */
  matchMedia('(min-width: 1025px)').addEventListener('change', e => { if (e.matches) setMenu(false); });
})();
