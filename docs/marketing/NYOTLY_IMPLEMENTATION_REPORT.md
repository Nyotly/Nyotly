# NYOTLY — Implementation Report (feature marketing & invitation management page)

19 Dec 2026. Branch `claude/feature-marketing`. **Nothing is merged or deployed.** `main` deploys automatically, so the branch goes live only after the owner says yes.

## 1. Verified product features (ready to advertise)

Creation, personalisation, free preview, publishing, editing after publishing, version history, My Invitations sign-in (mobile number + Order ID, no OTP/password), payment receipt, helpers with roles, guest list (add, groups, VIP, notes, functions), personal guest links, per-guest open status, RSVP (yes/no/maybe, headcount, per-function, meals, optional questions, custom questions, deadline, history), multiple functions, engagement counts (requests vs visits vs estimated unique visitors), insights, message templates and audiences, QR entry passes, per-function check-in and arrivals, coordinator access, catering report, wishes, guest photos, memories page, archive.

Advertised **with stated limits**: CSV import/export (not .xlsx), family party size (no named plus-ones), WhatsApp click-to-chat (owner sends; no delivery status), message history (not delivery), QR camera scanning (mainly Chrome on Android; code or name search elsewhere), tables (no seating chart), My Hub favourites (this device only).

Full evidence: `NYOTLY_COMPLETE_FEATURE_INVENTORY.md`, `NYOTLY_FEATURE_MARKETING_MATRIX.md`.

## 2. Not ready to advertise

- Scheduled reminders (they are saved but never sent)
- Any automatic WhatsApp, SMS or email to guests; notification of edits
- Email receipts; host alerts for each RSVP
- GST tax invoices; .xlsx; drag-and-drop seating chart
- Any customer numbers, ratings, reviews or “best” claims

## 3. Pages created or updated (branch only)

| Page / file | Change |
|---|---|
| `https://nyotly.com/manage-digital-invitations` (`public/manage-digital-invitations.html`, `public/manage-invitations.css`) | **New** landing page, 14 sections |
| `public/img/manage/*.webp` | 3 real screenshots of public NYOTLY pages (demo RSVP form, demo function card, My Invitations sign-in) |
| `https://nyotly.com/` (`public/index.html`, `public/site.css`) | New section “One Invitation. A Complete Celebration Experience.” after “Four Simple Steps”; step 04 text and link; dashboard mock label “Reminders” → “WhatsApp messages”; FAQ 05 and 06 now mention My Invitations (visible text and FAQ structured data) |
| Footer partial | “Features” link |
| Menu (drawer) partial | “Features” link in the small links row |
| `src/catalogue.ts` | Sitemap includes the new page |
| `src/seo.ts` | `llms.txt`: correct price range from the live catalogue, My Invitations, invitation-management summary, new page in Pages |

Nothing else was changed: no designs, home wheel, payment code, prices, database, customer data or secrets.

## 4. SEO titles and descriptions

| URL | Title | Description |
|---|---|---|
| `/manage-digital-invitations` | Digital Invitation Management \| Guest List, RSVP & Event Management \| NYOTLY | Create beautiful digital invitations, share personalised guest links, manage RSVPs and organise your celebration with NYOTLY’s invitation management experience. |
| `/` | unchanged | unchanged |

## 5. Keyword mapping

See `NYOTLY_SEO_KEYWORD_STRATEGY.md`. The new page owns “digital invitation management” and product-angle RSVP / guest management queries; Journal articles own the how-to queries. **Search volumes are unverified** (no keyword tool or Search Console data was available).

## 6. Structured data

- New page: `WebPage` (linked to the existing `#org` and `#website` entities), `BreadcrumbList`, `FAQPage` with 11 questions that match the visible FAQ word for word (checked by script).
- Homepage: existing `FAQPage` answers 05 and 06 updated to match the new visible text.
- Not added: `Product`, `SoftwareApplication`, `Review`/`AggregateRating` (no accurate basis or no reviews). No rich results are promised.

## 7. Internal linking

- Into the new page: homepage section CTA, homepage step 04, footer, menu, `llms.txt`.
- Out of the new page: `/invitations`, `/create`, `/my-invitations`, `/pricing`, `/occasions/wedding`, the demo invitation, and four Journal articles (RSVP management, personal links, guest list, multiple functions).
- Recommended next: each of those four Journal articles links back to the matching section of the page (CMS edit, see content roadmap).

## 8. Checks run

| Check | Result |
|---|---|
| Every in-page anchor has a target | Pass (11 anchors) |
| HTML tags balanced | Pass |
| FAQ structured data = visible FAQ | Pass (questions and answers identical) |
| Internal links point to existing routes | Pass (Journal slugs checked against live `llms.txt`) |
| TypeScript in changed files | No new errors (full project check needs `npm ci`, not run here; CI runs it on deploy) |
| CSP | Page uses only same-origin CSS/images and Google Fonts; JSON-LD is not executed script; inline `style` custom properties are allowed by the existing policy |
| `robots.txt` / `_headers` | New page is not caught by the `/manage` noindex rule (exact path only) |

## 9. Mobile QA

**Not done visually by me.** This environment has no local browser, the cloud browser’s minimum width is 500 px, and it cannot open claude.ai previews. The CSS is written mobile-first (single column below 600 px, two columns from 600 px, side-by-side rows from 960 px), every grid track uses `minmax(0,1fr)`, long text wraps, and the two tables scroll sideways inside their own box rather than widening the page. The owner’s phone check on the private preview is the QA step before going live: 360, 390 and 430 px widths, plus a desktop browser.

## 10. Search indexing considerations

- After going live: request indexing for `/manage-digital-invitations` in Search Console; the sitemap already lists it.
- The page is indexable; private pages stay `noindex`.
- Watch for overlap between the page and `/blog/wedding-rsvp-management-guide` (see keyword strategy).
- Open Graph uses the site logo; a dedicated 1200×630 share image would improve WhatsApp previews.

## 11. Remaining work

1. **Owner’s live check of My Invitations** with a real order (sign in, add a test guest, open their personal link, remove the guest). The platform migration’s production status could not be verified from here.
2. Owner’s phone review of the preview, then “make it live”.
3. Decide on a desktop header link (today: Invitations · Occasions · Pricing | How It Works · Journal · My Hub). Option: replace “How It Works” with “Features”.
4. Small wording fixes elsewhere, not made here: `/help` (“After purchase you get a private editing link”) and the My Invitations sign-in line that lists “reminders”.
5. Dedicated share image for the new page.
6. Journal refreshes and new articles (content roadmap).
7. Build the missing features only if wanted: reminders that send, host RSVP alerts, email receipts (each needs a paid provider).

## 12. Rollback

Revert the merge commit on `main`. The change is additive: one new page, one new homepage section, two links, two small text edits and `llms.txt`/sitemap lines.
