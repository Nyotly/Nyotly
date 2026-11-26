# Customer flow: create → edit → publish

1. **Choose a design** — `/invitations/<template>` shows *Create my invitation* (published designs of an active product only).
2. **Create** — the customer enters two names and (optionally) the main date. `POST /api/create`:
   - checks the design is purchasable (`template_is_purchasable`), strips markup, validates against the template schema;
   - rate-limited: 6 per hour per device (hashed IP) and 300 per hour overall;
   - creates the invitation with `payment_status = 'unpaid'`, publishes version 1 from the design's demo content
     with the customer's names/date, and returns the private owner link (`/manage#t=…`, shown once; only its hash is stored).
3. **Edit** — the owner editor works fully on a draft (photos, events, timer styles, sections on/off, Preview, Save).
   The invitation is remembered on that device (My Hub, `localStorage`), never sent anywhere else.
4. **Draft privacy** — while unpaid, the guest page, public API, RSVP and public media all refuse access
   (guests see “This invitation is almost ready”).
5. **Publish** — the editor’s *Publish & share* explains the price (₹499). Until online payment is live, the customer
   emails their invitation link (never the private link); after payment, an admin presses **Mark as paid** in
   `/admin → Invitations`, and the guest link goes live immediately. With Razorpay, the payment webhook will set
   `payment_status = 'paid'` instead.

`payment_status`: `unpaid` (private draft) · `paid` · `complimentary` (demos, gifts).
Manual fulfilment script (`scripts/create-invitation.mjs`) creates `paid` (or `complimentary` with `--demo`) invitations.

## What owners can customise (every design)
Sections can be switched on/off; lists can be added to, removed from and reordered.

| Section | Options |
|---|---|
| Main details | names, opening line, message, date, time, city, add-to-calendar |
| Invitation card | blessing, hosts, request line, message |
| Countdown | heading, **timer style**: classic, flip cards, progress rings, minimal |
| Events (functions) | add/remove any function; per function: date, start/end time, venue, maps link, description, photo, **card design** (classic, full photo, arched frame, minimal), **colour** (automatic by name: Mehendi green, Haldi yellow, Sangeet violet, Wedding red, Reception gold…), dress code; section layout (a card per function or compact timeline) and per-function countdown style |
| About the couple | two photos, two short bios, story |
| Good to know | any number of details with icons: dress code, parking, stay, travel, weather, food, children, photos/unplugged, timing, accessibility, gifts, contact, other |
| Venue | name, address, maps link, photo, note (multiple venues with tabs in some designs) |
| Gallery, Family, RSVP, Closing, Music | as before |
| Contacts | people guests can call or WhatsApp with one tap |
| Questions & answers | any number of Q&As |
| Your own sections | any title, text, photo and a button link (https only) |

## Guided builder (`/build#t=…`) — added 26 Nov 2026
- **Buy ₹price** (design cards, design page, Finder, names box) → names (one name for birthday/housewarming designs) → `POST /api/create`
  → the invitation starts **clean** (the design's wording and settings only — never demo names, dates, venues or events) → `/build`.
- One step at a time, from `public/engine/builder/steps.js` (wedding, birthday, housewarming, puja, baby). A step only shows the
  fields the chosen design has; empty steps are skipped. Add an occasion by adding an entry there.
- Persistent **Back · Preview · Next** bar (safe-area aware). Next validates only the current step. The last step is **Final Review**
  (missing details per step, full preview) → **Save invitation** (unpaid) / **Publish changes** (paid).
- **Auto-saved private draft** (`invitations.draft`, migration 000010): debounced 1.2 s, `PUT /api/manage/draft {content, baseRev}`.
  `draft_rev` makes saves ordered — an older request can never overwrite newer work (409). "Saved" is shown only after the server
  confirms; a local copy is kept until then and offered back on the next visit. Guests keep seeing the published version until
  the owner saves/publishes, which creates a new version and clears the draft (`clear_invitation_draft`).
- Live preview: the real design beside the form on desktop (updates as you type); **Preview** opens it full screen on phones and
  returns to the same step. Empty names show their field label in brackets — nothing is invented.
- The full editor (`/manage`) loads the same draft, so both screens always show the same work.
