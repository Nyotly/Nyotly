import { index } from '../public/engine/templates/index.js';
import { GUIDES } from './guides';
// Occasion catalogue: read from Supabase (server key), assembled once and cached at the edge.
import type { Env } from './worker';
import { liveDesigns, OCCASION_CONTENT, SITE } from './seo';
import { designsIn, indexableUrls } from './occasion-pages';

export interface Cat { slug: string; name: string; description: string | null; icon: string | null; image: string | null; parent: string | null; sort: number; featured: boolean; text?: boolean }
export interface Occ { slug: string; name: string; description: string | null; kind: string; primary: string | null; categories: string[]; aliases: string[]; traditions: string[]; supportsAge: boolean; sort: number; season?: string[]; text?: boolean }
export interface Trad { slug: string; name: string; description: string | null; group: string; parent: string | null; languages: string[]; sort: number }
export interface Product { id: string; name: string; status: string; sort: number }
export interface Tpl { id: string; status: string; product: string; sort: number; price?: number | null }
export interface Catalogue { products: Product[]; templates: Tpl[]; categories: Cat[]; occasions: Occ[]; traditions: Trad[]; functions: Record<string, string[]>; templateOccasions: Record<string, string[]>; templateTraditions: Record<string, string[]>; ranks?: Ranks; generatedAt: string }

/** Real rankings for the designs page — ids only, never counts.
 *  newest: by when the design was added. top: live paid orders (shown only once there are at least 3 in all).
 *  trending: design previews and picks by real visitors over 14 days (shown only once there are at least 20). */
export interface Ranks { newest: string[]; top: string[]; trending: string[] }
async function ranks(env: Env, tpls: any[]): Promise<Ranks> {
  const live = new Set(tpls.filter((t: any) => t.status === 'published').map((t: any) => t.id));
  const newest = tpls.filter((t: any) => live.has(t.id)).sort((a: any, b: any) => (b.created_at || '').localeCompare(a.created_at || '')).slice(0, 4).map((t: any) => t.id);
  const tally = (rows: any[], k: string) => { const m = new Map<string, number>(); for (const r of rows) if (live.has(r[k])) m.set(r[k], (m.get(r[k]) || 0) + 1); return m; };
  const rank = (m: Map<string, number>, min: number, each: number) => { let n = 0; m.forEach(v => (n += v)); return n < min ? [] : [...m].filter(([, v]) => v >= each).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([k]) => k); };
  let top: string[] = [], trending: string[] = [];
  try { top = rank(tally(await get<any>(env, 'orders?select=template_id&status=eq.paid&mode=eq.live&limit=10000'), 'template_id'), 3, 1); } catch {}
  try {
    const since = new Date(Date.now() - 14 * 864e5).toISOString();
    trending = rank(tally(await get<any>(env, `analytics_events?select=design&event=in.(design_preview,design_select)&internal=is.false&design=not.is.null&at=gte.${since}&limit=20000`), 'design'), 20, 3);
  } catch {}
  return { newest, top, trending };
}

const TTL = 120; // seconds; admin edits (including prices) appear within 2 minutes on busy pages, else on the next visit (see STALE)

