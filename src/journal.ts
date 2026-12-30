// NYOTLY Journal — /blog. Server-rendered article pages (crawlable HTML), structured data, feed and sitemap entries.
// Content comes from the journal_* tables (admin CMS). Only published articles are read (RLS + an explicit filter here).
// Facts only: authors are the real people / team recorded in journal_authors; no ratings, counts or invented experts.
import { render, readingMinutes, escHtml as esc } from '../public/js/journal-md.js';
import { SITE, ORG, WEBSITE, breadcrumbs, graph, cardHTML, type Design } from './seo';
import { GUIDES, guideUrl } from './guides';

interface Env { SUPABASE_URL: string; SUPABASE_SECRET_KEY: string }
export interface Author { id: string; slug: string; name: string; kind: 'person' | 'organization'; role: string | null; bio: string | null; avatar_url: string | null; same_as: string[] }
export interface Category { slug: string; name: string; description: string | null; occasion: string | null; sort: number }
export interface Post {
  id: string; slug: string; lang: string; translation_of: string | null; status: string; title: string; dek: string | null; body: string; category: string | null; tags: string[];
  author_id: string | null; reviewer_id: string | null; seo_title: string | null; meta_description: string | null; canonical_url: string | null; hero_image: string | null; hero_alt: string | null;
  og_image: string | null; related_slugs: string[]; related_designs: string[]; supersedes: string | null; featured: boolean; noindex: boolean; publish_at: string | null; published_at: string | null; updated_display: string | null;
}
export interface Journal { posts: Post[]; categories: Category[]; authors: Author[]; redirects: Record<string, string> }

const CACHE_KEY = 'https://cache.nyotly.internal/journal/v1', LAST_GOOD = 'https://cache.nyotly.internal/journal/last-good';
const COLS = 'id,slug,lang,translation_of,status,title,dek,body,category,tags,author_id,reviewer_id,seo_title,meta_description,canonical_url,hero_image,hero_alt,og_image,related_slugs,related_designs,supersedes,featured,noindex,publish_at,published_at,updated_display';
const LANG_PREFIX = (l: string) => l === 'en' ? '' : `/${l}`;
export const postPath = (p: Pick<Post, 'lang' | 'slug'>) => `${LANG_PREFIX(p.lang)}/blog/${p.slug}`;
export const postUrl = (p: Pick<Post, 'lang' | 'slug'>) => SITE + postPath(p);
const pubDate = (p: Post) => p.published_at || p.publish_at || '';
const isLive = (p: Post, now = Date.now()) => !p.noindex && (p.status === 'published' || (p.status === 'scheduled' && !!p.publish_at && Date.parse(p.publish_at) <= now));

