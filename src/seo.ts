// NYOTLY SEO: server-rendered content for crawlers (and a faster, stable first paint for people), structured data, llms.txt.
// Everything here is generated from the live catalogue (database: what is published) + the design definitions (code).
// Facts only: real names, real prices (INR), real features. No reviews, ratings or claims are generated.
import { index } from '../public/engine/templates/index.js';
import { categoryOf, labelOf, tagOf } from '../public/engine/occasions.js';
import type { Catalogue } from './catalogue';
import { extraOf, extraMeta, extraHTML } from './design-seo';

export const SITE = 'https://nyotly.com';
const BY_ID = new Map((index as any[]).map(d => [d.id, d]));
const label = labelOf;
export const esc = (s: unknown) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const ld = (o: unknown) => `<script type="application/ld+json">${JSON.stringify(o).replace(/</g, '\\u003c')}</script>`;

export interface Design { id: string; name: string; occasion: string; category: string; occasionLabel: string; tag: string; style: string; summary: string; opens?: string; features: string[]; kind: string; for: string[]; price: number; cover: string; phone: string; url: string; previewUrl: string; buyUrl: string; opening?: string }

/** Published designs of an active product that exist in code, in admin order. */
export function liveDesigns(c: Catalogue): Design[] {
  const active = new Set(c.products.filter(p => p.status === 'active').map(p => p.id));
  return c.templates.filter(t => t.status === 'published' && active.has(t.product)).sort((a, b) => a.sort - b.sort).map(t => {
    const k = BY_ID.get(t.id); if (!k) return null;
    return { id: t.id, name: k.name, occasion: k.occasion, category: categoryOf(k.occasion), occasionLabel: label(k.occasion), tag: tagOf(k), kind: k.titleSuffix || '', for: k.for || [], style: k.style || '',
      summary: k.summary || '', features: k.features || [], price: t.price || k.price || 499, cover: k.cover, phone: `/img/designs/${t.id}-phone`, opening: k.opening || '', opens: k.opens || '',
      url: `${SITE}/invitations/${t.id}`, previewUrl: `/preview/${t.id}`, buyUrl: `/build#new=${t.id}` } as Design;
  }).filter(Boolean) as Design[];
}

/* ───────── shared structured data ───────── */
export const ORG = { '@type': 'Organization', '@id': `${SITE}/#org`, name: 'NYOTLY', alternateName: ['Nyotly', 'NYOTLY Invitations'], url: SITE, logo: `${SITE}/icon-512.png`, slogan: 'Where Invitations Become Celebrations',
  email: 'support@nyotly.com', contactPoint: { '@type': 'ContactPoint', contactType: 'customer support', email: 'support@nyotly.com', availableLanguage: ['English', 'Hindi'], areaServed: 'IN' },
  description: 'NYOTLY makes digital invitations for Indian celebrations — interactive invitation websites, free PDF invitations and video invitations — for weddings, birthdays, Griha Pravesh, pujas and baby ceremonies. The name comes from न्योता (nyota), the Hindi word for an invitation.',
  founder: [{ '@type': 'Person', '@id': `${SITE}/about#janaki-jha`, name: 'Janaki Jha' }],
  knowsAbout: ['Digital invitations', 'Custom invitation design', 'Wedding card design', 'Indian wedding invitations', 'Wedding invitation websites', 'Griha Pravesh invitations', 'Birthday invitations', 'Puja invitations', 'RSVP management'],
  sameAs: ['https://www.instagram.com/nyotly/', 'https://www.facebook.com/TheNyotly', 'https://www.youtube.com/@Nyotlyofficial'] };
export const WEBSITE = { '@type': 'WebSite', '@id': `${SITE}/#website`, name: 'NYOTLY', alternateName: ['Nyotly', 'nyotly.com'], url: SITE, inLanguage: 'en-IN', publisher: { '@id': `${SITE}/#org` } };
export const breadcrumbs = (items: [string, string][]) => ({ '@type': 'BreadcrumbList', itemListElement: items.map(([name, url], i) => ({ '@type': 'ListItem', position: i + 1, name, item: url.startsWith('http') ? url : SITE + url })) });
export const graph = (...nodes: unknown[]) => ld({ '@context': 'https://schema.org', '@graph': nodes });

