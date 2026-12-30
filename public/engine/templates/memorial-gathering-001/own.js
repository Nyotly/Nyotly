// Still Water — before dawn, a single white flower. The guest lowers it to the water with one finger; the rings go out, the light comes up slowly, and the name appears.
// No religious sign, no countdown unless the family adds one, nothing that jumps or cheers. Families add their own prayer in the text.
import { party, h, svg as likha, clamp, timeOf } from '../../party-kit/party.js';
import { paint } from '../../party-kit/paint.js';
import CHITRA from './paint.js';
import { again, bits, box, curve, hold, trail, words } from '../../party-kit/bits.js';
import { loop, ownOpening } from '../../openings/shell.js';

const svg = paint(likha, CHITRA);
export const opening = args => ownOpening(args, 'sho', s => {
  const W = words(s, args), ph = h('i', { class: 'sho-phool' }, h('i')), ch = h('i', { class: 'sho-chhavi' }), lh = h('i', { class: 'sho-lehar' }, h('u'), h('u'), h('u')), b = box(s, h('i', { class: 'sho-lau' }, h('i')), lh, ch, ph); s.stage.prepend(h('i', { class: 'sho-bhor' }));
  let k = 0, g = 0, auto = false, done = false; const lay = () => { b.style.setProperty('--k', k.toFixed(3)); };
  const rakha = () => { if (done) return; done = true; g = 1; s.prompt(''); navigator.vibrate?.(12); s.set('is-rakha'); s.after(1500, W.show); s.after(8200, () => s.leave(1600)); }, go = () => { s.begin(); if (s.still) { k = 1; lay(); return rakha(); } auto = true; };
  lay(); if (s.still) return { auto: go };
  loop(s, dt => { if (auto && !done) g = Math.min(1, g + dt / 2400); k += (g - k) * Math.min(1, dt / 190); lay(); if (k > .94) rakha(); });
  hold(s, b, { down: () => { auto = false; }, move: (x, y, dx, dy) => { if (!done) g = clamp(g + dy / 210, 0, 1); }, up: mv => { if (!done && mv < 12) go(); } });
  return { auto: go };
});

