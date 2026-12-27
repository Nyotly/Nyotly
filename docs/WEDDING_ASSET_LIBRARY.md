# NYOTLY wedding artwork library

**Create once. Catalogue once. Reuse across every NYOTLY wedding invitation.**

736 pieces are catalogued: 520 cut from the owner's 40 sheets of 27 December 2026, and 216 from the three earlier libraries, listed where they already live (nothing was copied).

## Rule for every new wedding invitation
1. **Search first:** Nyota HQ → Designs → Artwork library, or `getWeddingAssets('lotus')`.
2. Reuse what fits, by ID. Do not copy files into the design's own folder and do not redraw a piece that exists.
3. Keep one couple set per invitation. Set A and set B have different faces.
4. Ask for new artwork only when nothing suits. Then add it here (below) and rebuild, so the next design has it too.
5. People in the artwork are illustrations. On a real invitation, names and photographs come from the family.

## Where things are
| What | Where |
|---|---|
| Ready pieces (PNG cut-out + WebP for pages; full pictures are WebP only) | `public/assets/nyotly-wedding/<category>/` |
| Catalogue, one entry per piece | `public/assets/nyotly-wedding/asset-manifest.json` |
| Event colours, moods and dress tips | `28-colour-palettes-and-themes/event-palettes.json` |
| Registry for code | `public/engine/wedding-assets/index.js` |
| Components | `public/engine/wedding-assets/components.js` and `.css` |
| Original sheets, untouched, not public | `design-library/originals/nyotly-wedding/` |
| Pieces with the unofficial "N", not public | `design-library/nyotly-wedding/reference-pieces/` |
| Builder | `scripts/art/wedding_library.py` |
| Missing artwork | `docs/WEDDING_ASSET_MISSING.md` |

## Using a piece in a design
```js
import { getWeddingAsset, getWeddingAssets, getDressPalette } from '/engine/wedding-assets/index.js';
getWeddingAsset('ganesh-lotus-a').src;                     // the WebP to show
getWeddingAssets('dress-code');                            // a category
getWeddingAssets('haldi', { tags: ['women'] });            // a tag, narrowed
getWeddingAssets('opening', { includeDrafts: true });      // also pieces that still need work

import { WeddingCouple, FloralDecoration, DressCodeIllustration } from '/engine/wedding-assets/components.js';
page.append(WeddingCouple({ asset: 'couple-namaste-b', alt: 'Sample couple', eager: true }));
page.append(FloralDecoration({ x: 0, y: 0, width: 160, motion: 'sway' }));
page.append(DressCodeIllustration({ event: 'mehendi', label: 'Mehendi' }));
```
Add `@import url('/engine/wedding-assets/components.css');` at the top of the design's `theme.css`.

Components: WeddingCharacter, WeddingCouple, FamilyGallery, WeddingEventIllustration, FloralDecoration, OrnamentalDivider, WeddingFrame, DressCodeIllustration, VenueIllustration, WeddingStationery, PhotoGalleryFrame, FloatingParticle, DecorativeBackground. All take `asset`, `alt`, `width`, `x`, `y`, `rotate`, `z`, `motion` (float, sway, glow, rise), `delay`, `duration`, `eager`. An unknown ID returns `null`. Motion stops for guests who prefer less motion.

First design using it: Nyota Wedding, `rajwada-wedding-001` (outfit ideas, and the pictures on the guest-information pages, chosen from the words the family wrote). Its other pictures keep their own copies, so nothing already built changed.

## Blank cards
The supplied stationery shows sample names, dates, a QR drawing and a month that is not a real calendar. Those cards are marked *Concept only* and never appear in a normal search. Use the versions ending `-blank` (`getWeddingAssets('blank')`): the sample words were lifted off so real details can be placed on top with `WeddingStationery({ asset, content })`. A QR code on an invitation must always be a real one made by the site.

## Adding artwork
1. Put the sheet's entry in `SHEETS` and each piece in the list `P` in `scripts/art/wedding_library.py`.
2. Add its upload ID, then run (afterwards run `python3 scripts/art/wedding_docs.py` to refresh this page) (set `ONLY="sheet-key"` to cut just the new sheet) `python3 -I scripts/art/wedding_library.py <folder with the uploads>`. It copies the original unchanged, cuts the pieces, measures them and rewrites the catalogue and registry.
3. Look at every new piece on a dark and a light background, then run `npm test`.
4. A replacement gets a new ID ending `-v2`; published invitations must never change by themselves.

## Honest limits
- The sheets are 1536×1024 with many pieces on each, so single pieces are small. The largest is 941 px on its long side (`bride-family-portrait-large`); full-height figures are roughly 290 to 490 px. All are below the 2400 px target. Files are saved at their true size and never enlarged. `sharpUpTo` in the catalogue says how large each stays crisp.
- Two families' and the dress-code sheets had touching figures. They are separated by a cut at the shoulder or hem.
- No licence documents were supplied with the sheets. The catalogue records only that the owner supplied them.

