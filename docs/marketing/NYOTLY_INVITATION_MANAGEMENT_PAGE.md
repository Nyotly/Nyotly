# NYOTLY — Invitation Management Page

Page: `https://nyotly.com/manage-digital-invitations` (file `public/manage-digital-invitations.html`, styles `public/manage-invitations.css`). Built on branch `claude/feature-marketing`; **not live**.

## Metadata

| Item | Value |
|---|---|
| Title | Digital Invitation Management \| Guest List, RSVP & Event Management \| NYOTLY |
| Meta description | Create beautiful digital invitations, share personalised guest links, manage RSVPs and organise your celebration with NYOTLY’s invitation management experience. |
| H1 | Manage your digital invitations and guests with NYOTLY |
| Display headline | More than an invitation. *Your celebration, organised.* |
| Canonical | `https://nyotly.com/manage-digital-invitations` |
| Indexing | Indexable; added to `sitemap.xml` and `llms.txt` |
| Structured data | `WebPage`, `BreadcrumbList`, `FAQPage` (11 questions, identical to the visible FAQ) |
| Open Graph | Title “More Than an Invitation. Your Celebration, Organised. · NYOTLY”; site logo image (a dedicated share image is in remaining work) |

## Sections (in order)

| # | Section | Anchor | What it shows | Visual |
|---|---|---|---|---|
| 1 | Hero | — | H1, display headline, answer-first intro, CTAs “Explore digital invitations” and “See how it works” | Overview tab illustration: guests invited, replied yes, opened-no-reply, not opened, two insights (sample data) |
| 2–3 | Journey: create, personalise, share, manage | `#journey` | Four steps with links; jump links to every section | — |
| 4 | Personal guest links | `#guest-links` | How links work + table “General link or personal links?” | Chat bubble with the real invite template + guest card (sample names) |
| 5 | Guest list | `#guest-list` | Add, paste from Excel/Sheets, groups, functions, filters, CSV export | Guests tab illustration (sample guests) |
| 6 | RSVPs | `#rsvp` | Yes/no/maybe, headcount, per-function, meals, optional questions, custom questions, deadline, history | **Real screenshot** of the demo invitation’s RSVP form + totals illustration |
| 7 | Multiple functions | `#functions` | Functions with their own details; by-function RSVP table (sample numbers) | **Real screenshot** of a function card on the demo |
| 8 | Engagement | `#engagement` | Definitions of link requests, visits, unique visitors (estimate), personal links opened | Analytics tab illustration (sample numbers) |
| 9 | Edit and update | `#editing` | Draft → Save changes → guests see it next time; no notification; version history | Version history illustration |
| 10 | Guest communication | `#messages` | Audiences, templates, WhatsApp opens ready, you press send; never sent automatically | Messages tab illustration |
| 11 | Dashboard | `#dashboard` | Mobile number + Order ID sign-in (no OTP/password), nine tabs, helpers, receipt (not a GST invoice) | **Real screenshot** of the live sign-in page |
| 12 | Event day | `#event-day` | QR pass, scan/code/name check-in per function, arrivals vs expected, coordinator role, tables, catering report; camera limits | Event day illustration |
| — | After the celebration | — | Wishes, guest photos (approved), thank-you, video link, archive, 6 months online | — |
| — | Good to know | — | Four honest limits | — |
| 13 | FAQs | `#faq` | 11 questions + links to 4 Journal articles and Pricing | — |
| 14 | Final CTA | — | “Beautiful invitations. Smarter guest management. Better celebrations.” → Explore NYOTLY invitations / Explore wedding invitations | — |

## Rules the page follows

- Every claim maps to an “Approved” or “With limitations” row in `NYOTLY_FEATURE_MARKETING_MATRIX.md`.
- Dashboard pictures are built from the dashboard’s own labels and colours and are captioned **“shown with sample guests / numbers”**. No figure on the page is presented as a real statistic, customer count or review.
- The three screenshots are real captures of public NYOTLY pages (the demo invitation and the sign-in page), taken 19 Dec 2026 at 500 px.
- No prices on the page (prices are admin-controlled); it links to `/pricing`.
- No automatic messaging, notifications, Excel import, seating chart or GST invoice claims.

## Where it is linked from

- Homepage: new section “One Invitation. A Complete Celebration Experience.” (CTA “Explore invitation management”) and the step 04 “Manage” link.
- Footer: “Features”.
- Menu (drawer): “Features” in the small links row.
- `llms.txt`: Pages list and a factual summary.
- Not added to the desktop header (see Implementation report, decision for the owner).
