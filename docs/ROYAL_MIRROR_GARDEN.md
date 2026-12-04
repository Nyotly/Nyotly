# Royal Mirror Garden — artwork library, inventory and outstanding work

Status: **artwork library built (4 Dec 2026); round 2 added the same day (card, arch, RSVP card, texture and hero options). The invitation is not built yet.** Publishing a design needs the founder's "Make it live".

## Where everything lives (permanent: stored in the repository, not in chat)
| What | Location |
|---|---|
| 46 untouched originals, with SHA-256 checksums | `design-library/originals/royal-mirror-garden/` (private, never deployed) |
| 141 production masters (lossless PNG, trimmed) | `design-library/royal-mirror-garden/<category>/rmg-NNN-<name>-v1.png` |
| Web delivery (WebP, plus `-800` for phones and `-128` petal sprites) | `public/library/royal-mirror-garden/<category>/` |
| **Manifest** (every original and asset, missing items, reserved numbers, audio) | `design-library/royal-mirror-garden/catalogue.json` |
| Public catalogue (shown in Admin → Design library) | `public/library/royal-mirror-garden/catalogue.json` |
| Design guidelines | `design-library/royal-mirror-garden/design-guidelines.md` |
| Licensing register (artwork and audio) | `design-library/royal-mirror-garden/licensing-register.md` |
| Inspection contact sheets | `design-library/royal-mirror-garden/previews/` |
| Rebuild script | `python3 -I scripts/art/rmg_library.py <upload folder>` (needs Pillow, numpy, scipy) |

Categories: `opening`, `florals`, `hero`, `motion`, `scroll`, `ornaments`, `frames`, `gate`, `textures`, `extras`.

Brief numbers are kept: files are named `rmg-NNN-…`. Extras use `rmg-xNN-…`. **Numbers 034–044 are reserved and unused.**

## What inspection found
- **Real transparency** exists in only 14 of the 46 originals. Of the other 32:
  - 27 sit on a painted white or checkerboard background;
  - 1 is on solid black;
  - 4 are full pictures (card front, card inside, flattened hero, sky).
  All cut-outs were made from these files.
- **Halos:** most of the alpha uploads carried a wide coloured glow (yellow, red or olive). It was cleared by thresholding, and each piece was checked on dark backgrounds.
- **Four uploads were exact repeats** (two in round 1, two in round 2). They are recorded in the manifest and stored once.
- **Text painted into the artwork:**
  - the RSVP card ("RSVP / Confirm Your Presence / Event Date / Event Venue") — not reusable;
  - the thank-you seal ("Thank You") — generic text, allowed with a note;
  - the motion concept board (labels 51–54) — reference only.
- **Off-identity items:**
  - the flattened hero (21) and the concept board (36) use maroon velvet drapes, and the hero also has a signature-like mark;
  - the petals and gate doors are more saturated than the pastel palette.
- **Size:** almost everything is 1024–2172 px. That is fine for phones. The desktop hero canvas (2880×1620) and several briefed sizes need larger artwork. Every affected asset is flagged in the manifest (`meets_brief_size`, `needs_regeneration`).

## Status meanings
- **approved:** passed inspection and is production-ready.
- **draft:** usable; check it on a real phone before launch.
- **regenerate:** kept, but it needs new artwork.

Current totals: 66 approved · 73 draft · 2 regenerate. Round 2 options are marked draft until the founder chooses one of each.

## Round 2 — options to choose from
- **001 card front:** 6 clean options (a–f). The grey smudge from v1 is gone.
- **045 empty gate arch:** 6 options, each with a transparent opening.
- **049 RSVP card:** 4 blank options (a, b, d, f), plus 2 with the word "RSVP" painted in (c, e).
- **023 / 033 textures:** 15 small tiles (paper, plaster, jali, marble, wall panel), plus 9 extra surfaces (lotus floral, damasks, satin, maroon velvet).
- **Hero:** 6 flattened panoramas (x53–x58), an alternative lotus pool and an ivory drape.
- Contact sheet: `design-library/royal-mirror-garden/previews/qc-sheet-3-round2.jpg`.

## Missing or incomplete against the brief

