# Mithila Wedding — Madhubani Heritage (`mithila-wedding-001`)

Reusable wedding design built from the NYOTLY Design Library (Mithila Wedding collection). Status: **built and tested; Draft in the database** — publish from Admin → Templates when approved.

## 1. Theme specification
- **Identity:** traditional Mithila / Madhubani folk art — black-outlined, symmetrical, fish, peacock, lotus, bamboo, sun & moon, Kohbar.
- **Colours:** Vermilion `#C62828` · Turmeric `#F2C94C` · Leaf `#477A42` · Ivory `#FFF5E5` · Ink `#1B1715` · Antique gold `#B68A3A`.
- **Type:** Cormorant Garamond (names, headings) · Manrope (details) · Tiro Devanagari Hindi (blessings, verses, Maithili/Hindi names).
- **Restraint:** artwork frames the cover, banners each major section and decorates cards; every text area sits on plain ivory paper.

## 2. Artwork library and asset catalogue
- Originals (untouched, with SHA-256): `design-library/originals/mithila-wedding/batch-00 … batch-10`.
- Extracted lossless masters: `design-library/mithila-wedding/<category>/<asset>-v1.png`.
- Delivery (WebP, + `-800` variant): `public/library/mithila-wedding/<category>/<asset>-v1.webp`.
- Full metadata (id, occasion, theme, category, files, size, aspect, transparency + method, source sheet & crop box, usage, approval, version): `design-library/mithila-wedding/catalogue.json`. A public subset without internal paths feeds **Admin → Design library** (browse, search, filter by category/status, preview).
- Rebuild: `python3 -I scripts/art/mithila_library.py <folder with the 11 sheets>` (never overwrites originals).
- Transparency was verified per sheet: batches 2, 3, 4 and 6 have genuine alpha (cleaned: faint halo removed, stray specks dropped). Batches 7 and 9 have a near-opaque alpha channel (not real transparency) and were flattened onto ivory. Small items on the overview board had a clean white background and were cut out.

## 3. Section → artwork mapping
| Section | Artwork |
|---|---|
| Opening | Kohbar entrance split into frame + two door leaves; doors open onto the mandap (`door` engine opening, key / tap, Skip, music only after the guest's tap) |
| Cover | `mithila-wedding-cover` frame around names, date, time, city |
| Invitation card | `mithila-corner` (×4, mirrored), `mithila-wedding-divider` |
| Couple | `mithila-bride`, `mithila-groom` (demo; customers' photos replace them), floating `mithila-fish-pair` |
| Our story | milestones with motifs; floating `mithila-peacock` |
| Roots | `mithila-sun-moon` header; gotra, matrigotra, mool, village cards |
| Celebrations | `mithila-events-background` banner; per function: thali (Tilak), haldi bowl, mehendi hands, kalash (Matkor), havan (Vivah), Kohbar motif, sweets (Reception) |
| Sacred fire | custom section with `mithila-wedding-mandap` + a soft living flame glow |
| Venue / Gallery / RSVP | `mithila-venue-`, `-gallery-`, `-rsvp-background` banners |
| Good to know | Mithila functional icons per item type (dress, weather, stay, travel, food, parking, gift, contact, info) |
| Closing | `mithila-couple`, monogram, blessings, share |
Section artwork is loaded only when its section scrolls into view.

## 4. Customer customisation
All fields come from the shared Wedding library (`public/engine/library/wedding.js`): names (any script), date/time/city, invitation card (blessing, verse, hosts, request), couple (photo, bio, education, work, languages, message), story (milestones with photos, proposal, engagement, video), roots (per side: village, district, gotra, matrigotra, mool, heritage; traditions), family, any number of functions (date, time, venue, description, dress code, artwork or photo, card style, colour, countdown), custom sections, venues (map, parking, transport, accessibility), stay, gallery, good to know, contacts, FAQ, RSVP, closing, music. Every section can be switched off. Content is stored per invitation (immutable versions); the design and library are never modified by customer edits.

## 5. Reusable components and functionality
- Engine `door` opening (shared with Mandir Bagh), spotlight event cards, countdowns, gallery lightbox, maps, calendar links, share, music.
- **New (all designs):** RSVP extra questions — functions attending, dietary needs, accessibility, accommodation, transport — stored privately in `rsvps.details` (migration 000007), validated server-side against what the host switched on, visible to the host in Responses and the CSV export.
- **New (all designs):** “Good to know” items carry their icon key, so a design can show its own icon artwork.

## 6. Media standards
Decorative: transparent PNG master, ≥ 2400 px wide target. Cover/opening: ≥ 1170 × 2532. Delivery: WebP 86–90 quality with an 800 px variant. Never put names, dates or venues inside artwork.

## 7. Versioning and maintenance
- Library assets are versioned in the filename (`-v1`). A replacement is added as `-v2`; nothing referencing `-v1` changes.
- The template keeps its own snapshot (`public/engine/templates/mithila-wedding-001/assets`, built by `scripts/art/mithila_template.py`), so published invitations never change when the library changes. To adopt new artwork, rebuild the snapshot in a new template version.

## Artwork to regenerate (honest list)
The supplied sheets are 1536 × 1024 / 1774 × 887 composites, so **every extracted asset is below the 2400 px standard** (largest ≈ 780 px wide). It displays well on phones but is soft on large screens. Priority order:
1. **Cover frame** (`mithila-wedding-cover`, 447 × 838) — needs ~1170 × 2532, portrait, empty centre.
2. **Kohbar entrance** (455 × 838) — needs ~1170 × 2532; ideally doors as separate left/right layers.
3. **Functional icons** (14) — badge fill matches the paper, so backgrounds could not be removed cleanly; regenerate as transparent PNG.
4. **Small ritual items** (thali, haldi bowl, kalash, Kohbar motif, sweets, elephant) — only ~150 px on the overview board.
5. Bride, groom, couple, motifs, frames, backgrounds, rituals — usable, regenerate at ≥ 2400 px when possible.
6. Textures — not seamless (paper is stretched, not tiled).
7. Animation concepts — reference boards only (arrows, ghosted frames); the varmala, baraat and peacock movements would need individual frames or layered artwork to animate.
