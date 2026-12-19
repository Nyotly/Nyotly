# NYOTLY — Christmas & New Year's Eve collection launch report

**Date:** 19 December 2026 · **Status:** live on nyotly.com

## 1. What went live

| Collection | Landing page | Occasion page |
|---|---|---|
| Christmas | https://nyotly.com/christmas | https://nyotly.com/occasions/christmas |
| New Year's Eve | https://nyotly.com/new-years-eve | https://nyotly.com/occasions/new-years-eve |

### The six designs

| Design | Opening | Detail page | Demo |
|---|---|---|---|
| The Enchanted Christmas | Light the tree | /invitations/enchanted-christmas-001 | /preview/enchanted-christmas-001 |
| Christmas at the Manor | Untie the ribbon | /invitations/manor-christmas-001 | /preview/manor-christmas-001 |
| The Golden Christmas Soirée | Tap the bauble | /invitations/soiree-christmas-001 | /preview/soiree-christmas-001 |
| Midnight in Gold | The clock strikes twelve | /invitations/midnight-gold-nye-001 | /preview/midnight-gold-nye-001 |
| The Midnight Gala | Light the chandelier | /invitations/midnight-gala-nye-001 | /preview/midnight-gala-nye-001 |
| A Night of Sparkle | Fireworks over the city | /invitations/sparkle-nye-001 | /preview/sparkle-nye-001 |

- Every design uses the standard **₹499** price. No price, payment setting or customer record was changed.
- The price on the landing pages comes from the live catalogue, so an admin price change shows there too.
- Demo hosts are **Amit & Janaki**. All venues and details in the demos are marked as demo content.

## 2. Artwork and animation

All artwork is original. It was drawn for NYOTLY as SVG, either by hand or generated with `scripts/art/festive_tree.py`. Nothing was copied from templates or stock.

| Design | Artwork | Opening (tap to start) | Inside the invitation |
|---|---|---|---|
| Enchanted Christmas | Fir tree with 24 ornaments, garlands, fairy lights and a star | Garlands draw on, ornaments light from bottom to top, star pops, snow falls | Lit tree on a snowy cover; gift-tag countdown that swings on a string; programme as a garland of baubles; golden-star RSVP; forest-green snowy closing |
| Christmas at the Manor | Gift wrap with green satin ribbon and bow, Georgian manor in snow, holly wreath | Bow and tails untie, gift tag falls, lid lifts | Engraved card frame with the manor at the foot; one-line letterpress countdown; place cards with a ribbon corner; "ledger" notes; burgundy wax-seal RSVP; wreath closing |
| Golden Christmas Soirée | Emerald bauble with gold filigree on a gold ribbon | Bauble spins, then the view dives into its gold light | Bauble sways on the cover; gold-foil type; gold flip-card countdown; gold-thread programme; gold medallion RSVP; champagne bubbles rising |
| Midnight in Gold | Art-deco gold clock | Hands sweep to midnight, chimes ring, gold flash | Clock on the cover with a real second hand that ticks; gold ring countdown; chapter-ring programme; watch-face RSVP; large "XII" closing |
| The Midnight Gala | Three-tier crystal chandelier | Crystals light tier by tier, candles flicker, light pours down | Chandelier shimmers over a stepped art-deco frame; deco ticket countdown; dance cards under a fan; sunburst RSVP; fan-of-light closing |
| A Night of Sparkle | City skyline over the sea | Canvas fireworks and foil confetti over the city | Fireworks bloom over the skyline; bold Syne type; glass flip countdown; spark markers that twinkle; RSVP with a turning rainbow rim; confetti closing |

### Fonts
- Gilda Display + Jost
- IM Fell English + EB Garamond
- Italiana + Outfit
- Bodoni Moda + Albert Sans
- Poiret One + Libre Baskerville
- Syne + DM Sans

### Shared opening rules
All six openings follow the house opening rules:
- Skip button and Escape key.
- With reduced motion, the opening finishes at once.
- Music starts on the same tap.
- Names never appear before the invitation opens.

No animation is reused between designs.

### Landing pages
Each landing page has its own hero:
- **Christmas:** a string of fairy lights that twinkle, falling snow and the lit tree.
- **New Year's Eve:** a live countdown to midnight on 31 December (India time) and drifting stars.

