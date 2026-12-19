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
  drawer.querySelectorAll('.mn-main a, .mn-tiles a, .mn-occ a').forEach(a => { if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page'); });
  // draw the rangoli once: 12 petals, an inner ring of 8 leaves and 24 dots
  const NS = 'http://www.w3.org/2000/svg', svg = drawer.querySelector('.mn-rangoli');
  if (svg) {
    const pet = svg.querySelector('.mn-r-petals'), dots = svg.querySelector('.mn-r-dots');
    const add = (g, tag, attrs) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); g.appendChild(e); return e; };
    for (let i = 0; i < 12; i++) add(pet, 'path', { d: 'M0-42 C14-54 14-70 0-78 C-14-70-14-54 0-42Z', transform: `rotate(${i * 30})`, pathLength: 1, style: `--d:${(i * .04).toFixed(2)}` });
    for (let i = 0; i < 8; i++) add(pet, 'path', { d: 'M0-16 C7-22 7-32 0-38 C-7-32-7-22 0-16Z', transform: `rotate(${i * 45 + 22.5})`, pathLength: 1, style: `--d:${(.3 + i * .03).toFixed(2)}` });
    for (let i = 0; i < 24; i++) add(dots, 'circle', { cx: 0, cy: -87, r: 1.8, transform: `rotate(${i * 15})`, style: `--d:${(i * .02).toFixed(2)}` });
    svg.querySelectorAll('.mn-r-rings circle').forEach((c, i) => { c.setAttribute('pathLength', 1); c.style.setProperty('--d', (i * .08).toFixed(2)); });
  }
  const slow = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  let t;
  const set = open => {
    clearTimeout(t); menuBtn.setAttribute('aria-expanded', String(open));
    if (open) {
      drawer.hidden = false;
      const r = menuBtn.getBoundingClientRect(), pw = drawer.querySelector('.mn-panel').offsetWidth;
      const x = Math.min(pw - 30, Math.max(30, r.left + r.width / 2 - (innerWidth - pw))), y = Math.max(40, Math.min(r.top + r.height / 2, 90));
      drawer.style.setProperty('--cx', Math.round(x) + 'px');
      drawer.style.setProperty('--cy', Math.round(y) + 'px');
      drawer.hidden = false; drawer.classList.remove('is-closing'); document.documentElement.style.overflow = 'hidden';
      requestAnimationFrame(() => requestAnimationFrame(() => drawer.classList.add('is-open')));
      drawer.querySelector('.mn-x').focus({ preventScroll: true });
    } else {
      drawer.classList.remove('is-open'); drawer.classList.add('is-closing'); document.documentElement.style.overflow = '';
      t = setTimeout(() => { drawer.hidden = true; drawer.classList.remove('is-closing'); }, slow ? 520 : 0);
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
