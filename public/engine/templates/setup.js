// What every design gets, whether it is loaded with all the others (registry.js) or on its own (loadTemplate).
import { musicSection } from '../songs.js';

// Engine-standard features every template inherits without extra work.
/** Temporary site-wide price (₹) — every design, every order. null = each design's own price. */
export const PRICE_OVERRIDE = null;
/** Prices set by the admin (Command Centre → Designs → Prices). In the browser they arrive with the page
 *  (#nyotly-site-data, added by the Worker); the Worker itself reads them from the database for checkout. */
const ADMIN_PRICES = (() => {
  try { const el = globalThis.document?.getElementById('nyotly-site-data'); if (!el) return {};
    return Object.fromEntries((JSON.parse(el.textContent).templates || []).filter(t => Number.isInteger(t.price) && t.price > 0).map(t => [t.id, t.price])); } catch { return {}; }
})();

export function withEngineFeatures(config) {
  const price = ADMIN_PRICES[config.id] ?? PRICE_OVERRIDE;
  if (price != null && config.catalogue) config.catalogue = { ...config.catalogue, price };
  if (!config.schema.sections.some(s => s.key === 'music')) config.schema.sections.push(musicSection(config.id));
  config.assets ||= {};   // a design without sample photographs still has a photo picker
  config.music = { volume: .35, fadeInMs: 2500, ...(config.music || {}) };
  return config;
}

/** A rebuilt design keeps the look it had (was/config.js, was/theme.css) for the invitations made before it was rebuilt (config.since).
 *  inv: { made, look, isDemo } of a saved invitation; nothing for previews and new drafts, which show the design as it is now.
 *  The owner's own choice (content.page.look) wins. A missing or odd date counts as old: nobody's invitation changes by itself. */
export function wantsFormer(config, inv) {
  if (!config?.since || !inv || inv.isDemo) return false;
  if (inv.look === 'new' || inv.look === 'was') return inv.look === 'was';
  return !(Date.parse(inv.made) >= Date.parse(config.since));
}
/** Which kept look: a design rebuilt twice also keeps its first one (was0/), for invitations made before config.first; one rebuilt three times also the look in between (was1/), for those made before config.mid. */
export const formerDir = (config, inv) => { const before = d => d && !(Date.parse(inv?.made) >= Date.parse(d)); return before(config.first) ? 'was0' : before(config.mid) ? 'was1' : 'was'; };
const FORMER = new Map();
async function former(config, dir) {
  const base = `/engine/templates/${config.id}/${dir}`;
  if (!FORMER.has(base)) { const load = q => import(`${base}/config.js${q}`); const w = { ...(await load('').catch(() => load('?again'))).default }; w.since = config.since; w.former = true; w.dir = dir; w.theme = { ...w.theme, stylesheet: `${base}/theme.css` }; FORMER.set(base, withEngineFeatures(w)); }
  return FORMER.get(base);
}

/** One design only. A guest's phone never downloads the other designs. Resolves to null when there is no such design. */
export async function loadTemplate(id, inv) { const c = await current(id); return wantsFormer(c, inv) ? former(c, formerDir(c, inv)) : c; }
async function current(id) {
  if (!/^[a-z0-9]+(-[a-z0-9]+)+$/.test(id || '')) return null;
  const path = `/engine/templates/${id}/config.js`;
  try { return withEngineFeatures((await import(path)).default); }
  catch {   // no such design, or a dropped connection: ask once more before giving up
    const r = await fetch(path).catch(() => null);
    if (!r) throw new Error('offline');
    if (!r.ok || !(r.headers.get('Content-Type') || '').includes('javascript')) return null;
    return withEngineFeatures((await import(`${path}?again`)).default);
  }
}
