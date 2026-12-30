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
  // the golden thread the design is named for: tied across the envelope, knotted under the seal, two tassels hanging
  const tie = h('div', { class: 'ss-tie', 'aria-hidden': 'true' }, h('i', { class: 'ss-tie-h ss-tie-a' }), h('i', { class: 'ss-tie-h ss-tie-b' }), h('i', { class: 'ss-tie-v ss-tie-a' }), h('i', { class: 'ss-tie-v ss-tie-b' }),
    h('span', { class: 'ss-tassel ss-tassel-l' }, h('b')), h('span', { class: 'ss-tassel ss-tassel-r' }, h('b')));
  const ripple = h('i', { class: 'ss-ripple', 'aria-hidden': 'true' }, h('b'), h('b'));
  const env = h('div', { class: 'ss-env' }, h('div', { class: 'ss-env-in' }, h('i', { class: 'ss-back' }), h('img', { class: 'ss-inside', src: art.inside, alt: '', decoding: 'async' }), card, h('img', { class: 'ss-pocket', src: art.pocket, alt: '', decoding: 'async' }), flap, tie, ripple, seal, h('i', { class: 'ss-env-shadow' })));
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
  const size = () => { W = s.stage.clientWidth; H = s.stage.clientHeight; const ew = env.offsetWidth, eh = env.offsetHeight; const full = !!(ew && eh && W < 820); s.stage.closest('.ow')?.classList.toggle('ss-full', full); if (full) env.style.setProperty('--cover', (Math.max(W / ew, H / eh) * 1.07).toFixed(3)); else env.style.removeProperty('--cover'); const d = Math.min(1.5, devicePixelRatio || 1); cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0); };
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
    s.after(420, () => s.set('is-untie'));
    s.after(1100, () => s.set('is-flap'));
    s.after(1560, () => s.set('is-flap-back'));
    s.after(1980, () => s.set('is-rise'));
    s.after(3230, () => s.set('is-zoom'));
    s.after(3980, () => s.leave(800));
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
// each celebration wears its own colour (deep enough for ivory words on it)
const EV_TONE = { rings: ['#A3304F', '#F8DCE3'], haldi: ['#B07A0A', '#FBEBC0'], mehendi: ['#4C7434', '#E2EDD3'], music: ['#6A2C78', '#EBDDF0'], dhol: ['#C0571A', '#FBE0CC'],
  garland: ['#9E1B2F', '#F6D9DC'], fire: ['#9E1B2F', '#F6D9DC'], doli: ['#B45F78', '#F8E1E8'], glasses: ['#23305A', '#DDE2F0'], feast: ['#7A4A1E', '#F2E2CF'], lotus: ['#650D25', '#F3E2E2'] };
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

  heroSection(sec('cover'), cover, { A, B, couplePhoto, monoTxt, doc, win, cleanups, still });
  inviteSection(sec('invite'), content.invite, cover, { A, B, reveal, still });

  coupleSection(sec('couple'), content.couple, { image, reveal });
  familySection(sec('family'), content.family, { image, sheet, host: content.cover?.hostSide });
  wheelSection(sec('events'), { monoTxt });
  countdownSection(sec('countdown'), cover, { A, B, reveal, still, cleanups });
  memoriesSection(sec('gallery'), gal, { image, doc, reveal, still, cleanups });
  guideSection(root, content, { sec, reveal, still, doc, win, cleanups, A, B });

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
function familySection(el, c, { image, sheet, host }) {
  if (!el || !c) return;
  const head = el.querySelector('.sec-head');
  const SIDE = { bride: c.brideTitle || 'The bride’s family', groom: c.groomTitle || 'The groom’s family', both: 'Together' };
  let people = (c.members || []).filter(m => m.name || m.photo).map(m => ({ ...m, side: SIDE[m.side] ? m.side : 'both' }));
  if (!people.length) people = [['bride', c.brideFamily], ['groom', c.groomFamily]].filter(x => x[1]).map(([side, name]) => ({ side, name, relation: SIDE[side] }));
  for (const k of ['groom', 'bride']) if (c[`${k}Photo`]) { people = people.filter(m => !(m.side === k && !m.photo && m.relation === SIDE[k])); people.unshift({ side: k, name: c[`${k}Family`] || SIDE[k], relation: SIDE[k], photo: c[`${k}Photo`] }); }   // the family's own photo comes first
  if (!people.length) return;
  const turn = host === 'groom' ? ['groom', 'bride', 'both'] : ['bride', 'groom', 'both']; people.sort((x, y) => turn.indexOf(x.side) - turn.indexOf(y.side));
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
  const CLOCK = '<path d="M12 7v5l3 2"/><circle cx="12" cy="12" r="8.5"/>', PIN = '<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>';
  const small = d => svg(`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`, 'ss-ic');
  cards.forEach((cd, k) => { const ic = evIcon(info[k].name), [tone, soft] = EV_TONE[ic] || EV_TONE.lotus, at = info[k].at;
    cd.style.setProperty('--ev', tone); cd.style.setProperty('--ev-soft', soft);
    cd.prepend(h('div', { class: 'ss-evh', 'aria-hidden': 'true' },
      h('span', { class: 'ss-evh-leaf' }, h('b', { text: at ? fmtDate(at, { day: 'numeric' }) : '' }), h('small', { text: at ? fmtDate(at, { month: 'short' }) : '' }), h('i', { text: at ? fmtDate(at, { weekday: 'short' }) : '' })),
      h('span', { class: 'ss-evh-k' }, h('small', { text: 'Celebration' }), h('b', { text: `${pad2(k + 1)} / ${pad2(N)}` })), h('span', { class: 'ss-evh-ic' }, icon(ic))));
    cd.append(h('span', { class: 'ss-evh-wm', 'aria-hidden': 'true' }, icon(ic)));
    cd.querySelector('.evs-time')?.prepend(small(CLOCK)); cd.querySelector('.evs-venue')?.prepend(small(PIN)); });
  list.classList.add('ss-ev-detail');
  let cur = -1, turn = 0;
  const select = (k, focus) => { const n = ((k % N) + N) % N; if (cur >= 0) turn += (((n - cur + N + N / 2) % N) - N / 2) * STEP; else turn = n * STEP; cur = n;
    marker.style.transform = `rotate(${turn}deg)`;
    wheel.style.setProperty('--evc', cards[n].style.getPropertyValue('--ev'));
    segs.forEach((s, j) => s.classList.toggle('on', j === n)); tabs.forEach((t, j) => { t.setAttribute('aria-selected', String(j === n)); t.tabIndex = j === n ? 0 : -1; });
    cards.forEach((cd, j) => { cd.hidden = j !== n; if (j === n) { cd.setAttribute('aria-labelledby', tabs[j].id); cd.classList.remove('ss-ev-in'); void cd.offsetWidth; cd.classList.add('ss-ev-in'); } });
    const at = info[n].at; hubDay.textContent = at ? fmtDate(at, { day: 'numeric' }) : ''; hubMon.textContent = at ? fmtDate(at, { month: 'short' }) : '';
    if (focus) tabs[n].focus({ preventScroll: true }); };
  tabs.forEach((t, k) => t.addEventListener('click', () => select(k))); segs.forEach((s, k) => s.addEventListener('click', () => select(k)));
  tabKeys(wheel, tabs, j => select(j));
  const nowI = info.findIndex(e => e.at && e.at > Date.now()); select(Math.max(0, nowI));
  el.classList.add('ss-has-wheel');
}