/** Published journal content (cached 5 minutes; a newly published article appears within that time). */
export async function getJournal(env: Env, ctx?: ExecutionContext, refresh = false): Promise<Journal> {
  const cache = (caches as any).default as Cache;
  const hit = await cache.match(CACHE_KEY).catch(() => null);
  if (hit) return hit.json();
  if (ctx && !refresh) {   // older than 5 minutes: show the last copy now and fetch a fresh one behind the scenes
    const old = await cache.match(LAST_GOOD).catch(() => null), at = Number(old?.headers.get('X-Saved') || 0);
    if (old && Date.now() - at < 86400_000) { ctx.waitUntil(getJournal(env, ctx, true).then(() => {}, () => {})); return old.json(); }
  }
  const H = { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}` };
  let failed = false;
  const get = (q: string): Promise<any[]> => fetch(`${env.SUPABASE_URL}/rest/v1/${q}`, { headers: H }).then(r => { if (!r.ok) throw new Error(String(r.status)); return r.json() as Promise<any[]>; }).catch(() => { failed = true; return []; });
  const [posts, categories, authors, redirects] = await Promise.all([
    get(`journal_posts?select=${COLS}&status=in.(published,scheduled)&noindex=is.false&order=published_at.desc.nullslast`),
    get('journal_categories?select=slug,name,description,occasion,sort&order=sort'),
    get('journal_authors?select=id,slug,name,kind,role,bio,avatar_url,same_as'),
    get('journal_redirects?select=from_path,to_path')]);
  const j: Journal = { posts: (posts as Post[]).filter(p => isLive(p)), categories, authors, redirects: Object.fromEntries((redirects as any[]).map(r => [r.from_path, r.to_path])) };
  if (failed) {   // a short database problem must not empty the Journal: use the last good copy, never store the broken one
    const old = await cache.match(LAST_GOOD).catch(() => null);
    if (old) return old.json();
    if (!posts.length) throw new Error('journal unavailable');
    return j;
  }
  const res = new Response(JSON.stringify(j), { headers: { 'Content-Type': 'application/json', 'Cache-Control': 'public, max-age=300' } });
  const keep = new Response(JSON.stringify(j), { headers: { 'Content-Type': 'application/json', 'Cache-Control': 'public, max-age=604800', 'X-Saved': String(Date.now()) } });
  const put = Promise.all([cache.put(CACHE_KEY, res), cache.put(LAST_GOOD, keep)]).catch(() => {});
  if (ctx) ctx.waitUntil(put); else await put;
  return j;
}

/* ───────── small pieces ───────── */
const ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];
const longDate = (iso: string) => iso ? new Date(iso).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'Asia/Kolkata' }) : '';
const isoDay = (iso: string) => iso ? new Date(iso).toISOString().slice(0, 10) : '';
const MOTIF: Record<string, string> = { wedding: 'wedding', birthday: 'birthday', housewarming: 'housewarming', puja: 'puja', baby: 'baby', christmas: 'christmas', 'new-years-eve': 'new-years-eve' };
const motif = (c?: Category | null) => c?.occasion && MOTIF[c.occasion] ? `<img class="jr-motif" src="/img/occasions/motif/${MOTIF[c.occasion]}.svg" alt="" width="64" height="64" loading="lazy">` : `<span class="jr-motif jr-motif-n" aria-hidden="true">न</span>`;
const catOf = (j: Journal, p: Post) => j.categories.find(c => c.slug === p.category) || null;
const authorOf = (j: Journal, id: string | null) => j.authors.find(a => a.id === id) || null;
const minutes = (p: Post) => readingMinutes(render(p.body).words);
const imgTag = (src: string, alt: string, cls: string, eager = false) => `<img class="${cls}" src="${esc(src)}" alt="${esc(alt)}" width="1200" height="675" ${eager ? 'fetchpriority="high"' : 'loading="lazy"'} decoding="async">`;

function byline(j: Journal, p: Post, withLinks = true) {
  const a = authorOf(j, p.author_id), r = authorOf(j, p.reviewer_id);
  const who = a ? (withLinks ? `<a href="/blog/author/${esc(a.slug)}" rel="author">${esc(a.name)}</a>` : esc(a.name)) : 'NYOTLY';
  const up = p.updated_display && pubDate(p) && isoDay(p.updated_display) > isoDay(pubDate(p)) ? ` · Updated <time datetime="${isoDay(p.updated_display)}">${longDate(p.updated_display)}</time>` : '';
  return `<p class="jr-by">By ${who}${r ? ` · Reviewed by ${withLinks ? `<a href="/blog/author/${esc(r.slug)}">${esc(r.name)}</a>` : esc(r.name)}` : ''}</p>
<p class="jr-dates"><time datetime="${isoDay(pubDate(p))}">${longDate(pubDate(p))}</time>${up} · ${minutes(p)} min read</p>`;
}
function rowHTML(j: Journal, p: Post, n?: number) {
  const c = catOf(j, p);
  return `<li class="jr-row">${n != null ? `<span class="jr-row-n" aria-hidden="true">${String(n).padStart(2, '0')}</span>` : ''}<a href="${postPath(p)}"><span class="jr-row-k">${esc(c?.name || 'Journal')}</span><span class="jr-row-t">${esc(p.title)}</span>${p.dek ? `<span class="jr-row-d">${esc(p.dek)}</span>` : ''}</a><span class="jr-row-m">${minutes(p)} min</span></li>`;
}
function leadHTML(j: Journal, p: Post, size: 'xl' | 'l' = 'l') {
  const c = catOf(j, p);
  return `<article class="jr-lead jr-lead-${size}">${p.hero_image ? `<a class="jr-lead-img" href="${postPath(p)}" tabindex="-1" aria-hidden="true">${imgTag(p.hero_image, p.hero_alt || '', 'jr-img', size === 'xl')}</a>` : `<div class="jr-lead-orn" aria-hidden="true">${motif(c)}</div>`}
<p class="jr-kicker"><a href="/blog/category/${esc(c?.slug || '')}">${esc(c?.name || 'Journal')}</a></p>
<h${size === 'xl' ? 2 : 3} class="jr-lead-t"><a href="${postPath(p)}">${esc(p.title)}</a></h${size === 'xl' ? 2 : 3}>
${p.dek ? `<p class="jr-lead-d">${esc(p.dek)}</p>` : ''}${byline(j, p, false)}</article>`;
}

/* ───────── pages ───────── */
export interface PageOut { title: string; description: string; canonical: string; image: string; html: string; ld: string; robots?: string; head?: string; status?: number }
const OG = `${SITE}/img/about/about-og.jpg`;

function guidesShelf(j: Journal) {
  const superseded = new Set(j.posts.map(p => p.supersedes).filter(Boolean));
  const gs = GUIDES.filter(g => !superseded.has(`/guides/${g.slug}`));
  if (!gs.length) return '';
  return `<section class="jr-sec jr-guides" aria-labelledby="jr-g-h"><header class="jr-sec-h"><span class="jr-num" aria-hidden="true">§</span><h2 id="jr-g-h">Practical guides</h2><p>Short, checked answers to the questions families ask us most.</p></header>
<ol class="jr-index">${gs.map((g, i) => `<li class="jr-row"><span class="jr-row-n" aria-hidden="true">${String(i + 1).padStart(2, '0')}</span><a href="${guideUrl(g).replace(SITE, '')}"><span class="jr-row-k">Guide</span><span class="jr-row-t">${esc(g.h1)}</span><span class="jr-row-d">${esc(g.description)}</span></a></li>`).join('')}</ol></section>`;
}

function masthead(sub = '') {
  const today = new Date().toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'Asia/Kolkata' });
  return `<header class="jr-mast"><p class="jr-mast-k"><span>NYOTLY</span><span>${today}</span></p><p class="jr-mast-t" aria-hidden="true">Journal</p>
<p class="jr-mast-s">Stories, inspiration and thoughtful guidance for every celebration.</p>${sub}<span class="jr-rule" aria-hidden="true"></span></header>`;
}
function chapterNav(j: Journal, cur?: string) {
  const used = new Set(j.posts.map(p => p.category));
  const cats = j.categories.filter(c => used.has(c.slug));
  if (!cats.length) return '';
  return `<nav class="jr-chapters" aria-label="Journal sections"><a href="/blog"${!cur ? ' aria-current="page"' : ''}>All</a>${cats.map((c, i) => `<a href="/blog/category/${esc(c.slug)}"${cur === c.slug ? ' aria-current="page"' : ''}><i aria-hidden="true">${ROMAN[i] || i + 1}</i>${esc(c.name)}</a>`).join('')}</nav>`;
}

export function blogHome(j: Journal): PageOut {
  const en = j.posts.filter(p => p.lang === 'en');
  const feat = en.find(p => p.featured) || en[0];
  const rest = en.filter(p => p !== feat);
  const sections = j.categories.map(c => ({ c, ps: rest.filter(p => p.category === c.slug) })).filter(x => x.ps.length);
  const layouts = ['jr-split', 'jr-split jr-flip', 'jr-cols'];
  const body = !en.length
    ? `<section class="jr-soon"><p class="jr-kicker">Opening soon</p><h1 class="jr-soon-t">The first Journal stories are in editorial review.</h1><p>Every article is checked by a person for accuracy before it is published. Meanwhile, our practical guides are below.</p></section>`
    : `<h1 class="sr-only">NYOTLY Journal</h1>
<section class="jr-front" aria-label="Featured story">${leadHTML(j, feat, 'xl')}
${rest.length ? `<aside class="jr-latest" aria-labelledby="jr-l-h"><h2 id="jr-l-h" class="jr-latest-h">Latest</h2><ol class="jr-index">${rest.slice(0, 5).map((p, i) => rowHTML(j, p, i + 1)).join('')}</ol></aside>` : ''}</section>
${sections.map(({ c, ps }, i) => `<section class="jr-sec ${layouts[i % layouts.length]}" aria-labelledby="jr-s-${esc(c.slug)}"><header class="jr-sec-h"><span class="jr-num" aria-hidden="true">${ROMAN[i] || i + 1}</span><h2 id="jr-s-${esc(c.slug)}"><a href="/blog/category/${esc(c.slug)}">${esc(c.name)}</a></h2>${c.description ? `<p>${esc(c.description)}</p>` : ''}</header>
<div class="jr-sec-b">${leadHTML(j, ps[0])}${ps.length > 1 ? `<ol class="jr-index">${ps.slice(1, 5).map(p => rowHTML(j, p)).join('')}</ol>` : ''}</div>${ps.length > 5 ? `<p class="jr-more"><a href="/blog/category/${esc(c.slug)}">All ${esc(c.name.toLowerCase())} →</a></p>` : ''}</section>`).join('')}`;
  const html = `${masthead()}${chapterNav(j)}${body}${guidesShelf(j)}
<section class="jr-follow"><p>New stories are shared on <a href="https://www.instagram.com/nyotly/" rel="noopener" target="_blank">Instagram</a>, <a href="https://www.facebook.com/TheNyotly" rel="noopener" target="_blank">Facebook</a> and <a href="https://www.youtube.com/@Nyotlyofficial" rel="noopener" target="_blank">YouTube</a>. Subscribe to the <a href="/blog/feed.xml">RSS feed</a>.</p></section>`;
  const description = 'Invitation ideas, wording in English and Hindi, etiquette, RSVP and planning help for Indian weddings, birthdays, Griha Pravesh, pujas and baby celebrations.';
  const ld = graph(ORG, WEBSITE, { '@type': 'Blog', '@id': `${SITE}/blog#blog`, name: 'NYOTLY Journal', description, url: `${SITE}/blog`, inLanguage: 'en-IN', publisher: { '@id': `${SITE}/#org` },
    blogPost: en.slice(0, 20).map(p => ({ '@type': 'BlogPosting', '@id': `${postUrl(p)}#article`, headline: p.title, url: postUrl(p), datePublished: pubDate(p) })) }, breadcrumbs([['Home', '/'], ['Journal', '/blog']]));
  return { title: 'NYOTLY Journal · Invitation Ideas, Wording & Celebration Guides', description, canonical: `${SITE}/blog`, image: OG, html, ld };
}

