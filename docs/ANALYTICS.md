# NYOTLY visitor analytics (Command Centre · Phase 2)

First-party, privacy-conscious visitor counting. No cookies, no third-party trackers, no session recording.

## What is collected
| Piece | Where | Notes |
|---|---|---|
| `public/js/track.js` | every public page except `/admin`, `/i/*` (guest invitations), `/preview/*`, `/lab/*` | Off when the browser sends Do Not Track / Global Privacy Control |
| Visitor id | `localStorage.ny_v` (random UUID, 180 days) | Hashed again on the server with `RATE_SALT` before storage |
| Visit (session) | `localStorage.ny_s` (random hex, ends after 30 quiet minutes) | |
| Collector | `POST /api/e` → `src/analytics.ts` | Event whitelist, bot filter, origin check, 16 KB / 25 events per request, 240 events/min per network |
| Server events | `serverEvent()` in the Worker | `rsvp_submit` now; `payment_success` / `payment_failed` only from verified Razorpay webhooks (Phase 4). A browser can never send payment events. |

Browser events: `page_view`, `page_leave` (visible time), `search` (text + result count), `design_preview`, `favourite`,
`create_click`, `design_select`, `personalise_start`, `builder_preview`, `checkout_start`, `web_vitals` (LCP, CLS, INP).

Stored per event: path, design/occasion slug, referrer host + channel + UTM tags (first page of a visit only),
Cloudflare's approximate country / state / city, device type, browser, OS, screen-size bucket. **Never stored:** raw IP,
names, emails, form contents, invitation contents, mouse movement.

## Internal traffic
Events are marked `internal` (and left out of every report) when the host is not `nyotly.com`, or when the browser has
`localStorage['nyotly-internal'] = '1'` — set automatically when an admin signs in to the Command Centre.

## Database (`supabase/migrations/20261204000015_analytics.sql`)
- `analytics_events` — raw events, RLS on, no policies, all grants revoked from `anon`/`authenticated`. Only the Worker's server key writes.
- `analytics_daily` — daily totals kept after raw events are deleted.
- `analytics_report(from, to, tz, internal)` — not callable by any client role.
- `admin_analytics(from, to)` — admins with two-step sign-in only (`is_admin()`), max 400 days.
- `admin_live()` — online now (5 min), active visits (30 min), today vs the same time yesterday (India time).
- `analytics_prune()` — nightly Worker cron (`30 21 * * *` UTC = 03:00 IST): keeps daily totals, deletes raw events older than 90 days.

## Admin screens
`public/js/admin/analytics.js` (Traffic, Behaviour, Devices) and `public/js/admin/charts.js` (hand-drawn SVG charts,
each with a "Show as table" fallback). Periods: today, yesterday, 7/30/90 days, this/last month, custom — always compared
with the period of the same length just before. Days before counting began are blank, not zero.

## Honest limits
- A visitor is a browser: one person on two devices counts twice; clearing site data makes a new visitor.
- Blocked/DNT browsers and bots are not counted, so totals are a floor, not an exact figure.
- Location is the network's estimate and can be a nearby city or the internet provider's city.

## Phase 3 — Geography and Acquisition (`supabase/migrations/20261205000016_geo_sources.sql`, `public/js/admin/geo.js`)
- `geo_report` / `admin_geo(from, to)`: visitors in India / outside / unknown; per state (visitors, visits, design opened,
  personalising, checkout); top 15 cities; top 15 countries; daily visitors for the top 3 states. Counts only.
- `sources_report` / `admin_sources(from, to)`: each visit is credited to the channel of its first page (`landing` page view);
  per channel visits, design opened, personalising, checkout; top referring websites; UTM campaigns. Orders per campaign
  arrive with verified Razorpay payments (Phase 4).
- India is drawn as an equal-tile map (one tile per state/UT, placed roughly geographically) — keeps small states tappable on
  phones and avoids drawing borders, which in India must follow the official map.
- A state's or source's conversion rate is shown only from 30 visitors / visits, to avoid misleading percentages.
- "Make a tagged link" builds `utm_source/utm_medium/utm_campaign` links (paid media use `paid_social` / `cpc`, which the
  collector classifies as Paid ads). WhatsApp hides where links come from, so untagged WhatsApp visits appear as Direct.
