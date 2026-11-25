# NYOTLY — Foundation Report

**Prepared:** 25 November 2026
**Status:** For founder review. Nothing in this report has been bought, activated or locked.
**Companion documents:** [Architecture](ARCHITECTURE.md) · [Product & sitemap](PRODUCT_AND_SITEMAP.md) · [Data model](DATA_MODEL.md) · [Roadmap](ROADMAP.md)

This report explains where NYOTLY stands today and what it will take to build it properly. It is written for a non-technical reader. Technical detail lives in the companion documents.

---

## 1. Repository status

| Item | Status |
|---|---|
| GitHub repository | `Nyotly/Nyotly`, **private**, main branch is live |
| Website | **Live** at https://nyotly.com and https://www.nyotly.com |
| Hosting | Cloudflare Workers (free plan), serving static files |
| Automatic publishing | **Working.** Any change merged into `main` goes live in about a minute (GitHub Actions → Cloudflare) |
| Domain & DNS | `nyotly.com` is on Cloudflare and active |
| Database | **None yet.** Supabase is not set up |
| Photo / file storage | **None yet.** Cloudflare R2 is not enabled |
| Payments | **None.** No payment provider set up |
| Email | **None.** No NYOTLY email address exists yet |
| Code type today | A single homepage written in plain HTML, CSS and JavaScript. There is no app framework yet |

**In one sentence:** NYOTLY has a polished, live homepage and a working publishing pipeline, but none of the product behind it (creating, saving, paying, sharing) exists yet.

## 2. Existing files and assets

| File | What it is |
|---|---|
| `public/index.html`, `styles.css`, `main.js` | The live homepage: Living Envelope hero, occasions, formats, Invitation Finder, featured, how it works, sample event page, footer, mobile bottom menu |
| `public/logo-t.webp` | Official horizontal logo with a transparent background (for light backgrounds) |
| `public/seal.webp`, `favicon.*`, `apple-touch-icon.png` | Wax-seal "N" icon cut from the official logo |
| `public/logo.png`, `logo.webp` | Logo on cream, used for link previews on WhatsApp and social |
| `brand/nyotly-logo-horizontal.webp` | **Official logo — master copy.** Do not edit |
| `brand/nyotly-brand-sheet.jpg` | Earlier brand sheet (older logo version), kept for reference |
| `wrangler.jsonc` | Cloudflare hosting settings |
| `.github/workflows/deploy.yml` | Automatic publishing to Cloudflare |
| `README.md` | Short project description (to be expanded) |

**Brand assets still missing:**
- A logo version for **dark backgrounds** (ivory or gold). The footer currently uses the wax seal and the word "NYOTLY" as a stand-in.
- Ideally an **SVG** (vector) logo. The current one is a picture, so it can look soft when very large.
- **Real invitation template designs.** This is the biggest gap. See risk 2.

## 3. Missing setup requirements

These are needed before the matching part of the product can be built. Nothing here costs money unless marked.

