# NYOTLY housewarming artwork library

**Create once. Catalogue once. Reuse across every NYOTLY housewarming and griha pravesh invitation.**

## Rule for every new housewarming invitation
1. Search first: Nyota HQ → Designs → Artwork library → Housewarming, or `public/assets/nyotly-housewarming/asset-manifest.json`.
2. Reuse by file path. Do not copy files into a design's own folder and do not redraw a piece that exists.
3. The people are illustrations. On a real invitation, names and photographs come from the family.
4. The collection titles painted on the sheets (Pehli Chaabi, Saamaan, Khidki, Barkat, Dehleez, Home Blessing) are not cut out. Write them as live text.
5. Ask for new artwork only when nothing suits, then add it here so the next design has it too.

## Where things are
| What | Where |
|---|---|
| Ready pieces (PNG cut-out + WebP for pages; finished pictures are WebP only) | `public/assets/nyotly-housewarming/<category>/` |
| Catalogue, one entry per piece | `public/assets/nyotly-housewarming/asset-manifest.json` |
| Original sheets, untouched, not public | `design-library/originals/nyotly-housewarming/` |
| Saved cut-out masks | `design-library/nyotly-housewarming/masks/` |
| Builder and piece list | `scripts/art/housewarming_library.py`, `scripts/art/housewarming_pieces.py` |

## Where each kind of piece can go
| Part of the invitation | Pieces |
|---|---|
| Opening | `brass-lock-engraved` with one of the four metal keys (turn the key to open), or the grand entrance |
| First screen | grand entrance, toran, brass lamps, a family |
| Our story | room before and after (same size, for a slider), moving day, kittens |
| Day and night | the window by day and by night (same size and lined up, for a fade) |
| Griha pravesh and puja | puja thali, first aarti, milk boiling over, urli |
| Guest notes | shoes at the door |
| Backgrounds and borders | indigo cloth, jasmine corners |

## Known limits
- The sheets are 1536 px wide (the room pair and the four keys 2172 px), so most pieces are sharp at small and medium size. Only the grand entrance is large enough for a wide banner, and it is soft on a full laptop screen.
- The arrow painted across the before and after pictures was removed by filling the wall behind it. The original keeps the arrow.
- Licence documents were not supplied.

<!-- generated -->
79 pieces from 13 sheets.

## Pieces by category

**Keys and locks** (12)  
`brass-lock-lotus`, `keys-brass-four`, `keychain-house-tassel`, `hands-key-handover`, `key-brass-daisy`, `key-brass-scroll`, `key-copper-heart`, `key-steel-ring`, `key-bronze-star`, `brass-lock-engraved`, `scene-key-handover`, `scene-unlocking-door`

**Moving day** (6)  
`kitten-in-box`, `kitten-sleeping-box`, `belongings-boxes-plants`, `moving-truck`, `cat-ginger-peeking`, `cat-ginger-asleep`

**Rooms and windows** (7)  
`room-empty-sunlight`, `living-room-unpacking`, `window-day`, `window-night`, `room-before`, `room-after`, `room-empty-boxes`

**Families** (12)  
`couple-first-home`, `grandparents-grandchildren`, `parents-baby`, `family-dog`, `children-box-house`, `family-elders-blessing`, `scene-couple-first-home`, `scene-grandparents-grandchildren`, `scene-parents-baby`, `scene-family-dog`, `scene-children-box-house`, `scene-family-elders-blessing`

**First milk** (5)  
`milk-pot-overflowing`, `milk-pots-jasmine`, `milk-cup-brass`, `scene-milk-boiling`, `scene-milk-offering`

**Shoes at the door** (4)  
`shoe-rack-plant-lantern`, `juttis-burgundy`, `sandals-leather`, `scene-doorstep-shoes`

**Puja and lamps** (10)  
`lantern-brass-window`, `puja-thali-kalash`, `woman-aarti`, `lamp-brass-standing`, `temple-arch-ganesha`, `lamp-brass-tall`, `urli-lotus`, `urli-small-lotus`, `scene-puja-thali`, `scene-first-aarti`

**Entrance** (2)  
`toran-marigold-mango`, `scene-grand-entrance`

**Plants and flowers** (9)  
`planter-brass-leafy`, `jasmine-corner-left-a`, `jasmine-corner-right-a`, `jasmine-corner-left-b`, `jasmine-corner-right-b`, `jasmine-corner-left-c`, `jasmine-corner-right-c`, `jasmine-corner-left-d`, `jasmine-corner-right-d`

**Indigo block print** (12)  
`textiles-cushion-stack`, `cushion-indigo`, `bell-ceramic-hanging`, `vase-jasmine-blue`, `jar-ceramic-lidded`, `print-block-paisley`, `print-block-flower`, `print-block-leaf`, `dye-powder-bowl`, `cotton-branch`, `fabric-drape-indigo`, `scene-indigo-craft`

## The original sheets
| Sheet | Pieces | Quality |
|---|---|---|
| `sheet-01-pehli-chaabi.png` Collection 1, Pehli Chaabi: the first key | 7 | No real transparency: one flat picture. Cut with a saved mask. |
| `sheet-02-saamaan.png` Collection 2, Saamaan: moving day | 8 | No real transparency: one flat picture. Cut with a saved mask. |
| `sheet-03-khidki.png` Collection 3, Khidki: the window | 5 | Two finished pictures of the same window, day and night, lined up with each other so one can fade into the other. |
| `sheet-04-room-before-after.png` The same room, before and after | 2 | Two finished pictures. The arrow painted across both was removed from the pieces; the original keeps it. |
| `sheet-05-families.png` Collection 5, Families in their new home | 12 | No real transparency: one flat picture. Cut with a saved mask. Figures end where their picture ends. |
| `sheet-06-barkat.png` Collection 6, Barkat: the first milk | 5 | No real transparency: one flat picture. Cut with a saved mask. |
| `sheet-07-dehleez.png` Collection 7, Dehleez: shoes at the door | 6 | No real transparency: one flat picture. Cut with a saved mask. |
| `sheet-08-home-blessing.png` Collection 8, Home blessing | 8 | No real transparency: one flat picture. Cut with a saved mask. |
| `sheet-09-grand-entrance.png` Grand entrance | 6 | One finished picture of the whole entrance, 1536 x 1024. |
| `sheet-10-indigo-block-print.png` Indigo block print | 12 | No real transparency: one flat picture. Cut with a saved mask. Objects that overlap each other are separated along the edge between them. |
| `sheet-11-four-keys.png` Four keys in four metals | 4 | No real transparency: a faint checkerboard is painted into the picture. Cut with a saved mask. Large, upright and separate, so each key can turn. |
| `sheet-12-brass-lock.png` Engraved brass lock | 1 | No real transparency: a checkerboard is painted into the picture. Cut with a saved mask. The largest single object in the library. |
| `sheet-13-ginger-cat.png` Ginger cat and empty room | 3 | Real, clean transparency, whiskers included. The room is a finished picture. |
