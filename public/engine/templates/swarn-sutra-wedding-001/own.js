// Swarn Sutra · स्वर्ण सूत्र — one golden thread runs through the whole invitation.
// Opening: a velvet night with drifting gold dust; an embossed champagne envelope floats and leans toward the guest's finger. The gold wax
// seal carries the couple's initials. Touch it: the seal splits, the flap turns back on its maroon lining, the card rises out, and the
// camera moves into the card. Page: every part is rebuilt from the couple's own content (nothing invented; empty parts hide themselves):
// a main invitation card · two souls with four notes each · families in a 3D coverflow · a wheel of celebrations · memories hanging on
// golden strings · a wedding journal of sticky notes · the RSVP the engine already runs · a closing that fades to gold.
import { h, img, longDate, timeOf, fmtDate, nameSpan, safeLink } from '../../render.js';
import { ownOpening, svg, loop, onScroll } from '../../openings/shell.js';

const initials = names => names.map(n => [...String(n).replace(/^(smt|shri|sri|dr|mr|mrs|ms)\.?\s+/i, '').trim()][0] || '').filter(Boolean).join('');
const mono = (txt, cls = '') => h('span', { class: `ss-mono ${cls}`, 'aria-hidden': 'true', text: txt });
const firstName = n => String(n || '').trim();
const clean = n => String(n || '').replace(/\s*\(demo\)\s*/gi, ' ').trim();
const lines = t => String(t || '').split(/\n+/).map(x => x.trim()).filter(Boolean);

/* ───────────────────────── opening ───────────────────────── */
export const opening = args => ownOpening(args, 'ss', s => {
  const art = args.config.opening.art, cover = args.content?.cover || {};
  const monoTxt = String(args.content?.closing?.monogram || '').trim() || initials([cover.partnerA, cover.partnerB]).split('').join(' · ');
  const sky = h('div', { class: 'ss-sky' }), cv = h('canvas', { class: 'ss-dust', 'aria-hidden': 'true' });
  const cardWords = h('div', { class: 'ss-card-words' }), card = h('div', { class: 'ss-card' }, h('img', { src: art.card, alt: '', decoding: 'async' }), cardWords);
  const flap = h('div', { class: 'ss-flap' }, h('img', { class: 'ss-flap-out', src: art.flap, alt: '', decoding: 'async' }), h('img', { class: 'ss-flap-in', src: art.flapin, alt: '', decoding: 'async' }));
  const half = side => h('i', { class: `ss-seal-half ss-seal-${side}` }, h('img', { src: art.seal, alt: '', decoding: 'async' }), h('b', { class: 'ss-seal-mono', text: monoTxt }));
  const seal = h('button', { type: 'button', class: 'ss-seal', 'aria-label': args.config.opening.prompt || 'Open the invitation' }, half('l'), half('r'), h('i', { class: 'ss-seal-glint' }));
  const env = h('div', { class: 'ss-env' }, h('div', { class: 'ss-env-in' }, h('img', { class: 'ss-inside', src: art.inside, alt: '', decoding: 'async' }), card, h('img', { class: 'ss-pocket', src: art.pocket, alt: '', decoding: 'async' }), flap, seal, h('i', { class: 'ss-env-shadow' })));
  const kick = h('p', { class: 'ss-kick' }, h('span', { lang: 'hi', text: 'शुभ विवाह' }), h('span', { text: 'An invitation, sealed for you' }));
  const glow = h('i', { class: 'ss-flood' });
  s.stage.append(sky, cv, kick, env, glow);
  const words = () => {   // the names only appear once the guest has touched the seal
    if (cardWords.childElementCount) return; const who = s.names;
    cardWords.append(h('p', { class: 'ss-cw-k', text: cover.heading || 'Together with their families' }),
      h('p', { class: 'ss-cw-n' }, h('span', { text: who[0] || '' }), who[1] ? h('i', { text: '&' }) : null, who[1] ? h('span', { text: who[1] }) : null),
      cover.date ? h('p', { class: 'ss-cw-d', text: fmtDate(new Date(`${cover.date}T12:00:00+05:30`), { day: 'numeric', month: 'long', year: 'numeric' }) }) : null);
  };
  if (s.still) return { auto: () => { s.begin(); words(); s.set('is-open'); s.set('is-flap'); s.set('is-rise'); s.after(1600, () => s.finish(300)); } };

  // gold dust: a few dozen soft points, capped pixel ratio, stops with the opening
  const c = cv.getContext('2d'); let W = 0, H = 0, burst = 0; const motes = [];
  const size = () => { W = s.stage.clientWidth; H = s.stage.clientHeight; const d = Math.min(1.5, devicePixelRatio || 1); cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0); };
  size(); addEventListener('resize', size); s.onEnd(() => removeEventListener('resize', size));
  const mote = (x, y, fast) => ({ x: x ?? Math.random() * W, y: y ?? Math.random() * H, r: .6 + Math.random() * 1.9, vx: (Math.random() - .5) * (fast ? .5 : .06), vy: fast ? -(.15 + Math.random() * .6) : -(.02 + Math.random() * .07), p: Math.random() * 6.3, life: fast ? 1 : 0 });
  for (let i = 0; i < Math.min(70, Math.round(W * H / 9000)); i++) motes.push(mote());
  let tx = 0, ty = 0, rx = 0, ry = 0;
  loop(s, (dt, t) => {
    c.clearRect(0, 0, W, H); c.globalCompositeOperation = 'lighter';
    for (let i = motes.length - 1; i >= 0; i--) { const m = motes[i]; m.x += m.vx * dt; m.y += m.vy * dt; if (m.life) { m.life -= dt / 2600; if (m.life <= 0) { motes.splice(i, 1); continue; } } if (m.y < -10) { m.y = H + 10; m.x = Math.random() * W; }
      const a = (m.life || 1) * (.35 + .4 * Math.sin(t / 900 + m.p) ** 2); const g = c.createRadialGradient(m.x, m.y, 0, m.x, m.y, m.r * 4); g.addColorStop(0, `rgba(255,232,170,${a.toFixed(3)})`); g.addColorStop(1, 'rgba(201,162,78,0)'); c.fillStyle = g; c.beginPath(); c.arc(m.x, m.y, m.r * 4, 0, 6.2832); c.fill(); }
    if (burst > 0) { burst--; const r = env.getBoundingClientRect(), o = s.stage.getBoundingClientRect(); for (let k = 0; k < 3; k++) motes.push(mote(r.left - o.left + r.width * (.3 + Math.random() * .4), r.top - o.top + r.height * .42, true)); }
    rx += (tx - rx) * Math.min(1, dt / 220); ry += (ty - ry) * Math.min(1, dt / 220); env.style.setProperty('--rx', `${rx.toFixed(2)}deg`); env.style.setProperty('--ry', `${ry.toFixed(2)}deg`);
  });
  // the envelope leans toward the finger (or the phone's tilt, where the browser offers it without asking)
  s.stage.addEventListener('pointermove', e => { const r = s.stage.getBoundingClientRect(); ty = ((e.clientX - r.left) / r.width - .5) * 12; tx = -((e.clientY - r.top) / r.height - .5) * 10; });
  const tilt = e => { if (e.gamma == null) return; ty = Math.max(-8, Math.min(8, e.gamma / 4)); tx = Math.max(-7, Math.min(7, (e.beta - 45) / 6)); };
  addEventListener('deviceorientation', tilt); s.onEnd(() => removeEventListener('deviceorientation', tilt));

  let done = false;
  const open = () => {
    if (done) return; done = true; s.begin(); words(); s.set('is-open'); navigator.vibrate?.(10);
    s.after(80, () => { s.set('is-crack'); burst = 14; });
    s.after(620, () => s.set('is-flap'));
    s.after(1080, () => s.set('is-flap-back'));
    s.after(1500, () => s.set('is-rise'));
    s.after(2750, () => s.set('is-zoom'));
    s.after(3500, () => s.leave(800));
  };
  seal.addEventListener('click', e => { e.stopPropagation(); open(); });
  s.stage.addEventListener('click', () => { if (!done) { s.begin(); seal.classList.add('is-nudge'); s.prompt('Tap the gold seal'); setTimeout(() => seal.classList.remove('is-nudge'), 700); } });
  return { auto: open };
});

