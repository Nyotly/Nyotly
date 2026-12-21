// NYOTLY Invitation Engine — book layout (config.layout: 'book'): the invitation as pages turned sideways.
// Each section becomes a page. Guests swipe left and right (or use the arrows, the keyboard, or the page's own
// "next" links); a page that is long scrolls down inside itself. The swipe is the browser's own scroll-snap, so it
// feels native and never fights the page; on top of it, the page being left folds away on its spine (rotateY with
// the origin at its left edge) while the next page waits underneath, so it reads as a page turning, not sliding.
// Reduced motion: no fold, pages change at once. Only transform and filter move, two pages at a time.
// Designs dress it in their theme.css (.inv-book, .bk-page, .bk-paper, .bk-nav); book.css holds the structure.
import { h } from './render.js';

const CSS = '/engine/book.css';
const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

function loadCss(href, doc) {
  if ([...doc.querySelectorAll('link[rel=stylesheet]')].some(l => l.getAttribute('href') === href)) return;
  doc.head.append(h('link', { rel: 'stylesheet', href }));
}

/**
 * Turn a rendered invitation (renderInvitation().el) into a book. Returns { go(n), destroy() }.
 * labels: config.book?.labels ({ prev, next, page }) for other languages.
 */
export function makeBook(root, config, doc = document) {   // doc: the editor's preview page lives in its own document
  const win = doc.defaultView;
  loadCss(CSS, doc);
  const L = { prev: 'Previous page', next: 'Next page', page: 'Page', of: 'of', ...(config.book?.labels || {}) };
  const secs = [...root.querySelectorAll(':scope > .sec')];
  if (secs.length < 2) return { go() {}, destroy() {} };
  const n = secs.length;
  root.classList.add('inv-book');
  doc.documentElement.classList.add('bk-on');

  const pages = secs.map((sec, i) => {
    const page = h('div', { class: 'bk-page', role: 'group', 'aria-roledescription': 'page', 'aria-label': `${L.page} ${i + 1} ${L.of} ${n}`, 'data-page': String(i + 1) },
      h('div', { class: 'bk-paper' }, sec));
    return page;
  });
  const track = h('div', { class: 'bk-track' }, ...pages);
  const prev = h('button', { type: 'button', class: 'bk-btn bk-prev', 'aria-label': L.prev }, h('span', { 'aria-hidden': 'true', text: '‹' }));
  const next = h('button', { type: 'button', class: 'bk-btn bk-next', 'aria-label': L.next }, h('span', { 'aria-hidden': 'true', text: '›' }));
  const count = h('span', { class: 'bk-count', 'aria-live': 'polite' });
  const bar = h('span', { class: 'bk-bar', 'aria-hidden': 'true' }, h('i', { class: 'bk-fill' }));
  const nav = h('nav', { class: 'bk-nav', 'aria-label': 'Pages' }, prev, h('span', { class: 'bk-mid' }, count, bar), next);
  root.append(track, nav);

  let W = 1, cur = 0, raf = 0, settle = 0, shown = -1;
  // measured whenever it is used: the width can change after the book's stylesheet loads or a scrollbar goes away
  const measure = () => { W = track.clientWidth || 1; return W; };

  // the fold: page i leaves (pivots on its spine, darkens), page i+1 waits in place underneath
  const paint = () => {
    raf = 0; measure();
    const f = Math.max(0, Math.min(n - 1, track.scrollLeft / W)), i = Math.floor(f), p = f - i;
    const still = reduce();
    pages.forEach((pg, k) => {
      let t = '', fl = '', z = '';
      if (!still && p > 0.001 && k === i) { t = `perspective(1600px) translateX(${(p * W).toFixed(1)}px) rotateY(${(-p * 180).toFixed(2)}deg)`; fl = `brightness(${(1 - .35 * p).toFixed(3)})`; z = '2'; }
      else if (!still && p > 0.001 && k === i + 1) { t = `translateX(${(-(1 - p) * W).toFixed(1)}px)`; fl = `brightness(${(.82 + .18 * p).toFixed(3)})`; z = '1'; }
      pg.style.transform = t; pg.style.filter = fl; pg.style.zIndex = z;
    });
    const c = Math.round(f);
    if (c !== shown) {
      shown = c;
      count.textContent = `${c + 1} / ${n}`;
      prev.disabled = c === 0; next.disabled = c === n - 1;
      root.style.setProperty('--bk-progress', String(n > 1 ? c / (n - 1) : 1));
    }
  };
  const onScroll = () => {
    if (!raf) raf = requestAnimationFrame(paint);
    clearTimeout(settle);
    settle = setTimeout(() => {                                         // the turn has finished: only this page can be tabbed into
      cur = Math.round(track.scrollLeft / measure());
      pages.forEach((pg, k) => { if (k === cur) pg.removeAttribute('inert'); else pg.setAttribute('inert', ''); });
      root.dispatchEvent(new CustomEvent('nyotly:page', { detail: { page: cur + 1, of: n } }));
    }, 140);
  };
  const go = k => {
    k = Math.max(0, Math.min(n - 1, k));
    pages[k].removeAttribute('inert');
    track.scrollTo({ left: k * measure(), behavior: reduce() ? 'auto' : 'smooth' });
    cur = k;
  };

  const onKey = e => {
    if (document.documentElement.classList.contains('env-lock')) return;   // the opening is still up
    if (e.target.closest?.('input,textarea,select,[contenteditable],.vn-map-box,iframe')) return;
    const to = { ArrowRight: cur + 1, PageDown: cur + 1, ArrowLeft: cur - 1, PageUp: cur - 1, Home: 0, End: n - 1 }[e.key];
    if (to === undefined || e.altKey || e.ctrlKey || e.metaKey) return;
    // PageDown/PageUp first scroll a long page; they turn it only at its end
    const pg = pages[cur];
    if (e.key === 'PageDown' && pg.scrollTop + pg.clientHeight < pg.scrollHeight - 4) return;
    if (e.key === 'PageUp' && pg.scrollTop > 4) return;
    e.preventDefault(); go(to);
  };
  // in-page links that point at another page (e.g. the cover's "Scroll down") turn to it
  const onClick = e => {
    const a = e.target.closest?.('a[href^="#"]');
    if (!a) return;
    const target = a.getAttribute('href').length > 1 && root.querySelector(a.getAttribute('href'));
    const k = target ? pages.findIndex(pg => pg.contains(target)) : -1;
    if (k >= 0) { e.preventDefault(); go(k); }
  };
  const onResize = () => { measure(); track.scrollTo({ left: cur * W, behavior: 'auto' }); paint(); };

  prev.addEventListener('click', () => go(cur - 1));
  next.addEventListener('click', () => go(cur + 1));
  track.addEventListener('scroll', onScroll, { passive: true });
  root.addEventListener('click', onClick);
  win.addEventListener('keydown', onKey);
  win.addEventListener('resize', onResize);
  measure(); paint(); onScroll();
  // keep the current page in place if the track's width changes (stylesheet arriving, rotation, a scrollbar going away)
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(onResize); ro.observe(track); }

  return {
    go, get page() { return cur; },
    destroy() {
      win.removeEventListener('keydown', onKey); win.removeEventListener('resize', onResize);
      doc.documentElement.classList.remove('bk-on');
    }
  };
}
