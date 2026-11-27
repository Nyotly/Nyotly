# Luxury Ivory Floral Wedding (`ivory-floral-wedding-001`)

Status: **live (published 27 Nov 2026).** Desktop & laptop layout (landscape ≥ 900px): envelope stands centred on an ivory table, two-part cover (couple left, words right), celebrations in a 3-column grid, lily corners frame the page (≥ 1240px). Phones unchanged. Preview: `/preview/ivory-floral-wedding-001`.

## Experience
1. **Opening (`flaps`, new reusable engine opening — `public/engine/openings/flaps.js`)**: full-screen embossed envelope; four independently layered artwork flaps meet under the lotus wax seal. Tap the seal → it presses in, light escapes through the seams, the flaps fold away (top up, bottom down, sides out), the invitation is revealed. Skip button, Escape, music toggle; music only starts from the guest's tap; reduced motion opens instantly.
2. **Cover**: couple under the floral arch with lanterns; names (Playfair Display) in the open space above them; date, time, city.
3. **Invitation card** inside the arch frame (blessing in Devanagari, hosts, request, names, message).
4. **Save the date**: new **scratch-to-reveal** day · month · year under gold foil (finger, mouse; keyboard Enter reveals; reduced-motion: tap reveals) + live countdown. Engine option `config.scratchDate` — any design can enable it.
5. Couple · story · celebrations (each function with its champagne-gold icon, per-event calendar + directions) · venue with Google Maps · gallery · good to know · RSVP (functions + dietary questions) · closing with share and WhatsApp.
Floral corners sway gently on the countdown and closing; all motion respects reduced-motion.

## Typography
Couple names: Playfair Display (high-contrast serif) · headings and event names: Cormorant Garamond · dates, times, venues, labels: Manrope · Hindi: Tiro Devanagari Hindi.

## Artwork library
`design-library/ivory-floral-wedding/` (masters, `catalogue.json`) · `design-library/originals/ivory-floral-wedding/` (all 18 uploads, untouched, SHA-256) · `public/library/ivory-floral-wedding/` (WebP delivery + public catalogue; visible in Admin → Design library). Rebuild: `python3 -I scripts/art/ivory_library.py <upload folder>`.

| Category | Assets | Transparency |
|---|---|---|
| Envelope | back (852×1846), flaps top 1523×780, bottom 1510×763, left 760×2038, right 765×2048 | flaps: genuine alpha ✔ |
| Wax seal | 1167×1194 | genuine ✔ |
| Cover scene | 852×1846 | opaque |
| Arch frame | 1079×1448 | genuine ✔ |
| Floral corner | 1237×1246 | genuine ✔ (faint outer haze removed) |
| Gold foil, ivory paper | 1254², 852×1846 | opaque |
| Timeline icons ×7 | mehendi, haldi, sangeet, baraat, vivah, dinner, reception (~440×365 each, from sheet 16) | genuine ✔ |

Not used as assets (kept as originals for reference): sheets 02 and 03 (combined sheets, Mithila-style), and sheets 15, 17, 18 — **their transparent-looking background is a painted checkerboard, not real transparency**.

## Regeneration list
- Cover scene, envelope back and paper are 852×1846 — sharp on phones, soft on large screens; ideal 1170×2532.
- Icons are ~440 px; ideal 800 px each as separate transparent PNGs.
- Optional for later: a floral divider strip (2400×400) — the "Dividers" category is empty for now (the engine's line ornament is used).
