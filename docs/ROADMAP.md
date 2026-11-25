# NYOTLY — Roadmap

**Status:** Proposed order. The founder may change it at any time.
Every milestone ends with: automated checks passing, a browser test on phone and desktop, a preview link, and **founder review before going live**. A feature is not "done" just because it builds.

| # | Milestone | Delivers | Needs from founder | New cost |
|---|---|---|---|---|
| **0** | **Foundation** | Next.js + TypeScript app; homepage rebuilt as reusable components (looks identical); design system; Supabase dev connected with first tables (occasions, themes, templates) and RLS; CI checks; `.env.example`; founder-friendly README | Supabase project `nyotly-dev` (Mumbai) + Supabase connector | None |
| **0.5** | **Soft launch, 1 Dec** (recommended) | Homepage stays; Create and My Hub open an **early-access sign-up** (email only); privacy notice for that form; `www` → apex redirect | Approve wording; a `hello@nyotly.com` address | None |
| **1** | **First real templates** | 3–5 genuine designs (e.g. 2 wedding, 1 puja/griha pravesh, 1 birthday, 1 minimal general) built on one template system; each supports all 7 themes | Approve designs (who designs: founder decision) | Designer, if used |
| **2** | **Discovery & selection** | `/explore` with filters, `/occasions`, full `/finder`, `/designs/[slug]` with interactive preview | Review | None |
| **3** | **Creation** | Guided form from the template schema, functions builder, photo upload (R2, private), theme switching, autosave + "save progress" email link, live preview | Enable R2 (card on file) | Free tier |
| **4** | **Guest invitation** | Publish to `/e/[slug]`, opening animation, countdown, functions, maps link, calendar, share, personal guest links (secure tokens), RSVP, wishes (moderated), before/during/after stages | Review on real phones | Likely **Workers Paid US$5/mo** |
| **5** | **Legal & support** | Privacy, Terms, Refunds (drafted, for lawyer review), About, How it works, FAQs, Contact form | Business details; lawyer review (recommended) | Lawyer, if used |
| **6** | **Purchase** | Pricing page from DB, Razorpay order + checkout, signed webhook, idempotent processing, entitlements, confirmation email, order lookup | Razorpay account + KYC; final prices; approval to go live | ~2% per transaction + GST |
| **7** | **My Hub & host tools** | My invitations, orders, favourites, guest list, personal links, RSVP dashboard and headcount, CSV export, wishes moderation | Review | None |
| **8** | **Downloads & admin** | 9:16 PNG/JPG and PDF matching the live design (Hindi tested); admin for designs, occasions, themes, prices, orders, reports, homepage features; audit log | Review | None |
| **—** | **Production readiness** (before real customer data) | Supabase **Pro** production project in Mumbai, backups, security and performance advisors clean, load test, privacy review | Approve upgrade | **US$25/mo** |
| **9** | **Video & extras** | Video templates, scenes, licensed music, background rendering, MP4; post-event photo wall | Approve rendering cost and music licensing | To be estimated |

## Order rationale

- **Templates before features.** Discovery, creation and the guest page all need real designs to work against. Building them on fake designs means rebuilding later.
- **Guest invitation before payments.** The guest page is what customers pay for, so it has to be excellent first.
- **Legal before payments.** We must not take money or store personal data without published terms and a privacy policy.
- **Admin after core.** Early on, prices and designs can be changed through code and migrations. A full admin is worth it once there is real activity.

## Milestone 0 — task breakdown

1. Branch `claude/m0-foundation`.
2. Next.js (pinned), TypeScript strict, ESLint, Prettier; lockfile committed.
3. `@opennextjs/cloudflare` adapter; `wrangler.jsonc` updated; preview Worker deploy.
4. Design tokens (`design/tokens.ts` + CSS variables), fonts self-hosted via `next/font`.
5. Components: `GlobalHeader`, `MobileMenu`, `BottomNav`, `GlobalFooter`, `Button`, `Toast`, `LivingEnvelopeHero` (+ `Envelope`, `EnvelopeFlap`, `WaxSeal`, `InvitationCard`, `SoundToggle`), `OccasionRail`, `FormatGrid`, `InvitationFinder`, `FeaturedRail`, `HowItWorks`, `EventPreviewPhone`, `ClosingCta`.
6. Visual parity check: screenshot comparison against today's homepage at 390 px and 1440 px.
7. Supabase dev: migration `0001_catalogue.sql` (occasions, themes, templates, template_themes, collections) with RLS + seed of occasions and the 7 themes. Security and performance advisors run clean.
8. CI: typecheck, lint, build, Playwright smoke tests.
9. README rewritten for the founder; `.env.example`.
10. Founder review on the preview link, then switch production.
