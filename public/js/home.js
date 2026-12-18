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

/* ── Occasions toran (see site.css): the garland is drawn to the real width; medallions drop in on their threads,
   and swing like wind chimes when a finger or pointer sweeps across. Occasions come from the live category list. ── */
(() => {
  const ot = document.getElementById('ot'), track = document.getElementById('ot-track'), wrap = document.getElementById('ot-wrap'), row = document.getElementById('oc-row'), svg = document.getElementById('ot-garland'); if (!ot || !track || !row || !svg) return;
  const prev = document.getElementById('ot-prev'), next = document.getElementById('ot-next');
  const NS = 'http://www.w3.org/2000/svg';
  const SHORT = { wedding: 'Wedding', birthday: 'Birthday', housewarming: 'House\u00ADwarming', puja: 'Puja & Ceremonies', baby: 'Baby & Children' };
  const MOTIFS = new Set(['wedding', 'birthday', 'housewarming', 'puja', 'baby']);
  const el = (t, a) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); return e; };
  function draw() {   // swags of marigolds between the hanging points, mango leaves at each point
    const W = track.clientWidth, n = row.children.length || 5, py = parseFloat(getComputedStyle(row.children[0] || ot).top) || 30;
    svg.setAttribute('viewBox', `0 0 ${W} ${py + 40}`); svg.replaceChildren();
    const o = track.getBoundingClientRect().left, xs = [0, ...[...row.children].map(li => li.getBoundingClientRect().left - o), W], sag = Math.min(26, W / n * .22);
    const beads = el('g', {}), leaves = el('g', {});
    for (let k = 0; k < xs.length - 1; k++) {
      const x0 = xs[k], x1 = xs[k + 1], y0 = k === 0 ? py - 14 : py, y1 = k === xs.length - 2 ? py - 14 : py, cx = (x0 + x1) / 2, cy = Math.max(y0, y1) + sag * 2;
      const steps = Math.max(4, Math.round((x1 - x0) / 9));
      for (let s = 0; s <= steps; s++) {
        const t = s / steps, x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1, y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1;
        const r = W < 500 ? 4.2 : 5.4, alt = (s + k) % 3;
        beads.append(el('circle', { cx: x.toFixed(1), cy: y.toFixed(1), r, fill: alt === 0 ? '#E8781E' : alt === 1 ? '#F2A516' : '#F7C23A' }));
        beads.append(el('circle', { cx: (x - r * .3).toFixed(1), cy: (y - r * .35).toFixed(1), r: (r * .35).toFixed(1), fill: '#FFE7A6', opacity: '.7' }));
      }
    }
    xs.slice(1, -1).forEach(x => [-28, 0, 28].forEach(a => leaves.append(el('path', { d: `M${x} ${py}c-5 8-5 18 0 26c5-8 5-18 0-26z`, fill: a ? '#4E7A3A' : '#3E6A2E', transform: `rotate(${a} ${x} ${py})` }))));
    svg.append(leaves, beads);
  }
  const card = (slug, name, img) => h('li', { class: 'ot-hang' }, h('span', { class: 'ot-sway' }, h('span', { class: 'ot-swing' },
    h('span', { class: 'ot-thread', 'aria-hidden': 'true' }),
    h('a', { class: 'ot-card', href: `/occasions/${slug}`, 'data-slug': slug }, h('span', { class: 'ot-medal' }, h('img', { src: img, alt: '', width: '96', height: '96', loading: 'lazy', decoding: 'async' })),
      h('span', { class: 'ot-tassel', 'aria-hidden': 'true' }), h('span', { class: 'ot-name', text: SHORT[slug] || name })))));
  const index = () => { [...row.children].forEach((li, k) => li.style.setProperty('--i', k)); ot.style.setProperty('--n', Math.max(1, row.children.length)); draw(); };
  const edges = () => {   // arrows and soft edges only when there is more to see
    const more = ot.scrollWidth > ot.clientWidth + 2, l = ot.scrollLeft > 4, r = ot.scrollLeft + ot.clientWidth < ot.scrollWidth - 4;
    wrap.classList.toggle('more-l', more && l); wrap.classList.toggle('more-r', more && r);
    prev.hidden = !(more && l); next.hidden = !(more && r);
  };
  const step = d => ot.scrollBy({ left: d * Math.max(ot.clientWidth * .8, 160), behavior: reduceMotion.matches ? 'auto' : 'smooth' });
  ot.addEventListener('scroll', edges, { passive: true });
  prev.addEventListener('click', () => step(-1)); next.addEventListener('click', () => step(1));
  index(); edges(); new ResizeObserver(() => { draw(); edges(); }).observe(track); new ResizeObserver(edges).observe(ot);
  (window.requestIdleCallback || setTimeout)(async () => {   // follow the live list of featured occasions (up to 6 fit on the garland)
    try {
      const c = await (await fetch('/api/catalogue')).json();
      const cats = c.categories.filter(x => x.featured && !x.parent).sort((a, b) => a.sort - b.sort);
      const want = cats.map(x => x.slug), have = [...row.querySelectorAll('.ot-card')].map(a => a.dataset.slug);
      if (!cats.length || want.join() === have.join()) return;
      row.replaceChildren(...cats.map(x => card(x.slug, x.name, MOTIFS.has(x.slug) ? `/img/occasions/motif/${x.slug}.svg` : (x.image || '/img/occasions/motif/wedding.svg'))));
      index(); edges(); if (ot.classList.contains('is-in')) row.querySelectorAll('.ot-swing').forEach(s => s.style.opacity = 1);
    } catch { /* keep the built-in toran */ }
  }, { timeout: 3000 });

  if (reduceMotion.matches || !('IntersectionObserver' in window)) { ot.classList.add('is-in'); return; }
  const swing = (s, amp) => {   // a damped swing, like a wind chime
    if (s._busy) return; s._busy = true;
    const a = s.animate([0, 1, -.72, .5, -.32, .18, -.08, 0].map(f => ({ rotate: `${(amp * f).toFixed(2)}deg` })), { duration: 2600, easing: 'ease-in-out' });
    a.onfinish = a.oncancel = () => { s._busy = false; };
  };
  // drop in on their threads, one after another
  new IntersectionObserver(([e], o) => {
    if (!e.isIntersecting) return; o.disconnect(); ot.classList.add('is-in');
    row.querySelectorAll('.ot-swing').forEach((s, k) => s.animate([
      { transform: 'translateY(-130%)', opacity: 0 }, { transform: 'translateY(9%)', opacity: 1, offset: .55 },
      { transform: 'translateY(-4%)', offset: .75 }, { transform: 'translateY(1.5%)', offset: .9 }, { transform: 'translateY(0)', opacity: 1 }],
      { duration: 1100, delay: 120 + k * 110, easing: 'cubic-bezier(.3,.6,.4,1)', fill: 'backwards' }).finished.then(() => swing(s, k % 2 ? -7 : 7)));
  }, { threshold: .3 }).observe(ot);
  // a passing finger or pointer sets them swinging, in the direction it moves
  let lx = null;
  const breeze = (x, y) => {
    if (lx === null) { lx = x; return; } const dx = x - lx; lx = x; if (Math.abs(dx) < 2) return;
    row.querySelectorAll('.ot-swing').forEach(s => { const b = s.getBoundingClientRect(); if (x > b.left - 10 && x < b.right + 10 && y > b.top - 40 && y < b.bottom + 20) swing(s, Math.max(-16, Math.min(16, -dx * .9))); });
  };
  ot.addEventListener('pointermove', e => breeze(e.clientX, e.clientY));
  ot.addEventListener('touchmove', e => { const t = e.touches[0]; breeze(t.clientX, t.clientY); }, { passive: true });
  ot.addEventListener('pointerleave', () => { lx = null; }); ot.addEventListener('touchend', () => { lx = null; }, { passive: true });
  row.addEventListener('pointerdown', e => { const s = e.target.closest('.ot-swing'); if (s) swing(s, 9); });
  // swiping the garland sideways sets the medallions swinging the other way, by how fast it moved
  let sl = ot.scrollLeft, st = 0;
  ot.addEventListener('scroll', () => {
    const now = performance.now(), v = (ot.scrollLeft - sl) / Math.max(16, now - st); sl = ot.scrollLeft; st = now;
    if (Math.abs(v) > .25) { const vw = ot.getBoundingClientRect(); row.querySelectorAll('.ot-swing').forEach(s => { const b = s.getBoundingClientRect(); if (b.right > vw.left && b.left < vw.right) swing(s, Math.max(-14, Math.min(14, -v * 9))); }); }
  }, { passive: true });
})();

