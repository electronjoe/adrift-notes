# Adrift Notes

Pocket-sized travel field guides written to be read aloud on location—built as a zero-dependency static site with full offline PWA support.

Live site: **https://electronjoe.github.io/adrift-notes/**

## How It Works

- **Destinations → Stops → Highlights**: Pick a destination, pick any stop (in any order), read its ~2.5-minute top-level overview aloud, then tap any must-see highlight for a ~1.5-minute read-aloud story.
- **Offline Ready**: Opening the site once with an internet connection caches the app shell and every destination JSON file via `sw.js`, so it works in airplane mode, underground, or without roaming data. You can also add it to your phone's home screen.

## Adding a New Destination

1. Add a new JSON file at `data/<slug>.json` following the schema in `data/kuala-lumpur.json`.
2. Add a summary entry for `<slug>` to `data/index.json`.
3. Bump `CACHE_NAME` in `sw.js` (e.g., `adrift-notes-v2`) so returning devices refresh their offline cache.
4. Commit and push to `main`—GitHub Pages serves the repository directly.
