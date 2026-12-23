// NYOTLY Studio — the opening of an invitation made from scratch: big envelope, envelope, gift, wax seal, curtain, doors or scroll, in the
// owner's colours, with a pressed paper pattern and a wax seal. The same face is shown to guests and, still, in the editor.
// Contract of every NYOTLY opening: the names are not shown before it opens, music may start only in this same tap, Skip and Escape
// work, and people who prefer reduced motion get the invitation at once after the tap.
import { h } from '../render.js';
import { contrast, hexOf } from './model.js';

const HINT = { letter: 'Tap the seal to open', envelope: 'Tap the seal to open', gift: 'Tap to untie the ribbon', seal: 'Press the seal', curtain: 'Tap to raise the curtain', doors: 'Tap to open the doors', scroll: 'Tap to unroll' };
/* what is pressed into the wax: line pictures on a 24 grid */
const EMBLEM = {
  heart: 'M12 20C5 15 3 11.500 4 8s6-4.500 8 0c2-4.500 7-3.500 8 0s-1 7-8 12z', lotus: 'M12 18.500c-4-3-4-9 0-13.500 4 4.500 4 10.500 0 13.500zM12 18.500C8 19 4.500 16.500 3.500 11c2.500 0 4.200.8 5.600 2M12 18.500c4 .5 7.500-2 8.500-7.500-2.500 0-4.200.8-5.600 2M6 20.500h12', diya: 'M3 13h18c0 4-4 6.500-9 6.500S3 17 3 13zM12 4c-2.500 3-2.500 5 0 6.500C14.500 9 14.500 7 12 4z',
  rings: 'M9 9a5.500 5.500 0 1 0 0 11 5.500 5.500 0 0 0 0-11zM15.500 9.200a5.500 5.500 0 1 1-2 10.400M7.500 5h3l1.300 1.500L9 9 6.200 6.500z', kalash: 'M8 9h8M7 9c-3 3-3 11 5 11.500C20 20 20 12 17 9M12 8.500c-2-1.500-2-4 0-5.500 2 1.500 2 4 0 5.500zM8.500 8C6.500 7.500 5.500 6 5.500 4.500 7.500 4.500 9 5.500 9.500 7M15.500 8c2-.5 3-2 3-3.500-2 0-3.500 1-4 2.500M7 15h10', flower: 'M12 9.500a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5zM12 9.500C9.500 7 10 3.500 12 3.500s2.500 3.500 0 6zM14.500 12c2.500-2.500 6-2 6 0s-3.500 2.500-6 0zM12 14.500c2.500 2.500 2 6 0 6s-2.500-3.500 0-6zM9.500 12c-2.500 2.500-6 2-6 0s3.500-2.500 6 0z',
  modak: 'M12 3.500c1 4 8 6 8 11 0 4-3.500 6-8 6s-8-2-8-6c0-5 7-7 8-11zM12 9v11M8.500 12c-1 2.500-1 5 0 8M15.500 12c1 2.500 1 5 0 8', bell: 'M12 3v2M12 5c-4 0-5 4-5 7.500 0 2.500-1 4-2.500 5h15C18 16.500 17 15 17 12.500 17 9 16 5 12 5zM10.500 20a1.500 1.500 0 0 0 3 0', moon: 'M19 15A8 8 0 1 1 10 4.500 6.500 6.500 0 0 0 19 15zM17 4.500l.7 1.800 1.800.7-1.800.7-.7 1.800-.7-1.800-1.800-.7 1.800-.7z', star: 'M12 3.500l2.600 5.500 6 .8-4.400 4.200 1.100 6-5.300-2.900L6.700 20l1.100-6L3.400 9.800l6-.8z',
  cake: 'M4 20h16M5 20v-7h14v7M5 15.500c1.500 1.500 3 1.500 4.700 0 1.500 1.500 3 1.500 4.600 0 1.600 1.500 3.200 1.500 4.700 0M12 13V8.500M12 5.500c-1 1-1 2 0 2.500 1-.5 1-1.500 0-2.500z', balloon: 'M12 3a6 6.500 0 0 0 0 13 6 6.500 0 0 0 0-13zM11 18h2l-1-2zM12 18c0 2-1.500 2-1 4', leaf: 'M5 19C4 10 9 5 20 4c0 11-5 16-13 14.500M5 21c1-5 4-8.500 8.500-10.500', home: 'M3.500 11.500 12 4l8.500 7.500M6 10v10h12V10M10 20v-5.500h4V20'
};
const EDGE = { poured: a => 45 + 1.9 * Math.sin(3 * a + .7) + 1.5 * Math.sin(5 * a + 2.1), neat: () => 45, bloom: a => 45 + 1.8 * Math.cos(16 * a), petal: a => 42.5 + 4.4 * Math.abs(Math.cos(4 * a)) };
const outline = sh => { let d = ''; for (let i = 0; i < 120; i++) { const a = i / 120 * 2 * Math.PI, r = EDGE[sh](a); d += `${i ? 'L' : 'M'}${(50 + r * Math.sin(a)).toFixed(1)} ${(50 - r * Math.cos(a)).toFixed(1)}`; } return d + 'z'; };
const NS = 'http://www.w3.org/2000/svg', s = (t, a, ...kids) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); e.append(...kids); return e; }; let ids = 0;
/** The wax itself. Everything is drawn from one colour, --c2. */
export function wax(op, initials) {
  const id = `sw${++ids}`, d = outline(EDGE[op.sh] ? op.sh : 'poured'), press = (dx, dy, cls) => { const g = s('g', { class: cls, transform: `translate(${dx} ${dy})` }, s('circle', { cx: 50, cy: 50, r: 33 }), s('circle', { cx: 50, cy: 50, r: 30, 'stroke-dasharray': '.2 3.4', 'stroke-linecap': 'round', 'stroke-width': 1.6 }));
    if (EMBLEM[op.e]) g.append(s('path', { d: EMBLEM[op.e], transform: 'translate(29 29) scale(1.75)', 'stroke-width': .95 })); else { const t = s('text', { x: 50, y: 50, 'text-anchor': 'middle', 'dominant-baseline': 'central', 'font-size': [0, 34, 28, 21, 17][[...initials].length] || 13, stroke: 'none' }); t.textContent = initials; g.append(t); } return g; };
  return s('svg', { class: 'so-wax', viewBox: '0 0 100 100', 'aria-hidden': 'true' }, s('defs', {}, s('radialGradient', { id, cx: '.34', cy: '.26', r: '.85' }, s('stop', { offset: 0, 'stop-color': '#fff', 'stop-opacity': .5 }), s('stop', { offset: .42, 'stop-color': '#fff', 'stop-opacity': .04 }), s('stop', { offset: 1, 'stop-color': '#000', 'stop-opacity': .34 }))),
    s('path', { d, class: 'so-w1' }), s('path', { d, fill: `url(#${id})` }), s('circle', { cx: 50, cy: 50, r: 37, class: 'so-w2' }), press(.6, .8, 'so-pl'), press(0, 0, 'so-pd'));
}
const dark = c => contrast(c.slice(0, 7), '#ffffff') > 9;
/** The closed opening of a document, drawn and dressed. root: where the lettering is taken from. */
export function openingFace(doc, cover, root) {
  const op = doc.open, c = hexOf(op.c, doc.pal) || doc.pal[3], c2 = hexOf(op.c2, doc.pal) || doc.pal[4], on = contrast(c.slice(0, 7), '#ffffff') > 3.4 ? '#ffffff' : '#241a1c';
  const initials = op.m || [cover?.partnerA, cover?.partnerB].filter(Boolean).map(x => [...x.trim()][0]).join('') || '✦';
  const seal = h('button', { type: 'button', class: 'so-seal', 'aria-label': HINT[op.t] }, wax(op, initials)), i = (cls, ...k) => h('i', { class: cls, 'aria-hidden': 'true' }, ...k), pat = () => op.x && op.x !== 'plain' ? i('so-pat') : '';
  const half = x => i(`so-half ${x}`, op.t === 'doors' ? pat() : ''), bow = () => { const b = s('svg', { class: 'so-bow', viewBox: '0 0 220 130', 'aria-hidden': 'true' }); b.innerHTML = '<path class="t" d="M104 66C92 88 70 108 52 124l20-2 8 8c16-18 30-40 34-62zM116 66c12 22 34 42 52 58l-20-2-8 8c-16-18-30-40-34-62z"/><path d="M110 64C86 20 30 2 14 22S30 98 110 64zM110 64c24-44 80-62 96-42s-16 76-96 42z"/><path class="k" d="M100 62C76 40 46 30 34 38s24 34 66 24zM120 62c24-22 54-32 66-24s-24 34-66 24z"/>'; return b; };
  const kids = { letter: () => [i('so-sheet', pat()), i('so-side l'), i('so-side r'), i('so-tip', i('', pat())), seal], envelope: () => [pat(), h('div', { class: 'so-env' }, i('so-back'), i('so-card'), i('so-pocket'), i('so-flap'), seal)], gift: () => [i('so-lid', pat()), i('so-rib v'), i('so-rib h'), h('div', { class: 'so-knot' }, bow(), seal)], seal: () => [pat(), i('so-ring'), i('so-ring'), seal], curtain: () => [half('l'), half('r'), i('so-pelmet'), seal], doors: () => [half('l'), half('r'), seal], scroll: () => [pat(), h('div', { class: 'so-paper' }), i('so-rod'), i('so-rod b'), seal] }[op.t]();
  const el = h('div', { class: `so so-${op.t === 'seal' ? 'sealed' : op.t}` }, i('so-bg'), ...kids, h('p', { class: 'so-hint', text: op.s || HINT[op.t] }));
  el.style.cssText = `--c:${c};--c2:${c2};--c3:${op.t === 'envelope' ? `color-mix(in srgb,${c} 78%,#fff)` : c};--on:${on};--p1:${doc.pal[1]};--pd:color-mix(in srgb,${c2} ${dark(c2) ? '48%,#fff' : '52%,#000'});--pl:${dark(c2) ? 'rgba(0,0,0,.5)' : 'rgba(255,255,255,.42)'};--pat:url(/engine/studio/tex/p-${op.x}.svg);--fh:${root?.style.getPropertyValue('--fh') || 'serif'};--fb:${root?.style.getPropertyValue('--fb') || 'sans-serif'}`;
  return { el, seal };
}
export async function mountStudioOpening({ music, content, host = document.body }) {
  const doc = content.studio.doc, op = doc.open; if (!op || op.t === 'none') return;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, { el, seal } = openingFace(doc, content.cover, document.querySelector('.st-doc'));
  const snd = h('button', { type: 'button', class: 'so-snd', 'aria-pressed': String(!!music?.wanted), 'aria-label': 'Music', hidden: !music?.enabled }), skip = h('button', { type: 'button', class: 'so-skip' }, 'Skip'); const face = () => { snd.textContent = music?.wanted ? '♪ On' : '♪ Off'; snd.setAttribute('aria-pressed', String(!!music?.wanted)); }; face();
  el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-label', 'Your invitation is ready to open'); el.append(h('div', { class: 'so-ctl' }, snd, skip));
  document.documentElement.classList.add('st-lock'); host.append(el); requestAnimationFrame(() => seal.focus({ preventScroll: true, focusVisible: false }));
  snd.addEventListener('click', () => { music.setWanted(!music.wanted); face(); });
  return new Promise(done => {
    let gone = false, begun = false;
    const finish = () => { if (gone) return; gone = true; removeEventListener('keydown', key); document.documentElement.classList.remove('st-lock'); el.classList.add('is-done'); done(); setTimeout(() => el.remove(), 850); };
    const start = fast => { if (begun) { if (fast) finish(); return; } begun = true; if (music?.enabled && music.wanted) music.start?.(); if (fast || calm) return finish(); el.classList.add('is-open'); setTimeout(finish, op.t === 'seal' ? 950 : 1900); };
    const key = e => { if (e.key === 'Escape') start(true); };
    addEventListener('keydown', key); seal.addEventListener('click', () => start(false)); skip.addEventListener('click', () => start(true));
    if (op.t !== 'envelope') el.addEventListener('click', e => { if (!e.target.closest('button')) start(false); });
  });
}