/* ───────── design (product) page ───────── */
/** "Safar Birthday Invitation", "Mithila Wedding Invitation": the name with its occasion, never the same word twice */
const cap = (s: string) => s.replace(/^./, x => x.toUpperCase()).replace(/ invitation$/, ' Invitation');
const kindOf = (d: Design) => { const x = extraOf(d); if (x) return x.kind; if (d.kind) return cap(d.kind); const k = d.occasionLabel; return d.name.toLowerCase().includes(k.split(' ')[0].toLowerCase()) ? 'Invitation' : `${k} Invitation`; };
export const fullName = (d: Design) => `${d.name} ${kindOf(d)}`;
/** Shortens at a word, never in the middle of one. */
export const cut = (s: string, n: number) => { const t = s.replace(/\s+/g, ' ').trim(); return t.length <= n ? t : t.slice(0, n - 1).replace(/[\s,;:.–—-]+\S*$/, '') + '…'; };
export function designMeta(d: Design) {
  const full = `${fullName(d)} · ₹${d.price} · NYOTLY`, title = full.length <= 65 ? full : `${fullName(d)} · NYOTLY`;   // the price goes first when a title is too long to show whole
  const description = `${cut(d.summary, 122)} Free demo, ₹${d.price}.`;
  return { title, description, ...extraMeta(d), canonical: d.url, image: `${SITE}/img/og/${d.id}.jpg` };
}
export function designHTML(d: Design, more: Design[] = [], suits: string[] = [], inside = ''): string {
  return `<div class="detail">
  <div class="detail-media"><img src="${esc(d.cover)}.webp" srcset="${esc(d.cover)}-400.webp 400w, ${esc(d.cover)}.webp 800w" sizes="(min-width:900px) 480px, 92vw" alt="${esc(extraOf(d)?.alt || `${d.name} — ${d.tag} invitation design`)}" width="800" height="1000" fetchpriority="high"><figure class="detail-inside"><img src="${esc(d.phone)}-400.webp" alt="${esc(`Inside the ${d.name} invitation, as guests see it on a phone`)}" width="400" height="866" loading="lazy"><figcaption>Inside, on a guest’s phone</figcaption></figure></div>
  <div class="detail-copy">
    <p class="meta">${esc(d.tag)} · ${esc(d.style)}</p>
    <h1>${esc(d.name)} <span class="detail-kind">${esc(kindOf(d))}</span></h1>
    <p class="summary">${esc(d.summary)}</p>
    ${d.features.length ? `<ul class="feat-list">${d.features.map(f => `<li>${esc(f)}</li>`).join('')}</ul>` : ''}
    ${suits.length ? `<p class="detail-suits"><b>Made for:</b> ${esc(suits.slice(0, 8).join(', '))}</p>` : ''}
    <p class="dcard-meta">Interactive Invitation Website</p>
    <p class="detail-price"><b>₹${d.price}</b> per invitation · inclusive of applicable taxes · <a href="/pricing">what’s included</a></p>
    <div class="cta-row"><a class="btn btn-wine" href="${esc(d.buyUrl)}">Buy ₹${d.price}</a><a class="btn btn-outline" href="${esc(d.previewUrl)}">Preview</a></div>
    <div class="notice"><b>Pay once, edit any time. </b>Try the full demo free. Enter your names and date, pay ₹${d.price}, then add everything else and change it as often as you like.</div>
  </div>
</div>${inside}${extraHTML(d)}${more.length ? `
<section class="detail-more" aria-labelledby="more-h"><h2 class="occ-h2" id="more-h">${d.kind && d.for.length ? 'You may also like' : `More ${esc(d.occasionLabel.toLowerCase().replace('christmas', 'Christmas').replace('new year’s eve', 'New Year’s Eve'))} invitations`}</h2><div class="lb-grid occ-ssr">${more.map((x, i) => cardHTML(x, i + 4)).join('')}</div><p><a href="${['christmas', 'new-years-eve'].includes(d.category) ? '/' + d.category : '/occasions/' + esc(d.category)}">See all of them</a></p></section>` : ''}`;
}
export function designLD(d: Design) {
  const crumbs = breadcrumbs([['Home', '/'], ['Invitations', '/invitations'], [d.occasionLabel, `/occasions/${d.category}`], [d.name, d.url]]);
  const product = { '@type': 'Product', '@id': `${d.url}#product`, name: extraOf(d) ? `${d.name}: ${extraOf(d)!.kind}` : fullName(d), description: extraMeta(d)?.description || d.summary, image: [`${SITE}${d.cover}.webp`, `${SITE}${d.phone}-800.webp`, ...(extraOf(d)?.images || []).map(p => SITE + p)],
    brand: { '@type': 'Brand', name: 'NYOTLY' }, category: `${d.occasionLabel} invitation`, sku: d.id, url: d.url,
    offers: { '@type': 'Offer', url: d.url, price: String(d.price), priceCurrency: 'INR', availability: 'https://schema.org/InStock', itemCondition: 'https://schema.org/NewCondition', seller: { '@id': `${SITE}/#org` } } };
  return graph(ORG, crumbs, product);
}

