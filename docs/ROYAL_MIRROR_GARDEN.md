# Royal Mirror Garden — artwork library, inventory and outstanding work

Status: **artwork library built (4 Dec 2026). The invitation is not built yet.** Publishing a design needs the founder's "Make it live".

## Where everything lives (permanent: stored in the repository, not in chat)
| What | Location |
|---|---|
| 40 untouched originals, with SHA-256 checksums | `design-library/originals/royal-mirror-garden/` (private, never deployed) |
| 89 production masters (lossless PNG, trimmed) | `design-library/royal-mirror-garden/<category>/rmg-NNN-<name>-v1.png` |
| Web delivery (WebP, plus `-800` for phones and `-128` petal sprites) | `public/library/royal-mirror-garden/<category>/` |
| **Manifest** (every original and asset, missing items, reserved numbers, audio) | `design-library/royal-mirror-garden/catalogue.json` |
| Public catalogue (shown in Admin → Design library) | `public/library/royal-mirror-garden/catalogue.json` |
| Design guidelines | `design-library/royal-mirror-garden/design-guidelines.md` |
| Licensing register (artwork and audio) | `design-library/royal-mirror-garden/licensing-register.md` |
| Inspection contact sheets | `design-library/royal-mirror-garden/previews/` |
| Rebuild script | `python3 -I scripts/art/rmg_library.py <upload folder>` (needs Pillow, numpy, scipy) |

Categories: `opening`, `florals`, `hero`, `motion`, `scroll`, `ornaments`, `frames`, `gate`, `extras`.

Brief numbers are kept: files are named `rmg-NNN-…`. Extras use `rmg-xNN-…`. **Numbers 034–044 are reserved and unused.**

## What inspection found
- **Real transparency** exists in only 14 of the 40 originals. Of the other 26:
  - 21 sit on a painted white or checkerboard background;
  - 1 is on solid black;
  - 4 are full pictures (card front, card inside, flattened hero, sky).
  All cut-outs were made from these files.
- **Halos:** most of the alpha uploads carried a wide coloured glow (yellow, red or olive). It was cleared by thresholding, and each piece was checked on dark backgrounds.
- **Two uploads were exact repeats.** They are recorded in the manifest and stored once.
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

Current totals: 64 approved · 23 draft · 2 regenerate.

## Missing or incomplete against the brief
| No. | Item | State |
|---|---|---|
| 001 | Card front with a clean name window | supplied, needs regeneration (grey smudge) |
| 023 | Seamless ivory paper texture 1200×1200 | not supplied (034 scroll panel is framed, not seamless) |
| 028 | Family-blessings header ornament 1000×300 | not supplied — 026 wide divider can stand in |
| 030 | Landscape photo frame 1200×900 | not supplied |
| 031 | Mirror-work frame 1000×1000 | not supplied — round lotus frame used as stand-in |
| 033 | Seamless wall texture 1200×1200 | not supplied |
| 045 | Empty gate arch / toran frame (mobile + desktop) | not supplied — only gates with doors painted in (x-gate-closed / x-gate-open) |
| 048 | Marigold toran at 2880×300 and 1320×220 | one 960 px master only |
| 049 | RSVP card illustration (blank) | supplied with text painted in ("RSVP", "Event Date", "Event Venue") — not reusable; blank cartouches x10/x23/x30 can stand in |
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

## Audio still required
- 055 Shehnai or sitar loop (60–90 s)
- 056 Wax-seal break (1–2 s)
- 057 Gate opening (1–2 s)

All three must be original or commercially licensed. Record each in the licensing register before use.

## Recommended next steps
1. **Regenerate first, highest value first:**
   - 001 card front with a clean window;
   - 045 empty gate arch;
   - 049 blank RSVP card;
   - 023 and 033 seamless textures;
   - 052 light rays and 053 shimmer;
   - desktop-size hero layers.
   Ask for transparent PNG output. Checkerboard previews are not transparency.
2. **Build the invitation on the existing engine:**
   - opening: card plus flaps plus wax seal, like the `flaps` opening;
   - parallax hero from the layers;
   - scroll section, gallery with CSS-masked frames, gate doors, and RSVP on a blank cartouche.
   Mobile first, reduced motion respected, music only on tap.
3. Confirm the artwork's licence and source in the licensing register.
4. Preview it, then publish only after "Make it live".

## Full inventory (generated from the manifest)
### Originals preserved (40 files · 2 repeat uploads were byte-identical and are recorded, not stored twice)