/* ── Our memories: a gallery walk. The section holds still while the guest scrolls, and the gilt rail glides past
   sideways: a hanging plaque opens each chapter, then its framed photographs. The frames swing with the speed of the
   scroll and settle when it stops. Tap a frame to see it whole. (Without motion it is a plain swipe row.) ── */
function memoriesSection(el, items, { image, doc, reveal, still, cleanups }) {
  if (!el) return; const head = el.querySelector('.sec-head'), win = doc.defaultView || window;
  const photos = items.map(g => ({ ...g, res: image(g.photo) })).filter(g => g.res); if (!photos.length) return;
  const chapters = []; photos.forEach(p => { const k = String(p.album || '').trim() || 'Our memories'; let c = chapters.find(x => x.k === k); if (!c) chapters.push(c = { k, ps: [] }); c.ps.push(p); });
  const ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
  const lb = lightbox(doc), all = chapters.flatMap(c => c.ps);
  const frames = [], marks = [];
  const rail = h('i', { class: 'ss-gw-rail', 'aria-hidden': 'true' }), track = h('div', { class: 'ss-hc-row', tabindex: '0', 'aria-label': 'Photographs' }, rail);
  chapters.forEach((c, k) => {
    if (chapters.length > 1) { const pl = h('div', { class: 'ss-hc ss-hc-plaque', style: `--i:${frames.length}` },
      h('span', { class: 'ss-hc-hang' }, h('span', { class: 'ss-hc-wire', 'aria-hidden': 'true' }),
        h('span', { class: 'ss-plq' }, h('small', { text: `Chapter ${ROMAN[k] || k + 1}` }), h('b', { text: c.k }), h('i', { text: `${c.ps.length} ${c.ps.length > 1 ? 'photographs' : 'photograph'}` }))));
      track.append(pl); frames.push(pl); marks.push(pl); }
    c.ps.forEach(p => { const j = all.indexOf(p);
      const f = h('figure', { class: 'ss-hc', style: `--i:${frames.length}` },
        h('button', { type: 'button', class: 'ss-hc-link', 'aria-label': `View photograph${p.caption ? ': ' + p.caption : ''}`, onclick: () => lb.open(all, j) },
          h('span', { class: 'ss-hc-hang' }, h('span', { class: 'ss-hc-wire', 'aria-hidden': 'true' }),
            h('span', { class: 'ss-hc-stage' }, h('span', { class: 'ss-frame-body' }, h('span', { class: 'ss-frame-inner' }, img(p.res, '(max-width: 760px) 60vw, 300px', null, p.caption || p.res.alt || '')), h('span', { class: 'ss-frame-glare' }))))),
        p.caption ? h('figcaption', { class: 'ss-hc-name', text: p.caption.replace(/\s*·\s*sample artwork$/i, '') }) : null,
        h('small', { class: 'ss-hc-n', text: /sample artwork/i.test(p.caption || '') ? 'Sample artwork' : c.k }));
      track.append(f); frames.push(f); }); });
  const chips = chapters.length > 1 ? chapters.map((c, k) => h('button', { type: 'button', class: 'ss-chip', 'aria-pressed': String(!k), onclick: () => jump(k) }, h('span', { text: ROMAN[k] || k + 1 }), c.k)) : [];
  const bar = h('span', { class: 'ss-gw-bar', 'aria-hidden': 'true' }, h('i'));
  const hint = h('p', { class: 'ss-hint', text: 'Keep scrolling · tap a frame to see it whole' });
  const stick = h('div', { class: 'ss-gw-stick' }, head, chips.length ? h('div', { class: 'ss-chips ss-gw-chips' }, chips) : null, track, bar, hint);
  const walk = !still && matchMedia('(prefers-reduced-motion: no-preference)').matches && frames.length > 1;
  el.replaceChildren(walk ? h('div', { class: 'ss-gw' }, stick) : stick);
  let jump = k => { const m = marks[k]; if (m) track.scrollTo({ left: m.offsetLeft - 18, behavior: 'smooth' }); chips.forEach((b, j) => b.setAttribute('aria-pressed', String(j === k))); };
  if (!walk) { hint.textContent = 'Swipe for more · tap a frame to see it whole'; reveal(track); return; }
  el.classList.add('ss-walking'); track.classList.add('is-in');
  const gw = el.firstChild; let dist = 0, chap = 0, cur = 0, goal = 0, raf = 0, live = false, centres = [];
  const size = () => { dist = Math.max(0, track.scrollWidth - track.clientWidth); rail.style.width = `${track.scrollWidth}px`;
    centres = frames.map(f => f.offsetLeft + f.offsetWidth / 2); gw.style.height = `${Math.round(stick.offsetHeight + dist * 1.25)}px`; paint(true); };
  const progress = () => { const r = gw.getBoundingClientRect(), span = Math.max(1, gw.offsetHeight - stick.offsetHeight); return Math.max(0, Math.min(1, -r.top / span)); };
  // the track glides after the finger (eased), frames turn toward the middle like portraits on a gallery wall
  const paint = force => { const prev = cur; cur += (goal - cur) * .14; if (Math.abs(goal - cur) < .3) cur = goal;
    const vw = track.clientWidth || 1, mid = cur + vw / 2, v = Math.max(-1, Math.min(1, (cur - prev) / 30));
    track.style.setProperty('--gx', `${(-cur).toFixed(1)}px`); track.style.setProperty('--swing', `${(v * -10).toFixed(2)}deg`);
    frames.forEach((f, i) => { const d = Math.max(-1.6, Math.min(1.6, (centres[i] - mid) / (vw * .62))), a = Math.min(1, Math.abs(d));
      f.style.setProperty('--ry', `${(d * -22).toFixed(2)}deg`); f.style.setProperty('--sc', (1 - a * .16).toFixed(3)); f.style.setProperty('--lit', (1 - a * .45).toFixed(3)); f.style.setProperty('--ty', `${(a * a * 14).toFixed(1)}px`); });
    bar.firstChild.style.transform = `scaleX(${(dist ? cur / dist : 0).toFixed(4)})`;
    let k = 0; marks.forEach((m, j) => { if (m.offsetLeft - 40 <= cur + vw * .3) k = j; });
    if (k !== chap) { chap = k; chips.forEach((b, j) => b.setAttribute('aria-pressed', String(j === k))); }
    raf = (cur !== goal || force === 'go') && live ? requestAnimationFrame(paint) : 0; };
  const kick = () => { goal = progress() * dist; if (!raf && live) raf = requestAnimationFrame(paint); };
  size(); if ('ResizeObserver' in win) { const ro = new ResizeObserver(size); ro.observe(stick); cleanups.push(() => ro.disconnect()); }
  if ('IntersectionObserver' in win) { const io = new IntersectionObserver(([x]) => { live = x.isIntersecting; if (live) kick(); }, { rootMargin: '200px 0px' }); io.observe(gw); cleanups.push(() => io.disconnect()); } else live = true;
  jump = k => { const m = marks[k]; if (!m) return; const span = gw.offsetHeight - stick.offsetHeight, x = Math.min(dist, Math.max(0, m.offsetLeft + m.offsetWidth / 2 - track.clientWidth / 2));
    win.scrollTo({ top: gw.getBoundingClientRect().top + win.scrollY + (dist ? x / dist : 0) * span + 2, behavior: 'smooth' }); };
  win.addEventListener('scroll', kick, { passive: true }); cleanups.push(() => { win.removeEventListener('scroll', kick); cancelAnimationFrame(raf); });
  onScroll(el, kick, cleanups);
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

/* ── The main invitation: a jharokha arch of ivory paper in a maroon velvet night. A gold thread draws the arch,
   the couple's medallion hangs from its peak on that thread and sways, the names are written in and a gilt light
   passes over them. The arch leans with the guest's finger (or the phone's tilt). ── */
function heroSection(cv, cover, { A, B, couplePhoto, monoTxt, doc, win, cleanups, still }) {
  if (!cv) return;
  const at = cover.date ? new Date(`${cover.date}T${cover.time || '12:00'}:00+05:30`) : null;
  const pin = svg('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>', 'ss-ic');
  const NS = 'http://www.w3.org/2000/svg', mk = (t, a) => { const e = doc.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); return e; };
  const shape = mk('svg', { class: 'ss-h-shape', 'aria-hidden': 'true', focusable: 'false' });
  const fill = mk('path', { class: 'ss-h-fill' }), outer = mk('path', { class: 'ss-h-line', pathLength: '1' }), inner = mk('path', { class: 'ss-h-line ss-h-line2', pathLength: '1' });
  const defs = mk('defs', {}); const lg = mk('linearGradient', { id: 'ssHPaper', x1: '0', y1: '0', x2: '0', y2: '1' });
  [['0', '#FFFDF6'], ['.55', '#FBF3E2'], ['1', '#F2E3C4']].forEach(([o, c]) => lg.append(mk('stop', { offset: o, 'stop-color': c })));
  defs.append(lg); shape.append(defs, fill, outer, inner);
  const medal = h('button', { type: 'button', class: 'ss-h-medal', 'aria-label': 'Swing the medallion' },
    h('span', { class: 'ss-h-cord', 'aria-hidden': 'true' }),
    h('span', { class: 'ss-h-disc' }, couplePhoto ? img(couplePhoto, '120px', null, `${A} and ${B}`) : h('span', { class: 'ss-h-mono', 'aria-hidden': 'true', text: monoTxt })));
  medal.addEventListener('click', () => { medal.classList.remove('is-swing'); void medal.offsetWidth; medal.classList.add('is-swing'); });
  const nm = (n, k) => h('span', { class: `ss-h-n ss-h-n${k}`, text: n });
  const cells = at ? [h('span', { class: 'ss-h-dc' }, h('small', { text: fmtDate(at, { weekday: 'long' }) })),
    h('span', { class: 'ss-h-dc ss-h-dmid' }, h('b', { text: fmtDate(at, { day: 'numeric' }) }), h('small', { text: fmtDate(at, { month: 'long', year: 'numeric' }) })),
    cover.time ? h('span', { class: 'ss-h-dc' }, h('small', { text: timeOf(at) })) : null].filter(Boolean) : [];
  const body = h('div', { class: 'ss-h-in' },
    cover.heading ? h('p', { class: 'ss-h-k ss-h-step', style: '--s:0', text: cover.heading }) : null,
    h('h1', { class: 'ss-h-names' }, nm(A, 'a'), B ? h('span', { class: 'ss-h-tie', 'aria-hidden': 'true' }, h('i'), h('em', { text: '&' }), h('i')) : null, B ? h('span', { class: 'ss-vh', text: ' and ' }) : null, B ? nm(B, 'b') : null),
    cover.message ? h('p', { class: 'ss-h-msg ss-h-step', style: '--s:3', text: cover.message }) : null,
    cells.length ? h('p', { class: `ss-h-date ss-h-step${cells.length < 3 ? ' is-two' : ''}`, style: '--s:4' }, cells) : null,
    cover.city ? h('p', { class: 'ss-h-city ss-h-step', style: '--s:5' }, pin, h('span', { text: cover.city })) : null,
    cover.familyLine ? h('p', { class: 'ss-h-fam ss-h-step', style: '--s:6', text: cover.familyLine }) : null,
    cover.hashtag ? h('p', { class: 'ss-h-tag ss-h-step', style: '--s:6', text: cover.hashtag }) : null);
  // a slow gold mandala turns behind the medallion; latkans hang from the arch's shoulders; stars twinkle on the paper
  const mandala = svg(`<svg class="ss-h-mandala" viewBox="0 0 200 200" aria-hidden="true" focusable="false"><g fill="none" stroke="#B08A3E" stroke-width=".7"><circle cx="100" cy="100" r="96"/><circle cx="100" cy="100" r="88" stroke-dasharray="2 4"/><circle cx="100" cy="100" r="62"/>${Array.from({ length: 24 }, (_, i) => `<path d="M100 38C94 24 94 14 100 4C106 14 106 24 100 38Z" transform="rotate(${i * 15} 100 100)"/>`).join('')}${Array.from({ length: 12 }, (_, i) => `<circle cx="100" cy="20" r="2.4" transform="rotate(${i * 30 + 7.5} 100 100)"/>`).join('')}</g></svg>`);
  const latkan = side => h('span', { class: `ss-h-lat ss-h-lat-${side}`, 'aria-hidden': 'true' }, h('i'), h('b'));
  const stars = h('span', { class: 'ss-h-stars', 'aria-hidden': 'true' }, [[12, 40], [86, 36], [8, 72], [91, 66], [16, 92], [84, 90]].map(([x, y], i) => h('i', { style: `left:${x}%;top:${y}%;--d:${i * .9}s` })));
  const arch = h('div', { class: 'ss-h-arch' }, shape, mandala, stars, latkan('l'), latkan('r'), medal, body);
  const tilt = h('div', { class: 'ss-h-tilt' }, arch);
  const dust = h('div', { class: 'ss-sparks', 'aria-hidden': 'true' }, Array.from({ length: 16 }, (_, i) => h('i', { style: `--x:${(i * 37) % 100}%;--d:${(i * 0.7) % 6}s;--s:${.6 + (i % 4) * .25}` })));
  const petals = h('div', { class: 'ss-h-petals', 'aria-hidden': 'true' }, Array.from({ length: 10 }, (_, i) => h('i', { style: `--x:${(i * 53 + 7) % 100}%;--d:${-(i * 1.37) % 11}s;--t:${9 + (i % 5) * 1.6}s;--w:${(i % 2 ? 1 : -1) * (20 + (i % 4) * 12)}px` })));
  cv.replaceChildren(h('div', { class: 'ss-h-velvet', 'aria-hidden': 'true' }, h('i')), h('div', { class: 'ss-h-rays', 'aria-hidden': 'true' }), dust,
    h('p', { class: 'ss-h-shubh', lang: 'hi', text: 'शुभ विवाह' }), tilt,
    h('a', { class: 'ss-h-cue', href: '#after-cover' }, h('span', { text: 'Begin the story' }), h('i', { 'aria-hidden': 'true' }, h('b'))), petals);
  cv.classList.add('ss-hero');
  // the arch is drawn for its real size, so the ogee top keeps its shape however tall the words make it
  const draw = () => { const w = arch.clientWidth, ht = arch.clientHeight; if (!w || !ht) return; const cap = Math.min(w * .42, ht * .4), r = v => Math.round(v * 10) / 10;
    const path = (i) => { const x0 = i, x1 = w - i, y1 = ht - i, top = i * 1.6, sh = cap + i * .3, mid = w / 2;
      return `M${r(x0)} ${r(y1)}L${r(x0)} ${r(sh)}C${r(x0)} ${r(sh - cap * .46)} ${r(mid - w * .17)} ${r(top + cap * .3)} ${r(mid)} ${r(top)}C${r(mid + w * .17)} ${r(top + cap * .3)} ${r(x1)} ${r(sh - cap * .46)} ${r(x1)} ${r(sh)}L${r(x1)} ${r(y1)}Z`; };
    shape.setAttribute('viewBox', `0 0 ${w} ${ht}`); fill.setAttribute('d', path(1)); outer.setAttribute('d', path(1.5)); inner.setAttribute('d', path(9));
    arch.style.setProperty('--cap', `${r(cap)}px`); };
  draw();
  if ('ResizeObserver' in win) { const ro = new ResizeObserver(draw); ro.observe(arch); cleanups.push(() => ro.disconnect()); }
  // begin when the guest is actually looking: after the envelope has gone (or at once when there is none)
  let begun = false; const begin = () => { if (begun) return; begun = true; cv.classList.add('is-on'); };
  if (still) begin(); else {
    doc.addEventListener('nyotly:leaving', begin, { once: true }); doc.addEventListener('nyotly:opened', () => setTimeout(begin, 60), { once: true });
    if (!doc.querySelector('.ow')) win.requestAnimationFrame(() => setTimeout(begin, 120)); const t = setTimeout(begin, 12000); cleanups.push(() => clearTimeout(t));
    // lean with the finger, or with the phone
    let raf = 0; const lean = (x, y) => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => { tilt.style.setProperty('--rx', `${(-y * 5).toFixed(2)}deg`); tilt.style.setProperty('--ry', `${(x * 7).toFixed(2)}deg`); tilt.style.setProperty('--px', (x * 2).toFixed(3)); }); };
    const pm = e => { const b = cv.getBoundingClientRect(); lean((e.clientX - b.left) / b.width - .5, (e.clientY - b.top) / b.height - .5); };
    const pl = () => lean(0, 0);
    const go = e => { if (e.gamma == null) return; lean(Math.max(-1, Math.min(1, e.gamma / 30)) / 2, Math.max(-1, Math.min(1, (e.beta - 45) / 30)) / 2); };
    cv.addEventListener('pointermove', pm); cv.addEventListener('pointerleave', pl); win.addEventListener('deviceorientation', go);
    cleanups.push(() => { cv.removeEventListener('pointermove', pm); cv.removeEventListener('pointerleave', pl); win.removeEventListener('deviceorientation', go); cancelAnimationFrame(raf); });
  }
}

