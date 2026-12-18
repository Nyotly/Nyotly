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

/* ── Discover by occasion: one row built from the live category list; new occasions extend the same row ── */
(() => {
  const row = document.getElementById('oc-row'); if (!row) return;
  const rail = row.parentElement;
  const SHORT = { wedding: 'Wedding', birthday: 'Birthday', housewarming: 'House\u00ADwarming', puja: 'Puja & Ceremonies', baby: 'Baby & Children' };
  const MOTIFS = new Set(['wedding', 'birthday', 'housewarming', 'puja', 'baby']);
  const PHOTOS = {};   // optional photographic thumbnails per occasion slug (files in /img/occasions/thumb/); illustrated motifs are used otherwise   // occasions with a photographic thumbnail (others use illustrated motifs)
  const hint = () => {   // soft fade at the edges only when there is something to scroll to
    const more = row.scrollWidth > row.clientWidth + 2;
    rail.classList.toggle('oc-more-r', more && row.scrollLeft + row.clientWidth < row.scrollWidth - 4);
    rail.classList.toggle('oc-more-l', more && row.scrollLeft > 4);
    row.tabIndex = more ? 0 : -1;
  };
  row.addEventListener('scroll', hint, { passive: true });
  new ResizeObserver(hint).observe(row); new MutationObserver(hint).observe(row, { childList: true }); hint();
  (window.requestIdleCallback || setTimeout)(async () => {
    try {
      const c = await (await fetch('/api/catalogue')).json();
      const cats = c.categories.filter(x => x.featured && !x.parent).sort((a, b) => a.sort - b.sort);
      const want = cats.map(x => x.slug), have = [...row.querySelectorAll('.oc-card')].map(a => a.dataset.slug);
      if (!cats.length || want.join() === have.join()) return;      // same occasions, same order → keep the static row (no layout shift)
      row.replaceChildren(...cats.map(x => h('li', { class: 'oc-item' }, h('a', { class: 'oc-card', href: `/occasions/${x.slug}`, 'data-slug': x.slug },
        PHOTOS[x.slug] ? h('span', { class: 'oc-arch oc-photo' }, h('img', { src: `${PHOTOS[x.slug]}-192.webp`, srcset: `${PHOTOS[x.slug]}-192.webp 192w, ${PHOTOS[x.slug]}-384.webp 384w`, sizes: '(min-width: 860px) 150px, 18vw', alt: '', width: '192', height: '192', loading: 'lazy', decoding: 'async' }))
          : h('span', { class: 'oc-arch' }, h('img', { src: MOTIFS.has(x.slug) ? `/img/occasions/motif/${x.slug}.svg` : (x.image || '/img/occasions/motif/wedding.svg'), alt: '', width: '96', height: '96', loading: 'lazy', decoding: 'async' })),
        h('span', { class: 'oc-name', text: SHORT[x.slug] || x.name })))));
    } catch { /* keep the built-in row */ }
  }, { timeout: 3000 });
})();

observeReveal();

/* ── Hero · "the seal breaks" (see site.css). Light sweeps the envelope, the seal splits, the flap folds back,
   the card rises and is set down in front, petals lift; then the card turns through occasions. Tap to replay. ── */