/* ───────────────────────── page ─────────────────────────
   The inside is built in the same hand as the rest of the house (NYOTLY's own step cards and notebook, and the owner's
   wheel, hanging frames and coverflow): ivory paper, hairline gold, one maroon for the chosen thing, Instrument Serif
   for titles and Manrope for the details. Motion only answers the guest. */

// one line-icon family (24 × 24, 1.6 stroke, currentColor) for the celebrations
const IC = {
  rings: '<circle cx="9" cy="13" r="5.2"/><circle cx="15" cy="13" r="5.2"/><path d="M10.4 5.2 12 3.5l1.6 1.7L12 7z"/>',
  haldi: '<path d="M4 12h16c-.5 4-3.8 7-8 7s-7.5-3-8-7z"/><path d="M8.5 12c.4-2 1.8-3.2 3.5-3.2s3.1 1.2 3.5 3.2"/><path d="M12 3.5c1 1.2 1.5 2.1 1.5 2.8a1.5 1.5 0 0 1-3 0c0-.7.5-1.6 1.5-2.8z"/>',
  mehendi: '<path d="M8.2 20.5v-6L6 11.4a1.3 1.3 0 0 1 2.1-1.5l1 1.2V5.2a1.2 1.2 0 0 1 2.4 0V10V4.2a1.2 1.2 0 0 1 2.4 0V10V5.2a1.2 1.2 0 0 1 2.4 0v6V8.4a1.2 1.2 0 0 1 2.4 0V14c0 3.6-2.5 6.5-6 6.5z"/><circle cx="13.2" cy="15" r="1.4"/>',
  music: '<path d="M9 17.5V6l10-2v11.5"/><circle cx="6.7" cy="17.5" r="2.3"/><circle cx="16.7" cy="15.5" r="2.3"/><path d="M9 9.5l10-2"/>',
  dhol: '<ellipse cx="12" cy="7.5" rx="7" ry="2.6"/><path d="M5 7.5v8.5c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V7.5"/><path d="M5.5 9.5 18.5 16M18.5 9.5 5.5 16"/>',
  garland: '<path d="M5 4c0 8.5 3.2 13.5 7 13.5S19 12.5 19 4"/><circle cx="6.3" cy="9.5" r="1.3"/><circle cx="8.6" cy="13.8" r="1.3"/><circle cx="12" cy="15.6" r="1.3"/><circle cx="15.4" cy="13.8" r="1.3"/><circle cx="17.7" cy="9.5" r="1.3"/><path d="M12 17.5v3"/>',
  fire: '<path d="M5 17h14l-1.6 3.5H6.6z"/><path d="M12 4c2.5 2.6 3.8 4.8 3.8 7a3.8 3.8 0 0 1-7.6 0c0-1.4.6-2.6 1.6-3.6.3 1.4 1 2.1 1.8 2.3C11.3 8 11.4 6 12 4z"/>',
  doli: '<path d="M3 9h18"/><path d="M6.5 9 8 6h8l1.5 3"/><rect x="7" y="9" width="10" height="7" rx="1"/><path d="M12 9v7M9 16l-1 3.5M15 16l1 3.5"/>',
  glasses: '<path d="M6.5 4h5l-.5 5a2 2 0 0 1-4 0z"/><path d="M9 11v7M7 18h4"/><path d="M13 6h5l-.5 5a2 2 0 0 1-4 0z"/><path d="M15.5 13v6M13.5 19h4"/>',
  feast: '<circle cx="12.5" cy="12" r="5.5"/><path d="M3.5 4.5v5a1.5 1.5 0 0 0 3 0v-5M5 9.5v10"/><path d="M20.5 4.5c-1.5 0-2.5 2-2.5 5h2.5v10"/>',
  lotus: '<path d="M12 18c-3-2-4-5.5 0-11 4 5.5 3 9 0 11z"/><path d="M12 18c-3.5 0-6.5-2-7.5-5.5 3.5 0 6 1.6 7.5 5.5zM12 18c3.5 0 6.5-2 7.5-5.5-3.5 0-6 1.6-7.5 5.5z"/><path d="M7 20.5h10"/>',
  roots: '<path d="M12 20.5V10"/><path d="M12 12c0-3.4-2.4-5.6-6-5.6 0 3.4 2.4 5.6 6 5.6z"/><path d="M12 10c0-3.4 2.4-5.6 6-5.6 0 3.4-2.4 5.6-6 5.6z"/><path d="M8 20.5h8"/>',
  path: '<path d="M5 20c0-5 4-6 7-8s6-3 6-8"/><circle cx="5" cy="20" r="1.4"/><path d="M15.5 4H18v2.5"/>',
  globe: '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c2.4 2.2 3.5 5 3.5 8s-1.1 5.8-3.5 8c-2.4-2.2-3.5-5-3.5-8S9.6 6.2 12 4z"/>',
  key: '<circle cx="8" cy="15" r="3.5"/><path d="M10.5 12.5 19 4M16 7l2 2M14 9l1.5 1.5"/>',
  arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>', arrowL: '<path d="M19 12H5M11 6l-6 6 6 6"/>'
};
const icon = (k, cls = 'ss-ic') => svg(`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${IC[k] || IC.lotus}</svg>`, cls);
const EV_ICON = [[/roka|tilak|sagai|mangni|engage|ring/i, 'rings'], [/haldi|pithi|ubtan/i, 'haldi'], [/mehendi|mehndi|henna/i, 'mehendi'], [/sangeet|music|cocktail|dance/i, 'music'], [/baraat|barat/i, 'dhol'],
  [/jaimala|varmala|jaymala|garland/i, 'garland'], [/phera|vivah|wedding|shaadi|shadi|lagan|mandap|saat/i, 'fire'], [/vidaai|vidai|bidai|doli/i, 'doli'], [/reception|party|walima/i, 'glasses'], [/dinner|lunch|bhoj|feast|breakfast/i, 'feast']];
