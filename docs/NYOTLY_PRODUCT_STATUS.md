# NYOTLY — Product Status, Analytics, Security & Performance

Inspection-only, 10 Dec 2026. "Live 200" means the public URL answered HTTP 200 on 10 Dec. Behaviour notes come from code reading and from earlier tests in this project (dated where relevant).

Statuses:
- **Completed & verified**
- **Implemented, not fully verified**
- **Partial**
- **Not implemented**
- **Disabled**
- **Blocked**

## 1. Features

| Feature | Status | Evidence / notes |
|---|---|---|
| Homepage | Completed & verified | Live 200. The hero wall of real invitations is built from the live catalogue. Structured data (2 JSON-LD blocks). |
| Header & navigation | Completed & verified | Shared partials (`public/partials/`): header, drawer menu, footer and phone bottom dock (Home, Explore, Create, Finder, Hub) |
| Explore journey | Completed & verified | Explore = `/invitations` (live 200), plus a design page per design `/invitations/<id>`. `/explore` itself is 404 by design; nothing links to it. |
| Create journey | Completed & verified | `/create` → `/create/<occasion>` → design → `/build` builder. `POST /api/create` has a rate limit of 6 per IP per hour and 300 per hour globally. |
| Occasion pages | Completed & verified | `/occasions` and `/occasions/<category>`, server-rendered with SEO. Thin categories are `noindex`. |
| Design catalogue | Completed & verified | 10 published designs, all ₹499, on 1 active product. `/api/catalogue` live 200. |
| Invitation builder | Implemented, not fully verified | Guided builder plus editor (`public/engine/builder`, `editor.js`) with private autosaved drafts and versioned publishing. Tested during development (Nov to Dec). No automated tests. |
| Invitation preview | Completed & verified | `/preview/<design>` for every design. `?open` skips the opening. |
| Opening animations | Completed & verified | Four reusable openings: `flaps`, `door`, `glitter`, `gatefold`. Reduced motion is respected; Skip and Escape work. |
| Music | Completed & verified | Guest-controlled. Starts only on a tap (no autoplay). Licence notes in `MUSIC_LICENCE.md`. |
| Countdown | Completed & verified | Section in every design |
| Event schedule | Completed & verified | Per-event cards with time, venue, dress code, directions and add-to-calendar |
| Venue & maps | Implemented, not fully verified | Google Maps embed and links (CSP allows `maps.google.com`) |
| Photo gallery | Implemented, not fully verified | Uploads through `/api/manage/media`: JPEG, PNG or WebP checked by magic bytes, private bucket, served by `/media/<id>` only when the photo is part of a published, live invitation. Off in some demos. The Royal Mirror Garden gallery frames are missing. |
| RSVP | Completed & verified | `POST /api/i/<slug>/rsvp`. The owner sees responses in the editor. 6 RSVPs exist. |
| Owner management link | Completed & verified | `/manage#t=<token>`. The token is in the URL fragment (never sent to the server or logs) and stored as a SHA-256 hash. It can be rotated (`/api/manage/rotate`). |
| Guest invitation link | Completed & verified | `/i/<slug>` (`noindex`). Unpaid drafts are private: guests get nothing until `payment_status ≠ 'unpaid'`. |
| My Hub / My Invites | Partial | Works only on the same browser: the list is kept in `localStorage`. No customer accounts, so there is no cross-device recovery. |
| Customer management | Not implemented | No customers table and no accounts. Admins can read and update invitations through RLS. |
| Checkout | **Blocked** (manual workaround live) | The "Publish & share" dialog shows ₹499 and says "Online payment is opening very soon". The customer emails `support@nyotly.com`, and the owner sends a payment request and activates the invitation manually. |
| Razorpay | **Not implemented** | Mentioned only in the legal and pricing pages. No SDK, no keys, no order or webhook code, no payments table. Payment events are server-only by design in analytics. |
| Admin dashboard (`/admin`) | Completed & verified | Login ID and password sign-in through the Worker. Roles, audit log, overview, catalogue tools, analytics (Traffic, Behaviour, Devices, Geography, Acquisition) and settings. **Two-step sign-in is currently off.** |
| Analytics | Completed & verified | See §2 |
| SEO | Completed & verified | Canonical host and paths, meta and OG tags, JSON-LD, sitemap (36 URLs), `robots.txt`, `llms.txt`, IndexNow key, guides at `/guides`. Google Search Console: domain verified and sitemap submitted by the owner (Dec 2026). |
| Legal pages | Completed & verified | Privacy, Terms, Refund, Delivery, Pricing, Contact, Help and About (all live 200) |
| Mobile responsiveness | Completed & verified (manual) | Every page was checked at phone widths during development, including the 360–430 px no-overflow checks on new work. No automated visual regression tests. |
| Inactive products (Digital Card, Video, Print) | Disabled (intentionally) | `products.status = 'inactive'`. Must not be reactivated or deleted without the owner. |

## 2. Analytics & tracking

