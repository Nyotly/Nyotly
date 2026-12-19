# Engine map

Verified against the code on 17 Dec 2026. If something here disagrees with the code, the code wins: fix this file.

## A design = one folder + one registry line
```
public/engine/templates/<id>/config.js   ← everything the engine needs
public/engine/templates/<id>/theme.css   ← styling + art placement + motion, scoped body[data-theme="<id>"]
public/engine/templates/registry.js       ← import + add to `templates`
```
- **Id format:** `<name>-<occasion>-001`, for example `royal-mirror-garden-wedding-001`.
- **Price override:** `registry.js` wraps each design with `withEngineFeatures`, which adds the music section, music defaults and the temporary `PRICE_OVERRIDE`.

## config.js — main keys (see royal-mirror-garden-wedding-001 for a full example)
| Key | Purpose |
|---|---|
| `id`, `name`, `occasion`, `version`, `timezoneOffset: '+05:30'` | identity |
| `layout` | `'classic'` (stacked sections) or `'story'` (scroll scenes via `/js/dist/story.js`) |
| `singleName`, `slugWord`, `titleSuffix` | non-couple occasions (baby, birthday, puja) |
| `catalogue` | `{ opening, palette, style, cover, summary, formats, features[], price }`; features must be true and visible in the design |
| `theme` | `{ stylesheet, fonts (Google Fonts URL), palette {…} }` |
| `opening` | `{ type: 'gatefold' \| 'door' \| 'flaps' \| 'glitter' \| 'envelope' \| 'heirloom' \| 'aangan', …art paths, prompt }` |
| `decor` | per-section arrays of `{ src, srcset?, cls, priority? }` image layers; positions and motion live in theme.css |
| `schema` | sections and fields, normally imported from `public/engine/library/<occasion>.js` (`weddingSchema`, celebration) |
| `demo` | the content shown at `/preview/<id>`, always Amit & Janaki for couples |
| `music` | `{ volume, fadeInMs }` (engine default .35 / 2500 ms); tracks are cleared originals, see `docs/MUSIC_LICENCE.md` |

Image helper pattern (`W(path, small)`): use `-800.webp` for phones and the full file for ≥ 800w, via `srcset`.

## Openings contract (`public/engine/openings/*.js`)
Each module exports a `mount…(opts)` function, called from `guest.js` with `{ config, music, names, dateText }`. It returns a promise that resolves when the invitation should be shown.

Every opening must:
1. Show a closed object first: card, envelope, doors or curtain, with a short `prompt` ("Tap the seal to open").
2. Open on one tap or click **and** with the Enter or Space key, start music in the same gesture, and offer **Skip**. **Escape** skips.
3. Under `prefers-reduced-motion: reduce`, open at once (a short fade at most).
4. Never show the guest names on the closed object (the hosts may want a surprise). Show them after opening.
5. Remove its overlay and listeners afterwards, so the page scrolls normally.
6. Use transforms and opacity only. Petal and particle sprites get removed after their animation (gatefold removes them at 9 s).

`?open` in the URL skips the opening (used for screenshots and "your names" thumbnails). `?still` also disables the story scroll.

## Sections
`render.js` has 15 renderers: cover, invite, countdown, events (timeline, cards, spotlight), venue (+ tabs and map), gallery (+ arc), couple, info, family, contacts, faq, custom, rsvp, closing, music. Sections fade in through an IntersectionObserver in `guest.js`; children stagger through `--i`.

Content is one JSON document per immutable version. `schema.js` validates it in both the browser and the Worker, so a new field needs schema, renderer and validation together.

## Routes and data
- `/preview/<id>`: the design demo. `?a=&b=` previews names in the browser only; nothing is saved.
- `/i/<slug>`: the published invitation. Unpublished returns 403 with a friendly message. Guests always see `published_version`.
- `/build`, `/manage`: the customer editor; payments go through Razorpay (`docs/PAYMENTS.md`).
- Database: `templates` (status), `template_occasions`, `invitations`, `invitation_versions`, `rsvps`. RLS is on for every table, and access is server-side only.
- Publish migration pattern: `supabase/migrations/20261206000018_royal_mirror_garden_template.sql`.

## Desktop
Landscape screens ≥ 900 px get the engine's desktop layout (`engine.css`). A design refines it under the same media query, prefixed `body[data-theme="<id>"]`. Always check 1280×720 and 1440×900.

## Related docs
- `docs/MASTER_INVITATION_ENGINE.md`
- `docs/MOTION_SYSTEM.md`
- `docs/ROYAL_MIRROR_GARDEN.md` (the most complete design)
- `docs/IVORY_FLORAL_WEDDING.md`
- `docs/MITHILA_WEDDING.md`
- `docs/PUJA_BABY_DESIGNS.md`
- `docs/ANIMATION_AUDIT.md`
