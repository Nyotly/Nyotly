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

/* ───────────────────────── page ───────────────────────── */
const ICON_BASE = '/library/ivory-floral-wedding/icons/ivory-icon-';
const LOTUS = '<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M32 50C22 44 20 32 32 16c12 16 10 28 0 34z"/><path d="M32 50c-9 0-17-6-20-16 8 0 15 4 20 16zM32 50c9 0 17-6 20-16-8 0-15 4-20 16z"/><path d="M32 50c-12 2-21-2-26-8 9-3 18 0 26 8zM32 50c12 2 21-2 26-8-9-3-18 0-26 8z"/><path d="M18 54h28"/></g></svg>';
const RING = '<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="32" cy="38" r="15"/><circle cx="32" cy="38" r="11" opacity=".5"/><path d="M26 22l6-9 6 9-6 4z" stroke-linejoin="round"/></g></svg>';
const iconFor = (name, map) => { const n = String(name || '').toLowerCase(); const k = Object.keys(map || {}).find(k => k.split('|').some(w => n.includes(w))); return k ? map[k] : null; };

export function page(root, { config, content, image, shareUrl, cleanups, still }) {
  root.classList.add('ss-on'); const sw = config.swarn || {}, doc = root.ownerDocument, win = doc.defaultView || window;
  const sec = k => root.querySelector(`.sec[data-section="${k}"]`);
  const cover = content.cover || {}, A = firstName(cover.partnerA), B = firstName(cover.partnerB);
  const reveal = (el, cls = 'is-in', margin = '0px 0px -18% 0px') => { if (still || !('IntersectionObserver' in win)) { el.classList.add(cls); return; } const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { el.classList.add(cls); io.disconnect(); } }), { rootMargin: margin }); io.observe(el); cleanups.push(() => io.disconnect()); };
  const sheet = makeSheet(root);
  const realPhoto = ref => typeof ref === 'string' && ref.startsWith('media:') ? image(ref) : null;   // painted sample scenes never stand in for the couple
  const gal = (content.gallery?.show !== false && content.gallery?.items) || [];
  const couplePhoto = realPhoto((gal.find(g => /forever|together/i.test(g.album || '')) || {}).photo) || realPhoto((gal[0] || {}).photo);
  const monoTxt = String(content.closing?.monogram || '').trim() || initials([A, B]).split('').join(' & ');

  // the golden thread down the side of the page, filling as the guest reads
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

  coupleSection(sec('couple'), content.couple, { image, sheet, reveal, still });
  familySection(sec('family'), content.family, { image, sheet, still, cleanups });
  wheelSection(sec('events'), { sw, still, cleanups });
  memoriesSection(sec('gallery'), gal, { image, still, doc });
  journalSection(root, content, { sec, sheet, reveal });

  /* closing */
  const cl = sec('closing');
  if (cl) {
    const contact = (content.contacts?.items || []).find(x => x.whatsapp || x.phone);
    const wa = contact ? String(contact.whatsapp || contact.phone).replace(/\D/g, '') : '';
    cl.prepend(h('figure', { class: 'ss-close-frame' }, h('img', { class: 'ss-close-oval', src: sw.oval, alt: '', loading: 'lazy', decoding: 'async' }), couplePhoto ? img(couplePhoto, '260px', 'ss-close-photo', `${A} and ${B}`) : mono(monoTxt, 'ss-close-mono')),
      h('div', { class: 'ss-fade-dust', 'aria-hidden': 'true' }, Array.from({ length: 12 }, (_, i) => h('i', { style: `--x:${(i * 41) % 100}%;--d:${(i * .5) % 4}s` }))));
    const acts = h('div', { class: 'ss-close-acts' },
      h('button', { type: 'button', class: 'btn btn-line', onclick: () => win.scrollTo({ top: 0, behavior: still ? 'auto' : 'smooth' }) }, 'Revisit the invitation'),
      wa.length >= 10 ? h('a', { class: 'btn btn-line', href: `https://wa.me/${wa.length === 10 ? '91' + wa : wa}`, target: '_blank', rel: 'noopener noreferrer' }, `Contact the family`) : null);
    const share = cl.querySelector('.share-row'); share ? share.before(acts) : cl.querySelector('.made-with')?.before(acts);
    reveal(cl);
  }
  root.querySelectorAll('.sec:not(.sec-cover) > .sec-head').forEach(hd => hd.prepend(h('img', { class: 'ss-orn', src: sw.divider, alt: '', loading: 'lazy', decoding: 'async', width: 380, height: 60 })));
  doc.addEventListener('nyotly:replied', e => { if (e.detail === 'yes' && root.isConnected && !still) { const r = h('div', { class: 'ss-rain', 'aria-hidden': 'true' }, Array.from({ length: 36 }, (_, i) => h('i', { style: `--x:${Math.random() * 100}%;--d:${Math.random() * 1.6}s;--r:${Math.random() * 360}deg` }))); root.append(r); setTimeout(() => r.remove(), 6000); } });
}

