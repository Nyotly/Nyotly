# NYOTLY — Technical Architecture

**Status:** Proposed. To be confirmed at the start of Milestone 0.
Plain-English summary: [Foundation Report §4](FOUNDATION_REPORT.md#4-recommended-final-architecture).

## 1. Overview

```mermaid
flowchart LR
  subgraph Browser
    A[Visitor / Host] -->|pages, forms| W
    G[Guest] -->|/e/slug?t=token| W
  end
  subgraph Cloudflare
    W[Next.js app on Workers<br/>via OpenNext]
    R2[(R2: photos & generated files)]
    Q[[Queue: render jobs]]
  end
  subgraph Supabase_Mumbai[Supabase · ap-south-1]
    DB[(Postgres + RLS)]
    AUTH[Auth: anonymous + email]
  end
  RZ[Razorpay]
  W <--> DB
  W <--> AUTH
  W -->|signed upload/download URLs| R2
  W -->|create order| RZ
  RZ -->|signed webhook| W
  W --> Q --> RW[Render worker<br/>PNG/PDF now · MP4 later]
  RW --> R2
```

## 2. Components and choices

| Concern | Choice | Why | Alternatives considered |
|---|---|---|---|
| Framework | **Next.js (App Router) + TypeScript**, strict mode | Brief's preference; mature routing, server components, server actions; large ecosystem | React Router v7, Astro (excellent for static, weaker for app flows) |
| Hosting | **Cloudflare Workers via `@opennextjs/cloudflare`** | Same account as DNS/R2; fast in India; no cold-start penalties of note; already running nyotly.com | Vercel (simplest for Next.js, but second vendor and per-seat costs), Cloudflare Pages (being folded into Workers) |
| Database | **Supabase Postgres, ap-south-1 (Mumbai)** | Postgres + Row Level Security + Auth in one; brief's preference | Neon + separate auth |
| Auth | **Supabase Auth: anonymous sign-in for drafts, upgrade by email OTP / magic link** | Account-free UX with a real, RLS-enforceable owner id from the first keystroke | Custom cookie sessions (re-implements security) |
| Storage | **Cloudflare R2**, private bucket, short-lived signed URLs | Zero egress fees; same network as app | Supabase Storage (fine, but egress costs on images) |
| Payments | **Razorpay** (Cashfree as fallback) | UPI + cards, good webhooks & docs | Cashfree (similar fees) — final choice at Milestone 6 |
| Email | **Resend** (send), **Cloudflare Email Routing** (receive) | Free tiers cover launch volume | Amazon SES |
| Analytics | **Cloudflare Web Analytics** + own `analytics_events` table | Cookieless, free; funnel events stay first-party | Plausible (paid) |
| Rate limiting | **Workers Rate Limiting binding** + Cloudflare WAF rule on `/api/*` public endpoints | Protect RSVP, wishes, uploads, order lookup | Supabase-side counters |
| Image/PDF generation | **Client-side first** (DOM → canvas → PNG; print-to-PDF / pdf-lib), server path later | Correct Devanagari and regional-script shaping using the browser's text engine | Satori/resvg on Workers (fast, but weak complex-script shaping); Cloudflare Browser Rendering (paid) |
| Video (later) | **Remotion + FFmpeg in a container** (Cloudflare Containers or similar), triggered by Queue | Template scenes as React; never in a page request | Remotion Lambda (AWS); licence check required |
| Maps / calendar | Google Maps **links**, `.ics` file + Google Calendar link | No API key, no cost | Maps JavaScript API (paid, key management) |

## 3. Runtime limits to design around

- **Workers CPU time:** the free plan allows only ~10 ms CPU per request, which is too little for server-rendered Next.js pages. Plan for **Workers Paid (US$5/month)** when the app launches. Marketing pages are statically pre-rendered, so they cost almost nothing to serve.
- **Worker bundle size:** keep server dependencies lean. No heavy PDF or image libraries in the main app bundle.
- **No long requests:** anything over a couple of seconds (renders, bulk CSV) goes to a **Queue** and is polled or notified.

## 4. Repository layout (Milestone 0)

```
/
├─ app/                    Next.js routes (App Router)
│  ├─ (marketing)/         homepage, about, pricing… — statically rendered
│  ├─ (create)/create/     creation flow
│  ├─ e/[slug]/            published guest invitation
│  ├─ hub/                 My Hub (account-free)
│  ├─ admin/               protected admin
│  └─ api/                 webhooks, RSVP, uploads
├─ components/             shared UI (Header, BottomNav, Footer, InvitationCard…)
│  └─ hero/LivingEnvelopeHero/  Envelope, EnvelopeFlap, WaxSeal, InvitationCard, SoundToggle
├─ design/                 tokens (colours, type, spacing, motion)
├─ templates/              invitation templates (structured, theme-aware)
├─ lib/                    supabase clients, validation (zod), r2, payments
├─ supabase/migrations/    version-controlled SQL migrations
├─ tests/                  Playwright end-to-end + unit tests
├─ docs/                   these documents
├─ brand/                  official brand assets (read-only)
└─ public/                 static files (logo, favicon)
```

## 5. Security model

1. **Secrets:** only in Cloudflare/GitHub encrypted settings. `.env.example` holds placeholders. The service-role key is **server-only** and never imported into client components (enforced by a `server-only` import guard).
2. **Authorisation:** Postgres RLS on every exposed table; ownership via `owner_id = auth.uid()`. Admin rights come from the `admin_roles` table, **never** from `user_metadata`.
3. **Guests:** no direct table access. Guest links carry a random 128-bit token. Only its **SHA-256 hash** is stored. Server routes verify the token and return a minimal, per-guest view. The `?to=Sharma-Family` name in a URL is cosmetic only and grants nothing.
4. **Public writes** (RSVP, wishes, reports) go through server routes with validation (zod), rate limits and size caps. Wishes are moderated by default.
5. **Uploads:** the server issues a short-lived, single-object **signed upload URL** after checking ownership, type (JPEG/PNG/WebP/HEIC), size (≤10 MB) and count. Images are re-encoded to strip EXIF/GPS data. Private by default.
6. **Payments:** create the order server-side with the price **from the database**; verify the webhook signature; record `provider_event_id` uniquely so retries are idempotent; grant entitlement only from the webhook.
7. **Headers:** CSP, HSTS, `X-Content-Type-Options`, `Referrer-Policy`, `frame-ancestors 'none'` (except where embedding is intended).
8. **Logging:** no names, phone numbers, tokens or addresses in logs. Audit log for admin actions.
9. **Data lifecycle:** host can delete an event (cascades to guests, RSVPs, wishes, files). Unpublished anonymous drafts are purged after a retention period (proposed 90 days, to be confirmed).

## 6. Environments

| Env | App | Database | Domain |
|---|---|---|---|
| Development | local / preview Worker | `nyotly-dev` (Supabase free) | `*.workers.dev` |
| Production | `nyotly` Worker | `nyotly-prod` (Supabase Pro, Mumbai) | nyotly.com |

Migrations are applied to dev first. Then security and performance advisors are run. Then they're applied to production.

## 7. Quality gates (CI on every pull request)

TypeScript `--noEmit`, ESLint, unit tests, `next build`, Playwright smoke tests (envelope open, Finder, RSVP, mobile no-overflow) and Lighthouse budget checks on the homepage.
