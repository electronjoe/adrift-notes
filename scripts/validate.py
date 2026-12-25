#!/usr/bin/env python3
"""Validate Adrift Notes catalog, destination schemas, scope mix, primers, highlight counts, and read-aloud pacing."""

import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MARKUP_RE = re.compile(r"(<[a-zA-Z/][^>]*>|\*\*|__|^#{1,6}\s)", re.MULTILINE)

PRIMER_MIN, PRIMER_MAX = 340, 410
OVERVIEW_MIN, OVERVIEW_MAX = 340, 410
HIGHLIGHT_MIN, HIGHLIGHT_MAX = 200, 255

VALID_SCOPES = ("site", "region", "country", "world")

# Overview/highlight overlap heuristic: count distinctive two-word phrases
# (stopwords and short words removed) that a highlight shares with its stop's
# overview. Real retellings of the same anecdote score high; incidental shared
# names (e.g. the stop's own name) score low.
OVERLAP_WARN = 6
CROSS_OVERLAP_WARN = 8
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

        # Optional destination primers
        primers = dest.get("primers", [])
        if primers is None:
            primers = []
        if not isinstance(primers, list):
            errors.append(f"{slug}: 'primers' must be a list when present")
            primers = []

        if "primerCount" in entry or primers:
            if entry.get("primerCount", 0) != len(primers):
                errors.append(
                    f"{slug}: primerCount mismatch (index={entry.get('primerCount')}, actual={len(primers)})"
                )

        cross_items = []  # (group_key, label, bigrams)
        seen_primer_slugs = set()
        for primer in primers:
            p_slug = primer.get("slug", "")
            if not SLUG_RE.match(p_slug):
                errors.append(f"{slug}: invalid primer slug {p_slug!r}")
            if p_slug in seen_primer_slugs:
                errors.append(f"{slug}: duplicate primer slug {p_slug!r}")
            seen_primer_slugs.add(p_slug)

            for field in ("title", "teaser", "scope", "topics", "body"):
                if not primer.get(field):
                    errors.append(f"{slug}/primer/{p_slug}: missing required field '{field}'")

            p_scope = primer.get("scope")
            if p_scope and p_scope not in VALID_SCOPES:
                errors.append(f"{slug}/primer/{p_slug}: invalid scope {p_scope!r} (expected one of {VALID_SCOPES})")
            elif p_scope == "site":
                warnings.append(
                    f"{slug}/primer/{p_slug}: primer has scope 'site' (primers should be 'region', 'country', or 'world')"
                )

            body = primer.get("body", [])
            pwc = word_count(body)
            if not (PRIMER_MIN <= pwc <= PRIMER_MAX):
                errors.append(
                    f"{slug}/primer/{p_slug}: primer word count {pwc} outside {PRIMER_MIN}-{PRIMER_MAX} (~2.5 min)"
                )
            for p in body:
                if MARKUP_RE.search(p):
                    errors.append(f"{slug}/primer/{p_slug}: body contains raw HTML/Markdown markup")

            cross_items.append((f"primer/{p_slug}", f"primer/{p_slug}", content_bigrams(body)))

        stops = dest.get("stops", [])
        if len(stops) != entry.get("stopCount"):
            errors.append(
                f"{slug}: stopCount mismatch (index={entry.get('stopCount')}, actual={len(stops)})"
            )

        total_hl = 0
        scope_counts = Counter()
        untagged_hl = 0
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

                h_scope = hl.get("scope")
                if h_scope is None:
                    untagged_hl += 1
                elif h_scope not in VALID_SCOPES:
                    errors.append(
                        f"{slug}/{s_slug}/{h_slug}: invalid scope {h_scope!r} (expected one of {VALID_SCOPES})"
                    )
                else:
                    scope_counts[h_scope] += 1

                body = hl.get("body", [])
                hwc = word_count(body)
                if not (HIGHLIGHT_MIN <= hwc <= HIGHLIGHT_MAX):
                    errors.append(
                        f"{slug}/{s_slug}/{h_slug}: highlight word count {hwc} outside {HIGHLIGHT_MIN}-{HIGHLIGHT_MAX} (~1.5 min)"
                    )
                for p in body:
                    if MARKUP_RE.search(p):
                        errors.append(f"{slug}/{s_slug}/{h_slug}: body contains raw HTML/Markdown markup")

                hl_bigrams = content_bigrams(body)
                shared = sorted(" ".join(b) for b in hl_bigrams & overview_bigrams)
                if len(shared) >= OVERLAP_WARN:
                    warnings.append(
                        f"{slug}/{s_slug}/{h_slug}: overlaps stop overview ({len(shared)} shared phrases: "
                        f"{', '.join(shared[:8])}) — cut the story from one place or drop the highlight"
                    )

                cross_items.append((s_slug, f"{s_slug}/{h_slug}", hl_bigrams))

        # Cross-stop / primer overlap check
        for i in range(len(cross_items)):
            g1, l1, b1 = cross_items[i]
            for j in range(i + 1, len(cross_items)):
                g2, l2, b2 = cross_items[j]
                if g1 == g2:
                    continue
                shared = sorted(" ".join(b) for b in b1 & b2)
                if len(shared) >= CROSS_OVERLAP_WARN:
                    warnings.append(
                        f"{slug}: cross-stop overlap between {l1} and {l2} ({len(shared)} shared phrases: "
                        f"{', '.join(shared[:8])}) — keep broader stories in one home"
                    )

        if total_hl != entry.get("highlightCount"):
            errors.append(
                f"{slug}: highlightCount mismatch (index={entry.get('highlightCount')}, actual={total_hl})"
            )

        tagged_hl = sum(scope_counts.values())
        if untagged_hl > 0:
            warnings.append(
                f"{slug}: {untagged_hl}/{total_hl} highlights missing 'scope' tag (backfill TODO)"
            )

        scope_summary = ""
        if tagged_hl > 0:
            parts = [
                f"{k} {scope_counts[k]} ({round(100 * scope_counts[k] / tagged_hl)}%)"
                for k in VALID_SCOPES
            ]
            scope_summary = f" | scopes: {', '.join(parts)}"

            if untagged_hl == 0:
                site_pct = scope_counts["site"] / tagged_hl
                macro_count = scope_counts["country"] + scope_counts["world"]
                if site_pct > 0.70:
                    warnings.append(
                        f"{slug}: {round(100 * site_pct)}% of highlights are 'site' (target is ~55% site / ~25-30% region / ~15-20% country+world)"
                    )
                if scope_counts["region"] == 0:
                    warnings.append(f"{slug}: no 'region' (City / Region) highlights")
                if macro_count == 0 and not any(p.get("scope") in ("country", "world") for p in primers):
                    warnings.append(f"{slug}: no 'country' or 'world' highlights or primers")

        primer_summary = f"{len(primers)} primers, " if primers else ""
        print(
            f"OK {dest.get('name')} ({slug}): {primer_summary}{len(stops)} stops, {total_hl} highlights{scope_summary}"
        )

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