/* a ruled journal page that opens over everything: used by the couple's notes, the family cards and the journal */
function makeSheet(root) {
  const title = h('h3', { class: 'ss-sheet-t', id: 'ss-sheet-t' }), body = h('div', { class: 'ss-sheet-b' });
  const close = h('button', { type: 'button', class: 'ss-sheet-x', 'aria-label': 'Close' }, '×');
  const dlg = h('dialog', { class: 'ss-sheet', 'aria-labelledby': 'ss-sheet-t' }, h('div', { class: 'ss-sheet-page' }, close, title, body));
  close.addEventListener('click', () => dlg.close());
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  root.append(dlg);
  let back = null; dlg.addEventListener('close', () => { body.replaceChildren(); back?.focus?.({ preventScroll: true }); });
  return { open(t, kids, cls = '') { back = root.ownerDocument.activeElement; title.textContent = t; body.replaceChildren(...[].concat(kids).filter(Boolean)); dlg.className = `ss-sheet ${cls}`; dlg.showModal(); close.focus({ preventScroll: true }); } };
}

/* ── Meet the couple: two cards from opposite sides, four notes each, then the threads meet ── */
function coupleSection(el, c, { image, sheet, reveal, still }) {
  if (!el || !c) return;
  const head = el.querySelector('.sec-head');
  const P = k => {
    const name = firstName(c['name' + k]); if (!name) return null;
    const res = image(c['photo' + k]), facts = (...xs) => xs.filter(x => x[1]);
    const notes = [
      ['Roots', facts(['', c['roots' + k]])],
      ['Journey', facts(['', c['journey' + k]], ['Studied', c['edu' + k]], ['Works as', c['work' + k]])],
      ['World', facts(['', c['world' + k]], ['Loves', c['hobbies' + k]], ['Speaks', c['langs' + k]])],
      ['Little secrets', facts(['', c['secrets' + k]], ['In their words', c['message' + k]])]].filter(n => n[1].length);
    const chips = notes.map(([t, fs], i) => h('button', { type: 'button', class: 'ss-chip', style: `--i:${i}`, 'aria-haspopup': 'dialog',
      onclick: () => sheet.open(`${name}’s ${t.toLowerCase()}`, fs.map(([l, v]) => h('p', {}, l ? h('b', { text: l + ' ' }) : null, ...lines(v).flatMap((x, j) => j ? [h('br'), x] : [x])))) },
      h('span', { class: 'ss-chip-k', text: `${name}’s` }), h('span', { class: 'ss-chip-t', text: t })));
    return h('article', { class: `ss-soul ss-soul-${k.toLowerCase()}` },
      h('figure', { class: 'ss-soul-ph' }, res ? img(res, '(min-width: 700px) 260px, 56vw', null, name) : mono(initials([name]))),
      h('h3', { class: 'ss-soul-n', text: name }),
      c['nickname' + k] ? h('p', { class: 'ss-soul-nick', text: `Fondly called ${c['nickname' + k]}` }) : null,
      c['bio' + k] ? h('p', { class: 'ss-soul-bio', text: c['bio' + k] }) : null,
      chips.length ? h('div', { class: 'ss-chips' }, chips) : null);
  };
  const a = P('A'), b = P('B'); if (!a && !b) return;
  const knot = svg('<svg class="ss-knot" viewBox="0 0 120 60" aria-hidden="true"><path d="M0 30C30 30 38 8 60 30S90 30 120 30" fill="none" stroke="currentColor" stroke-width="1.6" pathLength="1"/><path d="M60 30m-7 0a7 7 0 1 0 14 0a7 7 0 1 0-14 0" fill="none" stroke="currentColor" stroke-width="1.6" pathLength="1"/></svg>');
  const union = h('div', { class: 'ss-union' }, knot, h('p', { class: 'ss-union-t' }, h('span', { text: 'Two souls.' }), h('span', { text: 'One beautiful story.' })), c.story ? h('div', { class: 'ss-union-s' }, lines(c.story).map(t => h('p', { text: t }))) : null);
  const little = (c.littleThings || []).filter(x => x.label && (x.a || x.b));
  const table = little.length ? h('div', { class: 'ss-little' }, h('h3', { class: 'ss-little-t', text: 'The little things that make us, us' }),
    h('div', { class: 'ss-little-g', role: 'table', 'aria-label': 'The little things that make us, us' },
      h('div', { class: 'ss-little-r ss-little-h', role: 'row' }, h('span', { role: 'columnheader', class: 'ss-vh', text: 'What' }), h('span', { role: 'columnheader', text: firstName(c.nameA) }), h('span', { role: 'columnheader', text: firstName(c.nameB) })),
      little.map((x, i) => h('div', { class: 'ss-little-r', role: 'row', style: `--i:${i}` }, h('span', { role: 'rowheader', class: 'ss-little-l', text: x.label }), h('span', { role: 'cell', text: x.a || '—' }), h('span', { role: 'cell', text: x.b || '—' }))))) : null;
  el.replaceChildren(...[head, h('div', { class: 'ss-duo' }, a, b), union, table].filter(Boolean));
  reveal(el.querySelector('.ss-duo'), 'is-in', '0px 0px -10% 0px'); reveal(union, 'is-met'); if (table) reveal(table);
  void still;
}

