// Nyota Wedding · the celebrations. Every celebration is a place of its own: haldi in a marigold wreath, mehendi inside a falling drop of henna,
// sangeet behind a curtain, the baraat walking past the palace, seven flames for the pheras, dawn for the vidaai, lights for the reception.
// The shape, the light and what a guest can do come from the kind of celebration; every word is the family's own.
import { h, img, fmtDate, timeOf, calendarLinks } from '../../render.js';
import { svg } from '../../openings/shell.js';

const many = (n, f) => Array.from({ length: n }, (_, i) => f(i)), pic = (src, cls, eager, w, hh) => h('img', { class: cls, src, alt: '', loading: eager ? 'eager' : 'lazy', decoding: 'async', ...(w ? { width: w, height: hh } : {}) });
const LIGHT = ['haldi', 'rings', 'doli', 'griha'];   // daylight: dark words on a light ground
/** the ground of each celebration, so one flows into the next */
export const GROUND = { haldi: '#F7CB55', mehendi: '#1E4A36', music: '#34104B', cocktail: '#123B3A', dhol: '#9C3A1B', garland: '#6A1429', fire: '#2C0811', rings: '#F6DCD3', doli: '#F5CDB8', griha: '#F3E4C4', glasses: '#131B42', food: '#57300F', lotus: '#5A1226' };

/* a wreath of marigolds; its flowers are drawn once */
let wn = 0;
const wreath = () => { const id = `utw${++wn}`, pet = (n, r, w, l, f) => many(n, i => `<ellipse cy="${-r}" rx="${w}" ry="${l}" fill="${f}" transform="rotate(${(i * 360 / n).toFixed(1)})"/>`).join('');
  return svg(`<svg viewBox="-200 -200 400 400" aria-hidden="true" focusable="false"><defs><g id="${id}a">${pet(16, 15, 5, 7, '#BF5C0A')}${pet(14, 10.5, 5, 6.4, '#E98713')}${pet(10, 6, 4.4, 5.4, '#FFB02E')}<circle r="4" fill="#FFD46E"/></g><g id="${id}b">${pet(16, 15, 5, 7, '#C98A06')}${pet(14, 10.5, 5, 6.4, '#F6BC1C')}${pet(10, 6, 4.4, 5.4, '#FFDC62')}<circle r="4" fill="#FFF0B0"/></g></defs>
    ${many(30, i => `<path d="M0 -146C13 -162 13 -184 0 -198C-13 -184 -13 -162 0 -146Z" fill="${i % 2 ? '#2F6B3A' : '#4C8A3F'}" transform="rotate(${i * 12 + 6}) rotate(${i % 2 ? 16 : -14} 0 -168)"/>`).join('')}
    ${many(30, i => `<use href="#${id}${i % 3 ? 'a' : 'b'}" transform="rotate(${i * 12}) translate(0 ${i % 2 ? -166 : -171}) rotate(${i * 41}) scale(${i % 3 ? 1.02 : 1.14})"/>`).join('')}</svg>`, 'rw-ut-wreath'); };