/* ── The formal invitation: a patrika. A lotus halo of gold petals opens behind Shri Ganesh's blessing, the verse is
   unveiled line by line, a single gold thread runs once round the page, and the two names meet over a knot. ── */
function inviteSection(el, c, cover, { A, B, reveal }) {
  if (!el || !c) return;
  const petals = Array.from({ length: 16 }, (_, i) => `<path d="M60 60C55 46 55 30 60 14C65 30 65 46 60 60Z" transform="rotate(${i * 22.5} 60 60)" pathLength="1"/>`).join('');
  const halo = svg(`<svg class="ss-pk-halo" viewBox="0 0 120 120" aria-hidden="true" focusable="false"><g class="ss-pk-pet" fill="none" stroke="currentColor" stroke-width=".5">${petals}</g><circle cx="60" cy="60" r="20" fill="none" stroke="currentColor" stroke-width=".4" pathLength="1"/><circle cx="60" cy="60" r="50" fill="none" stroke="currentColor" stroke-width=".35" stroke-dasharray=".6 2.2"/></svg>`);
  const thread = h('span', { class: 'ss-pk-thread', 'aria-hidden': 'true' }, h('i'), h('i'), h('i'), h('i'));
  const corner = k => svg(`<svg class="ss-pk-c ss-pk-c${k}" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><path d="M2 38V14C2 7 7 2 14 2h24M8 38V18c0-6 4-10 10-10h20" fill="none" stroke="currentColor" stroke-width="1"/><circle cx="14" cy="14" r="2.4" fill="currentColor"/></svg>`);
  let step = 0; const st = () => `--s:${step++}`;
  const verse = lines(c.verse);
  const card = h('div', { class: 'ss-pk' }, thread, corner(1), corner(2), corner(3), corner(4),
    h('div', { class: 'ss-pk-top' }, halo, c.blessing ? h('p', { class: 'ss-pk-bless', lang: /[\u0900-\u097F]/.test(c.blessing) ? 'hi' : null, text: c.blessing }) : null),
    c.greeting ? h('p', { class: 'ss-pk-greet ss-pk-step', style: st(), text: c.greeting }) : null,
    verse.length ? h('div', { class: 'ss-pk-verse', lang: /[\u0900-\u097F]/.test(c.verse) ? 'hi' : null }, verse.map(t => h('p', { class: 'ss-pk-line', style: st() }, h('span', { text: t })))) : null,
    c.hosts ? h('p', { class: 'ss-pk-hosts ss-pk-step', style: st(), text: c.hosts }) : null,
    c.request ? h('p', { class: 'ss-pk-req ss-pk-step', style: st(), text: c.request }) : null,
    h('p', { class: 'ss-pk-names ss-pk-step', style: st() }, h('span', { class: 'ss-pk-n', text: A }),
      B ? h('span', { class: 'ss-pk-weds' }, h('i', { 'aria-hidden': 'true' }), h('b', { text: c.connector || '&' }), h('i', { 'aria-hidden': 'true' })) : null, B ? h('span', { class: 'ss-pk-n', text: B }) : null),
    c.message ? h('p', { class: 'ss-pk-msg ss-pk-step', style: st(), text: c.message }) : null);
  el.replaceChildren(card); reveal(el, 'is-in', '0px 0px -20% 0px');
}