/* ── Meet our families: a 3D coverflow; the bride's side in blush, the groom's in sage, then the two become one ── */
function familySection(el, c, { image, sheet, still, cleanups }) {
  if (!el || !c) return;
  const head = el.querySelector('.sec-head');
  const SIDE = { bride: c.brideTitle || 'The bride’s family', groom: c.groomTitle || 'The groom’s family', both: 'Together' };
  let people = (c.members || []).filter(m => m.name || m.photo).map(m => ({ ...m, side: SIDE[m.side] ? m.side : 'both' }));
  if (!people.length) people = [['bride', c.brideFamily], ['groom', c.groomFamily]].filter(x => x[1]).map(([side, name]) => ({ side, name, relation: SIDE[side] }));
  if (!people.length) return;
  people.sort((x, y) => ['bride', 'groom', 'both'].indexOf(x.side) - ['bride', 'groom', 'both'].indexOf(y.side));
  const cards = people.map((m, i) => {
    const res = image(m.photo);
    return h('button', { type: 'button', class: `ss-fc ss-fc-${m.side}`, 'data-i': i, 'aria-label': `${m.relation ? m.relation + ': ' : ''}${clean(m.name)}` },
      h('span', { class: 'ss-fc-ph' }, res ? img(res, '(min-width: 700px) 260px, 58vw', null, '') : mono(initials(clean(m.name).split(/\s*&\s*|\s+/).filter(w => !/^(smt|shri|the|family|families)\.?$/i.test(w)).slice(0, 2)) || '❀')),
      h('span', { class: 'ss-fc-side', text: SIDE[m.side] }), m.relation ? h('span', { class: 'ss-fc-rel', text: m.relation }) : null, h('span', { class: 'ss-fc-n', text: m.name }));
  });
  const track = h('div', { class: 'ss-flow-track' }, cards);
  const live = h('p', { class: 'ss-vh', 'aria-live': 'polite' });
  const sides = [...new Set(people.map(p => p.side))];
  const tabs = h('div', { class: 'ss-flow-tabs' }, sides.map(sd => h('button', { type: 'button', class: `ss-ft ss-ft-${sd}`, onclick: () => go(people.findIndex(p => p.side === sd)) }, SIDE[sd])));
  const prev = h('button', { type: 'button', class: 'ss-arrow', 'aria-label': 'Previous family member', onclick: () => go(i - 1) }, '‹'), next = h('button', { type: 'button', class: 'ss-arrow', 'aria-label': 'Next family member', onclick: () => go(i + 1) }, '›');
  const flow = h('div', { class: 'ss-flow', role: 'group', 'aria-roledescription': 'carousel', 'aria-label': 'Family members', tabindex: '0' }, track);
  let i = 0;
  const go = n => {
    i = Math.max(0, Math.min(cards.length - 1, n));
    cards.forEach((cd, k) => { const d = k - i, ad = Math.abs(d); cd.style.setProperty('--d', d); cd.style.setProperty('--ad', ad); cd.classList.toggle('is-on', !d); cd.tabIndex = d ? -1 : 0; cd.setAttribute('aria-hidden', ad > 2 ? 'true' : 'false'); });
    el.dataset.side = people[i].side; tabs.querySelectorAll('.ss-ft').forEach((t, k) => t.setAttribute('aria-pressed', String(sides[k] === people[i].side)));
    prev.disabled = i === 0; next.disabled = i === cards.length - 1; live.textContent = `${i + 1} of ${cards.length}: ${cards[i].getAttribute('aria-label')}`;
  };
  cards.forEach((cd, k) => cd.addEventListener('click', () => {
    if (moved) return; if (k !== i) { go(k); return; }
    const m = people[k], res = image(m.photo);
    sheet.open(m.relation || SIDE[m.side], [res ? h('figure', { class: 'ss-sheet-ph' }, img(res, '90vw', null, clean(m.name))) : null, h('p', { class: 'ss-sheet-big', text: m.name }), h('p', { class: 'ss-sheet-side', text: SIDE[m.side] })], `ss-sheet-${m.side}`);
  }));
  flow.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { go(i + 1); e.preventDefault(); } if (e.key === 'ArrowLeft') { go(i - 1); e.preventDefault(); } });
  let x0 = null, moved = false;
  flow.addEventListener('pointerdown', e => { x0 = e.clientX; moved = false; });
  flow.addEventListener('pointermove', e => { if (x0 == null) return; const dx = e.clientX - x0; if (Math.abs(dx) > 42) { go(i + (dx < 0 ? 1 : -1)); x0 = e.clientX; moved = true; } });
  const up = () => { x0 = null; setTimeout(() => { moved = false; }, 0); }; flow.addEventListener('pointerup', up); flow.addEventListener('pointercancel', up); flow.addEventListener('pointerleave', () => { x0 = null; });
  const words = [c.blessing ? h('p', { class: 'ss-fam-bless', text: c.blessing }) : null, c.intro ? h('p', { class: 'ss-fam-intro', text: c.intro }) : null];
  el.replaceChildren(...[head, ...words, sides.length > 1 ? tabs : null, h('div', { class: 'ss-flow-wrap' }, prev, flow, next), live, c.message ? h('p', { class: 'ss-fam-msg', text: c.message }) : null, c.hosts ? h('p', { class: 'ss-fam-msg', text: c.hosts }) : null].filter(Boolean));
  go(0); void still; void cleanups;
}

