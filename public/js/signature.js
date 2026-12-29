// Nyota Signature (/signature): a sheet that is sketched in pencil and then painted with the visitor's idea, and the message they send us.
// Nothing typed here is stored. Every motion on this page is used once, and none is an opening of a design in the catalogue.
import { SITE, reduceMotion } from '/js/site.js';

const $ = id => document.getElementById(id), form = $('idea'), paper = $('paper'), stage = $('open'), still = () => reduceMotion.matches;
const val = id => $(id).value.trim(), radio = n => form.querySelector(`input[name="${n}"]:checked`);
const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
const svg = (tag, attrs) => { const e = document.createElementNS('http://www.w3.org/2000/svg', tag); for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };
const wait = ms => new Promise(r => setTimeout(r, ms));
const ART = {   // picture, where it sits on the sheet
  Wedding: ['corner-l tl', 'corner-r br', 'couple foot'], Birthday: ['bunting top', 'balloons side', 'cake foot'], 'Griha Pravesh': ['toran top', 'urli foot'],
  'Baby celebration': ['corner-l tl', 'cradle foot'], Puja: ['jasmine top', 'ganesh foot'], Other: ['corner-l tl', 'lotus foot'],
};
const LINE = { Wedding: 'Together with their families', Birthday: 'You are invited to the birthday of', 'Griha Pravesh': 'Come and bless our new home', 'Baby celebration': 'Come and bless our little one', Puja: 'With the blessings of Shri Ganesh', Other: 'You are warmly invited' };
const nice = d => d ? new Date(d + 'T00:00:00').toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' }) : '';

export function message(a) {
  const rows = [['Occasion', a.occ], ['Names', a.names], ['Date', a.date], ['City or venue', a.city], ['Colours', a.tone], ['Opening', a.open], ['What must be in it', a.wish]].filter(r => r[1]);
  return ['Hi NYOTLY, I would like a Nyota Signature invitation, designed only for me.', ...(rows.length ? ['', ...rows.map(r => `${r[0]}: ${r[1]}`)] : [])].join('\n');
}
const answers = () => {
  const o = radio('occ')?.value || '';
  return { occ: o === 'Other' ? val('f-other') || 'Something else' : o, names: val('f-names'), date: nice(val('f-date')), city: val('f-city'), tone: radio('tone')?.value, open: radio('open')?.value, wish: val('f-wish') };
};

/* ── the sheet: pencil first, then colour ── */
const PENCIL = '<svg viewBox="0 0 120 24"><path d="M0 12 20 4v16z" fill="#E9CFA2"/><path d="M0 12l7-2.8v5.6z" fill="#3b3331"/><path d="M20 4h80v5.3H20z" fill="#A92A48"/><path d="M20 9.3h80v5.4H20z" fill="#8D1F3A"/><path d="M20 14.7h80V20H20z" fill="#6C1129"/><path d="M100 4h8v16h-8z" fill="#D9B062"/><path d="M108 4h7a5 5 0 0 1 5 5v6a5 5 0 0 1-5 5h-7z" fill="#E9A0A8"/></svg>';
let sheet, run = 0;
function newSheet({ occ = '', tone = 'ivory', small = '', names = '', when = '' }) {
  const s = el('div', 'sg-sheet'); s.dataset.occ = occ; s.dataset.tone = tone;
  const wash = el('i', 'sg-wash'), guide = el('div', 'sg-guide'), art = el('div', 'sg-art'), text = el('div', 'sg-text');
  const g = svg('svg', { viewBox: '0 0 300 420', fill: 'none' }); for (const d of ['M14 92V14h78M286 92V14h-78M14 328v78h78M286 328v78h-78', 'M52 188h196M78 214h144', 'M96 300c16-36 38-54 54-54s38 18 54 54v72H96z']) g.append(svg('path', { d }));
  guide.append(g, el('span', 'p1', 'your names'), el('span', 'p2', 'your day, your place'), el('span', 'p3', 'your artwork'));
  for (const [i, a] of (ART[occ] || []).entries()) {
    const [n, at] = a.split(' '), b = el('span', `a-${at} n-${n}`); b.style.setProperty('--i', i);
    for (const k of ['-s', '']) { const im = new Image(); im.src = `/img/signature/${n}${k}.webp`; im.alt = ''; im.className = k ? 'sk' : 'pt'; b.append(im); }
    art.append(b);
  }
  text.append(el('small', '', small), el('b', '', names), el('span', '', when));
  s.append(wash, guide, art, text); return s;
}
async function put(data, { quick = false } = {}) {
  const me = ++run, old = sheet; sheet = newSheet(data);
  paper.prepend(sheet);
  if (old) { old.classList.add('is-torn'); setTimeout(() => old.remove(), still() ? 0 : 900); }
  if (!data.occ && !data.small) return sheet.classList.add('is-blank');
  if (still()) return sheet.classList.add('is-done');
  await Promise.race([Promise.all([...sheet.querySelectorAll('img')].map(i => i.decode().catch(() => {}))), wait(2500)]);
  if (me !== run) return;
  if (data.occ) { const p = el('i', 'sg-pencil'); p.innerHTML = PENCIL; sheet.append(p); sheet.classList.add('is-sketch'); await wait(quick ? 1300 : 1700); if (me !== run) return; p.remove(); }
  sheet.classList.add('is-done');
}