/* a mehndi vine that draws itself as the page moves */
const vine = cls => { let y = 590, s = '', k = 0; const P = (d, w = 2) => `<path d="${d}" pathLength="1" stroke-width="${w}" style="--k:${(k++ * .021).toFixed(3)}"/>`; let stem = 'M40 598'; for (let i = 0; i < 6; i++) stem += `c${i % 2 ? -34 : 34} -33 ${i % 2 ? -34 : 34} -66 0 -99`; s += P(stem, 2.6);
  for (let i = 0; i < 12; i++) { const side = i % 2 ? -1 : 1, x = 40 + Math.sin((i + .5) / 2 * Math.PI) * 17 * (i % 4 < 2 ? 1 : 1); y = 570 - i * 48;
    s += P(`M${x.toFixed(1)} ${y}c${side * 14} -2 ${side * 26} -12 ${side * 27} -27c${side * -15} 1 ${side * -27} 11 ${side * -27} 27`) + P(`M${x.toFixed(1)} ${y}c${side * 9} -8 ${side * 15} -13 ${side * 22} -21`, 1.2);
    if (i % 3 === 0) { const cx = x - side * 22, cy = y - 12; s += many(6, j => P(`M${cx.toFixed(1)} ${cy}q${(Math.cos(j * 1.047) * 9 - Math.sin(j * 1.047) * 5).toFixed(1)} ${(Math.sin(j * 1.047) * 9 + Math.cos(j * 1.047) * 5).toFixed(1)} ${(Math.cos(j * 1.047 + .5) * 11).toFixed(1)} ${(Math.sin(j * 1.047 + .5) * 11).toFixed(1)}`, 1.6)).join(''); }
    else s += P(`M${(x - side * 12).toFixed(1)} ${y - 6}a3 3 0 1 0 .1 0`, 1.8); }
  return svg(`<svg viewBox="0 0 80 600" aria-hidden="true" focusable="false" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke="#E7BE6C" stroke-linecap="round">${s}</g></svg>`, `rw-ut-vine ${cls}`); };
const DROP = 'M150 4C196 74 296 112 296 222C296 312 232 376 150 376C68 376 4 312 4 222C4 112 104 74 150 4Z';
const drop = () => svg(`<svg viewBox="0 0 300 380" aria-hidden="true" focusable="false"><g fill="none" stroke="#E7BE6C"><path d="${DROP}" stroke-width="3.4"/><path d="${DROP}" stroke-width="1.6" stroke-dasharray=".1 9" stroke-linecap="round" transform="translate(150 200) scale(1.055) translate(-150 -200)"/>${many(13, i => { const a = Math.PI * (.08 + i * .84 / 12), x = 150 + Math.cos(a) * 156, y = 222 + Math.sin(a) * 162; return `<path d="M0 0C9 -8 9 -20 0 -28C-9 -20 -9 -8 0 0Z" stroke-width="1.8" transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(a * 180 / Math.PI + 90).toFixed(1)})"/>`; }).join('')}</g></svg>`, 'rw-ut-drop');
/* strings of small lamps */
const strings = (rows = 3) => svg(`<svg viewBox="0 0 800 260" preserveAspectRatio="xMidYMin slice" aria-hidden="true" focusable="false">${many(rows, r => { const y = 8 + r * 34, sag = 70 + r * 26, n = 15, at = t => [-20 + 840 * t, y + sag * 4 * t * (1 - t)]; return `<path d="M-20 ${y}Q400 ${y + sag * 2} 820 ${y}" fill="none" stroke="#C7A35A" stroke-opacity=".5" stroke-width="1.4"/>${many(n, i => { const [x, b] = at((i + .5) / n); return `<g class="rw-ut-lamp" style="--k:${i + r * 3}"><path d="M${x.toFixed(1)} ${b.toFixed(1)}v7" stroke="#C7A35A" stroke-width="2"/><circle cx="${x.toFixed(1)}" cy="${(b + 13).toFixed(1)}" r="16" class="g"/><circle cx="${x.toFixed(1)}" cy="${(b + 13).toFixed(1)}" r="5.4" class="b"/></g>`; }).join('')}`; }).join('')}</svg>`, 'rw-ut-strings');
const flame = `<svg viewBox="0 0 40 56" aria-hidden="true" focusable="false"><path class="f" d="M20 2C30 14 34 21 31 30A11.500 11.500 0 0 1 9 30C6 21 11 14 20 2Z"/><path class="c" d="M20 15C25 22 26 26 24 31A4.600 4.600 0 0 1 16 31C14 26 16 22 20 15Z"/><path class="d" d="M3 38H37C35 48 29 53 20 53S5 48 3 38Z"/></svg>`;
const VOWS = ['nourishment', 'strength', 'prosperity', 'happiness', 'family', 'good health', 'friendship'];

