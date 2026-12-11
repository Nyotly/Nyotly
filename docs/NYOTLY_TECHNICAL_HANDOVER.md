# NYOTLY — Technical Handover

Prepared: 10 Dec 2026 by an inspection-only pass. No code, configuration, database, secrets, branches or deployments were changed.
It contains no secret values, passwords, tokens or personal data.

Companion documents:
- [Infrastructure & access](NYOTLY_INFRASTRUCTURE_ACCESS.md)
- [Product status](NYOTLY_PRODUCT_STATUS.md)
- [Development workflow](NYOTLY_DEVELOPMENT_WORKFLOW.md)
- [Known issues & roadmap](NYOTLY_KNOWN_ISSUES_AND_ROADMAP.md)

Older detailed docs in this folder:
- `ARCHITECTURE.md`, `DATA_MODEL.md` and `MASTER_INVITATION_ENGINE.md`
- `ADMIN_COMMAND_CENTRE.md` and `ANALYTICS.md`
- `ROYAL_MIRROR_GARDEN.md` and `ROADMAP.md`

Labels used:
- **VERIFIED**: checked live on 10 Dec 2026 unless another date is given.
- **REPO**: read from repository files only.
- **NOT VERIFIED / UNKNOWN**: could not be checked from this environment.

---

## 1. Executive summary

**What NYOTLY uses**
- **One Cloudflare Worker** (`src/worker.ts`, TypeScript) serves the static site from `public/` (Workers Static Assets) and a small JSON API. It runs on the custom domains `nyotly.com` and `www.nyotly.com`.
- **Supabase** (project `Nyotly`, Mumbai `ap-south-1`, Postgres 17, Free plan) holds the database, private image storage and admin authentication.
- **GitHub Actions** deploys to Cloudflare with `wrangler deploy` on every push to `main`.
- There is no framework, no Vercel, no R2, no Pages and no Edge Functions.

**Connected and verified from this session**
- Supabase, through the Management API with a founder-provided personal access token: read and SQL.
- The live website over public HTTPS.

**Configured but not verified from this session**
- Cloudflare account and dashboard: no Cloudflare credentials exist in this environment. Deploys go through GitHub's secrets.
- GitHub Actions secrets: their names are known from the workflow file only.
- Cloudflare Worker secrets.

**Unavailable now**
- **GitHub:** the repository `Nyotly/nyotly` can no longer be reached from this session. The GitHub account currently linked to this cloud environment cannot see it. Earlier in this session, on 4 Dec, push and deploy worked.
- **Razorpay:** not integrated.
- **Email:** no custom SMTP. Only Supabase's built-in mailer.

**Development branch**
- `claude/modest-ptolemy-db46vd`, which was fast-forwarded into `main` for every release.
- Local `HEAD` = `main` = `dce546d` (4 Dec 2026). The working tree was clean before these handover files were added.

**Deployment method**
- Push to `main`, then GitHub Actions runs `npm ci`, the typecheck, the esbuild bundle and `wrangler deploy`.
- The last observed deploy succeeded on 4 Dec 2026 (commit `dce546d`).

**Database and backend**
- Healthy (`ACTIVE_HEALTHY`); 22 public tables, all with RLS enabled.
- 14 MB database; 18 migration files.
- Supabase's own migration history lists only 3 of them (see risks).

**Live product**
- 10 published designs, all priced ₹499, on one active product (Interactive Invitation Website).
- Guests can create, edit and preview for free. The guest link, RSVP, music, countdown, maps and an optional photo gallery all work.
- **Online payment is not live.** Publishing is manual: the customer emails support, the owner sends a payment request, and the owner marks the invitation paid.
- The admin Command Centre and first-party analytics are live.

**Five biggest technical risks**
1. **No online payments.** There is no Razorpay, orders or payments table, or webhook. Revenue depends on a manual email process.
2. **A powerful Supabase management token sits in this cloud session's transcript.** It was pasted into chat earlier. It can administer the whole Supabase account and should be revoked and replaced after handover.
3. **Admin sign-in is password-only.** Two-step sign-in is off (`admin_config.require_two_step = false`), by the owner's decision.
4. **Supabase migration history is out of sync.** It records 3 of 18 migrations because the rest were applied through the SQL API. Running `supabase db push` blindly would try to re-run them.
5. **Single points of failure on free tiers and access.**
   - Supabase is on the Free plan. Free projects can be paused when inactive, under Supabase's published policy, and have lower limits.
   - There is no error monitoring beyond Cloudflare Workers logs.
   - Cloudflare and GitHub access for the AI assistant currently depends on the owner's accounts.