(() => {
  const stage = document.getElementById('hero-stage'), env = document.getElementById('hero-env'); if (!stage || !env) return;
  const q = s => env.querySelector(s);
  const flap = q('.e-flap'), card = q('.e-card'), face = q('.c-face'), seal = q('.e-seal'), shine = q('.e-shine');
  const sl = q('.s-l'), sr = q('.s-r'), petals = document.getElementById('hero-petals');
  // petal ring on the halo (12 lotus petals)
  const ring = document.getElementById('hero-ring');
  if (ring) for (let k = 0; k < 12; k++) { const p = document.createElementNS('http://www.w3.org/2000/svg', 'path'); p.setAttribute('d', 'M200 52c14 22 14 44 0 66c-14-22-14-44 0-66z'); p.setAttribute('transform', `rotate(${k * 30} 200 200)`); ring.append(p); }

  const faces = [
    { o: 'wedding', hi: 'शुभ विवाह', name: 'Amit <i>&amp;</i> Janaki', line: 'request the joy of your company' },
    { o: 'griha', hi: 'गृह प्रवेश', name: 'Our New Home', line: 'come bless our new beginning' },
    { o: 'birthday', hi: 'जन्मदिन', name: 'A First Birthday', line: 'join us for cake &amp; laughter' },
    { o: 'puja', hi: 'पूजा', name: 'Satyanarayan Katha', line: 'seek blessings with our family' }
  ];
  const setFace = f => { face.dataset.o = f.o; face.querySelector('.c-hi').textContent = f.hi; face.querySelector('.c-name').innerHTML = f.name; face.querySelector('.c-line').innerHTML = f.line; };
  const easeOut = 'cubic-bezier(.16,1,.3,1)', easeIO = 'cubic-bezier(.65,0,.25,1)';
  const wait = ms => new Promise(r => setTimeout(r, ms));
  let busy = false, opened = false, fi = 0, cycle = 0, run = 0;
  const anims = [];
  const A = (el, kf, o) => { const a = el.animate(kf, { fill: 'forwards', ...o }); anims.push(a); return a; };
  const geo = () => ({ h: env.offsetHeight, w: env.offsetWidth });

  function reset() {
    anims.splice(0).forEach(a => a.cancel());
    clearInterval(cycle); petals.replaceChildren();
    flap.style.zIndex = ''; card.style.zIndex = '';
    fi = 0; setFace(faces[0]); opened = false;
    stage.classList.remove('is-open', 'show-hint');
  }
  function finalState() {   // reduced motion: open, still
    const { h } = geo();
    flap.style.transform = 'perspective(900px) rotateX(180deg)'; flap.style.zIndex = '0';
    seal.style.opacity = '0'; card.style.zIndex = '7';
    card.style.transform = `translateY(${-h * .42}px) scale(1.06)`;
    stage.classList.add('is-open');
  }
  function burst(n = 18) {
    const { h, w } = geo();
    const top = stage.offsetHeight - env.offsetHeight - parseFloat(getComputedStyle(env).bottom);   // mouth of the envelope, in stage px
    const cols = ['#E9A23B', '#F2C35B', '#C2415B', '#E07A8B', '#E4C98E'];
    for (let k = 0; k < n; k++) {
      const p = document.createElement('i');
      p.style.top = `${top + h * .1}px`;
      p.style.background = `linear-gradient(135deg, ${cols[k % cols.length]}, ${cols[(k + 2) % cols.length]})`;
      petals.append(p);
      const dx = (Math.random() - .5) * w * 1.5, up = h * (.55 + Math.random() * .6), down = h * (.5 + Math.random() * .7), r = (Math.random() - .5) * 720;
      A(p, [
        { transform: 'translate(0,0) rotate(0deg) scale(.3)', opacity: 0 },
        { transform: `translate(${dx * .55}px,${-up}px) rotate(${r * .5}deg) scale(1)`, opacity: 1, offset: .35 },
        { transform: `translate(${dx}px,${down}px) rotate(${r}deg) scale(.85)`, opacity: 0 }
      ], { duration: 2600 + Math.random() * 1400, delay: Math.random() * 260, easing: 'cubic-bezier(.2,.7,.3,1)' });
    }
  }
  async function turn() {
    if (document.hidden || !opened) return;
    const a = face.animate([{ transform: 'rotateY(0deg)' }, { transform: 'rotateY(90deg)' }], { duration: 380, easing: 'cubic-bezier(.5,0,.75,0)', fill: 'forwards' });
    await a.finished; fi = (fi + 1) % faces.length; setFace(faces[fi]);
    const b = face.animate([{ transform: 'rotateY(-90deg)' }, { transform: 'rotateY(0deg)' }], { duration: 560, easing: easeOut, fill: 'forwards' });
    await b.finished; a.cancel(); b.cancel();
  }
  async function open() {
    if (busy) return; busy = true; const id = ++run;
    reset(); flap.style.transform = ''; seal.style.opacity = ''; card.style.transform = '';
    if (reduceMotion.matches) { finalState(); busy = false; return; }
    const { h } = geo();
    // 1 · light sweeps the envelope
    A(shine, [{ opacity: 0, backgroundPosition: '-100% 0' }, { opacity: 1, offset: .2 }, { opacity: 0, backgroundPosition: '200% 0' }], { duration: 1100, easing: 'ease-in-out' });
    await wait(650); if (id !== run) return;
    // 2 · the seal presses and splits
    await A(seal, [{ transform: 'scale(1)' }, { transform: 'scale(1.12)' }, { transform: 'scale(.96)' }], { duration: 320, easing: easeIO }).finished;
    A(sl, [{ transform: 'none', opacity: 1 }, { transform: 'translate(-34%,18%) rotate(-28deg)', opacity: 0 }], { duration: 700, easing: easeOut });
    A(sr, [{ transform: 'none', opacity: 1 }, { transform: 'translate(34%,22%) rotate(24deg)', opacity: 0 }], { duration: 700, easing: easeOut });
    burst(6);
    await wait(240); if (id !== run) return;
    // 3 · the flap folds back (drops behind the card halfway)
    A(flap, [{ transform: 'perspective(900px) rotateX(0deg)' }, { transform: 'perspective(900px) rotateX(180deg)' }], { duration: 900, easing: easeIO });
    await wait(450); flap.style.zIndex = '0';
    await wait(380); if (id !== run) return;
    // 4 · the card rises out, then is set down in front
    await A(card, [{ transform: 'translateY(0) scale(1)' }, { transform: `translateY(${-h * .64}px) scale(1)` }], { duration: 900, easing: easeOut }).finished;
    if (id !== run) return;
    card.style.zIndex = '7';
    A(card, [{ transform: `translateY(${-h * .64}px) scale(1)` }, { transform: `translateY(${-h * .42}px) scale(1.06)` }], { duration: 700, easing: easeOut });
    stage.classList.add('is-open');
    burst(18);
    await wait(900);
    opened = true; busy = false;
    stage.classList.add('show-hint'); stage.querySelector('.sb-hint span').textContent = 'Tap to open again';
    cycle = setInterval(turn, 3800);
  }
  env.addEventListener('click', () => { if (!busy) open(); });

  // pointer tilt (mouse and trackpad only)
  if (matchMedia('(hover:hover) and (pointer:fine)').matches && !reduceMotion.matches) {
    let tx = 0, ty = 0, cx = 0, cy = 0, raf = 0;
    const loop = () => { cx += (tx - cx) * .08; cy += (ty - cy) * .08; env.style.setProperty('--rx', `${cy.toFixed(2)}deg`); env.style.setProperty('--ry', `${cx.toFixed(2)}deg`); raf = Math.abs(tx - cx) + Math.abs(ty - cy) > .01 ? requestAnimationFrame(loop) : 0; };
    stage.addEventListener('pointermove', e => { const r = stage.getBoundingClientRect(); tx = ((e.clientX - r.left) / r.width - .5) * 14; ty = -((e.clientY - r.top) / r.height - .5) * 10; if (!raf) raf = requestAnimationFrame(loop); });
    stage.addEventListener('pointerleave', () => { tx = ty = 0; if (!raf) raf = requestAnimationFrame(loop); });
  }
  // open once the hero is on screen
  const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); setTimeout(open, reduceMotion.matches ? 0 : 700); } }, { threshold: .4 });
  io.observe(stage);
})();

