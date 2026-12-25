# Tour Generation Guide

This document defines the end-to-end process for researching, writing, validating, and publishing a new destination in **Adrift Notes**. Follow it verbatim so every destination maintains consistent voice, read-aloud pacing, factual accuracy, and offline reliability.

---

## 1. Scope the Destination, Primers & Stops

1. **Destination metadata**: Pick a lowercase `kebab-case` slug (e.g., `kuala-lumpur`, `north-bali`), a display `name`, `country`, a punchy 1-sentence `tagline` (for the home card), and a 2–3 sentence destination `intro`.
2. **Optional Destination Primers (`primers`, recommended: 0–4)**:
   - Short standalone reads (~2.5 minutes each) for the **drive, ferry, coffee stop, or evening before arriving**—big-picture context that applies to the *entire* destination rather than one monument (e.g., how the country was pieced together, why the island smells like cloves, how to read its temples/mosques, or its place in continental history).
   - Tag every primer with `scope`: `region`, `country`, or `world` (never `site`).
   - Keep primers optional—only include ones that genuinely sharpen how the traveler sees the stops ahead.
3. **Core vs. optional stops**:
   - Stops are presented **without a forced order** so travelers can tap whichever stop they visit next.
   - List core itinerary stops first with clean duration labels (e.g., `"1 hour"`, `"45 minutes"`, `"30 minutes"`).
   - If a tour includes optional detours or flex stops, list them afterward with `"Optional · 30 min"` (or `"Optional · 20 min"`, etc.) in the `duration` field so the UI badge distinguishes them clearly without extra clutter.

---

## 2. Research & Fact-Check First