| # | What | Who | Needed for | Cost |
|---|---|---|---|---|
| 1 | Create a Supabase project named `nyotly-dev` in the Mumbai region | Founder (I'll guide you) | Saving drafts, events, RSVPs | Free |
| 2 | Add the Supabase connector in Claude and start a new session | Founder | Lets me set up the database safely, without tokens in chat | Free |
| 3 | A NYOTLY email address, e.g. `hello@nyotly.com`, forwarding to your Gmail | Founder approves; I can set it up through Cloudflare | Support, order emails, legal pages | Free |
| 4 | Enable Cloudflare R2 (needs a card on file) | Founder | Customer photos and downloads | Free tier, then pay as you go |
| 5 | Business details for payments: business type, PAN, bank account, address | Founder | Razorpay or Cashfree activation (they verify identity, KYC) | Free to open; fee per transaction |
| 6 | Who designs the invitation templates? | Founder decision | Every customer-facing feature | Depends |
| 7 | Privacy policy, terms and refund policy, ideally reviewed by a lawyer | Founder; I can draft | Before collecting real customer data or payments | Lawyer fee, if used |
| 8 | WhatsApp support number | Founder | WhatsApp button (skipped for now) | Free |

## 4. Recommended final architecture

Explained simply, NYOTLY needs five parts:

1. **The website and app** (what people see and click)
   **Next.js with TypeScript**, a widely used, well-supported way to build websites that also behave like apps. It is the framework your brief suggested, and it fits well.

2. **Where it runs**
   **Cloudflare Workers**, where the homepage already runs, using the official Next.js adapter for Cloudflare (called OpenNext). It is fast in India, cheap, and keeps everything in one Cloudflare account.

3. **The database and logins**
   **Supabase**, a hosted database with built-in security rules, in Mumbai. Customers will **not** need an account. A draft is tied to their browser, and later they can secure it with their email address so nothing gets lost.

4. **Photos and downloads**
   **Cloudflare R2**, private by default. Guests only ever see photos the host has chosen to publish.

5. **Payments**
   **Razorpay** is the recommendation, with Cashfree as the alternative. Payment success is confirmed by Razorpay's server talking to ours, never by the customer's browser.

Supporting choices:
- **Analytics:** Cloudflare Web Analytics, which is free and doesn't track individuals, plus a small events log of our own for the creation funnel.
- **Email:** Cloudflare Email Routing to receive mail, and Resend to send order emails (free tier).
- **Maps and calendar:** a link to Google Maps and an "Add to calendar" file. No paid Maps API needed.
- **Downloads:** 9:16 card and PDF made in the browser first, with a server option later. See risk 4.
- **Video:** a separate rendering service later (Phase 9). Never part of the main website.
- **AI:** **Excluded**, per your locked decision.

Full detail: [ARCHITECTURE.md](ARCHITECTURE.md).

## 5. Potential technical risks

| # | Risk | Why it matters | What I recommend |
|---|---|---|---|
| 1 | **The 1st December date** | The homepage says "Opening 1st December", which is 6 days away. The full journey (choose, personalise, preview, pay, share) is several weeks of careful work. Rushing payments and personal data is exactly what your brief says not to do | Treat 1 December as a **soft launch** (see section 9) |
| 2 | **No real templates yet** | The product *is* the templates. Your brief rightly says no placeholder templates can be sold. Code alone can't solve this | Decide who designs them. I can build them as code from a design system, but a designer's eye matters |
| 3 | **Next.js on Cloudflare limits** | The free Workers plan allows very little computing time per page view. A full app will likely need the **Workers Paid plan (US$5/month)** | Budget for it at app launch. Keep marketing pages static, so they stay cheap and fast |
| 4 | **Hindi text in downloadable cards** | Some server image tools draw Hindi and regional scripts incorrectly (broken letter joins) | Generate cards in the customer's browser first, which handles Hindi correctly. Test every script before launch |
| 5 | **Personal data and the law** | NYOTLY stores names, phone numbers, addresses and family photos. India's Digital Personal Data Protection Act applies | Privacy by design (in the data model), private photo storage, deletion on request, and a lawyer-reviewed privacy policy. We will not claim compliance until it has been checked |
| 6 | **Lost drafts** | Account-free means a draft lives in the browser. Clearing the browser loses it | Offer "Save my progress": enter your email and get a secure link back |
| 7 | **SMS one-time codes in India** | Sending SMS needs DLT registration (an Indian telecom rule) and costs per message | Use **email** codes and links first. Add WhatsApp or SMS later |
| 8 | **Payment activation time** | Razorpay checks identity and business documents (KYC) before live payments, which can take days | Start the KYC early, in parallel with building |
| 9 | **Free database limits** | The free Supabase plan pauses after a week of no activity and has no automatic daily backups | Free for development; **Pro (US$25/month)** before real customer data |
| 10 | **Video invitations** | Needs heavy rendering machines and licensed music; the Remotion tool needs a paid licence for companies above 3 people | Keep it in the last phase, as planned |
| 11 | **Duplicate web address** | `www.nyotly.com` and `nyotly.com` show the same page, which slightly confuses search engines | Redirect `www` to `nyotly.com`. A small fix, can be done any time |

## 6. Expected infrastructure costs

Prices are approximate and should be confirmed at sign-up. ₹ figures use roughly ₹85 to the US dollar.

**Free (enough to build and test everything)**

| Service | Free allowance |
|---|---|
| GitHub (private repo, automatic publishing) | Free for this project size |
| Cloudflare DNS, Workers (free plan), Web Analytics, Email Routing | Free |
| Supabase Free | 500 MB database, 1 GB files, generous logins; pauses when idle; no daily backups |
| Cloudflare R2 | 10 GB storage free; no download fees ever |
| Resend (sending email) | About 3,000 emails/month free |
| Google Fonts | Free |

**Paid (only when we reach that point, and only with your approval)**

| Service | When | Approx. cost |
|---|---|---|
| Domain `nyotly.com` renewal | Yearly | ~US$11/year (~₹950) |
| Cloudflare Workers Paid | When the app (not just the homepage) goes live | US$5/month (~₹425) |
| Supabase Pro | Before storing real customer data | US$25/month (~₹2,100) |
| R2 above free tier | Only if photos exceed ~10 GB | ~US$0.015 per GB/month |
| Razorpay | Per payment, no monthly fee | ~2% per transaction + GST (verify at sign-up) |
| SMS/WhatsApp codes | Optional, later | Per message |
| Lawyer review of legal pages | Once, before taking payments | Varies |
| Video rendering + Remotion licence | Phase 9 only | To be estimated then |

**Expected running cost at real launch: about US$30/month (~₹2,600), plus payment fees.** Until then, about ₹0 apart from the domain.

## 7. Proposed database entities and relationships

In plain words:

- An **event** is one celebration (e.g. "Aarav & Meera's wedding"). It belongs to one **owner**, the host, who may be an anonymous browser.
- An event has **functions** (Haldi, Sangeet, Wedding…), each with its own date, time and venue.
- An event uses one **template** (the design) and one **theme** (Royal, Minimal…). Event details are stored **separately** from the design, so switching theme never loses anything.
- An event has **assets** (photos), **guests**, **guest links** (secret personalised links), **RSVPs**, **wishes** and **updates**.
- An **order** pays for an event. Confirmed **payments** grant an **entitlement** (e.g. "Pro for this event").
- **Generated files** (9:16 card, PDF, later MP4) are produced by **render jobs**.
- **Admins** are listed in a separate admin table, never decided by anything a user can edit. Every admin action is written to an **audit log**.

Security rules (enforced inside the database, not just the website):
- Hosts can only see and change **their own** events.
- Guests never read the database directly. They go through checked server routes using a secret link, so one guest can never see another guest's details.
- Personal photos are **private** until the host publishes them.

Full diagram and tables: [DATA_MODEL.md](DATA_MODEL.md).

## 8. Development phase plan

This combines your brief's phases with the page roadmap you approved. Each milestone ends with testing and your review before the next begins.

| # | Milestone | What you get |
|---|---|---|
| 0 | **Foundation** | App framework set up, homepage moved into it unchanged, database connected, automatic checks |
| 1 | **First real templates** | 3–5 genuine, sellable invitation designs built on one design system |
| 2 | **Discovery & selection** | Explore, Occasions, Invitation Finder (real results), Invitation Details, Live Preview |
| 3 | **Creation** | Guided form, functions builder, photos, theme switching, save progress |
| 4 | **Guest invitation** | Published invitation at `nyotly.com/e/your-name`, opening animation, countdown, maps, calendar, RSVP, personalised guest links |
| 5 | **Legal & support pages** | Privacy, Terms, Refunds, About, How it works, FAQs, Contact (required before taking money) |
| 6 | **Purchase** | Pricing, Razorpay checkout, server-verified payment, confirmation, order lookup |
| 7 | **My Hub & host tools** | My invitations, orders, favourites, guest list, RSVP tracking, CSV export, wishes moderation |
| 8 | **Downloads & admin** | 9:16 card, PDF; internal admin for templates, prices, orders |
| 9 | **Video & extras** | Video invitations, post-event photo wall |

Detail, and what each milestone needs from you: [ROADMAP.md](ROADMAP.md).

## 9. First implementation milestone (Milestone 0 — Foundation)

**Goal:** turn the current single page into a proper, secure app foundation **without changing anything visitors see**.

What I will do:
1. Set up **Next.js + TypeScript** in the repo, with pinned versions and a committed lockfile.
2. Rebuild the homepage inside it as reusable components: `LivingEnvelopeHero`, `GlobalHeader`, `BottomNav`, `GlobalFooter`, `InvitationFinder` and so on. It will look and behave exactly the same.
3. Set up the **design system**: colours, fonts, buttons, cards, inputs, toasts, empty, loading and error states.
4. Deploy it to the **same Cloudflare Worker**, so nyotly.com keeps working throughout, with a preview link before the switch.
5. Connect **Supabase (dev)** and create the first, safe tables: occasions, themes, templates. Security rules switched on from day one.
6. Add **automatic checks** on every change: type checking, code style, build, and a browser test of the envelope and Finder.
7. Add `.env.example` with placeholder values only, and a README you can follow.

What I need from you: requirement 1 and 2 in section 3 (the Supabase project and connector).

What stays the same: the live homepage, the domain, the automatic publishing.

### About 1st December

I recommend a **soft launch** on 1 December rather than a full product launch:
- The homepage stays live as it is.
- "Create" and "My Hub" lead to an **"early access" sign-up** (email only, stored securely), instead of "Opening 1st December".
- The full create, pay and share journey launches when it has been built and tested properly, realistically a few weeks of focused work.

This keeps the promise of the date without putting customers' money or personal data on unfinished software.

---

### Decisions and scope changes recorded so far

| Decision | Source |
|---|---|
| Living Envelope hero, locked spec | Founder, 25 Nov 2026 |
| Palette: midnight plum, burgundy, ivory, champagne gold; Instrument Serif + Manrope | Founder |
| Navigation: sticky header, 5-item mobile bottom menu, dark footer | Founder |
| Homepage order: Occasion → Formats → Invitation Finder | Founder |
| **AI features excluded** (the original brief included them) | Founder |
| **My Hub is account-free**; optional accounts later | Founder |
| WhatsApp support postponed | Founder |
| Video invitations in the last phase | Brief |
