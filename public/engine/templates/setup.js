// What every design gets, whether it is loaded with all the others (registry.js) or on its own (loadTemplate).
import { musicSection } from '../music/library.js';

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
  config.music = { volume: .35, fadeInMs: 2500, ...(config.music || {}) };
  return config;
}

/** One design only. A guest's phone never downloads the other designs. Resolves to null when there is no such design. */
export async function loadTemplate(id) {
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
