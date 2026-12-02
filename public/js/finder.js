// /finder — the NYOTLY Invitation Finder: five questions on a turning rangoli dial.
// Matches come only from LIVE designs (catalogue.js). Counts are real, nothing is sponsored.
import { h, reduceMotion } from './site.js';
import { Motion } from '/motion/motion.js';
import { occasions, designs, occasionLabel } from '/engine/catalogue.js';
import { openCreate } from './create.js';

const live = designs.filter(d => d.status === 'available');
const planned = designs.filter(d => d.status === 'planned');
const ico = d => h('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true' }, ...d.split('|').map(p => h('path', { d: p })));
const NS = 'http://www.w3.org/2000/svg';
const svg = (tag, attrs) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };

/* ── The five questions. `test(design, value)` decides a match; options list real attributes only. ── */
const has = re => d => (d.features || []).some(f => re.test(f));
const MUSTS = {
  rsvp:      { label: 'Guest RSVP', icon: 'M5 5h14v15H5zM5 9h14M8.5 14.5l2.5 2.5 4.8-4.8', test: has(/rsvp/i) },
  gallery:   { label: 'Photo gallery', icon: 'M4 6h16v12H4zM4 15l4.5-4.5L13 15l2.5-2.5L20 17', test: has(/gallery/i) },
  countdown: { label: 'Countdown', icon: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v5l3 2', test: has(/countdown/i) },
  music:     { label: 'Music', icon: 'M9 18V6l10-2v12M9 18a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0zM19 16a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0z', test: () => true },   // every design gets the NYOTLY music library
  schedule:  { label: 'Many functions', icon: 'M4 5h16v15H4zM4 9h16M8 3v4M16 3v4M8 13h3M8 16h6', test: has(/schedule|timeline/i) },
  maps:      { label: 'Venue maps', icon: 'M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z', test: has(/map/i) }
};
const STEPS = [
  { key: 'occasion', q: 'What are we celebrating?', hint: 'Tap a medallion — the dial turns to your choice.', weight: 3,
    opts: occasions.map(o => ({ v: o.key, label: o.label.replace(' & Rituals', '').replace(' Celebration', ''), icon: o.icon })),
    test: (d, v) => d.occasion === v, chip: v => occasionLabel(v) },
  { key: 'feel', q: 'How should it feel?', hint: 'Pick the mood your guests should feel when it opens.', weight: 2,
    opts: [['Royal', 'Royal & regal', 'M4 18h16l-1.5-9-4 3.5L12 6l-2.5 6.5-4-3.5zM4 21h16'], ['Traditional', 'Sacred & traditional', 'M12 3c2 2.4 2 5.4 0 8-2-2.6-2-5.6 0-8zM5 21V12h14v9M9 21v-5h6v5M3 12h18'],
      ['Cinematic', 'Cinematic & dramatic', 'M4 5h16v14H4zM4 9h16M8 5l-2 4M13 5l-2 4M18 5l-2 4'], ['Floral', 'Floral & romantic', 'M12 12a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM12 6V3M12 12v9M9 9H5a4 4 0 0 0 7 3M15 9h4a4 4 0 0 1-7 3'],
      ['Minimal', 'Modern & minimal', 'M5 5h14v14H5zM9 9h6v6H9z']].map(([v, label, icon]) => ({ v, label, icon })),
    test: (d, v) => d.style === v, chip: v => STEPS[1].opts.find(o => o.v === v)?.label },
  { key: 'opening', q: 'How should guests open it?', hint: 'Every NYOTLY invitation opens like an event.', weight: 1,
    opts: [['envelope', 'Wax-seal envelope', 'M3 7h18v12H3zM3 7l9 6.5L21 7M12 16.5a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2z'], ['doors', 'Carved temple doors', 'M5 21V8a7 7 0 0 1 14 0v13M12 4v17M9.5 13h.01M14.5 13h.01M3 21h18'],
      ['curtain', 'Velvet stage curtain', 'M3 4h18M4 4c0 6 2 12 6 16M20 4c0 6-2 12-6 16M7 4c0 5 1.5 9 3.5 12M17 4c0 5-1.5 9-3.5 12']].map(([v, label, icon]) => ({ v, label, icon })),
    test: (d, v) => d.opening === v, chip: v => STEPS[2].opts.find(o => o.v === v)?.label },
  { key: 'palette', q: 'Which colours speak to you?', hint: 'The palette sets the whole invitation’s glow.', weight: 1,
    opts: [['jewel', 'Burgundy & gold', ['#650D25', '#B78A42']], ['sunlit', 'Saffron & ivory', ['#E07A2E', '#FBF6EC']], ['midnight', 'Midnight & velvet', ['#12040A', '#8E0F22']], ['pastel', 'Pastel & sky', ['#DCE8F5', '#F4C9CC']]].map(([v, label, sw]) => ({ v, label, sw })),
    test: (d, v) => d.palette === v, chip: v => STEPS[3].opts.find(o => o.v === v)?.label },
  { key: 'musts', q: 'What must it include?', hint: 'Choose as many as you like, then tap the seal.', weight: 1, multi: true,
    opts: Object.entries(MUSTS).map(([v, m]) => ({ v, label: m.label, icon: m.icon })),
    test: (d, vs) => vs.every(v => MUSTS[v].test(d)), chip: vs => vs.map(v => MUSTS[v].label).join(' · ') }
];

/* ── state (also mirrored in the URL so matches can be shared) ── */
const A = {};   // answers: key → value | array; missing = skipped / not yet
let step = 0;
const asked = () => STEPS.filter(s => A[s.key] !== undefined && !(s.multi && !A[s.key].length));
const fits = (d, list = asked()) => list.every(s => s.test(d, A[s.key]));
const strict = () => live.filter(d => fits(d));
function scored() {
  const list = asked(), total = list.reduce((n, s) => n + s.weight, 0) || 1;
  return live.map(d => { const hit = list.filter(s => s.test(d, A[s.key])); return { d, hit, miss: list.filter(s => !hit.includes(s)), score: hit.reduce((n, s) => n + s.weight, 0) / total }; })
    .filter(r => !A.occasion || r.d.occasion === A.occasion || !live.some(d => d.occasion === A.occasion))   // never show another occasion's design as a "match"
    .sort((a, b) => b.score - a.score || a.d.sort - b.d.sort);
}

/* ── elements ── */
const $ = id => document.getElementById(id);
const fd = $('fd'), ring = $('fd-ring'), art = $('fd-art'), seal = $('fd-seal'), dial = $('fd-dial');
const q = $('fd-q'), hint = $('fd-hint'), kicker = $('fd-kicker');
const prog = [...$('fd-prog').children], num = $('fd-num'), countTxt = $('fd-count-txt'), status = $('fd-status'), chips = $('fd-chips'), meter = $('fd-meter'), fan = $('fd-fan');
const back = $('fd-back'), skip = $('fd-skip'), reset = $('fd-reset');
const res = $('fd-res');
const fast = () => reduceMotion.matches || Motion.level === 'off';

/* ── rangoli artwork: drawn fresh for every question (gold line draws itself) ── */
function drawArt(n) {
  art.replaceChildren();
  const petals = Math.max(8, n * 2);
  art.append(svg('circle', { r: 96, class: 'r0' }), svg('circle', { r: 88, class: 'r1' }), svg('circle', { r: 47, class: 'r1' }), svg('circle', { r: 40, class: 'r0' }));
  for (let i = 0; i < petals; i++) {
    const a = i * 360 / petals;
    art.append(svg('path', { d: 'M0 -48 C 9 -60, 9 -76, 0 -86 C -9 -76, -9 -60, 0 -48Z', transform: `rotate(${a})`, class: 'pt', style: `--k:${i}` }));
    art.append(svg('circle', { cx: 0, cy: -92, r: 1.6, transform: `rotate(${a + 180 / petals})`, class: 'dt' }));
  }
  art.querySelectorAll('path, circle').forEach(p => { const L = Math.ceil(p.getTotalLength?.() || 600); p.style.setProperty('--len', L); });
  art.classList.remove('is-drawn'); void art.getBoundingClientRect(); art.classList.add('is-drawn');
}

/* ── the dial ── */
let rot = 0;
function optionCount(s, v) { const pre = STEPS.filter(x => x !== s && A[x.key] !== undefined && !(x.multi && !A[x.key].length)); return live.filter(d => fits(d, pre) && s.test(d, s.multi ? [v] : v)).length; }
function buildDial(dir = 1) {
  const s = STEPS[step], n = s.opts.length, cur = A[s.key];
  ring.classList.add('is-out');
  setTimeout(() => {
    ring.replaceChildren(); dial.style.setProperty('--n', n);
    const sel = s.multi ? -1 : s.opts.findIndex(o => o.v === cur);
    rot = sel >= 0 ? -sel * 360 / n : 0; ring.style.setProperty('--rot', rot + 'deg');
    s.opts.forEach((o, i) => {
      const c = optionCount(s, o.v), on = s.multi ? (cur || []).includes(o.v) : cur === o.v;
      const input = h('input', { type: s.multi ? 'checkbox' : 'radio', name: 'fd-' + s.key, value: o.v, class: 'sr-only' }); input.checked = on;
      const lab = h('label', { class: 'fd-opt' + (on ? ' is-on' : '') + (c ? '' : ' is-zero'), style: `--a:${i * 360 / n}deg;--k:${i}` },
        input,
        h('span', { class: 'fd-med' },
          o.sw ? h('span', { class: 'fd-sw', 'aria-hidden': 'true' }, ...o.sw.map(col => h('i', { style: `background:${col}` }))) : ico(o.icon),
          h('span', { class: 'fd-ol', text: o.label }),
          h('span', { class: 'fd-oc', text: c ? `${c} design${c > 1 ? 's' : ''}` : (s.key === 'occasion' ? 'Coming soon' : 'No match yet') })));
      input.addEventListener('change', () => pick(s, o.v, i, input));
      input.addEventListener('click', e => { if (e.detail === 0 && !s.multi) return; if (!s.multi) advanceSoon(); });   // mouse / tap advances; arrow keys only turn the dial
      ring.append(lab);
    });
    ring.classList.remove('is-out');
    drawArt(n);
    seal.querySelector('#fd-seal-t').textContent = s.multi ? 'Reveal' : 'Finder';
    seal.querySelector('#fd-seal-s').textContent = s.multi ? 'my designs' : `${step + 1} of ${STEPS.length}`;
    seal.classList.toggle('is-cta', !!s.multi);
    seal.setAttribute('aria-label', s.multi ? 'Reveal my designs' : `Continue — step ${step + 1} of ${STEPS.length}`);
  }, fast() ? 0 : 260);
}
let advTimer = 0;
function advanceSoon() { clearTimeout(advTimer); advTimer = setTimeout(next, fast() ? 120 : 780); }
function pick(s, v, i, input) {
  if (s.multi) { const l = new Set(A[s.key] || []); input.checked ? l.add(v) : l.delete(v); A[s.key] = [...l]; input.closest('.fd-opt').classList.toggle('is-on', input.checked); }
  else {
    A[s.key] = v; ring.querySelectorAll('.fd-opt').forEach(l => l.classList.toggle('is-on', l.querySelector('input').checked));
    const n = s.opts.length, target = -i * 360 / n; let d = ((target - rot) % 360 + 540) % 360 - 180; rot += d; ring.style.setProperty('--rot', rot + 'deg');
    const r = seal.getBoundingClientRect(); seal.classList.remove('is-stamp'); void seal.offsetWidth; seal.classList.add('is-stamp');
    if (!fast()) setTimeout(() => Motion.burst(r.left + r.width / 2, r.top + r.height / 2, { count: 26 }), 260);
  }
  updateLive(); syncUrl();
}

/* ── live match panel: flip counter, fan of real phone screens, answer chips ── */
let lastFan = '';
function updateLive() {
  const m = strict(), near = m.length ? m : scored().slice(0, 3).map(r => r.d);
  const n = m.length;
  Motion.flap(num, String(n).padStart(2, '0'));
  countTxt.textContent = !asked().length ? 'designs ready for you' : n ? (n > 1 ? 'designs match so far' : 'design matches so far') : 'exact matches — closest shown';
  status.textContent = `${n} design${n === 1 ? ' matches' : 's match'} so far.`;
  meter.style.width = `${(asked().length / STEPS.length) * 100}%`;
  const key = near.map(d => d.id).join();
  if (key !== lastFan) {
    lastFan = key; fan.classList.add('is-shuffle');
    setTimeout(() => {
      fan.replaceChildren(...(near.length ? near : live).slice(0, 3).map((d, i, arr) => h('img', { src: `${d.phone}-400.webp`, alt: '', width: '400', height: '866', style: `--i:${i - (arr.length - 1) / 2 + 1}`, onerror: e => { e.target.src = `${d.cover}-400.webp`; } })));
      fan.classList.toggle('is-dim', !n && asked().length > 0); fan.classList.remove('is-shuffle');
    }, fast() ? 0 : 220);
  }
  fan.classList.toggle('is-dim', !n && asked().length > 0);
  renderChips(chips);
}
function renderChips(ul) {
  ul.replaceChildren(...STEPS.map((s, i) => {
    const v = A[s.key]; if (v === undefined || (s.multi && !v.length)) return null;
    return h('li', {}, h('button', { type: 'button', class: 'fd-chip', 'aria-label': `Change: ${s.chip(v)}`, onclick: () => goto(i) }, h('span', { text: s.chip(v) }), h('i', { 'aria-hidden': 'true', text: '✎' })));
  }).filter(Boolean));
}

/* ── navigation ── */
function setStep(i, dir = 1) {
  step = i; const s = STEPS[step];
  prog.forEach((li, k) => { li.classList.toggle('is-done', k < step); li.classList.toggle('is-now', k === step); });
  kicker.textContent = `Invitation Finder · Step ${step + 1} of ${STEPS.length}`;
  q.classList.remove('is-in'); void q.offsetWidth;
  q.textContent = s.q; hint.textContent = s.hint; q.classList.add('is-in');
  back.hidden = step === 0; reset.hidden = !asked().length;
  skip.textContent = s.multi ? 'Skip — show my designs' : 'Skip';
  buildDial(dir);
}
function next() { if (step < STEPS.length - 1) setStep(step + 1); else reveal(); }
function goto(i) { res.hidden = true; fd.hidden = false; setStep(i, -1); scrollTo({ top: 0, behavior: fast() ? 'auto' : 'smooth' }); q.focus({ preventScroll: true }); }
seal.addEventListener('click', () => { const s = STEPS[step]; if (s.multi || A[s.key] !== undefined) next(); else ring.querySelector('input')?.focus(); });
dial.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('input')) { e.preventDefault(); next(); } });
skip.addEventListener('click', () => { const s = STEPS[step]; if (!s.multi) delete A[s.key]; updateLive(); syncUrl(); next(); });
back.addEventListener('click', () => { if (step > 0) setStep(step - 1, -1); });
const startOver = () => { for (const k in A) delete A[k]; history.replaceState(null, '', location.pathname); res.hidden = true; fd.hidden = false; updateLive(); setStep(0); scrollTo({ top: 0 }); q.focus({ preventScroll: true }); };
reset.addEventListener('click', startOver);
$('fd-again').addEventListener('click', startOver);

