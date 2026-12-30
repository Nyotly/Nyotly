// The wedding landing page (/occasions/wedding): a run of short scenes, each with its own motion.
//   hero        · a mehrab arch of string lights, the bulbs chasing round it
//   week        · colours of the wedding week — the section washes into each function's colour, its motif draws itself
//   showcase    · the designs in a 3D cover-flow; type your names and the centre phone shows them
//   traditions  · tradition names piped in like mehendi from a cone
//   finale      · a marigold garland drops in on a spring
import { h, reduceMotion, SITE } from './site.js';
import { namesPanel } from './names.js';

const still = () => reduceMotion.matches;
const em = t => h('em', { text: t });
const svgEl = markup => { const s = h('span', { class: 'rt-svg', 'aria-hidden': 'true' }); s.innerHTML = markup; return s; };
const onSeen = (el, fn, opts = { threshold: .3 }) => { if (!('IntersectionObserver' in window)) return fn(); const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.disconnect(); fn(); } }), opts); io.observe(el); };
const OPENS = { envelope: 'Opens like an envelope', doors: 'Temple doors open', curtain: 'A curtain rises', glitter: 'Glitter reveal', flaps: 'Folded card opens', gatefold: 'Gatefold opens', tree: 'Light the tree', ribbon: 'Untie the ribbon', bauble: 'Tap the bauble', clock: 'The clock strikes twelve', chandelier: 'Light the chandelier', fireworks: 'Fireworks over the city', wish: 'Blow out the candles', key: 'Turn the first key', petals: 'An offering of petals', bangles: 'Bangles stack and shine', steps: 'Little footsteps walk in', ghanti: 'Ring the temple bell', blueprint: 'The new home is drawn', sky: 'Light the sky lantern', lori: 'Rock the moon cradle' };

/* ───────── hero: the arch of lights (decoration + two calls to action, added to the server-rendered hero) ───────── */
export function weddingHero(firstDesign) {
  document.body.dataset.occ = 'wedding';
  const hero = document.querySelector('.occ-hero'); if (!hero || hero.querySelector('.wd-arch')) return;
  const W = 320, H = 360;
  const d = 'M34 360V170C34 92 104 44 160 12C216 44 286 92 286 170V360';
  const arch = svgEl(`<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none"><path class="wd-arch-line" d="${d}"/><path class="wd-arch-line wd-arch-in" d="M52 360V174C52 104 112 62 160 34C208 62 268 104 268 174V360"/><g class="wd-bulbs"></g></svg>`);
  arch.classList.add('wd-arch');
  hero.prepend(arch);
  const path = arch.querySelector('.wd-arch-line'), g = arch.querySelector('.wd-bulbs');
  try {
    const L = path.getTotalLength(), n = 34;
    g.innerHTML = Array.from({ length: n }, (_, i) => { const p = path.getPointAtLength((i + .5) / n * L); return `<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="3.2" style="--i:${i}"/>`; }).join('');
  } catch {}
  const h1 = hero.querySelector('h1');
  if (hero.querySelector('.wd-ctas')) return;   // already drawn by the server
  h1?.before(h('p', { class: 'wd-eyebrow' }, h('span', { lang: 'hi', text: 'शुभ विवाह' }), ' · Shubh Vivah'));
  const sub = hero.querySelector('#occ-sub');
  sub?.after(h('div', { class: 'wd-ctas' },
    h('a', { class: 'btn wd-btn-gold', href: '#wd-designs' }, 'See the designs'),
    firstDesign ? h('a', { class: 'btn wd-btn-ghost', href: firstDesign.previewUrl }, 'Open a live preview') : ''));
}

