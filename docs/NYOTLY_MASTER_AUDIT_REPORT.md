# NYOTLY master audit report (December 2026)

Measured with Lighthouse 13.0.1 (lab), axe 4.10 (WCAG A/AA), Playwright at 360, 390 and 1440 px, 16 server tests, and one independent review by a separate agent that did not do the work. Lab numbers vary by several points between runs. There is no field data (real-visitor INP or Core Web Vitals): **Not Verified**.

## A. Scorecard
"After" scores come from the independent reviewer, except where noted. "Not scored" means no starting score was recorded, so no improvement is claimed.

| Area | Before | After | Evidence |
|---|---|---|---|
| Technical SEO | 84 | 90 | 110 sitemap pages: all 200, one H1, correct canonical, valid structured data |
| Content SEO | 69 | 80 | Clear titles, occasion hub, occasion wording; some category text is still thin |
| Brand discoverability | 40 | Not Verified | Organization markup is good; rankings were not checked |
| Website performance (mean phone Lighthouse, 14 pages) | 82 | 91 | Table C. The reviewer, using their own throttling, scored performance 72 |
| Website speed (phone LCP of 2.5 s or less) | 0 of 14 pages | 6 of 14 pages | Table C |
| UI design | Not scored | 84 | Reviewer |
| Premium perception | Not scored | 85 | Reviewer |
| User experience | 68 | 80 | Reviewer |
| User psychology | Not scored | 74 | No real customer proof yet |
| Conversion | 64 | 74 | No conversion data exists; a judgement, not a measurement |
| Wedding dashboard | 70 | 78 (provisional) | The reviewer saw code and the signed-out screen; signed-in screens were tested with sample data |
| Mobile experience | 69 | 79 | No overflow, layout jumps near zero |
| Security and reliability | 58 | 85 | The order-access hole is closed; the second-payment gap was fixed after this score |
| Architecture and code | Not scored | 73 | Repeated preload code; shrunk files are not tested in the deploy pipeline |
| **Overall (areas scored both times, brief's weights)** | **71** | **82** | Technical, content, performance, dashboard, UX and conversion 10 each; mobile and security 5 each |

## B. What was fixed
| Severity | Issue and cause | Fix | Files | Test |
|---|---|---|---|---|
| Critical | An order made with someone else's mobile number could open that person's invitations, because access went by mobile number alone | Access needs an Order ID proven in that session; a customer with two orders adds the second one once | src/platform.ts, migration 36 | Server tests (the old code fails them) |
| High | A payment could be missed if the buyer closed the tab and the webhook failed | Razorpay is checked every 15 minutes; the webhook asks for a retry | src/payments.ts | Server tests with a simulated Razorpay |
| High | Lists stopped at 1,000 rows | Complete paged reads | src/workspace.ts | Test with 2,300 guests |
| High | A weak connection signed hosts out | Offline screen with retry | public/my/app.js | Browser test, sample data |
| Medium | Every guest downloaded the code of all designs | Only the invitation's own design loads | public/engine/guest.js, templates/setup.js | All 48 design folders and 3 demo invitations opened on the live site |
| Medium | A second payment for a paid invitation could be captured (independent review) | It is not captured | src/payments.ts | New server test |
| Medium | False text: "Sound is off by default" (independent review) | Corrected | public/help.html | Read |
| Medium | Pages jumped while loading | Space reserved, header drawn by the server | invitations, create, occasions, journal | Layout shift 0 to 0.007 |
| Medium | Visitors waited 2 to 3 s when the saved catalogue expired | Saved copy shown (at most 30 minutes old), refreshed behind the scenes; checkout and the builder read current prices | src/catalogue.ts, src/journal.ts | Live timing |
| Medium | Previews in the builder were not accurate | Real phone-sized page | public/engine/editor.js, book.js | 7 designs checked |
| Low | Faint gold text, wrong opening descriptions, unreadable ₹499, colliding labels, unknown preview links returning 200 | Fixed | site.css, design configs, pricing.html, worker.ts | axe, screenshots |

## C. Performance (lab, live site)
| Page | Score | LCP (s) | FCP (s) | CLS | Transfer (KB) |
|---|---|---|---|---|---|
| Phone: home | 73 → 88 | 4.97 → 3.59 | 3.01 → 1.91 | 0 → 0 | 3451 → 1912 |
| about | 77 → 80 | 4.59 → 4.26 | 3.31 → 3.04 | .005 → 0 | 895 → 812 |
| article | 84 → 88 | 3.70 → 3.19 | 2.81 → 1.86 | .047 → 0 | 551 → 523 |
| christmas | 86 → 91 | 3.42 → 2.93 | 2.97 → 2.61 | .002 → 0 | 506 → 478 |
| create | 74 → 97 | 6.08 → 1.75 | 2.73 → 1.30 | .001 → 0 | 973 → 889 |
| features | 90 → 95 | 3.08 → 2.13 | 2.69 → 1.71 | .002 → 0 | 395 → 368 |
| finder | 87 → 98 | 3.34 → 2.20 | 2.86 → 1.74 | .002 → .001 | 610 → 522 |
| hub | 88 → 99 | 3.23 → 2.04 | 2.69 → 1.66 | .007 → 0 | 444 → 360 |
| invitations | 85 → 84 | 3.68 → 3.05 | 2.83 → 1.70 | .006 → .005 | 1360 → 1696 |
| design page | 75 → 92 | 5.16 → 3.09 | 3.07 → 1.91 | 0 → 0 | 640 → 814 |
| my-invitations | 87 → 98 | 3.53 → 1.87 | 2.51 → 1.85 | .009 → 0 | 339 → 132 |
| wedding | 79 → 91 | 4.13 → 3.30 | 3.02 → 1.94 | 0 → 0 | 832 → 863 |
| invitation preview | 71 → 76 | 7.96 → 7.44 | 1.63 → 1.29 | .002 → 0 | 1859 → 1675 |
| pricing | 89 → 98 | 3.11 → 1.76 | 2.69 → 1.24 | .008 → 0 | 425 → 340 |
| Desktop: home | 96 → 93 | 1.29 → 0.95 | 0.86 → 0.67 | 0 → 0 | 1905 → 1257 |
| Desktop: invitations | 90 → 99 | 0.98 → 0.80 | 0.81 → 0.60 | .180 → .001 | 1439 → 1697 |
| Desktop: design page | 98 → 99 | 1.02 → 0.83 | 0.80 → 0.62 | .001 → 0 | 696 → 814 |

Three rows got heavier or scored lower. The invitations page now shows 47 designs instead of 31, design pages gained a "More designs" section, and desktop home dropped 3 points. Phone LCP is still above the 2.5 s target on 8 of 14 pages; the invitation preview is the slowest because of its large artwork. The small fixes made after the independent review were not re-measured with Lighthouse.

Phone JavaScript and images for the main pages (KB): home JS 214 → 234, images 3068 → 1522; invitations 154 → 178, 1032 → 1352; preview 294 → 114, 1086 → 1086; my-invitations 39 → 39, 222 → 4. First-byte time varies too much between runs to compare.

## D. SEO before and after
Home, occasion and design titles are now specific and short enough to show in full. /occasions links to every live occasion without JavaScript. All 47 live designs have their own share picture. Christmas and New Year have structured data. /design, /journal and /guide redirect. The FAQ data matches the visible FAQ. **No ranking claim is made**, including for Google reading "NYOTLY" as "Notly".

## E. Wedding dashboard
Tested in a browser with sample data (250 guests): guest list with search, filters and sorting; spreadsheet import; phone replies recorded by the host; replies per function; event-day check-in by pass link; offline handling. Not re-tested in this audit: helpers, messages, tables, memories, version history. Not built: automatic RSVP notifications, a screen for planned reminders.

## F. GitHub and deployment
Repository Nyotly/Nyotly. Work branch `claude/modest-ptolemy-db46vd`, deployed from `main` by GitHub Actions to Cloudflare. Releases: 72004ca, c0e3edb, 76606a5, 9ea48c4, d1fd162, daafdbe, and the commit that adds this report. Rollback: `git revert` the release commit and push to `main`. The two database migrations (36 and 37) only add to the database; an older Worker keeps running with them.

## G. Executive questions
1. **Is it safe for customers' data?** The one critical hole found is closed and tested. This was not a full penetration test.
2. **Can a payment be lost?** Three separate checks now guard against it. No real payment was made in this audit.
3. **Is it fast on phones?** Much faster, but 8 of 14 pages still miss the 2.5 s target.
4. **Does it look premium?** The reviewer gave 85.
5. **Is it easy to buy?** Yes on paper; there is no conversion data yet to prove it.
6. **Can hosts manage a big wedding?** Tested with 250 sample guests in the browser and 2,300 on the server.
7. **Will Google rank it higher?** Unknown. The groundwork is in place.
8. **What limits it now?** No real customer reviews, few brand mentions elsewhere, and no testing on real devices.

## Still open
- Owner tests: one real payment, a Mithila Jodi member price, an iPhone, Safari and Firefox.
- Owner to confirm: the logo shows ®. If the mark is not registered in India, it should be ™.
- Phone LCP on home, about, article, christmas, invitations, design, wedding and preview pages.
- One member can still get the discount more than once by starting several unpaid orders first (₹200 each).
- Long-term caching with versioned file names; testing the shrunk files in the deploy pipeline; less repetition in `openingPreloads`.
- Suggestions only: a button in the home hero (removed earlier at the owner's request), sign-in lasting longer than 24 hours, one name for My Hub / My Invites / My Invitations.

## Verdict
**Ready for controlled launch.** It becomes ready for public launch once one real payment and one real iPhone have been tested.