**Five recommended next steps**
1. Restore GitHub access to `Nyotly/nyotly` for the new channel, and commit these handover docs.
2. Rotate the Supabase personal access token, and give the new assistant a least-privilege way to run database changes.
3. Build Razorpay checkout properly: an orders table, a server-side order, signature verification, a webhook, and automatic publishing.
4. Turn the admin two-step sign-in back on, and configure custom SMTP for auth email.
5. Bring the migration history in line, then add error monitoring and long-lived caching for versioned images.

---

## 2. Architecture at a glance

```
 Customer / guest browser
   │  HTTPS (Cloudflare edge: DNS on Cloudflare nameservers, TLS, CDN cache)
   ▼
 Cloudflare Worker "nyotly" (src/worker.ts)  ── custom domains nyotly.com, www.nyotly.com
   ├─ Static Assets binding ASSETS → public/ (HTML, CSS, JS, images, invitation engine, music)
   ├─ HTML rewriting: shared header/footer partials, SEO meta, JSON-LD, sitemap, llms.txt
   ├─ /api/*  (create, manage, public invitation + RSVP, catalogue, analytics collector, admin sign-in)
   ├─ /media/<id>  (streams published photos from private Supabase Storage)
   └─ Cron 21:30 UTC daily → analytics clean-up (raw events > 90 days → daily totals)
   │  server-side secret key (Worker secret)          ▲ publishable key (public, browser)
   ▼                                                   │
 Supabase project "Nyotly" (ap-south-1)  ◄─────────────┘  /admin page reads data with the admin's own session (RLS)
   ├─ Postgres 17: catalogue, invitations, versions, RSVPs, media index, owner tokens, analytics, admin
   ├─ Storage: invitation-media (private), catalogue-art (public)
   └─ Auth: admin users only (sign-up disabled)

 GitHub repo Nyotly/nyotly ──push to main──► GitHub Actions "Deploy to Cloudflare" ──wrangler deploy──► Worker

 PLANNED, NOT BUILT: Razorpay (checkout, webhook), transactional email (custom SMTP), error monitoring.
```

## 3. Repository layout (REPO)

| Path | What it is |
|---|---|
| `src/worker.ts` | The Worker: routing, API, security headers, SEO pages, cron |
| `src/analytics.ts` | First-party analytics collector (`POST /api/e`) and nightly prune |
| `src/catalogue.ts`, `src/seo.ts`, `src/guides.ts` | Catalogue loader, meta/JSON-LD/sitemap, `/guides` articles |
| `src/client/*.js` | Sources for the esbuild bundles (three.js and GSAP effects) → `public/js/dist/` (gitignored, built in CI) |
| `public/` | Every page (`*.html`), CSS, `js/`, `engine/` (invitation engine), `img/`, `library/` (artwork), `_headers` |
| `public/engine/` | Invitation engine: `render.js`, `guest.js`, `editor.js`, `schema.js`, `rsvp.js`, `music.js`, `openings/*`, `templates/<id>/` |
| `supabase/migrations/` | 18 SQL migrations (the source of truth for the schema) |
| `design-library/` | Original artwork, cut-out masters and manifests (not served) |
| `brand/` | Brand files. **Do not modify** (owner rule). |
| `scripts/art/` | Artwork processing and screenshot scripts (Python, Playwright) |
| `docs/` | Project documentation |
| `wrangler.jsonc` | Worker configuration (no secrets) |
| `.github/workflows/deploy.yml` | The only CI workflow |

**Tooling**
- npm, with `package-lock.json` committed.
- Node 22 in CI; Node v22.23.5 in this environment.
- Dependencies: `three` 0.187.0 and `gsap` 3.15.1.
- Dev dependencies: `wrangler` 4.159.0, `esbuild` 0.28.2, `typescript` 5.9.3 and `@cloudflare/workers-types`.

## 4. Supabase data model (VERIFIED by SQL, 10 Dec 2026)

All 22 tables are in `public` with Row Level Security **enabled**.

| Need | Table(s) | Notes |
|---|---|---|
| Customers | **None** | There are no customer accounts. An owner is whoever holds the private editing link. `owner_tokens` stores only a SHA-256 hash of it, and the token travels in the URL fragment `/manage#t=…`. "My Hub" lists the owner's invitations from the browser's `localStorage` only. |
| Orders / payments | **None** | `invitations.payment_status` ('unpaid', 'complimentary', …) and `paid_at` are the only payment fields, set manually by an admin. |
| Invitations | `invitations`, `invitation_versions`, `owner_tokens`, `media` | Each published edit is a new immutable version. `invitations.draft` holds the owner's private autosave. |
| Invitation designs | `templates` (10 rows, all `published`), `products` (4 rows; only `interactive-website` is active), `template_occasions`, `template_traditions` | A design's look and behaviour live in code (`public/engine/templates/<id>/`). The database row controls publish status and ordering. |
| Occasions | `occasions` (207), `occasion_categories`, `occasion_category_links`, `occasion_functions`, `occasion_traditions`, `occasion_aliases`, `traditions` | The catalogue taxonomy behind `/occasions` and the Finder |
| RSVPs | `rsvps` | Written by the Worker after rate limiting. Read by the owner through `/api/manage/rsvps`. |
| Analytics | `analytics_events` (raw, 90 days), `analytics_daily` (rollups) | Collected by the Worker; reported through admin-only SQL functions |
| Admin & permissions | `admin_users` (1 owner), `admin_config`, `admin_audit_log` | Roles: owner, admin, analyst, support |
| Abuse protection | `rate_limits` | Used through `hit_rate_limit()` |