const PER_PAGE = 20;
export function categoryPage(j: Journal, slug: string, page: number): PageOut | null {
  const c = j.categories.find(x => x.slug === slug); if (!c) return null;
  const all = j.posts.filter(p => p.category === slug && p.lang === 'en');
  const pages = Math.max(1, Math.ceil(all.length / PER_PAGE)); if (page > pages) return null;
  const ps = all.slice((page - 1) * PER_PAGE, page * PER_PAGE);
  const canonical = `${SITE}/blog/category/${slug}${page > 1 ? `?page=${page}` : ''}`;
  const pager = pages > 1 ? `<nav class="jr-pager" aria-label="Pages">${page > 1 ? `<a rel="prev" href="/blog/category/${slug}${page > 2 ? `?page=${page - 1}` : ''}">← Newer</a>` : ''}<span>Page ${page} of ${pages}</span>${page < pages ? `<a rel="next" href="/blog/category/${slug}?page=${page + 1}">Older →</a>` : ''}</nav>` : '';
  const html = `${masthead(`<p class="jr-mast-c">${motif(c)}<span>${esc(c.name)}</span></p>`)}${chapterNav(j, slug)}
<h1 class="jr-cat-h">${esc(c.name)}</h1>${c.description ? `<p class="jr-cat-d">${esc(c.description)}</p>` : ''}
${ps.length ? `<ol class="jr-index jr-index-full">${ps.map((p, i) => rowHTML(j, p, (page - 1) * PER_PAGE + i + 1)).join('')}</ol>` : '<p class="jr-cat-d">Articles for this section are being written and reviewed.</p>'}${pager}
${c.occasion ? `<p class="jr-cat-cta">Looking for designs? <a href="/occasions/${esc(c.occasion)}">See ${esc(c.name.toLowerCase())} designs →</a></p>` : ''}`;
  const ld = graph({ '@type': 'CollectionPage', '@id': `${canonical}#page`, name: `${c.name} · NYOTLY Journal`, description: c.description || '', url: canonical, inLanguage: 'en-IN', isPartOf: { '@id': `${SITE}/blog#blog` },
    mainEntity: { '@type': 'ItemList', itemListElement: ps.map((p, i) => ({ '@type': 'ListItem', position: i + 1, url: postUrl(p), name: p.title })) } }, breadcrumbs([['Home', '/'], ['Journal', '/blog'], [c.name, `/blog/category/${slug}`]]));
  return { title: (t => t.length <= 64 ? t : `${c.name}${page > 1 ? ` (page ${page})` : ''} · NYOTLY Journal`)(`${c.name}${page > 1 ? ` (page ${page})` : ''} · Ideas, Tips & Guides · NYOTLY Journal`), description: (d => d.length < 110 ? `${d} Articles on ${c.name.replace('&', 'and').toLowerCase()} from the NYOTLY Journal.` : d)((c.description || '').trim()).trim(), canonical, image: OG, html, ld, robots: ps.length ? undefined : 'noindex, follow' };
}

