// Occasion pages: one small ritual per occasion, each with its own kind of motion.
//   index  · life thread   — a gold knot travels along a mauli thread to the bead you pick
//   wedding · saat phere   — the couple walks seven rounds of the fire; each round lights a function
//   birthday · odometer    — the age rolls into place like a counter, and a stamp lands
//   housewarming · kalash  — tip the rice kalash on the threshold; grains scatter and the house lights up
//   puja · aarti           — circle the thali round the lamp; a trail of light builds the circle
//   baby · cradle mobile   — tap a charm; it swings like a pendulum and tells its ceremony
// Every animation respects reduced motion (the end state is shown at once).
import { h, reduceMotion } from './site.js';
const occHref = s => ({ christmas: '/christmas', 'new-years-eve': '/new-years-eve' })[s] || `/occasions/${s}`; // seasonal occasions open their own festive page

const svg = (markup, cls = '') => { const s = h('span', { class: `rt-svg ${cls}`, 'aria-hidden': 'true' }); s.innerHTML = markup; return s; };
const still = () => reduceMotion.matches;
const head = (eyebrow, title, body) => h('div', { class: 'rt-head' }, h('p', { class: 'rt-eye', text: eyebrow }), h('h2', { class: 'rt-h' }, ...title), h('p', { class: 'rt-p', text: body }));
const em = t => h('em', { text: t });

/* ───────── index · the life thread ───────── */
export function lifeThread(cats, info) {
  // life order, not catalogue order
  const order = ['baby', 'birthday', 'wedding', 'housewarming', 'puja'];
  const list = order.map(s => cats.find(c => c.slug === s)).filter(Boolean).concat(cats.filter(c => !order.includes(c.slug)));
  const W = 1000, H = 220;
  const d = `M-20 120 C 120 40, 220 200, 340 120 S 560 40, 680 120 S 900 200, 1020 110`;
  const stage = h('div', { class: 'lt-stage' });
  stage.append(svg(`<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none"><path class="lt-thread" d="${d}"/><path class="lt-thread lt-t2" d="${d}"/></svg>`, 'lt-line'));
  const path = stage.querySelector('.lt-thread');
  const knot = h('span', { class: 'lt-knot', 'aria-hidden': 'true' });
  stage.querySelector('.lt-line').append(knot);
  const beads = list.map((c, i) => {
    const b = h('button', { type: 'button', class: 'lt-bead', role: 'tab', 'aria-selected': 'false', 'aria-controls': 'lt-card', style: `--x:${(i + .5) / list.length}` },
      h('img', { src: c.image || '', alt: '', width: '300', height: '300', loading: 'lazy' }),
      h('span', { text: ({ housewarming: 'New home', 'new-years-eve': 'New Year' })[c.slug] || c.name.split(' & ')[0] }));
    b.addEventListener('click', () => pick(i));
    return b;
  });
  const beadRow = h('div', { class: 'lt-beads', role: 'tablist', 'aria-label': 'Occasions through life' }, beads);
  stage.append(beadRow);
  const card = h('div', { class: 'lt-card', id: 'lt-card', role: 'tabpanel', 'aria-live': 'polite' });
  let cur = -1, at = 0;
  const pointAt = f => { try { const L = path.getTotalLength(); const p = path.getPointAtLength(f * L); return { x: p.x / W, y: p.y / H }; } catch { return { x: f, y: .5 }; } };
  // the bead's x along the stage → the point on the thread with that x
  const fFor = x => { let lo = 0, hi = 1; for (let k = 0; k < 18; k++) { const m = (lo + hi) / 2; pointAt(m).x < x ? lo = m : hi = m; } return lo; };
  const place = f => { const p = pointAt(f); knot.style.left = `${p.x * 100}%`; knot.style.top = `${p.y * 100}%`; };
  function pick(i, instant) {
    if (i === cur) return; cur = i;
    beads.forEach((b, k) => b.setAttribute('aria-selected', String(k === i)));
    const c = list[i], n = info(c);
    card.replaceChildren(
      h('p', { class: 'lt-step', text: `${['Arrival', 'Every year', 'Two families', 'A new door', 'Any day'][order.indexOf(c.slug)] || 'Celebrate'}` }),
      h('h3', { text: c.name }),
      h('p', { text: c.description || '' }),
      h('p', { class: 'lt-meta', text: `${n.occasions} occasions · ${n.designs ? `${n.designs} live design${n.designs > 1 ? 's' : ''}` : 'designs on the way'}` }),
      h('a', { class: 'btn btn-wine btn-sm', href: occHref(c.slug) }, `Open ${c.name.split(' & ')[0]} →`));
    card.animate?.([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: still() ? 1 : 420, easing: 'cubic-bezier(.2,.7,.2,1)' });
    const to = fFor((i + .5) / list.length), from = at;
    if (instant || still()) { at = to; place(to); return; }
    const t0 = performance.now(), dur = 700 + Math.abs(to - from) * 900;
    const step = now => { const k = Math.min(1, (now - t0) / dur), e = k < .5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2; at = from + (to - from) * e; place(at); if (k < 1 && cur === i) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }
  beadRow.addEventListener('keydown', e => { const k = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!k) return; e.preventDefault(); const n = (cur + k + list.length) % list.length; pick(n); beads[n].focus(); });
  requestAnimationFrame(() => pick(list.findIndex(c => c.slug === 'wedding') >= 0 ? list.findIndex(c => c.slug === 'wedding') : 0, true));
  addEventListener('resize', () => cur >= 0 && place(at));
  return h('section', { class: 'rt lt', 'aria-labelledby': 'lt-h' },
    h('div', { class: 'rt-head' }, h('p', { class: 'rt-eye', text: 'One thread, many occasions' }), h('h2', { class: 'rt-h', id: 'lt-h' }, 'From the first ', em('cry'), ' to the next ', em('puja'))),
    stage, card);
}