/* Motion layer (GSAP scroll choreography + 3D hero). Skipped entirely for reduced motion. */
if (!reduceMotion.matches) import('/js/dist/home-motion.js').catch(() => {});

/* ── Hero wall (premium refresh, step 3): real invitation screens drifting in slow columns — 1 on phones, 3 on larger screens.
   Built from the live catalogue, so new designs appear automatically. Pauses on hover/focus and off-screen; still for reduced motion. ── */
(() => {
  const wall = document.getElementById('hx-wall'); if (!wall) return;
  const live = designs.filter(d => d.status === 'available'); if (live.length < 3) return;
  // interleave occasions so neighbouring screens differ
  const byOcc = {}; live.forEach(d => (byOcc[d.occasion] ||= []).push(d));
  const mixed = []; for (let k = 0; mixed.length < live.length; k++) Object.values(byOcc).forEach(l => { if (l[k]) mixed.push(l[k]); });
  const card = (d, hidden) => h('li', hidden ? { 'aria-hidden': 'true' } : {}, h('a', { class: 'hx-card', href: d.detailUrl, tabindex: hidden ? '-1' : null, 'aria-label': hidden ? null : `${d.name} — ${occasionLabel(d.occasion)} invitation` },
    h('img', { src: `${d.phone}-400.webp`, alt: '', width: '400', height: '866', loading: 'lazy', decoding: 'async' }),
    h('span', {}, h('b', { text: d.name }), h('small', { text: occasionLabel(d.occasion) }))));
  const build = () => {
    const n = matchMedia('(max-width: 860px)').matches ? 1 : 3;
    const cols = Array.from({ length: n }, () => []);
    mixed.forEach((d, i) => cols[i % n].push(d));
    cols.forEach(c => { let k = 0; while (c.length < 4) c.push(mixed[(k++ + c.length * 2) % mixed.length]); });   // enough screens for a smooth loop
    wall.replaceChildren(...cols.map((c, i) => h('div', { class: 'hx-col', style: `--dur:${[56, 68, 62][i]}s;--delay:${[-4, -26, -14][i]}s` },
      h('ul', { class: `hx-reel${i === 1 ? ' is-down' : ''}` }, ...c.map(d => card(d, false)), ...c.map(d => card(d, true))))));
    wall.querySelector('img')?.setAttribute('fetchpriority', 'high');
    wall.querySelectorAll('.hx-col:first-child li:nth-child(-n+2) img').forEach(i => i.loading = 'eager');
    wall.classList.add('is-live');
    // a calm, constant pace (~14 px a second) whatever the column length
    requestAnimationFrame(() => wall.querySelectorAll('.hx-col').forEach((col, i) => { const half = col.firstChild.scrollHeight / 2; col.style.setProperty('--dur', `${Math.round(half / 14)}s`); col.style.setProperty('--delay', `-${Math.round(half / 14 * [.1, .55, .3][i % 3])}s`); }));
  };
  build();
  matchMedia('(max-width: 860px)').addEventListener('change', build);
  new IntersectionObserver(([e]) => wall.classList.toggle('is-paused', !e.isIntersecting)).observe(wall);
})();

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