/* ── The wheel of celebrations: turn it (or tap a celebration) and it comes to the golden finial at the top ── */
function wheelSection(el, { sw, still, cleanups }) {
  const cards = el ? [...el.querySelectorAll('.evs')] : []; if (cards.length < 2) return;
  const list = el.querySelector('.evs-list'), N = cards.length, step = 360 / N;
  const info = cards.map((cd, k) => { cd.id ||= `ss-ev-${k}`; cd.setAttribute('role', 'tabpanel'); const t = cd.querySelector('time')?.getAttribute('datetime'); return { name: cd.querySelector('.evs-name')?.textContent || '', at: t ? new Date(t) : null }; });
  const ring = svg(`<svg class="ss-ring" viewBox="-100 -100 200 200" aria-hidden="true"><defs><radialGradient id="ssRg" r=".5"><stop offset=".62" stop-color="#5C1220"/><stop offset="1" stop-color="#3a0b15"/></radialGradient></defs>
    <circle r="98" fill="url(#ssRg)"/><circle r="97" fill="none" stroke="#C9A24E" stroke-width=".8"/><circle r="93.5" fill="none" stroke="#C9A24E" stroke-width=".35" stroke-dasharray="1 2.2"/><circle r="52" fill="none" stroke="#C9A24E" stroke-width=".6"/><circle r="48.5" fill="none" stroke="#C9A24E" stroke-width=".3"/>
    ${info.map((_, k) => { const a = (k + .5) * step * Math.PI / 180; const x1 = Math.sin(a) * 52, y1 = -Math.cos(a) * 52, x2 = Math.sin(a) * 97, y2 = -Math.cos(a) * 97; return `<line x1="${x1.toFixed(2)}" y1="${y1.toFixed(2)}" x2="${x2.toFixed(2)}" y2="${y2.toFixed(2)}" stroke="#C9A24E" stroke-width=".4" opacity=".7"/><circle cx="${(Math.sin(a) * 95.2).toFixed(2)}" cy="${(-Math.cos(a) * 95.2).toFixed(2)}" r="1.5" fill="#E8CC86"/>`; }).join('')}</svg>`);
  const segs = info.map((e, k) => {
    const src = iconFor(e.name, sw.icons); const ic = src ? h('img', { src: `${ICON_BASE}${src}-v1.webp`, alt: '', width: 120, height: 120, loading: 'lazy', decoding: 'async' }) : svg(/ring|roka|engage|sagai|tilak|mangni/i.test(e.name) ? RING : LOTUS, 'ss-seg-svg');
    return h('button', { type: 'button', role: 'tab', class: 'ss-seg', id: `ss-tab-${k}`, 'aria-controls': cards[k].id, style: `--a:${k * step}deg` }, h('span', { class: 'ss-seg-in' }, ic, h('span', { class: 'ss-seg-n', text: e.name })));
  });
  const wheel = h('div', { class: 'ss-wheel', role: 'tablist', 'aria-label': 'Celebrations' }, ring, segs);
  const hubDay = h('b'), hubMon = h('span'), hubName = h('em');
  const hub = h('div', { class: 'ss-hub', 'aria-hidden': 'true' }, hubDay, hubMon, hubName);
  const finial = svg('<svg class="ss-finial" viewBox="0 0 40 46" aria-hidden="true"><path d="M20 46L9 26C4 17 9 6 20 2c11 4 16 15 11 24z" fill="#C9A24E"/><path d="M20 40l-7-14c-3-6 0-13 7-16 7 3 10 10 7 16z" fill="#5C1220"/><circle cx="20" cy="21" r="3.2" fill="#F3DFA6"/></svg>');
  const stage = h('div', { class: 'ss-wheel-stage' }, h('i', { class: 'ss-window', 'aria-hidden': 'true' }), wheel, hub, finial);
  const prev = h('button', { type: 'button', class: 'ss-arrow', 'aria-label': 'Previous celebration' }, '‹'), next = h('button', { type: 'button', class: 'ss-arrow', 'aria-label': 'Next celebration' }, '›');
  const hint = h('p', { class: 'ss-wheel-hint', text: 'Turn the wheel or tap a celebration' });
  list.before(h('div', { class: 'ss-wheel-wrap' }, stage, h('div', { class: 'ss-wheel-nav' }, prev, hint, next)));
  list.classList.add('ss-ev-detail');
  let cur = 0, rot = 0;
  const select = (k, focus) => {
    const n = ((k % N) + N) % N, diff = ((n - cur + N + N / 2) % N) - N / 2; rot -= (cur === n ? 0 : diff) * step; cur = n; wheel.style.setProperty('--rot', `${rot}deg`);
    segs.forEach((s, j) => { s.setAttribute('aria-selected', String(j === n)); s.tabIndex = j === n ? 0 : -1; });
    cards.forEach((cd, j) => { cd.hidden = j !== n; if (j === n) { cd.setAttribute('aria-labelledby', segs[j].id); cd.classList.remove('ss-ev-in'); void cd.offsetWidth; cd.classList.add('ss-ev-in'); } });
    const at = info[n].at; hubDay.textContent = at ? fmtDate(at, { day: 'numeric' }) : ''; hubMon.textContent = at ? fmtDate(at, { month: 'short' }) : ''; hubName.textContent = info[n].name;
    if (focus) segs[n].focus({ preventScroll: true });
  };
  segs.forEach((s, k) => s.addEventListener('click', () => { if (!dragged) select(k); }));
  prev.addEventListener('click', () => select(cur - 1)); next.addEventListener('click', () => select(cur + 1));
  wheel.addEventListener('keydown', e => { const m = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (m) { e.preventDefault(); select(cur + m, true); } if (e.key === 'Home') { e.preventDefault(); select(0, true); } if (e.key === 'End') { e.preventDefault(); select(N - 1, true); } });
  // drag around the centre to turn it; it settles on the nearest celebration
  let a0 = null, r0 = 0, dragged = false;
  const ang = e => { const r = wheel.getBoundingClientRect(); return Math.atan2(e.clientX - (r.left + r.width / 2), -(e.clientY - (r.top + r.height / 2))) * 180 / Math.PI; };
  wheel.addEventListener('pointerdown', e => { a0 = ang(e); r0 = rot; dragged = false; });
  wheel.addEventListener('pointermove', e => { if (a0 == null) return; let d = ang(e) - a0; if (d > 180) d -= 360; if (d < -180) d += 360; if (!dragged && Math.abs(d) < 6) return; if (!dragged) { dragged = true; wheel.setPointerCapture?.(e.pointerId); wheel.classList.add('is-drag'); } rot = r0 + d; wheel.style.setProperty('--rot', `${rot}deg`); });
  const end = () => { if (a0 == null) return; a0 = null; wheel.classList.remove('is-drag'); if (dragged) { const k = Math.round(-rot / step); rot = -k * step; cur = ((k % N) + N) % N; select(cur); setTimeout(() => { dragged = false; }, 0); } };
  wheel.addEventListener('pointerup', end); wheel.addEventListener('pointercancel', end);
  // the first celebration still to come is the one that greets the guest
  const nowI = info.findIndex(e => e.at && e.at > Date.now()); cur = Math.max(0, nowI); rot = -cur * step; select(cur);
  el.classList.add('ss-has-wheel'); void still; void cleanups;
}

