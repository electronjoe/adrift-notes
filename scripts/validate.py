#!/usr/bin/env python3
"""Validate Adrift Notes catalog, destination schemas, highlight counts, and read-aloud pacing."""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MARKUP_RE = re.compile(r"(<[a-zA-Z/][^>]*>|\*\*|__|^#{1,6}\s)", re.MULTILINE)

OVERVIEW_MIN, OVERVIEW_MAX = 340, 410
HIGHLIGHT_MIN, HIGHLIGHT_MAX = 200, 255

# Overview/highlight overlap heuristic: count distinctive two-word phrases
# (stopwords and short words removed) that a highlight shares with its stop's
# overview. Real retellings of the same anecdote score high; incidental shared
# names (e.g. the stop's own name) score low.
OVERLAP_WARN = 6
STOPWORDS = set(
    "the a an and or but of to in on at for with from by as is are was were be been "
    "it its this that these those you your we our they their he she his her them "
    "there here than then so if not no into onto over under about just like what "
    "which who whom when where while also only very more most some any all one two three".split()
)


def word_count(paragraphs):
    return sum(len(p.split()) for p in paragraphs)


def content_bigrams(paragraphs):
    words = [
        w
        for w in re.findall(r"[a-z0-9']+", " ".join(paragraphs).lower())
        if w not in STOPWORDS and len(w) > 3
    ]
    return {(words[i], words[i + 1]) for i in range(len(words) - 1)}


def main():
    errors = []
    warnings = []

    index_path = os.path.join(DATA_DIR, "index.json")
    with open(index_path, encoding="utf-8") as f:
        index_data = json.load(f)

    destinations = index_data.get("destinations")
    if not isinstance(destinations, list) or not destinations:
        errors.append("data/index.json must contain a non-empty 'destinations' list.")
        destinations = []

    seen_dest_slugs = set()
    for entry in destinations:
        slug = entry.get("slug", "")
        if not SLUG_RE.match(slug):
            errors.append(f"Invalid destination slug: {slug!r}")
        if slug in seen_dest_slugs:
            errors.append(f"Duplicate destination slug: {slug!r}")
        seen_dest_slugs.add(slug)

        dest_path = os.path.join(DATA_DIR, f"{slug}.json")
        if not os.path.exists(dest_path):
            errors.append(f"Missing destination file: data/{slug}.json")
            continue

        with open(dest_path, encoding="utf-8") as f:
            dest = json.load(f)

        for field in ("slug", "name", "country", "intro", "stops"):
            if not dest.get(field):
                errors.append(f"data/{slug}.json missing required field '{field}'")

        if dest.get("slug") != slug:
            errors.append(f"data/{slug}.json slug mismatch: {dest.get('slug')!r} != {slug!r}")

        stops = dest.get("stops", [])
        if len(stops) != entry.get("stopCount"):
            errors.append(
                f"{slug}: stopCount mismatch (index={entry.get('stopCount')}, actual={len(stops)})"
            )

        total_hl = 0
        seen_stop_slugs = set()
        for stop in stops:
            s_slug = stop.get("slug", "")
            if not SLUG_RE.match(s_slug):
                errors.append(f"{slug}: invalid stop slug {s_slug!r}")
            if s_slug in seen_stop_slugs:
                errors.append(f"{slug}: duplicate stop slug {s_slug!r}")
            seen_stop_slugs.add(s_slug)

            for field in ("name", "duration", "teaser", "topics", "overview", "highlights"):
                if not stop.get(field):
                    errors.append(f"{slug}/{s_slug}: missing required field '{field}'")

            overview = stop.get("overview", [])
            owc = word_count(overview)
            if not (OVERVIEW_MIN <= owc <= OVERVIEW_MAX):
                errors.append(
                    f"{slug}/{s_slug}: overview word count {owc} outside {OVERVIEW_MIN}-{OVERVIEW_MAX} (~2.5 min)"
                )
            for p in overview:
                if MARKUP_RE.search(p):
                    errors.append(f"{slug}/{s_slug}: overview contains raw HTML/Markdown markup")

            highlights = stop.get("highlights", [])
            total_hl += len(highlights)
            if len(highlights) < 1:
                errors.append(f"{slug}/{s_slug}: must have at least 1 highlight")
            elif len(highlights) > 5:
                warnings.append(
                    f"{slug}/{s_slug}: has {len(highlights)} highlights (guideline is 1-5 earned highlights per stop)"
                )

            overview_bigrams = content_bigrams(overview)
            seen_hl_slugs = set()
            for hl in highlights:
                h_slug = hl.get("slug", "")
                if not SLUG_RE.match(h_slug):
                    errors.append(f"{slug}/{s_slug}: invalid highlight slug {h_slug!r}")
                if h_slug in seen_hl_slugs:
                    errors.append(f"{slug}/{s_slug}: duplicate highlight slug {h_slug!r}")
                seen_hl_slugs.add(h_slug)

                for field in ("title", "teaser", "topics", "body"):
                    if not hl.get(field):
                        errors.append(f"{slug}/{s_slug}/{h_slug}: missing required field '{field}'")

                body = hl.get("body", [])
                hwc = word_count(body)
                if not (HIGHLIGHT_MIN <= hwc <= HIGHLIGHT_MAX):
                    errors.append(
                        f"{slug}/{s_slug}/{h_slug}: highlight word count {hwc} outside {HIGHLIGHT_MIN}-{HIGHLIGHT_MAX} (~1.5 min)"
                    )
                for p in body:
                    if MARKUP_RE.search(p):
                        errors.append(f"{slug}/{s_slug}/{h_slug}: body contains raw HTML/Markdown markup")

                shared = sorted(" ".join(b) for b in content_bigrams(body) & overview_bigrams)
                if len(shared) >= OVERLAP_WARN:
                    warnings.append(
                        f"{slug}/{s_slug}/{h_slug}: overlaps stop overview ({len(shared)} shared phrases: "
                        f"{', '.join(shared[:8])}) — cut the story from one place or drop the highlight"
                    )

        if total_hl != entry.get("highlightCount"):
            errors.append(
                f"{slug}: highlightCount mismatch (index={entry.get('highlightCount')}, actual={total_hl})"
            )

        print(f"OK {dest.get('name')} ({slug}): {len(stops)} stops, {total_hl} highlights")

    # Check manifest and service worker exist
    for req in ("index.html", "styles.css", "app.js", "sw.js", "manifest.webmanifest"):
        if not os.path.exists(os.path.join(ROOT, req)):
            errors.append(f"Missing core site file: {req}")

    if warnings:
        print("\nWarnings:")
        for w in warnings:
            print(f"  - {w}")

    if errors:
        print("\nErrors:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    print("\nAll validation checks passed!")


if __name__ == "__main__":
    main()