/* ───────── colours of the wedding week ───────── */
const WEEK = [
  ['haldi', 'हल्दी', 'Haldi', '#E9B620', '#FFF4CC', 'Turmeric paste for the couple, laughter, and yellow everywhere.', 'M5 14h22a11 7 0 0 1-22 0zM10 14c1.5-4.5 4-6.5 6-6.5s4.5 2 6 6.5M16 4v2'],
  ['mehendi', 'मेहँदी', 'Mehendi', '#5E7B33', '#EEF2DC', 'Henna, folk songs — and the groom’s name hidden somewhere in the bride’s design.', 'M17 4c6 1 10 6 10 12 0 7-6 12-13 12-4 0-7-3-7-6 0-4 3-6 6-6s5-2 5-5c0-3-2-5-5-6 1-1 2-1 4-1zM20 17a1.5 1.5 0 1 0 0 .1'],
  ['sangeet', 'संगीत', 'Sangeet', '#4B3A86', '#ECE8F8', 'Both families on the dance floor, and rehearsed steps that never go to plan.', 'M5 11h22v11H5zM5 11c-2.5 0-2.5 11 0 11M27 11c2.5 0 2.5 11 0 11M10 11l4 11M15 11l4 11M20 11l4 11'],
  ['baraat', 'बारात', 'Baraat', '#D9661C', '#FFEBD8', 'The groom’s procession — dhol, band and dancing all the way to the venue.', 'M4 16a12 9 0 0 1 24 0zM16 7v20M16 27c0 2.4-3 2.4-3 0M8 16v2M24 16v2'],
  ['pheras', 'फेरे', 'Pheras', '#B3202F', '#FCE3E1', 'Seven rounds of the sacred fire, seven promises, one knot.', 'M16 4c4 5 6 9 3 13-1 2-5 2-6 0-3-4-1-8 3-13zM7 21h18l-2.5 6h-13z'],
  ['reception', 'स्वागत', 'Reception', '#A87B32', '#F7EEDB', 'Dinner and blessings, for everyone who could not be there for every ritual.', 'M16 3v5M7 12h18M7 12a9 6 0 0 0 18 0M10 18v4M16 18v6M22 18v4']
];
function week() {
  const sec = h('section', { class: 'wk', 'aria-labelledby': 'wk-h' });
  const cards = WEEK.map(([slug, hi, en, ink, wash, line, d], i) => h('article', { class: 'wk-card', style: `--ink:${ink}`, 'data-i': String(i) },
    svgEl(`<svg viewBox="0 0 32 32"><path pathLength="1" d="${d}"/></svg>`),
    h('p', { class: 'wk-hi', lang: 'hi', text: hi }),
    h('h3', {}, h('a', { href: `/occasions/wedding/${slug === 'mehendi' ? 'mehendi' : slug}`, text: en })),
    h('p', { class: 'wk-line', text: line }),
    h('p', { class: 'wk-on' }, h('b', { text: 'On your invitation' }), 'its own date, time, venue, dress code and countdown.')));
  const rail = h('div', { class: 'wk-rail', tabindex: '0', 'aria-label': 'Wedding functions, scroll sideways' }, cards);
  const dots = h('div', { class: 'wk-dots', 'aria-hidden': 'true' }, WEEK.map(() => h('i')));
  const set = i => { const w = WEEK[i]; sec.style.setProperty('--wash', w[4]); sec.style.setProperty('--ink', w[3]); cards.forEach((c, k) => c.classList.toggle('is-on', k === i)); [...dots.children].forEach((x, k) => x.classList.toggle('is-on', k === i)); };
  set(0);
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => { const v = es.filter(e => e.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0]; if (v) set(+v.target.dataset.i); }, { root: rail, threshold: [.6, .9] });
    cards.forEach(c => io.observe(c));
  }
  cards.forEach((c, i) => c.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') set(i); }));
  sec.append(h('div', { class: 'wk-head' }, h('p', { class: 'rt-eye', text: 'Colours of the wedding week' }), h('h2', { class: 'rt-h', id: 'wk-h' }, 'Each function wears ', em('its own colour')), h('p', { class: 'rt-p', text: 'Swipe through the week. Your invitation gives every function its own page.' })), rail, dots);
  return sec;
}