/* ═════════ Sections 4–9 ═════════ */
const IO = (el, fn, opts = { threshold: .25 }) => { if (!el) return; const io = new IntersectionObserver(es => es.forEach(e => fn(e.isIntersecting, e)), opts); io.observe(el); return io; };

/* 04 · The NYOTLY Collection — a slow, endless row of the real published designs, with arrows.
   Drifts gently on its own; arrows step one card; swipe/drag works; pauses on hover, touch, focus and off-screen. */
(() => {
  const sec = document.querySelector('.ex-sec'); if (!sec) return;
  const list = designs.filter(d => d.status === 'available');
  if (!list.length) { sec.hidden = true; return; }
  const view = sec.querySelector('.cm-view'), track = sec.querySelector('.cm-track');
  const card = (d, clone) => h('li', { class: 'cm-item', 'aria-hidden': clone ? 'true' : null },
    h('a', { class: 'cm-card', href: d.detailUrl, tabindex: clone ? '-1' : null, 'aria-label': `${d.name} — ${occasionLabel(d.occasion)} invitation` },
      h('span', { class: 'cm-phone' }, h('img', { src: `/img/designs/${d.id}-phone-400.webp`, srcset: `/img/designs/${d.id}-phone-400.webp 400w, /img/designs/${d.id}-phone-800.webp 800w`, sizes: '(min-width: 900px) 220px, 40vw', alt: '', width: '400', height: '866', loading: 'lazy', decoding: 'async', draggable: 'false',
        onerror: e => { const i = e.target; if (!i.dataset.fb) { i.dataset.fb = 1; i.removeAttribute('srcset'); i.src = `${d.cover}-400.webp`; i.classList.add('is-cover'); } } })),   // real phone screen; falls back to the design cover
      h('span', { class: 'cm-cap' }, h('span', { class: 'cm-name', text: d.name }), h('span', { class: 'cm-occ', text: occasionLabel(d.occasion) }))));
  track.append(...list.map(d => card(d, false)));
  const SPEED = 22;                       // px per second — deliberately slow
  let setW = 0, step = 0, x = 0, last = 0, onScreen = false, hold = 0, anim = null, drag = null;
  function measure() {
    [...track.querySelectorAll('[aria-hidden="true"]')].forEach(n => n.remove());
    const items = [...track.children]; const gap = parseFloat(getComputedStyle(track).columnGap) || 0;
    step = items[0].getBoundingClientRect().width + gap; setW = step * items.length;
    const copies = Math.ceil((view.clientWidth + setW) / setW);   // enough copies to loop seamlessly
    for (let c = 0; c < copies; c++) track.append(...list.map(d => card(d, true)));
    x = ((x % setW) + setW) % setW; paint();
  }
  const paint = () => { track.style.transform = `translate3d(${-x}px,0,0)`; };
  const wrap = () => { if (x >= setW) x -= setW; if (x < 0) x += setW; };
  const ease = t => 1 - Math.pow(1 - t, 3);
  function go(dir) {                      // arrows: glide exactly one card
    const from = x; let to = (dir > 0 ? Math.floor(x / step + 1e-4) + 1 : Math.ceil(x / step - 1e-4) - 1) * step; if (Math.abs(to - x) < step * .35) to += dir * step; const t0 = performance.now(), dur = reduceMotion.matches ? 1 : 700;
    if (from === to) return; anim = { from, to, t0, dur }; hold = performance.now() + 2500;
  }
  function tick(now) {
    const dt = Math.min(250, now - (last || now)); last = now;
    if (anim) { const t = Math.min(1, (now - anim.t0) / anim.dur); x = anim.from + (anim.to - anim.from) * ease(t); if (t === 1) anim = null; }
    else if (!drag && onScreen && !sec.matches(':hover') && !view.contains(document.activeElement) && now > hold && !reduceMotion.matches && !document.hidden) x += SPEED * dt / 1000;
    wrap(); paint(); requestAnimationFrame(tick);
  }
  sec.querySelector('.cm-prev').addEventListener('click', () => go(-1));
  sec.querySelector('.cm-next').addEventListener('click', () => go(1));
  view.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); } });
  // swipe / drag (a real drag doesn't open the card)
  view.addEventListener('pointerdown', e => { if (e.button) return; anim = null; drag = { x0: e.clientX, y0: e.clientY, start: x, moved: false, id: e.pointerId }; });
  view.addEventListener('pointermove', e => { if (!drag) return; const dx = e.clientX - drag.x0;
    if (!drag.moved && Math.abs(dx) > 6 && Math.abs(dx) > Math.abs(e.clientY - drag.y0)) { drag.moved = true; view.setPointerCapture?.(drag.id); }
    if (drag.moved) { x = drag.start - dx; wrap(); } });
  const end = () => { if (!drag) return; if (drag.moved) { hold = performance.now() + 2500; view.addEventListener('click', ev => ev.preventDefault(), { capture: true, once: true }); } drag = null; };
  view.addEventListener('pointerup', end); view.addEventListener('pointercancel', end);
  view.addEventListener('touchstart', () => { hold = performance.now() + 4000; }, { passive: true });
  IO(sec, v => { onScreen = v; sec.classList.toggle('is-in', v || sec.classList.contains('is-in')); }, { threshold: .1 });
  let rz; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(measure, 150); });
  const start = () => { measure(); requestAnimationFrame(tick); };
  track.querySelector('img').complete ? start() : requestAnimationFrame(start);
  // honest note about occasions without published designs yet
  const catOf = key => occasionsList.find(o => o.key === key)?.category;
  const have = new Set(list.map(d => catOf(d.occasion)));
  const waiting = occasionsList.filter(o => !have.has(o.category)).map(o => o.label);
  sec.querySelector('.ex-soon').textContent = waiting.length ? `New ${waiting.join(', ')} collections are being designed now.` : '';
})();