Before drafting prose, verify concrete facts across **every geographic zoom level**—not just the monument directly in front of the traveler:
- **History & dates**: Construction years, founding figures, colonial or wartime turning points, national origin stories, and local legends vs. documented history.
- **Geology & geography**: Rock types, volcanic calderas, rivers, straits, tectonic plates, elevation, microclimates, and how geography shaped settlement and trade.
- **Flora, fauna & biogeography**: Specific local species (plants, spices, wildlife, ecosystems) and broader patterns (e.g., Wallace's Line, monsoons, migration), avoiding vague generic labels.
- **Food & economy**: Authentic local dishes, ingredients, dining etiquette, cash crops, diasporas, global trade routes, crafts, and street economies.
- **Religion, architecture & culture**: Specific deities, architectural terminology, syncretism, regional variations, language/etiquette, and how local practices connect to wider traditions.

If guidebooks disagree on an entertaining detail (e.g., 16 structural vs. 18 symbolic roof pleats at Masjid Negara), verify why and turn the discrepancy itself into a witty aside.

---

## 3. Curate Highlights & Zoom-Lens Mix

Every stop gets **1 top-level overview (~2.5 minutes)** plus **1 to 5 must-see highlights (~1.5 minutes each)**.

### Earned Highlight Counts (1–5 Per Stop — Never Forced)

Choose highlight counts strictly based on what is genuinely worth stopping to read aloud on site:

| Stop Type | Typical Highlights | Examples |
| --- | --- | --- |
| Quick viewpoint, photo stop, or brief detour | **1–2** | Wanagiri Hidden Hill (1), Twin Lake Viewpoint (2) |
| Swim/soak stop, market, plantation, or small temple | **2–3** | Banjar Hot Springs (2), Pasar Candi Kuning (2), Banyumala Waterfalls (3) |
| Major layered monument, historic district, or multi-faceted stop | **3–5** | Lovina Beach (3), Ulun Danu Beratan (4), Chinatown (5) |

### Geographic Zoom-Lens (`scope`) & Destination Mix

Every highlight is tagged with a **geographic zoom level (`scope`)** separate from its subject `topics`. This lets travelers see at a glance whether they are about to read about *the object in front of them* or zoom out to the wider city, country, or world:

| `scope` Value | UI Label | What It Covers | Target Share (Destination-Wide) |
| --- | --- | --- | --- |
| `site` | **Site** | The specific monument, statue, ritual, dish, species, or detail directly in front of you | **~50–60%** (aim for ~55%) |
| `region` | **City / Region** | The surrounding city, neighborhood, island, dialect, local economy, or regional history | **~25–30%** |
| `country` | **Country** | National identity, politics, colonial/wartime turning points, or nationwide customs | **~15–20%** (combined `country` + `world`) |
| `world` | **Continent / World** | Trade routes, empires, climate/geology, biogeography, or cross-continental connections | *(part of the 15–20% above)* |

**Rules for balancing scope & choosing highlights:**
- **Balance at the destination level, never per stop**: Don't force a quick viewpoint to carry a `country` highlight just to hit a quota. Check the destination's overall breakdown across all highlights once drafted (and remember `primers` naturally add more `region`/`country`/`world` depth).
- **The Tangible Launchpad Rule**: Great travel storytelling (like Freeman Tilden's *tangible → intangible → universal* model, Bill Bryson, Anthony Bourdain, and J. Maarten Troost) never drops a detached encyclopedia entry in your lap. Every `region`, `country`, or `world` highlight must:
  1. **Open on the ground** with something concrete you can see, smell, eat, or stand near at that stop (even one sentence).
  2. **Zoom out** to explain the city, island, nation, or global system behind it.
  3. **Snap back** to the stop in the closing line so the story lands right where you're standing.
- **Two-pass stop overview**: Don't spend all 2.5 minutes of a stop overview on construction dates. Dedicate at least **one paragraph** to zooming out—placing this stop inside the city, region, or country's larger story.
- **Never pad** a quick stop to hit an arbitrary quota.
- **Zero overlap with the overview**: Do not re-tell the same anecdote in both the 2.5-minute overview and a highlight. Let the overview set the big picture, and make each highlight a distinct sight, story, or cultural decoder you tap on location. A listener who just heard the overview should learn something *new* in every highlight from its first sentence.
- **Plan the split across the whole destination before writing**: Make a quick one-line story map for every primer, stop overview, and highlight—including each highlight's `scope`.
  - If two items share the same anecdote within a stop, assign it to exactly one place.
  - Because `region`/`country`/`world` themes apply to *many* stops (monsoons, colonialism, spice trade, biogeography), deduplicate **across stops and primers too**—never explain the same national or continental story twice. Passing mentions/callbacks are fine; retellings are not.
- **When in doubt, omit the highlight**: If a highlight's core story (same person, same legend, same date, same engineering fact) is already told in the overview, **drop that highlight** rather than paraphrasing it into a near-duplicate. If the highlight is the better home for the story, cut it from the overview instead and backfill the overview with something else. Fewer highlights is always better than a repeated one—a stop with 1 highlight is fine.
- **Overlap audit after drafting**: Re-read each stop's overview immediately followed by each of its highlights, out loud if possible. Any highlight that makes you think "they just said that" gets cut or rewritten around a different subject. `scripts/validate.py` flags highlights sharing 6+ distinctive phrases with their overview, plus heavy cross-stop/primer overlap (see §6); treat those warnings as blockers for new content.
- **Brief mentions are fine**: The overview may *name* a sight in passing ("the eleven-tiered shrine on the lake") so the highlight can tell its story; what it must not do is tell that story.
- **1-highlight stops are first-class**: `app.js` automatically handles singular labels (`1 highlight`, `Must-See Highlight`) and hides the empty prev/next pager when a stop has 1 highlight.

---

## 4. Write in Voice & Hit Read-Aloud Pacing

### Voice: PG-13 J. Maarten Troost Style
Inspired by *The Sex Lives of Cannibals*:
- **Tone**: Wry, self-deprecating, warmly irreverent, observant, and genuinely curious.
- **Targets of humor**: Human absurdity, colonial hubris, bureaucratic folly, tropical humidity/entropy, aggressive wildlife, and our own hapless tourist selves—**never** mean-spirited toward local people.
- **Read-aloud rhythm**: Write for the ear, not an academic journal. Favor crisp sentences, vivid sensory details, natural conversational pauses, and punchy closing lines. Avoid tongue-twister jargon stacks and generic travel-brochure clichés (*"nestled in the heart of..."*, *"a hidden gem..."*).
- **Plain text only**: `app.js` HTML-escapes all prose. Do not put raw HTML tags or Markdown formatting (`**bold**`, `*italics*`) inside JSON strings. Use clean punctuation (`—`, `'single quotes'` for inline phrases).
- **Topic balance**: Across each destination, naturally weave in **history, food, geology, flora/fauna, famous people, economy, architecture, and religion**.

### Read-Aloud Pacing Targets (~145–150 wpm)
- **Destination primer (~2.5 min)**: **345–385 words** (validator allows `340–410` words), structured as 3–4 airy paragraphs.
- **Stop top-level overview (~2.5 min)**: **345–385 words** (validator allows `340–410` words), structured as 3–4 airy paragraphs.
- **Highlight snippet (~1.5 min)**: **205–240 words** (validator allows `200–255` words), structured as 2–3 crisp paragraphs.

---

## 5. JSON Schema

### Destination File: `data/<slug>.json`

`primers` is optional; omit it when a destination has no standalone primers. Every highlight (and every primer) in new content requires a `scope` value of `"site"`, `"region"`, `"country"`, or `"world"`.

```json
{
  "slug": "destination-slug",
  "name": "Display Name",
  "country": "Country",
  "intro": "2-3 sentence destination introduction.",
  "primers": [
    {
      "slug": "primer-slug",
      "title": "Primer Title",
      "teaser": "One-sentence hook shown on the primer card.",
      "scope": "country",
      "topics": "History · Economy · Geography",
      "body": [
        "Paragraph 1...",
        "Paragraph 2...",
        "Paragraph 3...",
        "Paragraph 4..."
      ]
    }
  ],
  "stops": [
    {
      "slug": "stop-slug",
      "name": "Stop Name",
      "duration": "30 minutes",
      "teaser": "One-sentence hook shown on the stop card.",
      "topics": "History · Geology · Food",
      "overview": [
        "Paragraph 1...",
        "Paragraph 2...",
        "Paragraph 3...",
        "Paragraph 4..."
      ],
      "highlights": [
        {
          "slug": "highlight-slug",
          "title": "Highlight Title",
          "teaser": "One-sentence hook shown on the highlight card.",
          "scope": "site",
          "topics": "Architecture · Religion",
          "body": [
            "Paragraph 1...",
            "Paragraph 2...",
            "Paragraph 3..."
          ]
        }
      ]
    }
  ]
}
```

### Catalog File: `data/index.json`

Add a matching entry to the `destinations` array. Include `primerCount` when the destination has `primers`:

```json
{
  "slug": "destination-slug",
  "name": "Display Name",
  "country": "Country",
  "tagline": "One-sentence teaser shown on the home page.",
  "primerCount": 2,
  "stopCount": 6,
  "highlightCount": 18
}
```

---

## 6. Register, Bump Offline Cache, Validate & Deploy

1. **Register the destination** in `data/index.json` with exact `stopCount`, `highlightCount`, and (if primers are present) `primerCount`.
2. **Bump `CACHE_NAME` in `sw.js`** (e.g., `adrift-notes-v4` → `adrift-notes-v5`).
   - `sw.js` automatically reads `data/index.json` during install and precaches every `data/<slug>.json` file for full offline reading, so bumping `CACHE_NAME` guarantees returning phones refresh their offline cache (also bump whenever changing `app.js`, `styles.css`, or `index.html`).
3. **Run automated validation** from the repo root:
   ```bash
   python3 scripts/validate.py
   node --check app.js && node --check sw.js
   ```
   - Tune any primer, overview, or highlight outside the word-count target until `scripts/validate.py` exits with `0` errors.
   - Review the **scope mix** summary printed for the destination and aim near the ~55% `site` / ~25–30% `region` / ~15–20% `country`+`world` balance (treat imbalance warnings as prompts to check if you missed good wider-context stories, never as an excuse to pad).
   - Resolve every **overlap warning** on the new destination:
     - Intra-stop (`overlaps stop overview (N shared phrases: ...)`): move the repeated story to one place only, or delete the highlight and update `highlightCount`.
     - Cross-stop / primer (`overlaps <other stop/primer>`): keep the story in its single best home and cut or swap the duplicate.
4. **Commit and push to `main`**:
   ```bash
   git add data/index.json data/<slug>.json sw.js
   git commit -m "Add <Destination> field guide and bump offline cache to vN"
   git push origin main
   ```
5. **Verify GitHub Pages deployment**:
   - Wait for the Pages build to finish (`gh api repos/electronjoe/adrift-notes/pages/builds/latest --jq '{status, commit, error}'`).
   - Confirm HTTP `200` on `https://electronjoe.github.io/adrift-notes/data/index.json`, `https://electronjoe.github.io/adrift-notes/data/<slug>.json`, and the bumped `CACHE_NAME` in `https://electronjoe.github.io/adrift-notes/sw.js`.

---

## 7. Backfill TODO (Existing Destinations)

The first four destinations predate `scope` tags and optional `primers`. `scripts/validate.py` stays backwards-compatible for missing `scope` (warning instead of erroring) until these are updated:

- [ ] `kuala-lumpur` — tag all 29 highlights with `scope`; consider adding 1–2 primers (e.g., Malaysia's colonial/ethnic mosaic or tin-to-skyscrapers arc) and rebalancing if heavily `site`-skewed.
- [ ] `north-bali` — tag all 25 highlights with `scope`; consider adding 1–2 primers (e.g., Bali's volcanic geography or island-wide Hindu-Dharma / Dutch history).
- [ ] `lombok-tetebatu` — tag all 11 highlights with `scope`; consider whether `samalas-1257` or `monkeys-and-wallaces-line` work best where they are as `world` highlights plus a Sasak/Lombok primer.
- [ ] `benoa-bali` — tag all 11 highlights with `scope`; consider adding a South Bali / tourism-economy primer or rebalancing if heavily `site`-skewed.