| # | File | Size | Format | Transparency | Use |
|---|---|---|---|---|---|
| 01 | `01-overview-sheet.webp` | 1536×1024 | WEBP RGB | none — white or checkerboard background painted in | reference only — combined overview |
| 02 | `02-opening-sheet-v1.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | reference only — superseded · repeat upload 8ff028c4 |
| 03 | `03-opening-sheet-v2.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | reference only — superseded |
| 04 | `04-opening-sheet-v3.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | reference only — superseded · repeat upload 54c74292 |
| 05 | `05-opening-sheet-v4.png` | 1536×1024 | PNG RGB | none — white or checkerboard background painted in | source of the wax seal |
| 06 | `06-opening-sheet-v5-broken-alpha.png` | 1536×1024 | PNG RGBA | genuine alpha | reference only — broken transparency |
| 07 | `07-card-front.webp` | 1024×1536 | WEBP RGBA | none | asset (window needs cleaning) |
| 08 | `08-card-inside-peacocks.webp` | 1024×1536 | WEBP RGB | none | asset |
| 09 | `09-flap-left.webp` | 946×1663 | WEBP RGBA | genuine alpha | asset |
| 10 | `10-flap-right.webp` | 946×1663 | WEBP RGBA | genuine alpha | asset |
| 11 | `11-lotus-medallion.webp` | 1254×1254 | WEBP RGBA | genuine alpha | asset |
| 12 | `12-lotus-tassel.webp` | 732×2148 | WEBP RGBA | genuine alpha | asset |
| 13 | `13-elephants-florals-sheet.webp` | 1536×1024 | WEBP RGBA | genuine alpha | reference only — haze cannot be removed cleanly |
| 14 | `14-elephant-facing-right.webp` | 1536×1024 | WEBP RGBA | genuine alpha | asset |
| 15 | `15-elephant-facing-left.webp` | 1536×1024 | WEBP RGBA | genuine alpha | asset |
| 16 | `16-spray-lotus-on-black.webp` | 1536×1024 | WEBP RGB | none | asset (black removed) |
| 17 | `17-spray-rose.webp` | 1536×1024 | WEBP RGBA | genuine alpha | asset |
| 18 | `18-spray-marigold.webp` | 1536×1024 | WEBP RGBA | genuine alpha | asset |
| 19 | `19-corner-top-left.webp` | 1263×1246 | WEBP RGBA | genuine alpha | asset |
| 20 | `20-corner-bottom-right.webp` | 1254×1254 | WEBP RGBA | genuine alpha | asset |
| 21 | `21-hero-scene-composite.webp` | 1672×941 | WEBP RGB | none | reference only — flattened, off-palette, signed |
| 22 | `22-sky.webp` | 1672×941 | WEBP RGB | none | asset |
| 23 | `23-clouds-checker.webp` | 1672×941 | WEBP RGB | none — white or checkerboard background painted in | asset (colour-to-alpha) |
| 24 | `24-palace-wall-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 25 | `25-arches-cypress-checker.webp` | 2172×724 | WEBP RGB | none — white or checkerboard background painted in | asset (background removed) |
| 26 | `26-mandap.png` | 1536×1024 | PNG RGB | none | asset (background removed) |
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

### Invitation opening — 13 files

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

### Royal Mirror Garden hero — 20 files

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

### Message scroll — 6 files

| No. | File | Size | Alpha | Status | From | Notes |
|---|---|---|---|---|---|---|
| 021 | `rmg-021-roller-top-v1.png` | 2112×670 | yes | approved | 32 |  |
| 022 | `rmg-022-roller-bottom-v1.png` | 2127×529 | yes | approved | 33 |  |
| 024 | `rmg-024-divider-small-v1.png` | 817×146 | yes | approved | 34 |  |
| 025 | `rmg-025-divider-medium-v1.png` | 816×112 | yes | approved | 34 |  |
| 026 | `rmg-026-divider-wide-v1.png` | 831×191 | yes | draft · regenerate | 34 | 820 px wide — below the 1600 px wide-divider spec. |
| 027 | `rmg-027-lotus-medallion-v1.png` | 1215×1223 | yes | draft | 11 | Strong red halo in the original cleared by alpha threshold — check the scalloped edge. |

### Photo gallery — 5 files

| No. | File | Size | Alpha | Status | From | Notes |
|---|---|---|---|---|---|---|
| 029 | `rmg-029-frame-portrait-v1.png` | 346×440 | yes | draft · regenerate | 38 | ≈350×450 — far below the 900×1200 spec; regenerate for large photos. |
| 031 | `rmg-031-frame-round-v1.png` | 483×479 | yes | draft · regenerate | 37 | Not mirror-work as briefed; ≈490 px; a pale patch remains inside the ring at top-left. Use with a circular CSS mask, or regenerate. |
| 032 | `rmg-032-hanging-string-01-v1.png` | 81×465 | yes | approved · regenerate | 37 | Smaller than the briefed size — fine on phones, regenerate larger for desktop. |
| 032 | `rmg-032-hanging-string-02-v1.png` | 81×504 | yes | approved · regenerate | 37 | Smaller than the briefed size — fine on phones, regenerate larger for desktop. |
| 032 | `rmg-032-hanging-string-03-v1.png` | 82×464 | yes | approved · regenerate | 37 | Smaller than the briefed size — fine on phones, regenerate larger for desktop. |

### Closing gate & RSVP — 4 files

| No. | File | Size | Alpha | Status | From | Notes |
|---|---|---|---|---|---|---|
| 046 | `rmg-046-gate-door-left-v1.png` | 243×758 | yes | draft | 35 | Doors were painted side by side; separated at the gap. Maroon panels — richer than the pastel palette. |
| 047 | `rmg-047-gate-door-right-v1.png` | 239×759 | yes | draft | 35 | As the left door. |
| 048 | `rmg-048-toran-marigold-v1.png` | 955×383 | yes | draft · regenerate | 35 | One 960 px master only — the 2880×300 desktop and 1320×220 mobile versions still need a wider regeneration. |
| 050 | `rmg-050-thank-you-seal-v1.png` | 334×438 | yes | draft · regenerate | 35 | "Thank You" is painted into the seal (generic text, English only, no personal details). Regenerate blank if the screen must work in other languages. |

### Extras (not in the brief) — 41 files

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