/* ── results: floating phones, with honest reasons ── */
function reveal() {
  syncUrl(true);
  const list = scored(), perfect = list.filter(r => !r.miss.length), occ = A.occasion;
  const noneForOcc = occ && !live.some(d => d.occasion === occ);
  const soon = planned.filter(d => d.occasion === occ);
  const shown = noneForOcc ? live.map(d => ({ d, hit: [], miss: [], score: 0 })) : list;
  fd.hidden = true; res.hidden = false;
  const title = $('fd-res-title');
  title.replaceChildren(document.createTextNode(noneForOcc ? `${occasionLabel(occ)} designs are on their way.` : perfect.length ? 'Made for your ' : 'Closest to your '),
    noneForOcc ? '' : h('em', { text: occ ? occasionLabel(occ).toLowerCase() + '.' : 'celebration.' }));
  renderChips($('fd-res-chips'));
  $('fd-res-note').textContent = noneForOcc
    ? `We’re crafting ${soon.length ? soon.map(d => d.name).join(', ') : 'new designs'} right now. Meanwhile, these live designs can be adapted for any celebration.`
    : perfect.length ? `${perfect.length} design${perfect.length > 1 ? 's match' : ' matches'} everything you chose.` : 'No design matches every answer yet — here are the closest, with what matches.';
  $('fd-cards').replaceChildren(...shown.map((r, i) => {
    const d = r.d, pct = Math.round(r.score * 100), isPerfect = !r.miss.length && !noneForOcc;
    return h('li', { class: 'fd-card', style: `--i:${i}` },
      h('a', { class: 'fd-ph', href: d.detailUrl, 'aria-label': `${d.name} — explore design` },
        h('span', { class: 'cm-phone' }, h('img', { src: `${d.phone}-400.webp`, srcset: `${d.phone}-400.webp 400w, ${d.phone}-800.webp 800w`, sizes: '(min-width: 900px) 230px, 46vw', alt: '', width: '400', height: '866', loading: i ? 'lazy' : 'eager', onerror: e => { e.target.removeAttribute('srcset'); e.target.src = `${d.cover}-400.webp`; } })),
        h('span', { class: 'fd-holo', 'aria-hidden': 'true' })),
      h('div', { class: 'fd-info' },
        h('span', { class: 'fd-badge' + (isPerfect ? ' is-perfect' : ''), text: noneForOcc ? 'Live design' : isPerfect ? (i === 0 ? '★ Best match' : 'Perfect match') : `${pct}% match` }),
        h('h2', { text: d.name }), h('p', { class: 'fd-meta', text: `${occasionLabel(d.occasion)} · ${d.style}` }),
        r.hit.length || r.miss.length ? h('ul', { class: 'fd-why' }, ...r.hit.map(s => h('li', { class: 'ok', text: s.chip(A[s.key]) })), ...r.miss.map(s => h('li', { class: 'no', text: s.chip(A[s.key]) }))) : h('p', { class: 'fd-sum', text: d.summary }),
        h('div', { class: 'fd-card-btns' }, h('a', { class: 'fd-btn fd-btn-ghost', href: d.previewUrl }, 'Preview'), h('button', { type: 'button', class: 'fd-btn fd-btn-buy', onclick: () => openCreate(d) }, `Buy ₹${d.price || 499}`))));
  }));
  $('fd-res-eyebrow').textContent = 'Your matches';
  scrollTo({ top: 0 }); res.focus({ preventScroll: true });
  if (!fast()) setTimeout(() => { const t = title.getBoundingClientRect(); Motion.burst(t.left + t.width / 2, t.top + t.height / 2, { count: 60 }); }, 350);
}
function tilesIn(box, text) {
  box.replaceChildren(); box.classList.add('tiles');
  const words = text.split(' ').map(w => { const s = h('span', { class: 'tiles-w' }); box.append(s); Motion.flap(s, ' '.repeat(w.length)); s.removeAttribute('aria-label'); return [s, w]; });
  words.forEach(([s, w], k) => setTimeout(() => Motion.flap(s, w), 200 + k * 260));
}

/* ── share / restore answers through the URL ── */
function syncUrl(done) {
  const p = new URLSearchParams();
  STEPS.forEach(s => { const v = A[s.key]; if (v !== undefined && !(s.multi && !v.length)) p.set(s.key, s.multi ? v.join(',') : v); });
  if (done) p.set('show', '1');
  history.replaceState(null, '', p.toString() ? `?${p}` : location.pathname);
}
$('fd-share').addEventListener('click', async () => {
  const url = location.href, btn = $('fd-share');
  try { if (navigator.share) await navigator.share({ title: 'My NYOTLY invitation matches', url }); else { await navigator.clipboard.writeText(url); btn.textContent = 'Link copied ✓'; setTimeout(() => { btn.textContent = 'Share these matches'; }, 2200); } } catch {}
});
(() => {
  const p = new URLSearchParams(location.search);
  STEPS.forEach(s => { const v = p.get(s.key); if (!v) return; if (s.multi) A[s.key] = v.split(',').filter(x => MUSTS[x]); else if (s.opts.some(o => o.v === v)) A[s.key] = v; });
  Motion.init(document);
  updateLive();
  if (p.get('show')) { setStep(STEPS.length - 1); reveal(); } else setStep(0);
})();
