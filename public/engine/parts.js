// NYOTLY Invitation Engine — small moving pictures beside the headings of a page, cut from the design's own art
// (assets/parts.svg, made by scripts/art/sections.py). Fetched only when a guest comes near them; still for guests who ask for less motion.
import { h } from './render.js';
const NS = 'http://www.w3.org/2000/svg', docs = {};
const css = href => { if (!document.querySelector(`link[href="${href}"]`)) document.head.append(h('link', { rel: 'stylesheet', href })); };
const read = src => docs[src] ||= fetch(src).then(r => r.ok ? r.text() : Promise.reject()).then(t => new DOMParser().parseFromString(t, 'image/svg+xml').documentElement);

export function mountParts(root, id) {
  const spots = [...root.querySelectorAll('.pt')]; if (!spots.length) return; css('/engine/live.css'); css('/engine/parts.css');
  let defs;
  const fill = (spot, doc) => {
    if (!defs) { defs = document.createElementNS(NS, 'svg'); defs.setAttribute('class', 'lv-defs'); defs.setAttribute('aria-hidden', 'true'); defs.append(document.importNode(doc.querySelector('defs'), true)); root.append(defs); }
    const G = [...doc.children].filter(g => g.getAttribute('data-sec') === spot.dataset.sec), many = [1, 1, .84, .72, .62][G.length] || .6;
    spot.append(...G.map((g, i) => {
      const box = g.getAttribute('data-b'), [, , w, k] = box.split(' ').map(Number), ar = w / k, size = Math.min(Math.sqrt(ar), 1.75, 1.3 * ar) * many;   // even weight for tall and wide pieces
      const s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', box); if (g.getAttribute('data-m')) s.setAttribute('data-m', g.getAttribute('data-m'));
      const n = document.importNode(g, true); ['data-sec', 'data-b', 'data-m', 'data-s'].forEach(a => n.removeAttribute(a)); s.append(n);
      return h('div', { class: 'lv', style: `--i:${i};--k:${size.toFixed(3)};${g.getAttribute('data-s')}` }, s);
    }));
  };
  const seen = new IntersectionObserver(es => es.forEach(e => { e.target.classList.toggle('is-away', !e.isIntersecting); if (e.isIntersecting) e.target.classList.add('is-in'); }), { rootMargin: '0px 0px -8% 0px' });
  const near = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; near.unobserve(e.target); read(`/engine/templates/${id}/assets/parts.svg`).then(d => { fill(e.target, d); seen.observe(e.target); }).catch(() => e.target.remove()); }), { rootMargin: '1200px 0px' });
  spots.forEach(s => { near.observe(s); s.addEventListener('pointerdown', e => { const p = e.target.closest('.lv'); if (p && !matchMedia('(prefers-reduced-motion: reduce)').matches) p.animate([{ scale: 1 }, { scale: '1.12 .9', offset: .25 }, { scale: '.94 1.1', offset: .55 }, { scale: 1 }], { duration: 520, easing: 'ease-out' }); }); });
}
