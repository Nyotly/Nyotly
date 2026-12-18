# NYOTLY — Invitation Management Platform

Status: built and tested on a local copy of the database (18 Dec 2026). **Not live yet**: the database migration must be applied to production first (see Deployment).

## How customers get in
- `/my-invitations`: mobile number used at checkout + Order ID (`NY-XXXX-XXXX-XXXX`, 60 random bits, Crockford alphabet). No OTP, no password, no account.
- The server matches both against one paid order and then sets an HttpOnly, Secure, SameSite=Strict cookie (`__Host-nyc`) for 24 hours. Sign out and "sign out on all devices" revoke sessions.
- An owner sees every paid order placed with the same mobile number.
- Mobile numbers are stored only as an HMAC (keyed with `CUSTOMER_SECRET`, falling back to `RATE_SALT`) plus the last 4 digits.
- Limits:
  - 10 attempts per 15 minutes per network;
  - 8 per hour per mobile number;
  - 8 per hour per Order ID;
  - 3,000 per hour across everyone.
  
  These limits **fail closed**. Failures get a generic error and a progressive delay. Lockouts are written to `admin_audit_log` without any personal data.
- Helpers (family members, planners) join through a signed link (`/my-invitations#join=…`) and get one of these roles: Administrator, Guest manager, Event coordinator or Viewer. Payments and helpers remain owner-only. Removing a helper ends their sessions immediately.