## Categories
| Folder | New pieces | From earlier libraries |
|---|---|---|
| `01-bride` | 14 | 1 |
| `02-groom` | 14 | 1 |
| `03-couple` | 13 | 2 |
| `04-ganesh-and-pooja` | 43 | 2 |
| `05-bride-family` | 8 | 0 |
| `06-groom-family` | 8 | 0 |
| `07-wedding-events` | 19 | 7 |
| `08-wedding-rituals` | 32 | 4 |
| `09-baraat-and-celebrations` | 6 | 2 |
| `10-palace-and-architecture` | 11 | 4 |
| `11-wedding-mandap` | 6 | 2 |
| `12-floral-elements` | 20 | 17 |
| `13-decorative-elements` | 15 | 44 |
| `14-opening-and-envelope` | 0 | 28 |
| `15-dress-code-fashion` | 36 | 1 |
| `16-guest-information` | 14 | 4 |
| `17-food-and-dining` | 24 | 2 |
| `18-gifts-and-blessings` | 35 | 1 |
| `19-invitation-stationery` | 24 | 15 |
| `20-photography-and-memories` | 57 | 1 |
| `21-guest-upload` | 30 | 0 |
| `22-timeline-and-countdown` | 23 | 2 |
| `23-travel-and-weather` | 24 | 4 |
| `24-family-moments` | 6 | 0 |
| `25-micro-decorations` | 20 | 15 |
| `26-backgrounds` | 0 | 43 |
| `27-animation-assets` | 12 | 14 |
| `28-colour-palettes-and-themes` | 6 | 0 |

