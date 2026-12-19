# NYOTLY — Complete Feature Inventory

Prepared 19 Dec 2026 from the code on `main` (commit `6c56d03`) and the live site. Nothing here is taken from earlier plans or chats.

## How this was checked

| Source | What it shows |
|---|---|
| **Code** | `src/worker.ts`, `src/platform.ts`, `src/workspace.ts`, `src/guestside.ts`, `public/my/app.js`, `public/engine/*`, `supabase/migrations/*` |
| **Live site (cloud browser, 19 Dec 22:00 UTC)** | `/my-invitations` sign-in page loads; demo invitation `/i/amit-weds-janaki` loads with functions, countdowns, venue, RSVP form (opened, not submitted) |
| **Developer test notes** | `docs/INVITATION_PLATFORM.md` lists tests run on a **local copy** of the database (sign-in, guests, RSVP, analytics, check-in, roles, editing) |
| **Not available to this audit** | The production database (Supabase is not connected), Cloudflare settings, Razorpay dashboard, real customer data |

**One open question that affects everything in the management platform:** `docs/INVITATION_PLATFORM.md` says its database migration (`20261218000020_invitation_platform.sql`) must be applied to production before the code. The code was merged on 18 Dec and later work builds on it (receipts with Order IDs, the admin Orders screen, auto-removal), which suggests it was applied, but this audit could not see the production database. **One live check by the owner closes this** (see §4).

## Status labels

1. **Fully implemented and tested**: in the live code, with tests recorded by the developer and/or checked live here.
2. **Implemented but requires improvement**: works, with a limitation customers would notice.
3. **Partially implemented**: some parts exist; the feature as a customer would understand it does not.
4. **Planned but not implemented**: discussed or stored, but does not work for customers.
5. **Not available**: no code.

## 1. Creating and publishing

| Feature | Status | What it does | How customers use it | Limitations | Where | Ready to advertise? |
|---|---|---|---|---|---|---|
| Invitation creation | 1 | Choose a design, enter names and date, book it, then fill in details | `/create` → occasion → design → `/build` | Design is fixed after purchase | `/create`, `/build` | Yes |
| Personalisation | 1 | Text, functions (up to 16 in the editor; RSVP and check-in use the first 12), dates, times, venues with maps, photos, family, contacts, dress code, FAQs, music choice | Guided builder and editor | Sections depend on the design | `/build`, `/manage` | Yes |
| Live preview | 1 | Every design can be opened in full before buying; the builder previews your own details | Design page → Preview | — | `/preview/<design>`, builder | Yes |
| Publishing | 1 | Pay once, invitation goes live at `/i/<slug>`; unpaid drafts stay private | Publish dialog → Razorpay | Payment flow itself was not tested in this audit (out of scope: no payment changes) | Editor | Yes (wording already on Pricing) |
| Edit after publishing | 1 | Changes save as a private draft; guests see them only after "Save changes" (publish) | Editor, or My Invitations → Editor | Guests are **not notified** of changes; they see the new version when they open the link | `/manage#inv=<slug>` | Yes, with that wording |
| Version history | 1 | Every published version is kept; any earlier one can be copied back into the draft | My Invitations → Editor → Version history | Restoring does not publish by itself | Dashboard | Yes |
| Private editing link | 1 | `/manage#t=…` link; owner can replace it if it leaks | Settings → Replace private link | — | Dashboard | Yes |

## 2. Customer account area

| Feature | Status | What it does | How customers use it | Limitations | Where | Ready? |
|---|---|---|---|---|---|---|
| My Invitations sign-in | 1 (pending live check) | Mobile number used at checkout + Order ID (`NY-XXXX-XXXX-XXXX`). No OTP, no password, no account | `/my-invitations` | Session lasts 24 h per device. Invitations activated by staff without online payment need support to link them | `/my-invitations` (page verified live) | Yes |
| All invitations under one number | 1 | Every paid order placed with the same mobile number appears in one list | Sign in once | — | Dashboard list | Yes |
| Payment receipt | 1 | Receipt with Order ID, design, amount, date; print / save as PDF; copy; WhatsApp to self | Settings → View receipt | **Payment receipt, not a GST tax invoice** (the receipt says so). No email receipt (no email provider) | Dashboard | Yes, as "payment receipt" |
| Helpers / collaborators | 1 | Owner adds family or a planner with a role: Administrator, Guest manager, Event coordinator, Viewer. Each gets their own link | Settings → Family & helpers | Payments and helpers stay owner-only. Up to 15 helpers | Dashboard | Yes |
| Activity log | 1 | Who changed what (guest links, settings, helpers, restores) | Settings → Activity | — | Dashboard | Yes (minor) |
| Sign out everywhere | 1 | Ends every session for that number | Settings | — | Dashboard | Not a selling point |
| My Hub | 2 | Favourite designs and recently viewed designs | `/hub` | **Saved in this browser only** (no cross-device) | `/hub` | With limitation |
| My Invites (old list) | 2 | Invitations created on this device | `/my-invites` | Device-only; superseded by My Invitations | `/my-invites` | No |
| Help and support | 1 | Help centre, contact page, WhatsApp and email support | `/help`, `/contact` | Human support, no live chat | Site | Yes |

