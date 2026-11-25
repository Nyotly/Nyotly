# NYOTLY Motion System

One reusable, dependency-free animation layer for every page and invitation template.
Showcase (not linked from the website): **/lab/motion**

## Files
- `public/motion/motion.css` — tokens (timing, easing, stagger, palette) + CSS-only effects.
- `public/motion/motion.js` — tiny module: viewport start/pause, pointer hooks, particles, kinetic text,
  split-flap, line drawing, ASCII, presets, motion levels.

## Using it
```html
<link rel="stylesheet" href="/motion/motion.css">
<h1 data-motion="kinetic">Your Celebration.</h1>
<div data-motion="particles" data-motion-count="40"></div>
<p data-motion-in="up" style="--i:2">Staggered entrance</p>
<script type="module">import { Motion } from '/motion/motion.js'; Motion.init();</script>
```
- `Motion.burst(x, y, { count })` — gold particle burst (seal break, RSVP success).
- `Motion.flap(el, 'TODAY!')` — split-flap text.
- `Motion.applyPreset(root, 'heritage' | { preset, overrides })` — fills `[data-motion-slot]` elements.
- `Motion.setEnabled(false)` — owner/visitor “reduce animations” switch.

## Levels (automatic)
`<html data-motion-level>`: **full**; **lite** on low-end devices or Save-Data (fewer particles, no backdrop blur);
**off** with `prefers-reduced-motion` (final static look, no canvas). Effects start only when visible and pause off-screen.

## Presets
| Preset | For | Reveal · Heading · Ambient · Accent · Countdown |
|---|---|---|
| heritage | royal, wedding, puja | particles · kinetic · mesh · holo + deco · flip |
| celebration | sangeet, cocktail, birthday nights | particles · kinetic · mesh · neon · flip |
| gentle | baby, naming | particles · kinetic · mesh · clay · minimal |
| home | housewarming | draw · kinetic · blueprint · iso · flip |
| playful | kids’ themed parties | particles · kinetic · halftone · comic · flip |
| modern | corporate, minimal | fade · kinetic · bauhaus · brutal · flip |
| site | NYOTLY website | particles · kinetic · mesh · holo · glass |

## Classification
- **Signature** (NYOTLY identity): Particles, Liquid Morph, Holographic (sparingly), Glassmorphism (floating UI only),
  Kinetic Typography, Gradient Mesh, Split-Flap, Art Deco (heritage).
- **Contextual**: Neon Glow, Wireframe 3D, Isometric, Clay 3D, Halftone, Bauhaus, Blueprint.
- **Theme only** (specific templates, never core brand pages): ASCII, Comic Book, Retro VHS, Pixel Art, Neo-Brutalism.

Status: system + showcase built; **not yet applied to live pages** (awaiting approval of the recommendations).
