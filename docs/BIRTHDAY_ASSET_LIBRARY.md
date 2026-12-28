# NYOTLY birthday artwork library

**Create once. Catalogue once. Reuse across every NYOTLY birthday invitation**, starting with the planned Nyota Birthday.

## Rule for every new birthday invitation
1. Search first: Nyota HQ → Designs → Artwork library → Birthday, or `public/assets/nyotly-birthday/asset-manifest.json`.
2. Reuse by file path. Do not copy files into a design's own folder and do not redraw a piece that exists.
3. Keep one people set per invitation (IDs end in `-a` to `-e`). The faces differ from set to set.
4. The people are illustrations. On a real invitation, names and photographs come from the family.
5. Ask for new artwork only when nothing suits, then add it here so the next design has it too.

## Where things are
| What | Where |
|---|---|
| Ready pieces (PNG cut-out + WebP for pages; finished pictures are WebP only) | `public/assets/nyotly-birthday/<category>/` |
| Catalogue, one entry per piece | `public/assets/nyotly-birthday/asset-manifest.json` |
| Original sheets, untouched, not public | `design-library/originals/nyotly-birthday/` |
| Saved cut-out masks | `design-library/nyotly-birthday/masks/` |
| Reference pieces, not public | `design-library/nyotly-birthday/reference-pieces/` |
| Builder and piece list | `scripts/art/birthday_library.py`, `scripts/art/birthday_pieces.py` |

## Where each kind of piece can go
| Part of the invitation | Pieces |
|---|---|
| Opening | royal envelope, gift box opening with light, maroon curtains |
| First screen | one person or couple for the age, a cake, balloons, a blank name frame |
| The age | gold digits `digit-gold-0` to `digit-gold-9`, placed side by side |
| Countdown, RSVP, menu, music player | built live in code; the supplied panels are a style guide only |
| Events | activities, party scenes, food |
| Photo album | polaroids, garlands, album and film strip; the family's photographs go in the blank spaces |
| Blessings and family | Indian traditions, family moments |
| Dress ideas | outfits and accessories |
| Return gifts | gifts |
| Closing | fireworks, blank frame with lights, photo garland |

## Rules for particular pieces
- **Numbers.** Any age is written from separate digits. Fixed combinations (18, 21, 50 and so on) are never used as pictures.
- **Painted words.** A picture must never pretend to be a button, countdown or player. Those are live elements.
- **Superhero scene.** It shows a film character's shield, so it is not public. It needs a new version with our own emblem.

## Still missing
| Needed | Detail |
|---|---|
| Five digit styles, 0 to 9 each | Rose gold; silver glitter; pastel balloon; floral botanical; illuminated marquee. Plain digits of one height on a transparent background, no crown or flowers across the edge |
| Plain royal gold digits | The gold set we have carries roses, and its 1 wears a crown, so 1 looks odd inside 21 or 100 |
| st, nd, rd, th | In each of the six styles |
| Superhero theme | The same scene with an original emblem |
| Large backgrounds | One picture per file, at least 1440 × 2560 upright and 2560 × 1440 wide |
| Large main characters | One person or couple per file, at least 1600 px tall, transparent |

## Honest limits
- All sheets are 1536 × 1024 with many pieces on each, so single pieces are small. They are saved at their true size and never enlarged; `sharpUpTo` in the catalogue says how large each stays crisp.
- Finished scenes and family pictures suit cards and banners, not a full screen.
- Several sheets had no real transparency. Their pieces were cut with a mask, so the finest hair is simplified.
- Some cameras, headphones and labels carry made-up lettering. Keep them small.
- The colour cube looks like a well-known toy; use it only as a small detail.
- No licence documents were supplied. The catalogue records only that the owner supplied the artwork.