export function authorPage(j: Journal, slug: string): PageOut | null {
  const a = j.authors.find(x => x.slug === slug); if (!a) return null;
  const ps = j.posts.filter(p => p.author_id === a.id || p.reviewer_id === a.id);
  const canonical = `${SITE}/blog/author/${slug}`;
  const html = `${masthead()}<section class="jr-author-page">${a.avatar_url ? `<img class="jr-av" src="${esc(a.avatar_url)}" alt="${esc(a.name)}" width="96" height="96">` : `<span class="jr-av jr-av-n" aria-hidden="true">${esc(a.name[0] || 'N')}</span>`}
<h1>${esc(a.name)}</h1>${a.role ? `<p class="jr-kicker">${esc(a.role)}</p>` : ''}${a.bio ? `<p class="jr-cat-d">${esc(a.bio)}</p>` : ''}</section>
${ps.length ? `<ol class="jr-index jr-index-full">${ps.map((p, i) => rowHTML(j, p, i + 1)).join('')}</ol>` : ''}`;
  const entity = a.kind === 'person' ? { '@type': 'Person', '@id': `${canonical}#person`, name: a.name, jobTitle: a.role || undefined, description: a.bio || undefined, url: canonical, image: a.avatar_url || undefined, sameAs: a.same_as.length ? a.same_as : undefined, worksFor: { '@id': `${SITE}/#org` } }
    : { '@type': 'Organization', '@id': `${canonical}#team`, name: a.name, description: a.bio || undefined, url: canonical, parentOrganization: { '@id': `${SITE}/#org` } };
  const ld = graph({ '@type': 'ProfilePage', '@id': `${canonical}#page`, url: canonical, name: a.name, mainEntity: entity }, breadcrumbs([['Home', '/'], ['Journal', '/blog'], [a.name, `/blog/author/${slug}`]]));
  return { title: `${a.name} · NYOTLY Journal`, description: (a.bio || `Articles by ${a.name} in the NYOTLY Journal.`).slice(0, 160), canonical, image: OG, html, ld };
}

