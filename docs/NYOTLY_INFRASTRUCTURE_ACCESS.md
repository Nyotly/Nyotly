# NYOTLY — Infrastructure & Access

Inspection-only, 10 Dec 2026. No secret values appear here. Variable names and presence only.

## 1. GitHub

| Item | Value | Status |
|---|---|---|
| Repository | `Nyotly/nyotly` (`https://github.com/Nyotly/nyotly`). The remote has printed a "repository moved" notice; the canonical casing is `Nyotly/Nyotly`. | REPO (git remote) |
| Owner | `Nyotly` (organisation or user type NOT VERIFIED) | REPO |
| Default branch | `main` (`origin/HEAD → origin/main`) | REPO (local clone) |
| Development branch | `claude/modest-ptolemy-db46vd` | VERIFIED locally |
| Latest commit | `dce546d`, 2026-12-04 23:28 UTC, "Royal Mirror Garden invitation: gatefold opening, palace-garden cover, scroll, closing gate; publish". Both `main` and the dev branch point here. | VERIFIED locally |
| Working tree | Clean, apart from these five new handover docs (uncommitted) | VERIFIED |
| Local branches | 60+ historical feature, fix and style branches (e.g. `feature/ivory-floral`, `feature/seo`). Remote-tracking: `origin/main` and `origin/claude/modest-ptolemy-db46vd` only. | VERIFIED locally |
| Pull requests | Work has been fast-forwarded straight into `main`, not through PRs. Open or recent PRs could not be listed today. | NOT VERIFIED |
| Branch protection | Could not be read | UNKNOWN |
| Actions workflows | One: `.github/workflows/deploy.yml`, "Deploy to Cloudflare" | REPO |
| Deploy trigger | `push` to `main`, plus manual `workflow_dispatch` | REPO |
| Last deploy | Run for `dce546d` finished `completed: success` | VERIFIED on 4 Dec 2026 |
| **Current GitHub access from this session** | **Not available.** `git ls-remote` returns "repository not found", and the REST API returns 404. The GitHub account now linked to this cloud environment can see only one unrelated repository. On 4 Dec, push to both branches and Actions status reads worked. | VERIFIED (failure) |

**Recent history** (newest first):
- `dce546d` Royal Mirror Garden invitation
- `2751a77`, `e25161e` Royal Mirror Garden library
- `30ea8e7` SEO (IndexNow)
- `726f520` admin login ID and password
- `40727cb` Command Centre phase 3 (geography, acquisition)
- `b788de9` admin light theme
- `13a6e1b` phase 2 analytics
- `9d3db4d` phase 1 admin foundation
- `019f7c4` … `656115d` premium refresh
- `26253b3` guides
- `5f2652a` menu
- `d1beced` publish Diya Aarti and Moon Cradle

**Can this environment read and write repository files?**
- **Local clone:** yes.
- **Remote:** cannot fetch or push today.
- **GitHub Actions** deploys automatically on push to `main`, if its secrets are still valid. Their validity is NOT VERIFIED today; it was proven by the 4 Dec deploy.

## 2. Cloudflare