/* ── before the visitor starts: five ideas, one after another ── */
const DEMO = [['Wedding', 'maroon', 'Amit & Janaki', '24 January 2027 · Jaipur'], ['Birthday', 'blush', 'Aarohi', '6 February 2027 · Pune'], ['Griha Pravesh', 'haldi', 'The Jha family', '14 February 2027 · Darbhanga'], ['Puja', 'night', 'Ganesh Puja', '20 January 2027 · Mumbai'], ['Baby celebration', 'ivory', 'Our little one', '28 January 2027 · Delhi']];
let mine = false, paused = false, seen = true;
new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(paper);
async function demo() {
  put({}); if (still()) { const [occ, tone, names, when] = DEMO[0]; put({ occ, tone, small: LINE[occ], names, when }); return; }
  $('pause').hidden = false; await wait(900);
  for (let i = 0; !mine; i = (i + 1) % DEMO.length) {
    const [occ, tone, names, when] = DEMO[i]; put({ occ, tone, small: LINE[occ], names, when });
    await wait(6400); while ((paused || !seen || document.hidden) && !mine) await wait(300);
  }
}
$('pause').addEventListener('click', e => { paused = !paused; e.target.textContent = paused ? 'Play' : 'Pause'; });

/* ── the visitor's own answers ── */
function draw(e) {
  const occ = radio('occ')?.value || '', a = answers(), tone = radio('tone')?.dataset.t || 'ivory', started = !!(occ || a.names || a.date || a.city || a.tone);
  if (e && started) {
    const d = { occ, tone, small: (occ === 'Other' && val('f-other')) || LINE[occ] || LINE.Other, names: a.names || 'Your names', when: [a.date || 'Your day', a.city || 'Your place'].join(' · ') };
    if (!mine) { mine = true; $('pause').hidden = true; put(d, { quick: true }); }
    else if (sheet.dataset.occ !== occ) put(d, { quick: true });
    else {
      const [s, n, w] = sheet.querySelector('.sg-text').children; s.textContent = d.small; n.textContent = d.names; w.textContent = d.when;
      if (sheet.dataset.tone !== tone) { const prev = sheet.querySelector('.sg-wash'), next = prev.cloneNode(); prev.style.background = getComputedStyle(prev).backgroundColor; next.style.background = ''; next.classList.add('is-new'); prev.after(next); sheet.dataset.tone = tone; setTimeout(() => prev.remove(), 1200); }
    }
    paper.setAttribute('aria-label', `A sketch of your invitation: ${[a.occ, a.names, a.date, a.city, a.tone].filter(Boolean).join(', ')}`);
  }
  $('other-row').hidden = occ !== 'Other';
  $('soon').hidden = !(val('f-date') && (new Date(val('f-date') + 'T00:00:00') - Date.now()) / 864e5 < 4);
  const t = encodeURIComponent(message(a));
  $('s-wa').href = `https://wa.me/${SITE.whatsapp}?text=${t}`;
  $('s-mail').href = `mailto:support@nyotly.com?subject=${encodeURIComponent('Nyota Signature' + (a.occ ? ': ' + a.occ : ''))}&body=${t}`;
}