/* Section labels as letter tiles (HOW IT WORKS style): tiles flip into place when the label arrives (replays each visit) */
document.querySelectorAll('[data-tiles]').forEach(box => {
  const text = box.textContent.trim().toUpperCase();
  box.setAttribute('aria-label', box.textContent.trim()); box.classList.add('tiles'); box.textContent = '';
  const words = text.split(/\s+/).map(w => { const s = document.createElement('span'); s.className = 'tiles-w'; s.dataset.w = w; box.append(s); Motion.flap(s, ' '.repeat(w.length)); s.removeAttribute('aria-label'); return s; });
  let shown = false;
  IO(box, v => {
    if (v && !shown) { shown = true; words.forEach((w, k) => setTimeout(() => Motion.flap(w, w.dataset.w), k * 260)); }
    if (!v && shown && box.getBoundingClientRect().top > innerHeight) { shown = false; words.forEach(w => Motion.flap(w, ' '.repeat(w.dataset.w.length))); }
  }, { threshold: .6 });
});

/* 05 · The Stage — loads the REAL invitation into the phone on tap; music pauses when it scrolls away */
(() => {
  const btn = document.getElementById('st-open'), screen = document.getElementById('st-screen'); if (!btn || !screen || btn.closest('[hidden]')) return;
  const hint = document.getElementById('st-hint'), idle = screen.querySelector('.st-idle'); let frame = null;
  const fit = () => { if (frame) frame.style.setProperty('--k', (screen.clientWidth / 390).toFixed(4)); };
  btn.addEventListener('click', e => {
    const r = btn.getBoundingClientRect(); Motion.burst(r.left + r.width / 2, r.top + r.height / 3, { count: 34 });
    frame = h('iframe', { class: 'st-frame', src: '/i/amit-weds-janaki', title: 'Live sample invitation for Amit and Janaki', loading: 'eager' });
    screen.append(frame); fit(); idle.classList.add('is-gone'); hint.hidden = false;
    frame.addEventListener('load', () => { idle.remove(); try { frame.contentWindow.focus(); } catch {} }, { once: true });
  });
  document.getElementById('st-reset').addEventListener('click', () => { if (!frame) return; frame.remove(); frame = null; hint.hidden = true; screen.append(idle); idle.classList.remove('is-gone'); btn.focus(); });
  addEventListener('resize', fit, { passive: true });
  IO(screen, v => { if (!v && frame) try { frame.contentWindow.postMessage('nyotly:pause', location.origin); } catch {} }, { threshold: 0 });
})();

