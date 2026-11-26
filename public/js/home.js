// NYOTLY homepage
import { h, reduceMotion, observeReveal } from './site.js';
import { Motion } from '/motion/motion.js';
import { designs, occasionLabel, productName, occasions as occasionsList } from '/engine/catalogue.js';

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

/* ── Floating Invitation Gallery (occasions) ──
   CSS 3D transforms only (no WebGL): each card gets an offset from the active card (−2…2) and the
   browser animates transform/opacity on the GPU. Swipe, click, arrow keys and tabs all call go(). */
(() => {
  const sec = document.querySelector('.fg-sec'); if (!sec) return;
  const stage = sec.querySelector('#fg-stage'), items = [...sec.querySelectorAll('.fg-item')], tabs = [...sec.querySelectorAll('.fg-tab')];
  const $k = sec.querySelector('#fg-kicker'), $q = sec.querySelector('#fg-quote'), $n = sec.querySelector('#fg-count'), $cta = sec.querySelector('#fg-cta'), info = sec.querySelector('.fg-info');
  const N = items.length, still = reduceMotion.matches;
  // real counts: published designs of an active product, per occasion category
  const catOf = key => occasionsList.find(o => o.key === key)?.category;
  const count = cat => designs.filter(d => d.status === 'available' && catOf(d.occasion) === cat).length;
  const data = items.map(li => { const n = count(li.dataset.cat); return { ...li.dataset, n,
    href: n ? `/invitations?occasion=${li.dataset.key}` : `/occasions/${li.dataset.cat}` }; });
  items.forEach((li, i) => li.querySelector('.fg-card').href = data[i].href);

  let active = 0, drag = 0, auto = 0, interacted = false;
  const wrap = d => ((d % N) + N + Math.floor(N / 2)) % N - Math.floor(N / 2);   // shortest offset, −2…2
  function layout() {
    const w = stage.clientWidth, mobile = w < 640;
    const spread = mobile ? Math.min(w * .36, 170) : Math.min(w * .21, 260);
    items.forEach((li, i) => {
      const p = wrap(i - active), a = Math.abs(p), sign = Math.sign(p);
      const x = p * spread * (a > 1 ? .86 : 1) + drag;
      li.style.setProperty('--x', `${x}px`);
      li.style.setProperty('--z', `${-a * (mobile ? 120 : 190)}px`);
      li.style.setProperty('--ry', `${-sign * Math.min(a, 1.6) * (mobile ? 16 : 22)}deg`);
      li.style.setProperty('--rz', `${sign * a * 1.6}deg`);
      li.style.setProperty('--s', String(1 - a * (mobile ? .14 : .12)));
      li.style.setProperty('--o', a > 2 ? '0' : a === 2 ? (mobile ? '0' : '.55') : a === 1 ? '.9' : '1');
      li.style.zIndex = String(10 - a);
      li.classList.toggle('is-active', p === 0);
      li.setAttribute('aria-hidden', String(a > 1 && mobile));
      li.querySelector('.fg-card').tabIndex = p === 0 ? 0 : -1;
    });
  }
  function show(i, fromUser) {
    const changed = ((i + N) % N) !== active;
    active = (i + N) % N; if (fromUser) stopAuto();
    if (fromUser && changed) setTimeout(() => { const r = items[active].querySelector('.fg-float').getBoundingClientRect(); if (r.width) Motion.burst(r.left + r.width / 2, r.top + r.height * .45, { count: 26 }); }, 650);
    const d = data[active];
    sec.style.setProperty('--fg-accent', d.accent);
    tabs.forEach((t, j) => t.setAttribute('aria-selected', String(j === active)));
    const bar = sec.querySelector('.fg-bar'), t = tabs[active];
    if (bar && t) { bar.style.width = `${t.offsetWidth}px`; bar.style.transform = `translateX(${t.offsetLeft}px)`; }
    const nav = t?.parentElement; if (nav && nav.scrollWidth > nav.clientWidth) nav.scrollTo({ left: t.offsetLeft - nav.clientWidth / 2 + t.offsetWidth / 2, behavior: still ? 'auto' : 'smooth' });
    info.classList.add('is-swap');
    setTimeout(() => {
      $k.innerHTML = d.title; $q.textContent = `“${d.quote}”`;
      $n.textContent = d.n ? `${d.n} invitation design${d.n === 1 ? '' : 's'}` : 'New designs arriving soon';
      $cta.href = d.href; $cta.firstChild.textContent = d.n ? 'Explore collection ' : 'Explore the occasion ';
      info.classList.remove('is-swap');
    }, still ? 0 : 180);
    layout();
  }
  // clicks: an inactive card comes to the centre; the active card opens its collection
  items.forEach((li, i) => li.querySelector('.fg-card').addEventListener('click', e => { if (moved) { e.preventDefault(); return; } if (i !== active) { e.preventDefault(); show(i, true); } }));
  tabs.forEach(t => t.addEventListener('click', () => show(+t.dataset.go, true)));
  tabs.forEach((t, j) => t.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); const k = (j + (e.key === 'ArrowRight' ? 1 : -1) + N) % N; show(k, true); tabs[k].focus(); } }));
  stage.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); show(active + 1, true); } else if (e.key === 'ArrowLeft') { e.preventDefault(); show(active - 1, true); } });
  // swipe / drag with snapping (vertical page scroll stays native: touch-action: pan-y)
  let x0 = null, moved = false, t0 = 0;
  stage.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse' && e.button !== 0) return; x0 = e.clientX; t0 = performance.now(); moved = false; });
  stage.addEventListener('pointermove', e => {
    if (x0 == null) return; const dx = e.clientX - x0;
    if (!moved && Math.abs(dx) < 8) return;
    if (!moved) { moved = true; stage.classList.add('is-drag'); stage.setPointerCapture?.(e.pointerId); stopAuto(); }
    drag = dx * .55; layout();
  });
  const end = e => {
    if (x0 == null) return; const dx = (e.clientX ?? x0) - x0, v = Math.abs(dx) / Math.max(1, performance.now() - t0);
    x0 = null; stage.classList.remove('is-drag'); drag = 0;
    if (moved && (Math.abs(dx) > 50 || v > .5)) show(active + (dx < 0 ? 1 : -1), true); else layout();
    setTimeout(() => { moved = false; }, 0);
  };
  stage.addEventListener('pointerup', end); stage.addEventListener('pointercancel', end);
  // desktop: subtle perspective tilt toward the pointer + hover preview of neighbours
  if (matchMedia('(hover: hover) and (pointer: fine)').matches && !still) {
    stage.addEventListener('pointermove', e => {
      if (x0 != null) return; const r = stage.getBoundingClientRect();
      sec.style.setProperty('--tx', ((e.clientX - r.left) / r.width - .5).toFixed(3)); sec.style.setProperty('--ty', ((e.clientY - r.top) / r.height - .5).toFixed(3));
    });
    stage.addEventListener('pointerleave', () => { sec.style.setProperty('--tx', 0); sec.style.setProperty('--ty', 0); });
  }
  // gentle auto-advance until the visitor interacts; only while visible
  function stopAuto() { interacted = true; clearInterval(auto); }
  const startAuto = () => { clearInterval(auto); if (!interacted && !still) auto = setInterval(() => show(active + 1), 6500); };
  stage.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') clearInterval(auto); });
  stage.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') startAuto(); });
  new IntersectionObserver(([e]) => { sec.classList.toggle('is-vis', e.isIntersecting); if (e.isIntersecting) { sec.classList.add('is-in'); startAuto(); } else clearInterval(auto); }, { threshold: .3 }).observe(stage);
  addEventListener('resize', () => { layout(); show(active); }, { passive: true });
  show(0);
})();

/* Motion system: hero headline, ambient light and gold dust (respects reduced motion & low-end phones) */
Motion.init(document);
