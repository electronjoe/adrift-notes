(function () {
  'use strict';

  const appEl = document.getElementById('app');
  const navLeftEl = document.getElementById('nav-left');
  const offlineStatusEl = document.getElementById('offline-status');

  let indexCache = null;
  const destinationCache = new Map();

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function renderParagraphs(paragraphs) {
    return paragraphs.map((p) => `<p>${escapeHtml(p)}</p>`).join('');
  }

  function setBackLink(href, label) {
    if (!href) {
      navLeftEl.innerHTML = '';
      return;
    }
    navLeftEl.innerHTML = `
      <a class="back-link" href="${escapeHtml(href)}">
        <span class="back-arrow" aria-hidden="true">&larr;</span>
        <span>${escapeHtml(label)}</span>
      </a>
    `;
  }

  async function fetchJson(url) {
    const res = await fetch(url);
    if (!res.ok) {
      throw new Error(`Could not load ${url} (${res.status})`);
    }
    return res.json();
  }

  async function getIndex() {
    if (!indexCache) {
      indexCache = await fetchJson('./data/index.json');
    }
    return indexCache;
  }

  async function getDestination(slug) {
    if (!destinationCache.has(slug)) {
      const data = await fetchJson(`./data/${encodeURIComponent(slug)}.json`);
      destinationCache.set(slug, data);
    }
    return destinationCache.get(slug);
  }

  function parseRoute() {
    const raw = window.location.hash.replace(/^#\/?/, '').trim();
    if (!raw) return [];
    return raw.split('/').filter(Boolean).map(decodeURIComponent);
  }

  async function renderHome() {
    const index = await getIndex();
    document.title = 'Adrift Notes — Field Guides to Read Aloud';
    setBackLink(null);

    const cards = index.destinations.map((dest) => `
      <a class="card" href="#/${encodeURIComponent(dest.slug)}">
        <div class="card-top">
          <h2 class="card-title">${escapeHtml(dest.name)}</h2>
          <span class="card-badge">${escapeHtml(dest.country)}</span>
        </div>
        <p class="card-desc">${escapeHtml(dest.tagline)}</p>
        <div class="card-foot">
          <span>${dest.stopCount} stops &middot; ${dest.highlightCount} highlights</span>
          <span class="card-arrow" aria-hidden="true">Open &rarr;</span>
        </div>
      </a>
    `).join('');

    appEl.innerHTML = `
      <header class="page-header">
        <p class="kicker">Pocket Field Guides</p>
        <h1 class="page-title">Destinations</h1>
        <p class="page-subtitle">Pick a destination, choose any stop in any order, and tap a highlight when you are ready to read aloud.</p>
      </header>
      <div class="card-list">
        ${cards}
      </div>
    `;
  }

  async function renderDestination(destSlug) {
    const dest = await getDestination(destSlug);
    document.title = `${dest.name} — Adrift Notes`;
    setBackLink('#/', 'Destinations');

    const stopsHtml = dest.stops.map((stop) => {
      const hlLabel = stop.highlights.length === 1 ? '1 highlight' : `${stop.highlights.length} highlights`;
      return `
      <a class="card" href="#/${encodeURIComponent(dest.slug)}/${encodeURIComponent(stop.slug)}">
        <div class="card-top">
          <h2 class="card-title">${escapeHtml(stop.name)}</h2>
          <span class="card-badge">${escapeHtml(stop.duration)}</span>
        </div>
        <p class="card-desc">${escapeHtml(stop.teaser)}</p>
        <div class="card-foot">
          <span>2.5 min overview &middot; ${hlLabel}</span>
          <span class="card-arrow" aria-hidden="true">Read &rarr;</span>
        </div>
      </a>
    `;
    }).join('');

    appEl.innerHTML = `
      <header class="page-header">
        <p class="kicker">${escapeHtml(dest.country)}</p>
        <h1 class="page-title">${escapeHtml(dest.name)}</h1>
        <p class="page-subtitle">${escapeHtml(dest.intro)}</p>
      </header>
      <h2 class="section-label">Itinerary Stops (Any Order)</h2>
      <div class="card-list">
        ${stopsHtml}
      </div>
    `;
  }

  async function renderStop(destSlug, stopSlug) {
    const dest = await getDestination(destSlug);
    const stop = dest.stops.find((s) => s.slug === stopSlug);
    if (!stop) {
      renderNotFound(`Stop not found.`, `#/${encodeURIComponent(dest.slug)}`, dest.name);
      return;
    }

    document.title = `${stop.name} — ${dest.name} — Adrift Notes`;
    setBackLink(`#/${encodeURIComponent(dest.slug)}`, dest.name);

    const highlightsHtml = stop.highlights.map((hl) => `
      <a class="card" href="#/${encodeURIComponent(dest.slug)}/${encodeURIComponent(stop.slug)}/${encodeURIComponent(hl.slug)}">
        <div class="card-top">
          <h3 class="card-title">${escapeHtml(hl.title)}</h3>
          <span class="card-badge">1.5 min</span>
        </div>
        <p class="card-desc">${escapeHtml(hl.teaser)}</p>
        <div class="card-foot">
          <span>${escapeHtml(hl.topics)}</span>
          <span class="card-arrow" aria-hidden="true">Read &rarr;</span>
        </div>
      </a>
    `).join('');

    appEl.innerHTML = `
      <header class="page-header">
        <p class="kicker">${escapeHtml(dest.name)} &middot; ${escapeHtml(stop.duration)}</p>
        <h1 class="page-title">${escapeHtml(stop.name)}</h1>
        <div class="meta-row">
          <span class="meta-pill">2.5 min read-aloud</span>
          <span>${escapeHtml(stop.topics)}</span>
        </div>
      </header>

      <article class="tour-article">
        <div class="prose">
          ${renderParagraphs(stop.overview)}
        </div>
      </article>

      <h2 class="section-label">${stop.highlights.length === 1 ? 'Must-See Highlight' : `Must-See Highlights (${stop.highlights.length})`}</h2>
      <div class="card-list">
        ${highlightsHtml}
      </div>
    `;
  }

  async function renderHighlight(destSlug, stopSlug, hlSlug) {
    const dest = await getDestination(destSlug);
    const stop = dest.stops.find((s) => s.slug === stopSlug);
    if (!stop) {
      renderNotFound('Stop not found.', `#/${encodeURIComponent(dest.slug)}`, dest.name);
      return;
    }

    const idx = stop.highlights.findIndex((h) => h.slug === hlSlug);
    if (idx === -1) {
      renderNotFound(
        'Highlight not found.',
        `#/${encodeURIComponent(dest.slug)}/${encodeURIComponent(stop.slug)}`,
        stop.name
      );
      return;
    }

    const hl = stop.highlights[idx];
    const prev = idx > 0 ? stop.highlights[idx - 1] : null;
    const next = idx < stop.highlights.length - 1 ? stop.highlights[idx + 1] : null;

    document.title = `${hl.title} — ${stop.name} — Adrift Notes`;
    const stopHref = `#/${encodeURIComponent(dest.slug)}/${encodeURIComponent(stop.slug)}`;
    setBackLink(stopHref, stop.name);

    const prevHtml = prev
      ? `<a class="pager-link prev" href="${stopHref}/${encodeURIComponent(prev.slug)}">
           <span class="pager-dir">&larr; Previous</span>
           <span class="pager-title">${escapeHtml(prev.title)}</span>
         </a>`
      : `<span class="pager-spacer"></span>`;

    const nextHtml = next
      ? `<a class="pager-link next" href="${stopHref}/${encodeURIComponent(next.slug)}">
           <span class="pager-dir">Next &rarr;</span>
           <span class="pager-title">${escapeHtml(next.title)}</span>
         </a>`
      : `<span class="pager-spacer"></span>`;

    const pagerHtml = (prev || next)
      ? `<nav class="pager" aria-label="Adjacent highlights">
           ${prevHtml}
           ${nextHtml}
         </nav>`
      : '';

    const returnLabel = stop.highlights.length === 1
      ? `Back to ${stop.name}`
      : `All highlights at ${stop.name}`;

    appEl.innerHTML = `
      <header class="page-header">
        <p class="kicker">${escapeHtml(stop.name)}</p>
        <h1 class="page-title">${escapeHtml(hl.title)}</h1>
        <div class="meta-row">
          <span class="meta-pill">1.5 min read-aloud</span>
          <span>${escapeHtml(hl.topics)}</span>
        </div>
      </header>

      <article class="tour-article">
        <div class="prose">
          ${renderParagraphs(hl.body)}
        </div>
      </article>

      ${pagerHtml}

      <div class="return-bar">
        <a class="return-btn" href="${stopHref}">${escapeHtml(returnLabel)}</a>
      </div>
    `;
  }

  function renderNotFound(message, backHref, backLabel) {
    setBackLink(backHref || '#/', backLabel || 'Destinations');
    appEl.innerHTML = `
      <div class="error-state">
        <p>${escapeHtml(message)}</p>
        <p><a class="return-btn" href="${escapeHtml(backHref || '#/')}">Go back</a></p>
      </div>
    `;
  }

  async function router() {
    const parts = parseRoute();
    try {
      if (parts.length === 0) {
        await renderHome();
      } else if (parts.length === 1) {
        await renderDestination(parts[0]);
      } else if (parts.length === 2) {
        await renderStop(parts[0], parts[1]);
      } else {
        await renderHighlight(parts[0], parts[1], parts[2]);
      }
      window.scrollTo(0, 0);
    } catch (err) {
      console.error(err);
      renderNotFound(
        'Could not load this guide. If you are offline, open the site once with a connection first.',
        '#/',
        'Destinations'
      );
    }
  }

  function registerOfflineSupport() {
    if (!('serviceWorker' in navigator)) {
      offlineStatusEl.textContent = 'Offline mode unsupported in this browser';
      return;
    }

    window.addEventListener('load', async () => {
      try {
        const reg = await navigator.serviceWorker.register('./sw.js', { scope: './' });
        const markReady = () => {
          offlineStatusEl.textContent = navigator.onLine ? 'Saved for offline reading' : 'Reading offline';
          offlineStatusEl.classList.add('ready');
        };

        if (navigator.serviceWorker.controller || reg.active) {
          markReady();
        }

        reg.addEventListener('updatefound', () => {
          const sw = reg.installing;
          if (!sw) return;
          sw.addEventListener('statechange', () => {
            if (sw.state === 'activated' || sw.state === 'installed') {
              markReady();
            }
          });
        });

        await navigator.serviceWorker.ready;
        markReady();
      } catch (err) {
        console.warn('Service worker registration failed:', err);
        offlineStatusEl.textContent = 'Online mode';
      }
    });

    window.addEventListener('online', () => {
      offlineStatusEl.textContent = 'Saved for offline reading';
    });
    window.addEventListener('offline', () => {
      offlineStatusEl.textContent = 'Reading offline';
    });
  }

  window.addEventListener('hashchange', router);
  registerOfflineSupport();
  router();
})();
