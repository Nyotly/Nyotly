# NYOTLY — product and marketing context

Read by the marketing skills (seo-audit, schema, ai-seo, site-architecture, cro, analytics, attribution). Facts only. Do not add claims the owner has not approved (see `docs/BRAND.md`).

- **Product:** interactive invitation websites for Indian celebrations at nyotly.com. Each design has:
  - a cinematic opening (seal, doors, envelope, curtain);
  - the invitation;
  - countdown, events, venue and map, gallery, family, RSVP and music;
  - a private owner link to edit, share and see RSVPs.
- **Only active product:** Interactive Invitation Websites. Other products in the database are inactive. Never reactivate or delete them.
- **Occasions with live designs:** wedding, birthday, housewarming (griha pravesh), puja, baby celebration.
- **Price:**
  - each design's `catalogue.price` (₹499 standard);
  - a temporary site-wide override may be active (`PRICE_OVERRIDE` in `public/engine/templates/registry.js`);
  - INR only, paid through Razorpay.
- **Audience:** families in India and the Indian diaspora who share invitations on WhatsApp and phones.
- **Name and taglines:**
  - **NYOTLY** (always capitals in text). "Nyota" is न्योता, an invitation.
  - *WHERE INVITATIONS BECOME CELEBRATIONS*; Hindi *जहाँ आमंत्रण बने उत्सव*.
  - Never call it Swahili or "star".
- **Demo couple:** Amit & Janaki.
- **Never:** fake reviews, testimonials, statistics, customer counts, awards or prices.
- **Analytics:** first-party only (Supabase, via the Worker; see `docs/ANALYTICS.md`):
  - no Google Analytics, Tag Manager or ad pixels;
  - IP location is approximate; no raw IPs; no session recording;
  - UTM parameters are captured by our own analytics.
- **SEO notes:** `src/seo.ts`, `docs/SEO_AUDIT.md`, `docs/SEARCH_ENGINE_SETUP.md`.
