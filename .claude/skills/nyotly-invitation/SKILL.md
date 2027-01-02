---
name: nyotly-invitation
description: "NYOTLY's own playbook for interactive invitation websites. Use it whenever you design, build, edit, review, preview or publish an invitation design or a demo invitation: wedding, birthday, housewarming, puja, baby celebration or any other occasion. That covers templates in public/engine/templates, openings (envelope, gatefold, door, flaps, glitter or a new one), invitation sections, RSVP, invitation artwork in design-library/ and public/library/, and invitation motion. It applies even when the user only says \"new design\", \"make an invitation\", \"improve the opening\" or \"make it more premium\"."
---

# NYOTLY Invitation

NYOTLY (nyotly.com) sells interactive invitation websites for Indian celebrations. Every design is a product a family will send to hundreds of guests on their phones. The bar is a premium printed invitation that comes alive. A web page with an envelope on top is not enough.

## Non-negotiables (owner rules; never trade these for a better effect)

- **Brand.**
  - Write the name as **NYOTLY** in text (logo artwork may differ).
  - Taglines: *WHERE INVITATIONS BECOME CELEBRATIONS* and *जहाँ आमंत्रण बने उत्सव* (`lang="hi"`).
  - "Nyota" is न्योता, an invitation. Never call it Swahili or "star".
  - Do not modify `brand/`.
- **Truth.**
  - No fake reviews, statistics, prices, products or claims.
  - Demo couple: **Amit & Janaki**.
  - Prices come from the design config (`catalogue.price`). A temporary site-wide override may be active in `public/engine/templates/registry.js` (`PRICE_OVERRIDE`).
  - Reels and videos never show a price, at the end or anywhere else (owner rule). End on the design name, the logo and nyotly.com.
  - New films carry a small official NYOTLY logo at the top (on an ivory tag when the scene is dark; never recolour the logo). The Nyota Wedding film stays without it (owner, Dec 2026).
  - Every reel has its own idea; never repeat a style (owner, Dec 2026). Take the idea from the design itself. Already used: hand and phone with serif headlines (Nyota Wedding, Mandir Bagh), handwritten paper notes (Royal Burgundy), a talking magic mirror with lipstick captions and a velvet back (Royal Mirror Garden), a camera flying between lit windows with captions on awnings (Khidki), a stop-motion cat narrator and cardboard boxes (Saamaan), a claw machine with LED captions and 8-bit music (Inaam), a 1970s radio show with record sleeves and a tuning dial (Side A), a spoof wildlife documentary with a hushed narrator, species labels and a hidden camera (The Great Indian Baraati), a beat-cut character teaser of one bride in seven looks that opens on an upside-down stare (Ek Dulhan Saat Mood), guests seen through a door peephole with the doorbell as the beat (Kaun Hai, housewarming), a police line-up whodunit with talking suspects, chalk boards, crime tape and CCTV (Cake Mein Ungli, birthday).
  - Story reels may use generated people and a generated narrator (open-licence models only: FLUX.2 klein 4B, VoxCPM2, both Apache-2.0). Characters are invented, never a real person; say in the post that pictures and voice are AI-made; website screens stay real recordings; show only addresses that open.
  - Shared by all films: one tap, every section of the real invitation, no price, Hindi voice-over in "Voice 1" (Kokoro `hf_alpha`, speed .92, Apache licence; a second voice may answer it), music from `public/engine/songs.js`.
  - Say "preview" or "sample", never "demo", anywhere a visitor looks (sample phone numbers are the one exception). `tests/start.test.mjs` checks it.
- **Originality.**
  - Artwork must be original or licensed and recorded in a licensing register.
  - Never copy a competitor's or a living artist's design.
  - Paid Framer or Canva templates can be benchmarks for quality, never sources.
- **Publishing.**
  - A new design goes live only after the owner says **"Make it live"**.
  - Until then it is reachable only at `/preview/<id>`, and the database `templates` row stays unpublished.
- **Architecture.**
  - Vanilla ES modules, CSS and the Cloudflare Worker. No frameworks.
  - No new runtime dependencies without the owner's approval.
  - No Vercel. Keep Supabase and Cloudflare.
  - Database changes go in additive migrations only.
  - Never expose or hardcode secrets.
- **Guests' phones first.**
  - Design for 360/375/390/430 px first.
  - Desktop gets its own composition, not a stretched phone.
  - No horizontal overflow at any size.