async function get<T>(env: Env, path: string): Promise<T[]> {
  const r = await fetch(`${env.SUPABASE_URL}/rest/v1/${path}`, { headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}` } });
  if (!r.ok) throw new Error(`catalogue ${r.status}`);
  return r.json();
}

/** A whole table, however long: the database answers at most 1,000 rows at a time. */
async function all(env: Env, path: string): Promise<any[]> {
  const out: any[] = [];
  for (let at = 0; ; at += 1000) { const rows = await get<any>(env, `${path}&limit=1000&offset=${at}`); out.push(...rows); if (rows.length < 1000) return out; }
}

/** The page text of one category or occasion (kept out of the catalogue that every page carries). */
export interface PageText { name: string; description: string | null; seo_title: string; seo_description: string | null; h1: string | null; intro: string | null; tips?: string | null; related?: string[] | null }
export async function pageText(env: Env, ctx: ExecutionContext, table: 'occasions' | 'occasion_categories', slug: string): Promise<PageText | null> {
  const cache = (caches as any).default as Cache, key = new Request(`https://cache.nyotly.internal/text/v1/${table}/${slug}`);
  const hit = await cache.match(key); if (hit) return hit.json();
  const extra = table === 'occasions' ? ',tips,related' : '';
  const row = (await get<PageText>(env, `${table}?slug=eq.${encodeURIComponent(slug)}&seo_title=not.is.null&select=name,description,seo_title,seo_description,h1,intro${extra}`))[0] || null;
  ctx.waitUntil(cache.put(key, new Response(JSON.stringify(row), { headers: { 'Content-Type': 'application/json', 'Cache-Control': 'public, max-age=600' } })));
  return row;
}

async function build(env: Env): Promise<Catalogue> {
  const [products, tpls, cats, occs, links, aliases, trads, otrad, fns, tocc, ttrad] = await Promise.all([
    get<any>(env, 'products?select=id,name,status,sort&order=sort'),
    get<any>(env, 'templates?select=id,status,product_id,sort,created_at,price_inr&id=not.in.(studio-wedding-001,studio-celebration-001)&order=sort'),
    get<any>(env, 'occasion_categories?is_active=eq.true&select=id,slug,name,description,icon,image_url,parent_id,sort,is_featured,seo_title&order=sort'),
    get<any>(env, 'occasions?is_active=eq.true&select=id,slug,name,description,kind,primary_category_id,supports_age,sort,seo_title,season&order=sort'),
    all(env, 'occasion_category_links?select=occasion_id,category_id,sort&order=sort,occasion_id,category_id'),
    all(env, 'occasion_aliases?select=occasion_id,alias&order=id'),
    get<any>(env, 'traditions?is_active=eq.true&select=id,slug,name,description,group_name,parent_id,languages,sort&order=sort'),
    get<any>(env, 'occasion_traditions?status=eq.confirmed&select=occasion_id,tradition_id'),
    get<any>(env, 'occasion_functions?select=parent_occasion_id,function_occasion_id,sort&order=sort'),
    all(env, 'template_occasions?select=template_id,occasion_id&order=template_id,occasion_id'),
    get<any>(env, 'template_traditions?select=template_id,tradition_id')
  ]);
  const cBy = new Map(cats.map((c: any) => [c.id, c])), oBy = new Map(occs.map((o: any) => [o.id, o])), tBy = new Map(trads.map((t: any) => [t.id, t]));
  const group = <T>(rows: any[], key: string, val: (r: any) => T | undefined) => {
    const m = new Map<string, T[]>(); for (const r of rows) { const v = val(r); if (v === undefined) continue; (m.get(r[key]) || m.set(r[key], []).get(r[key])!).push(v); } return m;
  };
  const catsOf = group<string>(links, 'occasion_id', r => (cBy.get(r.category_id) as any)?.slug);
  const aliasOf = group<string>(aliases, 'occasion_id', r => r.alias);
  const tradOf = group<string>(otrad, 'occasion_id', r => (tBy.get(r.tradition_id) as any)?.slug);
  const functions: Record<string, string[]> = {};
  for (const f of fns) { const p = oBy.get(f.parent_occasion_id) as any, c = oBy.get(f.function_occasion_id) as any; if (p && c) (functions[p.slug] ||= []).push(c.slug); }
  const templateOccasions: Record<string, string[]> = {}, templateTraditions: Record<string, string[]> = {};
  for (const r of tocc) { const o = oBy.get(r.occasion_id) as any; if (o) (templateOccasions[r.template_id] ||= []).push(o.slug); }
  for (const r of ttrad) { const t = tBy.get(r.tradition_id) as any; if (t) (templateTraditions[r.template_id] ||= []).push(t.slug); }
  return {
    products: products.map((p: any) => ({ id: p.id, name: p.name, status: p.status, sort: p.sort })),
    templates: tpls.map((t: any) => ({ id: t.id, status: t.status, product: t.product_id, sort: t.sort, price: t.price_inr ?? null })),
    categories: cats.filter((c: any) => !c.parent_id || cBy.has(c.parent_id)).map((c: any) => ({ slug: c.slug, name: c.name, description: c.description, icon: c.icon, image: c.image_url, parent: c.parent_id ? (cBy.get(c.parent_id) as any).slug : null, sort: c.sort, featured: c.is_featured, ...(c.seo_title ? { text: true } : {}) })),
    occasions: occs.filter((o: any) => (catsOf.get(o.id) || []).length).map((o: any) => ({ slug: o.slug, name: o.name, description: o.description, kind: o.kind, primary: o.primary_category_id ? (cBy.get(o.primary_category_id) as any)?.slug ?? null : null, categories: catsOf.get(o.id) || [], aliases: aliasOf.get(o.id) || [], traditions: tradOf.get(o.id) || [], supportsAge: o.supports_age, sort: o.sort, ...(o.season?.length ? { season: o.season } : {}), ...(o.seo_title ? { text: true } : {}) })),
    traditions: trads.map((t: any) => ({ slug: t.slug, name: t.name, description: t.description, group: t.group_name, parent: t.parent_id ? (tBy.get(t.parent_id) as any)?.slug ?? null : null, languages: t.languages || [], sort: t.sort })),
    functions, templateOccasions, templateTraditions, ranks: await ranks(env, tpls), generatedAt: new Date().toISOString()
  };
}

const STALE = 1800; // an older copy may be shown once, up to half an hour old, while a fresh one is fetched behind the scenes
/** `fresh`: never use an older copy (pages where a price is about to be paid). */
export async function getCatalogue(env: Env, ctx?: ExecutionContext, fresh = false): Promise<Catalogue> {
  const cache = (caches as any).default as Cache, key = new Request('https://cache.nyotly.internal/catalogue/v5');
  const save = (data: Catalogue) => cache.put(key, new Response(JSON.stringify(data), { headers: { 'Content-Type': 'application/json', 'Cache-Control': `public, max-age=${ctx ? STALE : TTL}` } }));
  const hit = await cache.match(key);
  if (hit) {
    const old = await hit.json() as Catalogue;
    const known = new Set(old.templates.map(t => t.id)), whole = index.every(d => known.has(d.id));   // not whole: a design is being published; its page must not say “not found” for long
    if (Date.now() - Date.parse(old.generatedAt) < (whole ? TTL : 10) * 1000) return old;
    if (ctx && !fresh && whole) { ctx.waitUntil(build(env).then(save).catch(() => {})); return old; }   // the visitor never waits for the database
  }
  const data = await build(env), put = save(data).catch(() => {});
  ctx ? ctx.waitUntil(put) : await put;
  return data;
}

/* ───────── routing for /occasions/* ───────── */
export type Route =
  | { kind: 'index' }
  | { kind: 'category'; cat: Cat }
  | { kind: 'occasion'; cat: Cat; occ: Occ }
  | { kind: 'tradition'; cat: Cat; trad: Trad }
  | { kind: 'missing' };

export function resolve(c: Catalogue, parts: string[]): Route {
  if (!parts.length) return { kind: 'index' };
  const cat = c.categories.find(x => x.slug === parts[0]);
  if (!cat) return { kind: 'missing' };
  if (parts.length === 1) return { kind: 'category', cat };
  if (parts.length !== 2) return { kind: 'missing' };
  if (cat.slug === 'wedding') { const trad = c.traditions.find(t => t.slug === parts[1]); if (trad) return { kind: 'tradition', cat, trad }; }
  const occ = c.occasions.find(o => o.slug === parts[1] && o.categories.includes(cat.slug));
  return occ ? { kind: 'occasion', cat, occ } : { kind: 'missing' };
}

const clip = (s: string, n = 155) => (s.length > n ? s.slice(0, n - 1).trimEnd() + '…' : s);
export function seo(c: Catalogue, r: Route): { title: string; description: string; canonical: string; h1: string } {
  const base = 'https://nyotly.com/occasions';
  switch (r.kind) {
    case 'index': return { title: 'All Occasions · Digital Invitations for Every Celebration · NYOTLY', description: 'Explore digital invitations for weddings, birthdays, festivals, pujas, baby celebrations, corporate events and more — Indian and international occasions.', canonical: base, h1: 'Every Occasion' };
    case 'category': return { title: `${r.cat.name} Invitations · NYOTLY`, description: clip(r.cat.description || `Digital invitations for ${r.cat.name.toLowerCase()}.`), canonical: `${base}/${r.cat.slug}`, h1: r.cat.name };
    case 'occasion': {
      const canonicalCat = r.occ.primary && r.occ.categories.includes(r.occ.primary) ? r.occ.primary : r.cat.slug;
      const aka = r.occ.aliases.length ? ` Also known as ${r.occ.aliases.slice(0, 3).join(', ')}.` : '';
      return { title: `${r.occ.name} Invitation · Digital & Interactive · NYOTLY`, description: clip(r.occ.description || `Create a beautiful digital ${r.occ.name} invitation with NYOTLY — personalise, share one link and collect RSVPs.${aka}`), canonical: `${base}/${canonicalCat}/${r.occ.slug}`, h1: `${r.occ.name} Invitations` };
    }
    case 'tradition': return { title: `${r.trad.name} Wedding Invitations · NYOTLY`, description: clip(r.trad.description || `Digital wedding invitations for ${r.trad.name} weddings — every function, beautifully presented.`), canonical: `${base}/wedding/${r.trad.slug}`, h1: `${r.trad.name} Wedding Invitations` };
    default: return { title: 'Occasion not found · NYOTLY', description: 'This occasion page does not exist.', canonical: base, h1: 'Occasion not found' };
  }
}

/** Public, cacheable site settings injected into every page (product switches, live templates, launch categories). */
export function siteData(c: Catalogue) {
  // only what a page needs: designs on sale, with their order and price (everything else about a design is in its index line)
  return { products: c.products, templates: c.templates.filter(t => t.status === 'published').map(t => ({ id: t.id, status: t.status, product: t.product, sort: t.sort, ...(t.price ? { price: t.price } : {}) })), categories: c.categories.filter(x => !x.parent).map(x => x.slug) };
}
/** Legacy ?format= keys used by older links → product ids. */
export const FORMAT_TO_PRODUCT: Record<string, string> = { website: 'interactive-website', card: 'digital-card', video: 'video', print: 'print' };

/** Only canonical, indexable public pages: main pages, live design pages, occasion categories that have live designs. */
export function sitemapXml(c: Catalogue): string {
  const ds = liveDesigns(c);
  const urls = ['', 'invitations', 'signature', 'wedding-card-designer', 'birthday-card-designer', 'housewarming-card-designer', 'create', 'create-your-own-invitation', 'free-pdf-invitation', 'video-invitation', 'online-rsvp', 'occasions', 'finder', 'pricing', 'features', 'about', 'help', 'contact', 'terms', 'privacy', 'refund-policy', 'delivery-policy'].map(u => `${SITE}/${u}`.replace(/\/$/, '/'));
  urls.push(`${SITE}/guides`, ...GUIDES.map(g => `${SITE}/guides/${g.slug}`));
  for (const d of ds) urls.push(d.url);
  for (const k of new Set([...ds.map(d => d.category), ...c.categories.filter(x => !x.parent && designsIn(c, ds, x.slug).length).map(x => x.slug)])) if ((OCCASION_CONTENT[k] || c.categories.some(x => x.slug === k && x.text)) && k !== 'christmas' && k !== 'new-years-eve') urls.push(`${SITE}/occasions/${k}`);
  for (const k of ['christmas', 'new-years-eve']) if (ds.some(d => d.category === k)) urls.push(`${SITE}/${k}`);   // seasonal collection pages
  urls.push(...indexableUrls(c, ds));
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${[...new Set(urls)].map(u => `  <url><loc>${u}</loc></url>`).join('\n')}\n</urlset>\n`;
}