const evIcon = n => (EV_ICON.find(([re]) => re.test(n)) || [0, 'lotus'])[1];
const pad2 = n => String(n).padStart(2, '0');

export function page(root, { config, content, image, cleanups, still }) {
  root.classList.add('ss-on'); const sw = config.swarn || {}, doc = root.ownerDocument, win = doc.defaultView || window;
  const sec = k => root.querySelector(`.sec[data-section="${k}"]`);
  const cover = content.cover || {}, A = firstName(cover.partnerA), B = firstName(cover.partnerB);
  const reveal = (el, cls = 'is-in', margin = '0px 0px -15% 0px') => { if (!el) return; if (still || !('IntersectionObserver' in win)) { el.classList.add(cls); return; } const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { el.classList.add(cls); io.disconnect(); } }), { rootMargin: margin }); io.observe(el); cleanups.push(() => io.disconnect()); };
  const sheet = makeSheet(root);
  const realPhoto = ref => typeof ref === 'string' && ref.startsWith('media:') ? image(ref) : null;   // painted sample scenes never stand in for the couple
  const gal = (content.gallery?.show !== false && content.gallery?.items) || [];
  const couplePhoto = realPhoto((gal.find(g => /forever|together/i.test(g.album || '')) || {}).photo) || realPhoto((gal[0] || {}).photo);
  const monoTxt = String(content.closing?.monogram || '').trim() || initials([A, B]).split('').join(' & ');

  const thread = h('div', { class: 'ss-thread', 'aria-hidden': 'true' }, h('i')); root.append(thread);
  if (!still) onScroll(root, w => { const r = root.getBoundingClientRect(), p = Math.max(0, Math.min(1, -r.top / Math.max(1, r.height - w.innerHeight))); thread.firstChild.style.transform = `scaleY(${p.toFixed(4)})`; }, cleanups);

  /* main invitation */
  const cv = sec('cover');
  if (cv) {
    const at = cover.date ? new Date(`${cover.date}T${cover.time || '12:00'}:00+05:30`) : null;
    const medal = couplePhoto ? h('figure', { class: 'ss-hero-photo' }, img(couplePhoto, '(min-width: 700px) 340px, 60vw', null, `${A} and ${B}`)) : h('figure', { class: 'ss-hero-medal', 'aria-hidden': 'true' }, mono(monoTxt));
    const sparks = h('div', { class: 'ss-sparks', 'aria-hidden': 'true' }, Array.from({ length: 14 }, (_, i) => h('i', { style: `--x:${(i * 37) % 100}%;--d:${(i * 0.7) % 6}s;--s:${.6 + (i % 4) * .25}` })));
    cv.replaceChildren(sparks, h('div', { class: 'ss-hero-card' },
      h('img', { class: 'ss-hero-paper', src: `${sw.card}-800.webp`, srcset: `${sw.card}-800.webp 800w, ${sw.card}.webp 1000w`, sizes: '(min-width: 700px) 560px, 94vw', alt: '', decoding: 'async', fetchpriority: 'high' }),
      h('div', { class: 'ss-hero-in' },
        cover.heading ? h('p', { class: 'ss-hero-k', text: cover.heading }) : null, medal,
        h('h1', { class: 'ss-hero-names' }, nameSpan(A, 'ss-n', 'a'), B ? h('span', { class: 'ss-amp', text: '&' }) : null, B ? nameSpan(B, 'ss-n', 'b') : null),
        cover.message ? h('p', { class: 'ss-hero-msg', text: cover.message }) : null,
        at ? h('p', { class: 'ss-hero-date' }, h('span', { text: fmtDate(at, { weekday: 'long' }) }), h('b', { text: fmtDate(at, { day: 'numeric', month: 'long', year: 'numeric' }) }), cover.time ? h('span', { text: timeOf(at) }) : null) : null,
        cover.city ? h('p', { class: 'ss-hero-city', text: cover.city }) : null,
        cover.familyLine ? h('p', { class: 'ss-hero-fam', text: cover.familyLine }) : null,
        cover.hashtag ? h('p', { class: 'ss-hero-tag', text: cover.hashtag }) : null)),
      h('a', { class: 'scroll-cue ss-cue', href: '#after-cover' }, h('span', { text: 'Begin the story' }), h('i', { 'aria-hidden': 'true' })));
    cv.classList.add('ss-hero');
  }

  coupleSection(sec('couple'), content.couple, { image, reveal });
  familySection(sec('family'), content.family, { image, sheet });
  wheelSection(sec('events'), { monoTxt });
  memoriesSection(sec('gallery'), gal, { image, doc, reveal });
  journalSection(root, content, { sec, reveal });

  /* closing */
  const cl = sec('closing');
  if (cl) {
    const contact = (content.contacts?.items || []).find(x => x.whatsapp || x.phone);
    const wa = contact ? String(contact.whatsapp || contact.phone).replace(/\D/g, '') : '';
    cl.prepend(h('figure', { class: 'ss-close-frame' }, h('img', { class: 'ss-close-oval', src: sw.oval, alt: '', loading: 'lazy', decoding: 'async' }), couplePhoto ? img(couplePhoto, '260px', 'ss-close-photo', `${A} and ${B}`) : mono(monoTxt, 'ss-close-mono')),
      h('div', { class: 'ss-fade-dust', 'aria-hidden': 'true' }, Array.from({ length: 12 }, (_, i) => h('i', { style: `--x:${(i * 41) % 100}%;--d:${(i * .5) % 4}s` }))));
    const acts = h('div', { class: 'ss-close-acts' },
      h('button', { type: 'button', class: 'btn btn-line', onclick: () => win.scrollTo({ top: 0, behavior: still ? 'auto' : 'smooth' }) }, 'Revisit the invitation'),
      wa.length >= 10 ? h('a', { class: 'btn btn-line', href: `https://wa.me/${wa.length === 10 ? '91' + wa : wa}`, target: '_blank', rel: 'noopener noreferrer' }, 'Contact the family') : null);
    const share = cl.querySelector('.share-row'); share ? share.before(acts) : cl.querySelector('.made-with')?.before(acts);
    reveal(cl);
  }
  // headings in the house style: eyebrow · title · a short gold line
  root.querySelectorAll('.sec:not(.sec-cover) > .sec-head').forEach(hd => hd.append(h('i', { class: 'ss-hline', 'aria-hidden': 'true' })));
  doc.addEventListener('nyotly:replied', e => { if (e.detail === 'yes' && root.isConnected && !still) { const r = h('div', { class: 'ss-rain', 'aria-hidden': 'true' }, Array.from({ length: 36 }, (_, i) => h('i', { style: `--x:${Math.random() * 100}%;--d:${Math.random() * 1.6}s;--r:${Math.random() * 360}deg` }))); root.append(r); setTimeout(() => r.remove(), 6000); } });
}

