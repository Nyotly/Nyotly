# NYOTLY — 3D & Animation Technology Audit

**Date:** 25 November 2026 · **Status:** for founder approval. Only the prototype page (`/lab/envelope`, hidden from search) uses the new technology. No live page has changed.

## 1. Current technology audit

| Area | What exists today |
|---|---|
| Framework | **None.** Plain HTML + CSS + JavaScript ES modules. No React, no bundler for the site. |
| Hosting | One Cloudflare Worker (TypeScript) serving static files + APIs. |
| Runtime libraries | **Zero** before this audit. |
| Dev tools | wrangler 4.159.0, TypeScript 5.9.3, Workers types (all pinned). |
| Animation today | CSS 3D transforms + small vanilla JS: homepage ivory envelope, invitation envelope, scroll reveals. |

**Measured performance (simulated mid-range Android: 4× slower CPU, 4G):**

| Page | First paint / LCP | Layout shift | Main-thread blocking | JS | Total |
|---|---|---|---|---|---|
| Homepage | 1.26 s | 0 | 0.24 s | 28 KB | 422 KB |
| Invitation (`/i/…`) | 2.6 s / 3.8 s | 0.005 | 0.27 s | 37 KB | 267 KB — **fonts are 197 KB** (4 families); worth trimming separately |

## 2. Recommended animation architecture

| Need | Technology | Why |
|---|---|---|
| Real 3D (Living Envelope, floating invitation previews, 3D phone showcase) | **Three.js 0.187.0, vanilla** | Real lighting, embossed paper, metallic gold, depth. Used **only** where 3D genuinely adds value. |
| Cinematic timelines & scroll storytelling | **GSAP 3.15.1** (+ ScrollTrigger when we start scroll work) | Industry-standard sequencing; free for commercial use under GSAP’s Standard License. One timeline engine for both 3D and DOM. |
| Simple hovers, card tilt, transitions | **CSS** (transforms, transitions, scroll-driven where supported) | Zero cost, GPU-friendly. |
| Bundling the 3D code | **esbuild 0.28.2** (build-time only) | Bundles only what the 3D scene uses into one lazy file. |

**Not recommended now**

| Suggested | Decision | Reason |
|---|---|---|
| React Three Fiber | ✗ | Requires React. NYOTLY has no React; adopting it means rebuilding every page, adding ~45 KB before any animation. R3F adds convenience, not capability. |
| Motion for React | ✗ | Also needs React, and would duplicate GSAP. One animation system = smaller, more consistent. |
| Post-processing (bloom etc.) | ✗ for now | Heavy on phones. Glow is done with light + additive sprites instead. |

**Fallback tiers** (decided per device, automatically):
1. **3D full quality** — desktops/laptops with WebGL2.
2. **3D mobile quality** — phones: lower texture size, fewer particles, smaller shadows, 30 fps idle.
3. **Lightweight CSS envelope** — reduced-motion on, Data Saver on, < 4 GB memory, < 4 CPU cores, or no WebGL2. The 3D file is **never downloaded** in this tier.

## 3. Dependencies added

| Package | Version | Type | Notes |
|---|---|---|---|
| three | 0.187.0 | runtime (bundled) | released 30 Oct 2026, stable |
| gsap | 3.15.1 | runtime (bundled) | released 4 Nov 2026, Standard “no charge” license |
| esbuild | 0.28.2 | build only | bundles `src/client/envelope3d.js` → `/lab/envelope3d.js` |

Deploy pipeline gains one step: `npm run build` before `wrangler deploy`.

## 4. Performance & cost

- **3D bundle:** 174 KB compressed (650 KB raw), almost all Three.js. Loaded **after** the page finishes loading, only when the envelope is on screen, only on capable devices.
- **No effect on first view:** the CSS envelope paints first (LCP 0.85 s on the prototype page); the 3D scene cross-fades in when ready.
- **Scene cost:** ~21 draw calls, ~540 triangles, 21 textures generated in the browser (no image downloads beyond the seal and florals).
- **Rendering policy (measured):** 30 fps while idle on screen · **0** when off-screen · **0** after 15 s without interaction · **0** once the opening has settled · full rate only during the opening or touch/mouse interaction · pauses in background tabs.
- **Start-up work:** 2.3 s of main-thread work on the worst-case test (software graphics at 4× CPU slowdown); real phone GPUs are much faster. Further reduction is possible by pre-baking textures as images.
- **Money:** no new services, no licences to buy. Cloudflare bandwidth for the extra 174 KB is within the free plan.

## 5. Prototype

`https://nyotly.com/lab/envelope` — modes: **Auto**, **Force 3D**, **Lightweight (CSS)**.

Real-time 3D envelope: embossed ivory paper that reacts to light, metallic gold rims, hinged flap with burgundy lining, the NYOTLY gold wax seal as a real 3D disc, soft cast shadow, gold sparkles and floating florals. Opening timeline (GSAP): seal lifts and flies off → warm light ignites inside → flap swings open → light burst → card rises, comes forward and settles. Mouse/finger tilt, tap to open, accessible “Open the invitation” button, replay.

## 6. Proposed rollout (after approval)

1. Homepage hero → 3D envelope (CSS envelope stays as poster + fallback).
2. Invitation pages → 3D opening as an optional template feature (Royal Burgundy first).
3. GSAP ScrollTrigger section transitions on the homepage (restrained).
4. 3D phone showcase + floating invitation previews (one shared, lazily-created 3D canvas).
5. Card depth/parallax with CSS (no 3D needed).