| No. | Item | State |
|---|---|---|
| 001 | Card front at 1200×1800 | round 2 supplied 6 clean options (≈440 px) — choose one, then regenerate it full size |
| 023 | Seamless ivory paper texture 1200×1200 | round 2 gave small tiles (≈240 px), not verified seamless |
| 028 | Family-blessings header ornament 1000×300 | not supplied — 026 wide divider can stand in |
| 030 | Landscape photo frame 1200×900 | not supplied |
| 031 | Mirror-work frame 1000×1000 | not supplied — round lotus frame used as stand-in |
| 033 | Seamless wall texture 1200×1200 | round 2 gave small jali / marble / wall tiles (≈240 px), not verified seamless |
| 045 | Empty gate arch, mobile + desktop | round 2 supplied 6 options (≈500 px) — choose one, then regenerate larger |
| 048 | Marigold toran at 2880×300 and 1320×220 | one 960 px master only |
| 049 | RSVP card illustration 900×1200 | round 2 supplied 4 blank options (≈330–470 px) + 2 with "RSVP" — choose one, then regenerate full size |
| 052 | Soft light rays 1600×1600 | not supplied (concept board only) |
| 053 | Seamless pond shimmer 1024×256 | not supplied |
| 054 | Long cloud strip 2000×600 | not supplied — 012 cloud bands can stand in |
| 055 | Shehnai / sitar instrumental loop 60–90 s | not supplied — licence required |
| 056 | Wax-seal break sound 1–2 s | not supplied — licence required |
| 057 | Palace gate opening sound 1–2 s | not supplied — licence required |
| hero | Hero layers at 2880×1620 (desktop) / 1320×2600 (mobile) | layers are 1536–2172 px wide; mobile works, desktop will be soft |

**Kept but should be regenerated (or used with the stated workaround):**

- `rmg-001-card-front-v1` (1024×1536) — The arched window carries a grey smudge (semi-transparent haze baked in). Usable only with a cream panel covering the window; regenerate with a clean window.
- `rmg-002-card-inside-v1` (1024×1536) — Smaller than the briefed size — fine on phones, regenerate larger for desktop.
- `rmg-005-wax-seal-v1` (317×308) — Cut from opening sheet round 4 (best seal). Small (≈330 px) — fine on phones; regenerate at 600 px+ for desktop.
- `rmg-011-sky-v1` (1672×941) — 1672×941 — below the 2880×1620 desktop canvas; foliage is painted into the top corners (cover with the drapes or crop). Regenerate larger without foliage.
- `rmg-026-divider-wide-v1` (831×191) — 820 px wide — below the 1600 px wide-divider spec.
- `rmg-029-frame-portrait-v1` (346×440) — ≈350×450 — far below the 900×1200 spec; regenerate for large photos.
- `rmg-031-frame-round-v1` (483×479) — Not mirror-work as briefed; ≈490 px; a pale patch remains inside the ring at top-left. Use with a circular CSS mask, or regenerate.
- `rmg-032-hanging-string-01-v1` (81×465) — Smaller than the briefed size — fine on phones, regenerate larger for desktop.
- `rmg-032-hanging-string-02-v1` (81×504) — Smaller than the briefed size — fine on phones, regenerate larger for desktop.
- `rmg-032-hanging-string-03-v1` (82×464) — Smaller than the briefed size — fine on phones, regenerate larger for desktop.
- `rmg-048-toran-marigold-v1` (955×383) — One 960 px master only — the 2880×300 desktop and 1320×220 mobile versions still need a wider regeneration.
- `rmg-050-thank-you-seal-v1` (334×438) — "Thank You" is painted into the seal (generic text, English only, no personal details). Regenerate blank if the screen must work in other languages.
- `rmg-x08-frame-portrait-gold-v1` (389×492) — Window was cream, so the cut-out window is ragged. Use a CSS mask shaped like the arch, or regenerate with a transparent window.
- Round-2 options and texture tiles are all small (≈240–600 px). They are flagged in the manifest; regenerate only the chosen ones.


## Audio still required
- 055 Shehnai or sitar loop (60–90 s)
- 056 Wax-seal break (1–2 s)
- 057 Gate opening (1–2 s)

All three must be original or commercially licensed. Record each in the licensing register before use.

## The invitation (live)
**Royal Mirror Garden** (`royal-mirror-garden-wedding-001`) is published as an Interactive Invitation Website (₹499, Wedding).
It was approved with "make it live" on 4 Dec 2026. Live preview: `/preview/royal-mirror-garden-wedding-001`.

- **Opening (`gatefold`, a new reusable engine opening in `public/engine/openings/gatefold.js`).**
  - The arched peacock doors (003/004) are closed over the card inside (002), with the lotus wax seal (005).
  - Corners (010) and elephants (007/008) stand around the card.
  - Tap the seal: it cracks, the doors swing open, light and real petals (020) follow, then the invitation appears.
  - Music starts only on that tap. Skip and Escape work. Reduced motion opens at once.
- **Cover.**
  - A layered palace garden: sky, two drifting clouds, palace wall, arches with cypress, mandap and pool.
  - Flickering diyas, swinging lanterns, swaying drapes and falling petals.
  - The names sit in the sky.
- **Invitation.** Text on paper texture (023) between the scroll rollers (021/022). It unrolls when it comes into view.
- **Other sections.**
  - Floral corners on the countdown, lanterns at the events, and a lotus divider on each event card.
  - The marigold toran (048) over the RSVP. The wax seal is the RSVP badge.
