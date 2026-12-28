// NYOTLY — the party kit: what every design with a page of its own needs before it starts to look like itself. It reads the host's details, prepares
// directions, calendar links, photographs, notes and the reply, and draws nothing: each design decides what a guest sees and touches.
//   const P = party(root, ctx, 'xx');   P.facts(e) P.act(e) P.photos P.notes P.left() P.tick(f) P.way(vn, f) P.reply(rs, …) P.synth()
import { kit, h, svg } from '../wedding-kit/kit.js';
import { para, fmtDate, longDate, timeOf, safeLink, calendarLinks, namesText } from '../render.js';
export { h, svg, para, fmtDate, longDate, timeOf, safeLink };
export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, ease = v => { v = clamp(v); return v * v * (3 - 2 * v); }, clean = v => String(v || '').trim();
const ext = { target: '_blank', rel: 'noopener noreferrer' };

export function party(root, ctx, cls) {
  const { config, content: c, image, cleanups, still } = ctx, K = kit(root, ctx), win = K.win, doc = root.ownerDocument; root.classList.add('pk', cls);
  const P = Object.assign(K, { c, cv: c.cover || {}, config, name: clean(c.cover?.partnerA), day: K.when, still });
  P.mark = (el, k = '') => { if (el) el.classList.add('pk-sec', ...k.split(' ').filter(Boolean)); return el; };
  P.fill = (el, ...k) => { el.replaceChildren(...k.flat().filter(Boolean)); return el; };
  P.pic = (res, alt = '', sizes = '86vw', o = {}) => h('img', { src: res.src, srcset: res.srcset, sizes, alt, loading: 'lazy', decoding: 'async', draggable: 'false', ...o });
  P.shuffle = (a, r) => a.map(x => [r(), x]).sort((p, q) => p[0] - q[0]).map(x => x[1]);
  P.rand = seed => { let s = seed >>> 0 || 7; return () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
  /** a canvas that keeps its size: draw(x, W, H) is called again when the size changes; put() draws now */
  P.canvas = (cls, draw, cap = 2) => { const cv = h('canvas', { class: cls, 'aria-hidden': 'true' }), x = cv.getContext('2d'); let W = 0, H = 0; const put = (...a) => { if (W && x) { x.clearRect(0, 0, W, H); draw(x, W, H, ...a); } }; const fit = () => { const w = cv.clientWidth, hh = cv.clientHeight; if (!w || !hh || w === W && Math.abs(hh - H) < 2) return; W = w; H = hh; const k = Math.min(cap, win.devicePixelRatio || 1); cv.width = Math.round(W * k); cv.height = Math.round(H * k); x.setTransform(k, 0, 0, k, 0, 0); put(); }; const ro = new win.ResizeObserver(fit); ro.observe(cv); cleanups.push(() => ro.disconnect()); return Object.assign(cv, { put, size: () => [W, H] }); };

  // one celebration in words: [when, where, …the rest]; the design sets the name and the picture itself
  P.where = e => [e.venue, e.address].filter(Boolean).join(', ');
  P.when = (e, o = {}) => `${o.day === false ? '' : `${fmtDate(e.at, { weekday: 'long', day: 'numeric', month: 'long' })}, `}${timeOf(e.at)}${e.endAt ? ` to ${timeOf(e.endAt)}` : ''}`;
  P.facts = (e, { when = true } = {}) => [when ? h('p', { class: 'pk-when', text: P.when(e) }) : null, P.where(e) ? h('p', { class: 'pk-where', text: P.where(e) }) : null, para(e.description), e.dressCode ? h('p', { class: 'pk-wear', text: `Wear: ${e.dressCode}` }) : null, e.rituals ? h('p', { text: e.rituals }) : null, e.hosts ? h('p', { text: `Hosted by ${e.hosts}` }) : null, e.instructions ? h('p', { text: e.instructions }) : null].filter(Boolean);
  P.act = e => { const map = safeLink(e.mapsUrl) || (P.where(e) ? `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(P.where(e))}` : null); return h('div', { class: 'pk-act' }, map ? h('a', { class: 'wk-link', href: map, ...ext }, 'Directions') : null, config.calendar !== false ? calendarLinks({ title: `${e.name} · ${namesText(P.cv)}`, start: e.at, end: e.endAt, location: P.where(e) }, true) : null, e.coordinator && e.coordinatorPhone ? h('a', { class: 'wk-link', href: `tel:${String(e.coordinatorPhone).replace(/[^\d+]/g, '')}` }, `Call ${e.coordinator}`) : null); };
  P.many = new Set(P.events.map(e => fmtDate(e.at, { day: 'numeric', month: 'numeric', year: 'numeric' }))).size > 1;

  P.photos = (c.gallery?.show === false ? [] : c.gallery?.items || []).map(g => ({ ...g, res: image(g.photo) })).filter(g => g.res);
  P.films = (c.gallery?.show === false ? [] : c.gallery?.videos || []).filter(v => v.title && safeLink(v.url)).map(v => h('a', { class: 'wk-btn', href: safeLink(v.url), ...ext }, `Watch: ${v.title}`));
  P.notes = (c.info?.show === false ? [] : c.info?.items || []).filter(i => i.title || i.text);

  // the time that is really left
  P.left = () => { const t = P.day ? Math.max(0, Math.floor((P.day - Date.now()) / 1000)) : 0; return { t, d: Math.floor(t / 86400), h: Math.floor(t / 3600) % 24, m: Math.floor(t / 60) % 60, s: t % 60 }; };
  P.tick = f => { const g = () => f(P.left()); g(); const id = win.setInterval(g, 1000); cleanups.push(() => win.clearInterval(id)); };
  P.leftWords = L => L.t ? `${L.d} ${L.d === 1 ? 'day' : 'days'}, ${L.h} ${L.h === 1 ? 'hour' : 'hours'} and ${L.m} ${L.m === 1 ? 'minute' : 'minutes'}` : 'It is today';
  P.calendar = () => root.querySelector('.sec-countdown .cal-links, .sec-cover .cal-links');

  // the way there: f(stops, { say, show(i), live, holder }) lays it out; stops have n (short name), title, t (words), venue
  P.way = (vn, { first = 'The venue' } = {}) => { const stops = P.stops(); if (!vn || !stops) return null; const box = vn.querySelector('.vn-map-box'), tabs = (c.venue.locations || []).length > 1 ? vn.querySelector('.vn-tabs') : null, holder = box ? h('div', { class: 'pk-map', hidden: true }, tabs, box) : null; stops.forEach(s => { if (s.venue && s.n === 'Venue') s.n = first; });
    const live = box ? h('button', { type: 'button', class: 'wk-btn pk-live', 'aria-expanded': 'false', onclick: () => { const on = holder.hidden; holder.hidden = !on; live.setAttribute('aria-expanded', String(on)); live.textContent = on ? 'Hide the map' : 'Show the live map'; } }, 'Show the live map') : null, say = h('div', { class: 'pk-say', 'aria-live': 'polite', 'data-part': 'stop' });
    const words = i => { const s = stops[i]; P.fill(say, h('h3', { text: s.title || s.n }), s.title && s.title !== s.n ? h('p', { class: 'pk-when', text: s.n }) : null, para(s.t), h('div', { class: 'pk-act' }, P.links(s))); }; return { stops, say, words, live, holder, at: Math.max(0, stops.findIndex(s => s.venue)) }; };

  // the reply: the design draws the thing that is touched; `yes(name)` runs once a guest has said yes, `any(answer)` after any answer
  P.reply = (rs, { hint = '', art, cls = '', yes, any, label = 'Answer the invitation', up = 80 } = {}) => { const seal = rs?.querySelector('.rsvp-seal'), panel = rs?.querySelector('.rsvp-panel'), hn = rs?.querySelector('.rsvp-hint'); if (!seal || !panel) return null; if (hn && hint) hn.textContent = hint; if (cls) seal.classList.add(cls); seal.classList.add('pk-touch'); seal.setAttribute('aria-label', label); if (art) P.fill(seal, ...[art].flat());
    new win.MutationObserver(() => rs.classList.toggle('is-open', seal.getAttribute('aria-expanded') === 'true')).observe(seal, { attributes: true, attributeFilter: ['aria-expanded'] });
    const joy = e => win.requestAnimationFrame(() => { if (!root.isConnected) return; const t = panel.querySelector('.rsvp-thanks'); if (!t) return; if (e.detail === 'yes') { const n = clean(panel.querySelector('#rsvp-name')?.value) || clean(t.textContent.match(/Thank you,? ([^!.]+)/)?.[1]) || 'Yes'; rs.classList.add('is-yes'); win.navigator.vibrate?.([14, 40, 26]); yes?.(n.split(/\s+/)[0].slice(0, 12)); } any?.(e.detail); const y = seal.getBoundingClientRect().top; if (y < 20 || y > win.innerHeight * .4) win.scrollBy({ top: y - up, behavior: 'auto' }); }); doc.addEventListener('nyotly:replied', joy); cleanups.push(() => doc.removeEventListener('nyotly:replied', joy)); return { seal, panel }; };

  // sounds that only ever answer a touch
  P.synth = () => { let A = null; const on = () => { try { A ??= new (win.AudioContext || win.webkitAudioContext)(); if (A.state === 'suspended') A.resume(); } catch {} return A; }; cleanups.push(() => A?.close?.().catch(() => {}));
    return { on, note: (f, { d = .9, g = .12, type = 'triangle', at = 0, to, cut } = {}) => { const a = on(); if (!a) return; const t = a.currentTime + at, o = a.createOscillator(), v = a.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + d); v.gain.setValueAtTime(0, t); v.gain.linearRampToValueAtTime(g, t + .008); v.gain.exponentialRampToValueAtTime(.0001, t + d); let q = v; if (cut) { q = a.createBiquadFilter(); q.type = 'lowpass'; q.frequency.value = cut; v.connect(q); } o.connect(v); q.connect(a.destination); o.start(t); o.stop(t + d + .05); },
      hiss: ({ d = .15, g = .08, hz = 5000, type = 'highpass', at = 0 } = {}) => { const a = on(); if (!a) return; const n = Math.floor(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), z = b.getChannelData(0); for (let i = 0; i < n; i++) z[i] = (Math.random() * 2 - 1) * (1 - i / n) ** 2; const s = a.createBufferSource(), q = a.createBiquadFilter(), v = a.createGain(); s.buffer = b; q.type = type; q.frequency.value = hz; v.gain.value = g; s.connect(q); q.connect(v); v.connect(a.destination); s.start(a.currentTime + at); } }; };

  /** parts that a design does not draw itself still belong to it: they get its letters, colours and panels from party.css */
  P.rest = (...done) => { root.querySelectorAll('[data-section]').forEach(el => { if (!done.includes(el) && !el.classList.contains('sec-cover') && !el.classList.contains('pk-sec')) P.mark(el, 'is-plain'); }); };
  return P;
}