const CTA: Record<string, [string, string, string]> = {
  wedding: ['Planning the wedding invitation?', 'See interactive wedding invitations with every function, maps and RSVP on one link.', '/occasions/wedding'],
  birthday: ['Making a birthday invitation?', 'Birthday invitation websites with a free full preview of every design.', '/occasions/birthday'],
  housewarming: ['Inviting guests to your new home?', 'Griha Pravesh invitation designs with the muhurat, address and map.', '/occasions/housewarming'],
  puja: ['Inviting family to a puja?', 'Puja and ceremony invitations with the programme, venue and RSVP.', '/occasions/puja'],
  baby: ['Celebrating a little one?', 'Invitations for baby showers, naming ceremonies and more.', '/occasions/baby'],
  christmas: ['Hosting at Christmas?', 'Christmas party, dinner and lunch invitations with an opening guests remember.', '/christmas'],
  'new-years-eve': ['Throwing a New Year’s Eve party?', 'New Year’s Eve invitations with a countdown to midnight and RSVP.', '/new-years-eve'],
};

// JHAYRA gifting note (partner recommendation) — same copy and checked destinations as public/js/partners.js
const GIFT: Record<string, [string, string, string, string]> = {
  wedding: ['The Perfect Invitation Deserves a Thoughtful Gift.', 'Discover personalised gifts, beautiful photo frames and meaningful keepsakes from Jhayra.', 'Explore Wedding Gifts', 'https://www.jhayra.com/shop/wedding'],
  birthday: ['Make Their Day Even More Special.', 'Find thoughtful personalised gifts that make birthdays unforgettable.', 'Discover Birthday Gifts', 'https://www.jhayra.com/shop/occasions'],
  housewarming: ['Celebrate Their New Beginning.', 'Explore premium wall décor and personalised home gifts from Jhayra.', 'Explore Home Gifts', 'https://www.jhayra.com/shop/home-vastu'],
  anniversary: ['Turn Beautiful Memories Into Art.', 'Discover personalised photo frames and keepsakes that celebrate togetherness.', 'Explore Anniversary Gifts', 'https://www.jhayra.com/shop/love-romance'],
};
const giftHTML = (o: string | null | undefined) => {
  const g = o ? GIFT[o] : null; if (!g) return '';
  const href = `${g[3]}?utm_source=nyotly&utm_medium=brand_collaboration&utm_campaign=jhayra_gifting`;
  return `<aside class="pt-card pt-jr is-in" aria-label="Partner recommendation: Jhayra"><div class="pt-copy"><p class="pt-k"><span>A thoughtful gift · curated with Jhayra</span></p><p class="pt-t">${esc(g[0])}</p><p class="pt-b">${esc(g[1])}</p><p class="pt-row"><a class="pt-cta" href="${esc(href)}" target="_blank" rel="sponsored noopener" data-partner="jhayra" data-place="article-${esc(o!)}"><span>${esc(g[2])}</span><span class="pt-arr" aria-hidden="true">→</span><span class="sr-only"> (opens in a new tab)</span></a><span class="pt-note">jhayra.com · a NYOTLY partner</span></p></div></aside>`;
};

