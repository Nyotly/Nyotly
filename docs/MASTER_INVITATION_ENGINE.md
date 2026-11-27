# NYOTLY Master Invitation Engine — Phase 1: Audit & Architecture

Status: **Phase 1 complete (audit + plan). Phases 2–6 not started.** Nothing in this document is claimed as
implemented unless it is listed under “What exists today”.

## 1. What exists today (verified in the codebase and the live database, 26 Nov 2026)

| Area | Current implementation |
|---|---|
| Hosting | Cloudflare Worker (`src/worker.ts`) + static assets (`public/`). No framework; vanilla ES modules. |
| Database | Supabase Postgres, accessed **only server-side** via REST with the secret key (Worker secret). 18 tables, **RLS on all of them**. |
| Auth | Customers: no accounts — a private **owner token** (only its SHA-256 hash stored, `owner_tokens`). Admins: Supabase Auth magic link + `admin_users` + `is_admin()` RLS. |
| Storage | `invitation-media` (private, 8 MB, jpeg/png/webp; served via Worker only when the photo is in a *published* version) · `catalogue-art` (public). |
| Content model | Each design (`public/engine/templates/<id>/config.js`) declares `schema.sections[].fields[]` (types: text, textarea, date, time, url, link, phone, toggle, select, number, image, list). Customer content = one JSON document per **immutable version** (`invitation_versions`), validated by the same `schema.js` in the browser **and** the Worker. Guests always see `published_version`. |
| Sections (renderers) | `render.js`: cover, invite, countdown, events (timeline / per-function cards), venue (+ tabs & map), gallery (+ arc), couple, info (good-to-know), family, contacts, faq, custom, rsvp, closing, music — 15 reusable renderers. |
| Shared field library | `public/engine/fields.js` (event card designs, colour families, timer styles, shared section definitions). |
| Openings | Registry: envelope (2D + 3D), door, glitter-curtain. |
| Layouts | `stack` (default) and `story` (illustrated scroll scenes). |
| Themes | Per-design `theme.css` + palette/fonts in config; scoped by `[data-theme]`. |
| Motion | `public/motion/` system: levels (full/lite/off), presets, 20 effects. |
| Music | 5 original, cleared tracks (`docs/MUSIC_LICENCE.md`); starts only on guest gesture. |
| RSVP | `rsvps` table (name, attending, count, message, idempotency key), rate-limited; owner sees list + CSV. |
| Catalogue | `occasion_categories`, `occasions`, `traditions`, `occasion_functions`, `products`, `templates`, links; admin UI. |
| Workflows | Customer: create → draft (unpaid, private) → edit/preview/save → publish (admin “mark as paid”) → share. Admin: products, templates, catalogue, invitations. |

## 2. Gaps against the Master Engine brief

| Brief item | Status today |
|---|---|
| Content definitions shared by all designs | **Partly.** Sections are still declared per design (duplicated, some via `fields.js`). |
| Theme independence (switch design, keep content) | **No.** Content keys differ slightly between designs; no migration between designs. |
| 16 wedding sections | 10 covered by existing renderers; **new**: Our Story (as its own section), Our Roots, Our Families (expanded), Hospitality & Stay, Need Any Help (enquiries), Royal Invitation (personalised greeting). |
| Languages | **None** (English only; Hindi text works but no per-language content). |
| Guest-specific invitations / guest list | **None.** |
| Event-wise RSVP, dietary, accommodation, transport | **None** (single attending + count). |
| Enquiries, guest book, photo contributions, QR passes, check-in, analytics | **None.** |
| Section/field catalogue manageable by admin | **None** (code only). |
| Master artwork separate from delivery variants | Partly (scripts generate `-m`/`-400` WebP; originals not archived). |

## 3. Architecture decision (recommended)

**Section and field definitions live in code** — one versioned library per occasion
(`public/engine/library/<occasion>.js`) shared by the browser editor, the renderers and Worker validation —
and are **mirrored into the database** as a read-only catalogue for admin reporting and per-design defaults.

