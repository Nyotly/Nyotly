// NYOTLY wedding artwork registry. Create once, catalogue once, reuse in every wedding invitation.
//   getWeddingAsset('outfit-women-haldi')                     one piece, by its ID (null if there is none)
//   getWeddingAssets('floral-elements')                       a whole category ('12-floral-elements' and 'dress-code' also work)
//   getWeddingAssets('haldi', { tags: ['women'] })            by tag, narrowed by more tags
//   getDressPalette('mehendi')                                the colours and mood of an event
// Works in the browser, the Worker and Node. The full catalogue (usage, source, notes) is /assets/nyotly-wedding/asset-manifest.json.
import { CATEGORIES, PALETTES, ROWS } from './data.js';
const make = ([id, c, src, width, height, f, name, tags]) => Object.freeze({ id, name, category: CATEGORIES[c], src, png: src.startsWith('/assets/') && !(f & 16) ? src.replace(/\.webp$/, '.png') : null, width, height,
  transparent: !!(f & 1), animationReady: !!(f & 2), scene: !!(f & 4), ready: !(f & 8), tags: Object.freeze(tags.split(' ').filter(Boolean)) });
let byId; const all = () => byId || (byId = new Map(ROWS.map(r => [r[0], make(r)])));
const ALIAS = { 'dress-code': 'dress-code-fashion', palace: 'palace-and-architecture', mandap: 'wedding-mandap', events: 'wedding-events', rituals: 'wedding-rituals', baraat: 'baraat-and-celebrations', ganesh: 'ganesh-and-pooja', pooja: 'ganesh-and-pooja', florals: 'floral-elements', opening: 'opening-and-envelope', stationery: 'invitation-stationery', animation: 'animation-assets', family: 'family-moments' };
export const weddingCategories = () => [...CATEGORIES];
export const getWeddingAsset = id => all().get(id) || null;
export function getWeddingAssets(query = '', { tags = [], transparent, animationReady, includeDrafts = false } = {}) {
  const q = String(query).toLowerCase().replace(/^\d\d-/, ''), cat = CATEGORIES.includes(q) ? q : ALIAS[q] || null;
  return [...all().values()].filter(a => (includeDrafts || a.ready) && (!q || (cat ? a.category === cat : a.tags.includes(q))) && tags.every(t => a.tags.includes(t))
    && (transparent == null || a.transparent === transparent) && (animationReady == null || a.animationReady === animationReady));
}
export const getDressPalette = event => PALETTES[String(event).toLowerCase()] || null;
