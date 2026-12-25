// NYOTLY Invitation Engine — "acts": the design's own opening picture comes back inside the page and keeps playing its story.
// Each design directs its own acts in config.acts (nothing here has a look of its own):
//   leave: [x, y, zoom]                       the opening ends by moving into this point of its picture, and the page arrives behind it
//   rsvp:  { cam:[x, y, w], ar }              the picture waits, as before the first touch, above the reply; a “yes” sets it going
//   band:  { at:'info', cam:[x, y, w], to:[x, y, w], ar }   a moving shot before a section (starts when it is seen)
// x, y, w are in the picture's own units (400 × 820): the point in the middle of the shot and how much of the width it shows.
// Built only when a guest comes near, stopped when out of sight, still for guests who ask for less motion. Pictures are already loaded.
import { h } from './render.js';
const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const rnd = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return (x - Math.floor(x)).toFixed(3); };
const css = href => { if (![...document.styleSheets].some(x => x.href?.endsWith(href))) document.head.append(h('link', { rel: 'stylesheet', href })); };

export function mountActs(root, config) {
  const o = config.opening || {}, acts = config.acts; if (!acts || o.type !== 'scene') return;
  css('/engine/openings/scene.css'); css('/engine/acts.css');
  let art; const load = () => art ||= fetch(o.scene).then(r => r.ok ? r.text() : '').catch(() => '');
  const near = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { near.unobserve(e.target); e.target._build(); } }), { rootMargin: '900px 0px' });
  const seen = new IntersectionObserver(es => es.forEach(e => { e.target.classList.toggle('is-away', !e.isIntersecting); if (e.isIntersecting && e.intersectionRatio > .45) e.target._seen?.(); }), { threshold: [0, .5] });

  const shot = (kind, d) => {
    const el = h('div', { class: `act act-${kind}${d.card ? ' act-card' : ''}`, 'aria-hidden': 'true' }), sc = h('div', { class: 'sc act-sc' }), P = v => sc.style.setProperty('--p', v);
    const cam = ([x, y, w]) => { el.style.setProperty('--x', x); el.style.setProperty('--y', y); el.style.setProperty('--w', w); };
    if (d.ar) el.style.setProperty('--ar', d.ar); cam(d.cam); el.append(sc);
    let ready; el._build = () => ready ||= load().then(t => { const svg = t && new DOMParser().parseFromString(t, 'image/svg+xml').documentElement; if (svg?.nodeName !== 'svg') return el.remove();
      svg.setAttribute('preserveAspectRatio', 'xMidYMid slice'); P(0);
      sc.append(h('div', { class: 'sc-stage' }, h('div', { class: 'sc-pic' }, document.importNode(svg, true)),
        o.bits?.n ? h('div', { class: 'sc-bits ' + (o.bits.cls || '') }, ...Array.from({ length: Math.min(40, o.bits.n) }, (_, i) => h('i', { style: `--i:${i};--r:${rnd(i, 1)};--q:${rnd(i, 2)}` }))) : null)); seen.observe(el); });
    let on = false; el.play = async (now = false) => { if (on) return; on = true; await el._build(); const set = c => sc.classList.add('s-' + c), parts = [...sc.querySelectorAll('[data-tap]')], wait = ms => new Promise(r => setTimeout(r, now || still() ? 0 : ms));
      if (now) sc.classList.add('act-now'); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); set('begun');
      for (const p of parts) { p.classList.add('on'); await wait(200); }
      if ((o.act === 'pull' || o.act === 'hold') && !now && !still()) await new Promise(r => { const t0 = performance.now(), f = t => { const k = Math.min(1, (t - t0) / 900); P((k * k * (3 - 2 * k)).toFixed(3)); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); else P(1);
      set('go'); if (d.to) cam(d.to); (o.steps || []).forEach(([ms, c]) => now || still() ? set(c) : setTimeout(() => set(c), ms)); };
    near.observe(el); return el; };

  const rs = root.querySelector('.sec-rsvp');
  if (acts.rsvp && rs) { const a = shot('rsvp', acts.rsvp); rs.classList.add('has-act'); const t = acts.rsvp.under && rs.querySelector('.sec-head,.sec-title'); if (t) t.after(a); else rs.prepend(a);
    if (rs.querySelector('.rsvp-thanks:not([hidden])') && rs.dataset.answer === 'yes') a.play(true);
    document.addEventListener('nyotly:replied', e => { if (e.detail === 'yes') { a.play(); a.scrollIntoView({ behavior: still() ? 'auto' : 'smooth', block: 'center' }); } }); }
  if (acts.band) { const s = root.querySelector(`[data-section="${acts.band.at}"]`); if (s) { const b = shot('band', acts.band); s.before(b); b._seen = () => b.play(); } }
}