/** Article page. `designs` are live NYOTLY designs, used for ::designs blocks and the related designs strip. */
export function articlePage(j: Journal, p: Post, designs: Design[]): PageOut {
  const c = catOf(j, p), a = authorOf(j, p.author_id), rv = authorOf(j, p.reviewer_id);
  const r = render(p.body);
  const byOcc = (o: string) => designs.filter(d => d.category === o || d.occasion === o).slice(0, 3);
  const pick = p.related_designs.length ? designs.filter(d => p.related_designs.includes(d.id)) : c?.occasion ? byOcc(c.occasion) : [];
  let body = r.html.replace(/<div class="jr-designs" data-designs="([a-z-]+)"><\/div>/g, (_: string, o: string) => {
    const ds = byOcc(o); return ds.length ? `<div class="jr-designs"><p class="jr-designs-k">NYOTLY designs for this occasion</p><div class="lb-grid jr-designs-g">${ds.map((d, i) => cardHTML(d, i)).join('')}</div></div>` : '';
  });
  const related = (p.related_slugs.length ? p.related_slugs.map(s => j.posts.find(x => x.slug === s && x.lang === p.lang)).filter(Boolean) as Post[] : [])
    .concat(j.posts.filter(x => x.id !== p.id && x.lang === p.lang && x.category === p.category)).filter((x, i, arr) => x.id !== p.id && arr.findIndex(y => y.id === x.id) === i).slice(0, 4);
  const cta = c?.occasion ? CTA[c.occasion] : ['Make an invitation guests remember', 'Interactive invitation websites for Indian celebrations — preview any design free.', '/invitations'];
  const trans = j.posts.filter(x => x.id !== p.id && ((p.translation_of && (x.id === p.translation_of || x.translation_of === p.translation_of)) || x.translation_of === p.id));
  const hreflang = trans.length ? [p, ...trans].map(x => `<link rel="alternate" hreflang="${x.lang === 'en' ? 'en-IN' : x.lang + '-IN'}" href="${postUrl(x)}">`).join('') + `<link rel="alternate" hreflang="x-default" href="${postUrl([p, ...trans].find(x => x.lang === 'en') || p)}">` : '';
  const canonical = p.canonical_url || postUrl(p);
  const image = p.og_image || p.hero_image || OG;
  const toc = r.toc.length > 2 ? `<nav class="jr-toc" aria-label="In this article"><details><summary>In this article</summary><ol>${r.toc.map((t: { id: string; text: string }) => `<li><a href="#${t.id}">${esc(t.text)}</a></li>`).join('')}</ol></details></nav>` : '';
  const html = `<div class="jr-progress" aria-hidden="true"><i></i></div>
<nav class="jr-crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/blog">Journal</a>${c ? `<span aria-hidden="true">/</span><a href="/blog/category/${esc(c.slug)}">${esc(c.name)}</a>` : ''}</nav>
<article class="jr-article" lang="${p.lang === 'en' ? 'en-IN' : p.lang}" data-slug="${esc(p.slug)}" data-cat="${esc(c?.slug || '')}">
<header class="jr-head">${c ? `<p class="jr-kicker"><a href="/blog/category/${esc(c.slug)}">${esc(c.name)}</a></p>` : ''}<h1 class="jr-h1">${esc(p.title)}</h1>${p.dek ? `<p class="jr-dek">${esc(p.dek)}</p>` : ''}${byline(j, p)}
${trans.length ? `<p class="jr-langs">Also in: ${trans.map(x => `<a href="${postPath(x)}" hreflang="${esc(x.lang)}">${x.lang === 'hi' ? 'हिन्दी' : esc(x.lang)}</a>`).join(' · ')}</p>` : ''}</header>
${p.hero_image ? `<figure class="jr-hero">${imgTag(p.hero_image, p.hero_alt || '', 'jr-img', true)}${p.hero_alt ? '' : ''}</figure>` : `<div class="jr-hero-orn" aria-hidden="true">${motif(c)}<span class="jr-rule"></span></div>`}
<div class="jr-wrap">${toc}<div class="jr-body">${body}</div></div>
<aside class="jr-cta" aria-label="From NYOTLY"><p class="jr-cta-t">${esc(cta[0])}</p><p>${esc(cta[1])}</p><a class="jr-cta-b" href="${esc(cta[2])}" data-cta="article">Explore designs →</a></aside>
${giftHTML(c?.occasion)}
${pick.length && !r.designs.length ? `<section class="jr-designs" aria-label="Related invitation designs"><p class="jr-designs-k">Related NYOTLY designs</p><div class="lb-grid jr-designs-g">${pick.slice(0, 3).map((d, i) => cardHTML(d, i)).join('')}</div></section>` : ''}
<footer class="jr-foot">${a ? `<div class="jr-author">${a.avatar_url ? `<img class="jr-av" src="${esc(a.avatar_url)}" alt="" width="56" height="56" loading="lazy">` : `<span class="jr-av jr-av-n" aria-hidden="true">${esc(a.name[0] || 'N')}</span>`}<div><p class="jr-author-n"><a href="/blog/author/${esc(a.slug)}">${esc(a.name)}</a></p>${a.role ? `<p class="jr-author-r">${esc(a.role)}</p>` : ''}${a.bio ? `<p class="jr-author-b">${esc(a.bio)}</p>` : ''}</div></div>` : ''}
<p class="jr-share">Share: <a href="https://wa.me/?text=${encodeURIComponent(`${p.title} ${postUrl(p)}`)}" rel="noopener" target="_blank">WhatsApp</a> · <button type="button" class="jr-copylink" data-url="${esc(postUrl(p))}">Copy link</button></p></footer>
</article>
${related.length ? `<section class="jr-related" aria-labelledby="jr-rel-h"><h2 id="jr-rel-h">Keep reading</h2><ol class="jr-index">${related.map(x => rowHTML(j, x)).join('')}</ol></section>` : ''}`;
  const pubIso = pubDate(p), modIso = p.updated_display && p.updated_display > pubIso ? p.updated_display : pubIso;
  const authorLD = a ? (a.kind === 'person' ? { '@type': 'Person', name: a.name, url: `${SITE}/blog/author/${a.slug}`, ...(a.same_as.length ? { sameAs: a.same_as } : {}) } : { '@type': 'Organization', name: a.name, url: `${SITE}/blog/author/${a.slug}` }) : { '@id': `${SITE}/#org` };
  const ld = graph(ORG, WEBSITE, {
    '@type': 'BlogPosting', '@id': `${postUrl(p)}#article`, headline: p.title.slice(0, 110), description: p.meta_description || p.dek || '', url: postUrl(p), mainEntityOfPage: canonical,
    inLanguage: p.lang === 'en' ? 'en-IN' : `${p.lang}-IN`, datePublished: pubIso, dateModified: modIso, author: authorLD, ...(rv ? { editor: { '@type': rv.kind === 'person' ? 'Person' : 'Organization', name: rv.name } } : {}),
    publisher: { '@id': `${SITE}/#org` }, isPartOf: { '@id': `${SITE}/blog#blog` }, articleSection: c?.name, keywords: p.tags.length ? p.tags.join(', ') : undefined, wordCount: r.words,
    image: { '@type': 'ImageObject', url: image.startsWith('http') ? image : SITE + image, ...(p.hero_alt ? { caption: p.hero_alt } : {}) },
  }, breadcrumbs([['Home', '/'], ['Journal', '/blog'], ...(c ? [[c.name, `/blog/category/${c.slug}`] as [string, string]] : []), [p.title, postPath(p)]]));
  const head = `<meta property="og:type" content="article"><meta property="article:published_time" content="${esc(pubIso)}"><meta property="article:modified_time" content="${esc(modIso)}">${c ? `<meta property="article:section" content="${esc(c.name)}">` : ''}<meta name="twitter:title" content="${esc(p.seo_title || p.title)}"><meta name="twitter:description" content="${esc(p.meta_description || p.dek || '')}"><meta name="twitter:image" content="${esc(image.startsWith('http') ? image : SITE + image)}">${hreflang}`;
  return { title: p.seo_title || `${p.title} · NYOTLY Journal`, description: p.meta_description || p.dek || '', canonical, image: image.startsWith('http') ? image : SITE + image, html, ld, head };
}