- **Closing.** The gate arch (option D, 045) with doors (046/047). The doors open onto the thank-you seal (050). Elephants appear on wide screens.
- **Not used yet.**
  - Card front 001 (the flaps already look like the card front).
  - Light rays 052, shimmer 053 and the gallery frames, which are still missing.
  - The gallery is off in the demo.
- **Files.**
  - `public/engine/templates/royal-mirror-garden-wedding-001/` (`config.js`, `theme.css`);
  - the migration `20261206000018_royal_mirror_garden_template.sql`;
  - the catalogue cover `public/img/designs/royal-mirror-garden*.webp`.

## Recommended next steps
1. **Choose, then regenerate:**
   - pick one option each for 001 (card), 045 (arch) and 049 (RSVP card), plus the textures;
   - regenerate only those at full size, as transparent PNGs. A checkerboard preview is not transparency;
   - still needed from scratch: 052 light rays, 053 shimmer, and the hero as separate layers at desktop size.
2. ~~Build the invitation on the existing engine~~: done and live (see above). Still to do: gallery frames and the RSVP cartouche.
3. Confirm the artwork's licence and source in the licensing register.
4. ~~Preview it, then publish only after "Make it live".~~ Published on 4 Dec 2026.

## Full inventory (generated from the manifest)

### Originals preserved (46 files · 4 repeat uploads were byte-identical and are recorded, not stored twice)

