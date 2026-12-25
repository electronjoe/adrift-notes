# Adrift Notes

Pocket-sized travel field guides written to be read aloud on location—built as a zero-dependency static site with full offline PWA support.

Live site: **https://electronjoe.github.io/adrift-notes/**

## How It Works

- **Destinations → Primers / Stops → Highlights**: Pick a destination, optionally read a ~2.5-minute **Destination Primer** on the drive or over coffee, pick any stop (in any order) for its ~2.5-minute overview, then tap any highlight for a ~1.5-minute read-aloud story.
- **Zoom-Lens Scope Tags**: Highlights and primers carry a visual `scope` pill showing how wide the story zooms—**Site**, **City / Region**, **Country**, or **Continent / World**—so you know whether you're decoding the carving in front of you or zooming out to the region's bigger story.
- **Offline Ready**: Opening the site once with an internet connection caches the app shell and every destination JSON file listed in `data/index.json` via `sw.js`, so it works in airplane mode, underground, or without roaming data. You can also add it to your phone's home screen.

## Editorial Standards (Summary)

- **Voice**: PG-13, inspired by J. Maarten Troost (*The Sex Lives of Cannibals*)—wry, self-deprecating, warmly irreverent, vivid, accurate, and natural to read aloud.
- **Read-Aloud Pacing** (~145–150 wpm):
  - **Destination primer (~2.5 min, optional)**: ~345–385 words (3–4 paragraphs).
  - **Stop overview (~2.5 min)**: ~345–385 words (3–4 paragraphs), with at least one paragraph zooming out to city/region/country context.
  - **Highlight (~1.5 min)**: ~205–240 words (2–3 paragraphs).
- **Zoom-Lens Mix (destination-wide soft target)**: Roughly **~55% Site**, **~25–30% City / Region**, and **~15–20% Country / Continent & World**. Broader stories should start from something concrete at the stop and snap back to it at the end.
- **Highlight Count (1–5 per stop — earned, never forced)**: Include **1 to 5** highlights per stop strictly reflecting what is genuinely worth stopping to read aloud (never pad quick stops to hit a quota, and never repeat stories already covered in the overview, another stop, or a primer).
- **Topics**: Naturally weave in history, food, geology, flora/fauna, famous people, economy, architecture, and religion.

For the full end-to-end research, writing, JSON schema, backfill TODO, and deployment playbook, see **[docs/tour-generation.md](docs/tour-generation.md)**.

## Adding a New Destination

1. Follow the full workflow and JSON schema in [docs/tour-generation.md](docs/tour-generation.md) to create `data/<slug>.json`.
2. Register the destination in `data/index.json` with exact `stopCount`, `highlightCount`, and (if primers are included) `primerCount`.
3. Bump `CACHE_NAME` in `sw.js` (e.g., `adrift-notes-v5`) so returning devices refresh their offline cache.
4. Run validation:
   ```bash
   python3 scripts/validate.py
   node --check app.js && node --check sw.js
   ```
5. Commit and push to `main`—GitHub Pages deploys directly from `main`.
