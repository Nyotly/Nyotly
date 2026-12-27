// Server-made pages for categories and single occasions: /occasions/<category> and /occasions/<category>/<occasion>.
// The words come from the database (occasion_categories, occasions); the designs from the live catalogue. Nothing here needs JavaScript.
import type { Cat, Catalogue, Occ, PageText } from './catalogue';
import { breadcrumbs, cardHTML, esc, fullName, graph, ORG, SITE, type Design } from './seo';
import { guidesFor } from './guides';
import { OCC } from '../public/engine/occasions.js';

const FEST: Record<string, string> = { christmas: '/christmas', 'new-years-eve': '/new-years-eve' };
export const catUrl = (slug: string) => FEST[slug] || `/occasions/${slug}`;
export const occUrl = (o: Occ) => `/occasions/${o.primary && o.categories.includes(o.primary) ? o.primary : o.categories[0]}/${o.slug}`;
const keyOf = (cat: string) => Object.keys(OCC).find(k => (OCC as any)[k][0] === cat) || cat;

/** Live designs of one occasion: made for it first, then others that suit it. */
export function designsOf(c: Catalogue, ds: Design[], slug: string): Design[] {
  const fit = ds.filter(d => d.for.includes(slug) || (c.templateOccasions[d.id] || []).includes(slug));
  return [...fit.filter(d => d.for.includes(slug)), ...fit.filter(d => !d.for.includes(slug))];
}
/** The occasions of a category that have at least one live design. */
export const openOccasions = (c: Catalogue, ds: Design[], cat: string) => c.occasions.filter(o => (o.primary === cat) && designsOf(c, ds, o.slug).length).sort((a, b) => a.sort - b.sort);

/** Designs to show for a category: filed under it, or made for one of its occasions (a nikah is filed under weddings and belongs on the faiths page too). */
export function designsIn(c: Catalogue, ds: Design[], cat: string): Design[] {
  const own = new Set(c.occasions.filter(o => o.primary === cat).map(o => o.slug));
  return ds.filter(d => d.category === cat || d.for.some(s => own.has(s)));
}

const paras = (t: string | null) => (t || '').split('||').map(p => p.trim()).filter(Boolean).map(p => `<p>${esc(p)}</p>`).join('');
const tile = (o: Occ, d: Design, i: number) => `<li><a class="oz-tile" href="${esc(occUrl(o))}"><span class="oz-pic"><img src="${esc(d.cover)}-400.webp" alt="" width="400" height="500" loading="${i < 6 ? 'eager' : 'lazy'}" decoding="async"></span><b>${esc(o.name)}</b></a></li>`;
const tiles = (c: Catalogue, ds: Design[], list: Occ[], from = 0) => `<ul class="oz-tiles">${list.map((o, i) => tile(o, designsOf(c, ds, o.slug)[0], i + from)).join('')}</ul>`;
const itemList = (name: string, items: [string, string][]) => ({ '@type': 'ItemList', name, numberOfItems: items.length, itemListElement: items.map(([n, u], i) => ({ '@type': 'ListItem', position: i + 1, name: n, url: u.startsWith('http') ? u : SITE + u })) });

export function categoryHub(c: Catalogue, cat: Cat, ds: Design[], t: PageText, kinds = true) {
  const filed = ds.filter(d => d.category === cat.slug), big = filed.length > 12, mine = big ? filed : designsIn(c, ds, cat.slug), open = openOccasions(c, ds, cat.slug), first = open.slice(0, 12), rest = open.slice(12), all = `/invitations?occasion=${keyOf(cat.slug)}`;
  const seen = new Set(first.map(o => designsOf(c, ds, o.slug)[0].id)), picks = [...mine.filter(d => !seen.has(d.id)), ...mine.filter(d => seen.has(d.id))].slice(0, big ? 4 : 24);
  return {
    app: `${kinds && open.length ? `<section class="oz-block"><h2 class="occ-h2">Choose your occasion</h2>${tiles(c, ds, first)}${rest.length ? `<details class="oz-more"><summary>Show ${rest.length} more occasions</summary>${tiles(c, ds, rest, 12)}</details>` : ''}</section>` : ''}
      <section class="oz-block"><h2 class="occ-h2">${big ? 'A few to open right now' : 'Invitation designs'}</h2><div class="lb-grid occ-ssr">${picks.map((d, i) => cardHTML(d, i + 6)).join('')}</div>${big ? `<p class="oz-all"><a class="btn btn-wine" href="${esc(all)}">See all ${mine.length} designs</a></p>` : ''}</section>`,
    after: `<section class="wrap oz-words prose">${paras(t.intro)}<p class="occ-seo-links">See also: <a href="/occasions">all occasions</a> · <a href="/pricing">pricing</a> · <a href="/help">how it works &amp; FAQs</a></p></section>`,
    ld: graph(ORG, breadcrumbs([['Home', '/'], ['Occasions', '/occasions'], [t.h1 || cat.name, catUrl(cat.slug)]]), itemList(t.h1 || cat.name, open.map(o => [o.name, occUrl(o)])))
  };
}