/* ───────── wedding · saat phere ───────── */
const PHERE = ['Roka', 'Haldi', 'Mehendi', 'Sangeet', 'Baraat', 'Pheras', 'Reception'];
function wedding() {
  const W = 320, H = 210, cx = 160, cy = 112, rx = 128, ry = 74;
  const marks = PHERE.map((_, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / 7; return { x: cx + rx * Math.cos(a), y: cy + ry * Math.sin(a) }; });
  const stage = svg(`<svg viewBox="0 0 ${W} ${H}">
    <ellipse class="ph-path" cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}"/>
    <g class="ph-kund"><path d="M128 146h64l-8-14h-48zM136 132h48l-6-10h-36z"/></g>
    <g class="ph-fire"><path class="f1" d="M160 66c14 16 20 30 12 46-4 8-20 8-24 0-8-16 0-28 12-46z"/><path class="f2" d="M160 86c7 9 10 16 6 24-2 4-10 4-12 0-4-8 0-14 6-24z"/></g>
    ${marks.map((m, i) => `<g class="ph-mark" data-i="${i}"><circle cx="${m.x.toFixed(1)}" cy="${m.y.toFixed(1)}" r="5"/></g>`).join('')}
    <g class="ph-couple"><line class="ph-tie" x1="0" y1="0" x2="0" y2="0"/><circle class="ph-a" r="7"/><circle class="ph-b" r="7"/></g>
  </svg>`, 'ph-stage');
  // embers rising from the fire (only while the scene is on screen)
  const cv = h('canvas', { class: 'ph-sparks', 'aria-hidden': 'true' }); stage.prepend(cv);
  let boost = 0, live = false;
  if (!still() && 'IntersectionObserver' in window) {
    const cx2 = cv.getContext('2d'), P = [];
    const size = () => { const r = stage.getBoundingClientRect(); cv.width = r.width * 2; cv.height = r.height * 2; };
    let raf = 0;
    const tick = () => {
      const w = cv.width, hh = cv.height; cx2.clearRect(0, 0, w, hh);
      const n = boost ? 3 : 1; for (let k = 0; k < n; k++) if (Math.random() < .55) P.push({ x: w * (.5 + (Math.random() - .5) * .06), y: hh * .45, vx: (Math.random() - .5) * 1.2, vy: -(1.4 + Math.random() * 2.2), l: 1, r: 1 + Math.random() * 2.4 });
      cx2.globalCompositeOperation = 'lighter';
      for (let i = P.length - 1; i >= 0; i--) { const p = P[i]; p.x += p.vx + Math.sin(p.y / 18) * .5; p.y += p.vy; p.l -= .012; if (p.l <= 0) { P.splice(i, 1); continue; }
        cx2.fillStyle = `rgba(255,${150 + p.l * 90 | 0},70,${p.l})`; cx2.beginPath(); cx2.arc(p.x, p.y, p.r * p.l + .4, 0, 7); cx2.fill(); }
      if (live) raf = requestAnimationFrame(tick);
    };
    new IntersectionObserver(es => { live = es[0].isIntersecting; if (live) { size(); cancelAnimationFrame(raf); raf = requestAnimationFrame(tick); } }).observe(stage);
    addEventListener('resize', () => live && size());
  }
  const labels = h('ol', { class: 'ph-list' }, PHERE.map((p, i) => h('li', { 'data-i': String(i) }, h('b', { text: String(i + 1) }), p)));
  const say = h('p', { class: 'rt-say', 'aria-live': 'polite', text: 'Seven rounds, seven functions — all in one invitation.' });
  const btn = h('button', { type: 'button', class: 'btn btn-wine rt-btn' }, 'Walk the seven pheras');
  const A = stage.querySelector('.ph-a'), B = stage.querySelector('.ph-b'), tie = stage.querySelector('.ph-tie');
  const pos = t => { const a = -Math.PI / 2 + t * 2 * Math.PI; return [cx + rx * Math.cos(a), cy + ry * Math.sin(a)]; };
  const put = t => { const [x1, y1] = pos(t), [x2, y2] = pos(t - .045); A.setAttribute('cx', x1); A.setAttribute('cy', y1); B.setAttribute('cx', x2); B.setAttribute('cy', y2); tie.setAttribute('x1', x1); tie.setAttribute('y1', y1); tie.setAttribute('x2', x2); tie.setAttribute('y2', y2); };
  put(0);
  const light = n => { stage.querySelectorAll('.ph-mark').forEach((m, i) => m.classList.toggle('is-on', i < n)); labels.querySelectorAll('li').forEach((l, i) => l.classList.toggle('is-on', i < n)); };
  let busy = false;
  btn.addEventListener('click', () => {
    if (busy) return; busy = true; boost = 1; light(0); btn.disabled = true;
    if (still()) { light(7); put(0); done(); return; }
    const per = 1000, t0 = performance.now();
    const step = now => {
      const t = (now - t0) / per; put(t);
      light(Math.min(7, Math.floor(t)));
      if (Math.floor(t) < 7) { const r = Math.floor(t) + 1; say.textContent = `Phera ${r} · ${PHERE[r - 1]}`; requestAnimationFrame(step); }
      else { put(0); light(7); done(); }
    };
    requestAnimationFrame(step);
  });
  function done() { boost = 0; say.textContent = 'Seven functions, one link — each with its own day, time and venue.'; btn.disabled = false; btn.textContent = 'Walk them again'; busy = false; stage.classList.add('is-done'); setTimeout(() => stage.classList.remove('is-done'), 1600); }
  return h('section', { class: 'rt rt-wed', 'aria-labelledby': 'rt-h-wed' },
    h('div', { class: 'rt-head' }, h('p', { class: 'rt-eye', text: 'Saat phere' }), h('h2', { class: 'rt-h', id: 'rt-h-wed' }, 'Every ', em('function'), ', one invitation'), h('p', { class: 'rt-p', text: 'An Indian wedding is a week, not a day. Walk the pheras and watch each function take its place.' })),
    h('div', { class: 'rt-stagebox' }, stage, labels), say, btn);
}

