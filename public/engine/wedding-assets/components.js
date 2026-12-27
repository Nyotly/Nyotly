// Reusable artwork components for wedding invitations. Every component takes one options object and returns an element:
//   asset      an asset ID (or an asset object); an unknown ID gives null, so a page never shows a broken picture
//   alt        words for screen readers; without it the picture is treated as decoration
//   width      any CSS size · sizes that suit the piece are the default      x, y, rotate, z   position inside a positioned parent
//   motion     'float' | 'sway' | 'glow' | 'rise' (stands still for guests who prefer less motion)      delay, duration   seconds
//   eager      true for the first screen; everything else loads as it comes near
// Load /engine/wedding-assets/components.css with them.
import { getWeddingAsset, getWeddingAssets, getDressPalette } from './index.js';
const px = v => typeof v === 'number' ? `${v}px` : v;
function el(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) if (v != null && v !== false) k === 'text' ? e.textContent = v : k === 'style' ? Object.entries(v).forEach(([p, x]) => x != null && e.style.setProperty(p, String(x))) : e.setAttribute(k, v === true ? '' : v);
  e.append(...kids.flat().filter(Boolean)); return e;
}
const find = a => typeof a === 'string' ? getWeddingAsset(a) : a || null;
function picture(a, { alt = '', eager } = {}) { return el('img', { src: a.src, width: a.width, height: a.height, alt, loading: eager ? 'eager' : 'lazy', decoding: 'async', fetchpriority: eager ? 'high' : null, draggable: 'false' }); }
function place(kind, o, ...kids) {
  const at = o.x != null || o.y != null;
  return el(o.tag || 'div', { class: ['wa', `wa-${kind}`, o.motion && `wa-m-${o.motion}`, at && 'wa-at', o.class].filter(Boolean).join(' '), 'aria-hidden': o.alt || o.caption || o.label ? null : 'true',
    style: { width: px(o.width), left: px(o.x), top: px(o.y), rotate: o.rotate != null ? `${o.rotate}deg` : null, 'z-index': o.z, '--wa-delay': o.delay != null ? `${o.delay}s` : null, '--wa-time': o.duration != null ? `${o.duration}s` : null } }, ...kids);
}
const single = (kind, dflt) => (o = {}) => { const a = find(o.asset || dflt); return a && place(kind, o, picture(a, o), o.caption ? el('p', { class: 'wa-cap', text: o.caption }) : null); };

export const WeddingCharacter = single('character', 'bride-maroon-standing-a');
export const WeddingEventIllustration = single('event', 'event-haldi');
export const VenueIllustration = single('venue', 'palace-front');
export const WeddingStationery = (o = {}) => { const a = find(o.asset || 'scroll-gold-tassels'); return a && place('stationery', o, picture(a, o), o.content ? el('div', { class: 'wa-on' }, o.content) : null); };
export const FloralDecoration = (o = {}) => { const e = single('floral', 'floral-corner-left')(o); if (e && o.flip) e.classList.add('wa-flip'); return e; };
export const OrnamentalDivider = single('divider', 'ornament-lotus-scroll');
/* one couple picture, or a bride and a groom standing side by side */
export function WeddingCouple(o = {}) {
  if (!o.bride && !o.groom) return single('couple', 'couple-namaste-b')(o);
  const b = find(o.bride), g = find(o.groom); if (!b || !g) return null;
  const pics = [picture(b, { eager: o.eager, alt: o.alt }), picture(g, { eager: o.eager })]; [b, g].forEach((a, i) => { pics[i].style.flex = `${(a.width / a.height).toFixed(3)} 1 0`; });   // same height, side by side
  return place('couple wa-pair', o, pics);
}
/* people: [{ asset, name, relation }] · names always come from the family, never from the artwork */
export const FamilyGallery = ({ people = [], ...o } = {}) => { const list = people.map(p => [p, find(p.asset)]).filter(([, a]) => a); return list.length ? place('family', { tag: 'ul', label: true, ...o }, list.map(([p, a]) => el('li', {}, el('span', { class: 'wa-arch' }, picture(a, { alt: p.name || '' })), p.name ? el('b', { text: p.name }) : null, p.relation ? el('small', { text: p.relation }) : null))) : null; };
/* the family's own photograph or text inside a frame */
export const WeddingFrame = (o = {}) => { const a = find(o.asset || 'frame-floral-ring'); return a && place('frame', { label: true, ...o }, el('div', { class: `wa-in${o.round === false ? '' : ' is-round'}`, style: { inset: o.inset || '13%' } }, o.content), picture(a, { eager: o.eager })); };
export const PhotoGalleryFrame = ({ photo, alt = '', ...o } = {}) => { if (!photo) return null; const im = el('img', { src: photo, alt, loading: 'lazy', decoding: 'async', class: 'wa-photo' }); return WeddingFrame({ asset: 'frame-floral-ring', ...o, content: im }); };
/* outfits and colours for an event: women, men, or both */
export function DressCodeIllustration({ event = 'haldi', people = ['women', 'men'], label, mood = true, ...o } = {}) {
  const pal = getDressPalette(event), figs = people.map(w => find(`outfit-${w}-${event}`)).filter(Boolean); if (!figs.length) return null;
  return place('dress', { tag: 'figure', label: true, ...o }, el('div', { class: 'wa-dress-f' }, figs.map(a => picture(a, { alt: a.name }))),
    el('figcaption', {}, label ? el('b', { text: label }) : null, mood && pal ? el('span', { text: pal.mood }) : null, pal ? el('span', { class: 'wa-dots', 'aria-hidden': 'true' }, pal.colours.map(c => el('i', { style: { background: c } }))) : null));
}
/* a few falling or floating pieces over a section; the parent needs position: relative */
export function FloatingParticle({ asset = 'blossom-jasmine-2', count = 8, size = 22, fall = true, ...o } = {}) {
  const a = find(asset); if (!a) return null; const n = Math.max(1, Math.min(24, count | 0));
  return place(`particles${fall ? ' is-fall' : ''}`, o, Array.from({ length: n }, (_, i) => el('img', { src: a.src, alt: '', loading: 'lazy', decoding: 'async', style: { left: `${(i * 37 + 7) % 97}%`, top: fall ? null : `${(i * 53 + 9) % 92}%`, width: `${Math.round(size * (.6 + (i % 4) * .2))}px`, '--wa-delay': `${-(i * 2.3).toFixed(1)}s`, '--wa-time': `${11 + (i % 5) * 2}s` } })));
}
export const DecorativeBackground = ({ opacity = 1, position = '50% 100%', ...o } = {}) => { const a = find(o.asset || 'palace-in-clouds'); if (!a) return null; const e = place('background', o, picture(a, o)); e.firstChild.style.opacity = opacity; e.firstChild.style.objectPosition = position; return e; };
export { getWeddingAsset, getWeddingAssets, getDressPalette };