| Item | Status |
|---|---|
| System | First-party only: `public/js/track.js` → `POST /api/e` → `src/analytics.ts` → `analytics_events`. No Google Analytics, Meta Pixel or other third-party trackers. |
| Page views | Yes: `page_view` and `page_leave` (engaged time) |
| Unique visitors | A random browser id (localStorage, 180 days) is hashed again on the server with a secret. No cookies. Approximate by nature. |
| Sessions | 30-minute inactivity window |
| Geography | Cloudflare's country, state, state code and city estimate. **Approximate; never identifies a person. No raw IP stored.** |
| Devices | Device class, browser, OS and screen size, from the User-Agent |
| Traffic source | Channel classification (Google, Instagram, Facebook, WhatsApp, YouTube, social, paid, referral, direct…), referrer host and landing page |
| UTM | Source, medium, campaign, content and term stored. The admin has a tagged-link maker. |
| Custom events | `search`, `design_preview`, `favourite`, `create_click`, `design_select`, `personalise_start`, `builder_preview`, `checkout_start`, `web_vitals` |
| Excluded | Bots (User-Agent filter). Visitors with Do Not Track or Global Privacy Control. `/admin`, `/i/…`, `/preview/…` and `/lab/…`. Admin browsers are marked internal. |
| Checkout funnel | Up to `checkout_start` only. No payment or conversion events exist, because payments are not implemented. |
| Conversion tracking | **Missing.** No `payment_success` or `published` event. Ads platforms are not connected. |
| Retention | Raw events for 90 days, then daily totals (`analytics_daily`) through a nightly cron. `analytics_daily` is empty so far, as the data started 4 Dec 2026. |
| Volume | 132 events (4–10 Dec 2026), 81 of them internal. Very early data; treat any numbers with caution. |
| Admin reports | `admin_analytics`, `admin_geo`, `admin_sources` and `admin_live` (admin-only SQL functions) |

## 3. Security

**Verified good practice**
- RLS is enabled on all 22 tables. Customer data tables have no anon policies.
- The Worker is the only writer, using a server secret that never reaches the browser.
- Owner tokens are hashed, sent in the URL fragment and rotatable.
- Uploads are checked by magic bytes, limited by MIME type and size, and stored in a private bucket.
- Rate limits cover create, RSVP, analytics and admin sign-in. Admin sign-in allows 5 attempts per 15 minutes per network and per login ID, and fails closed.
- Admin sign-in checks the request origin, and every attempt is audit-logged with approximate location and no IP.
- `SECURITY DEFINER` functions pin `search_path`.
- Strict CSP, HSTS and `X-Frame-Options: DENY`.
- The error handler logs no tokens, bodies or personal data.
- `npm audit --omit=dev`: **0 vulnerabilities** in production dependencies.

**Verified risks**
1. **The admin is password-only.** `admin_config.require_two_step = false` lets an `aal1` session count as admin in `is_admin()`. This was the owner's decision and is reversible.
2. **The Supabase personal access token is exposed in chat history** of this cloud session. Anyone with this transcript has full Supabase account management. Rotate it.
3. **Dev dependency:** `wrangler` 4.159.0 pulls `ws` through `miniflare`, which has a high-severity memory-exhaustion DoS advisory. It affects local dev tooling only, not the deployed Worker. Fixed in `wrangler@4.173.1`.
4. **No custom SMTP.** Supabase's built-in mailer is limited to 2 emails per hour. Admin email links, the backup sign-in method, may fail or be slow.
5. **Supabase migration history mismatch** (3 of 18 recorded): a risk of accidental re-runs with the CLI.

**Potential risks (not proven)**
- The legacy `anon` and `service_role` API keys still exist next to the new keys. Whether legacy JWT keys are still accepted is UNKNOWN. If they are not needed, disabling them reduces exposure.
- No CAPTCHA on public write endpoints. Rate limits are the only abuse control.
- CSP `style-src 'unsafe-inline'`: low risk, needed for inline styles.
- Admin session tokens are returned to the browser and kept in page memory or storage, with a 12-hour page-enforced limit. This is standard for Supabase, but any XSS would expose them. The CSP mitigates this.

**Not applicable yet**
- Payment verification and webhook security: there is no payment code.
  - Building it requires: a server-side Razorpay order; signature (HMAC) verification in the Worker; a webhook secret; idempotent order records.
  - The browser must never mark anything paid.

**Unverified**
- Cloudflare WAF, bot and DDoS settings.
- GitHub branch protection.
- Who else has access to the Cloudflare, Supabase and GitHub accounts.

## 4. Performance

| Area | Finding |
|---|---|
| Images | Pre-optimised WebP with `-400`/`-800` variants and `srcset`. Mobile never loads masters. |
| Caching | Edge HITs for static files. **Browser caching of `/img/…` and `/library/…` is `max-age=0, must-revalidate`**, so repeat visits revalidate every image. Versioned paths (`-v1`) could safely be cached for a year in `_headers`. Template assets and music already are. |
| Bundles | three.js and GSAP effects are code-split by esbuild and loaded only on pages that need them |
| Database | 14 MB, 51 indexes; tiny data volumes. No performance issues observed. |
| Core Web Vitals | Collected first-party (`web_vitals` events). Too little data yet. No Lighthouse or CrUX baseline recorded in the repo. |
| Error monitoring | Cloudflare Workers observability (logs) enabled in config. **No error alerting**, no front-end error tracking. |
