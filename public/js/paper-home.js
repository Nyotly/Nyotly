// NYOTLY · Paper Theatre homepage (private preview). Plain module: everything works without the motion layer.
import { designs, occasionLabel } from '/engine/catalogue.js';

const $ = s => document.querySelector(s);
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const params = new URLSearchParams(location.search);
const OPEN = { envelope: 'Envelope & wax seal', doors: 'Carved doors', curtain: 'Velvet curtains', gatefold: 'Gatefold card' };
const live = designs.filter(d => d.status === 'available');
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const inr = n => '₹' + Number(n).toLocaleString('en-IN');

/* ── Fold 2 · the theatre: one card per live design ── */
const list = $('#th-list');
list.innerHTML = live.map((d, i) => `
  <li class="th-item${i ? '' : ' on'}" data-id="${esc(d.id)}" data-img="${esc(d.phone)}-800.webp">
    <button class="th-shot" type="button" data-open="${esc(d.id)}" aria-label="Open the ${esc(d.name)} invitation">
      <img src="${esc(d.phone)}-400.webp" srcset="${esc(d.phone)}-400.webp 400w, ${esc(d.phone)}-800.webp 800w" sizes="(min-width:1024px) 150px, 78vw" alt="" width="400" height="866" loading="lazy" decoding="async">
    </button>
    <div class="th-label">
      <h3>${esc(d.name)}</h3>
      <p class="th-meta">${esc(occasionLabel(d.occasion))}${d.opening ? ' · ' + esc(OPEN[d.opening] || d.opening) : ''}${d.price != null ? ' · <b>' + inr(d.price) + '</b>' : ''}</p>
      <div class="th-btns">
        <button class="btn btn-line" type="button" data-open="${esc(d.id)}">Open it</button>
        <a class="btn btn-wine" href="/build#new=${encodeURIComponent(d.id)}">Use this design</a>
      </div>
    </div>
  </li>`).join('');

// desktop: the sticky stage shows whichever label is in the middle of the screen
const thImg = $('#th-img');
if (thImg && live[0]) thImg.src = `${live[0].phone}-800.webp`;
const io = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return;
  list.querySelectorAll('.th-item.on').forEach(x => x.classList.remove('on'));
  e.target.classList.add('on');
  const src = e.target.dataset.img;
  if (thImg && !thImg.src.endsWith(src)) { thImg.style.opacity = 0; setTimeout(() => { thImg.src = src; thImg.onload = () => (thImg.style.opacity = 1); }, reduce ? 0 : 200); }
}), { rootMargin: '-45% 0px -45% 0px' });
if (matchMedia('(min-width:1024px)').matches) list.querySelectorAll('.th-item').forEach(li => io.observe(li));

/* ── the invitation viewer (real preview, full screen on phones) ── */
const viewer = $('#viewer'), frame = $('#vw-frame');
let lastFocus = null;
function openViewer(id) {
  const d = live.find(x => x.id === id); if (!d) return;
  lastFocus = document.activeElement;
  $('#vw-name').textContent = d.name;
  $('#vw-use').href = `/build#new=${encodeURIComponent(d.id)}`;
  frame.src = d.previewUrl;
  if (typeof viewer.showModal === 'function') viewer.showModal(); else location.href = d.previewUrl;
}
function closeViewer() { viewer.close(); }
viewer.addEventListener('close', () => { frame.src = 'about:blank'; lastFocus?.focus?.(); });
$('#vw-close').addEventListener('click', closeViewer);
// Escape must close the viewer even while focus is inside the (same-origin) invitation
frame.addEventListener('load', () => { try { frame.contentWindow.addEventListener('keydown', e => { if (e.key === 'Escape') closeViewer(); }); } catch {} });
document.addEventListener('click', e => {
  const b = e.target.closest('[data-open]');
  if (b) { e.preventDefault(); openViewer(b.dataset.open); }
});

