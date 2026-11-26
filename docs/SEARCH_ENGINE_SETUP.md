# Search Console, Bing Webmaster Tools & IndexNow — owner steps

No passwords, tokens or keys are ever pasted into chat or committed. Verification values are public meta-tag tokens and are stored as Worker **variables** in Cloudflare.

## Google Search Console (recommended: Domain property via DNS — covers http/https/www)
1. Go to search.google.com/search-console → Add property → **Domain** → enter `nyotly.com`.
2. Google shows a TXT record. In Cloudflare → nyotly.com → DNS → Add record → Type **TXT**, Name `@`, Content = the value Google shows → Save.
3. Back in Search Console press **Verify** (DNS can take a few minutes).
4. Sitemaps → submit `https://nyotly.com/sitemap.xml`.
5. URL inspection → test `https://nyotly.com/invitations/mithila-wedding-001` → "Request indexing" for the main pages.
*Alternative (HTML tag):* choose "URL prefix", copy only the `content="…"` value of the meta tag, then Cloudflare → Workers → nyotly → Settings → Variables → add `GOOGLE_SITE_VERIFICATION` = that value. The site adds the tag to the homepage automatically.

## Bing Webmaster Tools
1. bing.com/webmasters → sign in → **Import from Google Search Console** (fastest, after step above) — or add the site manually.
2. Manual: choose the meta-tag method, copy the `content` value, add Worker variable `BING_SITE_VERIFICATION`.
3. Submit the sitemap `https://nyotly.com/sitemap.xml`.

## IndexNow (Bing, Yandex and others; optional)
1. Create a random key (32 letters/numbers) — e.g. from bing.com/indexnow "Generate API key".
2. Add Worker variable `INDEXNOW_KEY` = the key. The site then serves `https://nyotly.com/<key>.txt` automatically.
3. Ask Claude to add automatic pings when a design is published (not enabled until the key exists).

## Google Analytics 4
Not installed. Cloudflare Web Analytics (privacy-friendly, no cookies) is already active. Add GA4 only if you want it — it would require a cookie notice update in the Privacy Policy.