## Adding artwork
1. Save the sheet unchanged in `design-library/originals/nyotly-birthday/`.
2. Add it to `SHEETS` in the builder and its pieces to `birthday_pieces.py`.
3. Run `python3 -I scripts/art/birthday_library.py <sheet key>`, then once without a key to refresh the catalogue, then `python3 scripts/art/birthday_docs.py`.
4. Look at every new piece on a dark and a light background, then run `npm test`.
5. A replacement gets a new ID ending `-v2`. Published invitations must never change by themselves.

<!-- generated -->
476 pieces from 23 sheets; 23 more are kept for reference only.

## Pieces by category

**Babies** (14)  
`baby-girl-pink-frill-a`, `baby-boy-crown-one-a`, `newborn-bear-wrap-b`, `baby-girl-clapping-b`, `baby-boy-crown-b`, `baby-boy-blue-crown-c`, `baby-girl-pink-tutu-c`, `baby-marquee-one-c`, `baby-girl-lilac-one-c`, `baby-girl-rose-clapping-d`, `baby-boy-crown-clapping-d`, `baby-boy-toy-car-d`, `baby-boy-cake-smash-e`, `baby-girl-pink-ruffles-e`

**Children** (24)  
`girl-lilac-flower-crown-a`, `boy-suspenders-laughing-a`, `girl-teddy-hug-a`, `girl-pink-floral-b`, `boy-curls-chin-b`, `siblings-hug-b`, `siblings-hug-lilac-c`, `boy-beach-hat-c`, `girl-sunflower-c`, `boy-football-c`, `girl-painter-c`, `boy-guitar-c`, `girl-princess-heart-c`, `girl-yellow-flower-crown-d`, `boy-green-shirt-d`, `girl-fairy-wand-d`, `boy-cricket-d`, `girl-bunny-hug-d`, `boy-leather-jacket-d`, `girl-sunflowers-hat-d`, `boy-explorer-d`, `girl-pink-ballet-d`, `boy-gift-box-e`, `girl-floral-dress-e`

**Teenagers** (11)  
`teen-boy-headphones-a`, `teen-girl-dreaming-a`, `teen-boy-backpack-b`, `teen-boy-hoodie-c`, `teen-girl-pink-jumper-c`, `teen-boy-grey-hoodie-d`, `teen-girl-floral-d`, `teen-boy-black-hoodie-d`, `teen-girl-pink-peace-d`, `teen-boy-denim-e`, `teen-girl-denim-e`

**Adults** (13)  
`man-navy-suit-a`, `woman-gold-saree-laughing-a`, `woman-pink-offshoulder-b`, `man-maroon-suit-b`, `woman-gold-lace-b`, `man-ivory-waistcoat-b`, `woman-maroon-saree-b`, `man-denim-shirt-c`, `woman-floral-top-c`, `man-cream-shirt-d`, `woman-lilac-dress-d`, `man-navy-waistcoat-d`, `woman-magenta-saree-d`

**Couples** (12)  
`couple-young-laughing-a`, `couple-forties-pink-saree-a`, `couple-navy-lilac-b`, `couple-fifties-b`, `couple-young-olive-c`, `couple-thirties-pink-saree-c`, `couple-forties-maroon-c`, `couple-fifties-pastel-c`, `couple-navy-gold-d`, `couple-fifties-green-saree-d`, `couple-young-floral-e`, `couple-thirties-maroon-e`

**Seniors** (9)  
`couple-sixties-laughing-a`, `couple-grandparents-a`, `couple-seniors-laughing-b`, `grandmother-tiara-b`, `couple-grandparents-scarf-c`, `couple-seniors-cap-d`, `couple-seniors-gold-d`, `couple-sixties-pastel-e`, `couple-seniors-purple-e`

**Cakes and desserts** (31)  
`cake-first-birthday-blue`, `cake-pink-roses-two-tier`, `cake-chocolate-drip`, `cake-rainbow-lollipop`, `cake-ivory-gold-two-tier`, `cupcake-tower-pink`, `cake-stand-gold`, `candy-jar-pastel`, `cotton-candy`, `cupcake-tower-rainbow`, `cake-roses-pearl`, `cake-pink-floral-candles`, `cake-chocolate-berries`, `cake-unicorn`, `cake-space`, `cake-football`, `cake-safari`, `cake-white-gold-roses`, `cupcakes-four`, `cake-pops-jar`, `macarons`, `donuts`, `cookies`, `brownies`, `parfaits`, `chocolate-fountain`, `cotton-candy-stand`, `cake-pink-drip-roses`, `cupcakes-gold-stand`, `cake-chocolate-roses-candles`, `cake-pink-drip-gold`