/* ── The countdown: four temple bells hang from a marigold toran. Each bell carries its number on a silk tag;
   the seconds bell rings (swings) every second, and the others answer when their number changes. ── */
function countdownSection(el, cover, { A, B, reveal, still, cleanups }) {
  const grid = el?.querySelector('.cd-grid'); if (!grid) return;
  const at = cover.date ? new Date(`${cover.date}T${cover.time || '12:00'}:00+05:30`) : null;
  const head = el.querySelector('.sec-head');
  if (head) head.append(h('p', { class: 'ss-cd-date' }, h('span', { text: [A, B].filter(Boolean).join(' & ') })));
  const coin = at ? mohur(at, { still, ring: () => [...grid.children].forEach((cell, i) => setTimeout(() => { cell.classList.remove('is-ring'); void cell.offsetWidth; cell.classList.add('is-ring'); }, i * 120)) }) : null;
  if (coin) head ? head.after(coin) : grid.before(coin);
  const BELL = '<svg viewBox="0 0 60 64" aria-hidden="true" focusable="false"><defs><linearGradient id="ssBell" x1="0" x2="1"><stop offset="0" stop-color="#7E5F22"/><stop offset=".35" stop-color="#F3DFA6"/><stop offset=".6" stop-color="#C9A24E"/><stop offset="1" stop-color="#6E5220"/></linearGradient></defs><circle cx="30" cy="6" r="4.5" fill="none" stroke="#B08A3E" stroke-width="2"/><path d="M30 10c-11 0-17 9-17 21v13l-6 8h46l-6-8V31c0-12-6-21-17-21z" fill="url(#ssBell)"/><path d="M8 52h44" stroke="#6E5220" stroke-width="2"/><path d="M17 40h26" stroke="rgba(110,82,32,.5)" stroke-width="1"/><circle class="ss-bell-cl" cx="30" cy="57" r="4.5" fill="#B08A3E"/></svg>';
  [...grid.children].forEach((cell, i) => { cell.style.setProperty('--i', i);
    const b = cell.querySelector('b'), lab = cell.querySelector('span');
    const tag = h('span', { class: 'ss-cd-tag' }); if (b) tag.append(b); if (lab) tag.append(lab);
    cell.replaceChildren(h('span', { class: 'ss-cd-str', 'aria-hidden': 'true' }), svg(BELL, 'ss-cd-bell'), h('span', { class: 'ss-cd-cord', 'aria-hidden': 'true' }), tag);
    if (still || !b || !('MutationObserver' in window)) return;
    const mo = new MutationObserver(() => { cell.classList.remove('is-ring'); void cell.offsetWidth; cell.classList.add('is-ring'); });
    mo.observe(b, { childList: true, characterData: true, subtree: true }); cleanups.push(() => mo.disconnect()); });
  grid.before(h('div', { class: 'ss-toran', 'aria-hidden': 'true' }, Array.from({ length: 9 }, (_, i) => h('i', { style: `--i:${i}` }))));
  el.classList.add('ss-cd'); reveal(el);
}