| Item | Value | Status |
|---|---|---|
| Account connection from this session | **None.** No Cloudflare credentials in this environment. `wrangler whoami` reports "not authenticated". | VERIFIED |
| Account ID | Stored as the GitHub secret `CLOUDFLARE_ACCOUNT_ID`. The value is not visible here. | UNKNOWN |
| DNS | Nameservers `oaklyn.ns.cloudflare.com` and `rayden.ns.cloudflare.com`. The zone is on Cloudflare. | VERIFIED (public DNS) |
| Worker | Name `nyotly`, entry `src/worker.ts`, `compatibility_date` 2026-11-09, `observability.enabled = true` | REPO (`wrangler.jsonc`) |
| Custom domains | `nyotly.com` and `www.nyotly.com` (`custom_domain: true`). `www` and http are redirected 301 to `https://nyotly.com` in code. | REPO; live redirect behaviour VERIFIED |
| Static assets | `assets.directory = public`, binding `ASSETS`, `run_worker_first = true` | REPO |
| Cron trigger | `30 21 * * *` (03:00 IST), analytics prune | REPO |
| Pages | Not used | REPO (no Pages config) |
| R2 / KV / D1 / Queues / Durable Objects | None bound | REPO |
| Vars | `SUPABASE_URL` (plain value in `wrangler.jsonc`) | REPO |
| Secrets | `SUPABASE_SECRET_KEY` and `RATE_SALT` (documented in `wrangler.jsonc`). The code also reads optional `INDEXNOW_KEY`, `GOOGLE_SITE_VERIFICATION` and `BING_SITE_VERIFICATION`. | Presence inferred from live behaviour (below). Dashboard NOT VERIFIED. |
| Cache | The Worker sets `Cache-Control` per route (catalogue 60 s, sitemap 1 h, admin `no-store`). `_headers`: `/engine/templates/*/assets/*` 30 days immutable, `/engine/music/*` 1 year immutable. Other images get the Assets default `max-age=0, must-revalidate`, although Cloudflare's edge still returns `cf-cache-status: HIT`. | REPO + VERIFIED headers |
| Image optimisation | No Cloudflare Images or Polish configuration in the repo. Images are pre-optimised WebP at build time by scripts. | REPO; dashboard settings UNKNOWN |
| Security headers | HSTS (1 year, subdomains), a strict CSP, `X-Frame-Options: DENY`, `nosniff`, `Referrer-Policy` and `Permissions-Policy`, all from `public/_headers` | VERIFIED live |
| Network Error Logging | Cloudflare NEL headers present | VERIFIED live |
| WAF, bot and rate-limit rules in the dashboard | — | UNKNOWN |
| Plan and usage | — | UNKNOWN |
| Environments | One production Worker. There is no separate staging or preview Worker. `/preview/<design>` is a product feature (a design demo), not a deploy environment. Local testing uses `wrangler dev`. | REPO |

**Live evidence that the Worker secrets are present:**
- The Supabase-backed routes `/api/catalogue`, `/sitemap.xml` and `/occasions/wedding` return 200. They are disabled when `SUPABASE_SECRET_KEY` is missing.
- The rate-limited routes work, which needs `RATE_SALT`.

**Summary:** Claude Code here sees **repository configuration and public responses only**. It cannot inspect or manage Cloudflare. Production changes reach Cloudflare only through the GitHub Actions secrets.

## 3. Supabase

| Item | Value | Status |
|---|---|---|
| Project name | `Nyotly` | VERIFIED (Management API) |
| Project reference | `zawgipgklbbeequvgwxw` | VERIFIED |
| Organisation | `Nyotly` (id `zfhqorltfghqoqwbycjg`), **Free plan** | VERIFIED |
| Region | `ap-south-1` (Mumbai) | VERIFIED |
| Status | `ACTIVE_HEALTHY`; created 2026-11-24 | VERIFIED |
| Postgres | 17 (17.12) | VERIFIED |
| API URL | `https://zawgipgklbbeequvgwxw.supabase.co` | VERIFIED |
| API keys present | Legacy `anon` and `service_role`; new `publishable` and `secret` (names and types only) | VERIFIED |
| Keys used by NYOTLY | Worker: the new **secret** key (secret `SUPABASE_SECRET_KEY`). Browser: the **publishable** key in `public/js/supabase-public.js` (public by design; RLS protects data). | REPO |
| Edge Functions | None | VERIFIED |
| Realtime | Not used | VERIFIED |
| Connection method used by AI | Supabase **Management API** (`api.supabase.com`, SQL endpoint) with a founder-provided personal access token found in this session's transcript. No Supabase CLI and no Supabase MCP server. | VERIFIED |
| Migration history | 18 files in `supabase/migrations/`; Supabase's `supabase_migrations.schema_migrations` lists only the first 3. Later migrations were applied with the SQL endpoint. | VERIFIED |

The schema, RLS, storage and auth details are in `NYOTLY_TECHNICAL_HANDOVER.md` §4.

## 4. Environment variables & secrets inventory