## Original sheets
| File | Contents | Size | Real transparency | Pieces taken | Quality notes |
|---|---|---|---|---|---|
| `sheet-01-bride-groom-couple-a.png` | Bride, groom and couple, set A | 1536×1024 | yes | 20 | Figures are about 300 px tall; busts and half-figures end at the frame edge. |
| `sheet-02-bride-groom-couple-b.png` | Bride, groom and couple, set B | 1536×1024 | yes | 21 | Figures are about 300 px tall; faces differ from set A, so do not mix the two sets in one invitation. |
| `sheet-03-ganesh-pooja-a.png` | Ganesh ji and pooja elements, set A | 1536×1024 | yes | 17 | Noisy semi-transparent background; soft pale shadows remain under some objects. |
| `sheet-04-ganesh-pooja-b.png` | Ganesh ji and pooja elements, set B | 1536×1024 | yes | 16 | Noisy semi-transparent background; soft pale shadows remain under some objects. |
| `sheet-05-bride-family.png` | Bride's family | 1536×1024 | no | 11 | No real transparency: the checkerboard is painted into the picture, so edges are keyed and may show a thin pale line on dark colours. |
| `sheet-06-groom-family.png` | Groom's family | 1536×1024 | yes | 11 | Portraits touch each other on the sheet; neighbours are separated by a straight cut at the shoulder. |
| `sheet-07-wedding-events.png` | Wedding events and celebrations | 1536×1024 | yes | 15 | Several scenes run into rounded panels and end at the panel edge. |
| `sheet-08-palace-architecture.png` | Royal palace, architecture and mandap | 1536×1024 | no | 12 | No real transparency: painted checkerboard; pale gaps can remain inside leaves and columns. |
| `sheet-09-florals-ornaments.png` | Flowers, garlands and ornaments | 1536×1024 | yes | 43 | Good transparency; finest threads are faint. |
| `sheet-10-opening-animation-decor.png` | Opening, animation and decorative elements | 1536×1024 | yes | 34 | Envelope, wax seal and plaque carry an illustrative "N" that is not the NYOTLY logo. |
| `sheet-11-dress-code-board.png` | Dress code edition (inspiration board) | 1536×1024 | no | 5 | Finished collage with a redrawn NYOTLY logo and misspelt Hindi line: never publish the board itself. |
| `sheet-14-dress-code-complete-board.png` | Dress code collection, complete wedding edition (inspiration board) | 1536×1024 | no | 12 | Finished collage with a redrawn NYOTLY logo and garbled Hindi: never publish the board itself. |
| `sheet-12-dress-code-individual.png` | Individual dress code inspiration | 1536×1024 | no | 10 | No real transparency (painted checkerboard); name labels cover the hems and shoes. |
| `sheet-13-dress-code-expanded.png` | Expanded dress code collection | 1536×1024 | yes | 14 | Real transparency; best source for the outfits. Neighbouring skirts touch and are separated along the hem. |
| `sheet-15-guest-information.png` | Guest information collection | 1536×1024 | no | 21 | Finished board on a cream background with a redrawn NYOTLY logo and sample venue, dates and phone number: never publish the board itself. Cards are about 210 px wide. |
| `sheet-16-food-dining.png` | Food and dining collection | 1536×1024 | no | 22 | Finished board on a cream background with a redrawn NYOTLY logo and garbled Hindi: never publish the board itself. Name labels cover the lowest edge of some dishes. |
| `sheet-17-gifts-shagun-blessings.png` | Gifts, shagun and blessings collection | 1536×1024 | no | 15 | Finished board on a cream background with a redrawn NYOTLY logo: never publish the board itself. The shagun envelope and keepsake box carry an "N" that is not the NYOTLY logo. |
| `sheet-18-gifts-blessings.png` | Gifts and blessings collection | 1536×1024 | no | 21 | Finished board on a cream background with a redrawn NYOTLY logo: never publish the board itself. |
| `sheet-19-invitation-stationery.png` | Wedding invitation stationery collection | 1536×1024 | no | 28 | Finished board with a redrawn NYOTLY logo. Cards carry sample names, dates and QR drawings, and the calendar is not a real month: use the blank versions. |
| `sheet-20-photography-memories.png` | Photography and memories collection | 1536×1024 | no | 18 | Finished board on a cream background with a redrawn NYOTLY logo: never publish the board itself. The QR sign is a drawing. |
| `sheet-21-photography-set-a.png` | Photography, sharing and countdown, set A | 1536×1024 | yes | 13 | Real transparency with clean edges; the best photography pieces. QR codes and countdown numbers are drawings. |
| `sheet-22-photography-set-b.png` | Photography, sharing and countdown, set B | 1536×1024 | yes | 10 | Real transparency with clean edges; the best photography pieces. QR codes and countdown numbers are drawings. |
| `sheet-23-photography-set-c.png` | Photography, sharing and countdown, set C | 1536×1024 | yes | 22 | Real transparency with clean edges; the best photography pieces. QR codes and countdown numbers are drawings. |
| `sheet-24-photography-set-d.png` | Photography, sharing and countdown, set D | 1536×1024 | yes | 13 | Real transparency with clean edges; the best photography pieces. QR codes and countdown numbers are drawings. |
| `sheet-25-photography-set-e.png` | Photography, sharing and countdown, set E | 1536×1024 | yes | 12 | Real transparency with clean edges; the best photography pieces. QR codes and countdown numbers are drawings. |
| `sheet-26-photography-set-f.png` | Guest participation and memories, set F | 1536×1024 | yes | 14 | Real transparency with clean edges. The sign, countdown board and calendar were supplied blank. |
| `sheet-27-sacred-symbols-and-rituals.png` | Sacred symbols and wedding rituals | 1536×1024 | yes | 23 | Real transparency with clean edges. |
| `sheet-28-wedding-ceremonies-set-a.png` | Wedding ceremonies and Mithila Kohbar, set A | 1536×1024 | yes | 10 | Real transparency. Close-up scenes end in straight edges. |
| `sheet-29-wedding-ceremonies-set-b.png` | Wedding ceremonies and Mithila Kohbar, set B | 1536×1024 | yes | 10 | Real transparency. Close-up scenes end in straight edges. |
| `sheet-30-travel-weather-accommodation.png` | Travel, weather and accommodation | 1536×1024 | yes | 19 | Real transparency with clean edges. |
| `sheet-31-groom-haldi-mehendi-a.png` | Groom's Haldi and Mehendi, set A | 1536×1024 | no | 2 | Two finished pictures side by side with soft painted edges. |
| `sheet-32-groom-haldi-mehendi-b.png` | Groom's Haldi and Mehendi, set B, floral arch | 1536×1024 | no | 2 | Two finished pictures, each inside its own floral arch card. The Mehendi palms carry the letters A and J. |
| `sheet-33-groom-haldi-mehendi-c.png` | Groom's Haldi and Mehendi, set C | 1536×1024 | no | 2 | Two finished pictures under a floral arch that ends at the picture edge. |
| `sheet-34-groom-haldi-mehendi-d.png` | Groom's Haldi and Mehendi, set D | 1536×1024 | no | 2 | Two finished pictures side by side. Both Mehendi palms carry the letter A. |
| `sheet-35-groom-haldi-mehendi-e.png` | Groom's Haldi and Mehendi, set E | 1536×1024 | no | 2 | Two finished pictures side by side. The Mehendi picture has a painted sign reading Mehendi. |
| `sheet-36-groom-haldi-mehendi-f.png` | Groom's Haldi and Mehendi, set F | 1536×1024 | no | 2 | Two finished pictures side by side; the clearest pair. |
| `photo-37-couple-courtyard-petals.png` | Couple walking through a haveli courtyard | 1536×1024 | no | 1 | One finished picture. |
| `photo-38-couple-laughing-mandap.png` | Couple laughing together in the mandap | 1536×1024 | no | 1 | One finished picture. |
| `photo-39-couple-palace-evening.png` | Couple in a palace by evening light | 1536×1024 | no | 1 | One finished picture. |
| `photo-40-couple-candlelight.png` | Couple by candlelight | 1536×1024 | no | 1 | One finished picture. |

Not cut separately from the boards: the small copies of outfits, shoes and jewellery that are already in the library from a better sheet, the text panels, and the redrawn logos.