/* ── The gold mohur: the wedding date lies under a coin of gold leaf. Rub it with a finger and the leaf flakes away;
   once most of it is gone the rest melts, marigold petals burst out and every bell rings. A button does the same
   for anyone who cannot rub, and screen readers read the date directly. ── */
function mohur(at, { still, ring }) {
  const face = h('div', { class: 'ss-mh-face' }, h('small', { text: fmtDate(at, { weekday: 'long' }) }), h('b', { text: fmtDate(at, { day: 'numeric' }) }), h('span', { text: fmtDate(at, { month: 'long', year: 'numeric' }) }));
  const cvs = h('canvas', { class: 'ss-mh-leaf', 'aria-hidden': 'true' }), flakes = h('div', { class: 'ss-mh-flakes', 'aria-hidden': 'true' });
  const burst = h('div', { class: 'ss-mh-burst', 'aria-hidden': 'true' }, Array.from({ length: 14 }, (_, i) => h('i', { style: `--a:${i * (360 / 14)}deg;--d:${(i % 3) * .06}s` })));
  const btn = h('button', { type: 'button', class: 'ss-mh-btn' }, 'Reveal the date');
  const coin = h('div', { class: 'ss-mh-coin' }, face, cvs, flakes, burst);
  const wrap = h('div', { class: 'ss-mh' }, h('p', { class: 'ss-mh-k', text: 'Rub the gold to reveal the day' }), coin, btn);
  let done = false;
  const reveal = () => { if (done) return; done = true; wrap.classList.add('is-open'); btn.hidden = true; wrap.querySelector('.ss-mh-k').textContent = 'Save the date'; ring?.(); };
  btn.addEventListener('click', reveal);
  if (still) { done = true; wrap.classList.add('is-open', 'is-still'); btn.hidden = true; wrap.querySelector('.ss-mh-k').textContent = 'Save the date'; return wrap; }
  // paint the leaf once the coin has a size
  const paint = () => { const s = coin.clientWidth; if (!s) return requestAnimationFrame(paint); const dpr = Math.min(2, window.devicePixelRatio || 1);
    cvs.width = cvs.height = Math.round(s * dpr); const g = cvs.getContext('2d'); g.scale(dpr, dpr); const r = s / 2;
    let gr = g.createRadialGradient(r * .7, r * .6, r * .1, r, r, r); gr.addColorStop(0, '#FFF1C4'); gr.addColorStop(.45, '#D9B45E'); gr.addColorStop(.8, '#A57B2C'); gr.addColorStop(1, '#6E5220');
    g.fillStyle = gr; g.beginPath(); g.arc(r, r, r, 0, 7); g.fill();
    g.strokeStyle = 'rgba(110,82,32,.55)'; [.9, .84, .5].forEach((k, j) => { g.lineWidth = j === 1 ? 1 : 1.5; g.beginPath(); g.arc(r, r, r * k, 0, 7); g.stroke(); });
    g.fillStyle = 'rgba(110,82,32,.45)'; for (let i = 0; i < 48; i++) { const a = i / 48 * Math.PI * 2; g.beginPath(); g.arc(r + Math.cos(a) * r * .87, r + Math.sin(a) * r * .87, 1.4, 0, 7); g.fill(); }
    for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; g.save(); g.translate(r, r); g.rotate(a); g.beginPath(); g.ellipse(0, -r * .67, r * .05, r * .13, 0, 0, 7); g.fillStyle = 'rgba(255,240,200,.35)'; g.fill(); g.strokeStyle = 'rgba(110,82,32,.45)'; g.lineWidth = 1; g.stroke(); g.restore(); }
    for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${Math.random() < .5 ? '255,245,210' : '110,82,32'},${Math.random() * .12})`; g.fillRect(Math.random() * s, Math.random() * s, 1.5, 1.5); }
    g.fillStyle = '#5E4518'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `400 ${Math.round(r * .3)}px "Tiro Devanagari Hindi", serif`; g.fillText('शुभ', r, r * .8);
    g.font = `700 ${Math.max(9, Math.round(r * .1))}px Manrope, sans-serif`; g.fillText('RUB  HERE', r, r * 1.12);
    g.globalCompositeOperation = 'destination-out'; };
  requestAnimationFrame(paint);
  const g = () => cvs.getContext('2d');
  let last = null, moves = 0;
  const rub = (x, y) => { const c = g(), s = coin.clientWidth, rad = s * .09; c.lineCap = 'round'; c.lineWidth = rad * 2;
    c.beginPath(); c.moveTo(last ? last[0] : x, last ? last[1] : y); c.lineTo(x, y); c.stroke(); last = [x, y];
    if (Math.random() < .55 && flakes.childElementCount < 40) { const f = h('i', { style: `left:${x}px;top:${y}px;--dx:${(Math.random() * 60 - 30).toFixed(0)}px;--r:${(Math.random() * 540).toFixed(0)}deg;--sz:${(4 + Math.random() * 6).toFixed(1)}px` }); flakes.append(f); setTimeout(() => f.remove(), 1400); }
    if (++moves % 8 === 0) { const d = c.getImageData(0, 0, cvs.width, cvs.height).data; let clear = 0, n = 0; for (let i = 3; i < d.length; i += 4 * 37) { n++; if (d[i] < 40) clear++; } if (clear / n > .5) reveal(); } };
  const pos = e => { const b = cvs.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; };
  cvs.addEventListener('pointerdown', e => { if (done) return; cvs.setPointerCapture?.(e.pointerId); last = null; rub(...pos(e)); wrap.classList.add('is-rubbing'); });
  cvs.addEventListener('pointermove', e => { if (done || !wrap.classList.contains('is-rubbing')) return; rub(...pos(e)); });
  const up = () => { last = null; wrap.classList.remove('is-rubbing'); }; cvs.addEventListener('pointerup', up); cvs.addEventListener('pointercancel', up);
  return wrap;
}

/* ── The guest guide, in plain sight: what to wear (a fabric swatch for each day), finding the venue (an illustrated
   map with the live map one tap away, then parking and travel as tickets), the stay (brass key tags), little notes that
   turn over, contacts, questions, and wishes for the couple sent up on a lantern. ── */
const GI = { car: '<path d="M3 16l2-6.5h14l2 6.5v3h-3v-2H6v2H3z"/><circle cx="7.5" cy="14.5" r="1.2"/><circle cx="16.5" cy="14.5" r="1.2"/>',
  bus: '<rect x="4.5" y="3" width="15" height="14.5" rx="3"/><path d="M4.5 11h15M8 21v-3.5M16 21v-3.5"/><circle cx="8" cy="14.3" r=".9"/><circle cx="16" cy="14.3" r=".9"/>',
  plane: '<path d="M2.5 13.5l19-8-5.5 15-4-6.2z"/><path d="M12 14.3l9.5-8.8"/>', door: '<path d="M5.5 21V4h11v17M3 21h18M13.5 12.5h.01"/>',
  access: '<circle cx="12" cy="4.6" r="1.8"/><path d="M6.5 8.6h11M12 8.6v5.6l4 6.3M12 14.2l-4 6.3"/>', food: '<path d="M5.5 3v7.5a2.8 2.8 0 0 0 5.6 0V3M8.3 3v18M17.5 3c-2.2 2-2.2 7.5 0 9.5V21"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M5 5l1.4 1.4M17.6 17.6L19 19M2.5 12h2M19.5 12h2M5 19l1.4-1.4M17.6 6.4L19 5"/>',
  gift: '<rect x="3.5" y="8" width="17" height="4"/><path d="M5.5 12v9h13v-9M12 8v13M12 8C10.5 4 6.5 4 7 6.5S12 8 12 8s4.5.5 5-1.5S13.5 4 12 8"/>',
  info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.6h.01"/>', phone: '<path d="M5 3h4l2 5-2.6 1.7a11 11 0 0 0 5.9 5.9L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
  chat: '<path d="M4 19l1.3-3.6A8 8 0 1 1 8.6 19.2z"/>', pin: '<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>' };
const gi = k => svg(`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${GI[k] || GI.info}</svg>`, 'ss-gi');

function guideSection(root, content, { sec, reveal, still, doc, win, cleanups, A, B }) {
  const info = content.info?.show !== false ? [...(content.info?.items || [])] : [];
  const v = content.venue?.show === true ? content.venue : {}, st = content.stay?.show === true ? content.stay : {};
  const ev = content.events?.show !== false ? (content.events?.items || []) : [];
  const ct = content.contacts?.show === true ? (content.contacts.items || []).filter(x => x.name) : [];
  const fq = content.faq?.show === true ? (content.faq.items || []).filter(x => x.q || x.question) : [];
  const take = re => { const i = info.findIndex(x => re.test(`${x.icon} ${x.title}`)); return i < 0 ? null : info.splice(i, 1)[0]; };
  const link = (href, t, cls = 'btn btn-gold') => href ? h('a', { class: cls, href, target: '_blank', rel: 'noopener noreferrer' }, t) : null;
  const S = (key, ds, eyebrow, title, ...kids) => h('section', { class: `sec sec-${key} ss-g`, 'data-section': ds, id: `ss-${key}` },
    h('header', { class: 'sec-head' }, h('p', { class: 'eyebrow', text: eyebrow }), h('h2', { class: 'sec-title', text: title })), ...kids);
  const out = [];

  // 1 · what to wear — one hanging fabric swatch for each day, in that day's colour
  const dress = take(/dress|attire|outfit/i), dEv = ev.filter(e => e.name && e.dressCode);
  if (dress?.text || dEv.length) out.push(S('wear', 'wear', 'What to wear', 'The colours of each day',
    dress?.text ? h('p', { class: 'ss-g-intro', text: dress.text.replace(/\s*Turn the wheel to see them\.?/i, '') }) : null,
    dEv.length ? h('div', { class: 'ss-sw-wrap' }, h('ul', { class: 'ss-sw' }, dEv.map((e, i) => { const [c, s] = EV_TONE[evIcon(e.name)] || EV_TONE.lotus;
      return h('li', { class: 'ss-swatch', style: `--ev:${c};--ev-soft:${s};--i:${i}` }, h('span', { class: 'ss-sw-peg', 'aria-hidden': 'true' }),
        h('span', { class: 'ss-sw-cloth', 'aria-hidden': 'true' }, icon(evIcon(e.name), 'ss-sw-ic')), h('b', { class: 'ss-sw-ev', text: e.name }), h('span', { class: 'ss-sw-dc', text: e.dressCode })); }))) : null));

  // 2 · the venue — an illustrated map whose route draws itself to the pin; the real map loads only when asked
  const q = encodeURIComponent([v.name, v.address].filter(Boolean).join(', '));
  const tiles = [['car', 'Parking', [v.parking, v.valet && !/valet/i.test(v.parking || '') ? 'Valet parking is available.' : ''].filter(Boolean).join(' ')],
    ['bus', 'Getting there', v.transport], ['bus', 'Public transport', v.publicTransport], ['plane', 'Pickups', st.pickup],
    ...(st.shuttles || []).filter(x => x.route).map(x => ['bus', x.route, x.times]), ['door', 'Entrance', v.entrance], ['access', 'Accessibility', v.accessibility]].filter(t => t[2]);
  if (v.name || v.address || tiles.length) {
    let card = null;
    if (v.name || v.address) {
      const art = svg(`<svg class="ss-map-art" viewBox="0 0 320 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
        <rect width="320" height="190" fill="#F4EAD6"/><path d="M-10 150C40 120 70 168 120 146S190 96 230 120 300 170 340 140V200H-10z" fill="#CFE0DC"/><path d="M-10 150C40 120 70 168 120 146S190 96 230 120 300 170 340 140" fill="none" stroke="#9DBFB8" stroke-width="1.2"/>
        <g fill="none" stroke="#E5D3AE" stroke-width="7" stroke-linecap="round"><path d="M-5 60H330M90-5V140M210-5V110M-5 20C80 30 150 10 330 36"/></g>
        <g fill="none" stroke="#FFFBF1" stroke-width="2" stroke-linecap="round"><path d="M-5 60H330M90-5V140M210-5V110M-5 20C80 30 150 10 330 36"/></g>
        <g fill="#E0CFA8"><rect x="22" y="72" width="22" height="16" rx="2"/><rect x="120" y="76" width="30" height="18" rx="2"/><rect x="240" y="70" width="26" height="22" rx="2"/><rect x="140" y="28" width="18" height="12" rx="2"/><rect x="250" y="8" width="24" height="14" rx="2"/></g>
        <path class="ss-map-route" d="M30 38C60 40 80 58 90 60S150 62 170 60 205 66 210 84 214 104 226 110" pathLength="1" fill="none" stroke="#650D25" stroke-width="2.6" stroke-linecap="round" />
        <circle cx="30" cy="38" r="4.5" fill="#FFFBF1" stroke="#650D25" stroke-width="2"/></svg>`);
      const pin = h('span', { class: 'ss-map-pin', 'aria-hidden': 'true' }, gi('pin'), h('i'));
      const box = h('div', { class: 'ss-map' }, art, pin, h('span', { class: 'ss-map-note', text: 'Illustration' }));
      const live = h('button', { type: 'button', class: 'ss-map-live' }, gi('pin'), 'Show the live map');
      live.addEventListener('click', () => { box.replaceChildren(h('iframe', { src: `https://maps.google.com/maps?q=${q}&z=15&output=embed`, title: `Map of ${v.name || v.address}`, loading: 'lazy', referrerpolicy: 'no-referrer-when-downgrade', allowfullscreen: '' })); live.remove(); });
      card = h('article', { class: 'ss-map-card' }, box, live, h('div', { class: 'ss-map-body' },
        v.name ? h('h3', { class: 'ss-map-name', text: v.name }) : null, v.address ? h('p', { class: 'ss-map-addr', text: v.address }) : null,
        v.landmark ? h('p', { class: 'ss-map-kv' }, h('b', { text: 'Landmark' }), ` ${v.landmark}`) : null, v.note ? h('p', { class: 'ss-map-note2', text: v.note }) : null,
        h('div', { class: 'ss-acts' }, link(safeLink(v.mapsUrl) || `https://www.google.com/maps/search/?api=1&query=${q}`, 'Open in Google Maps'), link(`https://www.google.com/maps/dir/?api=1&destination=${q}`, 'Directions', 'btn btn-line'))));
    }
    out.push(S('venue', 'venue', 'Finding us', v.title && !/^the venue$/i.test(v.title) ? v.title : 'The venue', card,
      tiles.length ? h('h3', { class: 'ss-g-sub', text: 'Parking & getting there' }) : null,
      tiles.length ? h('ul', { class: 'ss-tix' }, tiles.map(([k, t, x], i) => h('li', { class: 'ss-tic', style: `--i:${i}` }, h('span', { class: 'ss-tic-ic' }, gi(k)), h('span', { class: 'ss-tic-t' }, h('b', { text: t }), h('span', { text: x }))))) : null));
  }

  // 3 · the stay — brass key tags
  const hotels = (st.hotels || []).filter(x => x.name);
  if (hotels.length || st.intro) out.push(S('stay', 'stay', 'Your stay', st.title || 'Rooms for our guests', st.intro ? h('p', { class: 'ss-g-intro', text: st.intro }) : null,
    h('div', { class: 'ss-keys' }, hotels.map((x, i) => h('article', { class: 'ss-key', style: `--i:${i}` }, h('span', { class: 'ss-key-ring', 'aria-hidden': 'true' }),
      h('div', { class: 'ss-key-tag' }, h('span', { class: 'ss-key-no', 'aria-hidden': 'true', text: pad2(i + 1) }), h('h3', { text: x.name }), x.address ? h('p', { text: x.address }) : null,
        x.rooms ? h('p', { class: 'ss-key-kv' }, h('b', { text: 'Rooms' }), ` ${x.rooms}`) : null,
        x.checkIn || x.checkOut ? h('p', { class: 'ss-key-io' }, x.checkIn ? h('span', {}, h('small', { text: 'Check-in' }), h('b', { text: x.checkIn })) : null, x.checkOut ? h('span', {}, h('small', { text: 'Check-out' }), h('b', { text: x.checkOut })) : null) : null,
        x.note ? h('p', { class: 'ss-key-note', text: x.note }) : null, link(safeLink(x.bookingUrl), 'Book a room', 'btn btn-gold')))))));

  // 4 · good to know — little notes that turn over, then contacts and questions
  const kind = x => /food|dining|menu|meal/i.test(`${x.icon} ${x.title}`) ? 'food' : /weather|climate/i.test(`${x.icon} ${x.title}`) ? 'sun' : /gift/i.test(`${x.icon} ${x.title}`) ? 'gift' : 'info';
  const notes = info.filter(x => x.text);
  if (notes.length || ct.length || fq.length) out.push(S('know', 'info', 'Good to know', content.info?.title && !/journal/i.test(content.info.title) ? content.info.title : 'Little notes for you',
    notes.length ? h('ul', { class: 'ss-notes' }, notes.map((x, i) => { const b = h('button', { type: 'button', class: 'ss-note', style: `--i:${i}`, 'aria-expanded': 'false' },
      h('span', { class: 'ss-note-f' }, h('span', { class: 'ss-note-ic' }, gi(kind(x))), h('b', { text: x.title || 'A note' }), h('small', { text: 'Tap to read' })),
      h('span', { class: 'ss-note-b' }, h('b', { text: x.title || 'A note' }), h('span', { text: x.text })));
      b.addEventListener('click', () => b.setAttribute('aria-expanded', String(b.getAttribute('aria-expanded') !== 'true'))); return h('li', {}, b); })) : null,
    ct.length ? h('h3', { class: 'ss-g-sub', text: content.contacts?.title || 'For any help' }) : null,
    ct.length ? h('ul', { class: 'ss-cts' }, ct.map(x => { const ph = String(x.phone || '').replace(/[^\d+]/g, ''), wa = String(x.whatsapp || x.phone || '').replace(/\D/g, '');
      return h('li', { class: 'ss-ct' }, h('span', { class: 'ss-ct-av', 'aria-hidden': 'true', text: initials([x.name]) }), h('span', { class: 'ss-ct-t' }, h('b', { text: x.name }), x.role || x.relation ? h('small', { text: x.role || x.relation }) : null),
        ph ? h('a', { class: 'ss-ct-btn', href: `tel:${ph}`, 'aria-label': `Call ${x.name}` }, gi('phone')) : null, wa ? h('a', { class: 'ss-ct-btn', href: `https://wa.me/${wa}`, target: '_blank', rel: 'noopener noreferrer', 'aria-label': `WhatsApp ${x.name}` }, gi('chat')) : null); })) : null,
    fq.length ? h('h3', { class: 'ss-g-sub', text: content.faq?.title || 'Questions' }) : null,
    fq.length ? h('div', { class: 'ss-faqs' }, fq.map(x => h('details', { class: 'ss-fq' }, h('summary', { text: x.q || x.question }), h('p', { text: x.a || x.answer || '' })))) : null));

  // 5 · wishes for the couple — sent up on a paper lantern
  const lantern = h('div', { class: 'ss-lan', 'aria-hidden': 'true' }, h('span', { class: 'ss-lan-body' }, h('i'), h('em')));
  const wishSec = S('wish', 'wishes', 'Bless the couple', `Your wishes for ${[A, B].filter(Boolean).join(' & ') || 'the couple'}`,
    h('p', { class: 'ss-g-intro', text: 'Write a few words. They rise on a lantern and reach the couple.' }), h('div', { class: 'ss-wish-sky' }, lantern));
  const fly = () => { lantern.classList.remove('is-up'); void lantern.offsetWidth; lantern.classList.add('is-up'); };
  const live = /^\/i\//.test(win.location?.pathname || '');
  if (!live) {   // the design preview: the lantern flies, nothing is sent
    const nm = h('input', { id: 'ss-wish-name', maxlength: '80', autocomplete: 'name' }), tx = h('textarea', { id: 'ss-wish-msg', maxlength: '500', rows: '3' });
    const status = h('p', { class: 'rsvp-status', role: 'status', 'aria-live': 'polite' });
    const form = h('form', { class: 'rsvp-form wish-form ss-wish-form', novalidate: true },
      h('div', { class: 'field' }, h('label', { for: 'ss-wish-name', text: 'Your name' }), nm), h('div', { class: 'field' }, h('label', { for: 'ss-wish-msg', text: 'Your wishes' }), tx),
      h('button', { type: 'submit', class: 'btn btn-gold' }, 'Send it up'), status);
    form.addEventListener('submit', e => { e.preventDefault(); status.className = 'rsvp-status';
      if (!tx.value.trim()) { status.textContent = 'Please write your wishes.'; status.classList.add('err'); tx.focus(); return; }
      lantern.querySelector('em').textContent = tx.value.trim().slice(0, 60); fly(); status.textContent = 'Preview only — this wish was not sent. On a real invitation it reaches the couple.'; });
    wishSec.append(form);
  } else {   // a real invitation: use the guest-page wish form, which saves the wish for the couple to approve
    setTimeout(() => { const f = root.querySelector('.sec-memories .wish-form'); if (!f) { wishSec.remove(); return; }
      const host = f.closest('.sec-memories'); wishSec.append(f); f.querySelector('.btn')?.classList.replace('btn-burgundy', 'btn-gold');
      new MutationObserver((_, o) => { if (f.querySelector('.thanks-title')) { fly(); o.disconnect(); } }).observe(f, { childList: true });
      if (host && !host.querySelector('.mem-feed, .mem-up, .mem-thanks, .mem-ann')) host.remove(); }, 0);
  }
  out.push(wishSec);

  const old = ['info', 'venue', 'stay', 'contacts', 'faq'].map(sec).filter(Boolean);
  const anchor = sec('custom') || sec('rsvp') || sec('closing') || old[old.length - 1];
  if (!anchor) return; anchor.before(...out); old.forEach(o => o.remove());
  out.forEach(s => { reveal(s, 'in'); reveal(s, 'is-in', '0px 0px -12% 0px'); });
  if (still) out.forEach(s => s.classList.add('in', 'is-in'));
  const e = sec('events'); if (e) e.id ||= 'ss-events'; const r = sec('rsvp'); if (r) r.id ||= 'ss-rsvp';
}