/* a page that opens over everything (used to see a family portrait large) */
function makeSheet(root) {
  const title = h('h3', { class: 'ss-sheet-t', id: 'ss-sheet-t' }), body = h('div', { class: 'ss-sheet-b' });
  const close = h('button', { type: 'button', class: 'ss-sheet-x', 'aria-label': 'Close' }, '×');
  const dlg = h('dialog', { class: 'ss-sheet', 'aria-labelledby': 'ss-sheet-t' }, h('div', { class: 'ss-sheet-page' }, close, title, body));
  close.addEventListener('click', () => dlg.close()); dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  root.append(dlg);
  let back = null; dlg.addEventListener('close', () => { body.replaceChildren(); back?.focus?.({ preventScroll: true }); });
  return { open(t, kids, cls = '') { back = root.ownerDocument.activeElement; title.textContent = t; body.replaceChildren(...[].concat(kids).filter(Boolean)); dlg.className = `ss-sheet ${cls}`; dlg.showModal(); close.focus({ preventScroll: true }); } };
}
/* tabs that behave: roving tabindex, arrow keys, Home/End */
function tabKeys(list, tabs, select, { vertical } = {}) {
  list.addEventListener('keydown', e => { const i = tabs.indexOf(doc0(e.target)), n = tabs.length; if (i < 0) return;
    const m = { ArrowRight: 1, ArrowLeft: -1, ...(vertical !== false ? { ArrowDown: 1, ArrowUp: -1 } : {}) }[e.key];
    const j = m ? (i + m + n) % n : e.key === 'Home' ? 0 : e.key === 'End' ? n - 1 : -1; if (j < 0) return; e.preventDefault(); select(j); tabs[j].focus(); });
}
const doc0 = t => t.closest('[role="tab"]') || t;

/* ── Meet the couple: two cards come in from either side; choose one, then one of four notes ── */
function coupleSection(el, c, { image, reveal }) {
  if (!el || !c) return;
  const head = el.querySelector('.sec-head');
  const people = ['A', 'B'].map(k => {
    const name = firstName(c['name' + k]); if (!name) return null; const facts = (...xs) => xs.filter(x => x[1]);
    const notes = [['Roots', 'roots', facts(['', c['roots' + k]])], ['Journey', 'path', facts(['', c['journey' + k]], ['Studied', c['edu' + k]], ['Works as', c['work' + k]])],
      ['World', 'globe', facts(['', c['world' + k]], ['Loves', c['hobbies' + k]], ['Speaks', c['langs' + k]])], ['Secrets', 'key', facts(['', c['secrets' + k]], ['In their words', c['message' + k]])]].filter(n => n[2].length);
    return { k, name, nick: c['nickname' + k], bio: c['bio' + k], res: image(c['photo' + k]), notes };
  }).filter(Boolean);
  if (!people.length) return;
  let who = 0, note = 0;
  const cards = people.map((p, i) => h('button', { type: 'button', role: 'tab', class: `ss-pc ss-pc-${p.k.toLowerCase()}`, id: `ss-pc-${i}`, 'aria-controls': 'ss-cp-panel' },
    h('span', { class: 'ss-pc-ph' }, p.res ? img(p.res, '120px', null, '') : h('b', { class: 'ss-pc-ini', text: initials([p.name]) })),
    h('span', { class: 'ss-pc-n', text: p.name }), p.nick ? h('span', { class: 'ss-pc-nick', text: `Fondly ${p.nick.replace(/\s*\(demo\)/i, '')}` }) : h('span', { class: 'ss-pc-nick', text: '\u00a0' })));
  const cardRow = h('div', { class: 'ss-pcs', role: 'tablist', 'aria-label': 'The couple' }, cards);
  const segWrap = h('div', { class: 'ss-segc', role: 'tablist', 'aria-label': 'Notes' });
  const pTitle = h('h3', { class: 'ss-cp-t' }), pBody = h('div', { class: 'ss-cp-b' }), pBio = h('p', { class: 'ss-cp-bio' });
  const panel = h('div', { class: 'ss-cp-panel', id: 'ss-cp-panel', role: 'tabpanel', 'aria-live': 'polite' }, pBio, pTitle, pBody);
  let segs = [];
  const draw = () => {
    const p = people[who]; cards.forEach((b, i) => { b.setAttribute('aria-selected', String(i === who)); b.tabIndex = i === who ? 0 : -1; });
    segs = p.notes.map(([t, ic], j) => h('button', { type: 'button', role: 'tab', class: 'ss-sg', 'aria-selected': String(j === note), tabIndex: j === note ? 0 : -1, onclick: () => { note = j; draw(); } }, icon(ic), h('span', { text: t })));
    segWrap.replaceChildren(...segs); segWrap.hidden = !segs.length;
    const n = p.notes[note]; pBio.textContent = p.bio || ''; pBio.hidden = !p.bio;
    pTitle.textContent = n ? `${p.name}’s ${n[0] === 'Secrets' ? 'little secrets' : n[0].toLowerCase()}` : '';
    pBody.replaceChildren(...(n ? n[2].map(([l, v]) => h('p', {}, l ? h('b', { text: l }) : null, ...lines(v).flatMap((x, j) => j ? [h('br'), x] : [x]))) : []));
    panel.classList.remove('is-swap'); void panel.offsetWidth; panel.classList.add('is-swap');
  };
  cards.forEach((b, i) => b.addEventListener('click', () => { who = i; note = Math.min(note, people[i].notes.length - 1); if (note < 0) note = 0; draw(); }));
  tabKeys(cardRow, cards, i => { who = i; draw(); }); segWrap.addEventListener('keydown', e => { const m = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!m || !segs.length) return; e.preventDefault(); note = (note + m + segs.length) % segs.length; draw(); segs[note].focus(); });
  const knot = svg('<svg class="ss-knot" viewBox="0 0 120 60" aria-hidden="true"><path d="M0 30C30 30 38 8 60 30S90 30 120 30" fill="none" stroke="currentColor" stroke-width="1.4" pathLength="1"/><circle cx="60" cy="30" r="6" fill="none" stroke="currentColor" stroke-width="1.4" pathLength="1"/></svg>');
  const union = h('div', { class: 'ss-union' }, knot, h('p', { class: 'ss-union-t' }, h('span', { text: 'Two souls.' }), h('span', { text: 'One beautiful story.' })), c.story ? h('div', { class: 'ss-union-s' }, lines(c.story).map(t => h('p', { text: t }))) : null);
  const little = (c.littleThings || []).filter(x => x.label && (x.a || x.b));
  const table = little.length ? h('div', { class: 'ss-little' }, h('p', { class: 'ss-little-k', text: 'The little things that make us, us' }),
    h('div', { class: 'ss-little-g', role: 'table', 'aria-label': 'The little things that make us, us' },
      h('div', { class: 'ss-little-r ss-little-h', role: 'row' }, h('span', { role: 'columnheader', class: 'ss-vh', text: 'What' }), h('span', { role: 'columnheader', text: firstName(c.nameA) }), h('span', { role: 'columnheader', text: firstName(c.nameB) })),
      little.map((x, i) => h('div', { class: 'ss-little-r', role: 'row', style: `--i:${i}` }, h('span', { role: 'rowheader', class: 'ss-little-l', text: x.label }), h('span', { role: 'cell', text: x.a || '—' }), h('span', { role: 'cell', text: x.b || '—' }))))) : null;
  el.replaceChildren(...[head, h('div', { class: 'ss-couple' }, cardRow, segWrap, panel), union, table].filter(Boolean));
  draw(); reveal(cardRow, 'is-in', '0px 0px -8% 0px'); reveal(union, 'is-met'); reveal(table);
}

