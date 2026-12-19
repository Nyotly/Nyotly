// NYOTLY — shared behaviour for all marketing pages (no dependencies).
import { favourites } from '/engine/catalogue.js';

document.documentElement.classList.add('js');
export const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');

export function h(tag, attrs = {}, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === 'class') el.className = v; else if (k === 'text') el.textContent = v;
    else if (k.startsWith('on')) el.addEventListener(k.slice(2), v); else el.setAttribute(k, v === true ? '' : v);
  }
  for (const c of kids.flat()) if (c != null && c !== false) el.append(c.nodeType ? c : document.createTextNode(String(c)));
  return el;
}
export function icon(d, cls = 'ico') {
  const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  s.setAttribute('class', cls); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true');
  const p = document.createElementNS('http://www.w3.org/2000/svg', 'path'); p.setAttribute('d', d); s.append(p); return s;
}
export const HEART = 'M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z';

let toastTimer;
export function toast(msg) {
  let t = document.getElementById('toast');
  if (!t) { t = h('div', { class: 'toast', id: 'toast', role: 'status', 'aria-live': 'polite' }); document.body.append(t); }
  t.textContent = msg; t.hidden = false; t.style.animation = 'none'; void t.offsetWidth; t.style.animation = '';
  clearTimeout(toastTimer); toastTimer = setTimeout(() => { t.hidden = true; }, 2400);
}

/* Site settings (fill in to enable): WhatsApp support number with country code, digits only */
export const SITE = { whatsapp: '917070728989' };   // +91 70707 28989
if (SITE.whatsapp) document.querySelectorAll('[data-wa]').forEach(a => {
  a.href = `https://wa.me/${SITE.whatsapp}?text=${encodeURIComponent('Hi NYOTLY, I have a question about invitations.')}`; a.target = '_blank'; a.rel = 'noopener'; a.hidden = false;
});

/* Header shadow */
const hdr = document.getElementById('hdr'), mini = document.getElementById('hdr-mini');
if (hdr && mini) {
  const f = () => { const show = hdr.getBoundingClientRect().bottom < 0; mini.classList.toggle('show', show); };
  addEventListener('scroll', f, { passive: true }); f();
}