/* ── the openings, played over the sheet ── */
const OPEN = {
  // twelve mirrored slices of one flower picture turn, then fly outwards
  kaleido() {
    const k = el('div', 'kd');
    for (let i = 0; i < 12; i++) { const w = el('i'); w.style.setProperty('--a', `${i * 30}deg`); w.style.setProperty('--m', i % 2 ? -1 : 1); w.append(el('b')); k.append(w); }
    stage.append(k); return [2600, 1300];
  },
  // a sheet of folded facets with a crane in the middle; each facet folds away in a wave
  fold() {
    const s = svg('svg', { viewBox: '0 0 300 420', preserveAspectRatio: 'none' }), W = 60, H = 70, lit = ['#E8B4A0', '#DE9C88', '#F0C4B2', '#D58C79'];
    for (let r = 0; r < 6; r++) for (let c = 0; c < 5; c++) for (let h = 0; h < 2; h++) {
      const x = c * W, y = r * H, f = (r + c) % 2, p = f ? (h ? [[x, y], [x + W, y], [x + W, y + H]] : [[x, y], [x + W, y + H], [x, y + H]]) : (h ? [[x, y], [x + W, y], [x, y + H]] : [[x + W, y], [x + W, y + H], [x, y + H]]);
      const g = svg('polygon', { points: p.map(q => q.join()).join(' '), fill: lit[(r * 3 + c * 2 + h) % 4], stroke: '#F7D8CB', 'stroke-width': .6 });
      g.style.setProperty('--d', `${(Math.hypot(c - 2, (r - 2.5) * 1.1) * .13 + h * .06).toFixed(2)}s`); g.style.setProperty('--r', h ? 'rotate3d(1,1,0,95deg)' : 'rotate3d(1,-1,0,95deg)'); s.append(g);
    }
    const crane = svg('g', { class: 'crane' }); for (const [d, f] of [['M150 236 62 150l66 98z', '#FFF7F0'], ['M150 236 238 138l-60 110z', '#FBE6DA'], ['M128 248l50 0-28 50z', '#F3D2C2'], ['M128 248 84 296l66 2z', '#FFF1E8'], ['M178 248l52 34-80 16z', '#E9BFAC'], ['M84 296 52 262l24 6z', '#FFF7F0']]) crane.append(svg('path', { d, fill: f }));
    s.append(crane); stage.append(s); return [1300, 1900];
  },
  // drops of colour fall in water, bloom and swirl, then clear
  ink() {
    stage.insertAdjacentHTML('beforeend', '<svg class="ik" viewBox="0 0 300 420" preserveAspectRatio="none"><defs><filter id="ikf" x="-40%" y="-40%" width="180%" height="180%"><feTurbulence type="fractalNoise" baseFrequency=".011 .016" numOctaves="3" seed="7"/><feDisplacementMap in="SourceGraphic" scale="95"/><feGaussianBlur stdDeviation="1.6"/></filter></defs><rect width="300" height="420" fill="#EAF4F6"/></svg>');
    const g = svg('g', { filter: 'url(#ikf)' });
    [[150, 120, 128, '#E0447C', 0], [70, 250, 120, '#F7B32B', .35], [235, 275, 125, '#2BA6A0', .6], [140, 370, 118, '#8A4FBF', .9], [255, 70, 105, '#F47C5A', 1.15], [40, 60, 100, '#F2A0C0', 1.35]].forEach(([cx, cy, r, fill, d]) => { for (const [k, o, late] of [[1, .55, 0], [.8, .75, .08], [.5, 1, .2]]) { const c = svg('circle', { cx, cy, r: r * k, fill, 'fill-opacity': o }); c.style.animationDelay = `${d + late}s`; g.append(c); } });
    stage.querySelector('.ik').append(g); return [2900, 1500];
  },
  // nothing chosen yet: the pencil writes a question
  ask() {
    const s = svg('svg', { viewBox: '0 0 300 420', class: 'ak' }); s.append(svg('path', { pathLength: 1, d: 'M104 158c2-36 26-58 54-56 32 2 50 26 44 54-6 30-46 36-52 74v24' }), svg('path', { pathLength: 1, class: 'dot', d: 'M150 286c5 0 5 8 0 8s-5-8 0-8' }));
    stage.append(s, el('span', 'ak-t', 'We will invent one for you')); return [2500, 700];
  },
};
let play = 0;
async function open(kind) {
  const me = ++play; stage.className = 'sg-open'; stage.replaceChildren(); $('replay').hidden = !kind; if (!kind) return;
  const [hold, out] = OPEN[kind](); stage.classList.add(kind, 'is-on');
  await wait(hold); if (me !== play) return; stage.classList.add('is-off');
  await wait(still() ? 100 : out); if (me === play) { stage.className = 'sg-open'; stage.replaceChildren(); }
}

