// NYOTLY Studio — turns a design document (model.js) into the page. The editor, the preview and the guest's invitation all use
// this one file, so what the owner sees is what guests get. Everything is built with createElement and checked values: no HTML from the document.
import { h, sections, fmtDate, timeOf, longDate, namesText } from '../render.js';
import { eventInstant } from '../schema.js';
import { FONT, familiesFor, fontUrl, langOf, stackOf } from './fonts.js';
import { KINDS, videoOf } from './model.js';

const TEX = '/engine/studio/tex/';
/** Outlines in a 100 × 100 box, stretched to the object. */
export const PATHS = {
  circle: 'M50 0a50 50 0 1 0 0 100a50 50 0 1 0 0-100z', oval: 'M50 0a50 50 0 1 0 0 100a50 50 0 1 0 0-100z', arch: 'M0 100V42C0 16 20 0 50 0S100 16 100 42V100z',
  jharokha: 'M0 100V44C0 32 9 30 13 23C18 13 38 17 50 0C62 17 82 13 87 23C91 30 100 32 100 44V100z', hexagon: 'M50 0L100 25V75L50 100L0 75V25z', diamond: 'M50 0L100 50L50 100L0 50z', heart: 'M50 100C12 70 0 52 0 30C0 10 14 0 28 0C38 0 46 6 50 16C54 6 62 0 72 0C86 0 100 10 100 30C100 52 88 70 50 100z',
  scallop: 'M50 0C56 0 60 4 64 5C69 6 74 4 79 8C84 12 84 17 87 21C90 25 95 27 96 33C97 39 95 42 95 47C96 53 100 56 99 62C98 68 93 70 90 74C88 78 88 84 83 88C78 91 73 89 69 91C65 93 61 100 55 100C52 100 51 98 50 98C49 98 48 100 45 100C39 100 35 93 31 91C27 89 22 91 17 88C12 84 12 78 10 74C7 70 2 68 1 62C0 56 4 53 5 47C5 42 3 39 4 33C5 27 10 25 13 21C16 17 16 12 21 8C26 4 31 6 36 5C40 4 44 0 50 0z',
  petal: 'M50 0C85 20 100 50 50 100C0 50 15 20 50 0z', ticket: 'M0 0H100V36A14 14 0 0 0 100 64V100H0V64A14 14 0 0 0 0 36z', triangle: 'M50 0L100 100H0z', star: 'M50 0L62 36H100L69 58L81 95L50 72L19 95L31 58L0 36H38z'
};
const svgUri = (d, extra = "preserveAspectRatio='none'", box = '0 0 100 100') => `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' viewBox='${box}' ${extra}><path d='${d}'/></svg>`)}")`;
export const u = n => `calc(var(--u)*${+n})`;
export const col = c => !c ? 'transparent' : c[0] === '@' ? `var(--p${c[1]})` : c;
export const fillCss = f => !f ? '' : typeof f === 'string' ? col(f) : `${f.k === 'r' ? 'radial-gradient(circle at 50% 50%' : `linear-gradient(${f.a}deg`},${f.s.map(([c, p]) => `${col(c)} ${p}%`).join(',')})`;
const NS = 'http://www.w3.org/2000/svg';
const s = (t, a, ...k) => { const e = document.createElementNS(NS, t); for (const x in a) e.setAttribute(x, a[x]); e.append(...k); return e; };

/** The words of a text that shows event details (so a changed date is changed everywhere). Returns null when it is ordinary text. */
export function boundText(bind, content, tz = '+05:30') {
  if (!bind) return null; const c = content.cover || {}, at = eventInstant(c.date, c.time || '12:00', tz);
  return { names: () => namesText(c), nameA: () => c.partnerA || '', nameB: () => c.partnerB || '', date: () => at ? longDate(at) : '', dateShort: () => at ? fmtDate(at, { day: 'numeric', month: 'long', year: 'numeric' }) : '', time: () => c.time && at ? timeOf(at) : '', city: () => c.city || '' }[bind]?.() ?? '';
}
const allText = c => JSON.stringify(c, (k, v) => k === 'doc' ? undefined : v);
/** Every lettering this invitation needs, and nothing else. */
export function fontsUsed(doc, content) {
  const set = new Set(), add = (id, t) => familiesFor(id === 'h' || id === 'b' ? doc.fonts[id] : id, t).forEach(f => set.add(f)), words = allText(content);
  for (const sec of doc.secs) {
    if (KINDS[sec.k]?.block) { add(sec.st?.fh || 'h', words); add(sec.st?.fb || 'b', words); }
    for (const o of sec.objs) if (o.t === 'text' || o.t === 'btn') add(o.f, o.bind ? boundText(o.bind, content) || o.s : o.s);
  }
  return [...set];
}
export const fontsUrl = (doc, content) => fontUrl(fontsUsed(doc, content));

/** Colours and lettering for the whole page. */
export function dress(el, doc, content) {
  doc.pal.forEach((c, i) => el.style.setProperty(`--p${i}`, c)); const w = allText(content);
  el.style.setProperty('--fh', stackOf(familiesFor(doc.fonts.h, w))); el.style.setProperty('--fb', stackOf(familiesFor(doc.fonts.b, w)));
}

function outline(el, o, d) {   // the border of a shaped object: same outline, line width kept
  if (o.bw) el.append(s('svg', { class: 'st-line', viewBox: '0 0 100 100', preserveAspectRatio: 'none', 'aria-hidden': 'true' }, s('path', { d, fill: 'none', style: `stroke:${col(o.bc || '@4')};stroke-width:${u(o.bw)};${o.bs === 'dashed' ? `stroke-dasharray:${u(o.bw * 4)} ${u(o.bw * 3)}` : o.bs === 'dotted' ? `stroke-dasharray:0 ${u(o.bw * 2.2)};stroke-linecap:round` : ''}`, 'vector-effect': 'non-scaling-stroke' })));
}
const css = (el, o) => { for (const k in o) if (o[k] !== undefined && o[k] !== '') el.style.setProperty(k, o[k]); return el; };
const edgeCss = o => ({ 'border-radius': o.rad ? u(o.rad) : '', border: o.bw ? `${u(o.bw)} ${o.bs || 'solid'} ${col(o.bc || '@4')}` : '' });

function textNode(o, ctx) {
  const live = o.bind ? boundText(o.bind, ctx.content, ctx.config?.timezoneOffset) : null, txt = o.bind ? live || (ctx.edit ? o.s || '…' : '') : o.s;
  const fam = familiesFor(o.f === 'h' || o.f === 'b' ? ctx.doc.fonts[o.f] : o.f, txt), stroke = o.ol ? `${u(o.ol)} ${col(o.oc || '@4')}` : '';
  const el = h(o.t === 'btn' ? 'span' : o.tag || 'p', { class: 'st-x', lang: langOf(txt), dir: /[\u0600-\u06FF]/.test(txt) ? 'rtl' : null });
  el.textContent = txt; el.dataset.words = '1';
  css(el, { 'font-family': stackOf(fam), 'font-size': u(o.z), 'font-weight': o.wt, 'line-height': o.lh ?? 1.3, 'letter-spacing': o.ls ? `${o.ls}em` : '', 'text-align': o.al || 'center', 'font-style': o.it ? 'italic' : '', 'text-transform': o.up ? 'uppercase' : '', 'text-decoration': o.ud ? 'underline' : '', color: col(o.c), '-webkit-text-stroke': stroke, 'paint-order': stroke ? 'stroke fill' : '', 'text-shadow': o.sh && !o.gl ? `${u(o.sh.x)} ${u(o.sh.y)} ${u(o.sh.b)} ${col(o.sh.c)}` : '' });
  if (o.gl) { css(el, { background: fillCss(o.gl), color: 'transparent', '-webkit-background-clip': 'text', 'background-clip': 'text' }); el.classList.add('is-grad'); }
  return el;
}
function hrefOf(o, ctx) {
  const v = ctx.content.venue || {}, c = ctx.content.cover || {}, tel = (o.tel || '').replace(/[^\d+]/g, '');
  if (o.act === 'link') return o.url || null; if (['rsvp', 'venue', 'events'].includes(o.act)) return '#' + o.act;
  if (o.act === 'map') return o.url || v.mapsUrl || (v.name || v.address ? `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent([v.name, v.address].filter(Boolean).join(', '))}` : null);
  if (o.act === 'call') return tel ? `tel:${tel}` : null; if (o.act === 'wa') return tel ? `https://wa.me/${tel.replace(/^\+/, '').replace(/^0?([6-9]\d{9})$/, '91$1')}` : null;
  if (o.act === 'cal') { const at = eventInstant(c.date, c.time || '10:00', ctx.config?.timezoneOffset || '+05:30'); if (!at) return null; const f = d => d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
    return `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(namesText(c) || 'Celebration')}&dates=${f(at)}/${f(new Date(at.getTime() + 3 * 3600e3))}${v.name ? '&location=' + encodeURIComponent([v.name, v.address].filter(Boolean).join(', ')) : ''}`; }
  return null;
}
/** One object. The outer element holds place, size and turn; the inner one moves, so motion never disturbs the layout. */
export function objNode(o, ctx) {
  let body;
  if (o.t === 'text') body = textNode(o, ctx);
  else if (o.t === 'btn') { const href = hrefOf(o, ctx), out = href && href[0] !== '#' && !href.startsWith('tel:'); body = h(ctx.edit ? 'span' : 'a', { class: 'st-btn', href: ctx.edit ? null : href || '#rsvp', target: out ? '_blank' : null, rel: out ? 'noopener noreferrer' : null }, textNode(o, ctx)); css(body, { background: fillCss(o.fl), ...edgeCss({ ...o, rad: o.rad ?? 99 }) }); }
  else if (o.t === 'art') {
    if (o.c) { const m = `url("${o.src}") center/contain no-repeat`; body = css(h('i', { class: 'st-tint' }), { background: fillCss(o.c), '-webkit-mask': m, mask: m }); }
    else body = h('img', { class: 'st-pic', src: o.src, alt: '', loading: ctx.edit || ctx.first ? 'eager' : 'lazy', decoding: 'async', draggable: 'false' });
  } else if (o.t === 'img') {
    const r = ctx.image?.(o.src), d = PATHS[o.m], box = h('div', { class: 'st-frame' });
    if (r) { const im = h('img', { src: r.src, srcset: r.srcset || null, sizes: r.srcset ? `min(${Math.round(o.w / 3.9)}vw, ${Math.round(o.w * 1.34)}px)` : null, alt: o.alt || '', loading: ctx.edit || ctx.first ? 'eager' : 'lazy', decoding: 'async', draggable: 'false' });
      css(im, { 'object-position': `${o.cx ?? 50}% ${o.cy ?? 50}%`, transform: o.cz > 1 ? `scale(${o.cz})` : '', 'transform-origin': `${o.cx ?? 50}% ${o.cy ?? 50}%` }); box.append(im); }
    else box.classList.add('is-missing');
    if (d) { const m = `${svgUri(d)} 0 0/100% 100% no-repeat`; css(box, { '-webkit-mask': m, mask: m }); } else css(box, { 'border-radius': o.m === 'round' ? u(o.rad || 24) : o.rad ? u(o.rad) : '' });
    body = h('div', { class: 'st-img' }, box);
    if (d) outline(body, o, d); else if (o.bw) body.append(css(h('i', { class: 'st-line' }), { ...edgeCss({ ...o, rad: o.m === 'round' ? o.rad || 24 : o.rad }) }));
  } else {   // shape
    const d = PATHS[o.m]; body = h('div', { class: 'st-shape' });
    if (o.m === 'line') css(body, { height: '0', 'border-top': `${u(o.bw || 2)} ${o.bs || 'solid'} ${col(o.bc || '@4')}`, margin: `${u((o.h - (o.bw || 2)) / 2)} 0` });
    else if (!d) css(body, { background: fillCss(o.fl), ...edgeCss(o) });
    else { if (o.fl) { const m = `${svgUri(d)} 0 0/100% 100% no-repeat`; body.append(css(h('i', { class: 'st-tint' }), { background: fillCss(o.fl), '-webkit-mask': m, mask: m })); } outline(body, o, d); }
  }
  const mover = h('div', { class: 'st-a' }, body), el = h('div', { class: `st-o st-${o.t}`, 'data-o': o.id, 'aria-hidden': o.t === 'art' || o.t === 'shape' ? 'true' : null }, mover), loop = o.a && o.a.p !== 'none';
  const flip = [o.fx ? 'scaleX(-1)' : '', o.fy ? 'scaleY(-1)' : ''].join(' ').trim(); if (flip) body.style.transform = flip;
  css(el, { left: u(o.x), [o.b ? 'bottom' : 'top']: u(o.y), width: u(o.w), height: o.t === 'text' ? '' : u(o.h), transform: o.r ? `rotate(${o.r}deg)` : '', opacity: o.o ?? '', 'mix-blend-mode': o.mix || '', filter: o.sh && (o.t !== 'text' || o.gl) ? `drop-shadow(${u(o.sh.x)} ${u(o.sh.y)} ${u(o.sh.b / 2)} ${col(o.sh.c)})` : '' });
  if (o.a) { if (o.a.i !== 'none') el.dataset.in = o.a.i; css(el, { '--d': `${o.a.d}s`, '--l': `${o.a.l}s`, '--s': o.a.s }); if (loop) { mover.replaceChildren(h('div', { class: 'st-loop', 'data-loop': o.a.p }, body)); } }
  if (o.hide) el.hidden = true;
  return el;
}

/** A picture for a function that has no photo yet: NYOTLY's own artwork, chosen by the function's name. A name ending in ! is line art, drawn in the design's colour. */
const FNART = [[/mehe?n?di|henna|मे[हं]/, 'peacock-feathers'], [/haldi|pithi|ubtan|हल्दी/, 'bouquet-marigold'], [/sangeet|garba|dandiya|dance|dhol|संगीत|गरबा/, 'dhol'], [/cocktail/, 'icon-glass!'], [/engage|sagai|ring|roka|tilak|सगाई|तिलक/, 'rings'], [/baraat|बारात/, 'elephant'], [/vida+i|doli/, 'doli'], [/nikah|walima|iftar|eid/, 'lantern'], [/cake|birthday/, 'cake'], [/game|play/, 'teddy'], [/diwali|aarti|deep|lakshmi/, 'diya'], [/bhog|prasad|lunch|dinner|feast|meal/, 'icon-dine!'], [/puja|pooja|पूजा|कथा|हवन|havan|sthapana|griha|katha|path|muhurt/, 'kalash'], [/reception/, 'bouquet-burgundy'], [/wedding|vivah|shaadi|phera|विवाह|शादी|फेरे/, 'doli'], [/prize|award/, 'trophy'], [/graduat|convocation/, 'grad-cap'], [/class|school|registration|exhibition/, 'books'], [/keynote|panel|talk|perform|speech|welcome|concert/, 'mic!'], [/network|conference/, 'network!'], [/baby|naming|naamkaran|cradle/, 'moon-cloud'], [/party/, 'balloons']];
const REST = { plain: ['bouquet-blush', 'bouquet-ivory'], birthday: ['balloons', 'gift', 'party-hat'], baby: ['moon-cloud', 'stork', 'teddy'], corporate: ['skyline!', 'network!', 'mic!'], education: ['books', 'grad-cap', 'trophy'], puja: ['lotus-pond-marigold', 'kalash', 'diya'], festivals: ['diya', 'lotus-pond-marigold', 'lantern'] };
export function functionArt(name, i = 0, occ = '') { const n = String(name || '').toLowerCase(), rest = REST[occ] || ['bouquet-blush', 'lotus-pond-blush', 'bouquet-ivory']; return FNART.find(([r]) => r.test(n))?.[1] || rest[i % rest.length]; }
function artPanel(name, i, occ) {
  const a = functionArt(name, i, occ), line = a.endsWith('!'), src = `/engine/studio/art/${a.replace('!', '')}.svg`, m = `url("${src}") center/contain no-repeat`;
  return h('div', { class: 'evs-media evs-drawn', 'aria-hidden': 'true' }, line ? css(h('i'), { background: 'var(--main)', '-webkit-mask': m, mask: m }) : h('img', { src, alt: '', loading: 'lazy', decoding: 'async', draggable: 'false' }));
}

const EDGE = { curve: ['M0 100C25 0 75 0 100 100z', '100%'], slant: ['M0 100L100 0V100z', '100%'], wave: ['M0 100V50C12 0 38 0 50 50S88 100 100 50V100z', '64'], scallop: ['M0 100A50 100 0 0 1 100 100z', '26'], arch: ['M0 100C0 62 14 62 24 44C30 30 44 32 50 0C56 32 70 30 76 44C86 62 100 62 100 100z', '40'], torn: ['M0 100V46L7 58L13 40L21 55L28 34L37 52L45 42L52 60L61 38L68 50L77 30L84 54L92 44L100 46V100z', '118'] };
export function bgNode(g, ctx) {
  const el = h('div', { class: 'st-bg', 'aria-hidden': 'true' }), layer = (cls, o) => { const n = css(h('i', { class: cls }), o); el.append(n); return n; }, b = g || {};
  if (b.f) el.style.background = fillCss(b.f);
  if (b.t) layer('', { background: `url("${TEX}${b.t.id}.webp") 50% 0/${u(b.t.s)} auto`, opacity: b.t.o, 'mix-blend-mode': b.t.m === 'normal' ? '' : b.t.m });
  if (b.i) { const r = b.i.src[0] === 'm' ? ctx.image?.(b.i.src) : { src: b.i.src }; if (r) { const n = layer(b.i.mv && b.i.mv !== 'none' ? `st-mv-${b.i.mv}` : '', { opacity: b.i.o });
    if (b.i.fit === 'cover') n.append(css(h('img', { src: r.src, srcset: r.srcset || null, sizes: r.srcset ? '100vw' : null, alt: '', decoding: 'async', loading: ctx.edit || ctx.first ? 'eager' : 'lazy', draggable: 'false' }), { 'object-position': `${b.i.x}% ${b.i.y}%`, transform: b.i.z !== 1 ? `scale(${Math.max(1, b.i.z)})` : '', 'transform-origin': `${b.i.x}% ${b.i.y}%` }));
    else n.style.background = `url("${r.src}") ${b.i.x}% ${b.i.y}%/${b.i.fit === 'repeat' ? u(120 * b.i.z) : `${Math.round(100 * b.i.z)}%`} auto ${b.i.fit === 'repeat' ? 'repeat' : 'no-repeat'}`; } }
  if (b.p) { const m = `url("${TEX}p-${b.p.id}.svg") 50% 0/${u(b.p.s)} auto`; layer('', { background: col(b.p.c), opacity: b.p.o, '-webkit-mask': m, mask: m }); }
  if (b.ov) layer('', { background: fillCss(b.ov), opacity: b.oo });
  if (b.e === 'fade') css(el, { top: u(-60), '-webkit-mask': `linear-gradient(transparent,#000 ${u(60)})`, mask: `linear-gradient(transparent,#000 ${u(60)})` });
  else if (EDGE[b.e]) { const [d, w] = EDGE[b.e], full = w === '100%', hh = full ? 34 : b.e === 'scallop' ? 13 : b.e === 'arch' ? 24 : 16, m = `${svgUri(d)} 50% 0/${full ? '100%' : u(w)} ${u(hh)} ${full ? 'no-repeat' : 'repeat-x'},linear-gradient(#000 0 0) 0 calc(${u(hh)} - 1px)/100% 100% no-repeat`; css(el, { top: u(-hh), '-webkit-mask': m, mask: m }); }
  return el;
}

/** The working part of a section: the same RSVP, maps, countdown… as every NYOTLY invitation, dressed in this document's colours. */
export function blockNode(sec, ctx) {
  const key = KINDS[sec.k]?.block; if (!key) return null; const st = sec.st || {}, words = allText(ctx.content), content = ctx.content; let part = null;
  if (key === 'video') {
    const v = videoOf(sec.link); if (v) part = h('section', { class: 'sec st-video' }, v.src
      ? h('button', { type: 'button', class: 'st-play', 'aria-label': `Play the video (${v.name})`, onclick: ctx.edit ? null : e => { const b = e.currentTarget; b.replaceWith(h('iframe', { src: `${v.src}${v.src.includes('?') ? '&' : '?'}autoplay=1`, title: 'Video', allow: 'autoplay; encrypted-media; picture-in-picture; fullscreen', allowfullscreen: '', referrerpolicy: 'strict-origin-when-cross-origin' })); document.dispatchEvent(new CustomEvent('nyotly:video')); } }, h('span', {}, '▶'), h('small', { text: `Play video · ${v.name}` }))
      : h('a', { class: 'st-play', href: ctx.edit ? null : v.href, target: '_blank', rel: 'noopener noreferrer' }, h('span', {}, '▶'), h('small', { text: 'Watch the video' })));
  } else {
    let c = content[key]; if (!c) return null;
    if (key === 'events') { const items = c.items || [], own = new Set(ctx.doc.secs.filter(x => x.k === 'function' && !x.hide).map(x => x.ev)); c = { ...c, items: sec.k === 'function' ? items.filter(e => e.id === sec.ev) : items.filter(e => !own.has(e.id)) }; }
    try { part = sections[key]?.({ ...c, show: true }, { ...ctx, cleanups: ctx.cleanups }); } catch { part = null; }
    if (key === 'events' && !c.items.length) part = null;
  }
  if (!part) return null;
  if (key === 'events' && st.cards === 'photo') part.querySelectorAll('.evs').forEach((el, i) => { if (!el.querySelector('.evs-media')) el.prepend(artPanel(el.querySelector('.evs-name')?.textContent, i, ctx.doc.occ)); });
  part.id = sec.k === 'function' ? `f-${sec.id}` : key; if (st.nohead || sec.k === 'function') part.querySelector('.sec-head')?.remove();
  const inv = h('div', { class: 'inv' }, part); for (const [k, d] of [['cards', 'plain'], ['shot', 'arch'], ['count', 'tiles'], ['info', 'grid'], ['head', 'center']]) inv.dataset['l' + k] = st[k] || d;
  const box = h('div', { class: 'st-block', 'data-theme': 'studio' }, inv), t = (k, v) => box.style.setProperty(k, v);
  t('--bg', 'transparent'); t('--card', col(st.card || '@1')); t('--ink', col(st.ink || '@2')); t('--soft', `color-mix(in srgb,${col(st.ink || '@2')} 78%,transparent)`); t('--main', col(st.main || '@3')); t('--on', col(st.on || '@1')); t('--accent', col(st.line || '@4')); t('--title', col(st.title || st.ink || '@2')); t('--line', `color-mix(in srgb,${col(st.line || '@4')} 46%,transparent)`);
  t('--r', `${st.rad ?? 14}px`); t('--display', st.fh ? stackOf(familiesFor(st.fh, words)) : 'var(--fh)'); t('--body', st.fb ? stackOf(familiesFor(st.fb, words)) : 'var(--fb)'); if (st.z && st.z !== 1) box.style.setProperty('zoom', st.z);
  return box;
}
export function sectionNode(sec, ctx, i = 0) {
  const c = { ...ctx, first: i < 2 }, block = KINDS[sec.k]?.block ? blockNode(sec, c) : null;
  if (!ctx.edit && (sec.hide || (KINDS[sec.k]?.block && !block && !sec.objs.length))) return null;
  const inner = h('div', { class: 'st-col' }), el = h('section', { class: 'st-sec', 'data-s': sec.id, 'data-kind': sec.k, 'aria-label': ctx.edit ? sec.n : null }, bgNode(sec.bg, c), h('div', { class: 'st-in' }, inner));
  css(el, { '--h': u(sec.h) }); if (KINDS[sec.k]?.block) css(inner, { 'padding-top': u(sec.y), 'padding-bottom': u(sec.pb) });
  if (block) inner.append(block); else if (ctx.edit && KINDS[sec.k]?.block) inner.append(h('p', { class: 'st-empty', text: `${KINDS[sec.k].name}: tap to add your details` }));
  if (sec.a?.i && sec.a.i !== 'none') { el.dataset.in = sec.a.i; css(el, { '--d': `${sec.a.d}s`, '--l': `${sec.a.l}s`, '--s': sec.a.s }); }
  sec.objs.forEach(o => { if (o.hide && !ctx.edit) return; if (o.t === 'text' && o.bind && !ctx.edit && !boundText(o.bind, ctx.content, ctx.config?.timezoneOffset)) return; inner.append(objNode(o, c)); });
  if (sec.hide) el.classList.add('is-hidden');
  return el;
}

/* ───── falling petals, sparkles… : a light layer in the invitation's own colours, still while the page is hidden or motion is reduced ───── */
const BITS = { petals: 'M10 0C17 4 20 12 10 20C0 12 3 4 10 0z', marigold: 'M10 0l2.500 3 3.600-1.500 0 4 3.900.900-2 3.500 2 3.500-3.900.900 0 4-3.600-1.500L10 20l-2.500-3-3.600 1.500 0-4L0 13.600l2-3.700-2-3.500 3.900-.9 0-4 3.600 1.500z', leaves: 'M2 18C0 6 8 0 19 1C20 12 14 20 2 18z', sparkle: 'M10 0C10.800 7 13 9.200 20 10C13 10.800 10.800 13 10 20C9.200 13 7 10.800 0 10C7 9.200 9.200 7 10 0z', snow: 'M10 3a7 7 0 1 0 0 14a7 7 0 0 0 0-14z', confetti: 'M5 0h9v20H5z', hearts: 'M10 19C1 12-1 7 2 3S9 1 10 5C11 1 15-1 18 3S19 12 10 19z', lanterns: 'M7 0h6v3h3l2 11-4 4H6l-4-4L4 3h3z', bubbles: 'M10 1a9 9 0 1 0 0 18a9 9 0 0 0 0-18zM10 2.500a7.500 7.500 0 1 1 0 15a7.500 7.500 0 0 1 0-15z' };
export function ambient(doc) {
  const a = doc.amb; if (!a || a.t === 'none' || !BITS[a.t] || matchMedia('(prefers-reduced-motion: reduce)').matches) return null;
  const up = a.t === 'bubbles' || a.t === 'lanterns', glow = a.t === 'sparkle', tones = a.c ? [a.c] : a.t === 'marigold' ? ['#f0972a', '#fbc34a', '#e8781e'] : a.t === 'snow' ? ['#ffffff'] : a.t === 'confetti' ? ['#e86a86', '#f4b740', '#5fa9cc', '#8d6fc9', '#6bb28a'] : a.t === 'leaves' ? ['#a9b79a', '#7f9276', '#c9a24b'] : a.t === 'lanterns' ? ['#f2b84b', '#e88a3c'] : ['@4', '@3'];
  const el = h('div', { class: `st-amb${up ? ' is-up' : ''}${glow ? ' is-glow' : ''}`, 'aria-hidden': 'true' }), r = (x, y) => x + Math.random() * (y - x);
  for (let i = 0; i < Math.round(13 * a.n); i++) { const z = r(9, 19) * (a.t === 'lanterns' ? 1.5 : 1); el.append(h('i', { style: `left:${r(-2, 98).toFixed(1)}%;--z:${z.toFixed(1)}px;--dx:${r(-12, 12).toFixed(1)}vw;--r:${r(-300, 300).toFixed(0)}deg;--t:${r(9, 18).toFixed(1)}s;--q:${(-r(0, 18)).toFixed(1)}s;--y:${r(4, 92).toFixed(0)}%`, class: 'st-bit' }, s('svg', { viewBox: '0 0 20 20' }, s('path', { d: BITS[a.t], style: `fill:${col(tones[i % tones.length])}` })))); }
  return el;
}
/** Entrances, loops and background motion run only while on screen; nothing moves for people who prefer reduced motion. */
export function animate(root) {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches; if (still || !('IntersectionObserver' in window)) return () => {};
  root.classList.add('is-live');
  const io = new IntersectionObserver(es => es.forEach(e => { e.target.classList.toggle('on', e.isIntersecting); if (e.isIntersecting) e.target.classList.add('in'); }), { threshold: 0, rootMargin: '0px 0px -7% 0px' });
  root.querySelectorAll('.st-o,.st-sec').forEach(x => io.observe(x)); return () => io.disconnect();
}

export function renderStudio(opts) {
  const { content } = opts, doc = content.studio.doc, ctx = { ...opts, doc, cleanups: opts.cleanups || [] };
  ctx.image ||= ref => ref?.startsWith('media:') ? { src: `/media/${ref.slice(6)}`, srcset: `/media/${ref.slice(6)}?w=800 800w, /media/${ref.slice(6)} 2000w`, alt: '' } : null;
  const root = h('article', { class: 'st-doc', 'data-template': opts.config?.id }); dress(root, doc, content);
  doc.secs.forEach((x, i) => { const n = sectionNode(x, ctx, i); if (n) root.append(n); });
  if (!opts.edit) { const a = ambient(doc); if (a) root.append(a); }
  return { el: root, destroy: () => ctx.cleanups.forEach(f => f()) };
}
export { FONT };