/* ───────── showcase: 3D cover-flow with your names ───────── */
function showcase(list) {
  if (!list.length) return '';
  let cur = 0, drag = 0;
  const screens = new Map();
  const items = list.map((d, i) => {
    const scr = h('span', { class: 'nm-screen cf-screen' }, h('img', { src: `${d.phone}-400.webp`, srcset: `${d.phone}-400.webp 400w, ${d.phone}-800.webp 800w`, sizes: '220px', alt: `${d.name} wedding invitation design`, width: '400', height: '866', loading: i < 3 ? 'eager' : 'lazy', decoding: 'async', onerror: e => { e.target.removeAttribute('srcset'); e.target.src = `${d.cover}-400.webp`; } }));
    screens.set(d.id, scr);
    const it = h('button', { type: 'button', class: 'cf-item', 'aria-label': `Show ${d.name}` }, h('span', { class: 'cf-phone' }, scr));
    it.addEventListener('click', () => { if (Math.abs(moved) < 6 && i !== cur) go(i); });
    return it;
  });
  const stage = h('div', { class: 'cf-stage', tabindex: '0', role: 'group', 'aria-roledescription': 'carousel', 'aria-label': 'Wedding invitation designs' }, items);
  const name = h('h3', { class: 'cf-name' }), meta = h('p', { class: 'cf-meta' }), price = h('b', { class: 'cf-price' });
  const pv = h('a', { class: 'btn wd-btn-gold cf-pv' }, 'Live preview'), more = h('a', { class: 'btn wd-btn-ghost cf-more' }, 'Details');
  const count = h('span', { class: 'cf-count', 'aria-live': 'polite' });
  const prev = h('button', { type: 'button', class: 'cf-arrow', 'aria-label': 'Previous design', onclick: () => go(cur - 1) }, '‹');
  const next = h('button', { type: 'button', class: 'cf-arrow', 'aria-label': 'Next design', onclick: () => go(cur + 1) }, '›');
  let names = null;
  function layout() {
    const f = cur - drag;
    items.forEach((it, i) => {
      const o = i - f, a = Math.abs(o);
      it.style.transform = `translateX(${o * 58}%) translateZ(${-a * 140}px) rotateY(${Math.max(-1, Math.min(1, o)) * -38}deg) scale(${1 - Math.min(a, 3) * .06})`;
      it.style.zIndex = String(100 - Math.round(a * 10));
      it.style.opacity = a > 3.2 ? '0' : String(1 - Math.min(a, 3) * .18);
      it.classList.toggle('is-center', Math.round(f) === i);
      it.tabIndex = Math.round(f) === i ? -1 : 0;
    });
  }
  function info() {
    const d = list[cur], typed = names?.typed?.() || {}; const q = typed.a || typed.b ? `?a=${encodeURIComponent(typed.a || 'Janaki')}&b=${encodeURIComponent(typed.b || 'Amit')}` : '';
    name.textContent = d.name; meta.textContent = [d.style, d.opens || OPENS[d.opening]].filter(Boolean).join(' · ');
    price.textContent = `₹${d.price || 499}`; pv.href = d.previewUrl + q; more.href = d.detailUrl;
    count.textContent = `${cur + 1} / ${list.length}`;
  }
  function go(i) { cur = (i + list.length) % list.length; drag = 0; stage.classList.remove('is-drag'); layout(); info(); }
  let x0 = 0, moved = 0, down = false;
  stage.addEventListener('pointerdown', e => { down = true; moved = 0; x0 = e.clientX; });
  stage.addEventListener('pointermove', e => { if (!down) return; moved = e.clientX - x0; if (Math.abs(moved) > 6) { stage.classList.add('is-drag'); drag = moved / (stage.clientWidth * .42); layout(); } });
  const up = () => { if (!down) return; down = false; const steps = Math.round(drag); stage.classList.remove('is-drag'); if (steps) go(cur - steps); else { drag = 0; layout(); } setTimeout(() => { moved = 0; }, 0); };
  stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up); stage.addEventListener('pointerleave', up);
  stage.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); } if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); } });
  names = namesPanel(list, { screenFor: d => screens.get(d.id) });
  names.classList.add('cf-names');
  names.querySelector('.nm-title')?.lastChild && (names.querySelector('.nm-title').lastChild.textContent = 'Try it with your names');
  names.querySelector('.nm-help') && (names.querySelector('.nm-help').textContent = 'The designs redraw with your names as you type. Hindi works too. Nothing is saved.');
  names.querySelectorAll('input').forEach(i => i.addEventListener('input', () => setTimeout(info, 200)));
  go(0);
  return h('section', { class: 'cf', id: 'wd-designs', 'aria-labelledby': 'cf-h' },
    h('div', { class: 'wk-head' }, h('p', { class: 'rt-eye', text: `${list.length} wedding designs` }), h('h2', { class: 'rt-h', id: 'cf-h' }, 'Pick the one that ', em('feels like you'))),
    names,
    h('div', { class: 'cf-wrap' }, prev, stage, next),
    h('div', { class: 'cf-info' }, h('p', { class: 'cf-top' }, count, price), name, meta, h('div', { class: 'cf-btns' }, pv, more)));
}