/** RSS 2.0 feed of the latest published articles. */
export function feedXml(j: Journal): string {
  const x = (s: string) => esc(s);
  return `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>NYOTLY Journal</title><link>${SITE}/blog</link><atom:link href="${SITE}/blog/feed.xml" rel="self" type="application/rss+xml"/><description>Stories, inspiration and thoughtful guidance for every celebration.</description><language>en-in</language>
${j.posts.slice(0, 30).map(p => `<item><title>${x(p.title)}</title><link>${postUrl(p)}</link><guid isPermaLink="true">${postUrl(p)}</guid><pubDate>${new Date(pubDate(p)).toUTCString()}</pubDate><description>${x(p.meta_description || p.dek || '')}</description></item>`).join('\n')}
</channel></rss>\n`;
}

/** Sitemap entries: the journal home, categories with articles, articles (canonical, published, indexable only). */
export function journalUrls(j: Journal): { loc: string; lastmod?: string }[] {
  const out: { loc: string; lastmod?: string }[] = [{ loc: `${SITE}/blog`, lastmod: isoDay(j.posts[0] ? (j.posts[0].updated_display || pubDate(j.posts[0])) : '') || undefined }];
  for (const c of j.categories) if (j.posts.some(p => p.category === c.slug)) out.push({ loc: `${SITE}/blog/category/${c.slug}` });
  for (const p of j.posts) if (!p.canonical_url || p.canonical_url === postUrl(p)) out.push({ loc: postUrl(p), lastmod: isoDay(p.updated_display && p.updated_display > pubDate(p) ? p.updated_display : pubDate(p)) });
  return out;
}
export const supersededGuides = (j: Journal) => new Map(j.posts.filter(p => p.supersedes).map(p => [p.supersedes as string, postPath(p)]));