form.addEventListener('input', draw);
form.addEventListener('change', e => { if (e.target.name === 'open') open(e.target.dataset.o); });
form.addEventListener('submit', e => e.preventDefault());
$('replay').addEventListener('click', () => open(radio('open')?.dataset.o));
$('s-ig').addEventListener('click', () => {
  const say = t => { $('s-note').textContent = t; };
  (navigator.clipboard?.writeText(message(answers())) ?? Promise.reject()).then(() => say('Copied. Paste it into the Instagram chat and press send.'), () => say('Instagram is open. We could not copy your idea on this browser, so please type it there or use WhatsApp.'));
});
document.querySelectorAll('[data-chat]').forEach(a => { a.href = `https://wa.me/${SITE.whatsapp}?text=${encodeURIComponent(message({}))}`; });
const t = new Date(); $('f-date').min = `${t.getFullYear()}-${String(t.getMonth() + 1).padStart(2, '0')}-${String(t.getDate()).padStart(2, '0')}`;

/* ── guests: a wheel of names, turned by scrolling ── */
const drum = $('drum'), NAMES = ['Meera Aunty', 'Sharma ji', 'Nani', 'Rohan and Ria', 'Chachu', 'Dr Sen', 'Pooja di', 'The Iyers', 'Kabir', 'Dadi', 'Farhan', 'Office gang'], STEP = 360 / NAMES.length;
let turn = 0; const roll = el('div', 'sg-roll'); drum.append(roll);
NAMES.forEach((n, i) => { const s = el('span', '', n); s.style.setProperty('--at', `${-i * STEP}deg`); roll.append(s); });
function spin(deg) { turn = deg; roll.style.setProperty('--turn', `${deg}deg`); const k = ((Math.round(deg / STEP) % 12) + 12) % 12; [...roll.children].forEach((s, i) => s.classList.toggle('is-me', i === k)); return k; }
let typed = false; const guest = $('g-name');
guest.addEventListener('input', () => { const n = guest.value.trim(); if (!typed) { typed = true; const k = spin((Math.round(turn / STEP) + 5) * STEP); typed = { k, was: NAMES[k] }; } roll.children[typed.k].textContent = n || typed.was; });

