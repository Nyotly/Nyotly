// NYOTLY Invitation Engine — living covers. A cover picture is two files: stage.svg (what stands still, an ordinary picture) and
// live.svg (the few parts that move). Each moving part becomes a small picture of its own on top, so a phone only has to slide,
// turn or fade it and never redraws the scene. Which parts move, and how, is each design's own direction: scripts/art/round2/*.txt.
// stage-lit.webp and live-lit.svg are the same two, painted with light by scripts/art/bake_cover.py (`lit: true` in a design's config).
// A touch on a part makes it answer. Out of sight everything stops; guests who ask for less motion see the finished, still picture.
import { h } from './render.js';
const files = {}, NS = 'http://www.w3.org/2000/svg';
const css = href => { if (![...document.styleSheets].some(x => x.href?.endsWith(href)) && !document.querySelector(`link[href="${href}"]`)) document.head.append(h('link', { rel: 'stylesheet', href })); };
const calm = f => document.querySelector('.env') ? (window.requestIdleCallback || (g => setTimeout(g, 30)))(f, { timeout: 300 }) : f();   // the opening still covers the page: take turns
const read = src => files[src] ||= fetch(src).then(r => r.ok ? r.text() : Promise.reject()).then(t => new DOMParser().parseFromString(t, 'image/svg+xml').documentElement);

function mount(img, sec) {
  const src = img.getAttribute('src'), pic = src.replace(/stage(-wide)?(-lit\.webp|\.svg)$/, (_, w = '', e) => `live${w}${e === '.svg' ? '' : '-lit'}.svg`);
  return read(pic).then(doc => {
    const [, , W, H] = doc.getAttribute('viewBox').split(' ').map(Number), fill = doc.getAttribute('preserveAspectRatio') === 'none';
    const box = h('div', { class: img.className + ' k-live', 'aria-hidden': 'true' }), st = h('div', { class: 'lv-stage' + (fill ? ' lv-fill' : ''), style: `--ar:${W / H}` });
    const place = () => { const [x, y] = getComputedStyle(img).objectPosition.split(' ').map(v => parseFloat(v) / 100); st.style.setProperty('--px', x || 0); st.style.setProperty('--py', y || 0); };
    place(); addEventListener('resize', place, { passive: true });
    const defs = document.createElementNS(NS, 'svg'); defs.setAttribute('class', 'lv-defs'); defs.append(document.importNode(doc.querySelector('defs'), true)); st.append(defs);
    const add = (g, i) => { const [x, y, w, k] = g.dataset?.b?.split(' ').map(Number) || g.getAttribute('data-b').split(' ').map(Number);
      const s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', `${x} ${y} ${w} ${k}`); s.setAttribute('preserveAspectRatio', fill && (!g.getAttribute('data-m') || k > H * .5) ? 'none' : fill ? (y + k / 2 < H / 2 ? 'xMidYMin meet' : 'xMidYMax meet') : 'xMidYMid meet'); const m = g.getAttribute('data-m'); if (m) s.setAttribute('data-m', m);
      const n = document.importNode(g, true); ['data-b', 'data-m', 'data-s', 'data-in'].forEach(a => n.removeAttribute(a)); s.append(n);
      st.append(h('div', { class: 'lv', 'data-in': g.getAttribute('data-in'), style: `left:${x / W * 100}%;top:${y / H * 100}%;width:${w / W * 100}%;height:${k / H * 100}%;--i:${i};${g.getAttribute('data-s') || ''}` }, s)); };
    box.append(st); img.after(box);
    // one part at a time while the phone has nothing better to do, so the opening is ready to touch first
    const parts = [...doc.children].map((g, i) => [g, i]).filter(([g]) => g.nodeName === 'g'), next = ok => { const p = parts.shift(); if (!p) return ok(box); add(...p); calm(() => next(ok)); };
    new IntersectionObserver(es => box.classList.toggle('is-away', !es[0].isIntersecting)).observe(sec);
    return new Promise(next);
  }).catch(() => { img.src = src.replace('-lit.webp', '.svg').replace('stage', src.includes('-wide') ? 'wide' : 'cover').replace('wide-wide', 'wide'); });
}

export function mountLive(root) {
  const sec = root.querySelector('.sec-cover'); if (!sec) return; css('/engine/live.css');
  const imgs = [...sec.querySelectorAll('.k-art')].filter(i => /\/stage(-wide)?(-lit\.webp|\.svg)$/.test(i.getAttribute('src') || '')), shown = i => getComputedStyle(i).display !== 'none', done = new Set();
  const go = () => root.classList.add('lv-go'), fit = () => Promise.all(imgs.filter(i => !done.has(i) && shown(i)).map(i => { done.add(i); return mount(i, sec); }));
  const start = () => { if (!root.isConnected) return requestAnimationFrame(start); if (document.readyState !== 'complete') return addEventListener('load', start, { once: true }); fit().then(() => { if (!document.querySelector('.env')) return go(); ['nyotly:leaving', 'nyotly:opened'].forEach(e => document.addEventListener(e, go, { once: true })); }); };
  start(); addEventListener('resize', () => fit(), { passive: true });
  sec.addEventListener('pointerdown', e => { if (e.target.closest('a,button')) return; const hit = [...sec.querySelectorAll('.lv svg[data-m]')].filter(s => { const r = s.getBoundingClientRect(); return r.width < innerWidth * .8 && e.clientX > r.x && e.clientX < r.right && e.clientY > r.y && e.clientY < r.bottom; }).pop()?.parentNode;
    if (hit && !matchMedia('(prefers-reduced-motion: reduce)').matches) hit.animate([{ scale: 1 }, { scale: '1.1 .92', offset: .25 }, { scale: '.95 1.08', offset: .55 }, { scale: 1 }], { duration: 520, easing: 'ease-out' }); });
}