/* ───────── birthday · age odometer ───────── */
const MILESTONES = new Set([1, 16, 18, 21, 25, 30, 40, 50, 60, 70, 75, 80, 90, 100]);
function birthday() {
  let age = 30;
  const cols = [0, 1, 2].map(() => h('span', { class: 'od-col' }, h('span', { class: 'od-reel' }, ...[...Array(10).keys()].map(n => h('span', { text: String(n) })))));
  const meter = h('div', { class: 'od-meter', role: 'img', 'aria-label': 'Age 30' }, ...cols);
  const stamp = h('span', { class: 'od-stamp', 'aria-hidden': 'true' });
  const kind = h('p', { class: 'rt-say', 'aria-live': 'polite' });
  const kindOf = a => a === 1 ? 'First Birthday' : a <= 12 ? 'Kids Birthday' : MILESTONES.has(a) ? 'Milestone Birthday' : 'Birthday Party';
  function show(a, first) {
    age = Math.max(1, Math.min(120, a));
    const digits = String(age).padStart(3, ' ').split('');
    cols.forEach((c, i) => { const ch = digits[i]; c.classList.toggle('is-blank', ch === ' '); c.firstChild.style.transform = `translateY(${-(ch === ' ' ? 0 : +ch) * 10}%)`; if (first || still()) c.firstChild.style.transition = 'none'; else c.firstChild.style.transition = `transform ${.5 + i * .18}s cubic-bezier(.3,1.4,.4,1)`; });
    meter.setAttribute('aria-label', `Age ${age}`);
    const ord = n => n + (['th', 'st', 'nd', 'rd'][(n % 100 > 10 && n % 100 < 14) ? 0 : n % 10] || 'th');
    stamp.textContent = `${ord(age)}!`;
    kind.textContent = `A ${kindOf(age).toLowerCase()} — your invitation shows the age you choose.`;
    if (!first && !still()) stamp.animate([{ transform: 'rotate(-14deg) scale(2.2)', opacity: 0 }, { transform: 'rotate(-14deg) scale(.92)', opacity: 1, offset: .7 }, { transform: 'rotate(-14deg) scale(1)', opacity: 1 }], { duration: 520, delay: 520, easing: 'cubic-bezier(.3,.7,.3,1)', fill: 'backwards' });
    picks.forEach(p => p.setAttribute('aria-pressed', String(+p.dataset.a === age)));
  }
  const picks = [1, 5, 16, 18, 21, 30, 50, 60, 75].map(a => h('button', { type: 'button', class: 'od-pick', 'data-a': String(a), 'aria-pressed': 'false', onclick: () => show(a) }, String(a)));
  const minus = h('button', { type: 'button', class: 'od-step', 'aria-label': 'One year younger', onclick: () => show(age - 1) }, '−');
  const plus = h('button', { type: 'button', class: 'od-step', 'aria-label': 'One year older', onclick: () => show(age + 1) }, '+');
  queueMicrotask(() => show(30, true));
  return h('section', { class: 'rt rt-bday', 'aria-labelledby': 'rt-h-bday' },
    h('div', { class: 'rt-head' }, h('p', { class: 'rt-eye', text: 'Who is turning what?' }), h('h2', { class: 'rt-h', id: 'rt-h-bday' }, 'Roll the ', em('age')), h('p', { class: 'rt-p', text: 'From a first birthday to a hundredth, pick an age and watch it land.' })),
    h('div', { class: 'od-box' }, minus, h('div', { class: 'od-wrap' }, h('span', { class: 'od-label', text: 'Turning' }), meter, stamp), plus),
    h('div', { class: 'od-picks', role: 'group', 'aria-label': 'Popular ages' }, picks), kind);
}