| Name | Service | Location | Present? | Verified? |
|---|---|---|---|---|
| `SUPABASE_URL` | Supabase | `wrangler.jsonc` vars (plain) | Yes | Yes (repo and live) |
| `SUPABASE_SECRET_KEY` | Supabase | Cloudflare Worker secret | Yes (inferred) | Indirectly: Supabase routes work live |
| `RATE_SALT` | Internal (IP anonymisation, rate limits) | Cloudflare Worker secret | Yes (inferred) | Indirectly |
| `INDEXNOW_KEY` | IndexNow (Bing/Yandex) | Worker secret or var (optional) | Likely: a key file exists in `public/` | Not verified |
| `GOOGLE_SITE_VERIFICATION` | Google Search Console | Worker secret or var (optional) | UNKNOWN | No |
| `BING_SITE_VERIFICATION` | Bing Webmaster | Worker secret or var (optional) | UNKNOWN | No |
| `CLOUDFLARE_API_TOKEN` | Cloudflare | GitHub Actions secret | Yes (deploys succeeded up to 4 Dec) | Not verified today |
| `CLOUDFLARE_ACCOUNT_ID` | Cloudflare | GitHub Actions secret | Yes (as above) | Not verified today |
| Supabase publishable key | Supabase | `public/js/supabase-public.js` (intentionally public) | Yes | Yes |
| `.dev.vars` (`SUPABASE_SECRET_KEY`, `RATE_SALT`) | Local dev only | Gitignored; created temporarily for testing and deleted after | Not present now | Yes |
| Supabase personal access token | Supabase Management | **In this cloud session's chat transcript** (pasted earlier). Not in the repo. | Yes | Works today. **Should be rotated.** |
| Razorpay key ID and secret, webhook secret | Razorpay | — | **No** | — |
| SMTP / email provider keys | Email | — | **No** (Supabase built-in mailer only) | — |
| Analytics third-party keys | — | — | None (analytics is first-party) | — |

## 5. Connected services & access matrix (from this AI session)

| Service | Connection | Read | Write | Tested | Limitations |
|---|---|---|---|---|---|
| GitHub (`Nyotly/nyotly`) | **Not connected** (today) | No | No | Yes, fails with "not found" | The linked account changed. The local clone is still usable. Ask the owner to link an account with access and add the repo to the environment. |
| GitHub Actions | Configured but not verified | No | No | 4 Dec: yes | Deploys need a push to `main` |
| Cloudflare account / dashboard | **Not connected** | No | No | Yes (`wrangler whoami`) | Only `wrangler.jsonc` and public HTTP visible |
| Cloudflare Worker (live site) | Partially accessible | Public HTTP only | Only through GitHub deploy | Yes | — |
| Domain & DNS | Partially accessible | Public DNS only | No | Yes | Zone settings UNKNOWN |
| Supabase database | **Connected and verified** | Yes (SQL) | Yes (SQL); not used in this inspection | Yes | Depends on one personal token |
| Supabase Storage | Connected and verified (through SQL metadata) | Yes | Possible; not tested | Partly | — |
| Supabase Auth config | Connected and verified | Yes | Possible; not tested | Yes | — |
| Razorpay | **Not connected** | — | — | — | Not integrated in code |
| Email (SMTP) | **Not connected** | — | — | Auth config shows no SMTP host | Support address `support@nyotly.com` is used through `mailto:` links; its mailbox and provider are UNKNOWN |
| First-party analytics | Connected and verified (database tables) | Yes | — | Yes | — |
| Cloudflare Web Analytics | Unknown | — | — | The CSP allows it, but no beacon script was found in the homepage HTML | Dashboard setting UNKNOWN |
| Google Search Console / Bing | Google: domain verified via Cloudflare DNS, sitemap submitted (Dec 2026); Bing: optional | — | — | — | Owner-operated. Sitemap at `https://nyotly.com/sitemap.xml` (36 URLs). |
| Metricool (social media) | An MCP connector is listed in this session | Not used | Not used | No | Unrelated to the codebase |
