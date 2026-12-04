# Royal Mirror Garden — design guidelines

Theme key `royal-mirror-garden` · occasion Marriage & Wedding · asset prefix `rmg-`.

## Visual identity
- **Palette:** ivory, champagne gold, blush pink, sage green, with small maroon accents only.
  These are approximate reference values. They were read by eye from the artwork, not taken from a brand file:

  | Colour | Hex |
  |---|---|
  | Ivory | `#F6EBD8` |
  | Champagne gold | `#C9A15A` |
  | Blush | `#F0B9C0` |
  | Sage | `#9DAF82` |
  | Maroon accent | `#8C2232` |

- **Direction:** Mughal-inspired arches and jali, ivory sandstone, gold filigree, lotus, peacock, elephant and floral motifs, and silk drapes.
- **Light:** soft and warm, from the top-left. The look is a refined pastel, not saturated.
- **Watch-outs found during inspection:**
  - The petals (020) are deep rose and magenta, and the gate doors (046/047) and RSVP pieces are rich maroon. Use these sparingly, or tint them in CSS, to stay inside the pastel identity.
  - The concept board (36) and the flattened hero (21) use maroon velvet drapes. That is off-palette, so they are reference only.

## Rules
- Reusable artwork never carries names, dates, addresses or event details. The invitation engine renders those.
  - The supplied RSVP card has text painted in, so it is reference only.
  - The thank-you seal (050) carries the generic words "Thank You". This is allowed, with a note on the asset.
- Never stretch an asset to reach a briefed size. Place it on a canvas, or regenerate it larger.
- Masters are lossless PNG. Pages load the WebP files, and phones load the `-800` versions. Never load masters on a page.
- Respect `prefers-reduced-motion`. Audio never autoplays: the guest turns it on.
- Do not reuse the palace, mandap or hero layers in unrelated themes. Florals, frames, dividers, strings, lanterns, diyas and petals are tagged with `reuse` for wider use.

## Layering for the hero (back to front)
1. 011 sky
2. 012 clouds
3. 013 palace wall
4. 014 arches and cypress
5. 015 mandap, with the names in the arch
6. 018 lanterns
7. 016 drapes
8. 017 pool
9. 019 diyas
10. 020 petals

Mobile canvas is 1320×2600 and desktop canvas is 2880×1620. Today's layers are 1536–2172 px wide. They are sharp on phones and soft on large desktops.