## Engine map (read `references/engine-map.md` for details)

| Piece | Where |
|---|---|
| Design config (sections, theme, opening, decor, demo content, catalogue) | `public/engine/templates/<id>/config.js` |
| Design styling, art placement, motion | `public/engine/templates/<id>/theme.css`, scoped `body[data-theme="<id>"]` |
| Register a design | one import + one line in `public/engine/templates/registry.js` |
| Openings (reusable) | `public/engine/openings/{gatefold,door,flaps,glitter}.js` + `envelope.js`, chosen in `guest.js` by `config.opening.type` |
| Section renderers (15) | `public/engine/render.js` |
| Shared content schemas | `public/engine/library/{wedding,celebration}.js`, `fields.js`, validated by `schema.js` in browser and Worker |
| Artwork | originals `design-library/originals/<theme>/` → masters `design-library/<theme>/` → delivery WebP `public/library/<theme>/` |
| Guest / preview routes | `/i/<slug>` (published), `/preview/<id>` (design demo), `?open` skips the opening |

## Workflow for a new or upgraded design

1. **Brief → concept.** Write one paragraph: occasion, tradition or region, mood, the single "moment" guests will remember, and the opening ritual. Ritual matters more than effect: breaking a seal, opening temple doors, untying a ribbon, unrolling a scroll, lighting a diya. Get approval when the brief is open.
2. **Art inventory.** For weddings, first search the master library (`docs/WEDDING_ASSET_LIBRARY.md`, `getWeddingAssets()` in `public/engine/wedding-assets/`): reuse by ID, add new approved pieces to it, never duplicate. List every layer needed, then check the design library for reusable pieces (`design-library/README.md`, `reuse` tags) before making anything new. Follow `references/artwork.md`.
3. **Config + theme.**
   - Start from the closest existing design.
   - Reuse the occasion schema in `public/engine/library/`, so content stays portable between designs.
   - Never invent a field that no renderer shows.
4. **Opening.**
   - Reuse an opening module with new art where possible.
   - A new opening must follow the contract in `references/engine-map.md`: skip button, Escape key, reduced motion, music starts on the same tap, names never shown before opening.
5. **Motion.** Follow `references/motion-grammar.md`. For timelines and scroll work load the **gsap-*** skills. GSAP is approved on guest pages through `src/client/invite-motion.js` (see that file for how openings use it). Use the **threejs-*** skills for 3D, with at most one 3D scene.
6. **Design review.** Run **impeccable** `critique` on the cover, the opening and one inner section. Then `polish` and `adapt` for phones. Brand fonts and the brand palette are allow-listed in `.impeccable/config.json`; the owner's taste wins over generic rules.
7. **Verify.** Work through `references/release-checklist.md`:
   - screenshots at 360/375/390/430/768/1280/1440;
   - a Chrome DevTools performance trace on a throttled phone profile;
   - an axe accessibility scan;
   - the reduced-motion pass.
8. **Show the owner.** Send screenshots and the `/preview/<id>` link, and explain in plain language. Wait for **"Make it live"**.
9. **Publish** (only after approval):
   - add the migration inserting the `templates` row and its occasion links;
   - add the catalogue cover;
   - make phone shots with `scripts/art/phone-shots.cjs`;
   - update the design's doc in `docs/`;
   - deploy, then check `/preview/<id>` and a test `/i/<slug>` live.

## Which skill to use, and when

| Need | Skill |
|---|---|
| Composition, typography, colour, critique, polish, phone adaptation | `impeccable` |
| Opening and section timelines, ScrollTrigger, SVG drawing, SplitText, reduced motion | `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-performance` |
| 3D envelope, petals and particles, shaders | `threejs-*` |
| Worker routes, headers, caching | `workers-best-practices`, `wrangler`, `web-perf` |
| RSVP and other tables, RLS, queries | `supabase`, `supabase-postgres-best-practices` |
| Browser tests and screenshots | `webapp-testing` (Playwright and Chromium are in every session) |
| Performance traces, Lighthouse | Chrome DevTools MCP (`.mcp.json`) |
| Improving this skill | `skill-creator` |

## Writing to the owner

The owner is non-technical:
- Explain outcomes in plain words.
- Send screenshots.
- Name the decision you need.
- Never paste secrets, and never ask for them in chat.
