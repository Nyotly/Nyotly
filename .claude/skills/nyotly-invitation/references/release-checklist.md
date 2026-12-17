# Release checklist: run every item before showing the owner

Report each item as pass, fail (with a fix) or not checked (with the reason). Never mark an item passed without checking it.

## Content and truth
- [ ] Demo content is Amit & Janaki (or the occasion's single name), with real-looking but clearly demo details.
- [ ] Every `catalogue.features` item is visible in the design; the price comes from config, not hardcoded copy.
- [ ] No placeholder or lorem text, no invented claims.
- [ ] Hindi and Sanskrit text is correct, and marked `lang="hi"` or `lang="sa"`.

## Layout (Playwright, `/preview/<id>` and `/preview/<id>?open`)
- [ ] 360×740, 375×812, 390×844, 430×932: no horizontal overflow (`scrollWidth === innerWidth`), nothing clipped, tap targets ≥ 44 px.
- [ ] 768×1024 (tablet), 1280×720, 1440×900: a composed desktop layout, with no stretched phone strip.
- [ ] Long names (e.g. "Venkatalakshmi & Bhuvaneshwaran") fit on the cover and in the RSVP.

## Opening
- [ ] Tap, Enter and Space open it; Skip and Escape work; music starts on the opening gesture only.
- [ ] Reduced motion: opens immediately, with no ambient loops.
- [ ] No names visible before opening.

## Performance (Chrome DevTools MCP: `performance_start_trace` with CPU 4× and Slow 4G emulation)
- [ ] LCP ≤ 2.5 s on the cover (after opening), CLS < 0.05, no long tasks > 200 ms during the opening.
- [ ] First load (closed card) on phone ≤ 1.5 MB transferred; all images WebP with `-800` phone variants.
- [ ] `lighthouse_audit`: performance, accessibility, best practices ≥ 90 on mobile.

## Accessibility (axe-core via Playwright, WCAG 2 A/AA)
- [ ] No serious or critical violations. Text contrast ≥ 4.5:1 over artwork (add scrims where needed).
- [ ] All decorative images `alt=""`; meaningful images described; focus visible.

## Design review
- [ ] `impeccable critique` on cover, opening and one inner section: P0/P1 issues fixed.
- [ ] Owner rules re-read (top of SKILL.md).

## Hand-off
- [ ] Screenshots at phone and desktop sizes sent to the owner, with the `/preview/<id>` link and a plain-language summary.
- [ ] Waiting for **"Make it live"**. Nothing is published before it.
