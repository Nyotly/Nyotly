# NYOTLY Claude Code skills

Installed 17 Dec 2026 with the owner's approval. These skills are instructions for Claude Code. They live only in `.claude/` and are **never deployed** to nyotly.com.

**Updating:**
- Copy the newer folder from the same upstream repository.
- Record the new commit below.
- Review its scripts before committing.
- Never run `npx skills` (it sends usage data by default).

## Our own
| Skill | Purpose |
|---|---|
| `nyotly-invitation` | NYOTLY's invitation playbook: owner rules, engine map, motion grammar, artwork pipeline, release checklist. Improve it with `skill-creator`. |

## Third-party (pinned copies)
| Skills | Upstream | Commit | Licence |
|---|---|---|---|
| `impeccable` (design critique, audit, polish, typeset, layout, adapt, animate…) | https://github.com/pbakaus/impeccable | `71fe3b3` (skill v4.13.16, engine 0.1.51) | Apache-2.0 (+ NOTICE.md) |
| `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-performance` | https://github.com/greensock/gsap-skills | `aed9cfd` | MIT |
| `skill-creator`, `webapp-testing` | https://github.com/anthropics/skills | `c82f95b` | Apache-2.0 |
| `cloudflare`, `workers-best-practices`, `workers-development`, `wrangler`, `web-perf`, `workers-profiling` | https://github.com/cloudflare/skills | `632f781` | Apache-2.0 |
| `supabase`, `supabase-postgres-best-practices` | https://github.com/supabase/agent-skills | `c9be0e9` | MIT |
| `seo-audit`, `schema`, `ai-seo`, `site-architecture`, `cro`, `analytics`, `attribution` | https://github.com/coreyhaines31/marketingskills | `90606af` | MIT |
| `threejs-*` (12 skills; React Three Fiber left out) | https://github.com/cloudai-x/threejs-skills | `0e18186` | MIT |

Each folder keeps its upstream licence file.

**Left out on purpose:**
- the GSAP React/Vue skills and React Three Fiber, because NYOTLY uses no framework;
- marketing `conversion-tracking`, which is built on Google Tag Manager and ad pixels, while NYOTLY uses its own first-party analytics.

## Project settings that go with them
- **Impeccable:**
  - `.impeccable/config.json` turns telemetry off and allow-lists brand fonts (Instrument Serif, Manrope, Cormorant Garamond, Playfair Display) for the generic-font rule.
  - Its automatic edit hook is **not** installed.
  - It downloads its engine from GitHub releases on first use, verified by checksum.
- **Chrome DevTools MCP:** `.mcp.json` pins `chrome-devtools-mcp@1.17.0`, headless and isolated, with usage statistics and CrUX lookups off (so private invitation URLs are never sent to Google). It uses `$CHROME_PATH`, or the session's Chrome for Testing at `/opt/pw-browsers/chromium`.
- **Tools used on demand** (nothing is added to `package.json`):

  | Tool | Version and use |
  |---|---|
  | axe-core | `@axe-core/playwright@4.14.1`, accessibility scans |
  | sharp | `sharp@0.35.6`, image conversion |
  | SVGO | `svgo@4.1.0`, SVG optimisation |

  Playwright and Chromium come preinstalled in Claude Code cloud sessions.
- **Marketing skills** read `.claude/product-marketing.md` for NYOTLY context.