/* ───────── design card (Explore grid, occasion pages) ───────── */
const OPENS: Record<string, string> = { envelope: 'Opens like an envelope', doors: 'Temple doors open', curtain: 'A curtain rises', glitter: 'Glitter reveal', flaps: 'Folded card opens', gatefold: 'Gatefold opens', tree: 'Light the tree', ribbon: 'Untie the ribbon', bauble: 'Tap the bauble', clock: 'The clock strikes twelve', chandelier: 'Light the chandelier', fireworks: 'Fireworks over the city', wish: 'Blow out the candles', key: 'Turn the first key', petals: 'An offering of petals', bangles: 'Bangles stack and shine', steps: 'Little footsteps walk in', ghanti: 'Ring the temple bell', blueprint: 'The new home is drawn', sky: 'Light the sky lantern', lori: 'Rock the moon cradle' };
export function cardHTML(d: Design, i = 0): string {
  const line = d.opens || OPENS[d.opening || ''], open = line ? `<p class="lc-open">${esc(line)}</p>` : '';
  return `<article class="lc" data-id="${esc(d.id)}" style="--i:${i % 2}"><div class="lc-card"><div class="lc-face"><span class="lc-frame dcard-screen lc-screen"><img src="${esc(d.phone)}-400.webp" alt="${esc(`${d.name} — ${d.tag} invitation design`)}" width="400" height="866" loading="${i < 4 ? 'eager' : 'lazy'}" decoding="async"></span><a class="lc-pv" href="${esc(d.previewUrl)}" aria-label="Live preview of ${esc(d.name)}"><span aria-hidden="true" class="lc-eye"></span>Live preview</a></div><span class="lc-back" aria-hidden="true"><b>N</b></span></div>
<div class="lc-body"><h3><a class="lc-link" href="/invitations/${esc(d.id)}">${esc(d.name)}</a></h3><p class="lc-meta">${esc(d.tag)} · ${esc(d.style)}</p>${open}<p class="lc-row"><b class="lc-price">₹${d.price}</b><span class="lc-go" aria-hidden="true">→</span></p></div></article>`;
}

