# Tour Generation Guide

This document defines the end-to-end process for researching, writing, validating, and publishing a new destination in **Adrift Notes**. Follow it verbatim so every destination maintains consistent voice, read-aloud pacing, factual accuracy, and offline reliability.

---

## 1. Scope the Destination & Stops

1. **Destination metadata**: Pick a lowercase `kebab-case` slug (e.g., `kuala-lumpur`, `north-bali`), a display `name`, `country`, a punchy 1-sentence `tagline` (for the home card), and a 2–3 sentence destination `intro`.
2. **Core vs. optional stops**:
   - Stops are presented **without a forced order** so travelers can tap whichever stop they visit next.
   - List core itinerary stops first with clean duration labels (e.g., `"1 hour"`, `"45 minutes"`, `"30 minutes"`).
   - If a tour includes optional detours or flex stops, list them afterward with `"Optional · 30 min"` (or `"Optional · 20 min"`, etc.) in the `duration` field so the UI badge distinguishes them clearly without extra clutter.

---

## 2. Research & Fact-Check First

Before drafting prose, verify concrete facts for every stop:
- **History & dates**: Construction years, founding figures, colonial or wartime twists, and local legends vs. documented history.
- **Geology & geography**: Rock types, volcanic calderas, rivers, elevation, microclimates, and how geography shaped settlement.
- **Flora & fauna**: Specific local species (plants, spices, wildlife, ecosystems), avoiding vague generic labels.
- **Food & economy**: Authentic local dishes, ingredients, dining etiquette, cash crops, crafts, and street economies.
- **Religion & architecture**: Specific deities, architectural terminology, syncretism, and visitor etiquette.

If guidebooks disagree on an entertaining detail (e.g., 16 structural vs. 18 symbolic roof pleats at Masjid Negara), verify why and turn the discrepancy itself into a witty aside.

---

## 3. Curate Highlights (1–5 Per Stop — Earned, Never Forced)

Every stop gets **1 top-level overview (~2.5 minutes)** plus **1 to 5 must-see highlights (~1.5 minutes each)**.

Choose highlight counts strictly based on what is genuinely worth stopping to read aloud on site:

| Stop Type | Typical Highlights | Examples |
| --- | --- | --- |
| Quick viewpoint, photo stop, or brief detour | **1–2** | Wanagiri Hidden Hill (1), Twin Lake Viewpoint (2) |
| Swim/soak stop, market, plantation, or small temple | **2–3** | Banjar Hot Springs (2), Pasar Candi Kuning (2), Banyumala Waterfalls (3) |
| Major layered monument, historic district, or multi-faceted stop | **3–5** | Lovina Beach (3), Ulun Danu Beratan (4), Chinatown (5) |

**Rules for choosing highlights:**
- **Never pad** a quick stop to hit an arbitrary quota.
- **Zero overlap with the overview**: Do not re-tell the same anecdote in both the 2.5-minute overview and a highlight. Let the overview set the big picture, and make each highlight a distinct sight, story, or cultural decoder you tap on location.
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
- **Stop top-level overview (~2.5 min)**: **345–385 words** (validator allows `340–410` words), structured as 3–4 airy paragraphs.
- **Highlight snippet (~1.5 min)**: **205–240 words** (validator allows `200–255` words), structured as 2–3 crisp paragraphs.

---

## 5. JSON Schema

### Destination File: `data/<slug>.json`

```json
{
  "slug": "destination-slug",
  "name": "Display Name",
  "country": "Country",
  "intro": "2-3 sentence destination introduction.",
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

Add a matching entry to the `destinations` array:

```json
{
  "slug": "destination-slug",
  "name": "Display Name",
  "country": "Country",
  "tagline": "One-sentence teaser shown on the home page.",
  "stopCount": 6,
  "highlightCount": 18
}
```

---

## 6. Register, Bump Offline Cache, Validate & Deploy

1. **Register the destination** in `data/index.json` with exact `stopCount` and `highlightCount`.
2. **Bump `CACHE_NAME` in `sw.js`** (e.g., `adrift-notes-v3` → `adrift-notes-v4`).
   - `sw.js` automatically reads `data/index.json` during install and precaches every `data/<slug>.json` file for full offline reading, so bumping `CACHE_NAME` guarantees returning phones refresh their offline cache.
3. **Run automated validation** from the repo root:
   ```bash
   python3 scripts/validate.py
   node --check app.js && node --check sw.js
   ```
   Tune any overview or highlight outside the word-count target until `scripts/validate.py` exits with `0` errors.
4. **Commit and push to `main`**:
   ```bash
   git add data/index.json data/<slug>.json sw.js
   git commit -m "Add <Destination> field guide and bump offline cache to vN"
   git push origin main
   ```
5. **Verify GitHub Pages deployment**:
   - Wait for the Pages build to finish (`gh api repos/electronjoe/adrift-notes/pages/builds/latest --jq '{status, commit, error}'`).
   - Confirm HTTP `200` on `https://electronjoe.github.io/adrift-notes/data/index.json`, `https://electronjoe.github.io/adrift-notes/data/<slug>.json`, and the bumped `CACHE_NAME` in `https://electronjoe.github.io/adrift-notes/sw.js`.