| # | File | Size | Format | Transparency | Use |
|---|---|---|---|---|---|
| 01 | `01-overview-sheet.webp` | 1536×1024 | WEBP RGB | none — white or checkerboard background painted in | reference only — combined overview |
| 02 | `02-opening-sheet-v1.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | reference only — superseded · repeat upload 8ff028c4 |
| 03 | `03-opening-sheet-v2.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | reference only — superseded |
| 04 | `04-opening-sheet-v3.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | reference only — superseded · repeat upload 54c74292 |
| 05 | `05-opening-sheet-v4.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | source of the wax seal |
| 06 | `06-opening-sheet-v5-broken-alpha.png` | 1536×1024 | PNG RGBA | genuine alpha | reference only — broken transparency |
| 07 | `07-card-front.webp` | 1024×1536 | WEBP RGBA | none (full picture) | asset (window needs cleaning) |
| 08 | `08-card-inside-peacocks.webp` | 1024×1536 | WEBP RGB | none (full picture) | asset |
| 09 | `09-flap-left.webp` | 946×1663 | WEBP RGBA | genuine alpha | asset |
| 10 | `10-flap-right.webp` | 946×1663 | WEBP RGBA | genuine alpha | asset |
| 11 | `11-lotus-medallion.webp` | 1254×1254 | WEBP RGBA | genuine alpha | asset |
| 12 | `12-lotus-tassel.webp` | 732×2148 | WEBP RGBA | genuine alpha | asset |
| 13 | `13-elephants-florals-sheet.webp` | 1536×1024 | WEBP RGBA | genuine alpha | reference only — haze cannot be removed cleanly |
| 14 | `14-elephant-facing-right.webp` | 1536×1024 | WEBP RGBA | genuine alpha | asset |
| 15 | `15-elephant-facing-left.webp` | 1536×1024 | WEBP RGBA | genuine alpha | asset |
| 16 | `16-spray-lotus-on-black.webp` | 1536×1024 | WEBP RGB | none — solid black background | asset (black removed) |
| 17 | `17-spray-rose.webp` | 1536×1024 | WEBP RGBA | genuine alpha | asset |
| 18 | `18-spray-marigold.webp` | 1536×1024 | WEBP RGBA | genuine alpha | asset |
| 19 | `19-corner-top-left.webp` | 1263×1246 | WEBP RGBA | genuine alpha | asset |
| 20 | `20-corner-bottom-right.webp` | 1254×1254 | WEBP RGBA | genuine alpha | asset |
| 21 | `21-hero-scene-composite.webp` | 1672×941 | WEBP RGB | none (full picture) | reference only — flattened, off-palette, signed |
| 22 | `22-sky.webp` | 1672×941 | WEBP RGB | none (full picture) | asset |
| 23 | `23-clouds-checker.webp` | 1672×941 | WEBP RGB | none — white or checkerboard background painted in | asset (colour-to-alpha) |
| 24 | `24-palace-wall-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 25 | `25-arches-cypress-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 26 | `26-mandap.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | asset (background removed) |
| 27 | `27-drapes.webp` | 1536×1024 | WEBP RGBA | genuine alpha | asset |
| 28 | `28-reflecting-pool-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 29 | `29-lanterns-x3-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 30 | `30-diyas-x2-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 31 | `31-petals-x6-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 32 | `32-roller-tassels-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 33 | `33-roller-pearls-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 34 | `34-scroll-sheet.webp` | 1536×1024 | WEBP RGB | none — white or checkerboard background painted in | source sheet |
| 35 | `35-gate-rsvp-sheet.webp` | 1536×1024 | WEBP RGB | none — white or checkerboard background painted in | source sheet |
| 36 | `36-motion-concepts-labelled.webp` | 1536×1024 | WEBP RGBA | genuine alpha | reference only — labelled concept board |
| 37 | `37-frames-sheet-a.webp` | 1536×1024 | WEBP RGB | none — white or checkerboard background painted in | source sheet |
| 38 | `38-frames-sheet-b.webp` | 1536×1024 | WEBP RGB | none — white or checkerboard background painted in | source sheet |
| 39 | `39-gates-extras-sheet.webp` | 1536×1024 | WEBP RGB | none — white or checkerboard background painted in | source sheet |
| 40 | `40-elephants-umbrella-sheet.webp` | 1536×1024 | WEBP RGB | none — white or checkerboard background painted in | source sheet |
| 41 | `41-round2-sheet-a.webp` | 1536×1024 | WEBP RGB | none — white or checkerboard background painted in | source sheet · repeat upload 1871726d |
| 42 | `42-round2-sheet-b.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | source sheet · repeat upload a54d4fb7 |
| 43 | `43-round2-sheet-c.webp` | 1672×941 | WEBP RGB | none — white or checkerboard background painted in | source sheet |
| 44 | `44-round2-sheet-d.png` | 1672×941 | PNG RGB | none — white or checkerboard background painted in | source sheet |
| 45 | `45-round2-sheet-e.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | source sheet |
| 46 | `46-round2-sheet-f.png` | 1672×941 | PNG RGB | none — white or checkerboard background painted in | source sheet |

### Invitation opening — 19 files

| No. | File | Size | Alpha | Status | From | Notes |
|---|---|---|---|---|---|---|
| 001 | `rmg-001-card-front-v1.png` | 1024×1536 | opaque | regenerate | 07 | The arched window carries a grey smudge (semi-transparent haze baked in). Usable only with a cream panel covering the window; regenerate with a clean window. |
| 002 | `rmg-002-card-inside-v1.png` | 1024×1536 | opaque | approved · regenerate | 08 | Smaller than the briefed size — fine on phones, regenerate larger for desktop. |
| 003 | `rmg-003-flap-left-v1.png` | 474×1648 | yes | approved | 09 |  |
| 004 | `rmg-004-flap-right-v1.png` | 511×1654 | yes | approved | 10 |  |
| 005 | `rmg-005-wax-seal-v1.png` | 317×308 | yes | draft · regenerate | 05 | Cut from opening sheet round 4 (best seal). Small (≈330 px) — fine on phones; regenerate at 600 px+ for desktop. |
| 006 | `rmg-006-tassel-v1.png` | 585×2126 | yes | approved | 12 |  |
| 007 | `rmg-007-elephant-left-v1.png` | 1423×1004 | yes | approved | 14 |  |
| 008 | `rmg-008-elephant-right-v1.png` | 1355×1005 | yes | approved | 15 |  |
| 009 | `rmg-009-spray-rose-v1.png` | 1475×1020 | yes | approved | 17 |  |
| 009 | `rmg-009-spray-marigold-v1.png` | 1484×973 | yes | draft | 18 | Heavy olive glow in the original; cleared by alpha threshold — check the edge softness on device. |
| 009 | `rmg-009-spray-lotus-v1.png` | 1512×979 | yes | draft | 16 | Supplied on solid black (no transparency); black removed. Petal edges may keep a thin dark fringe — check on ivory. |
| 010 | `rmg-010-corner-01-v1.png` | 1213×1205 | yes | approved | 19 |  |
| 010 | `rmg-010-corner-02-v1.png` | 1219×1229 | yes | approved | 20 |  |
| 001 | `rmg-001-card-front-opt-a-v1.png` | 395×472 | yes | draft · regenerate | 41 | Option for the closed card front — founder to choose one. Seal is painted in: place the separate 005 seal on top for the tap-to-open moment. ≈440 px wide; regenerate the chosen one at 1200×1800. |
| 001 | `rmg-001-card-front-opt-b-v1.png` | 451×601 | yes | draft · regenerate | 42 | Option for the closed card front — founder to choose one. Seal is painted in: place the separate 005 seal on top for the tap-to-open moment. ≈440 px wide; regenerate the chosen one at 1200×1800. |
| 001 | `rmg-001-card-front-opt-c-v1.png` | 411×509 | yes | draft · regenerate | 43 | Option for the closed card front — founder to choose one. Seal is painted in: place the separate 005 seal on top for the tap-to-open moment. ≈440 px wide; regenerate the chosen one at 1200×1800. |
| 001 | `rmg-001-card-front-opt-d-v1.png` | 442×589 | yes | draft · regenerate | 44 | Option for the closed card front — founder to choose one. Seal is painted in: place the separate 005 seal on top for the tap-to-open moment. ≈440 px wide; regenerate the chosen one at 1200×1800. |
| 001 | `rmg-001-card-front-opt-e-v1.png` | 372×489 | yes | draft · regenerate | 45 | Option for the closed card front — founder to choose one. Seal is painted in: place the separate 005 seal on top for the tap-to-open moment. ≈440 px wide; regenerate the chosen one at 1200×1800. |
| 001 | `rmg-001-card-front-opt-f-v1.png` | 436×529 | yes | draft · regenerate | 46 | Option for the closed card front — founder to choose one. Seal is painted in: place the separate 005 seal on top for the tap-to-open moment. ≈440 px wide; regenerate the chosen one at 1200×1800. |

### Royal Mirror Garden hero — 28 files

| No. | File | Size | Alpha | Status | From | Notes |
|---|---|---|---|---|---|---|
| 011 | `rmg-011-sky-v1.png` | 1672×941 | opaque | draft · regenerate | 22 | 1672×941 — below the 2880×1620 desktop canvas; foliage is painted into the top corners (cover with the drapes or crop). Regenerate larger without foliage. |
| 012 | `rmg-012-cloud-01-v1.png` | 1638×442 | yes | draft | 23 | Checkerboard painted in; separated by colour-to-alpha. Soft by nature — check the faint residue on dark skies. |
| 012 | `rmg-012-cloud-02-v1.png` | 1640×383 | yes | draft | 23 | As cloud-01. |
| 013 | `rmg-013-palace-wall-v1.png` | 2172×682 | yes | draft | 24 | Checkerboard removed. 2172 px wide — below the 2880 px desktop canvas. |
| 014 | `rmg-014-arches-cypress-v1.png` | 2117×704 | yes | draft | 25 | Checkerboard removed, including inside the arch openings. 2172 px wide. |
| 015 | `rmg-015-mandap-v1.png` | 1408×1009 | yes | draft | 26 | White background and the arch opening removed. The lanterns glow white at their centres — check that no holes appeared. |
| 016 | `rmg-016-drape-left-v1.png` | 588×1010 | yes | approved | 27 |  |
| 016 | `rmg-016-drape-right-v1.png` | 582×1012 | yes | approved | 27 |  |
| 017 | `rmg-017-reflecting-pool-v1.png` | 2172×691 | yes | draft | 28 | Checkerboard removed. 2172 px wide. |
| 018 | `rmg-018-lantern-01-v1.png` | 339×686 | yes | approved | 29 |  |
| 018 | `rmg-018-lantern-02-v1.png` | 319×706 | yes | approved | 29 |  |
| 018 | `rmg-018-lantern-03-v1.png` | 405×677 | yes | approved | 29 |  |
| 019 | `rmg-019-diya-01-v1.png` | 945×605 | yes | draft | 30 | Water reflection is soft; check the reflection edge on the pool. |
| 019 | `rmg-019-diya-02-v1.png` | 943×652 | yes | draft | 30 | Water reflection is soft; check the reflection edge on the pool. |
| 020 | `rmg-020-petal-01-v1.png` | 477×282 | yes | approved | 31 | Deep rose / magenta, more saturated than the blush palette; one yellow petal. |
| 020 | `rmg-020-petal-02-v1.png` | 502×324 | yes | approved | 31 |  |
| 020 | `rmg-020-petal-03-v1.png` | 455×284 | yes | approved | 31 | Pale petal — cut with a tighter key; check the white base. |
| 020 | `rmg-020-petal-04-v1.png` | 449×284 | yes | approved | 31 |  |
| 020 | `rmg-020-petal-05-v1.png` | 491×305 | yes | approved | 31 |  |
| 020 | `rmg-020-petal-06-v1.png` | 503×286 | yes | approved | 31 |  |
| 017 | `rmg-017-reflecting-pool-opt-b-v1.png` | 475×182 | yes | draft | 42 | Alternative to 017; ≈475 px wide. |
| 016 | `rmg-016-drape-ivory-opt-f-v1.png` | 187×404 | yes | draft | 46 | Single small drape (≈190 px); alternative to 016. |
| — | `rmg-x53-hero-panorama-a-v1.png` | 1528×327 | opaque | draft | 41 | Flattened panorama — one picture, so no parallax layers. ≈1536–1660 px wide: sharp on phones, soft on large desktops. Could serve as a simple hero backdrop or a reference for layer regeneration. |
| — | `rmg-x54-hero-panorama-b-v1.png` | 979×387 | opaque | draft | 42 | Flattened panorama — one picture, so no parallax layers. ≈1536–1660 px wide: sharp on phones, soft on large desktops. Could serve as a simple hero backdrop or a reference for layer regeneration. |
| — | `rmg-x55-hero-panorama-c-v1.png` | 919×371 | opaque | draft | 43 | Flattened panorama — one picture, so no parallax layers. ≈1536–1660 px wide: sharp on phones, soft on large desktops. Could serve as a simple hero backdrop or a reference for layer regeneration. |
| — | `rmg-x56-hero-panorama-d-v1.png` | 1363×329 | opaque | draft | 44 | Flattened panorama — one picture, so no parallax layers. ≈1536–1660 px wide: sharp on phones, soft on large desktops. Could serve as a simple hero backdrop or a reference for layer regeneration. |
| — | `rmg-x57-hero-panorama-e-v1.png` | 1528×289 | opaque | draft | 45 | Flattened panorama — one picture, so no parallax layers. ≈1536–1660 px wide: sharp on phones, soft on large desktops. Could serve as a simple hero backdrop or a reference for layer regeneration. Foot of the image is cut off. |
| — | `rmg-x58-hero-panorama-f-v1.png` | 1440×358 | opaque | draft | 46 | Flattened panorama — one picture, so no parallax layers. ≈1536–1660 px wide: sharp on phones, soft on large desktops. Could serve as a simple hero backdrop or a reference for layer regeneration. |

### Message scroll — 9 files

| No. | File | Size | Alpha | Status | From | Notes |
|---|---|---|---|---|---|---|
| 021 | `rmg-021-roller-top-v1.png` | 2112×670 | yes | approved | 32 |  |
| 022 | `rmg-022-roller-bottom-v1.png` | 2127×529 | yes | approved | 33 |  |
| 024 | `rmg-024-divider-small-v1.png` | 817×146 | yes | approved | 34 |  |
| 025 | `rmg-025-divider-medium-v1.png` | 816×112 | yes | approved | 34 |  |
| 026 | `rmg-026-divider-wide-v1.png` | 831×191 | yes | draft · regenerate | 34 | 820 px wide — below the 1600 px wide-divider spec. |
| 027 | `rmg-027-lotus-medallion-v1.png` | 1215×1223 | yes | draft | 11 | Strong red halo in the original cleared by alpha threshold — check the scalloped edge. |
| 023 | `rmg-023-texture-paper-a-v1.png` | 221×169 | opaque | draft · regenerate | 41 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 023 | `rmg-023-texture-plaster-c-v1.png` | 222×172 | opaque | draft · regenerate | 43 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 023 | `rmg-023-texture-paper-e-v1.png` | 265×190 | opaque | draft · regenerate | 45 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |

### Photo gallery — 17 files

| No. | File | Size | Alpha | Status | From | Notes |
|---|---|---|---|---|---|---|
| 029 | `rmg-029-frame-portrait-v1.png` | 346×440 | yes | draft · regenerate | 38 | ≈350×450 — far below the 900×1200 spec; regenerate for large photos. |
| 031 | `rmg-031-frame-round-v1.png` | 483×479 | yes | draft · regenerate | 37 | Not mirror-work as briefed; ≈490 px; a pale patch remains inside the ring at top-left. Use with a circular CSS mask, or regenerate. |
| 032 | `rmg-032-hanging-string-01-v1.png` | 81×465 | yes | approved · regenerate | 37 | Smaller than the briefed size — fine on phones, regenerate larger for desktop. |
| 032 | `rmg-032-hanging-string-02-v1.png` | 81×504 | yes | approved · regenerate | 37 | Smaller than the briefed size — fine on phones, regenerate larger for desktop. |
| 032 | `rmg-032-hanging-string-03-v1.png` | 82×464 | yes | approved · regenerate | 37 | Smaller than the briefed size — fine on phones, regenerate larger for desktop. |
| 033 | `rmg-033-texture-jali-a-v1.png` | 231×169 | opaque | draft · regenerate | 41 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-marble-a-v1.png` | 224×169 | opaque | draft · regenerate | 41 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-jali-c-v1.png` | 223×172 | opaque | draft · regenerate | 43 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-marble-c-v1.png` | 223×174 | opaque | draft · regenerate | 43 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-marble-d-v1.png` | 253×209 | opaque | draft · regenerate | 44 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-jali-d-v1.png` | 253×206 | opaque | draft · regenerate | 44 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-jali-e-v1.png` | 245×188 | opaque | draft · regenerate | 45 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-marble-pink-e-v1.png` | 265×188 | opaque | draft · regenerate | 45 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-wall-panel-e-v1.png` | 252×187 | opaque | draft · regenerate | 45 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-damask-emboss-f-v1.png` | 187×132 | opaque | draft · regenerate | 46 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-jali-f-v1.png` | 188×142 | opaque | draft · regenerate | 46 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| 033 | `rmg-033-texture-marble-f-v1.png` | 193×159 | opaque | draft · regenerate | 46 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |

### Closing gate & RSVP — 16 files

| No. | File | Size | Alpha | Status | From | Notes |
|---|---|---|---|---|---|---|
| 046 | `rmg-046-gate-door-left-v1.png` | 243×758 | yes | draft | 35 | Doors were painted side by side; separated at the gap. Maroon panels — richer than the pastel palette. |
| 047 | `rmg-047-gate-door-right-v1.png` | 239×759 | yes | draft | 35 | As the left door. |
| 048 | `rmg-048-toran-marigold-v1.png` | 955×383 | yes | draft · regenerate | 35 | One 960 px master only — the 2880×300 desktop and 1320×220 mobile versions still need a wider regeneration. |
| 050 | `rmg-050-thank-you-seal-v1.png` | 334×438 | yes | draft · regenerate | 35 | "Thank You" is painted into the seal (generic text, English only, no personal details). Regenerate blank if the screen must work in other languages. |
| 045 | `rmg-045-gate-arch-opt-a-v1.png` | 505×486 | yes | draft | 41 | Empty arch — the opening is transparent. ≈500 px wide; regenerate the chosen one larger for desktop. |
| 045 | `rmg-045-gate-arch-opt-b-v1.png` | 575×603 | yes | draft | 42 | Empty arch — the opening is transparent. ≈500 px wide; regenerate the chosen one larger for desktop. |
| 045 | `rmg-045-gate-arch-opt-c-v1.png` | 601×521 | yes | draft | 43 | Empty arch — the opening is transparent. ≈500 px wide; regenerate the chosen one larger for desktop. |
| 045 | `rmg-045-gate-arch-opt-d-v1.png` | 584×592 | yes | draft | 44 | Empty arch — the opening is transparent. ≈500 px wide; regenerate the chosen one larger for desktop. |
| 045 | `rmg-045-gate-arch-opt-e-v1.png` | 498×494 | yes | draft | 45 | Empty arch — the opening is transparent. ≈500 px wide; regenerate the chosen one larger for desktop. |
| 045 | `rmg-045-gate-arch-opt-f-v1.png` | 560×521 | yes | draft | 46 | Empty arch — the opening is transparent. ≈500 px wide; regenerate the chosen one larger for desktop. |
| 049 | `rmg-049-rsvp-card-opt-a-v1.png` | 457×472 | yes | draft · regenerate | 41 | Blank, reusable. ≈330–470 px; regenerate the chosen one at 900×1200. |
| 049 | `rmg-049-rsvp-card-opt-b-v1.png` | 473×393 | yes | draft · regenerate | 42 | Landscape shape. Blank, reusable. ≈330–470 px; regenerate the chosen one at 900×1200. |
| 049 | `rmg-049-rsvp-card-opt-d-v1.png` | 328×524 | yes | draft · regenerate | 44 | Tall shape. Blank, reusable. ≈330–470 px; regenerate the chosen one at 900×1200. |
| 049 | `rmg-049-rsvp-card-opt-f-v1.png` | 364×540 | yes | draft · regenerate | 46 | Tall, two writing lines. Blank, reusable. ≈330–470 px; regenerate the chosen one at 900×1200. |
| 049 | `rmg-049-rsvp-card-titled-opt-c-v1.png` | 422×500 | yes | draft · regenerate | 43 | Carries the generic word "RSVP" only (no personal details) — English only. Prefer a blank card. |
| 049 | `rmg-049-rsvp-card-titled-opt-e-v1.png` | 425×502 | yes | draft · regenerate | 45 | Carries the generic word "RSVP" only (no personal details) — English only. Prefer a blank card. |

### Extras (not in the brief) — 52 files

| No. | File | Size | Alpha | Status | From | Notes |
|---|---|---|---|---|---|---|
| — | `rmg-x01-scroll-panel-v1.png` | 646×1006 | yes | draft | 34 | Opaque paper inside the frame (intended). |
| — | `rmg-x02-medallion-maroon-v1.png` | 389×382 | yes | approved | 34 |  |
| — | `rmg-x03-corner-maroon-v1.png` | 376×351 | yes | approved | 34 |  |
| — | `rmg-x04-divider-lotus-gold-v1.png` | 525×142 | yes | approved | 35 |  |
| — | `rmg-x05-divider-knot-v1.png` | 425×106 | yes | approved | 35 |  |
| — | `rmg-x06-diya-bowl-v1.png` | 456×250 | yes | approved | 35 |  |
| — | `rmg-x07-arch-peacock-frame-v1.png` | 508×498 | yes | approved | 37 |  |
| — | `rmg-x08-frame-portrait-gold-v1.png` | 389×492 | yes | regenerate | 37 | Window was cream, so the cut-out window is ragged. Use a CSS mask shaped like the arch, or regenerate with a transparent window. |
| — | `rmg-x09-toran-jasmine-rose-v1.png` | 697×442 | yes | approved | 37 |  |
| — | `rmg-x10-lantern-jasmine-large-v1.png` | 223×507 | yes | approved | 37 |  |
| — | `rmg-x11-lantern-jasmine-small-v1.png` | 186×473 | yes | approved | 37 |  |
| — | `rmg-x12-arch-bougainvillea-v1.png` | 417×470 | yes | approved | 38 |  |
| — | `rmg-x13-frame-oval-v1.png` | 364×466 | yes | approved | 38 |  |
| — | `rmg-x14-cartouche-v1.png` | 367×432 | yes | approved | 38 |  |
| — | `rmg-x15-divider-lotus-bar-v1.png` | 575×108 | yes | approved | 38 |  |
| — | `rmg-x16-divider-lotus-vine-v1.png` | 691×118 | yes | approved | 38 |  |
| — | `rmg-x17-lotus-bell-string-01-v1.png` | 66×308 | yes | approved | 38 |  |
| — | `rmg-x18-lotus-bell-string-02-v1.png` | 82×394 | yes | approved | 38 |  |
| — | `rmg-x19-lotus-bell-string-03-v1.png` | 66×307 | yes | approved | 38 |  |
| — | `rmg-x20-toran-jasmine-bells-v1.png` | 652×402 | yes | approved | 38 |  |
| — | `rmg-x21-diya-gold-v1.png` | 239×220 | yes | approved | 38 |  |
| — | `rmg-x22-diya-lotus-v1.png` | 289×217 | yes | approved | 38 |  |
| — | `rmg-x23-gate-open-v1.png` | 589×530 | yes | draft | 39 | Doors are part of the image; use 046/047 for animation. |
| — | `rmg-x24-gate-closed-v1.png` | 440×530 | yes | draft | 39 | Doors are part of the image — closest candidate for 045; regenerate the empty arch. |
| — | `rmg-x25-cartouche-lotus-v1.png` | 453×372 | yes | approved | 39 |  |
| — | `rmg-x26-ribbon-maroon-v1.png` | 489×133 | yes | approved | 39 |  |
| — | `rmg-x27-drape-swag-v1.png` | 464×439 | yes | approved | 39 |  |
| — | `rmg-x28-birdcage-v1.png` | 235×400 | yes | approved | 39 |  |
| — | `rmg-x29-lantern-gold-v1.png` | 145×409 | yes | approved | 39 |  |
| — | `rmg-x30-bougainvillea-cascade-v1.png` | 273×403 | yes | approved | 39 |  |
| — | `rmg-x31-ribbon-ivory-v1.png` | 446×111 | yes | approved | 39 |  |
| — | `rmg-x32-plaque-lotus-v1.png` | 436×318 | yes | approved | 39 |  |
| — | `rmg-x33-elephants-chhatri-v1.png` | 695×517 | yes | approved | 40 |  |
| — | `rmg-x34-frame-arch-floral-v1.png` | 371×509 | yes | approved | 40 |  |
| — | `rmg-x35-frame-oval-lotus-v1.png` | 397×506 | yes | approved | 40 |  |
| — | `rmg-x36-jasmine-string-01-v1.png` | 76×437 | yes | approved | 40 |  |
| — | `rmg-x37-jasmine-string-02-v1.png` | 78×469 | yes | approved | 40 |  |
| — | `rmg-x38-jasmine-string-03-v1.png` | 73×435 | yes | approved | 40 |  |
| — | `rmg-x39-toran-jasmine-v1.png` | 678×346 | yes | approved | 40 |  |
| — | `rmg-x40-bell-large-v1.png` | 198×471 | yes | approved | 40 |  |
| — | `rmg-x41-bell-small-v1.png` | 152×336 | yes | approved | 40 |  |
| — | `rmg-x42-texture-floral-lotus-a-v1.png` | 220×169 | opaque | draft | 41 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| — | `rmg-x43-texture-damask-gold-a-v1.png` | 207×169 | opaque | draft | 41 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| — | `rmg-x44-texture-velvet-maroon-a-v1.png` | 230×170 | opaque | draft | 41 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. Maroon — accents only. |
| — | `rmg-x45-texture-floral-vine-c-v1.png` | 215×172 | opaque | draft | 43 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| — | `rmg-x46-texture-damask-maroon-c-v1.png` | 223×174 | opaque | draft | 43 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. Maroon — accents only. |
| — | `rmg-x47-texture-satin-champagne-c-v1.png` | 215×174 | opaque | draft | 43 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| — | `rmg-x48-texture-damask-ivory-d-v1.png` | 253×193 | opaque | draft | 44 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| — | `rmg-x49-texture-velvet-maroon-d-v1.png` | 253×235 | opaque | draft | 44 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. Maroon — accents only. |
| — | `rmg-x50-texture-damask-ivory-e-v1.png` | 250×189 | opaque | draft | 45 | Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless. |
| — | `rmg-x51-jali-panel-b-v1.png` | 239×394 | yes | approved | 42 |  |
| — | `rmg-x52-paper-torn-b-v1.png` | 264×385 | yes | approved | 42 |  |
