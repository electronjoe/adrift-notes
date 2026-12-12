# Adrift Notes

Pocket-sized travel field guides written to be read aloud on location—built as a zero-dependency static site with full offline PWA support.

Live site: **https://electronjoe.github.io/adrift-notes/**

## How It Works

- **Destinations → Stops → Highlights**: Pick a destination, pick any stop (in any order), read its ~2.5-minute top-level overview aloud, then tap any must-see highlight for a ~1.5-minute read-aloud story.
- **Offline Ready**: Opening the site once with an internet connection caches the app shell and every destination JSON file listed in `data/index.json` via `sw.js`, so it works in airplane mode, underground, or without roaming data. You can also add it to your phone's home screen.

## Editorial & Authoring Guidelines

Follow these standards whenever adding a new destination or revising an existing tour:

- **Voice (PG-13 Troost Style)**: Inspired by J. Maarten Troost (*The Sex Lives of Cannibals*)—wry, self-deprecating, warmly irreverent, vivid, and written to flow naturally when read aloud. Poke fun at human absurdity, colonial hubris, tropical entropy, and hapless tourists while keeping genuine curiosity and affection for local people and culture. Avoid dry textbook prose and generic travel-brochure clichés.
- **Read-Aloud Pacing** (~145–150 words/minute):
  - **Stop overview (~2.5 minutes)**: ~345–385 words (3–4 paragraphs).
  - **Highlight snippet (~1.5 minutes)**: ~205–240 words (2–3 paragraphs).
- **Highlight Count (1–5 per stop — earned, never forced)**:
  - Include **1 to 5 highlights** per stop strictly reflecting what is genuinely worth stopping to read aloud at that location.
  - Do **not** pad quick viewpoints, photo stops, or swim/soak stops just to hit an arbitrary count—a quick scenic lookout may only need **1–2** sharp highlights, while a major historic monument or layered neighborhood earns **3–5**.
  - Do not repeat anecdotes already covered in the stop's 2.5-minute overview; each highlight should earn its tap with a distinct sight, story, or cultural decoder.
- **Topic Mix**: Weave in **history, food, geology, flora/fauna, famous people, economy, architecture, and religion** wherever they naturally belong.
- **Accuracy**: Verify dates, dimensions, historical names, geological details, and cultural customs before publishing.

## Adding a New Destination

1. Create a new JSON file at `data/<slug>.json` following the schema in `data/kuala-lumpur.json` or `data/north-bali.json`.
2. Add a summary entry (`slug`, `name`, `country`, `tagline`, `stopCount`, `highlightCount`) to `data/index.json`.
3. Bump `CACHE_NAME` in `sw.js` (e.g., `adrift-notes-v4`) so returning devices refresh their offline cache automatically.
4. Verify JSON validity, stop/highlight counts, and read-aloud word counts, then commit and push to `main`—GitHub Pages deploys directly from `main`.