/* Drawer — opens like an invitation (flap folds back, card rises); closes in reverse */
const drawer = document.getElementById('drawer'), menuBtn = document.querySelector('.hdr-menu');
if (drawer && menuBtn) {
  const here = location.pathname.replace(/\/+$/, '') || '/';
  drawer.querySelectorAll('.mf-grid a').forEach(a => { if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page'); });
  const slow = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  // ── the pankha: five blades, one per occasion ──
  const OCC = [['wedding', 'Wedding'], ['birthday', 'Birthday'], ['housewarming', 'New home'], ['puja', 'Puja'], ['baby', 'Baby']];
  const NS = 'http://www.w3.org/2000/svg', svg = drawer.querySelector('.mf-blades');
  const board = drawer.querySelector('.mf-board'), go = drawer.querySelector('.mf-go');
  const W = 8, tiles = [];
  for (let i = 0; i < W; i++) { const t = document.createElement('span'); t.className = 'mf-tile is-blank'; t.textContent = '·'; board.appendChild(t); tiles.push(t); }
  const el = (tag, at, parent) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); parent && parent.appendChild(e); return e; };
  const P = (r, deg) => { const t = deg * Math.PI / 180; return [(180 + r * Math.sin(t)).toFixed(1), (196 - r * Math.cos(t)).toFixed(1)]; };
  const defs = el('defs', {}, svg);
  const g1 = el('linearGradient', { id: 'mf-ivory', x1: 0, y1: 0, x2: 0, y2: 1 }, defs); el('stop', { offset: 0, 'stop-color': '#FFFDF8' }, g1); el('stop', { offset: 1, 'stop-color': '#F4E9D6' }, g1);
  const g2 = el('linearGradient', { id: 'mf-wine', x1: 0, y1: 0, x2: 0, y2: 1 }, defs); el('stop', { offset: 0, 'stop-color': '#8D233D' }, g2); el('stop', { offset: 1, 'stop-color': '#5A0B20' }, g2);
  const R0 = 44, R1 = 178, H = 14.2, blades = [];
  OCC.forEach(([slug, name], i) => {
    const ang = (i - 2) * 30;
    const g = el('g', { class: 'mf-blade', role: 'radio', tabindex: i ? -1 : 0, 'aria-label': name, 'aria-checked': 'false', style: `--r:${ang}deg;--i:${i}` }, svg);
    const lift = el('g', { class: 'mf-lift' }, g);
    const [ax, ay] = P(R0, -H * .55), [bx, by] = P(R1, -H), [cx, cy] = P(R1, H), [dx, dy] = P(R0, H * .55);
    el('path', { d: `M${ax} ${ay} L${bx} ${by} A${R1} ${R1} 0 0 1 ${cx} ${cy} L${dx} ${dy} A${R0} ${R0} 0 0 0 ${ax} ${ay}Z` }, lift);
    const [rx1, ry1] = P(R0 + 6, 0), [rx2, ry2] = P(R1 - 62, 0); el('line', { class: 'mf-rib', x1: rx1, y1: ry1, x2: rx2, y2: ry2 }, lift);
    const cp = el('clipPath', { id: `mf-c${i}` }, defs); el('circle', { cx: 180, cy: 196 - 140, r: 27 }, cp);
    const up = el('g', { transform: `rotate(${-ang} 180 56)` }, lift);
    el('image', { href: `/img/occasions/${slug}-300.webp`, x: 153, y: 196 - 167, width: 54, height: 54, 'clip-path': `url(#mf-c${i})` }, up);
    el('circle', { class: 'mf-ring', cx: 180, cy: 196 - 140, r: 27.5 }, up);
    blades.push(g);
  });
  const ABC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  const spell = (word) => {
    const w = word.toUpperCase(), pad = Math.floor((W - w.length) / 2);
    tiles.forEach((t, i) => {
      const ch = w[i - pad] && w[i - pad] !== ' ' ? w[i - pad] : '';
      if (!slow) { t.textContent = ch || '·'; t.classList.toggle('is-blank', !ch); return; }
      let n = 2 + (i % 3);
      const step = () => {
        t.animate([{ transform: 'rotateX(0)' }, { transform: 'rotateX(-90deg)' }, { transform: 'rotateX(0)' }], { duration: 120, easing: 'linear' });
        setTimeout(() => {
          if (n-- > 0) { t.textContent = ABC[(Math.random() * 26) | 0]; t.classList.remove('is-blank'); setTimeout(step, 70); }
          else { t.textContent = ch || '·'; t.classList.toggle('is-blank', !ch); }
        }, 60);
      };
      setTimeout(step, i * 45);
    });
  };
  const pick = (i, say = true) => {
    blades.forEach((b, k) => { b.setAttribute('aria-checked', String(k === i)); b.tabIndex = k === i ? 0 : -1; });
    const [slug, name] = OCC[i];
    go.href = `/occasions/${slug}`; go.querySelector('span').textContent = `See ${name.toLowerCase()} designs`;
    if (say) spell(name);
  };
  let cur = Math.max(0, OCC.findIndex(([s]) => here === `/occasions/${s}`));
  pick(cur, false);
  blades.forEach((b, i) => {
    b.addEventListener('click', () => { if (i !== cur) { cur = i; pick(i); } });
    b.addEventListener('keydown', e => {
      const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (d) { e.preventDefault(); cur = (cur + d + OCC.length) % OCC.length; pick(cur); blades[cur].focus(); }
      else if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go.click(); }
    });
  });
  let t;
  const set = open => {
    clearTimeout(t); menuBtn.setAttribute('aria-expanded', String(open));
    if (open) {
      drawer.hidden = false; drawer.classList.remove('is-closing'); document.documentElement.style.overflow = 'hidden';
      tiles.forEach(x => { x.textContent = '·'; x.classList.add('is-blank'); });
      requestAnimationFrame(() => requestAnimationFrame(() => drawer.classList.add('is-open')));
      setTimeout(() => spell(OCC[cur][1]), slow ? 650 : 0);
      drawer.querySelector('.mf-x').focus({ preventScroll: true });
    } else {
      drawer.classList.remove('is-open'); drawer.classList.add('is-closing'); document.documentElement.style.overflow = '';
      t = setTimeout(() => { drawer.hidden = true; drawer.classList.remove('is-closing'); }, slow ? 340 : 0);
      menuBtn.focus({ preventScroll: true });
    }
  };
  menuBtn.addEventListener('click', () => set(true));
  drawer.addEventListener('click', e => { if (e.target.closest('[data-close]') || e.target.closest('a')) set(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !drawer.hidden) set(false); });
}
const srch = document.getElementById('site-search'), srchBtn = document.querySelector('.hdr-search');
if (srch && srchBtn) {
  srchBtn.addEventListener('click', () => { srch.showModal(); srch.querySelector('input').focus(); });
  srch.addEventListener('click', e => { if (e.target === srch || e.target.closest('[data-close]')) srch.close(); });
  srch.querySelector('form').addEventListener('submit', e => { if (!srch.querySelector('input').value.trim()) e.preventDefault(); });
}

