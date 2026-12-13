# Adrift Notes

Pocket-sized travel field guides written to be read aloud on location—built as a zero-dependency static site with full offline PWA support.

Live site: **https://electronjoe.github.io/adrift-notes/**

## How It Works

- **Destinations → Stops → Highlights**: Pick a destination, pick any stop (in any order), read its ~2.5-minute top-level overview aloud, then tap any must-see highlight for a ~1.5-minute read-aloud story.
- **Offline Ready**: Opening the site once with an internet connection caches the app shell and every destination JSON file listed in `data/index.json` via `sw.js`, so it works in airplane mode, underground, or without roaming data. You can also add it to your phone's home screen.

## Editorial Standards (Summary)

- **Voice**: PG-13, inspired by J. Maarten Troost (*The Sex Lives of Cannibals*)—wry, self-deprecating, warmly irreverent, vivid, accurate, and natural to read aloud.
- **Read-Aloud Pacing** (~145–150 wpm):
  - **Stop overview (~2.5 min)**: ~345–385 words (3–4 paragraphs).
  - **Highlight (~1.5 min)**: ~205–240 words (2–3 paragraphs).
- **Highlight Count (1–5 per stop — earned, never forced)**: Include **1 to 5** highlights per stop strictly reflecting what is genuinely worth stopping to read aloud (never pad quick stops to hit a quota, and never repeat stories already covered in the overview—if a highlight overlaps the overview too much, omit it).
- **Topics**: Naturally weave in history, food, geology, flora/fauna, famous people, economy, architecture, and religion.

For the full end-to-end research, writing, JSON schema, and deployment playbook, see **[docs/tour-generation.md](docs/tour-generation.md)**.

## Adding a New Destination

1. Follow the full workflow and JSON schema in [docs/tour-generation.md](docs/tour-generation.md) to create `data/<slug>.json`.
2. Register the destination in `data/index.json` with exact `stopCount` and `highlightCount`.
3. Bump `CACHE_NAME` in `sw.js` (e.g., `adrift-notes-v4`) so returning devices refresh their offline cache.
4. Run validation:
   ```bash
   python3 scripts/validate.py
   node --check app.js && node --check sw.js
   ```
5. Commit and push to `main`—GitHub Pages deploys directly from `main`.