**Candles and sparklers** (5)  
`candles-seven`, `sparklers-three`, `candle-single-gold`, `candle-single-pink`, `candle-single-ivory`

**Balloons** (9)  
`balloon-arch-blush`, `balloons-maroon-gold`, `balloon-arch-garden`, `balloons-pink-gold`, `balloons-stars`, `balloon-confetti-single`, `balloons-rose-gold`, `balloons-pearl-gold`, `balloons-pink-gold-bow`

**Party decorations** (10)  
`bunting-maroon-gold`, `drape-pink-lanterns`, `bunting-pink-gold`, `tassels-pink-gold`, `curtain-arch-floral`, `birdcage-flowers`, `photo-booth-curtain`, `bunting-pink-cream`, `tassels-maroon-gold`, `star-garland-gold`

**Flowers** (5)  
`bouquet-lilies-roses`, `flowers-gold-urn`, `flowers-white-jar`, `bouquet-pink-cream`, `flowers-rose-spray`

**Lights and lanterns** (11)  
`marquee-star-gold`, `disco-ball-silver`, `lights-string-two`, `lantern-paper-pink`, `lantern-paper-gold`, `lantern-paper-blush`, `marquee-star-tall`, `lantern-brass-lights`, `lights-heart`, `jar-fairy-lights`, `lights-bulbs-gold`

**Gifts** (34)  
`gifts-maroon-gold`, `gift-round-floral`, `gifts-pastel-stack`, `gift-gold-maroon-bow`, `gift-floral-pink-bow`, `gift-teal-stars`, `hat-boxes-pink`, `gift-basket-flowers`, `gift-hamper-teddy`, `toy-teddy`, `toy-bunny`, `toy-elephant`, `toy-train`, `toy-stacking-rings`, `toy-blocks`, `toy-car`, `toy-doll`, `photo-frame-gold`, `snow-globe-carousel`, `star-lamp`, `moon-lamp`, `music-box-carousel`, `mug-blank`, `bottle-rose-gold`, `keychain-star`, `journal-pink`, `pen-rose-gold`, `return-bags-dots`, `return-pouches`, `return-candy-jars`, `return-boxes-animals`, `gifts-champagne`, `gifts-maroon-cream`, `gift-cream-maroon`

**Crowns and hats** (19)  
`crown-gold-ruby`, `tiara-silver-pink`, `party-hat-gold-dots`, `crown-pink-gems`, `tiara-pearls`, `crown-glitter-gold`, `party-hats-pink`, `crown-gold-royal`, `tiara-silver-crystal`, `wreath-pink-flowers`, `wreath-gold-leaves`, `headband-pink-flowers`, `party-hat-ivory-gold`, `party-hat-blue-stars`, `party-hat-pink`, `headband-unicorn`, `crown-cushion`, `crown-gold-garnet`, `party-hat-cream-dots`

**Confetti and ribbons** (12)  
`confetti-popper-gold`, `streamers-gold`, `star-gold-large`, `star-gold-tilted`, `ribbon-curl-a`, `ribbon-curl-b`, `confetti-pile`, `confetti-popper-colour`, `fireworks-gold-violet`, `confetti-streamers-colour`, `confetti-gold-pink`, `confetti-popper-maroon`

