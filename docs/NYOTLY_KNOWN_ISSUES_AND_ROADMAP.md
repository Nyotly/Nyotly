# NYOTLY — Known Issues & Roadmap

Inspection-only, 10 Dec 2026. Only issues supported by evidence are listed. See `NYOTLY_PRODUCT_STATUS.md` for the evidence.

## A. Current bugs and blockers

| # | Issue | Impact | Depends on |
|---|---|---|---|
| A1 | **No online payment.** Razorpay is not integrated, and there is no orders or payments table or webhook. Publishing is done by email. | Customers cannot pay and go live on their own. This is the main revenue blocker. | A Razorpay account (KYC done?), keys set by the owner as Worker secrets, the owner's approval of fees |
| A2 | **GitHub access lost in this session.** The linked GitHub account cannot see `Nyotly/nyotly`. | No pushes or deploys from the AI until it is fixed | The owner links an account with access and adds the repo to the environment |
| A3 | **Admin two-step sign-in off** | Weaker admin security | The owner's decision. Turn it on with `admin_config.require_two_step = true` after an authenticator is enrolled. |
| A4 | **Supabase management token in chat history** | Account-level exposure | The owner rotates the token in Supabase → Account → Access Tokens |
| A5 | No custom SMTP. The built-in mailer allows 2 emails per hour. | Admin email links and future customer emails are unreliable | Choosing an email provider (cost approval) |
| A6 | Royal Mirror Garden: gallery frames, light rays and shimmer artwork missing | The design's gallery stays off | New artwork |
| A7 | Search Console sitemap status not confirmed | SEO indexing unknown | The owner checks Search Console |

## B. Technical debt and improvements

| # | Item | Why |
|---|---|---|
| B1 | Bring `supabase_migrations.schema_migrations` in line with the 18 files, or adopt one migration method | Prevents double-applying migrations; makes the CLI safe |
| B2 | No automated tests (API, RLS, rendering) and no CI checks beyond the typecheck | Regressions are caught by hand |
| B3 | No staging environment. Local dev uses the production database. | Risk of test data in production |
| B4 | No error monitoring or alerting (Worker and front end) | Failures go unnoticed |
| B5 | Browser caching for `/img` and `/library` is `max-age=0` | Slower repeat visits. Add long `Cache-Control` for versioned files in `_headers`. |
| B6 | Upgrade `wrangler` to ≥ 4.173.1 | Clears the high-severity dev-dependency advisory (`ws`) |
| B7 | My Hub depends on `localStorage` | Owners lose their list on a new device. Consider an email "magic link" recovery once SMTP exists. |
| B8 | Legacy Supabase `anon` and `service_role` keys still exist | Disable them if unused, after checking |
| B9 | 60+ stale local branches; history of direct fast-forwards to `main` | Housekeeping. Consider PRs and branch protection. |
| B10 | A stale "midnight ink" theme comment in admin docs and CSS (the admin is now ivory) | Doc accuracy |

## C. Recommended next priorities

1. **Restore GitHub access and commit these handover docs** (A2).
   - Nothing can ship without it. It also lets the new channel start from the same source of truth.
2. **Security hygiene** (A4, A3, B8).
   - Rotate the Supabase token and re-enable two-step sign-in.
   - Decide on the legacy keys.
   - Cheap, and closes the largest exposures before more people get access.
3. **Razorpay checkout** (A1).
   - Build:
     - an `orders` table (RLS, server-only);
     - a `POST /api/checkout` that creates a Razorpay order for the template's price;
     - checkout on the page;
     - signature verification in the Worker;
     - a webhook (`payment.captured`) with a secret, which is idempotent and sets `invitations.payment_status` and `paid_at`;
     - a `payment_success` analytics event, server-side only.
   - Depends on the owner's Razorpay account and keys. Explain the fees first.
   - This turns the product into a self-serve business.
4. **Reliable email** (A5). Custom SMTP for admin auth, and later receipts and "your invitation is live" mails. Needs cost approval.
5. **Smart Admin Command Centre, next phases.**
   - Build on the existing analytics tables and admin functions. No second database.
   - Contents:
     - daily visitors and state-wise traffic (already collected);
     - a business view: orders, revenue, conversion from `design_preview` → `create_click` → `checkout_start` → paid, once A1 exists;
     - customer and invitation management screens;
     - mobile-first, as today.
   - Depends on A1 for revenue figures. It must never show fabricated numbers.
6. **Quality and operations** (B1–B6). Staging, tests, monitoring, caching and the wrangler upgrade make faster development safe.
7. **Marketing and SEO phase** (audit first), then more designs. Each new design is published only after "Make it live".