/* ── Meet our families: the house coverflow — a lit centre frame, the others turning away in depth ── */
function familySection(el, c, { image, sheet }) {
  if (!el || !c) return;
  const head = el.querySelector('.sec-head');
  const SIDE = { bride: c.brideTitle || 'The bride’s family', groom: c.groomTitle || 'The groom’s family', both: 'Together' };
  let people = (c.members || []).filter(m => m.name || m.photo).map(m => ({ ...m, side: SIDE[m.side] ? m.side : 'both' }));
  if (!people.length) people = [['bride', c.brideFamily], ['groom', c.groomFamily]].filter(x => x[1]).map(([side, name]) => ({ side, name, relation: SIDE[side] }));
  if (!people.length) return;
  people.sort((x, y) => ['bride', 'groom', 'both'].indexOf(x.side) - ['bride', 'groom', 'both'].indexOf(y.side));
  const n = people.length; let i = 0;
  const ini = m => initials(clean(m.name).split(/\s*&\s*|\s+/).filter(w => !/^(smt|shri|sri|the|family|families|and)\.?$/i.test(w)).slice(0, 2)) || '❀';
  const cards = people.map((m, k) => { const res = image(m.photo);
    return h('button', { type: 'button', class: `ss-bf ss-bf-${m.side}`, tabIndex: -1, 'aria-hidden': 'true', onclick: () => { if (drag.moved) return; k === i ? open() : go(k); } },
      h('span', { class: 'ss-frame-body' }, h('span', { class: 'ss-frame-inner' }, res ? img(res, '(max-width: 760px) 56vw, 280px', null, '') : h('span', { class: 'ss-ph-mono' }, h('i', { text: ini(m) }))), h('span', { class: 'ss-frame-glare' }))); });
  const count = h('span', { class: 'ss-bf-count' }), side = h('small'), name = h('h3'), rel = h('p');
  const dots = h('div', { class: 'ss-bf-dots', 'aria-hidden': 'true' }, people.map(() => h('span')));
  const tabs = [...new Set(people.map(p => p.side))];
  const jump = tabs.length > 1 ? h('div', { class: 'ss-chips ss-bf-jump' }, tabs.map(sd => h('button', { type: 'button', class: 'ss-chip', 'data-side': sd, onclick: () => go(people.findIndex(p => p.side === sd)) }, { bride: 'Bride’s side', groom: 'Groom’s side', both: 'Together' }[sd]))) : null;
  const stage = h('div', { class: 'ss-bf-stage', role: 'region', 'aria-roledescription': 'carousel', 'aria-label': 'Our families', tabindex: '0' }, h('span', { class: 'ss-bf-spot', 'aria-hidden': 'true' }), cards);
  const open = () => { const m = people[i], res = image(m.photo); sheet.open(m.relation || SIDE[m.side], [res ? h('figure', { class: 'ss-sheet-ph' }, img(res, '90vw', null, clean(m.name))) : null, h('p', { class: 'ss-sheet-big', text: m.name }), h('p', { class: 'ss-sheet-side', text: SIDE[m.side] })]); };
  const go = k => { i = (k + n) % n;
    cards.forEach((cd, j) => { let d = j - i; if (d > n / 2) d -= n; if (d < -n / 2) d += n; cd.style.setProperty('--d', d); cd.style.setProperty('--ad', Math.abs(d)); cd.classList.toggle('on', !d); cd.classList.toggle('far', Math.abs(d) > 2); });
    const m = people[i]; count.replaceChildren(pad2(i + 1), h('i', { text: ' / ' }), pad2(n)); side.textContent = SIDE[m.side]; rel.textContent = m.relation || '';
    name.textContent = m.name; name.classList.remove('is-swap'); void name.offsetWidth; name.classList.add('is-swap');
    [...dots.children].forEach((s, j) => s.classList.toggle('on', j === i)); el.dataset.side = m.side;
    jump?.querySelectorAll('.ss-chip').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.side === m.side))); };
  const drag = { x: null, moved: false };
  stage.addEventListener('pointerdown', e => { drag.x = e.clientX; drag.moved = false; });
  stage.addEventListener('pointerup', e => { if (drag.x == null) return; const dx = e.clientX - drag.x; drag.x = null; if (Math.abs(dx) > 40) { drag.moved = true; go(i + (dx < 0 ? 1 : -1)); setTimeout(() => { drag.moved = false; }, 0); } });
  stage.addEventListener('keydown', e => { if (e.key === 'ArrowRight') go(i + 1); if (e.key === 'ArrowLeft') go(i - 1); if (e.key === 'Enter') open(); });
  const btn = (lab, ic, f, cls = 'ss-ibtn') => { const b = h('button', { type: 'button', class: cls, 'aria-label': lab, onclick: f }); b.append(icon(ic)); return b; };
  const view = h('button', { type: 'button', class: 'ss-btn-dark', onclick: open }, 'View portrait '); view.append(icon('arrow'));
  const info = h('div', { class: 'ss-bf-info', 'aria-live': 'polite' }, count, side, name, rel, h('div', { class: 'ss-bf-ctl' }, btn('Previous family member', 'arrowL', () => go(i - 1)), view, btn('Next family member', 'arrow', () => go(i + 1))), dots);
  const words = [c.blessing ? h('p', { class: 'ss-fam-bless', text: c.blessing }) : null, c.intro ? h('p', { class: 'ss-fam-intro', text: c.intro }) : null];
  el.replaceChildren(...[head, ...words, jump, stage, info, c.message ? h('p', { class: 'ss-fam-msg', text: c.message }) : null, c.hosts ? h('p', { class: 'ss-fam-msg', text: c.hosts }) : null].filter(Boolean));
  go(0);
}