**Animals and characters** (22)  
`teddy-maroon-bow`, `elephant-party`, `lion-cub-crown`, `giraffe-party`, `zebra-party`, `monkey-branch`, `teddy-gift`, `puppy-bow`, `kitten-bow`, `rabbit-flowers`, `deer-flowers`, `fox-flowers`, `raccoon-gift`, `hedgehog-cupcake`, `unicorn-flowers`, `dinosaur-gift`, `penguin-scarf`, `panda-bamboo`, `parrot-branch`, `bluebird-blossom`, `butterfly-pink`, `butterfly-blue`

**Party scenes** (18)  
`scene-garden`, `scene-rooftop`, `scene-banquet`, `scene-safari`, `scene-fairytale`, `scene-beach`, `theme-space`, `theme-princess`, `theme-safari`, `theme-disco`, `theme-mermaid`, `theme-dinosaur`, `theme-rainbow`, `theme-sports`, `dining-table-place`, `dessert-cart-garden`, `dining-hall-round`, `arches-floral-lights`

**Hobbies** (16)  
`camera-vintage`, `record-player`, `globe-books`, `palette-brushes`, `guitar-acoustic`, `film-clapper-reel`, `telescope-brass`, `cricket-set`, `football`, `basketball`, `badminton-set`, `gaming-set`, `skateboard-galaxy`, `graduation-books`, `chess-set`, `rubiks-cube`

**Travel and adventure** (8)  
`bicycle-flowers`, `suitcase-hat`, `compass-gold`, `binoculars`, `map-pin`, `backpack`, `lantern-oil`, `tent-lights`

**Space** (8)  
`astronaut-moon`, `rocket`, `astronaut-helmet`, `planet-saturn`, `moon`, `planet-earth`, `star-hobby-large`, `star-hobby-small`

**Outfits** (15)  
`gown-pink-princess`, `suit-blue`, `gown-yellow-floral`, `tuxedo-navy`, `gown-lilac`, `sherwani-ivory`, `gown-maroon`, `outfit-suspenders-khaki`, `outfit-suspenders-floral`, `dress-pink-party`, `blazer-light-blue`, `dress-rose-gold`, `jacket-denim-headphones`, `dress-lilac-gold`, `costume-superhero`

**Fashion accessories** (20)  
`sunglasses-heart`, `sunglasses-black`, `sash-pink-blank`, `bow-tie-maroon`, `bow-tie-gold`, `bow-tie-navy`, `necktie-maroon`, `brooch-maroon-flower`, `hairclip-pink-pearl`, `bow-pearl`, `comb-pink-flowers`, `sneakers-white-star`, `sneakers-gold`, `shoes-pink-glitter`, `shoes-gold-ballet`, `shoes-brown-formal`, `heels-pink-glitter`, `necklace-gold-pink`, `bracelet-pearl`, `watch-gold`

**Birthday moments** (9)  
`moment-candle-blowing`, `moment-cake-cutting`, `moment-cake-smash`, `moment-gift-opening`, `moment-confetti-poppers`, `moment-photo-booth`, `moment-group-selfie`, `moment-surprise-gift`, `moment-family-cake`

**Games and entertainment** (11)  
`game-pinata`, `game-dancing`, `game-musical-chairs`, `game-treasure-hunt`, `game-balloon-popping`, `popcorn-cart`, `art-table`, `balloon-dog`, `balloon-sword`, `movie-night`, `bubble-machine`

**Photography and memories** (19)  
`camera-vintage-flowers`, `polaroids-clipped`, `camera-instant-pink`, `polaroid-string`, `film-clapper-blank`, `video-camera`, `drone`, `phone-gimbal`, `film-strip-blank`, `polaroids-tied`, `photo-album-open`, `easel-photo`, `scrapbook`, `pen-gold`, `rose-dome`, `polaroid-string-hearts`, `memory-chest`, `ring-light`, `camera-tripod`

**Numbers** (10)  
`digit-gold-0`, `digit-gold-1`, `digit-gold-2`, `digit-gold-3`, `digit-gold-4`, `digit-gold-5`, `digit-gold-6`, `digit-gold-7`, `digit-gold-8`, `digit-gold-9`

