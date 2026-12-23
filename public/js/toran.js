// The occasions toran — a marigold garland with occasions hanging from it as medallions (styles: .ot-* in site.css).
// Medallions drop in on their threads, sway on their own, and swing like wind chimes under a passing finger or pointer.
// mountToran(items, { onPick }) → element. items: [{ key, slug, name, img, href }]. With onPick, a tap selects instead of navigating.
import { h, reduceMotion } from './site.js';

const NS = 'http://www.w3.org/2000/svg';
const el = (t, a) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); return e; };

export function mountToran(items, { onPick, label = 'Occasions', current = null } = {}) {
  const svg = el('svg', { class: 'ot-garland', 'aria-hidden': 'true' });
  const row = h('ul', { class: 'ot-row', 'aria-label': label }, items.map((it, i) => h('li', { class: 'ot-hang', style: `--i:${i}` }, h('span', { class: 'ot-sway' }, h('span', { class: 'ot-swing' },
    h('span', { class: 'ot-thread', 'aria-hidden': 'true' }),
    h('a', { class: 'ot-card', href: it.href, 'data-k': it.key, 'aria-current': it.key === current ? 'true' : null },
      h('span', { class: 'ot-medal' }, h('img', { src: it.img, alt: '', width: '96', height: '96', loading: 'lazy', decoding: 'async' })),
      h('span', { class: 'ot-tassel', 'aria-hidden': 'true' }), h('span', { class: 'ot-name', text: it.name })))))));
  const track = h('div', { class: 'ot-track' }, svg, row);
  const ot = h('div', { class: 'ot', style: `--n:${items.length}` }, track);
  const prev = h('button', { type: 'button', class: 'ot-nav ot-prev', 'aria-label': 'Previous', hidden: true }, svgIcon('M15 5l-7 7 7 7'));
  const next = h('button', { type: 'button', class: 'ot-nav ot-next', 'aria-label': 'Next', hidden: true }, svgIcon('M9 5l7 7-7 7'));
  const bar = h('i'), prog = h('p', { class: 'ot-prog', 'aria-hidden': 'true', hidden: true }, h('span', { text: `${items.length} celebrations` }), h('span', { class: 'ot-bar' }, bar));   // how far along the garland you are
  const wrap = h('div', { class: 'ot-wrap' }, prev, ot, next, prog);

  function draw() {   // swags of marigolds between the hanging points, mango leaves at each point
    const W = track.clientWidth; if (!W) return;
    const py = parseFloat(getComputedStyle(row.children[0] || ot).top) || 30;
    svg.setAttribute('viewBox', `0 0 ${W} ${py + 40}`); svg.replaceChildren();
    const o = track.getBoundingClientRect().left, xs = [0, ...[...row.children].map(li => li.getBoundingClientRect().left - o), W], sag = Math.min(26, W / items.length * .22);
    const beads = el('g', {}), leaves = el('g', {});
    for (let k = 0; k < xs.length - 1; k++) {
      const x0 = xs[k], x1 = xs[k + 1], y0 = k === 0 ? py - 14 : py, y1 = k === xs.length - 2 ? py - 14 : py, cx = (x0 + x1) / 2, cy = Math.max(y0, y1) + sag * 2;
      const steps = Math.max(4, Math.round((x1 - x0) / 9));
      for (let s = 0; s <= steps; s++) {
        const t = s / steps, x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1, y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1;
        const r = W < 500 ? 4.2 : 5.4, alt = (s + k) % 3;
        beads.append(el('circle', { cx: x.toFixed(1), cy: y.toFixed(1), r, fill: alt === 0 ? '#E8781E' : alt === 1 ? '#F2A516' : '#F7C23A' }));
        beads.append(el('circle', { cx: (x - r * .3).toFixed(1), cy: (y - r * .35).toFixed(1), r: (r * .35).toFixed(1), fill: '#FFE7A6', opacity: '.7' }));
      }
    }
    xs.slice(1, -1).forEach(x => [-28, 0, 28].forEach(a => leaves.append(el('path', { d: `M${x} ${py}c-5 8-5 18 0 26c5-8 5-18 0-26z`, fill: a ? '#4E7A3A' : '#3E6A2E', transform: `rotate(${a} ${x} ${py})` }))));
    svg.append(leaves, beads);
  }
  const edges = () => {
    const more = ot.scrollWidth > ot.clientWidth + 2, l = ot.scrollLeft > 4, r = ot.scrollLeft + ot.clientWidth < ot.scrollWidth - 4;
    wrap.classList.toggle('more-l', more && l); wrap.classList.toggle('more-r', more && r); prev.hidden = !(more && l); next.hidden = !(more && r);
    prog.hidden = !more; const w = ot.clientWidth / ot.scrollWidth; bar.style.width = `${w * 100}%`; bar.style.left = `${ot.scrollLeft / ot.scrollWidth * 100}%`;
  };
  const step = d => ot.scrollBy({ left: d * Math.max(ot.clientWidth * .8, 160), behavior: reduceMotion.matches ? 'auto' : 'smooth' });
  ot.addEventListener('scroll', edges, { passive: true });
  prev.addEventListener('click', () => step(-1)); next.addEventListener('click', () => step(1));
  new ResizeObserver(() => { draw(); edges(); }).observe(track);

  const swing = (s, amp) => {
    if (reduceMotion.matches || s._busy) return; s._busy = true;
    const a = s.animate([0, 1, -.72, .5, -.32, .18, -.08, 0].map(f => ({ rotate: `${(amp * f).toFixed(2)}deg` })), { duration: 2600, easing: 'ease-in-out' });
    a.onfinish = a.oncancel = () => { s._busy = false; };
  };
  if (onPick) row.addEventListener('click', e => { const a = e.target.closest('a[data-k]'); if (!a) return; e.preventDefault(); swing(a.closest('.ot-swing'), 12); onPick(a.dataset.k); });
  wrap.setCurrent = k => row.querySelectorAll('a[data-k]').forEach(a => a.toggleAttribute('aria-current', a.dataset.k === k));

  if (reduceMotion.matches || !('IntersectionObserver' in window)) { ot.classList.add('is-in'); return wrap; }
  new IntersectionObserver(([e], o) => {
    if (!e.isIntersecting) return; o.disconnect(); ot.classList.add('is-in');
    row.querySelectorAll('.ot-swing').forEach((s, k) => s.animate([
      { transform: 'translateY(-130%)', opacity: 0 }, { transform: 'translateY(9%)', opacity: 1, offset: .55 },
      { transform: 'translateY(-4%)', offset: .75 }, { transform: 'translateY(1.5%)', offset: .9 }, { transform: 'translateY(0)', opacity: 1 }],
      { duration: 1100, delay: 120 + Math.min(k, 6) * 110, easing: 'cubic-bezier(.3,.6,.4,1)', fill: 'backwards' }).finished.then(() => swing(s, k % 2 ? -7 : 7)));
  }, { threshold: .3 }).observe(ot);
  let lx = null;
  const breeze = (x, y) => {
    if (lx === null) { lx = x; return; } const dx = x - lx; lx = x; if (Math.abs(dx) < 2) return;
    row.querySelectorAll('.ot-swing').forEach(s => { const b = s.getBoundingClientRect(); if (x > b.left - 10 && x < b.right + 10 && y > b.top - 40 && y < b.bottom + 20) swing(s, Math.max(-16, Math.min(16, -dx * .9))); });
  };
  ot.addEventListener('pointermove', e => breeze(e.clientX, e.clientY));
  ot.addEventListener('touchmove', e => { const t = e.touches[0]; breeze(t.clientX, t.clientY); }, { passive: true });
  ot.addEventListener('pointerleave', () => { lx = null; }); ot.addEventListener('touchend', () => { lx = null; }, { passive: true });
  return wrap;
}
function svgIcon(d) { const s = el('svg', { viewBox: '0 0 24 24' }); s.append(el('path', { d })); return s; }