/* ── The wheel of celebrations: the segments stay still and a gold marker turns to the one chosen ── */
function wheelSection(el, { monoTxt }) {
  const cards = el ? [...el.querySelectorAll('.evs')] : []; if (cards.length < 2) return;
  const list = el.querySelector('.evs-list'), N = cards.length, STEP = 360 / N;
  const info = cards.map((cd, k) => { cd.id ||= `ss-ev-${k}`; cd.setAttribute('role', 'tabpanel'); const t = cd.querySelector('time')?.getAttribute('datetime'); return { name: cd.querySelector('.evs-name')?.textContent || '', at: t ? new Date(t) : null }; });
  const C = 200, RO = 190, RI = 86, GAP = N > 9 ? .9 : 1.2, r2 = v => Math.round(v * 100) / 100;
  const polar = (r, deg) => { const a = (deg - 90) * Math.PI / 180; return [r2(C + r * Math.cos(a)), r2(C + r * Math.sin(a))]; };
  const sector = i => { const a0 = i * STEP - STEP / 2 + GAP, a1 = i * STEP + STEP / 2 - GAP, [x0, y0] = polar(RO, a0), [x1, y1] = polar(RO, a1), [x2, y2] = polar(RI, a1), [x3, y3] = polar(RI, a0); return `M${x0} ${y0}A${RO} ${RO} 0 0 1 ${x1} ${y1}L${x2} ${y2}A${RI} ${RI} 0 0 0 ${x3} ${y3}Z`; };
  const [mx0, my0] = polar(RO + 7, -(STEP / 2 - 3)), [mx1, my1] = polar(RO + 7, STEP / 2 - 3);
  const ring = svg(`<svg class="ss-wh-svg" viewBox="-12 -12 424 424" aria-hidden="true" focusable="false">${info.map((_, i) => `<path class="ss-wh-seg" data-i="${i}" d="${sector(i)}"/>`).join('')}
    <g class="ss-wh-marker"><path d="M${mx0} ${my0}A${RO + 7} ${RO + 7} 0 0 1 ${mx1} ${my1}" fill="none" stroke="#B98A2E" stroke-width="3.5" stroke-linecap="round"/></g>
    <circle cx="${C}" cy="${C}" r="${RI - 10}" fill="#F6EEDF" stroke="#EADFCB"/><circle cx="${C}" cy="${C}" r="${RI - 24}" fill="#FFFAF0" stroke="#EADFCB"/></svg>`);
  const segs = [...ring.querySelectorAll('.ss-wh-seg')], marker = ring.querySelector('.ss-wh-marker');
  const tabs = info.map((e, i) => { const [x, y] = polar((RO + RI) / 2, i * STEP);
    const b = h('button', { type: 'button', role: 'tab', class: 'ss-wh-tab', id: `ss-tab-${i}`, 'aria-controls': cards[i].id, style: `left:${r2((x + 12) / 424 * 100)}%;top:${r2((y + 12) / 424 * 100)}%` }, icon(evIcon(e.name)), h('span', { text: e.name })); return b; });
  const hubDay = h('b'), hubMon = h('span');
  const hub = h('div', { class: 'ss-wh-hub', 'aria-hidden': 'true' }, h('em', { text: monoTxt }), hubDay, hubMon);
  const wheel = h('div', { class: `ss-wh${N > 9 ? ' is-many' : ''}` }, ring, hub, h('div', { class: 'ss-wh-tabs', role: 'tablist', 'aria-label': 'Celebrations' }, tabs));
  list.before(h('div', { class: 'ss-wh-wrap' }, wheel));
  list.classList.add('ss-ev-detail');
  let cur = -1, turn = 0;
  const select = (k, focus) => { const n = ((k % N) + N) % N; if (cur >= 0) turn += (((n - cur + N + N / 2) % N) - N / 2) * STEP; else turn = n * STEP; cur = n;
    marker.style.transform = `rotate(${turn}deg)`;
    segs.forEach((s, j) => s.classList.toggle('on', j === n)); tabs.forEach((t, j) => { t.setAttribute('aria-selected', String(j === n)); t.tabIndex = j === n ? 0 : -1; });
    cards.forEach((cd, j) => { cd.hidden = j !== n; if (j === n) { cd.setAttribute('aria-labelledby', tabs[j].id); cd.classList.remove('ss-ev-in'); void cd.offsetWidth; cd.classList.add('ss-ev-in'); } });
    const at = info[n].at; hubDay.textContent = at ? fmtDate(at, { day: 'numeric' }) : ''; hubMon.textContent = at ? fmtDate(at, { month: 'short' }) : '';
    if (focus) tabs[n].focus({ preventScroll: true }); };
  tabs.forEach((t, k) => t.addEventListener('click', () => select(k))); segs.forEach((s, k) => s.addEventListener('click', () => select(k)));
  tabKeys(wheel, tabs, j => select(j));
  const nowI = info.findIndex(e => e.at && e.at > Date.now()); select(Math.max(0, nowI));
  el.classList.add('ss-has-wheel');
}