**Backgrounds** (9)  
`bg-floral-arch`, `bg-starry-night`, `bg-balloon-stage`, `bg-peach-drapes`, `bg-rainbow`, `bg-beach-sunset`, `bg-woodland-swing`, `bg-blue-castle`, `bg-rose-gold-ring`

**Food and drinks** (19)  
`mini-burgers`, `sandwiches`, `pizza`, `samosas`, `spring-rolls`, `paneer-tikka`, `french-fries`, `chaat-dahi`, `pani-puri`, `chaat-sev`, `noodles`, `fried-rice`, `pasta`, `buffet-dishes`, `mocktails-jars`, `milkshakes`, `drink-dispensers`, `popcorn-box`, `dessert-cart-pink`

**Interactive pieces** (11)  
`event-wheel`, `event-wheel-disc`, `photo-cube`, `calendar-desk`, `photo-garland-clips`, `timeline-road`, `cake-snow-globe`, `gift-box-opening`, `envelope-pink-seal`, `camera-instant-print`, `map-location-pin`

**Indian traditions** (13)  
`gifts-modak`, `blessing-grandparents`, `tilak-ceremony`, `family-cake-traditional`, `girl-aarti`, `aarti-thali`, `diya-tall-flowers`, `kalash-coconut`, `ganesha-gold`, `mithai-thali`, `toran-marigold-bells`, `jhoola-flowers`, `modak-plate`

**Opening and closing** (9)  
`cake-sparklers-scene`, `memory-photos-lights`, `envelope-royal-sealed`, `envelope-royal-open`, `gift-box-floating`, `curtains-maroon`, `film-countdown-three`, `frame-marquee-blank`, `photo-garland-leaves`

**Family moments** (15)  
`family-first-birthday`, `family-mother-blessing`, `family-father-son-cake`, `family-grandparents-blessing`, `family-three-generations`, `family-siblings-hug`, `family-twins`, `family-friends-surprise`, `family-cake-cutting`, `family-flowers-girl`, `family-boy-present`, `family-mother-hug`, `family-photo`, `family-children-bubbles`, `family-fiftieth`

**Name frames** (12)  
`frame-roses-cream`, `frame-royal-maroon`, `frame-botanical`, `frame-satin-pink`, `frame-tassels`, `ring-gold-roses`, `badge-laurel-bow`, `badge-crown-laurel`, `frame-marquee-maroon`, `shield-crown-ribbon`, `frame-pink-blossom`, `frame-geometric-leaves`

**Ribbons and banners** (4)  
`ribbon-maroon`, `ribbon-gold`, `ribbon-pink`, `ribbon-cream`

**Borders and dividers** (9)  
`divider-royal`, `divider-heart`, `divider-lotus`, `divider-leaves`, `divider-star`, `corner-rose`, `corner-gold-scroll`, `corner-blossom`, `corner-lines`