/* ───────── housewarming · kalash on the threshold ───────── */
function housewarming() {
  const input = h('input', { type: 'text', class: 'hw-in', maxlength: '18', placeholder: 'Sharma', 'aria-label': 'Your family name', autocomplete: 'family-name', autocapitalize: 'words' });
  const plate = h('span', { class: 'hw-plate' }, h('small', { text: 'The' }), h('b', { text: 'Sharma' }), h('small', { text: 'family' }));
  input.addEventListener('input', () => { plate.children[1].textContent = input.value.trim() || 'Sharma'; });
  const house = svg(`<svg viewBox="0 0 300 220">
    <path class="hw-roof" d="M30 92 150 22l120 70"/>
    <rect class="hw-wall" x="52" y="88" width="196" height="118"/>
    <rect class="hw-win" x="70" y="112" width="40" height="40" rx="3"/><rect class="hw-win" x="190" y="112" width="40" height="40" rx="3"/>
    <path class="hw-door" d="M128 206v-68a22 22 0 0 1 44 0v68z"/>
    <path class="hw-step" d="M108 206h84v8h-84z"/>
  </svg>`, 'hw-house');
  const kalash = svg(`<svg viewBox="0 0 60 70"><path class="k-rice" d="M18 14c4-7 20-7 24 0z"/><path class="k-pot" d="M20 14h20l-2 6c10 4 14 12 14 22 0 14-10 24-22 24S8 56 8 42c0-10 4-18 14-22z"/><path class="k-band" d="M10 38h40"/></svg>`, 'hw-kalash');
  const grains = h('span', { class: 'hw-grains', 'aria-hidden': 'true' });
  const scene = h('div', { class: 'hw-scene' }, house, plate, kalash, grains);
  const say = h('p', { class: 'rt-say', 'aria-live': 'polite', text: 'Write your family name on the door, then step in.' });
  const btn = h('button', { type: 'button', class: 'btn btn-wine rt-btn' }, 'Tip the kalash');
  btn.addEventListener('click', () => {
    scene.classList.remove('is-in'); void scene.offsetWidth;
    const name = plate.children[1].textContent;
    if (!still()) {
      kalash.animate([{ transform: 'rotate(0)' }, { transform: 'rotate(-12deg)', offset: .3 }, { transform: 'rotate(78deg) translateY(4px)' }], { duration: 650, easing: 'cubic-bezier(.5,0,.3,1)', fill: 'forwards' });
      grains.replaceChildren();
      for (let i = 0; i < 26; i++) {
        const g = h('i'); grains.append(g);
        const dx = 20 + Math.random() * 150, up = 18 + Math.random() * 40;
        g.animate([{ transform: 'translate(0,0) rotate(0)', opacity: 1 }, { transform: `translate(${dx * .5}px,${-up}px) rotate(${Math.random() * 360}deg)`, opacity: 1, offset: .45 }, { transform: `translate(${dx}px,${8 + Math.random() * 10}px) rotate(${Math.random() * 720}deg)`, opacity: 1 }],
          { duration: 700 + Math.random() * 400, delay: 420 + i * 12, easing: 'cubic-bezier(.3,.4,.5,1)', fill: 'forwards' });
      }
      setTimeout(() => scene.classList.add('is-in'), 1100);
      setTimeout(() => kalash.getAnimations().forEach(a => a.cancel()), 4200);
    } else scene.classList.add('is-in');
    say.textContent = `Shubh Griha Pravesh — the ${name} family welcomes you home.`;
    btn.textContent = 'Once more';
  });
  return h('section', { class: 'rt rt-home', 'aria-labelledby': 'rt-h-home' },
    h('div', { class: 'rt-head' }, h('p', { class: 'rt-eye', text: 'Griha Pravesh' }), h('h2', { class: 'rt-h', id: 'rt-h-home' }, 'A new door, a ', em('first'), ' step'), h('p', { class: 'rt-p', text: 'The new bride tips the rice kalash across the threshold — plenty spills into the home. Try it.' })),
    h('label', { class: 'hw-field' }, h('span', { text: 'Family name' }), input), scene, say, btn);
}

