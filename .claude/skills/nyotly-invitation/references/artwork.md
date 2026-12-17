# Invitation artwork

## Pipeline (see `design-library/README.md`)
1. **Originals:** `design-library/originals/<theme>/`. Never edited, never deleted, never deployed. SHA-256 recorded.
2. **Masters:** `design-library/<theme>/<category>/<prefix>-NNN-<name>-v1.png`. Lossless, trimmed, real transparency, halos removed.
3. **Delivery:** `public/library/<theme>/<category>/…-v1.webp`, plus `-800` for phones (and `-128` for sprites).
4. **Manifest:** `design-library/<theme>/catalogue.json`, listing every original and asset with status, reuse tags, `meets_brief_size` and `needs_regeneration`. Public copy: `public/library/<theme>/catalogue.json`.
5. **Licensing register:** `design-library/<theme>/licensing-register.md`, recording who made each piece, how, rights and date.
6. **Rebuild script:** `scripts/art/<theme>_library.py` (run with `python3 -I`).

A replacement asset ships as `-v2`. Published invitations keep the file they used, so never overwrite a delivered file.

## Reuse first
- Shared florals, frames, dividers, torans, bells, lanterns, diyas, petals and drapes are listed with `reuse` tags in `design-library/README.md`.
- Reference them by path; never copy them.
- Theme-specific scenery (palace wall, arches, mandap, pool, sky, card panels) is not for reuse.

## Inspection checklist for new art
- Real alpha: no painted checkerboard or white box. Check on both dark and light grounds.
- No halos or colour fringes, no text painted into the art (unless deliberately generic), and no signatures or watermarks.
- Size: phones need the long edge ≥ 1600 px for full-bleed layers; the desktop hero canvas is 2880×1620.
- Palette matches the design's `theme.palette`; flag any over-saturated pieces.
- Cultural care:
  - deities, sacred symbols and ritual objects must be drawn respectfully and placed correctly (never under feet, never cropped carelessly);
  - Mithila, Pichwai and other folk styles must be credited as styles, without imitating a specific living artist.

## What Claude can make directly
- SVG ornaments: borders, jaali, rangoli and mandala geometry, dividers, ribbons, seals.
- Procedural paper, silk and foil textures (CSS or SVG).
- Layered compositions from supplied art.
- Optimise SVGs with `npx svgo@4.1.0`. Raster conversion uses sharp, as in `scripts/art/phone-shots.cjs`.

Painterly illustration (florals, palaces, mandaps, figures) comes from the owner's commissioned or generated artwork. Record its source in the licensing register before it ships.