observeReveal();

/* ── Hero · the guest's journey on a phone (see site.css). Chat → tap the link → the seal parts → the page scrolls
   to the functions → RSVP sent → back to the chat. Runs only while on screen; still frame for reduced motion. ── */
(() => {
  const stage = document.getElementById('hp-stage'), phone = document.getElementById('hp-phone'), scr = document.getElementById('hp-scr');
  if (!stage || !phone || !scr) return;
  const $ = s => scr.querySelector(s);
  const chat = $('.sc-chat'), site = $('.sc-site'), page = $('.st-page'), opener = $('.st-open'), rsvp = $('.st-rsvp');
  const typing = $('.ch-typing'), m1 = $('.ch-m1'), link = $('.ch-link'), done = $('.rv-done'), yes = $('.rv-yes');
  const tap = document.getElementById('hp-tap'), petals = document.getElementById('hp-petals'), cap = document.getElementById('hp-cap');
  const ring = document.getElementById('hp-ring');
  if (ring) for (let k = 0; k < 12; k++) { const p = document.createElementNS('http://www.w3.org/2000/svg', 'path'); p.setAttribute('d', 'M200 52c14 22 14 44 0 66c-14-22-14-44 0-66z'); p.setAttribute('transform', `rotate(${k * 30} 200 200)`); ring.append(p); }

  // scale the 270×585 screen to the phone
  const glass = phone.querySelector('.hp-glass');
  const fit = () => scr.style.setProperty('--s', (glass.clientWidth / 270).toFixed(4));
  fit(); new ResizeObserver(fit).observe(glass);

  const out = 'cubic-bezier(.16,1,.3,1)', io = 'cubic-bezier(.65,0,.25,1)';
  let visible = false, wake = null;
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const ready = async () => { while (!visible || document.hidden) await new Promise(r => (wake = r)); };
  const wait = async ms => { await sleep(ms); await ready(); };
  const A = (el, kf, o) => el.animate(kf, { fill: 'forwards', easing: out, ...o });
  const show = el => { [chat, site].forEach(x => x.classList.toggle('is-on', x === el)); };
  const caption = async t => { cap.classList.add('is-out'); await sleep(260); cap.textContent = t; cap.classList.remove('is-out'); };
  const press = async (x, y) => {   // a fingertip tap at (x, y) in screen px
    tap.style.left = `${x}px`; tap.style.top = `${y}px`;
    await A(tap, [{ opacity: 0, transform: 'scale(1.6)' }, { opacity: 1, transform: 'scale(1)', offset: .5 }, { opacity: 0, transform: 'scale(.8)' }], { duration: 620, easing: 'ease-out', fill: 'none' }).finished;
  };
  const burst = () => {
    const cols = ['#E9A23B', '#F2C35B', '#C2415B', '#E07A8B', '#E4C98E'];
    petals.replaceChildren();
    for (let k = 0; k < 16; k++) {
      const p = document.createElement('i'); p.style.background = `linear-gradient(135deg, ${cols[k % 5]}, ${cols[(k + 2) % 5]})`; p.style.top = '52%'; petals.append(p);
      const dx = (Math.random() - .5) * 240, up = 120 + Math.random() * 160, down = 140 + Math.random() * 220, r = (Math.random() - .5) * 720;
      p.animate([{ transform: 'translate(0,0) rotate(0) scale(.3)', opacity: 0 }, { transform: `translate(${dx * .55}px,${-up}px) rotate(${r / 2}deg) scale(1)`, opacity: 1, offset: .35 }, { transform: `translate(${dx}px,${down}px) rotate(${r}deg) scale(.8)`, opacity: 0 }],
        { duration: 2400 + Math.random() * 1200, delay: Math.random() * 200, easing: 'cubic-bezier(.2,.7,.3,1)', fill: 'forwards' });
    }
  };
  const resetAll = () => {
    scr.getAnimations({ subtree: true }).forEach(a => a.cancel());
    petals.replaceChildren(); show(chat);
  };

  if (reduceMotion.matches) {   // a still frame: the invitation cover on the phone
    show(site); opener.style.display = 'none'; cap.textContent = 'Opens beautifully on every phone'; return;
  }

  async function loop() {
    for (;;) {
      await ready(); resetAll();
      // 1 · the link arrives in a chat
      caption('Shared as one link');
      typing.style.display = ''; A(typing, [{ opacity: 0 }, { opacity: 1 }], { duration: 250 });
      await wait(900); typing.style.display = 'none';
      A(m1, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'none' }], { duration: 420 });
      await wait(700);
      A(link, [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'none' }], { duration: 480 });
      await wait(1300);
      await press(130, 470);
      // 2 · it opens on the phone: the link card grows into the full screen
      caption('Opens on their phone');
      show(site);
      const r = link.getBoundingClientRect(), g = glass.getBoundingClientRect(), s = g.width / 270;
      const t = (r.top - g.top) / s, l = (r.left - g.left) / s, b = 585 - (r.bottom - g.top) / s, rr = 270 - (r.right - g.left) / s;
      await A(site, [{ clipPath: `inset(${t}px ${rr}px ${b}px ${l}px round 14px)` }, { clipPath: 'inset(0 0 0 0 round 0)' }], { duration: 650, easing: io }).finished;
      await wait(900);
      // 3 · tap the seal: the opening screen parts like an envelope
      caption('A grand opening');
      await press(135, 360);
      A(opener.children[0], [{ transform: 'none' }, { transform: 'translateX(-102%) rotateY(-30deg)' }], { duration: 1100, easing: io });
      A(opener.children[1], [{ transform: 'none' }, { transform: 'translateX(102%) rotateY(30deg)' }], { duration: 1100, easing: io });
      A(page, [{ transform: 'scale(1.08)' }, { transform: 'scale(1)' }], { duration: 1600 });
      burst();
      await wait(2400);
      // 4 · the page scrolls to the functions
      caption('Functions, venues, countdown');
      A(page, [{ transform: 'translateY(0)' }, { transform: 'translateY(-585px)' }], { duration: 1600, easing: io });
      await wait(2400);
      // 5 · RSVP
      caption('RSVPs come to you');
      await A(rsvp, [{ transform: 'translateY(105%)' }, { transform: 'none' }], { duration: 600 }).finished;
      await wait(700);
      await press(135, 520);
      A(yes, [{ transform: 'scale(1)' }, { transform: 'scale(.96)' }, { transform: 'scale(1)' }], { duration: 260, fill: 'none' });
      A(done, [{ opacity: 0 }, { opacity: 1 }], { duration: 400, delay: 200 });
      await wait(2600);
      A(scr, [{ opacity: 1 }, { opacity: 0 }], { duration: 450 }); await sleep(470);
      resetAll(); scr.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 450 });
    }
  }
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible && wake) { wake(); wake = null; } }, { threshold: .25 }).observe(stage);
  document.addEventListener('visibilitychange', () => { if (!document.hidden && wake) { wake(); wake = null; } });
  loop();

  // gentle tilt toward the pointer (mouse and trackpad only)
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
    stage.addEventListener('pointermove', e => { const b = stage.getBoundingClientRect(); phone.style.setProperty('--ry', `${(((e.clientX - b.left) / b.width) - .5) * 16}deg`); phone.style.setProperty('--rx', `${-(((e.clientY - b.top) / b.height) - .5) * 10}deg`); });
    stage.addEventListener('pointerleave', () => { phone.style.removeProperty('--ry'); phone.style.removeProperty('--rx'); });
  }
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

/* ── Four features: tiles rise in once; their demos run only while on screen ── */
(() => {
  const ft = document.getElementById('ft'); if (!ft) return;
  if (reduceMotion.matches || !('IntersectionObserver' in window)) { ft.classList.add('is-in'); return; }
  new IntersectionObserver(([e]) => { if (e.isIntersecting) ft.classList.add('is-in'); ft.classList.toggle('is-live', e.isIntersecting); }, { threshold: .2 }).observe(ft);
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
