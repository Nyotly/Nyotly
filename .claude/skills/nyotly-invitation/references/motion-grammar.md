# Motion grammar for NYOTLY invitations

Motion should feel like handling a precious object: weight, paper, light. It is not app UI. Every movement needs a reason a guest would feel.

## The three acts
1. **Anticipation (closed object, 0–2 s idle).** Very small life only: a slow glint across foil, a seal breathing ±1.5 % scale, petals settling. Nothing loops faster than 4 s.
2. **The ritual (tap → 2.4–3.6 s total).** Sequence: press → release → reveal → arrival.
   - **Press:** the seal or handle dips 3–5 % (120–180 ms, `power2.in`).
   - **Release:** a crack, untie or unlatch (250–400 ms).
   - **Reveal:** doors or flaps or the scroll open on real hinges and axes (700–1100 ms, `power3.inOut`), with depth from light spill and a shadow that moves.
   - **Arrival:** the scene dissolves forward into the cover. Names arrive last (letter or word stagger 40–60 ms, 600–900 ms total).
3. **Living page (after opening).**
   - Sections enter with one consistent move: 16–24 px rise and fade, 500–700 ms, stagger 60–90 ms, at most 8 items.
   - Ambient life (lanterns, clouds, diyas, petals) runs only while it is on screen.

## Easing and timing tokens
- Entrances `power3.out` / CSS `cubic-bezier(.16,1,.3,1)`.
- Hinges `power3.inOut` / `cubic-bezier(.65,0,.35,1)`.
- Never linear, except for continuous drift.
- Durations: micro 120–200 ms; standard 400–700 ms; scene 900–1400 ms. Nothing a guest must wait for runs past 1.4 s without a skip.

## Ritual library (reuse before inventing)
| Ritual | Module today | Suits |
|---|---|---|
| Break the wax/lotus seal, gatefold doors | `gatefold.js` | royal weddings, engagements |
| Temple or palace doors | `door.js` | puja, temple weddings, griha pravesh |
| Envelope flaps (2D/3D) | `envelope.js`, `flaps.js` | all occasions |
| Glitter curtain | `glitter.js` | birthdays, sangeet, night parties |
| Draw a kolam in one line, light four diyas | `aangan.js` (+ `aangan.css`) | puja, Deepavali, Griha Pravesh, Pongal |
| *Ideas not built yet:* untie a mauli thread or ribbon; unroll a scroll; light a diya to reveal; lift a veil; unfold a kite (birthdays); open a cradle canopy (baby) | — | new designs |

## Performance budget (mid-range Android, 4× CPU throttle)
- The opening holds about 60 fps. Animate only `transform` and `opacity`; never `filter: blur()` on moving elements, and no layout properties.
- At most 24 sprites in flight; remove them after use. At most one WebGL scene per page, paused when off screen.
- Opening artwork (closed card) ≤ 450 KB total on phones; first-screen LCP image preloaded (`priority: true`).
- `will-change` only during the animation, removed afterwards.

## Reduced motion and low-end devices
- `prefers-reduced-motion: reduce`: openings open instantly, ambient loops stop, scroll scenes show their final state, meaning stays (no information only in motion).
- `public/motion` levels: `full` / `lite` (Save-Data, low-end: fewer particles, no blur) / `off`.

## GSAP on guest pages (approved by the owner, 18 Dec 2026)
- `src/client/invite-motion.js` (bundled to `/js/dist/invite-motion.js`, ~47 KB gzip incl. GSAP core and ScrollTrigger, shared and cached) loads **in the background** after the invitation renders.
- It never loads for reduced motion, `?still` or `?open`. Story layouts keep their own GSAP (`story.js`).
- It provides:
  - `gatefoldRitual`: the gatefold opening as one timeline;
  - `prepNames` / `namesArrival`: names written in letter by letter after any opening, with the text restored afterwards;
  - `coverDepth`: scroll depth for layered covers, through the CSS `translate` property, so design animations stay intact.
- Openings receive `motion()` (the module, or null). **Always keep the CSS path working**: if the module isn't loaded yet, the CSS version runs.
- New rituals: add a `…Ritual(overlay, { onDone })` export and call it the same way. Use transform and opacity only, `force3D: false` on clipped or filtered pieces, and add `.gx` to the overlay to switch off competing CSS transitions.
- Door, flaps, glitter and envelope openings still run on CSS. Upgrade them one at a time, with frame-by-frame screenshots.