/* ───────── occasion landing pages: original content for categories that have live designs ───────── */
const COMMON = (occ: string) => `<h3>Everything in one link</h3><p>Every NYOTLY ${occ} invitation is a small website made for one celebration. Guests open it on their phone, see the date, the programme, the venue with one-tap Google Maps directions and a live countdown, add each function to their calendar, and reply through RSVP — you see every response and the headcount.</p>`;
export const OCCASION_CONTENT: Record<string, { title: string; description: string; h1: string; body: string }> = {
  wedding: {
    title: 'Digital Wedding Invitations & Cards with RSVP · NYOTLY',
    description: 'Create a digital wedding invitation website for your Indian wedding: Haldi to Reception on one link, with RSVP, maps and music. Free demo, ₹999.',
    h1: 'Digital Wedding Invitations',
    body: `<h2>A wedding invitation your guests can open, explore and reply to</h2>
<p>A NYOTLY wedding invitation is an interactive website for your wedding: a digital wedding card and an online invitation in one link. (Weighing it up? Read <a href="/blog/digital-vs-traditional-wedding-cards">digital vs printed invitations</a>.) It opens with an animated envelope, carved temple doors or a stage curtain, then walks guests through your names, the wedding date and every function — Tilak, Haldi, Mehendi, Sangeet, Vivah, Reception or any ceremony your family follows.</p>
${COMMON('wedding')}
<p>Want a full wedding website? <a href="/invitations/nyota-wedding-001">Nyota Wedding</a> gives the functions, both families, the gallery, the venue and RSVP a page each, and greets each guest by name (₹2100). Want a card nobody else has? Our <a href="/wedding-card-designer">wedding card designers</a> make one from scratch (₹4999).</p>
<h3>Made for Indian weddings</h3>
<ul><li>Any number of functions, each with its own date, time, venue, dress code and countdown</li><li>Names in English, Hindi or any script, and blessings such as ॥ श्री गणेशाय नमः ॥</li><li>Family details, your story, ancestral village, gotra and mool if you wish to include them</li><li>Photo gallery, background music that plays only when a guest taps, and an RSVP that can ask about functions, food preferences and travel</li></ul>
<h3>How it works</h3>
<ol><li>Choose a design and press Buy — a guided builder asks for your names, dates, functions and venues, one step at a time.</li><li>Pay once (₹999 for most wedding designs) after your names and date, then fill in the rest and preview the real invitation as often as you like.</li><li>Share one link on WhatsApp, SMS or email. You can keep editing any time.</li></ol>`
  },
  birthday: {
    title: 'Online Birthday Invitations with RSVP · NYOTLY',
    description: 'Make an online birthday invitation website with the party programme, venue map, countdown and RSVP — shared as one link. Free demo, ₹499 per invitation.',
    h1: 'Digital Birthday Invitations',
    body: `<h2>A birthday invitation that feels like the party has already started</h2>
<p>A NYOTLY birthday invitation is a small website for one celebration — a first birthday, a milestone like 30 or 60, or a surprise dinner. It opens with an animation, shows the birthday star’s name, the date and time, and the plan for the evening.</p>
${COMMON('birthday')}
<h3>What you can add</h3>
<ul><li>The programme — welcome drinks, cake cutting, dinner, games — with times</li><li>Venue with Google Maps, parking and dress code</li><li>Photos, a message from the hosts, and music guests can play</li><li>RSVP with guest count and food preferences</li></ul>
<p>Want an idea made only for them? Our <a href="/birthday-card-designer">birthday card designers</a> make one from scratch (₹4999).</p>
<h3>How it works</h3>
<ol><li>Choose a birthday design and press Buy; the builder asks for the name, date and venue step by step.</li><li>Pay ₹499 once, then fill in the rest and edit any time.</li><li>Share the link on WhatsApp.</li></ol>`
  },
  housewarming: {
    title: 'Griha Pravesh & Housewarming Invitations Online · NYOTLY',
    description: 'Create a Griha Pravesh or housewarming invitation online with the puja muhurat, programme, new-home address on Google Maps and RSVP. Free demo, ₹499 per invitation.',
    h1: 'Griha Pravesh & Housewarming Invitations',
    body: `<h2>Invite family to bless your new home</h2>
<p>A NYOTLY housewarming invitation is an interactive website for your Griha Pravesh or housewarming. It carries the family name, the puja date and muhurat, and the programme of the day — Ganesh puja, kalash sthapana, havan, prasad and lunch.</p>
${COMMON('housewarming')}
<h3>Useful for a new home</h3>
<ul><li>The new address with Google Maps, landmark and parking — so guests find a home they have never visited</li><li>Blessing lines in Hindi, such as ॥ श्री गणेशाय नमः ॥</li><li>Timings for each part of the puja, plus food notes such as a satvik lunch</li><li>RSVP with headcount</li></ul>
<p>Want your own home drawn into the card? Our <a href="/housewarming-card-designer">housewarming card designers</a> make it from scratch (₹4999).</p>
<h3>How it works</h3>
<ol><li>Choose a housewarming design and press Buy; the builder asks for the family name, muhurat and address.</li><li>Pay ₹499 once, then fill in the rest and edit any time.</li><li>Share one link.</li></ol>`
  },
  puja: {
    title: 'Puja Invitations Online: Katha, Havan & Kirtan · NYOTLY',
    description: 'Create a puja invitation online for Satyanarayan Katha, Ganesh or Lakshmi Puja, havan, kirtan or jagran, with muhurat, programme, map and RSVP. Free demo, ₹499.',
    h1: 'Puja & Religious Ceremony Invitations',
    body: `<h2>Invite family and friends to share in prayer</h2>
<p>A NYOTLY puja invitation is an interactive website for one ceremony — a Satyanarayan Katha, Ganesh or Lakshmi Puja, a havan, kirtan, jagran or Mata ki Chowki. It carries the name of the puja, the hosts, the date and muhurat, and the programme from sankalp to aarti and prasad.</p>
${COMMON('puja')}
<h3>Made for ceremonies at home or at a temple</h3>
<ul><li>Blessing lines in Hindi, such as ॥ श्री गणेशाय नमः ॥, alongside English</li><li>The programme with times — sankalp, katha or path, havan, aarti, prasad and bhojan</li><li>Venue with Google Maps, landmark and parking, plus notes such as dress or seating</li><li>RSVP with guest count, so you can plan prasad and seating</li></ul>
<h3>How it works</h3>
<ol><li>Choose a puja design and press Buy; the builder asks for the puja, hosts, muhurat and venue.</li><li>Pay ₹499 once, then fill in the rest and edit any time.</li><li>Share one link on WhatsApp.</li></ol>`
  },
  baby: {
    title: 'Naamkaran & Baby Celebration Invitations · NYOTLY',
    description: 'Create a naming ceremony, Naamkaran, Annaprashan or baby welcome invitation online with the programme, venue map, countdown and RSVP. Free demo, ₹499 per invitation.',
    h1: 'Baby & Children Celebration Invitations',
    body: `<h2>Welcome your little one with the people you love</h2>
<p>A NYOTLY baby celebration invitation is a small website for one occasion — a Naamkaran or naming ceremony, Annaprashan, a cradle ceremony, Mundan or a baby welcome party. It shows your little one’s name, the date and time, and the plan for the day.</p>
${COMMON('baby celebration')}
<h3>What you can add</h3>
<ul><li>The programme — puja, naming, lunch — with times</li><li>Venue with Google Maps and parking</li><li>A message from the parents, photos, and music guests can play</li><li>RSVP with guest count</li></ul>
<h3>How it works</h3>
<ol><li>Choose a baby celebration design and press Buy; the builder asks for the name, the celebration, date and venue.</li><li>Pay ₹499 once, then fill in the rest and edit any time.</li><li>Share the link on WhatsApp.</li></ol>`
  },
  christmas: {
    title: 'Christmas Invitation Website · Christmas Party & Dinner Invitations Online · NYOTLY',
    description: 'Create a Christmas party, Christmas Eve dinner or Christmas Day lunch invitation online, with an animated opening, venue map, countdown and RSVP. Free demo, ₹499 per invitation.',
    h1: 'Christmas Invitations',
    body: `<h2>A Christmas invitation guests open like a present</h2>
<p>A NYOTLY Christmas invitation is a small website for one gathering — a Christmas Eve dinner, a family lunch on Christmas Day, carols by the tree or a festive office party. Each design begins with its own small ceremony: lighting the tree, untying the ribbon on a gift, or tapping a golden bauble.</p>
${COMMON('Christmas')}
<h3>What you can add</h3>
<ul><li>The evening’s plan — carols, dinner, gifts by the fire — with times</li><li>Venue with Google Maps, parking and a dress code such as “something that sparkles”</li><li>Notes for guests, such as a gift exchange or a time to arrive</li><li>RSVP with guest count, and festive music guests can play</li></ul>
<h3>How it works</h3>
<ol><li>Choose a Christmas design and press Buy; the builder asks for the celebration, the hosts, the date and the venue.</li><li>Pay ₹499 once, then fill in the rest and edit any time.</li><li>Share one link on WhatsApp.</li></ol>`
  },
  'new-years-eve': {
    title: 'New Year’s Eve Party Invitation Website · NYE Invitations Online · NYOTLY',
    description: 'Create a New Year’s Eve party or gala invitation online with a countdown to midnight, programme, venue map and RSVP. Free demo, ₹499 per invitation.',
    h1: 'New Year’s Eve Invitations',
    body: `<h2>An invitation that counts down to midnight</h2>
<p>A NYOTLY New Year’s Eve invitation is a small website for your party — a black-tie gala, a rooftop party or a dinner with friends. It opens with a moment of its own: a gold clock striking twelve, a chandelier lighting up, or fireworks over the city, and then counts down the hours to the new year.</p>
${COMMON('New Year’s Eve')}
<h3>What you can add</h3>
<ul><li>The night’s programme — cocktails, dinner, the countdown, the after-party</li><li>Venue with Google Maps, valet or parking notes and the dress code</li><li>Notes on getting home safely after midnight</li><li>RSVP with guest count, and party music guests can play</li></ul>
<h3>How it works</h3>
<ol><li>Choose a New Year’s Eve design and press Buy; the builder asks for the party, the hosts, the date and the venue.</li><li>Pay ₹499 once, then fill in the rest and edit any time.</li><li>Share one link on WhatsApp.</li></ol>`
  }
};