/** petals, powder or flowers thrown from one place; they leave when they have landed */
const toss = (box, cls, n, still) => { if (still) return; const o = h('div', { class: `rw-ut-toss ${cls}`, 'aria-hidden': 'true' }, many(n, i => h('i', { style: `--a:${((i * 137.5) % 360).toFixed(0)}deg;--l:${(40 + (i * 61) % 60)}%;--x:${((i * 37) % 100)}%;--d:${((i * 7) % 10) * .06}s;--s:${(.6 + ((i * 13) % 8) / 10).toFixed(2)};--p:${i % 8}` }))); box.append(o); setTimeout(() => o.remove(), 3600); };

/** the picture side of a celebration */
function stage(kind, e, { photo, own, scene, art, icon, ic, mandala, still, eager, vows }) {
  const inside = photo ? img(photo, '(min-width: 900px) 560px, 92vw', 'rw-ut-ph', e.name) : own ? pic(own.src, 'rw-ut-ph is-his', eager, own.width, own.height) : scene ? pic(scene, 'rw-ut-pic', eager) : h('span', { class: 'rw-ut-ic', 'aria-hidden': 'true' }, icon(ic));
  const win = (...k) => h('div', { class: 'rw-ut-win' }, k), st = h('div', { class: 'rw-ut-art' });
  const act = (label, f) => h('button', { type: 'button', class: 'rw-ut-do', onclick: f }, label);
  if (kind === 'haldi') { st.append(win(inside), wreath()); const b = act('Shower the haldi', () => toss(st, 'is-powder', 34, still)); return [st, still ? null : b]; }
  if (kind === 'mehendi') { st.append(vine('is-l'), vine('is-r'), win(inside), drop()); return [st]; }
  if (kind === 'music') { const c = () => h('i', { class: 'rw-ut-cur', 'aria-hidden': 'true' }); st.append(win(h('i', { class: 'rw-ut-beams', 'aria-hidden': 'true' }), inside, h('i', { class: 'rw-ut-floor', 'aria-hidden': 'true' }), c(), c()), h('i', { class: 'rw-ut-pelmet', 'aria-hidden': 'true' }));
    const b = act('Start the dance', () => { const on = st.classList.toggle('is-dance'); b.textContent = on ? 'Dim the lights' : 'Start the dance'; b.setAttribute('aria-pressed', String(on)); }); b.setAttribute('aria-pressed', 'false'); return [st, still ? null : b]; }
  if (kind === 'cocktail') { st.append(strings(2), win(inside)); return [st]; }
  if (kind === 'dhol') { st.append(h('i', { class: 'rw-ut-sun', 'aria-hidden': 'true' }), art.palace ? pic(art.palace, 'rw-ut-far', eager) : null, photo || own ? win(inside) : h('div', { class: 'rw-ut-walk' }, inside), h('i', { class: 'rw-ut-road', 'aria-hidden': 'true' })); return [st, still ? null : act('Shower the baraat with flowers', () => toss(st, 'is-petals', 40, still))]; }
  if (kind === 'garland' || kind === 'fire') {
    const w = win(inside); st.append(h('i', { class: 'rw-ut-glow', 'aria-hidden': 'true' }), w, kind === 'garland' && scene && art.flowers ? pic(art.flowers, 'rw-ut-rose', false) : ''); if (!vows) return [st];
    const fire = kind === 'garland' && !photo && !own && art.events?.fire ? pic(art.events.fire, 'rw-ut-pic is-fire', false) : null; if (fire) w.append(fire);
    let n = 0; const lit = many(7, () => h('i', {}, svg(flame))), say = h('p', { class: 'rw-ut-vow', 'aria-live': 'polite', text: 'Seven steps around the fire, seven promises.' });
    const b = act('Walk the first phera', () => { if (n === 7) { n = 0; lit.forEach(x => x.classList.remove('on')); } else { lit[n].classList.add('on'); n++; } st.style.setProperty('--n', n); st.classList.toggle('is-lit', n > 0); st.classList.toggle('is-all', n === 7);
      say.textContent = n === 7 ? `The seventh, for ${VOWS[6]}. Seven promises, one life together.` : n ? `The ${['first', 'second', 'third', 'fourth', 'fifth', 'sixth'][n - 1]}, for ${VOWS[n - 1]}.` : 'Seven steps around the fire, seven promises.';
      b.textContent = n === 7 ? 'Walk them again' : n ? 'Walk the next phera' : 'Walk the first phera'; });
    return [st, h('div', { class: 'rw-ut-ph7' }, h('div', { class: 'rw-ut-fl', 'aria-hidden': 'true' }, lit), say, b)]; }
  if (kind === 'doli') { st.append(h('i', { class: 'rw-ut-dawn', 'aria-hidden': 'true' }), win(inside), art.doves ? pic(art.doves, 'rw-ut-doves', false) : null); return [st]; }
  if (kind === 'griha') { st.append(win(inside, h('i', { class: 'rw-ut-door', 'aria-hidden': 'true' }), h('i', { class: 'rw-ut-door', 'aria-hidden': 'true' }))); return [st]; }
  if (kind === 'glasses') { st.append(strings(3), win(inside)); return [st]; }
  if (kind === 'rings') { st.append(win(inside), h('i', { class: 'rw-ut-band', 'aria-hidden': 'true' }), h('i', { class: 'rw-ut-band', 'aria-hidden': 'true' })); return [st]; }
  st.append(mandala(24, 'rw-ut-man'), win(inside)); return [st];
}

