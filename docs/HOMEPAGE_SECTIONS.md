# Homepage sections 4–10 — creative direction (implemented)

Each section is a different "chapter" with its own composition and motion identity, built on the shared
Motion system (`public/motion/`, presets `exhibition · stage · blueprint · editorial · desk · finale`).

| # | Section | Concept | Layout | Motion styles | Interaction | Mobile |
|---|---|---|---|---|---|---|
| 4 | Featured | The Exhibition | numbered index · spotlit pedestal · details | Kinetic Typography, Holographic foil, Liquid reveal (clip-path), Gradient Mesh tinted per design | hover/tap names, swipe/arrow keys, live demo + design links; real published designs only | stage → swipeable index → details |
| 5 | Experience | The Stage (dark) | copy + glass “try this” list · gold phone | Gradient Mesh (night), Particles, Wireframe 3D placeholder, Glassmorphism | tap loads the real invitation (`/i/amit-weds-janaki`) inside the phone; music only after the seal tap; paused via postMessage when scrolled away | phone first |
| 6 | How it works | The Blueprint | zig-zag steps on a gold grid, line between | Blueprint grid + line draw (scroll-scrubbed), Isometric design stack, typed editor mock, Split-Flap link | “Copy the demo link” copies a real link | vertical, line on the left |
| 7 | Why NYOTLY | The Anatomy (editorial spread) | fan of 3 real screens on an Art Deco sunburst · numbered index of 9 benefits | Art Deco, Holographic, Kinetic Typography | hover/tap a benefit → its screen comes forward | fan, then list |
| 8 | FAQ | The Letter Desk | sticky heading + sealed envelope · accordion | Liquid Morph blob, gliding gold indicator | one open at a time, keyboard accessible, FAQPage structured data | stacked |
| 9 | Final CTA | The Seal | burgundy scene, rotating sunburst, envelope + official seal | Gradient Mesh, Particles, Art Deco rays, seal stamp + burst, Kinetic Typography | Create (→ /invitations) · Explore (→ /occasions) | centred |
| 10 | Footer | The Colophon | brand · Explore · Information · Policies · Support | none (deliberately calm) | real links only | brand, then 2×2 |

Not used on NYOTLY’s own pages (reserved for themed invitation templates): Neon Glow, Clay 3D, ASCII Art,
Comic Book, Retro VHS, Halftone, Bauhaus, Pixel Art, Neo-Brutalism.

Security note: invitation pages (`/i/…`, `/preview/…`) may now be framed by NYOTLY’s own pages only
(`frame-ancestors 'self'`, `X-Frame-Options: SAMEORIGIN`); every other page still forbids framing.