/* ── Our memories: photographs framed and hung on a gilt rail, one chapter at a time ── */
function memoriesSection(el, items, { image, doc, reveal }) {
  if (!el) return; const head = el.querySelector('.sec-head');
  const photos = items.map(g => ({ ...g, res: image(g.photo) })).filter(g => g.res); if (!photos.length) return;
  const chapters = []; photos.forEach(p => { const k = String(p.album || '').trim() || 'Our memories'; let c = chapters.find(x => x.k === k); if (!c) chapters.push(c = { k, ps: [] }); c.ps.push(p); });
  const ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
  const row = h('div', { class: 'ss-hc-row', tabindex: '0', 'aria-label': 'Photographs' });
  const tabs = chapters.length > 1 ? chapters.map((c, k) => h('button', { type: 'button', role: 'tab', class: 'ss-chip', onclick: () => show(k) }, h('span', { text: ROMAN[k] || k + 1 }), c.k)) : [];
  const tabRow = tabs.length ? h('div', { class: 'ss-chips', role: 'tablist', 'aria-label': 'Chapters' }, tabs) : null;
  const lb = lightbox(doc);
  const show = k => { const c = chapters[k]; tabs.forEach((t, j) => { t.setAttribute('aria-selected', String(j === k)); t.tabIndex = j === k ? 0 : -1; });
    row.replaceChildren(...c.ps.map((p, j) => h('figure', { class: 'ss-hc', style: `--i:${j}` },
      h('button', { type: 'button', class: 'ss-hc-link', 'aria-label': `View photograph${p.caption ? ': ' + p.caption : ''}`, onclick: () => lb.open(c.ps, j) },
        h('span', { class: 'ss-hc-hang' }, h('span', { class: 'ss-hc-wire', 'aria-hidden': 'true' }),
          h('span', { class: 'ss-hc-stage' }, h('span', { class: 'ss-frame-body' }, h('span', { class: 'ss-frame-inner' }, img(p.res, '(max-width: 760px) 46vw, 240px', null, p.caption || p.res.alt || '')), h('span', { class: 'ss-frame-glare' }))))),
      p.caption ? h('figcaption', { class: 'ss-hc-name', text: p.caption.replace(/\s*·\s*sample artwork$/i, '') }) : null,
      /sample artwork/i.test(p.caption || '') ? h('small', { class: 'ss-hc-n', text: 'Sample artwork' }) : h('small', { class: 'ss-hc-n', text: `${c.k}` }))));
    row.scrollLeft = 0; };
  if (tabRow) tabKeys(tabRow, tabs, show);
  el.replaceChildren(...[head, tabRow, row, h('p', { class: 'ss-hint', text: 'Swipe for more · tap a frame to see it whole' })].filter(Boolean));
  show(0); reveal(row);
}
function lightbox(doc) {
  let set = [], at = 0;
  const pic = h('div', { class: 'ss-lb-pic' }), cap = h('p', { class: 'ss-lb-cap' }), count = h('p', { class: 'ss-lb-n' });
  const x = h('button', { type: 'button', class: 'ss-lb-x', 'aria-label': 'Close' }, '×'), p = h('button', { type: 'button', class: 'ss-lb-p', 'aria-label': 'Previous photo' }), n = h('button', { type: 'button', class: 'ss-lb-nx', 'aria-label': 'Next photo' });
  p.append(icon('arrowL')); n.append(icon('arrow'));
  const dlg = h('dialog', { class: 'ss-lb', 'aria-label': 'Photo' }, pic, cap, count, p, n, x); doc.body.append(dlg);
  const draw = () => { const g = set[at]; pic.replaceChildren(h('img', { src: g.res.src, srcset: g.res.srcset || null, sizes: '100vw', alt: g.caption || g.res.alt || '', decoding: 'async' })); cap.textContent = g.caption || ''; count.textContent = `${pad2(at + 1)} / ${pad2(set.length)}`; p.hidden = n.hidden = set.length < 2; };
  const go = d => { at = (at + d + set.length) % set.length; draw(); };
  x.onclick = () => dlg.close(); p.onclick = () => go(-1); n.onclick = () => go(1);
  dlg.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(-1); if (e.key === 'ArrowRight') go(1); });
  let sx = null; dlg.addEventListener('pointerdown', e => { sx = e.clientX; }); dlg.addEventListener('pointerup', e => { if (sx != null && Math.abs(e.clientX - sx) > 50) go(e.clientX < sx ? 1 : -1); sx = null; });
  return { open(s, i) { set = s; at = i; draw(); dlg.showModal(); x.focus({ preventScroll: true }); } };
}

