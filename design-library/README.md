# NYOTLY design library

> **Wedding artwork: start with the master library.** Every wedding piece, old and new, is searchable in one place: `docs/WEDDING_ASSET_LIBRARY.md`. Search it before making or asking for anything new.

The permanent home of all invitation artwork. Everything here is in the repository, so any future session, or any developer, can find it without re-uploading.

| Theme | Originals (private) | Masters + manifest | Web delivery | Documentation |
|---|---|---|---|---|
| Mithila Wedding — Madhubani Heritage | `originals/mithila-wedding/` | `mithila-wedding/catalogue.json` | `public/library/mithila-wedding/` | `docs/MITHILA_WEDDING.md` |
| Luxury Ivory Floral Wedding | `originals/ivory-floral-wedding/` | `ivory-floral-wedding/catalogue.json` | `public/library/ivory-floral-wedding/` | `docs/IVORY_FLORAL_WEDDING.md` |
| **Royal Mirror Garden** | `originals/royal-mirror-garden/` | `royal-mirror-garden/catalogue.json` | `public/library/royal-mirror-garden/` | `docs/ROYAL_MIRROR_GARDEN.md`, `royal-mirror-garden/design-guidelines.md`, `royal-mirror-garden/licensing-register.md` |

## Rules
- **Originals are never edited or deleted.** Each theme's script copies them byte-for-byte and records SHA-256 checksums.
- **Masters** are lossless PNG.
  - **Delivery files** are WebP: full size, plus `-800` for phones.
  - Pages use delivery files only.
- **Versions:** a replacement asset ships as `-v2`. Published invitations keep their own copy, so they never change.
- **Rebuild** with `python3 -I scripts/art/<theme>_library.py <upload folder>` (Royal Mirror Garden: `rmg_library.py`).
- **Admin → Design library** lists every theme's public catalogue.

## Reusing artwork across themes
Assets are shared **by reference**: point a new design at the existing file in `public/library/<theme>/…`, and never copy it. Each asset in the Royal Mirror Garden manifest has a `reuse` tag, listing the occasions it suits (`all` = any design).

Theme-specific scenery is **not** for reuse in unrelated designs: the palace wall, arches, mandap, pool, sky and card panels.

Reusable today (Royal Mirror Garden):
- **Florals:** `rmg-009-spray-rose-v1` (wedding, anniversary, birthday, engagement); `rmg-009-spray-marigold-v1` (wedding, puja, haldi); `rmg-009-spray-lotus-v1` (wedding, puja, anniversary); `rmg-010-corner-01-v1` (wedding, anniversary, engagement); `rmg-010-corner-02-v1` (wedding, anniversary, engagement); `rmg-x03-corner-maroon-v1` (wedding, puja); `rmg-x12-arch-bougainvillea-v1` (wedding, engagement); `rmg-x30-bougainvillea-cascade-v1` (wedding, birthday, anniversary)
- **Frames:** `rmg-029-frame-portrait-v1` (wedding, anniversary, birthday, engagement); `rmg-031-frame-round-v1` (wedding, anniversary, birthday); `rmg-x01-scroll-panel-v1` (wedding, puja, anniversary); `rmg-x07-arch-peacock-frame-v1` (wedding, anniversary); `rmg-x08-frame-portrait-gold-v1` (wedding, anniversary, birthday); `rmg-x13-frame-oval-v1` (wedding, anniversary, birthday); `rmg-x14-cartouche-v1` (wedding, anniversary, birthday, puja); `rmg-x25-cartouche-lotus-v1` (wedding, anniversary, birthday); `rmg-x32-plaque-lotus-v1` (wedding, anniversary); `rmg-x34-frame-arch-floral-v1` (wedding, anniversary); `rmg-x35-frame-oval-lotus-v1` (wedding, anniversary, birthday)
- **Dividers & ornaments:** `rmg-005-wax-seal-v1` (wedding, anniversary, engagement); `rmg-024-divider-small-v1` (all); `rmg-025-divider-medium-v1` (all); `rmg-026-divider-wide-v1` (all); `rmg-027-lotus-medallion-v1` (wedding, puja); `rmg-x02-medallion-maroon-v1` (wedding, puja); `rmg-x04-divider-lotus-gold-v1` (all); `rmg-x05-divider-knot-v1` (all); `rmg-x15-divider-lotus-bar-v1` (all); `rmg-x16-divider-lotus-vine-v1` (all); `rmg-x26-ribbon-maroon-v1` (all); `rmg-x31-ribbon-ivory-v1` (all)
- **Strings, torans & bells:** `rmg-006-tassel-v1` (wedding, puja); `rmg-032-hanging-string-01-v1` (wedding, anniversary, puja); `rmg-032-hanging-string-02-v1` (wedding, anniversary, puja); `rmg-032-hanging-string-03-v1` (wedding, anniversary, puja); `rmg-048-toran-marigold-v1` (wedding, puja, diwali, griha-pravesh); `rmg-x09-toran-jasmine-rose-v1` (wedding, puja); `rmg-x17-lotus-bell-string-01-v1` (wedding, puja); `rmg-x18-lotus-bell-string-02-v1` (wedding, puja); `rmg-x19-lotus-bell-string-03-v1` (wedding, puja); `rmg-x20-toran-jasmine-bells-v1` (wedding, puja); `rmg-x36-jasmine-string-01-v1` (wedding, puja); `rmg-x37-jasmine-string-02-v1` (wedding, puja); `rmg-x38-jasmine-string-03-v1` (wedding, puja); `rmg-x39-toran-jasmine-v1` (wedding, puja); `rmg-x40-bell-large-v1` (wedding, puja); `rmg-x41-bell-small-v1` (wedding, puja)
- **Lights (lanterns, diyas):** `rmg-018-lantern-01-v1` (wedding, diwali, puja, eid); `rmg-018-lantern-02-v1` (wedding, diwali, puja, eid); `rmg-018-lantern-03-v1` (wedding, diwali, puja, eid); `rmg-019-diya-01-v1` (wedding, diwali, puja); `rmg-019-diya-02-v1` (wedding, diwali, puja); `rmg-x06-diya-bowl-v1` (wedding, diwali, puja); `rmg-x10-lantern-jasmine-large-v1` (wedding, diwali, eid); `rmg-x11-lantern-jasmine-small-v1` (wedding, diwali, eid); `rmg-x21-diya-gold-v1` (wedding, diwali, puja); `rmg-x22-diya-lotus-v1` (wedding, diwali, puja); `rmg-x29-lantern-gold-v1` (wedding, diwali, eid)
- **Motion pieces:** `rmg-012-cloud-01-v1` (wedding, anniversary); `rmg-012-cloud-02-v1` (wedding, anniversary); `rmg-020-petal-01-v1` (wedding, anniversary, engagement, birthday); `rmg-020-petal-02-v1` (wedding, anniversary, engagement, birthday); `rmg-020-petal-03-v1` (wedding, anniversary, engagement, birthday); `rmg-020-petal-04-v1` (wedding, anniversary, engagement, birthday); `rmg-020-petal-05-v1` (wedding, anniversary, engagement, birthday); `rmg-020-petal-06-v1` (wedding, anniversary, engagement, birthday)
- **Scroll & drapes:** `rmg-016-drape-left-v1` (wedding, engagement); `rmg-016-drape-right-v1` (wedding, engagement); `rmg-021-roller-top-v1` (wedding, puja); `rmg-022-roller-bottom-v1` (wedding, puja); `rmg-x27-drape-swag-v1` (wedding, engagement); `rmg-x28-birdcage-v1` (wedding, anniversary)