/** the celebrations, one under another, with a row of days to jump by. Returns { nav, list, move } */
export function utsav(evs, o) {
  const { icon, evIcon, sideOf, sideName, mixed, hostSide, still, reveal, realPhoto, getAsset, art, rituals, directions, names, tel, clean, venueOf } = o;
  const first = k => clean(sideName(k)).replace(/’s side$/, ''), twice = n => evs.filter(x => x.name === n).length > 1;
  const kinds = evs.map(e => /cocktail/i.test(e.name) ? 'cocktail' : /griha|gruh/i.test(e.name) ? 'griha' : /roka/i.test(e.name) ? 'rings' : evIcon(e.name)), items = [], last = [];
  const list = h('ol', { class: 'rw-uts' }, evs.map((e, i) => {
    const ic = evIcon(e.name), kind = GROUND[kinds[i]] ? kinds[i] : 'lotus', sd = sideOf(e), photo = realPhoto(e.photo), his = (sd === 'groom' || hostSide === 'groom') && ['haldi', 'mehendi'].includes(ic), own = !photo && his ? getAsset(`groom-${ic}-f`) : null;   // his function shows him, not the bride
    const scene = !photo && !own ? art.events?.[/griha|gruh/i.test(e.name) ? 'griha' : /roka/i.test(e.name) ? 'roka' : /cocktail/i.test(e.name) ? 'cocktail' : ic] : '';
    const rites = rituals(e), venue = clean(e.venue), addr = venueOf(e), go = directions(e), vows = /phera|vivah|saat|sapta|wedding|shaadi|shadi|lagan/i.test(`${e.name} ${e.description || ''}`);
    const [st, play] = stage(kind, e, { ...o, photo, own, scene, ic, eager: !i, vows });
    const rows = [['Venue', venue || addr, venue && addr], ['Dress code', clean(e.dressCode)], ['Hosted by', clean(e.hosts)], ['Please note', clean(e.instructions)], ['Contact', clean(e.coordinator), '', e.coordinatorPhone]].filter(x => x[1]);
    const li = h('li', { class: `rw-ut rw-ut-${kind} ${LIGHT.includes(kind) ? 'is-day' : 'is-night'}${own ? ' has-his' : ''}${photo ? ' has-photo' : ''}`, 'data-side': sd, id: `rw-event-${i + 1}`, style: `--g:${GROUND[kind]}` }, st,
      h('div', { class: 'rw-ut-b' },
        h('p', { class: 'rw-ut-d' }, h('time', { datetime: e.date }, h('b', { text: fmtDate(e.at, { day: 'numeric' }) }), h('span', {}, fmtDate(e.at, { month: 'long' }), h('small', { text: fmtDate(e.at, { weekday: 'long' }) }))), h('span', { class: 'rw-ut-t', text: e.end ? `${timeOf(e.at)} – ${timeOf(e.end)}` : timeOf(e.at) })),
        h('h3', { class: 'rw-ut-n', style: `--w:${Math.max(4, ...e.name.split(/\s+/).map(x => x.length))}`, text: e.name }),
        mixed && sd !== 'both' ? h('p', { class: 'rw-ut-side', text: sideName(sd) }) : null,
        e.description ? h('p', { class: 'rw-ut-say', text: e.description }) : null, play || null,
        rows.length ? h('dl', { class: 'rw-ut-l' }, rows.map(([t, v, more, ph]) => h('div', {}, h('dt', { text: t }), h('dd', {}, ph ? h('a', { href: `tel:${tel(ph)}`, text: v }) : v, more ? h('small', { text: more }) : null)))) : null,
        rites.length ? h('ul', { class: 'rw-ut-r', 'aria-label': 'Rituals' }, rites.map(([a, n]) => h('li', {}, h('img', { src: a.src, width: a.width, height: a.height, alt: '', loading: 'lazy', decoding: 'async' }), h('b', { text: n })))) : null,
        h('div', { class: 'rw-ut-go' }, go ? h('a', { class: 'rw-btn', href: go, target: '_blank', rel: 'noopener noreferrer', 'aria-label': `Directions to ${e.name}` }, icon('pin'), 'Directions') : null,
          calendarLinks({ title: `${e.name} · ${names}`, start: e.at, end: e.end, location: [venue, addr].filter(Boolean).join(', ') }, true))));
    reveal(li); items.push(li); return li; }));
  const chips = evs.map((e, i) => h('li', { 'data-side': sideOf(e) }, h('a', { href: `#rw-event-${i + 1}`, style: `--g:${GROUND[kinds[i]] || GROUND.lotus}` }, h('b', { text: fmtDate(e.at, { day: 'numeric' }) }), h('span', { text: twice(e.name) && sideOf(e) !== 'both' ? `${e.name}, ${first(sideOf(e))}` : e.name })))), row = h('ul', {}, chips), nav = evs.length > 2 ? h('nav', { class: 'rw-utn', 'aria-label': 'Go to a celebration' }, row) : null;
  // each ground begins with the colour of the one before it
  const flow = () => { let was = 'var(--bg)'; items.forEach(li => { if (li.hidden) return; li.style.setProperty('--pv', was); was = li.style.getPropertyValue('--g'); }); list.style.setProperty('--end', was); };
  const show = k => { [...items, ...chips].forEach(x => { x.hidden = k !== 'all' && x.dataset.side !== k && x.dataset.side !== 'both'; }); flow(); };
  flow(); if (still) items.forEach(li => li.style.setProperty('--p', 1));
  let on = -1;
  const move = vh => { let k = -1; items.forEach((li, i) => { if (li.hidden) return; const b = li.getBoundingClientRect(); if (b.top < vh * .5) k = i; if (still || b.bottom < 0 || b.top > vh) return; const p = Math.max(0, Math.min(1, (vh - b.top) / (vh * .95))), q = Math.max(0, Math.min(1, (vh - b.top) / (vh + b.height))); if (last[i] !== p + q) { last[i] = p + q; li.style.setProperty('--p', p.toFixed(3)); li.style.setProperty('--q', q.toFixed(3)); } });
    if (nav && k !== on) { on = k; chips.forEach((c, i) => { const a = c.firstChild; if (i === k) { a.setAttribute('aria-current', 'true'); row.scrollTo?.({ left: c.offsetLeft - row.clientWidth / 2 + c.offsetWidth / 2, behavior: still ? 'auto' : 'smooth' }); } else a.removeAttribute('aria-current'); }); } };
  return { nav, list, show, move };
}