Why not define fields only in the database: every field needs a renderer, validation and a migration path;
letting admins invent fields at runtime would produce fields nothing can display, and would let a typo break
live invitations. What admins *can* manage in the database: which sections a design offers, their default order,
default headings, required/optional overrides, themes, artwork, animation presets and availability.

### Entity map (brief §5) → storage
| Entity | Where |
|---|---|
| A Occasion catalogue | existing tables (`occasion_categories`, `occasions`, …) |
| B Section catalogue · C Field definitions | code library (source of truth) + new `section_catalogue` mirror |
| D Functionality catalogue | new `feature_catalogue` (guest list, enquiries, guest book, passes…) + per-invitation switches |
| E Themes · F Layouts · G Animation | design config (code) + `templates` row; new `theme_tokens` per design |
| H Artwork & media | `catalogue-art` / `invitation-media` + new `media_variants` record (master vs delivery) |
| I Invitation instances | existing `invitations` |
| J Section configuration · K Content | **structured JSON per version** (`invitation_versions.content`), keyed by section, validated against the library — the one place flexible JSON is appropriate; immutable versions give history and safe publishing |
| L Guests | new `guests` (private; owner-only) + `guest_invites` (per-guest link tokens, hashed) |
| M RSVP submissions | extend `rsvps` (+ guest_id, event-wise answers, dietary, accessibility, stay, transport) |
| N Events | stable `event.id` inside content (needed for event-wise RSVP and calendar) |
| O Enquiries | new `enquiries` (private, rate-limited) |
| P Publishing & version history | existing `invitation_versions` + `published_version` |
| Guest book / photo contributions | new `guestbook_entries`, `media.contributor` (moderated, owner-approves) |
| Passes / check-in | new `guest_passes` (hashed token) + `checkins` |
| Analytics | new `invitation_stats` (daily aggregate counts only — no personal data) |

### Theme independence
Content keys come from the **occasion library**, never from the design. A design only *selects* sections,
supplies defaults, theme tokens, layout and motion preset. Switching design = same content document,
different renderer styling; fields a design does not show are kept, not deleted.

## 4. Phased plan
1. ✅ Audit & architecture (this document).
2. Wedding library: 16 sections, full field catalogue, validation (`library/wedding.js`) + docs
   `WEDDING_CONTENT_CATALOGUE.md`, `SECTION_FIELD_SCHEMA.md`.
3. Database: additive migrations only (no destructive changes); RLS for every new table; data-migration
   script that maps today’s three designs onto the library with no content loss.
4. Renderers for the new sections; existing designs switched to the library.
5. Editor (section toggles/order/languages, guest list, enquiries inbox) and admin (catalogue, themes, reports).
6. Remaining docs + full test pass.

Remaining docs from the brief will be created in the phase where their content becomes real, following the
project convention (`docs/UPPER_SNAKE.md`): INVITATION_DATABASE_ARCHITECTURE, DESIGN_THEME_ARCHITECTURE,
ARTWORK_MEDIA_STANDARDS, ANIMATION_FUNCTIONALITY_LIBRARY, CUSTOMER_ADMIN_WORKFLOWS,
PRIVACY_SECURITY_REQUIREMENTS, FUTURE_OCCASION_EXPANSION.

## Desktop & laptop layout (every design, automatic)
Guest pages on landscape screens ≥ 900px get a desktop layout from `engine.css` (block "Desktop & laptop — default for every design"):
the invitation widens from a phone strip to a page (min 1120px, or the design's own `--inv-max` if wider), the cover fills the screen,
celebrations sit side by side (cards 320–340px, up to 3 per row), and the gallery, good-to-know, families, roots, stay and contacts use the width.
Phones, upright tablets and the builder's live preview keep the mobile layout (rules are scoped to `body[data-theme]` + the media query).
Story layouts (`inv-story`) are already composed for wide screens and are left alone.
A design can refine it in its own `theme.css` under the same media query, prefixed `body[data-theme="<id>"]` —
see Ivory Floral (portrait envelope on a lit table, two-part cover, lily corners). **New designs: check `/preview/<id>` at 1280×720 and 1440×900 before publishing.**