export function page(root, ctx) {
  const P = party(root, ctx, 'sha'), { c, win, still } = P, B = bits(P, root, ctx), Z = P.synth(), sur = (f = 392) => { Z.note(f, { d: 2.6, g: .07, type: 'sine' }); Z.note(f * 1.5, { d: 2, g: .03, type: 'sine', at: .06 }); }, ring = () => h('i', { class: 'is-lehar', 'aria-hidden': 'true' }, h('u'), h('u'), h('u'));
  const KE = ['Thank you for being here', 'Take all the time you need', 'In your own way'], lh = ring(); let n = 0; const cover = B.cover('Touch the water', [h('i', { class: 'sha-bhor', 'aria-hidden': 'true' }), h('i', { class: 'sha-manch', 'aria-hidden': 'true' }, h('i', { class: 'is-mombatti' }, h('i', { class: 'is-lau' })), h('i', { class: 'is-parchhai' }), lh, h('i', { class: 'is-phool' }))], () => { again(lh, 'is-chali'); sur([392, 440, 330][n % 3]); return KE[n++ % 3]; });

  const inv = B.sec('invite', 'sha-patra-sec'); if (inv) { const card = inv.querySelector('.invite-card'); if (card) { const w = h('div', { class: 'sha-patra' }, card, h('i', { class: 'is-phool', 'aria-hidden': 'true' })); P.fill(inv, w); P.seen(w, 'is-khula', .15); } }

  const num = h('b'), gh = h('button', { type: 'button', class: 'sha-ghera', 'aria-label': 'Touch the water', onclick: () => { again(gh, 'is-chali'); sur(330); } }, ring(), num); B.count('sha-ghera-sec', d => { num.textContent = d; num.style.setProperty('--n', String(Math.max(2, String(d).length))); }, gh, { hint: 'Until we meet', today: 'It is today' });

  const RS = ['maun', 'geet', 'chai'], ev = B.events('sha-subah-sec', (e, i, li) => [h('button', { type: 'button', class: `sha-cheez r-${RS[i % 3]}`, 'aria-label': `Look closer: ${e.name}`, onclick: () => { again(li, 'is-roshan'); sur([392, 440, 349][i % 3]); } }, h('i')), h('div', { class: 'sha-likha' }, h('b', { text: timeOf(e.at) }), h('h3', { text: e.name }), B.own(e), P.facts(e), P.act(e))], 'is-roshan');

  const gl = B.photos('sha-chhavi-sec', (q, i, img) => [h('span', { class: 'is-frame' }, h('span', {}, img), h('i', { class: 'is-phool', 'aria-hidden': 'true' })), q.caption ? h('p', { text: q.caption }) : null], 'is-roshan');

  const vn = B.way('sha-raah-sec', 'The hall', W => { const H = [240, 252], R = [curve([-20, 316], [70, 326], [160, 290], H, 30), curve([420, 316], [360, 326], [310, 290], H, 30), curve([-20, 220], [50, 236], [140, 270], H, 30), curve([420, 220], [390, 236], [330, 270], H, 30)], g = h('i', { class: 'sha-diya' }), T = trail(win, still, W, R, (x, y) => { g.style.left = `${x / 4}%`; g.style.top = `${y / 3.4}%`; }, 10), ped = (x, y, k) => `<g transform="translate(${x} ${y}) scale(${k})"><path d="M-3 0V-40H3V0Z" fill="#5A6E78"/><ellipse cy="-62" rx="24" ry="34" fill="#8FA6A4"/><ellipse cx="7" cy="-58" rx="14" ry="26" fill="#7A9492"/></g>`;
    return [[svg(`<svg viewBox="0 0 400 340" aria-hidden="true"><defs><linearGradient id="sha-g" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#C4D2DC"/><stop offset="1" stop-color="#FBEFD8"/></linearGradient></defs><rect width="400" height="340" rx="4" fill="url(#sha-g)"/><path d="M0 178Q100 150 200 166T400 158V340H0Z" fill="#B8C8C8"/><path d="M0 214Q100 200 220 208T400 204V340H0Z" fill="#A8BCB8"/>${ped(52, 226, 1)}${ped(92, 220, .8)}${ped(372, 224, 1)}<g class="is-raah">${T.used.map(i => T.way(i).filter((_, j) => j % 3 === 1).map(([x, y]) => `<ellipse cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" rx="13" ry="6" fill="#F4F6F6"/>`).join('')).join('')}</g><path d="M134 232V146H346V232Z" fill="#FBFBF8"/><path d="M118 148L240 96L362 148Z" fill="#7A8E9C"/><path d="M158 168H186V200H158ZM294 168H322V200H294Z" fill="#FFE8B8"/><path d="M172 168V200M308 168V200" stroke="#fff" stroke-width="3"/><path d="M214 232V174Q240 152 266 174V232Z" fill="#FFE8B8"/><path d="M240 164V232" stroke="#fff" stroke-width="3"/><path d="M124 232H356V240H124Z" fill="#D8DEDC"/></svg>`), g], (i, me) => { T.go(i, me); if (me) sur(349); }]; });

  const nf = B.notes('sha-patthar-sec', 'Touch a stone', (q, i) => h('i', { class: `sha-patthar p${i % 4}`, 'aria-hidden': 'true' }, ring(), h('i', { class: 'is-patthar' })), (b, i) => { again(b, 'is-chali'); sur([392, 349, 440, 330][i % 4]); });
  P.rest();

  const rs = B.sec('rsvp', 'sha-naam-sec'); if (rs) { const nm = h('b', { text: 'Your name' }), set = q => { nm.textContent = q; nm.style.setProperty('--n', String(Math.max(6, [...q].length))); }; set('Your name'); P.reply(rs, { hint: 'Touch the card to write to the family', cls: 'sha-naam', art: [h('i', { class: 'is-card' }), nm, h('i', { class: 'is-phool' })], yes: q => { set(q); sur(392); } }); }

  const cl = B.last('sha-lau-sec', 'A moment of quiet', say => { let k = 0; const KE = ['We are glad you came', 'Stay as long as you like', 'A moment of quiet'], b = h('button', { type: 'button', class: 'sha-lau', 'aria-label': 'Sit with the candle', onclick: () => { again(b, 'is-roshan'); sur([330, 392, 349][k % 3]); say(KE[k++ % 3]); } }, h('i', { class: 'is-ujala' }), h('i', { class: 'is-mombatti' }, h('i', { class: 'is-lau' }))); return b; });

  B.menu([['home', 'Beginning', cover], ['events', 'The morning', ev], ['photos', 'The family', gl], ['travel', 'Where we gather', vn], ['info', 'For those attending', nf], ['reply', 'Write to us', rs]], h('i', { class: 'sha-mb' }), () => sur(440));
}