## Reference only (not public)
| Piece | Why |
|---|---|
| `number-balloon-18` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `number-balloon-30` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-10` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-15` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-18` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-21` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-25` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-30` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-40` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-50` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-60` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-70` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-75` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-80` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-90` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `milestone-100` | A fixed number. The owner asked for numbers to be built from single digits instead, so this one is only a style reference. |
| `theme-superhero` | Shows the Captain America shield, which belongs to Marvel. Never publish; ask for the same scene with NYOTLY's own emblem. |
| `ui-countdown` | Sample words or numbers are painted into it. The invitation must draw this live, so guests can tap it and the numbers move; this picture only shows the look. |
| `ui-rsvp` | Sample words or numbers are painted into it. The invitation must draw this live, so guests can tap it and the numbers move; this picture only shows the look. |
| `ui-food` | Sample words or numbers are painted into it. The invitation must draw this live, so guests can tap it and the numbers move; this picture only shows the look. |
| `ui-gallery` | Sample words or numbers are painted into it. The invitation must draw this live, so guests can tap it and the numbers move; this picture only shows the look. |
| `ui-menu` | Sample words or numbers are painted into it. The invitation must draw this live, so guests can tap it and the numbers move; this picture only shows the look. |
| `ui-music` | Sample words or numbers are painted into it. The invitation must draw this live, so guests can tap it and the numbers move; this picture only shows the look. |

## The original sheets
| Sheet | Pieces | Quality |
|---|---|---|
| `sheet-01-people-a.png` Birthday people, set A | 13 | Clean transparency, hair included. Teenagers, adults and couples end at the chest or waist. |
| `sheet-02-people-b.png` Birthday people, set B | 16 | Supplied with a pale haze behind the figures; it was removed, so the finest hair is simplified. |
| `sheet-03-people-c.png` Birthday people, set C | 20 | No real transparency: a checkerboard is painted into the picture. Cut with a saved mask; the finest hair is simplified. |
| `sheet-04-people-d.png` Birthday people, set D | 24 | Clean transparency, but 26 figures share the sheet, so each is small and most end at the waist. |
| `sheet-05-people-e.png` Birthday people, set E | 10 | Clean transparency and the largest figures of the five people sheets. |
| `sheet-06-cakes-and-party.png` Cakes and party pieces | 30 | Supplied with a pale glow around the objects; it was removed. |
| `sheet-07-party-decorations.png` Party decorations | 24 | Clean transparency. |
| `sheet-08-animals.png` Animals and characters | 21 | Clean transparency, fur included. |
| `sheet-09-party-environments.png` Party environments | 6 | Six finished pictures of about 765 x 340; good as banners on a phone, not as full-screen backgrounds. |
| `sheet-10-hobbies-and-themes.png` Hobbies and theme objects | 32 | Supplied with a pale haze and soft shadows; they were removed. |
| `sheet-11-fashion.png` Birthday fashion | 44 | Clean transparency. Some skirts touch the neighbouring outfit and are separated along the hem. |
| `sheet-12-activities.png` Birthday activities | 22 | Group scenes with several people each; faces are small. |
| `sheet-13-gifts-and-return-gifts.png` Gifts and return gifts | 28 | Clean transparency. Some labels carry unreadable decorative writing. |
| `sheet-14-photography-memories.png` Photography and memories | 24 | No real transparency: a checkerboard is painted into the picture. Cut with a saved mask. |
| `sheet-15-milestone-numbers.png` Milestone numbers | 28 | Supplied with a pale haze; it was removed. The gold digits 0 to 9 all carry roses, and the 1 wears a crown. |
| `sheet-16-special-themes.png` Special birthday themes | 9 | Nine finished pictures of about 508 x 330; use them as cards or banners, not as full-screen backgrounds. |
| `sheet-18-interactive-ui.png` Interactive pieces | 19 | No real transparency: one flat picture on a pale background. Cut with a saved mask. Several panels have sample words and numbers painted in. |
| `sheet-19-food-and-celebration.png` Birthday food and celebration | 39 | No real transparency: one flat picture. Cut with a saved mask. The dining tables and garden cart are kept as small pictures. |
| `sheet-20-traditions-opening-closing.png` Indian traditions, opening and closing | 7 | No real transparency: one flat picture. Only what the cleaner twin sheet does not have is taken from it; the family moments are small finished pictures of about 300 x 230. |
| `sheet-21-traditions-opening-single.png` Traditions and opening, single pieces | 22 | No real transparency: a checkerboard is painted into the picture. Cut with a saved mask. This is the cleaner twin of the sheet before it, so its version of each object is the one kept. |
| `sheet-22-family-moments.png` Family moments | 15 | Fifteen finished pictures of about 300 x 335; lovely as photo cards or an album page, too small for a full screen. |
| `sheet-23-frames-and-ornaments.png` Frames, borders and ornaments | 37 | No real transparency: a checkerboard is painted into the picture. Cut with a saved mask. All frames and ribbons are blank, ready for live words. |
| `sheet-17-backgrounds.png` Decorative backgrounds | 9 | Nine finished pictures of about 508 x 335 with an empty middle for words; soft when stretched over a whole phone screen. |
