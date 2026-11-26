# NYOTLY — SEO & AI Search Audit (Phase 1)

Audited 26 Nov 2026 against the live site (raw HTML as Googlebot receives it, HTTP responses, sitemap, robots.txt) and the repository.

## How the site is built (verified)
- **Cloudflare Worker** (`src/worker.ts`) in front of **static HTML** (`public/`). No React/Next.js. Pages are plain HTML; most product content is then drawn by browser JavaScript (`public/js/*.js`, `public/engine/*`).
- The Worker already rewrites HTML on the edge (HTMLRewriter): shared header/footer, site data, per-occasion title/description/canonical/H1 (`src/catalogue.ts → seo()`), invitation titles. **This is the right place to server-render SEO content — no new framework needed.**
- Data: Supabase (templates, occasions, categories, traditions) cached at the edge; designs defined in code (`public/engine/templates/*`).
- Domain: `http://`, `www.` → **301 → https://nyotly.com** ✔. HSTS ✔. Cloudflare Web Analytics only; **no Search Console / Bing verification, no GA4**.

## 1 · Critical problems
| # | Problem | Evidence |
|---|---|---|
| C1 | **Design (product) pages send almost nothing to crawlers.** Title "Invitation design · NYOTLY", generic description, **no H1, no canonical, no price, no structured data**, ~0 unique words in raw HTML. | `/invitations/mithila-wedding-001` raw HTML |
| C2 | **Explore and occasion pages are empty until JavaScript runs.** Raw HTML has the heading only; the designs, links and text are injected later (~150 words, all shared header/footer). | `/invitations`, `/occasions/wedding` |
| C3 | **Sitemap lists 164 URLs, ~140 of them thin or wrong**: 120+ occasion/tradition sub-pages with no designs and one generic sentence (e.g. `rehearsal-dinner`, `bachelor-party`), 6 `/preview/` pages (JavaScript-only demo shells, 12 words) and `/hub` (a personal device page). | `sitemap.xml` |
| C4 | **Private invitation pages are only "Disallow"ed in robots.txt, not noindexed.** A blocked URL can still appear in Google (URL only) if linked anywhere — e.g. a guest link shared publicly. Customer invitations need an explicit `noindex`, and crawlers must be allowed to see it. | `/i/*`: robots `Disallow`, no `X-Robots-Tag` |
| C5 | **Layout shift (CLS) 0.5–0.75 on mobile** on Explore, design and occasion pages, because content arrives after load ("good" is < 0.1). Fixing C1/C2 with server-rendered HTML fixes this too. | Lab: `/invitations` 0.55, design page 0.75, occasions 0.51 |

## 2 · High priority
- H1 No `WebSite`, `BreadcrumbList` or `Product`/`Offer` structured data (homepage has `Organization` + `FAQPage` ✔).
- H2 `/index.html` and trailing-slash URLs redirect with **307** (temporary); `?format=video` with **302**. Should be **301** (permanent).
- H3 Missing pages return a **blank 404** (no title, no links back). Needs a helpful 404 page (still status 404).
- H4 Social image is the logo for every page (`og:image` = logo.png). Design pages should share their actual design image.
- H5 Homepage description mentions "engagements" — not a launch category. Copy should only describe live occasions.
- H6 `/invitations?occasion=wedding` duplicates `/invitations` (same title, canonical to `/invitations` ✔ — correct consolidation, but the **real landing page for "wedding invitations" should be `/occasions/wedding`**, which today is thin).
- H7 No `llms.txt`; AI crawlers are allowed by `User-agent: *` but there is **no explicit policy** for OAI-SearchBot / GPTBot (needs your decision, see below).

## 3 · Medium priority
- M1 Image alt text: 21 decorative images correctly use `alt=""`; product images drawn by JS have alts. Server-rendered design images need descriptive alts.
- M2 `/finder` has an empty second `<h1>` in raw HTML; build/manage/preview pages show a `<noscript>` H1 (harmless — those are noindexed or will be).
- M3 Occasion page H1s render `&amp;` literally in some places (escaped twice) — cosmetic.
- M4 Homepage LCP 2.6 s on throttled 4G mobile (lab) — within "good" (≤ 2.5 s is the target; borderline). Hero artwork can be preloaded more precisely.
- M5 Internal links to occasion and design pages exist only after JavaScript in several places.