/* ── Our memories: frames on golden strings, one chapter at a time; tap to see the photo whole ── */
function memoriesSection(el, items, { image, still, doc }) {
  if (!el) return; const head = el.querySelector('.sec-head');
  const photos = items.map(g => ({ ...g, res: image(g.photo) })).filter(g => g.res); if (!photos.length) return;
  const chapters = []; photos.forEach(p => { const k = String(p.album || '').trim() || 'Our memories'; let c = chapters.find(x => x.k === k); if (!c) chapters.push(c = { k, ps: [] }); c.ps.push(p); });
  const ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
  const rail = h('div', { class: 'ss-rail', tabindex: '0', 'aria-label': 'Photos' }), title = h('p', { class: 'ss-chap-t', 'aria-live': 'polite' });
  const tabs = chapters.length > 1 ? h('div', { class: 'ss-chaps', role: 'tablist', 'aria-label': 'Chapters' }, chapters.map((c, k) => h('button', { type: 'button', role: 'tab', class: 'ss-chap', onclick: () => show(k) }, h('small', { text: `Chapter ${ROMAN[k] || k + 1}` }), h('span', { text: c.k })))) : null;
  const lb = lightbox(doc);
  const show = k => {
    const c = chapters[k]; tabs?.querySelectorAll('.ss-chap').forEach((t, j) => t.setAttribute('aria-selected', String(j === k)));
    title.textContent = chapters.length > 1 ? `Chapter ${ROMAN[k] || k + 1} · ${c.k}` : '';
    rail.replaceChildren(...c.ps.map((p, j) => h('figure', { class: 'ss-hang', style: `--i:${j};--sw:${(j % 2 ? -1 : 1) * (1.2 + (j % 3) * .4)}deg` },
      h('i', { class: 'ss-string', 'aria-hidden': 'true' }),
      h('button', { type: 'button', class: 'ss-frame', 'aria-label': `View photo${p.caption ? ': ' + p.caption : ''}`, onclick: () => lb.open(c.ps, j) }, img(p.res, '(min-width: 700px) 300px, 64vw', null, p.caption || p.res.alt || '')),
      p.caption ? h('figcaption', { class: 'ss-tag', text: p.caption }) : null)));
    rail.scrollLeft = 0;
  };
  el.replaceChildren(...[head, tabs, title, h('div', { class: 'ss-rod', 'aria-hidden': 'true' }), rail, h('p', { class: 'ss-rail-hint', text: 'Swipe to see more · tap a frame to view' })].filter(Boolean));
  show(0); void still;
}
function lightbox(doc) {
  let set = [], at = 0;
  const pic = h('div', { class: 'ss-lb-pic' }), cap = h('p', { class: 'ss-lb-cap' }), count = h('p', { class: 'ss-lb-n' });
  const x = h('button', { type: 'button', class: 'ss-lb-x', 'aria-label': 'Close' }, '×'), p = h('button', { type: 'button', class: 'ss-lb-p', 'aria-label': 'Previous photo' }, '‹'), n = h('button', { type: 'button', class: 'ss-lb-nx', 'aria-label': 'Next photo' }, '›');
  const dlg = h('dialog', { class: 'ss-lb', 'aria-label': 'Photo' }, pic, cap, count, p, n, x); doc.body.append(dlg);
  const draw = () => { const g = set[at]; pic.replaceChildren(h('img', { src: g.res.src, srcset: g.res.srcset || null, sizes: '100vw', alt: g.caption || g.res.alt || '', decoding: 'async' })); cap.textContent = g.caption || ''; count.textContent = `${at + 1} / ${set.length}`; p.hidden = n.hidden = set.length < 2; };
  const go = d => { at = (at + d + set.length) % set.length; draw(); };
  x.onclick = () => dlg.close(); p.onclick = () => go(-1); n.onclick = () => go(1);
  dlg.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(-1); if (e.key === 'ArrowRight') go(1); });
  let sx = null; dlg.addEventListener('pointerdown', e => { sx = e.clientX; }); dlg.addEventListener('pointerup', e => { if (sx != null && Math.abs(e.clientX - sx) > 50) go(e.clientX < sx ? 1 : -1); sx = null; });
  return { open(s, i) { set = s; at = i; draw(); dlg.showModal(); x.focus({ preventScroll: true }); } };
}