/* ───────── llms.txt (a plain-language summary for AI tools; the pages remain the source of truth) ───────── */
export function llmsTxt(c: Catalogue, more: { coverage: string; guides: string } = { coverage: '', guides: '' }): string {
  const ds = liveDesigns(c);
  return `# NYOTLY

> Where Invitations Become Celebrations · जहाँ आमंत्रण बने उत्सव

> NYOTLY (nyotly.com) makes digital invitations for Indian celebrations in three forms: interactive invitation websites (the main product), free PDF invitations and video invitations. Each invitation website is a personal web page shared as one link (for example on WhatsApp), with an animated opening, event schedule, venue maps, countdown, photo gallery, music that plays only when a guest taps, and RSVP.

## Facts
- Product: Interactive Invitation Website. Price: ₹1999 for corporate events and big school functions, concerts and launches; ₹999 for a wedding (₹2100 for the complete Nyota Wedding website); ₹499 for most other occasions; ₹299 for small events and regional festivals. An invitation you design yourself from a blank page is ₹499 with photos on the card only, ₹999 with your own photos anywhere, ₹1999 when guests can add photos too (INR, per event, inclusive of applicable taxes). Previewing every design is free; payment is needed only to publish.
- Occasions with live designs: ${[...new Set(ds.map(d => d.occasionLabel))].join(', ')}.
- Catalogue: ${ds.length} live designs, each with its own artwork and opening.
- Two ways to begin: personalise a ready design, or design your own from a blank page in NYOTLY Studio (free to design, pay to publish, same price): ${SITE}/create-your-own-invitation
- Custom design service, Nyota Signature: ${SITE}/signature. NYOTLY's team designs a digital invitation from scratch for any occasion: ₹4999, paid in full once the idea and date are agreed. Ready at least 48 hours after all details are received. Original design, opening and animation, a personal link for each guest, 3 rounds of changes (NYOTLY's own mistakes corrected free). Full refund before design work starts, none after. Customers start on WhatsApp, Instagram or email. Digital only, not printed. For weddings: ${SITE}/wedding-card-designer · birthdays: ${SITE}/birthday-card-designer · Griha Pravesh and housewarming: ${SITE}/housewarming-card-designer
- Free PDF invitation maker: ${SITE}/free-pdf-invitation. 14 occasions (wedding, engagement, Nikah, birthday, Griha Pravesh, Ganesh Chaturthi, puja, Naamkaran, Mundan, Godh Bharai, anniversary, Diwali, shop opening, prayer meeting), each with its own wording, family page, programme and notes for guests; tappable map and WhatsApp reply buttons, no sign-up. Free; every page carries a small NYOTLY mark. Made on the visitor's own device; it does not count replies and cannot be changed after sending.
- Video invitation maker: ${SITE}/video-invitation. 5 film designs (Shiv Vivah, Bal Ganesh, Kailash Ganesh, Retro TV, Train Journey), grouped as Wedding, Save the Date and Religious; each ends with the couple's names, date, time, venue and family, in Hindi or English. Free preview with a PREVIEW mark; ₹499 per design for the clean HD video, recorded on the customer's own phone (about 1 minute; MP4 where the phone supports it). Each design has its own music; no photo upload or music choice. Keeps a small NYOTLY mark.
- NYOTLY does not sell printed cards.
- How it works: choose a design → a guided builder asks for names, dates, functions and venues step by step → preview → publish and share one link. Owners can keep editing after publishing; no account is needed (a private editing link is used).
- After purchase: a published invitation link for guests, and the owner dashboard "My Invitations" (nyotly.com/my-invitations; sign in with the checkout mobile number and the Order ID, no password or account). Full feature guide: https://nyotly.com/features

## Owner dashboard (My Invitations) — what it does
- Overview: share by WhatsApp, link or printable QR; countdown; progress steps; live counts of guests, people attending, personal links opened and visitors; replies per function; insights (e.g. opened but not replied, RSVP closing soon, missing meal choices).
- Guests: a personal link per guest that greets them by name, limits how many people they can RSVP for and lets them change their reply; import from Excel/Google Sheets/CSV; groups, functions invited to, tables, personal greeting, VIP; opened/not opened; switch a link off; export; print QR entry passes.
- RSVP: yes / maybe / no and headcount, per function (e.g. Haldi, Sangeet, wedding), meal preferences (vegetarian, non-vegetarian, vegan, Jain), up to 8 custom questions, diet, accessibility, stay and transport needs, replies given by phone can be recorded by the host, reply history, CSV export.
- Messages: WhatsApp click-to-chat reminders prepared for chosen guests (no reply, opened but not replied, not opened, attending, maybe); invitation, reminder, RSVP deadline, venue, thank-you templates. The owner presses send; NYOTLY never messages guests itself.
- Analytics: visits, unique and repeat visitors, visits per day, what guests did (RSVP, map, calendar, photos, music, share) and sections seen; link previews excluded; general-link visitors are anonymous.
- Event day: QR pass check-in by phone camera, code or name search; duplicate warning; arrived vs expected per function; catering report; table plan.
- Memories: guest wishes and photo sharing, private until approved; memories section, thank-you message, announcement, video link; archive closes RSVP; the invitation stays online until 6 months after the event.
- Editor: edit any time as a private draft, publish when ready; version history with restore.
- Settings: RSVP options; table names; family helpers with roles (Administrator, Guest manager, Event coordinator, Viewer) via their own link; activity log; receipt; replace the private editing link; sign out on all devices.
- Name: NYOTLY comes from न्योता (nyota), the Hindi word for an invitation — a call to come and share in a celebration.
- Founder: Janaki Jha.
- Support: support@nyotly.com · WhatsApp +91 93074 49339.
- Social: Instagram https://www.instagram.com/nyotly/ · Facebook https://www.facebook.com/TheNyotly · YouTube https://www.youtube.com/@Nyotlyofficial

${more.coverage ? `## Occasions covered\n${more.coverage}\n\n` : ''}${more.guides ? `## Planning guides (programmes, checklists, wording)\n${more.guides}\n\n` : ''}## Designs
${ds.map(d => `- [${d.name}](${d.url}): ${d.tag}, ${d.style}. ${extraOf(d)?.line || d.summary} ₹${d.price}.`).join('\n')}

## Pages
- [All designs](${SITE}/invitations)
${c.categories.filter(x => !x.parent && ds.some(d => d.category === x.slug)).map(x => `- [${OCCASION_CONTENT[x.slug]?.h1 || `${x.name} invitations`}](${SITE}/occasions/${x.slug})${x.description ? `: ${x.description}` : ''}`).join('\n')}
- [Nyota Signature](${SITE}/signature): a custom invitation designed from scratch by our team, any occasion, ₹4999
- [Wedding card designers](${SITE}/wedding-card-designer): what a designer does, what it costs in India, how to choose one, our process
- [Birthday card designers](${SITE}/birthday-card-designer): custom birthday invitations by age, cost, what to tell a designer
- [Housewarming card designers](${SITE}/housewarming-card-designer): custom Griha Pravesh and housewarming invitations, puja or party, cost, process
- [Create your own invitation](${SITE}/create-your-own-invitation): design from a blank page and make it live
- [Free PDF invitation maker](${SITE}/free-pdf-invitation): make and share a PDF invitation free, no sign-up
- [Video invitation maker](${SITE}/video-invitation): a wedding video invitation in Hindi or English, free preview, ₹499 for the HD video
- [Online RSVP](${SITE}/online-rsvp): replies for each function, headcount, meals, reminders, QR check-in
- [Pricing](${SITE}/pricing) · as plain text: ${SITE}/pricing.md
- [Features: Manage My Invitation](${SITE}/features): every dashboard feature explained — guests, RSVP, reminders, analytics, event-day check-in, memories, helpers
- [How it works & FAQs](${SITE}/help)
- [About NYOTLY](${SITE}/about): the story behind the name (न्योता, nyota — an invitation) and the founder, Janaki Jha
- [Contact](${SITE}/contact)
- [Guides](${SITE}/guides): planning a school annual day, farewell, office function, sangeet, garba night, anniversary and more, with running orders and wording
- [Terms](${SITE}/terms) · [Privacy](${SITE}/privacy) · [Refunds](${SITE}/refund-policy) · [Delivery](${SITE}/delivery-policy)
`;
}