## 4 · Already correct
HTTPS + single host (301s), HSTS, unique titles/descriptions on the content pages (home, pricing, about, help, contact, legal pages), self-canonicals on those pages, one H1 per content page, `noindex` on `/build`, `/manage`, `/admin`, `/lab`, robots blocks `/api/`, sitemap auto-generated from the live catalogue (needs pruning, not rebuilding), inactive products redirect away and are absent from the sitemap, real 404 status for unknown pages, `Organization` + `FAQPage` JSON-LD on the homepage, image width/height set (no shift from images themselves), WebP artwork with responsive sizes, Pricing/Help/Terms/Privacy/Refund/Delivery pages with real content.

## 5 · Must not be indexed
| URL | Why | Fix |
|---|---|---|
| `/i/<slug>` | customers' private invitations (names, dates, venues) | `X-Robots-Tag: noindex, nofollow` + allow crawling so the tag is seen; never in sitemap |
| `/preview/<design>` | demo shell, JavaScript only, duplicates the design page | `noindex`; remove from sitemap; design page links to it |
| `/build`, `/manage` (owner token in `#`) | private editing | already `noindex`; add header too |
| `/hub` | personal, per-device | `noindex`, remove from sitemap |
| `/admin`, `/lab/*`, `/api/*` | internal | keep `noindex` / disallow |
| `/invitations?q=…`, `?occasion=…`, `?format=…` | filter/search duplicates | canonical to the clean page (already) |
| `/finder?…` (answers in URL) | personal result states | canonical `/finder` (already) |
| 120+ thin sub-occasion pages | no designs, one sentence | `noindex, follow` until they have designs and real content; out of sitemap |

## 6 · Recommended architecture (no URL changes needed)
- `/` — brand + "digital invitation website" (general intent).
- `/invitations` — all designs (server-rendered cards with links, name, occasion, price).
- `/occasions/wedding`, `/birthday`, `/housewarming`, `/puja`, `/baby` — **the five landing pages** for each occasion's keywords: intro, how it works, real designs, features, FAQ, links to guides. Only categories with live designs are promoted; puja/baby stay `noindex` until a design exists (no thin pages).
- `/invitations/<design>` — product pages: name, occasion, original description, real screenshots, features, ₹ price, Preview + Buy, `Product` + `Offer` (INR, InStock) + `BreadcrumbList`.
- `/guides/<slug>` — future editorial guides (only when written and reviewed).
- Trust pages as today: `/about` (what NYOTLY is, who operates it), `/pricing`, `/help`, `/contact`, policies.

## Keyword → page map (intent-based)
Search-volume tools are not available from this environment, so volumes are **not** claimed. Groups are mapped by intent to avoid cannibalisation; validate with Search Console data after launch.
| Intent group | Examples | Target page |
|---|---|---|
| General / brand | digital invitation website, online invitation maker, interactive digital invitations | `/` |
| Browse designs | digital invitation designs, invitation templates online | `/invitations` |
| Wedding | digital wedding invitation, wedding invitation website, Indian digital wedding invitation, wedding invitation with RSVP / music | `/occasions/wedding` |
| Specific wedding style | Mithila / Madhubani wedding invitation, temple wedding invitation | `/invitations/mithila-wedding-001`, `/invitations/temple-dawn-wedding-001` |
| Birthday | digital birthday invitation, online birthday invitation maker, birthday invitation website | `/occasions/birthday` |
| Housewarming | Griha Pravesh invitation online, digital housewarming invitation | `/occasions/housewarming` |
| Puja, baby | puja invitation online, baby shower invitation | category pages — **held back (noindex) until designs exist** |
| How-to / wording | how to make a digital wedding invitation, Griha Pravesh invitation wording | future `/guides/*` |