/* 06 · The Blueprint — gold line draws with scroll; steps reveal; typed editor; split-flap link */
(() => {
  const sec = document.querySelector('.bp-sec'); if (!sec) return;
  const ink = sec.querySelector('.bp-ink'), L = ink.getTotalLength ? ink.getTotalLength() : 400;
  ink.style.strokeDasharray = `${L}`; ink.style.strokeDashoffset = reduceMotion.matches ? '0' : `${L}`;
  if (!reduceMotion.matches) {
    let raf = 0; const onScroll = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => {
      const r = sec.querySelector('.bp').getBoundingClientRect(), p = Math.min(1, Math.max(0, (innerHeight * .7 - r.top) / r.height));
      ink.style.strokeDashoffset = String(L * (1 - p)); }); };
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }
  sec.querySelectorAll('.bp-step').forEach(st => IO(st, v => { if (!v || st.classList.contains('is-in')) return; st.classList.add('is-in');
    if (st.dataset.step === '2') { const t = st.querySelector('.ed-m-type'), full = t.dataset.type; if (reduceMotion.matches) { t.textContent = full; return; } let i = 0; const tick = () => { t.textContent = full.slice(0, ++i); if (i < full.length) setTimeout(tick, 70); }; setTimeout(tick, 500); }
    if (st.dataset.step === '3') Motion.flap(document.getElementById('bp-flap'), 'AMIT-WEDS-JANAKI');
  }, { threshold: .35 }));
  const copy = document.getElementById('bp-copy');
  copy?.addEventListener('click', async () => { const url = `${location.origin}/i/amit-weds-janaki`; try { await navigator.clipboard.writeText(url); copy.textContent = 'Copied ✓ — paste it anywhere'; } catch { copy.textContent = url; } setTimeout(() => { copy.textContent = 'Copy the demo link'; }, 3000); });
})();