export function occasionPage(c: Catalogue, cat: Cat, o: Occ, ds: Design[], t: PageText) {
  const guide = guidesFor(o.slug)[0], mine = designsOf(c, ds, o.slug), lead = mine[0], more = mine.slice(1, 9), tips = (t.tips || '').split(';').map(x => x.trim()).filter(Boolean);
  const by = new Map(c.occasions.map(x => [x.slug, x])), rel = (t.related || []).map(s => by.get(s)).filter((x): x is Occ => !!x && x.slug !== o.slug && designsOf(c, ds, x.slug).length > 0).slice(0, 3);
  return {
    app: `<section class="oz-lead"><a class="oz-screen" href="${esc(lead.previewUrl)}" aria-label="Live preview of ${esc(lead.name)}"><img src="${esc(lead.phone)}-400.webp" srcset="${esc(lead.phone)}-400.webp 400w, ${esc(lead.phone)}-800.webp 800w" sizes="(min-width:900px) 300px, 62vw" alt="${esc(`${lead.name}, ${o.name} invitation on a phone`)}" width="400" height="866" fetchpriority="high"></a>
      <div class="oz-lead-copy"><p class="meta">${lead.for.includes(o.slug) ? `Made for ${esc(o.name)}` : 'Suits this occasion'}</p><h2>${esc(lead.name)}</h2><p>${esc(lead.summary)}</p>${lead.opens ? `<p class="oz-opens">How it opens: ${esc(lead.opens.charAt(0).toLowerCase() + lead.opens.slice(1))}</p>` : ''}
      <p class="oz-price"><b>₹${lead.price}</b> per invitation, one link for every guest</p><div class="cta-row"><a class="btn btn-wine" href="${esc(lead.buyUrl)}">Personalise this</a><a class="btn btn-outline" href="${esc(lead.previewUrl)}">Open live preview</a></div><p class="oz-det"><a href="/invitations/${esc(lead.id)}">See everything it includes</a></p></div></section>
      ${more.length ? `<section class="oz-block"><h2 class="occ-h2">More designs for this occasion</h2><div class="lb-grid occ-ssr">${more.map((d, i) => cardHTML(d, i + 6)).join('')}</div></section>` : ''}`,
    after: `<section class="wrap oz-words prose">${paras(t.intro)}${tips.length ? `<h2>Worth putting on this invitation</h2><ul class="oz-tips">${tips.map(x => `<li>${esc(x.charAt(0).toUpperCase() + x.slice(1))}</li>`).join('')}</ul>` : ''}${guide ? `<p class="oz-guide">Still planning? Read <a href="/guides/${guide.slug}">${esc(guide.h1)}</a>.</p>` : ''}<p class="oz-guide">Replies are counted for you with <a href="/online-rsvp">online RSVP</a>. Have your own idea? <a href="/create-your-own-invitation">Design this invitation yourself</a>.</p></section>
      <section class="wrap oz-block oz-rel">${rel.length ? `<h2 class="occ-h2">People also look at</h2>${tiles(c, ds, rel, 12)}` : ''}<p class="oz-all"><a class="btn btn-outline" href="${esc(catUrl(cat.slug))}">All ${esc(cat.name)}</a></p></section>`,
    ld: graph(ORG, breadcrumbs([['Home', '/'], ['Occasions', '/occasions'], [cat.name, catUrl(cat.slug)], [o.name, occUrl(o)]]), itemList(t.h1 || o.name, mine.slice(0, 20).map(d => [fullName(d), d.url]))),
    image: `${SITE}/img/og/${lead.id}.jpg`
  };
}

/** Everything the catalogue covers, counted from what is live today: one row for each category, with a link to every occasion. */
export function coverage(c: Catalogue, ds: Design[]) {
  const rows = c.categories.filter(x => !x.parent).sort((a, b) => a.sort - b.sort).map(x => ({ cat: x, designs: designsIn(c, ds, x.slug).length, occs: openOccasions(c, ds, x.slug).filter(o => o.text) })).filter(r => r.designs);
  return { rows, designs: ds.length, occasions: new Set(rows.flatMap(r => r.occs.map(o => o.slug))).size };
}
export function coverageHTML(c: Catalogue, ds: Design[]): string {
  const v = coverage(c, ds);
  return `<section class="wrap oz-cover" aria-labelledby="oz-cover-h"><h2 class="occ-h2" id="oz-cover-h">Every occasion NYOTLY covers</h2><p>${v.designs} invitation designs in ${v.rows.length} categories, for ${v.occasions} occasions. Prices, once per event: ₹1999 for corporate events and big school functions, concerts and launches; ₹999 for a wedding (₹2100 for the complete Nyota Wedding website); ₹499 for most other occasions; ₹299 for small events and regional festivals. Open a category to see its occasions.</p>
${v.rows.map(r => `<details><summary><b>${esc(r.cat.name)}</b><span>${r.designs} design${r.designs > 1 ? 's' : ''}</span></summary><p><a href="${esc(catUrl(r.cat.slug))}">All ${esc(r.cat.name)}</a>${r.occs.map(o => ` · <a href="${esc(occUrl(o))}">${esc(o.name)}</a>`).join('')}</p></details>`).join('')}
<p>Something else to celebrate? <a href="/create-your-own-invitation">Design your own invitation</a>.</p></section>`;
}
export const coverageText = (c: Catalogue, ds: Design[]) => { const v = coverage(c, ds); return `${v.designs} designs in ${v.rows.length} categories, for ${v.occasions} occasions.\n${v.rows.map(r => `- ${r.cat.name} (${r.designs} designs; ${SITE}${catUrl(r.cat.slug)})${r.occs.length ? `: ${r.occs.map(o => o.name).join(', ')}` : ''}`).join('\n')}`; };

/** Pages worth a place in search: they have their own words and at least one live design. */
export function indexableUrls(c: Catalogue, ds: Design[]): string[] {
  const cats = new Set(c.categories.filter(x => !x.parent).map(x => x.slug));
  return c.occasions.filter(o => o.text && o.primary && cats.has(o.primary) && !FEST[o.primary] && designsOf(c, ds, o.slug).length).map(o => SITE + occUrl(o));
}