## 3. Site changes
- **Occasion navigation:** Christmas and New Year's Eve were added to the menu drawer, the occasion pages, the "All designs" filters and the Studio.
- **Pictures:** new occasion medallions and menu icons.
- **Builder:** new steps for Christmas and New Year's Eve. The builder asks for the gathering or party, the programme, the venue and a message, never "couple" or "wedding date".
- **Sharing:** catalogue covers, phone screenshots and WhatsApp/social preview images for all six designs.
- **Search:** the sitemap now includes the landing pages, plus search-page text for both occasions.
- **Database:** one additive migration, `supabase/migrations/20261219000030_festive_collections.sql`. It:
  - allows the two new occasions;
  - adds two categories;
  - links the existing Christmas and New Year's Eve occasions;
  - publishes the six designs.

  No existing row was changed or deleted.

## 4. Quality scores (minimum 85)

How the 100 points are split:

| Area | Points |
|---|---|
| Opening ritual | 20 |
| Artwork | 20 |
| Typography & colour | 15 |
| Section design | 15 |
| Fit on one phone screen | 10 |
| Personalisation | 10 |
| Performance & accessibility | 10 |

| Design | Opening | Art | Type | Sections | Fit | Personal. | Perf/a11y | **Total** |
|---|---|---|---|---|---|---|---|---|
| Christmas at the Manor | 18 | 17 | 14 | 14 | 9 | 9 | 9 | **90** |
| Midnight in Gold | 18 | 16 | 14 | 14 | 9 | 9 | 9 | **89** |
| The Enchanted Christmas | 18 | 17 | 13 | 13 | 9 | 9 | 8 | **87** |
| The Midnight Gala | 18 | 17 | 13 | 14 | 8 | 9 | 8 | **87** |
| The Golden Christmas Soirée | 17 | 15 | 14 | 13 | 9 | 9 | 9 | **86** |
| A Night of Sparkle | 18 | 14 | 14 | 13 | 9 | 9 | 9 | **86** |

These are my own design-review scores, not user data.

## 5. Tests that were actually run

| Check | Result |
|---|---|
| Opening frames (closed, 0.7 s, 1.5 s, opened) for all six | Every design opened, no page errors |
| Every section at 390 px | 8 sections each, horizontal overflow 0, errors 0 |
| Cover at 360 / 375 / 390 / 430 px and desktop 1440 px | Overflow 0, errors 0 for all six |
| Long personalised title (`?a=The Fernandes Family New Year Celebration`) | Wraps cleanly on all six, overflow 0 |
| Demo content against the form rules (same check the server uses) | 0 errors for all six; a wrong icon name in five designs was found and fixed |
| Builder `/build#new=<design>` | Opens with Christmas / New Year steps, no errors |
| Type check (`tsc --noEmit`) | Pass |
| CI deploy (GitHub Actions) | Success |
| Live checks on nyotly.com | All pages return 200, no page errors, no overflow at 390 px |
| Designs hidden until published | Confirmed: before the database step, the landing pages showed "being prepared" and no cards |

Live pages checked: landing pages, occasion pages, the Christmas filter on the "All designs" page, a detail page, the builder and the menu drawer. Prices on the live pages show ₹499.

**Not done:**
- A real payment. Payment behaviour was not touched.
- A Lighthouse or axe accessibility audit.
- A performance trace on a throttled phone.

## 6. Screenshots (`docs/festive-launch/`)

| File | Shows |
|---|---|
| `openings-all.jpg` | Four frames of each opening |
| `openings-christmas-manor.jpg` | Christmas openings, first pass |
| `sections-<design>.jpg` | Every section of each design |
| `mobile-sizes-1.jpg`, `mobile-sizes-2.jpg` | 360 / 390 / 430 px and long-name checks |
| `desktop-covers.jpg` | Desktop covers at 1440 px |
| `covers.jpg` | Catalogue covers and phone shots |
| `landing-pages-mobile.jpg` | Both landing pages, full length |
| `live-check.jpg` | Live site: landing pages, occasion page, catalogue, detail page, builder, menu |

## 7. Limitations and follow-ups
- **Images:** the Enchanted tree artwork is about 119 KB as SVG. It is cached after the opening, but it is the heaviest file here.
- **Fireworks:** the opening uses a canvas animation and has not been profiled on a low-end phone.
- **Music:** the designs use the existing licensed tracks ("festive" and "elegant" moods). No new music was added.
- **Desktop:** the covers use a centred layout rather than a separate two-column composition.
- **Builder preview:** before any name is typed, the preview card says "Your names appear here". This is the same generic text other single-name designs show.
- **Seasonal timing:**
  - The New Year's Eve countdown on the landing page is fixed to midnight 31 December 2026 (IST). It then shows "Happy New Year".
  - To retire the collection after the season, switch the two categories or designs off in admin. No code change is needed.
- **Separate work:** the earlier premium redesign work (Diya Aarti v2 and others) is still saved locally on its own branch. It is not published.