/* ───────── puja · aarti ───────── */
const PUJAS = ['Satyanarayan Katha', 'Lakshmi Puja', 'Ganesh Puja', 'Havan', 'Jagran', 'Sundarkand Path', 'Rudrabhishek', 'Mata Ki Chowki'];
function puja() {
  const S = 280, C = S / 2, R = 104;
  const cv = h('canvas', { class: 'ar-trail', width: String(S * 2), height: String(S * 2), 'aria-hidden': 'true' });
  const lamp = svg(`<svg viewBox="0 0 80 80"><path class="ar-flame" d="M40 10c8 10 11 19 6 27-2 4-10 4-12 0-5-8-2-17 6-27z"/><path class="ar-dish" d="M14 44h52c-2 12-12 20-26 20S16 56 14 44z"/></svg>`, 'ar-lamp');
  const om = h('span', { class: 'ar-om', lang: 'hi', 'aria-hidden': 'true', text: 'ॐ' });
  const thali = h('button', { type: 'button', class: 'ar-thali', 'aria-label': 'Aarti thali — drag it round the lamp, or press to circle it' }, svg(`<svg viewBox="0 0 40 40"><circle cx="20" cy="22" r="16"/><path d="M20 5c4 5 5 9 2 12-1 2-3 2-4 0-3-3-2-7 2-12z"/></svg>`));
  const ring = h('span', { class: 'ar-count', 'aria-live': 'polite', text: '0 / 3' });
  const stage = h('div', { class: 'ar-stage', style: `--S:${S}px` }, cv, om, lamp, thali, ring);
  const names = h('ul', { class: 'ar-names' }, PUJAS.map(p => h('li', { text: p })));
  const say = h('p', { class: 'rt-say', 'aria-live': 'polite', text: 'Drag the thali round the lamp three times.' });
  const ctx = cv.getContext('2d'); ctx.scale(2, 2);
  let ang = -Math.PI / 2, total = 0, last = null, dragging = false, doneAt = 0;
  const setThali = a => { thali.style.left = `${C + R * Math.cos(a)}px`; thali.style.top = `${C + R * Math.sin(a)}px`; };
  setThali(ang);
  function draw(a0, a1) {
    ctx.strokeStyle = 'rgba(214,150,60,.75)'; ctx.lineWidth = 3 + Math.min(6, total / 6); ctx.lineCap = 'round';
    ctx.shadowColor = 'rgba(240,170,60,.9)'; ctx.shadowBlur = 10;
    ctx.beginPath(); ctx.arc(C, C, R, Math.min(a0, a1), Math.max(a0, a1)); ctx.stroke();
  }
  function advance(d) {
    if (doneAt) return;
    const a1 = ang + d; draw(ang, a1); ang = a1; total += Math.abs(d); setThali(ang);
    const rounds = Math.min(3, Math.floor(total / (2 * Math.PI)));
    ring.textContent = `${rounds} / 3`;
    names.querySelectorAll('li').forEach((li, i) => li.classList.toggle('is-on', i < Math.floor(total / (6 * Math.PI) * PUJAS.length)));
    if (rounds >= 3) finish();
  }
  function finish() {
    doneAt = 1; stage.classList.add('is-done'); names.querySelectorAll('li').forEach(li => li.classList.add('is-on'));
    say.textContent = 'Whatever the puja — date, time and venue — one link for the whole family.';
    again.hidden = false; auto.hidden = true;
  }
  function reset() { ctx.clearRect(0, 0, S, S); ang = -Math.PI / 2; total = 0; doneAt = 0; setThali(ang); ring.textContent = '0 / 3'; stage.classList.remove('is-done'); names.querySelectorAll('li').forEach(li => li.classList.remove('is-on')); say.textContent = 'Drag the thali round the lamp three times.'; again.hidden = true; auto.hidden = false; }
  const angleOf = e => { const r = stage.getBoundingClientRect(); return Math.atan2(e.clientY - r.top - C * r.height / S, e.clientX - r.left - C * r.width / S); };
  thali.addEventListener('pointerdown', e => { dragging = true; last = angleOf(e); thali.setPointerCapture(e.pointerId); e.preventDefault(); });
  thali.addEventListener('pointermove', e => { if (!dragging) return; const a = angleOf(e); let d = a - last; if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI; last = a; advance(d); });
  ['pointerup', 'pointercancel'].forEach(t => thali.addEventListener(t, () => { dragging = false; }));
  const auto = h('button', { type: 'button', class: 'btn btn-wine rt-btn' }, 'Do the aarti');
  const again = h('button', { type: 'button', class: 'btn btn-outline rt-btn', hidden: true, onclick: reset }, 'Again');
  function play() { if (doneAt) return; if (still()) { while (!doneAt) advance(.5); return; } let prev = performance.now(); const step = now => { const dt = Math.min(40, now - prev); prev = now; advance(dt / 1000 * 4.2); if (!doneAt) requestAnimationFrame(step); }; requestAnimationFrame(step); }
  auto.addEventListener('click', play);
  thali.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); play(); } });
  return h('section', { class: 'rt rt-puja', 'aria-labelledby': 'rt-h-puja' },
    h('div', { class: 'rt-head' }, h('p', { class: 'rt-eye', text: 'Aarti' }), h('h2', { class: 'rt-h', id: 'rt-h-puja' }, 'Circle the ', em('light')), h('p', { class: 'rt-p', text: 'Every puja ends in aarti. Take the thali round the lamp, and watch the circle of light close.' })),
    stage, names, say, h('div', { class: 'rt-btns' }, auto, again));
}