## What is built
| Area | Where |
|---|---|
| Order ID and mobile capture at checkout (Razorpay prefill; falls back to the payment's contact) | `src/payments.ts`, editor Publish dialog |
| Receipt shown after payment with the Order ID; dashboard receipt with print-to-PDF, WhatsApp-to-self and copy | `public/engine/editor.js`, `public/my/app.js` |
| Dashboard: Overview, Guests, RSVP, Messages, Analytics, Event day, Memories, Editor, Settings | `public/my-invitations.html`, `public/my/*` |
| Server for the dashboard (every request re-checks session, role and permission) | `src/platform.ts`, `src/workspace.ts` |
| Editing from the dashboard (`/manage#inv=<slug>`, uses the session cookie; existing draft, publish and version flow) | `src/worker.ts` `ownerFromRequest`, `editor.js` |
| Version history, with "restore to draft" (guests see it only after publish) | `workspace.ts` `versions` |
| Personal guest links `/i/<slug>/<22-char token>`: HMAC-signed key, can be revoked or regenerated, `no-store`, `no-referrer` | `guestside.ts` |
| RSVP v2 (see below) | `guestside.ts` `submitRsvp`, `public/engine/rsvp.js` |
| QR entry pass (neutral URL `/p/<code>`, which reveals nothing) and QR or code check-in with duplicate protection | `src/client/qr.js`, `public/pass.html`, `workspace.ts` `eventday` |
| Analytics (see below) | `guestside.ts` `beacon`, `guest-extras.js`, `workspace.ts` `analytics` |
| Communication centre: WhatsApp click-to-chat, copy, history | `app.js` `messages` |
| Deterministic insights; each one names the data it uses, and estimates are labelled | `workspace.ts` `insights` |
| Memories: wishes, guest photos (personal links only), moderation, thank-you message, video link, archive | `guestside.ts`, `app.js` `memories` |
| Admin: Revenue, Customers, platform totals, "link a mobile number to an order" (support recovery, audited) | `public/js/admin/business.js`, `/api/admin/order-mobile` |

RSVP v2 covers:
- yes, no and maybe;
- party size within the guest's allowance;
- per-function answers, limited to the functions the guest is invited to;
- meal counts per option;
- up to 8 custom questions;
- change history (trigger `rsvp_keep_history`).

Analytics:
- **Requests and visits are separate.** Bots and link previews (WhatsApp and similar) are recorded as previews.
- **Visits** count once per browser per 30 minutes. The browser id is hashed again on the server.
- **Also tracked:** repeat visits, sections seen and interactions.

## Not built yet, or limited
- **WhatsApp:** messages are click-to-chat only. Nothing is sent automatically, and the dashboard never shows "delivered". Automated delivery would need the WhatsApp Business API, which is a paid service.
- **Email receipts and host RSVP notifications:** no email provider is configured. The Supabase mailer is limited to 2 emails per hour, so it is not used.
- **Scheduled reminders:** they can be saved, but they do not send.
- **Excel:** import and export use CSV, which Excel opens and saves. There is no native `.xlsx` support.
- **Seating:** guests can be assigned to tables and there is a table plan; there is no drag-and-drop seating chart.
- **QR scanning:** needs a browser with `BarcodeDetector` (Chrome on Android). Other browsers use code entry or guest search.
- **Invitations activated by staff without online payment:** they have no order, so they cannot be opened with mobile number + Order ID until support links them.
- **Lockout trade-off:** someone who knows an Order ID can lock it for an hour by hammering it (8 attempts per hour per Order ID). This is accepted in exchange for brute-force protection.
- **Admin "link mobile" endpoint:** the refusal path was tested locally. The success path needs production Supabase Auth, so it has not been run.
- **Paying with a mobile number:** the payment path could not be run locally (no Razorpay keys). It needs one real ₹9 test payment after deploy.

## Database
`supabase/migrations/20261218000020_invitation_platform.sql`. The migration is **additive only**: it adds columns, tables, functions and a trigger.

New columns on existing tables:
- **orders:** `ref` (backfilled for existing orders), `mobile_hash`, `mobile_last4`, `mobile_source`;
- **invitations:** `settings`;
- **rsvps:** `guest_id`, `response`, `meals`, `answers`, `function_responses`, `revision`, `updated_at`.

New tables:
- `collaborators`, `customer_sessions`, `guests`, `rsvp_history`, `invitation_events`, `messages`, `reminders`, `checkins`, `wishes`, `memory_photos`, `invitation_audit`.

All new tables have RLS enabled and are revoked from anon and authenticated. Only the Worker can read or write them.

Rollback: the code reads only the new columns and tables, so reverting the code is enough. The new objects can stay in place, or be dropped with a forward migration.

## Deployment
1. Apply the migration to production in the Supabase SQL editor or through the Management API. **It must go before the code**: the new checkout and RSVP code write the new columns.
2. Optional: add a Worker secret named `CUSTOMER_SECRET` (a long random string). Without it, `RATE_SALT` is used. Do not change it later, or every guest link and every stored mobile hash stops matching.
3. Merge to `main`. The GitHub Action builds and deploys.
4. Check live:
   - sign-in;
   - one ₹9 payment, confirming the Order ID appears;
   - a personal link and an RSVP.

## Tests run (local copy of the database, test data only)
- **Sign-in:**
  - wrong mobile number gives a generic 401;
  - bad format gives 422;
  - a request without Origin gives 403;
  - correct details work with any formatting;
  - the cookie flags are correct;
  - the lockout comes after 8 failures and is logged.
- **Guests:**
  - single and batch add, with duplicates and empty names skipped;
  - links are unique;
  - a bad or revoked token falls back to the general page.
- **RSVP:**
  - over the allowance is rejected;
  - a missing required answer is rejected;
  - meal choices above the party size are rejected;
  - a reply can be changed, with its history kept;
  - the guest name cannot be overridden;
  - the general link still works.
- **Analytics:** a WhatsApp preview is not counted as a visit, and a visit is counted once per browser per 30 minutes.
- **Check-in:**
  - a valid code works, with `O`/`0` and lowercase normalised;
  - a duplicate gets a 409 showing the earlier time;
  - a guest is refused for a function they are not invited to;
  - an unknown pass is refused.
- **Roles:**
  - a coordinator is refused for guest edits, receipts, settings and the editor;
  - phone numbers are hidden from them;
  - removing a helper ends their session.
- **Owner editing:**
  - the editor works through the session;
  - private-link rotation through a session is blocked;
  - another invitation's slug is refused.
- **Version restore** to draft.
- **Browser (390 px):**
  - every dashboard tab, the receipt and the add-guest form showed no horizontal overflow and no script errors;
  - the guest page showed the greeting, saved reply, QR pass and editable form.
