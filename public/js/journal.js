// NYOTLY Journal — small enhancements only; every word of the article is already in the HTML.
// Reading progress (fallback), table-of-contents highlight, copy buttons, subtle reveals, and two analytics events:
// article_scroll (25/50/75/100 % read) and article_cta (a click from an article to designs / create).
const art = document.querySelector('.jr-article');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* progress bar where CSS scroll timelines are not supported */
const bar = document.querySelector('.jr-progress i');
if (bar && !CSS.supports?.('animation-timeline: scroll()')) {
  const set = () => { const h = document.documentElement; bar.style.setProperty('--p', Math.min(1, h.scrollTop / Math.max(1, h.scrollHeight - innerHeight)).toFixed(3)); };
  addEventListener('scroll', set, { passive: true }); set();
}

/* table of contents: highlight the section being read */
const tocLinks = [...document.querySelectorAll('.jr-toc a')];
if (tocLinks.length && 'IntersectionObserver' in window) {
  const map = new Map(tocLinks.map(a => [decodeURIComponent(a.hash.slice(1)), a]));
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { tocLinks.forEach(a => a.classList.remove('is-on')); map.get(e.target.id)?.classList.add('is-on'); } }), { rootMargin: '-20% 0px -70% 0px' });
  map.forEach((_, id) => { const el = document.getElementById(id); if (el) io.observe(el); });
  if (innerWidth >= 1100) document.querySelector('.jr-toc details')?.setAttribute('open', '');
}

/* copy buttons on wording cards and the share link */
document.querySelectorAll('[data-copy]').forEach(b => {
  b.hidden = false;
  b.addEventListener('click', async () => {
    const text = b.closest('.jr-wording').querySelector('blockquote').innerText.trim();
    try { await navigator.clipboard.writeText(text); b.textContent = 'Copied'; b.classList.add('is-done'); setTimeout(() => { b.textContent = 'Copy'; b.classList.remove('is-done'); }, 1800); } catch {}
  });
});
document.querySelector('.jr-copylink')?.addEventListener('click', async e => { try { await navigator.clipboard.writeText(e.target.dataset.url); e.target.textContent = 'Link copied'; } catch {} });

/* subtle reveal for sections and index rows */
if (!reduce && 'IntersectionObserver' in window) {
  const els = document.querySelectorAll('.jr-sec, .jr-related, .jr-cta, .jr-designs, .jr-guides');
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -10% 0px' });
  els.forEach(el => { if (el.getBoundingClientRect().top > innerHeight) { el.classList.add('jr-reveal'); io.observe(el); } });
}

/* analytics (first-party, see /privacy): how far an article is read, and clicks from it to the product */
if (art) {
  const slug = art.dataset.slug, marks = [25, 50, 75, 100], sent = new Set();
  const onScroll = () => {
    const r = art.getBoundingClientRect(), read = Math.min(100, Math.max(0, ((innerHeight - r.top) / r.height) * 100));
    for (const m of marks) if (read >= m && !sent.has(m)) { sent.add(m); globalThis.nyTrack?.('article_scroll', { a: slug, dp: m }); }
    if (sent.size === marks.length) removeEventListener('scroll', onScroll);
  };
  addEventListener('scroll', onScroll, { passive: true });
  art.addEventListener('click', e => {
    const a = e.target.closest('a[href]'); if (!a) return;
    const h = a.getAttribute('href');
    if (/^\/(invitations|occasions|create|finder|pricing|build)/.test(h)) globalThis.nyTrack?.('article_cta', { a: slug, to: h.split(/[?#]/)[0].slice(0, 60) });
  });
}