/* ── Good to know: the wedding journal. Each note opens into a ruled page; a note with nothing to say never appears ── */
function journalSection(root, content, { sec, sheet, reveal }) {
  const info = content.info?.show !== false ? (content.info?.items || []) : [], v = content.venue?.show === true ? content.venue : {}, st = content.stay?.show === true ? content.stay : {};
  const ev = content.events?.show !== false ? (content.events?.items || []) : [], ct = content.contacts?.show === true ? (content.contacts.items || []) : [], fq = content.faq?.show === true ? (content.faq.items || []) : [];
  const rs = content.rsvp?.show !== false ? content.rsvp : null;
  const P = t => t ? h('p', { text: t }) : null, KV = (k, t) => t ? h('p', {}, h('b', { text: k + ' ' }), t) : null;
  const take = re => { const i = info.findIndex(x => re.test(`${x.icon} ${x.title}`)); return i < 0 ? null : info.splice(i, 1)[0]; };
  const q = encodeURIComponent([v.name, v.address].filter(Boolean).join(', '));
  const link = (href, t, cls = 'btn btn-gold') => href ? h('a', { class: cls, href, target: '_blank', rel: 'noopener noreferrer' }, t) : null;
  const notes = [];
  const add = (key, t, teaser, body) => { if (body.filter(Boolean).length) notes.push({ key, t, teaser, body: body.filter(Boolean) }); };
  const dress = take(/dress|attire|outfit/i), dressEv = ev.filter(e => e.dressCode);
  add('dress', 'Dress code', dress?.text || (dressEv[0] ? `${dressEv[0].name}: ${dressEv[0].dressCode}` : ''), [P(dress?.text), dressEv.length ? h('ul', { class: 'ss-ul' }, dressEv.map(e => h('li', {}, h('b', { text: e.name }), ` · ${e.dressCode}`))) : null]);
  add('venue', 'The venue', v.name || '', [v.name ? h('p', { class: 'ss-sheet-big', text: v.name }) : null, P(v.address), KV('Landmark', v.landmark), P(v.note),
    v.name || v.address ? h('div', { class: 'ss-acts' }, link(safeLink(v.mapsUrl) || `https://www.google.com/maps/search/?api=1&query=${q}`, 'Open in Google Maps'), link(`https://www.google.com/maps/dir/?api=1&destination=${q}`, 'Directions', 'btn btn-line')) : null]);
  add('travel', 'Getting there', v.transport || v.publicTransport || '', [KV('Transport', v.transport), KV('Public transport', v.publicTransport), KV('Entrance', v.entrance), KV('Accessibility', v.accessibility)]);
  add('parking', 'Parking', v.parking || (v.valet ? 'Valet parking available' : ''), [P(v.parking), v.valet ? P('Valet parking is available.') : null]);
  const hotels = (st.hotels || []).filter(x => x.name);
  add('stay', 'Your stay', hotels[0]?.name || st.pickup || '', [P(st.intro), ...hotels.map(x => h('div', { class: 'ss-hotel' }, h('p', { class: 'ss-sheet-big', text: x.name }), P(x.address), KV('Rooms', x.rooms), KV('Check-in', x.checkIn), KV('Check-out', x.checkOut), P(x.note), safeLink(x.bookingUrl) ? link(x.bookingUrl, 'Book', 'btn btn-line') : null)),
    KV('Pickup', st.pickup), ...(st.shuttles || []).filter(x => x.route).map(x => KV(x.route, x.times))]);
  add('schedule', 'The schedule', ev.length ? `${ev.length} celebrations` : '', [ev.length ? h('ul', { class: 'ss-ul' }, ev.filter(e => e.name).map(e => { const d = e.date ? new Date(`${e.date}T${e.start || '12:00'}:00+05:30`) : null; return h('li', {}, h('b', { text: e.name }), d ? ` · ${fmtDate(d, { weekday: 'short', day: 'numeric', month: 'short' })}${e.start ? ', ' + timeOf(d) : ''}` : '', e.venue ? ` · ${e.venue}` : ''); })) : null,
    sec('events') ? h('div', { class: 'ss-acts' }, h('a', { class: 'btn btn-line', href: '#ss-events', onclick: () => sheetClose() }, 'Turn the wheel')) : null]);
  if (rs) add('rsvp', 'RSVP', rs.deadline ? `Kindly reply by ${fmtDate(new Date(`${rs.deadline}T12:00:00+05:30`), { day: 'numeric', month: 'long' })}` : 'Let us know you’re coming', [P(rs.note), rs.deadline ? KV('Reply by', longDate(new Date(`${rs.deadline}T12:00:00+05:30`))) : null, sec('rsvp') ? h('div', { class: 'ss-acts' }, h('a', { class: 'btn btn-gold', href: '#ss-rsvp', onclick: () => sheetClose() }, 'Reply now')) : null]);
  [[/food|dining|menu|meal/i, 'Food & dining', 'food'], [/weather|climate/i, 'Weather', 'weather'], [/gift/i, 'Gifts', 'gift'], [/request|special/i, 'Special requests', 'special']].forEach(([re, t, k]) => { const x = take(re); if (x) add(k, x.title || t, x.text, [P(x.text)]); });
  info.forEach((x, k) => add(`info${k}`, x.title || 'Good to know', x.text, [P(x.text)]));
  add('contacts', 'Family contacts', ct.length ? ct.map(x => x.name).filter(Boolean).slice(0, 2).join(' · ') : '', ct.filter(x => x.name).map(x => { const ph = String(x.phone || '').replace(/[^\d+]/g, ''), wa = String(x.whatsapp || x.phone || '').replace(/\D/g, ''); return h('div', { class: 'ss-contact' }, h('p', { class: 'ss-sheet-big', text: x.name }), P(x.role), h('div', { class: 'ss-acts' }, ph.length >= 10 ? h('a', { class: 'btn btn-line', href: `tel:${ph}` }, 'Call') : null, wa.length >= 10 ? link(`https://wa.me/${wa.length === 10 ? '91' + wa : wa}`, 'WhatsApp', 'btn btn-line') : null)); }));
  add('faq', 'Questions', fq[0]?.q || fq[0]?.question || '', fq.map(x => h('div', { class: 'ss-faq' }, h('p', { class: 'ss-faq-q', text: x.q || x.question || '' }), P(x.a || x.answer))));
  if (!notes.length) return;
  let sheetClose = () => root.querySelector('dialog.ss-sheet[open]')?.close();
  const board = h('div', { class: 'ss-board' }, notes.map((n, i) => h('button', { type: 'button', class: `ss-note ss-note-${n.key.replace(/\d+$/, '')}`, style: `--i:${i};--tilt:${[-2.4, 1.8, -1.2, 2.6, -2, 1.2][i % 6]}deg`, 'aria-haspopup': 'dialog', onclick: () => sheet.open(n.t, n.body, 'ss-sheet-journal') },
    h('i', { class: 'ss-tape', 'aria-hidden': 'true' }), h('span', { class: 'ss-note-t', text: n.t }), n.teaser ? h('span', { class: 'ss-note-p', text: String(n.teaser).length > 70 ? String(n.teaser).slice(0, 68).trim() + '…' : n.teaser }) : null)));
  const ins = content.info?.intro ? h('p', { class: 'ss-journal-intro', text: content.info.intro }) : null;
  const old = ['info', 'venue', 'stay', 'contacts', 'faq'].map(sec).filter(Boolean);
  const journal = h('section', { class: 'sec sec-journal', 'data-section': 'info', id: old.find(o => o.id)?.id || null },
    h('header', { class: 'sec-head' }, h('p', { class: 'eyebrow', text: 'Good to know' }), h('h2', { class: 'sec-title', text: content.info?.title || 'The wedding journal' })),
    h('div', { class: 'ss-book' }, h('i', { class: 'ss-spiral', 'aria-hidden': 'true' }), ins, board));
  const anchor = old[0] || sec('rsvp') || sec('closing'); if (!anchor) return; anchor.before(journal); old.forEach(o => o.remove()); reveal(journal, 'in');
  const e = sec('events'); if (e) e.id ||= 'ss-events'; const r = sec('rsvp'); if (r) r.id ||= 'ss-rsvp';
}