/* ── Fold 3 · names, live in a real invitation ── */
const nmA = $('#nm-a'), nmB = $('#nm-b'), nmGo = $('#nm-go'), nmFrame = $('#nm-frame');
const RMG = 'royal-mirror-garden-wedding-001';
function fitFrame() { const box = nmFrame.parentElement; box.style.setProperty('--s', (box.clientWidth / 390).toFixed(4)); }
fitFrame(); addEventListener('resize', fitFrame, { passive: true });
new IntersectionObserver((es, o) => {
  if (!es[0].isIntersecting) return; o.disconnect();
  nmFrame.src = nmFrame.dataset.src;
  nmFrame.addEventListener('load', () => sendNames(), { once: true });
}, { rootMargin: '400px 0px' }).observe(nmFrame);
function sendNames() {
  const a = nmA.value.trim(), b = nmB.value.trim();
  nmFrame.contentWindow?.postMessage({ type: 'nyotly:names', a: a || 'Janaki', b: b || 'Amit' }, location.origin);
  const q = new URLSearchParams({ new: RMG }); if (a) q.set('a', a); if (b) q.set('b', b);
  nmGo.href = '/build#' + q.toString();
}
let t; [nmA, nmB].forEach(i => i.addEventListener('input', () => { clearTimeout(t); t = setTimeout(sendNames, 120); }));
$('#names-form').addEventListener('submit', e => { e.preventDefault(); location.href = nmGo.href; });

/* ── Fold 4 · the calendar: hovering or focusing an occasion turns its page ── */
const calImg = $('#cal-img');
document.querySelectorAll('#cal-list a').forEach(a => {
  new Image().src = a.dataset.art;
  const show = () => { if (calImg.getAttribute('src') !== a.dataset.art) calImg.src = a.dataset.art; };
  a.addEventListener('pointerenter', show); a.addEventListener('focus', show);
});

/* ── Fold 7 · the lowest real price, from the design configs ── */
const prices = live.map(d => d.price).filter(p => p != null);
if (prices.length) $('#price-line').textContent = `designs from ${inr(Math.min(...prices))}`;

/* ── seasonal strip: shown only inside a real season's dates ── */
const SEASONS = [
  { from: [11, 15], to: [2, 28], html: '<i>Wedding season</i> <span>Send your <span lang="hi">न्योता</span> as one beautiful link.</span> <a href="/occasions/wedding">See wedding designs</a>' }
];
(() => {
  const n = new Date(), md = (n.getMonth() + 1) * 100 + n.getDate();
  const s = SEASONS.find(x => { const a = x.from[0] * 100 + x.from[1], b = x.to[0] * 100 + x.to[1]; return a <= b ? md >= a && md <= b : md >= a || md <= b; });
  const el = $('#season'); if (s && el) { el.innerHTML = s.html; el.hidden = false; }
})();

/* ── choosing a design is counted privately, like the rest of the site (see /privacy) ── */
document.addEventListener('click', e => { const a = e.target.closest('a[href^="/build#new="]'); if (a) window.nyTrack?.('design_select', { d: new URLSearchParams(a.getAttribute('href').split('#')[1]).get('new') }); });

/* ── header thins to a ribbon once the opening fold has scrolled ── */
const hdr = $('#hdr');
const onScroll = () => hdr.classList.toggle('thin', scrollY > 40);
addEventListener('scroll', onScroll, { passive: true }); onScroll();

/* ── Fold 0 · the sealed envelope: first visit only, ?seal forces it, reduced motion never ── */
const KEY = 'nyotly.sealSeen';
let seen = false; try { seen = localStorage.getItem(KEY) === '1'; } catch {}
const intro = $('#seal-intro');
let motion = null;
const motionReady = reduce ? Promise.resolve(null) : import('/js/dist/pt-motion.js').then(m => (motion = m)).catch(() => null);

if (!reduce && (params.has('seal') || !seen)) {
  intro.hidden = false;
  document.documentElement.classList.add('sealed');
  const done = () => {
    if (intro.hidden) return;
    try { localStorage.setItem(KEY, '1'); } catch {}
    intro.hidden = true; document.documentElement.classList.remove('sealed');
    removeEventListener('keydown', onKey);
    motion?.pageIn?.();
  };
  const onKey = e => { if (e.key === 'Escape') done(); };
  addEventListener('keydown', onKey);
  intro.querySelector('.env-skip').addEventListener('click', done);
  intro.querySelector('.env-seal').addEventListener('click', async () => {
    const m = await motionReady;
    if (m) m.breakSeal(intro, done); else done();
  }, { once: true });
}

motionReady.then(m => m?.init?.({ sealed: !intro.hidden }));
