# NYOTLY Studio: invitations made from scratch (`/studio`)

**One document, one renderer.** A design is plain data (`content.studio.doc`), never HTML or script. `public/engine/studio/model.js` rebuilds every document from an allow-list (`cleanDoc`) in the browser and again in the Worker; `render.js` draws it on the canvas, in the preview and on the published page, so all three match.

| Piece | Where |
|---|---|
| Document model, limits, allow-lists | `public/engine/studio/model.js` (30 sections, 450 objects, 150 KB) |
| Drawing, entrances, ambient motion | `public/engine/studio/render.js`, `studio.css` |
| Openings (big letter, envelope, gift, seal, curtain, doors, scroll), wax seal | `public/engine/studio/opening.js` |
| Ready looks (colours, lettering, artwork on the owner's own words; what a look brings is marked `lk`) | `public/engine/studio/looks.js` |
| The dial, the live phone, dragging colours and wax | `public/engine/studio/editor/first.js` |
| Functions with a photo beside the words (`st.cards: photo`, shapes in `st.shot`), and the drawing shown when there is no photo | `functionArt` in `public/engine/studio/render.js`, tiles in `editor/form.js` |
| Palettes, font pairs, starter layouts | `public/engine/studio/ideas.js` |
| Lettering (52 families, only used ones load) | `public/engine/studio/fonts.js` |
| Artwork, textures, patterns | `public/engine/studio/{art,tex}`, index `library.json`, made by `scripts/art/studio_art.py` |
| Editor | `public/studio.html`, `public/engine/studio/editor/` |
| Payment summary, replies and links | `/manage#t=…&pay=1` and `&tools=1` (`public/engine/editor.js`) |
| Earlier versions | `/api/manage/history` in `src/worker.ts`, table `draft_snapshots` (newest 20) |

- Functional sections (RSVP, map, countdown, functions, gallery…) are the same section renderers used by every ready-made design.
- **Price by photos** (`studio/plan.js`, amounts in `engine/prices.js`): 1 card only ₹499, 2 own photos anywhere ₹999, 3 guests add photos (`doc.gp`) ₹1999. The server works it out from the saved design, keeps the level in `orders.plan`, refuses to publish above the level bought (402 `upgrade`) and sells only the difference (`POST checkout { upgrade }`).
- `studio-wedding-001` and `studio-celebration-001` are the two products behind it. Exactly these two ids are left out of the catalogue, sitemap and design pages.
- Payment, publishing, ownership and guest access are the existing ones: a guest link opens only when the server has verified payment.
- **Add artwork:** add it to `scripts/art/studio_art.py`, run it, and it appears in the library with its category and search words. Original or licensed artwork only. No National Flag, Ashoka chakra, State Emblem or Red Cross.
- **Tests:** `tests/studio.test.mjs`, and the Studio cases in `tests/server.test.mjs`.
- **Roll back:** revert the release commit. The database change is additive and can stay.

## Free PDF invitation (`/free-pdf-invitation`)
Made entirely in the visitor's browser, so it costs nothing to run and no personal detail is uploaded. `public/engine/pdf/paint.js` draws the pages on canvas from the Studio looks; `file.js` writes the PDF (one picture per page plus tappable links); `maker.js` is the page. `kits.js` holds the 14 occasions: for each, its wording, the people named on real cards (parents, hosts, chief guest…), its usual programme with drawings, the notes guests look for, and the designs made for it. Pages: cover → family or hosts → programme (one day, a timeline) or functions (several days, one arch each) → good to know → details with map and WhatsApp buttons. Examples show in the preview only; empty boxes are left out of the file. NYOTLY's mark is on every page and its logo band on the last one.