/* Current page in navs */
const page = document.body.dataset.page;
const bnKey = { home: 'home', invitations: 'explore', design: 'explore', create: 'create', finder: 'finder', hub: 'hub' }[page];
if (bnKey) document.querySelector(`.bnav [data-bn="${bnKey}"]`)?.setAttribute('aria-current', 'page');
{ // Bottom menu: a gold coin rests in a notch above the current page; on arrival it rolls in from the page you came from
  const bn = document.querySelector('.bnav'), items = bn ? [...bn.querySelectorAll('a')] : [], i = items.findIndex(a => a.hasAttribute('aria-current'));
  if (bn && i >= 0 && matchMedia('(max-width:860px)').matches) {
    const coin = document.createElement('span'); coin.className = 'bn-coin'; coin.setAttribute('aria-hidden', 'true');
    coin.append(items[i].querySelector('.ico').cloneNode(true)); bn.append(coin); bn.classList.add('has-coin');
    let prev = -1; try { prev = +(sessionStorage.getItem('bn-i') ?? -1); sessionStorage.setItem('bn-i', String(i)); } catch {}
    const xOf = k => { const r = items[k].getBoundingClientRect(), b = bn.getBoundingClientRect(); return r.left - b.left + r.width / 2; };
    const place = (k, anim) => { const x = xOf(k); bn.style.setProperty('--bx', x + 'px'); coin.style.transform = `translateX(${x}px)`; };
    const rm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (prev >= 0 && prev !== i && prev < items.length && !rm) {
      const x0 = xOf(prev), x1 = xOf(i), turns = (x1 - x0) / (Math.PI * 48) * 360;
      bn.style.setProperty('--bx', x0 + 'px'); coin.style.transform = `translateX(${x0}px)`;
      requestAnimationFrame(() => requestAnimationFrame(() => {
        bn.classList.add('is-rolling'); bn.style.setProperty('--bx', x1 + 'px');
        coin.animate([{ transform: `translateX(${x0}px) rotate(0deg)` }, { transform: `translateX(${x1}px) rotate(${turns}deg)` }], { duration: 650, easing: 'cubic-bezier(.3,.7,.3,1)', fill: 'forwards' })
          .onfinish = () => { coin.style.transform = `translateX(${x1}px)`; coin.getAnimations().forEach(a => a.cancel()); bn.classList.remove('is-rolling'); };
      }));
    } else place(i);
    addEventListener('resize', () => place(i), { passive: true });
  }
}
const navKey = { invitations: 'invitations', design: 'invitations', pricing: 'pricing', hub: 'hub', occasions: 'occasions' }[page];
if (navKey) document.querySelector(`.hdr-nav [data-nav="${navKey}"]`)?.setAttribute('aria-current', 'page');

/* Favourites badge */
const favBadge = document.querySelector('[data-fav-count]');
const syncFavs = () => { if (!favBadge) return; const n = favourites.list().length; favBadge.textContent = String(n); favBadge.hidden = !n; };
addEventListener('nyotly:favs', syncFavs); syncFavs();

/* Reveal on scroll */
export function observeReveal(root = document) {
  const els = root.querySelectorAll('.reveal:not(.in)');
  if (!('IntersectionObserver' in window) || reduceMotion.matches) { els.forEach(e => e.classList.add('in')); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
  els.forEach((e, i) => { e.style.transitionDelay = (i % 4) * 70 + 'ms'; io.observe(e); });
}
observeReveal();

// Footer: the envelope flap folds shut when the footer comes into view
(() => { const f = document.querySelector('.ft3'); if (!f) return;
  if (!('IntersectionObserver' in window)) { f.classList.add('is-in'); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { f.classList.add('is-in'); io.disconnect(); } }), { threshold: .15 }); io.observe(f); })();