## 3. Guests and RSVP

| Feature | Status | What it does | How customers use it | Limitations | Where | Ready? |
|---|---|---|---|---|---|---|
| Add guests | 1 | Name, family, mobile, email, "people on this invitation" (1–20), group, functions invited to, table, personal greeting, private notes, VIP | Guests → + Add guest | Up to 3,000 guests per invitation | Dashboard | Yes |
| Import guest list | 1 | Paste from Excel/Google Sheets or upload CSV; columns recognised by name; duplicates skipped; template download | Guests → Import list | **CSV, not .xlsx** (Excel opens and saves CSV) | Dashboard | Yes ("from Excel or Google Sheets") |
| Export | 1 | Guest list and RSVPs as CSV | Guests / RSVP → Export | CSV | Dashboard | Yes |
| Family groups / plus-ones | 1 | One invitation per household with a party-size allowance; guests cannot reply for more than allowed | Guest form | No named plus-one fields: plus-ones are a count | Dashboard | Yes, as "party size per family" |
| Categories | 1 | Free-text group (e.g. Bride's side, Office), VIP flag; filters by reply, opened/not opened, VIP, link off | Guests tab | — | Dashboard | Yes |
| Personalised guest links | 1 | Each guest gets `/i/<slug>/<22-char key>`: greets them by name, shows only the functions they're invited to, remembers and lets them change their reply | Guests → Copy link / WhatsApp | Link can be switched off or replaced; general link still works for everyone else | Guest page | Yes |
| Invitation status per guest | 1 | Not opened / opened (with visit count) / replied / checked in | Guests list | "Opened" means the personal link was opened in a browser (link previews excluded) | Dashboard | Yes |
| RSVP: yes / no / maybe | 1 | Three answers; "Not sure yet" can be switched off | Guest page RSVP | — | Guest page (seen live on demo) | Yes |
| Guest count | 1 | Party size, capped at the guest's allowance (personal link) or a host-set maximum (general link) | RSVP form | — | Guest page | Yes |
| Function-wise RSVP | 1 | Separate answer and headcount per function, limited to functions the guest is invited to | Settings → RSVP options → "Ask about each function separately" | Off by default; needs two or more functions in the invitation. On a personal link, only the functions that guest is invited to are offered | Guest page, RSVP tab "By function" | Yes |
| Meal preferences | 1 | Counts per option: Vegetarian, Non-vegetarian, Vegan, Jain, Other | Settings → "Ask meal preference" | Fixed list of 5 options | RSVP form, RSVP tab | Yes |
| Dietary / accessibility / stay / transport | 1 | Optional free-text diet and accessibility; yes/no for help with stay or transport | Builder RSVP settings | Off unless the host turns them on | RSVP form | Yes |
| Custom questions | 1 | Up to 8: short answer, yes/no, or choose-one; can be required | Settings → Your own questions | — | RSVP form | Yes |
| Change history | 1 | Guests can change their reply; earlier replies are kept | RSVP tab → History | — | Dashboard | Yes |
| RSVP deadline | 1 | "Kindly respond by …" shown on the invitation; replies close after the date (checked on the server too); dashboard warns in the last 7 days | Builder | — | Guest page (seen live) | Yes |
| RSVP summary | 1 | Yes / maybe / no counts, people attending, accompanying guests, by-function table, meal totals | RSVP tab | — | Dashboard | Yes |
| Host email/SMS alert on each RSVP | 4 | A setting exists (`rsvp.notify`) | — | **No email or SMS provider is connected; nothing is sent** | — | **No** |

## 4. Communication

| Feature | Status | What it does | Limitations | Ready? |
|---|---|---|---|---|
| WhatsApp sharing (owner → guest) | 2 | Opens WhatsApp with the guest's personal link and a ready message; owner presses send | **Click-to-chat only. Nothing is sent automatically; NYOTLY never sees delivery or read status** | Yes, worded as "WhatsApp opens with the message ready" |
| Message templates | 1 | Invitation, gentle reminder, RSVP deadline, venue & directions, thank you | Owner sends each one | Yes |
| Audience filters | 1 | No reply yet, opened but no reply, not opened, attending, maybe, everyone | — | Yes |
| Copy link / copy message | 1 | For guests without a mobile number | — | Yes |
| Message history | 1 | Records that WhatsApp was opened or a message copied, by whom and when | Not delivery | Yes, with wording |
| Guest share button | 1 | Guests can share the invitation (system share / WhatsApp) | — | Yes |
| Scheduled reminders | 4 | Reminders can be saved with a date and audience | **They do not send.** No messaging provider | **No** |
| Automated WhatsApp / SMS / email to guests | 5 | — | Would need WhatsApp Business API or an email provider (paid) | **No** |

## 5. Analytics

| Feature | Status | What it does | Limitations | Ready? |
|---|---|---|---|---|
| Link requests vs visits | 1 | Every page load is a *request*; WhatsApp and other link previews and bots are recorded as previews and not counted | User-Agent based bot filter | Yes |
| Visits | 1 | Counted once per browser per 30 minutes | — | Yes |
| Unique visitors | 1 | Estimated from a browser id hashed on the server (or the personal link) | **An estimate**: one person on two phones counts twice | Yes, as "estimated" |
| Repeat visits | 1 | Visits minus unique visitors | Estimate | Yes |
| Guest-level opens | 1 | Personal links show first open, last visit and visit count per guest | General-link visitors are counted, never identified | Yes |
| What guests did / sections seen | 1 | Opened RSVP, sent RSVP, map, calendar, photos, music, share; which sections were seen | — | Yes |
| Visits per day chart | 1 | 7 / 30 / 90 days, India time | — | Yes |
| Insights | 1 | Plain sentences from real data: reply rate, opened-no-reply, not opened, deadline near, meal choices missing, possible duplicates; estimates are labelled | Rules, not AI predictions | Yes |

## 6. Event day and after

| Feature | Status | What it does | Limitations | Ready? |
|---|---|---|---|---|
| QR entry pass | 1 | Attending guests (personal link) get a QR pass; owner can print all passes | Personal links only; owner can switch passes off | Yes |
| QR / code check-in | 2 | Scan the pass or type its 8-character code, or search by name; duplicate check-ins are refused with the earlier time | **Camera scanning needs a browser with BarcodeDetector (mainly Chrome on Android)**; others use the code or name search | Yes, with that limitation |
| Function-wise attendance | 1 | Check-in per function; refuses a guest not invited to that function | — | Yes |
| Arrival tracking | 1 | People arrived vs expected (from "yes" replies) per function; undo | — | Yes |
| Coordinator access | 1 | "Event coordinator" helper can check guests in but cannot edit guests, see phone numbers, receipts or settings | — | Yes |
| Seating / tables | 2 | Table names, a table per guest, a table plan grouped by table with confirmed counts; table shown at check-in | **No visual or drag-and-drop seating chart** | With limitation ("assign tables") |
| Catering report | 1 | Per function: confirmed people, meals per option, meals not chosen, checked in so far; CSV | Counts replies through personal links | Yes |
| Wishes | 1 | Guests send wishes; hidden until the host approves | Rate-limited | Yes |
| Guest photo sharing | 1 | Guests with a personal link can upload photos while the host allows it; host approves | Personal links only | Yes |
| Memories page | 1 | Approved wishes and photos, thank-you message, announcement, celebration video link (YouTube, Vimeo, Google Drive/Photos) | Off until the host turns it on | Yes |
| Archive | 1 | Closes RSVP; invitation stays online as a keepsake | — | Yes |
| How long it stays online | 1 | At least 6 months after the event, then removed by a nightly job; owner warned 30 days before; receipt kept | — | Yes (already in Terms) |

## 7. Not available today (do not advertise)

- Automatic WhatsApp, SMS or email messages to guests (invitations, reminders, updates)
- Automatic notification to guests when the invitation is edited
- Email receipts, email or SMS alert to the host for each RSVP
- Scheduled reminders that actually send
- Native Excel (.xlsx) import/export
- Visual or drag-and-drop seating chart
- QR camera scanning on iPhone Safari (code entry and name search work instead)
- GST tax invoices
- Cross-device favourites in My Hub
- Customer accounts with passwords or OTP (by design)

## 8. What this audit could not verify

- That the 18 Dec database migration is applied in production (see top). **Owner's 2-minute check:** sign in at `/my-invitations` with a real paid order's mobile number and Order ID, add one test guest, open their personal link in another browser, then remove the guest.
- Razorpay webhook configuration and a real end-to-end payment (outside this brief; no payment changes made).
- Behaviour on iPhone Safari at 360–430 px (no local browser in this environment; see Implementation report).