/* ── Good to know: the wedding journal — NYOTLY's spiral notebook; choose a note below and the page turns ── */
function journalSection(root, content, { sec, reveal }) {
  const info = content.info?.show !== false ? [...(content.info?.items || [])] : [], v = content.venue?.show === true ? content.venue : {}, st = content.stay?.show === true ? content.stay : {};
  const ev = content.events?.show !== false ? (content.events?.items || []) : [], ct = content.contacts?.show === true ? (content.contacts.items || []) : [], fq = content.faq?.show === true ? (content.faq.items || []) : [];
  const rs = content.rsvp?.show !== false ? content.rsvp : null;
  const P = t => t ? h('p', { text: t }) : null, KV = (k, t) => t ? h('p', {}, h('b', { text: k }), ' ', t) : null;
  const take = re => { const i = info.findIndex(x => re.test(`${x.icon} ${x.title}`)); return i < 0 ? null : info.splice(i, 1)[0]; };
  const q = encodeURIComponent([v.name, v.address].filter(Boolean).join(', '));
  const link = (href, t, cls = 'btn btn-gold') => href ? h('a', { class: cls, href, target: '_blank', rel: 'noopener noreferrer' }, t) : null;
  const notes = [], add = (t, short, body) => { body = body.filter(Boolean); if (body.length) notes.push({ t, short, body }); };
  const dress = take(/dress|attire|outfit/i), dressEv = ev.filter(e => e.name && e.dressCode);
  add('What to wear', 'Dress code', [P(dress?.text), dressEv.length ? h('ul', { class: 'ss-ul' }, dressEv.map(e => h('li', {}, h('b', { text: e.name }), ` ${e.dressCode}`))) : null]);
  add(v.name || 'The venue', 'Venue', [P(v.address), KV('Landmark', v.landmark), P(v.note),
    v.name || v.address ? h('div', { class: 'ss-acts' }, link(safeLink(v.mapsUrl) || `https://www.google.com/maps/search/?api=1&query=${q}`, 'Open in Google Maps'), link(`https://www.google.com/maps/dir/?api=1&destination=${q}`, 'Directions', 'btn btn-line')) : null]);
  add('Getting there', 'Directions', [KV('Transport', v.transport), KV('Public transport', v.publicTransport), KV('Entrance', v.entrance), KV('Accessibility', v.accessibility)]);
  add('Parking', 'Parking', [P(v.parking), v.valet && !/valet/i.test(v.parking || '') ? P('Valet parking is available.') : null]);
  const hotels = (st.hotels || []).filter(x => x.name);
  add('Your stay', 'Stay', [P(st.intro), ...hotels.map(x => h('div', { class: 'ss-hotel' }, h('p', { class: 'ss-np-big', text: x.name }), P(x.address), KV('Rooms', x.rooms), KV('Check-in', x.checkIn), KV('Check-out', x.checkOut), P(x.note), safeLink(x.bookingUrl) ? link(x.bookingUrl, 'Book', 'btn btn-line') : null)),
    KV('Pickup', st.pickup), ...(st.shuttles || []).filter(x => x.route).map(x => KV(x.route, x.times))]);
  add('The schedule', 'Schedule', [ev.length ? h('ul', { class: 'ss-ul' }, ev.filter(e => e.name).map(e => { const d = e.date ? new Date(`${e.date}T${e.start || '12:00'}:00+05:30`) : null; return h('li', {}, h('b', { text: e.name }), d ? ` ${fmtDate(d, { weekday: 'short', day: 'numeric', month: 'short' })}${e.start ? ', ' + timeOf(d) : ''}` : ''); })) : null,
    sec('events') ? h('div', { class: 'ss-acts' }, h('a', { class: 'btn btn-line', href: '#ss-events' }, 'See the wheel')) : null]);
  if (rs) add('Kindly reply', 'RSVP', [P(rs.note), rs.deadline ? KV('Reply by', longDate(new Date(`${rs.deadline}T12:00:00+05:30`))) : null, sec('rsvp') ? h('div', { class: 'ss-acts' }, h('a', { class: 'btn btn-gold', href: '#ss-rsvp' }, 'Reply now')) : null]);
  [[/food|dining|menu|meal/i, 'Food'], [/weather|climate/i, 'Weather'], [/gift/i, 'Gifts'], [/request|special/i, 'Requests']].forEach(([re, s]) => { const x = take(re); if (x) add(x.title || s, s, [P(x.text)]); });
  info.forEach(x => add(x.title || 'Good to know', (x.title || 'Note').split(/\s+/).slice(0, 2).join(' '), [P(x.text)]));
  add('Family contacts', 'Contacts', ct.filter(x => x.name).map(x => { const ph = String(x.phone || '').replace(/[^\d+]/g, ''), wa = String(x.whatsapp || x.phone || '').replace(/\D/g, ''); return h('div', { class: 'ss-contact' }, h('p', { class: 'ss-np-big', text: x.name }), P(x.role), h('div', { class: 'ss-acts' }, ph.length >= 10 ? h('a', { class: 'btn btn-line', href: `tel:${ph}` }, 'Call') : null, wa.length >= 10 ? link(`https://wa.me/${wa.length === 10 ? '91' + wa : wa}`, 'WhatsApp', 'btn btn-line') : null)); }));
  add('Questions', 'Questions', fq.map(x => h('div', { class: 'ss-faq' }, h('p', { class: 'ss-faq-q', text: x.q || x.question || '' }), P(x.a || x.answer))));
  if (!notes.length) return;
  const no = h('p', { class: 'ss-np-no' }), qt = h('h3', { class: 'ss-np-q' }), body = h('div', { class: 'ss-np-a' });
  const pageEl = h('article', { class: 'ss-np-page', id: 'ss-np-page', role: 'tabpanel', 'aria-live': 'polite' }, no, qt, body);
  const chips = notes.map((n, i) => h('button', { type: 'button', role: 'tab', class: 'ss-chip', id: `ss-np-${i}`, 'aria-controls': 'ss-np-page', onclick: () => show(i) }, h('span', { text: pad2(i + 1) }), n.short));
  const show = i => { const n = notes[i]; chips.forEach((c, j) => { c.setAttribute('aria-selected', String(j === i)); c.tabIndex = j === i ? 0 : -1; });
    no.textContent = `Note ${pad2(i + 1)} of ${pad2(notes.length)}`; qt.textContent = n.t; body.replaceChildren(...n.body); pageEl.setAttribute('aria-labelledby', chips[i].id);
    pageEl.classList.remove('is-turn'); void pageEl.offsetWidth; pageEl.classList.add('is-turn'); };
  const chipRow = h('div', { class: 'ss-chips ss-np-chips', role: 'tablist', 'aria-label': 'Notes' }, chips); tabKeys(chipRow, chips, show);
  const old = ['info', 'venue', 'stay', 'contacts', 'faq'].map(sec).filter(Boolean);
  const journal = h('section', { class: 'sec sec-journal', 'data-section': 'info' },
    h('header', { class: 'sec-head' }, h('p', { class: 'eyebrow', text: 'Good to know' }), h('h2', { class: 'sec-title', text: content.info?.title || 'The wedding journal' })),
    content.info?.intro ? h('p', { class: 'ss-np-intro', text: content.info.intro }) : null,
    h('div', { class: 'ss-np-pad' }, h('span', { class: 'ss-np-rings', 'aria-hidden': 'true' }), pageEl), chipRow);
  const anchor = old[0] || sec('rsvp') || sec('closing'); if (!anchor) return; anchor.before(journal); old.forEach(o => o.remove()); reveal(journal, 'in');
  show(0);
  const e = sec('events'); if (e) e.id ||= 'ss-events'; const r = sec('rsvp'); if (r) r.id ||= 'ss-rsvp';
}