/* ── 48 hours on the designer's ruler, and the wheel: both follow the scroll ── */
const ruler = $('ruler'), ticks = ruler.querySelector('.sg-ticks'); for (let i = 0; i <= 48; i++) { const k = el('i', i % 12 ? (i % 6 ? '' : 'six') : 'big'); if (i % 12 === 0) k.dataset.n = i; ticks.append(k); }
const part = (box, from, to) => Math.min(1, Math.max(0, (innerHeight * from - box.top) / (innerHeight * (from - to))));
let due = false;
const follow = () => {
  due = false; const r = ruler.getBoundingClientRect(), d = drum.getBoundingClientRect();
  if (r.top < innerHeight && r.bottom > -200) { const h = still() ? 48 : Math.round(part(r, .88, .38) * 48); $('hour').textContent = h; [...ticks.children].forEach((k, i) => { k.classList.toggle('on', i <= h); k.style.setProperty('--up', still() ? 0 : Math.max(0, 1 - Math.abs(i - h) / 5)); }); }
  if (!typed && d.top < innerHeight && d.bottom > 0) spin(still() ? 0 : Math.round(part(d, 1, .12) * 14) * STEP);
};
addEventListener('scroll', () => { if (!due) { due = true; requestAnimationFrame(follow); } }, { passive: true }); addEventListener('resize', follow); follow();

/* ── six words that do what they say ── */
const SAY = ['आपके शब्द', 'તમારા શબ્દો', 'আপনার কথা', 'உங்கள் சொற்கள்', 'Your words'];
const act = {
  look: w => letters(w), move: w => letters(w), people: w => letters(w),
  opening(w, t) { const a = el('i', 'top', t), b = el('i', 'bot', t); w.replaceChildren(el('em', '', 'namaste'), a, b); },
  places(w, t) { w.replaceChildren(document.createTextNode(t)); w.insertAdjacentHTML('beforeend', '<svg class="pin" viewBox="0 0 24 32"><path d="M12 31C5 21 1 17 1 11.500a11 11 0 0 1 22 0C23 17 19 21 12 31z" fill="#A92A48"/><circle cx="12" cy="11.500" r="4.200" fill="#fff"/></svg><u></u>'); },
  words(w) { w.replaceChildren(...SAY.map((x, i) => { const e = el('i', '', x); e.style.setProperty('--n', i); return e; })); },
};
function letters(w) { const t = w.dataset.t; w.replaceChildren(...[...t].map((c, i) => { const e = el('i', '', c === ' ' ? '\u00a0' : c); e.style.setProperty('--n', i); e.style.setProperty('--x', `${((i * 73) % 11 - 5) * 24}px`); e.style.setProperty('--y', `${((i * 47) % 7 - 3) * 16}px`); return e; })); }
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); e.target.classList.add('go'); } }), { rootMargin: '0px 0px -22% 0px' });
if (!still()) document.querySelectorAll('.sg-you [data-w]').forEach(row => {
  const dt = row.querySelector('dt'), t = dt.textContent, w = el('span', 'w'); w.dataset.t = t; w.setAttribute('aria-hidden', 'true'); act[row.dataset.w](w, t);
  dt.replaceChildren(el('span', 'sg-sr', t), w); io.observe(row);
  row.addEventListener('pointerenter', e => { if (e.pointerType !== 'mouse' || row.dataset.busy) return; row.dataset.busy = 1; row.classList.remove('go'); void row.offsetWidth; row.classList.add('go'); setTimeout(() => delete row.dataset.busy, 3200); });
});

/* ── dreams dissolve into one another, once through ── */
const DREAMS = ['A birthday inside a storybook', 'A home that lights up at sunset', 'A puja that begins with a conch', 'A sangeet your guests can play', 'Yours'];
if (!still()) new IntersectionObserver(async ([e], o) => { if (!e.isIntersecting) return; o.disconnect(); for (const d of DREAMS) { await wait(2300); const box = $('dream'), old = box.lastElementChild, n = el('span', 'in', d); old.className = 'out'; box.append(n); setTimeout(() => old.remove(), 1300); } }, { threshold: .6 }).observe($('dream'));

draw(); demo();