Row counts on 10 Dec 2026:
- invitations: 6 (3 demo); invitation_versions: 130
- rsvps: 6; media rows: 25 (2 not deleted); storage objects: 3
- analytics_events: 132 (81 marked internal, 4–10 Dec); analytics_daily: 0
- admin_audit_log: 13

**Access model**
- Public catalogue tables are readable by `anon`. `templates` shows published designs only, unless the reader is an admin.
- Catalogue writes need `is_admin()`.
- `invitations`, `invitation_versions`, `rsvps`, `media`, `owner_tokens`, `analytics_*` and `rate_limits` have **no anon or authenticated policies**. Only the Worker's server key can touch them, except admin read/update on `invitations`.

**Functions**
22 functions in `public`, mostly `SECURITY DEFINER` with `search_path` pinned:
- Invitations: `publish_invitation_version`, `save_invitation_draft`, `clear_invitation_draft`, `rotate_owner_token`.
- Admin helpers: `is_admin`, `has_admin_role`, `admin_overview`, `admin_analytics`, `admin_geo`, `admin_sources`, `admin_live`.
- Analytics: `analytics_report`, `geo_report`, `sources_report`, `analytics_prune`.
- Other: `hit_rate_limit`, `template_is_purchasable`, `record_admin_signin`, `set_my_login_id`, `audit_admin_change`, `touch_updated_at`, `rls_auto_enable`.

**Triggers and other features**
- Audit triggers on every catalogue table, plus `invitations` and `admin_users`.
- `updated_at` touch triggers.
- Extensions: `pgcrypto`, `uuid-ossp`, `pg_stat_statements`, `supabase_vault`, `plpgsql`.
- 51 indexes in `public`. No views.
- Realtime: not used. No tables are in the `supabase_realtime` publication.
- Edge Functions: none.

**Storage**
- `invitation-media`: private; 8 MB limit; JPEG, PNG and WebP only.
- `catalogue-art`: public; 2 MB limit; JPEG, PNG, WebP and SVG. Admin-only write policies.

**Auth**
- Sign-up is disabled. Email provider only; phone and OAuth are off.
- TOTP MFA is available. Password minimum is 10 characters. JWT lifetime is 3600 s.
- Site URL is `https://nyotly.com`.
- No custom SMTP. Built-in email is limited to 2 emails per hour. No CAPTCHA.

## 5. Where to go next

- Access, secrets and the service matrix: [NYOTLY_INFRASTRUCTURE_ACCESS.md](NYOTLY_INFRASTRUCTURE_ACCESS.md)
- Feature-by-feature status, analytics, security and performance: [NYOTLY_PRODUCT_STATUS.md](NYOTLY_PRODUCT_STATUS.md)
- How to build, test, deploy and roll back: [NYOTLY_DEVELOPMENT_WORKFLOW.md](NYOTLY_DEVELOPMENT_WORKFLOW.md)
- Bugs, debt and priorities: [NYOTLY_KNOWN_ISSUES_AND_ROADMAP.md](NYOTLY_KNOWN_ISSUES_AND_ROADMAP.md)

## 6. Owner rules any assistant must follow

These come from the founder's standing instructions:
- Keep Cloudflare and Supabase. No Vercel. Do not change the hosting architecture.
- Never expose, request or hard-code secrets. Never ask for passwords or tokens in chat.
- Explain the cost of anything chargeable and get approval first.
- Only Interactive Invitation Websites are active. Never reactivate or delete inactive products.
- No fake products, prices, reviews, statistics or claims. The demo couple is Amit & Janaki.
- Do not modify `brand/`. Never describe "Nyota" as Swahili or "star". It is न्योता, an invitation.
- A new invitation design goes live only after the owner says "Make it live".
- Command Centre:
  - IP location is approximate; never identify individuals;
  - no raw IPs, no session recording and no second database;
  - permissions are enforced server-side and by RLS;
  - mobile-first, tested at 360, 375, 390 and 430 px, tablet and desktop, with no horizontal overflow.
- The founder is non-technical. Explain in plain language and send screenshots.
- Owner standing approval: routine development can be built, tested and deployed without waiting, with results reported. Security, cost and publishing a new design keep their own approvals.