/* ───────── baby · cradle mobile ───────── */
const CHARMS = [
  ['Godh Bharai', 'The mother-to-be’s lap is filled with blessings, fruit and gifts by the women of the family.', 'M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16zM12 8v8M8 12h8'],
  ['Baby Shower', 'A party for the parents-to-be — games, food and wishes before the baby arrives.', 'M12 3c4 0 7 3 7 7 0 5-7 11-7 11S5 15 5 10c0-4 3-7 7-7z'],
  ['Naamkaran', 'The naming ceremony — the baby’s name is whispered first, then announced to everyone.', 'M15 4a8 8 0 1 0 5 13A7 7 0 0 1 15 4z'],
  ['Annaprashan', 'The baby’s first taste of rice, often kheer — usually around six months.', 'M4 12h16a8 8 0 0 1-16 0zM9 8c0-2 2-2 2-4M14 8c0-2 2-2 2-4'],
  ['Mundan', 'The first haircut, a blessing for a long and healthy life.', 'M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z']
];
function baby() {
  const card = h('div', { class: 'mb-card', 'aria-live': 'polite' });
  const charms = CHARMS.map(([name, text, d], i) => {
    const b = h('button', { type: 'button', class: 'mb-charm', style: `--i:${i};--len:${[56, 100, 56, 100, 56][i]}px`, 'aria-pressed': 'false' },
      h('span', { class: 'mb-str', 'aria-hidden': 'true' }),
      svg(`<svg viewBox="0 0 24 24"><path d="${d}"/></svg>`, 'mb-ico'),
      h('span', { class: 'mb-name', text: name }));
    b.addEventListener('click', () => pick(i, true));
    return b;
  });
  function pick(i, swing) {
    charms.forEach((c, k) => c.setAttribute('aria-pressed', String(k === i)));
    const [name, text] = CHARMS[i];
    card.replaceChildren(h('h3', { text: name }), h('p', { text }));
    if (swing && !still()) {
      const amp = 26, keys = []; for (let k = 0; k <= 10; k++) keys.push({ transform: `rotate(${(amp * Math.exp(-k / 3.4) * (k % 2 ? -1 : 1)).toFixed(2)}deg)` }); keys[keys.length - 1] = { transform: 'rotate(0deg)' };
      charms[i].animate(keys, { duration: 2400, easing: 'ease-in-out' });
      card.animate([{ clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0 0)' }], { duration: 480, easing: 'cubic-bezier(.2,.7,.2,1)' });
    }
  }
  pick(2);
  return h('section', { class: 'rt rt-baby', 'aria-labelledby': 'rt-h-baby' },
    h('div', { class: 'rt-head' }, h('p', { class: 'rt-eye', text: 'Above the cradle' }), h('h2', { class: 'rt-h', id: 'rt-h-baby' }, 'Little ', em('ceremonies'), ', big blessings'), h('p', { class: 'rt-p', text: 'Tap a charm on the mobile to meet each ceremony.' })),
    h('div', { class: 'mb-stage' }, h('span', { class: 'mb-bar', 'aria-hidden': 'true' }), h('div', { class: 'mb-charms' }, charms)), card);
}

export function ritual(slug) {
  const f = { wedding, birthday, housewarming, puja, baby }[slug];
  return f ? f() : null;
}
