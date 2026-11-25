// NYOTLY homepage
import { h, reduceMotion, observeReveal } from './site.js';
import { designs, occasionLabel, productName } from '/engine/catalogue.js';

/* ── Living Envelope (hero) ── */
if (document.getElementById('hv')) {
const hv = document.getElementById('hv');
const env = document.getElementById('hv-env');
const tilt = document.getElementById('hv-tilt');
const after = document.getElementById('hv-after');
const live = document.getElementById('hv-live');
let timer = 0;
const openMs = () => reduceMotion.matches ? 0 : innerWidth < 640 ? 1500 : 1900;
function openEnvelope() {
  if (hv.dataset.state !== 'idle') return;
  hv.dataset.state = 'opening';
  env.setAttribute('aria-disabled', 'true');
  clearTimeout(timer);
  timer = setTimeout(() => {
    hv.dataset.state = 'opened'; after.hidden = false;
    live.textContent = 'Invitation opened: You’re invited — Amit and Janaki, 20 February 2027, Jaipur.';
  }, openMs());
}
function reset(replay) {
  clearTimeout(timer); after.hidden = true; live.textContent = '';
  hv.classList.add('resetting'); hv.dataset.state = 'idle'; env.removeAttribute('aria-disabled');
  void hv.offsetWidth; hv.classList.remove('resetting');
  if (replay) setTimeout(openEnvelope, reduceMotion.matches ? 0 : 300);
}
env.addEventListener('click', openEnvelope);
document.getElementById('hv-replay').addEventListener('click', () => { reset(true); env.focus({ preventScroll: true }); });
if (matchMedia('(hover: hover) and (pointer: fine)').matches && !reduceMotion.matches) {
  let raf = 0;
  hv.addEventListener('pointermove', e => {
    if (hv.dataset.state !== 'idle') return;
    const r = hv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
    cancelAnimationFrame(raf); raf = requestAnimationFrame(() => { tilt.style.transform = `rotate(-7deg) perspective(1200px) rotateY(${x * 12}deg) rotateX(${-y * 9}deg)`; });
  });
  hv.addEventListener('pointerleave', () => { tilt.style.transform = ''; });
}

} // end hero envelope

/* ── Featured: real, available templates only (new templates appear automatically) ── */
const feat = document.getElementById('featured');
designs.filter(d => d.status === 'available').forEach(d => feat.append(
  h('article', { class: 'feat-card' },
    h('a', { class: 'feat-img', href: d.detailUrl, 'aria-label': `View ${d.name}` },
      h('img', { src: `${d.cover}.webp`, srcset: `${d.cover}-400.webp 400w, ${d.cover}.webp 800w`, sizes: '(min-width:900px) 360px, 80vw', alt: `${d.name} invitation design`, width: '800', height: '1000', loading: 'lazy' })),
    h('div', { class: 'feat-body' },
      h('p', { class: 'eyebrow', text: `${occasionLabel(d.occasion)} · ${d.style}` }),
      h('h3', { text: d.name }),
      h('p', { class: 'feat-sum', text: d.summary }),
      h('p', { class: 'feat-fmt' }, h('b', { text: 'Product: ' }), productName(d.product)),
      h('div', { class: 'cta-row' }, h('a', { class: 'btn btn-wine', href: d.detailUrl }, 'View Design'), h('a', { class: 'btn btn-outline', href: d.previewUrl }, 'Live demo ↗'))))));

/* ── Occasion cards follow the catalogue's featured categories (admin-managed) ── */
(window.requestIdleCallback || setTimeout)(async () => {
  try {
    const c = await (await fetch('/api/catalogue')).json();
    const feat = c.categories.filter(x => x.featured && !x.parent).sort((a, b) => a.sort - b.sort);
    const box = document.querySelector('.occ-cards'); if (!box || !feat.length) return;
    const current = [...box.querySelectorAll('a')].map(a => a.getAttribute('href'));
    const want = feat.map(x => `/occasions/${x.slug}`);
    if ([...current].sort().join() === [...want].sort().join()) return; // same set → keep the approved homepage order
    box.replaceChildren(...feat.map(x => h('a', { class: 'occ-card', href: `/occasions/${x.slug}` },
      x.image ? h('img', { src: x.image, alt: '', width: '300', height: '300', loading: 'lazy' }) : h('span', { class: 'cat-ico' }),
      h('span', { text: x.name }))));
  } catch { /* keep the built-in cards */ }
}, { timeout: 3000 });

observeReveal();

/* Motion layer (GSAP scroll choreography + 3D hero). Skipped entirely for reduced motion. */
if (!reduceMotion.matches) import('/js/dist/home-motion.js').catch(() => {});

/* ── Hero phone: shows the real sample invitation — opening → cover → events ── */
(() => {
  const shots = [...document.querySelectorAll('.hx-shot')]; if (shots.length < 2 || reduceMotion.matches) return;
  let i = 0, t = 0, visible = true;
  const next = () => { shots[i].classList.remove('is-on'); i = (i + 1) % shots.length; shots[i].classList.add('is-on'); };
  const run = () => { clearInterval(t); if (visible && !document.hidden) t = setInterval(next, 3400); };
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; run(); }).observe(shots[0].closest('.hx-phone'));
  document.addEventListener('visibilitychange', run);
})();

/* ── Feature panel: reveal, icon glow, border shimmer when it enters the viewport ── */
(() => {
  const fx = document.getElementById('fx'); if (!fx) return;
  if (reduceMotion.matches || !('IntersectionObserver' in window)) { fx.classList.add('is-in'); return; }
  const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) fx.classList.add('is-in'); fx.classList.toggle('is-off', !e.isIntersecting); }, { threshold: .25 });
  io.observe(fx);
})();