/* ───────── traditions, piped like mehendi ───────── */
function traditions(trads) {
  const groups = [['regional', 'Regional'], ['religious', 'Faiths'], ['other', 'And also']];
  const sec = h('section', { class: 'tr', 'aria-labelledby': 'tr-h' },
    h('div', { class: 'wk-head' }, h('p', { class: 'rt-eye', text: 'Every tradition welcome' }), h('h2', { class: 'rt-h', id: 'tr-h' }, 'Written for ', em('your'), ' wedding'), h('p', { class: 'rt-p', text: 'Maithil or Marathi, Nikah or Anand Karaj — choose yours to see its functions.' })),
    ...groups.map(([g, label]) => { const ts = trads.filter(t => t.group === g && !t.parent); return ts.length ? h('div', { class: 'tr-group' }, h('p', { class: 'tr-label', text: label }), h('div', { class: 'tr-chips' }, ts.map((t, i) => h('a', { class: 'tr-chip', href: `/occasions/wedding/${t.slug}`, style: `--i:${i}` }, t.name)))) : ''; }));
  if (still()) sec.classList.add('is-in'); else onSeen(sec, () => sec.classList.add('is-in'), { threshold: .25 });
  return sec;
}

/* ───────── finale: the marigold garland ───────── */
function finale() {
  const W = 400, beads = [];
  const swag = (x0, x1, y0, sag, r, step) => { const out = []; const n = Math.round((x1 - x0) / step); for (let i = 0; i <= n; i++) { const t = i / n, x = x0 + (x1 - x0) * t, y = y0 + 4 * sag * t * (1 - t); out.push(`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" class="${i % 7 === 3 ? 'mg-leaf' : i % 2 ? 'mg-a' : 'mg-b'}"/>`); } return out.join(''); };
  const g = svgEl(`<svg viewBox="0 0 ${W} 120"><g class="mg-swag">${swag(-10, 210, 6, 70, 9, 11)}${swag(190, 410, 6, 70, 9, 11)}</g><g class="mg-swag mg-back">${swag(90, 310, 2, 34, 6.5, 9)}</g><g class="mg-tassel"><path d="M200 8v34"/><circle cx="200" cy="48" r="8" class="mg-a"/><circle cx="200" cy="62" r="6" class="mg-b"/></g></svg>`);
  g.classList.add('mg');
  const sec = h('section', { class: 'wd-fin', 'aria-labelledby': 'fin-h' }, g,
    h('p', { class: 'wd-eyebrow wd-fin-eye' }, h('span', { lang: 'hi', text: 'पधारो' }), ' · Your guests are waiting'),
    h('h2', { class: 'wd-fin-h', id: 'fin-h' }, 'One link. Every ', em('function'), '. Every guest.'),
    h('p', { class: 'wd-fin-p', text: 'Choose a design, add your functions and family, pay once, edit as often as you like, then share one link on WhatsApp.' }),
    h('div', { class: 'wd-ctas' }, h('a', { class: 'btn wd-btn-gold', href: '#wd-designs' }, 'Choose a design'), h('a', { class: 'btn wd-btn-ghost', href: `https://wa.me/${SITE.whatsapp}`, rel: 'noopener', target: '_blank' }, 'Ask us on WhatsApp')));
  if (!still()) onSeen(sec, () => {
    g.querySelectorAll('.mg-swag, .mg-tassel').forEach((s, k) => s.animate([{ transform: 'translateY(-120px)' }, { transform: 'translateY(14px)', offset: .45 }, { transform: 'translateY(-7px)', offset: .62 }, { transform: 'translateY(3px)', offset: .78 }, { transform: 'translateY(-1px)', offset: .9 }, { transform: 'none' }], { duration: 1500, delay: k * 140, easing: 'cubic-bezier(.3,.6,.4,1)', fill: 'backwards' }));
  }, { threshold: .4 });
  return sec;
}

export function weddingBlocks({ designs, traditions: trads, pheras, chips, finder, extras = [] }) {
  weddingHero(designs[0]);
  pheras?.querySelector('.rt-btn')?.classList.replace('btn-wine', 'wd-btn-gold');
  return [pheras, week(), showcase(designs), ...extras, traditions(trads), finder, chips, finale()].filter(Boolean);
}