/* 07 · The Anatomy — hovering/tapping a feature brings its screen forward */
(() => {
  const fan = document.getElementById('an-fan'); if (!fan) return;
  const shots = [...fan.querySelectorAll('.an-shot')], items = [...document.querySelectorAll('.an-item')];
  const front = k => { shots.forEach(s => s.classList.toggle('is-front', s.dataset.shot === k)); items.forEach(i => i.classList.toggle('is-on', i.dataset.shot === k)); };
  items.forEach(i => { i.addEventListener('mouseenter', () => front(i.dataset.shot)); i.addEventListener('focus', () => front(i.dataset.shot)); i.addEventListener('click', () => front(i.dataset.shot)); });
  IO(document.querySelector('.an-sec'), v => v && document.querySelector('.an-sec').classList.add('is-in'), { threshold: .2 });
})();

/* 08 · FAQ — one open at a time; gold indicator glides to the open question */
(() => {
  const list = document.getElementById('fq-list'); if (!list) return;
  const ind = list.querySelector('.fq-ind'), items = [...list.querySelectorAll('.fq')];
  const place = () => { const o = items.find(d => d.open); if (!o) { ind.style.opacity = '0'; return; } ind.style.opacity = '1'; ind.style.transform = `translateY(${o.offsetTop}px)`; ind.style.height = `${o.offsetHeight}px`; };
  items.forEach(d => d.addEventListener('toggle', () => { if (d.open) items.forEach(x => { if (x !== d) x.open = false; }); requestAnimationFrame(place); }));
  addEventListener('resize', place, { passive: true }); place();
})();

/* 09 · The Seal — the seal stamps down with a burst of gold when the scene comes into view */
(() => {
  const sec = document.querySelector('.fin-sec'); if (!sec) return;
  IO(sec, v => { if (!v || sec.classList.contains('is-in')) return; sec.classList.add('is-in');
    setTimeout(() => { const s = sec.querySelector('.fin-seal').getBoundingClientRect(); if (s.width) Motion.burst(s.left + s.width / 2, s.top + s.height / 2, { count: 44 }); }, reduceMotion.matches ? 0 : 900);
  }, { threshold: .35 });
})();

/* Per-section motion identities (presets from the shared Motion system) */
document.querySelectorAll('[data-motion-preset]:not([hidden])').forEach(s => Motion.applyPreset(s, s.dataset.motionPreset));
