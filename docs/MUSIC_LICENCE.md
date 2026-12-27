# NYOTLY Background Music — Licence Record

**Status:** cleared for commercial use · **Owner:** NYOTLY · **Date:** 25 November 2026

## The tracks

| ID | Title | Mood | Used for (default) | Length |
|---|---|---|---|---|
| `romantic-raag` | Romantic Raag | romantic | Weddings, engagements, anniversaries | 65 s loop |
| `cheerful-day` | Cheerful Day | cheerful | Birthdays, baby celebrations, parties | 69 s loop |
| `devotional-dawn` | Devotional Dawn | devotional | Pujas, housewarming / Griha Pravesh | 64 s loop |
| `elegant-evening` | Elegant Evening | elegant | Corporate, education, personal, international | 63 s loop |
| `festive-lights` | Festive Lights | festive | Festivals | 65 s loop |
| `shubh-milan` | Shubh Milan | soft wedding | Nyota Wedding only (made 27 December 2026) | 85 s, ends in quiet and repeats |

## Why the licence is certain

These are **original compositions created for NYOTLY**. They were not downloaded, licensed or adapted from anyone:

- Every note, instrument and effect is generated mathematically by `scripts/music/compose.py` (Shubh Milan: `scripts/music/nyota_wedding.py`), which is in this repository. Anyone can read it and regenerate the audio exactly.
- No samples, loops, recordings, presets or third-party audio of any kind are used.
- The melodies are newly written, using traditional scales (for example Yaman, Bhairav, major) that are public musical heritage and not owned by anyone.

NYOTLY therefore owns all rights in the recordings and may use them commercially without limit: in invitations, on the website, in marketing, and in downloadable or shared invitations. No attribution is required.

## Technical

- Encoded at matched, gentle loudness (−20 LUFS), in AAC (`.m4a`, for Safari/iPhone) and Opus (`.webm`, for other browsers), about 0.6–0.85 MB each.
- File names carry a version (`.v1.`) so they can be cached for a long time and updated safely.
- They are served from Cloudflare's edge with the site's static files. When Cloudflare R2 is enabled, the files can move to R2 without code changes beyond the URL in `public/engine/music/library.js`.

## Adding music later

Any future track must have one of the following before it is added to `library.js`:
1. created in-house (like these), or
2. a written licence that permits commercial use inside a paid product, with no per-play reporting, stored in this folder next to this record.