## Decisions needed from the owner
1. **GPTBot** (OpenAI model training) — allow or block? (OAI-SearchBot for ChatGPT Search will be allowed either way.)
2. **Who operates NYOTLY** — legal/business name and city to state on About and in `Organization` data (only if you want it public).
3. **Guides** — I will draft the 7 guides for your review; nothing is published until you approve the text.

---

# Implementation results (Phases 2–12) — 26 Nov 2026, verified on the live site

## Before → after
| Check | Before | After |
|---|---|---|
| Design (product) pages in raw HTML | generic title, no H1/canonical/price | unique title, H1, description, features, ₹ price, image, Preview + Buy links, canonical |
| Explore / occasion pages in raw HTML | ~150 words, designs added by JS | design cards with links in HTML; wedding/birthday/housewarming have ~250 words of original content |
| Sitemap | 164 URLs, ~140 thin/private | 23 canonical, indexable URLs; regenerated from the live catalogue on every request (cached 5 min) |
| Private pages (`/i/`, `/preview/`, `/build`, `/manage`, `/hub`) | robots Disallow only (or nothing) | `X-Robots-Tag: noindex` (crawlable so the tag is seen) and never in the sitemap |
| Thin pages (120+ sub-occasions, puja, baby until designs exist) | indexable | `noindex, follow`; automatically indexable once a category has live designs and content |
| Structured data | Organization, FAQPage (home) | + WebSite (home), Product/Offer INR InStock + BreadcrumbList (designs), BreadcrumbList + ItemList (Explore), BreadcrumbList (occasions). No ratings/reviews. |
| Redirects | 307/302 | 301 for `/index.html`, `*.html`, trailing slash, retired `?format=` |
| 404 | blank | helpful page, status 404, noindex |
| robots.txt | `*` only, `/i/` disallowed | explicit Googlebot, Bingbot, OAI-SearchBot, GPTBot (allowed); `/api/`, `/lab/` disallowed |
| llms.txt | none | generated from the live catalogue: what NYOTLY is, price, how it works, support, every live design |
| CLS (mobile lab, 4G, 4× CPU) | Explore 0.55 · design 0.75 · wedding 0.51 | Explore 0.045 · design 0.022 · wedding 0.052 |
| LCP (same lab) | home 2.63 s · design 2.94 s · wedding 2.88 s | home 2.68 s · design 2.62 s · wedding 2.48 s · Explore 1.28 s |

## Validation (live): 59/59
All 23 sitemap URLs: 200, indexable, self-canonical, exactly one H1, unique titles and descriptions; Product JSON-LD complete with the visible ₹ price; breadcrumbs valid; 37 internal links in server HTML resolve; 8 private/thin URL types noindexed and absent from the sitemap; robots allows Googlebot, Bingbot, OAI-SearchBot and GPTBot to fetch pages, CSS, JS and images, and blocks `/api/`; llms.txt served; redirects 301; unknown pages and unknown designs 404. Existing features re-tested: Explore (21/21), names on cards (12/12), guided builder end-to-end (12/12), homepage links (41/41), Mithila edge cases (20/20).

## Files
`src/seo.ts` (new), `src/worker.ts`, `src/catalogue.ts`, `public/robots.txt`, `public/404.html` (new), `public/index.html`, `public/about.html`, `public/finder.html`, `public/js/design.js`, `public/site.css`, `public/explore.css`, `docs/SEO_AUDIT.md`, `docs/SEARCH_ENGINE_SETUP.md` (new), `docs/guides/DRAFTS.md` (new, not published). No database changes, no new libraries.

## Remaining
1. Search Console / Bing verification needs the owner (DNS TXT record) — steps in `docs/SEARCH_ENGINE_SETUP.md`.
2. Guides: 7 drafts awaiting approval; publish as `/guides/*` with Article data once approved.
3. Homepage LCP ~2.7 s on throttled 4G (lab) — around the 2.5 s target; the hero artwork could be lightened further without visible loss.
4. Share images are the design covers (WebP). Most platforms accept WebP; a 1200×630 JPG per design would be safest for every app.
5. Keyword volumes not measured (no tool access here) — confirm with Search Console data after 4–8 weeks.
6. Puja and baby category pages stay out of search until they have real designs.
