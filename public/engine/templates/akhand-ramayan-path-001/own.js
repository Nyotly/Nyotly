// Twenty-Four Hours — read one line, and it has begun. The Manas lies open; the guest runs a finger under the old chaupai the way a reader does, and each letter it passes turns from pale ink to vermilion.
// (Balkand, the chaupai "mangal bhavan amangal haari", Goswami Tulsidas, sixteenth century.) Below: the seven kands to turn, a letter on a manuscript page, the days in the wheel of twenty-four hours, the
// programme on loose pothi leaves, photographs in painted frames, a lantern that finds the way at night, tea for the readers, the guest's hour in the register, and tulsi for the book.
import { party, h, svg, clamp, timeOf } from '../../party-kit/party.js';
import { again, bits, box, curve, glide, hold, pics, trail, words } from '../../party-kit/bits.js';
import { ownOpening } from '../../openings/shell.js';
const pic = pics('akhand-ramayan-path-001'), sync = { decoding: 'sync' };
const PAD = ['मंगल भवन अमंगल हारी।', 'द्रवउ सो दसरथ अजिर बिहारी॥'];
const panna = (n = 0) => h('i', { class: 'rp-panna', 'aria-hidden': 'true' }, h('i', { class: 'is-bel' }), h('i', { class: 'is-chaupai' }, ...PAD.map((t, i) => h('i', { class: 'is-pankti', style: `--p:${n}` }, h('span', { lang: 'hi', text: t }), h('span', { class: 'is-lal', lang: 'hi', text: t }), h('i', { class: 'is-rekha' })))));

export const opening = args => ownOpening(args, 'pr', s => {
  const W = words(s, args), A = panna(), J = h('i', { class: 'pr-jyot' }, pic('jyot', '', sync)), K = h('i', { class: 'pr-kitab' }, pic('kitab', '', sync)), U = h('i', { class: 'pr-ungli' }), b = box(s, J, K, A, U); s.stage.prepend(h('i', { class: 'rp-bhoomi', 'aria-hidden': 'true' })); const L = [...A.querySelectorAll('.is-pankti')], Y = [372, 442], X0 = 58, X1 = 342; let line = 0, p = 0, done = false, busy = false;
  const at = () => { U.style.left = `${(X0 + (X1 - X0) * p) / 4}%`; U.style.top = `${(Y[line] + 30) / 8.2}%`; };
  const read = v => { p = Math.max(p, clamp(v)); L[line].style.setProperty('--p', p.toFixed(3)); at(); if (p >= .985) { L[line].style.setProperty('--p', '1'); navigator.vibrate?.(12); if (line === 0) { line = 1; p = 0; at(); s.prompt('And the second line'); } else if (!done) { done = true; s.set('is-padha'); navigator.vibrate?.([12, 60, 22]); s.after(1300, W.show); s.after(6800, () => s.leave(1100)); } } };
  const run = () => { if (busy || done) return; busy = true; const l = line; glide(window, p, 1, 1700 * (1 - p) + 200, v => { if (line === l && !done) read(v); if (v >= .999) busy = false; }); };
  const auto = () => { s.begin(); if (s.still) { read(1); read(1); return; } run(); s.after(2300, () => { busy = false; run(); }); }; at(); if (s.still) return { auto };
  hold(s, b, { move: (X, y, dx) => { if (busy || done) return; const t = (X - X0) / (X1 - X0); if (dx > 0 && t > p - .06 && t < p + .3) read(t); }, up: mv => { if (mv < 12) run(); } });
  return { auto };
});

const KAND = ['बालकाण्ड', 'अयोध्याकाण्ड', 'अरण्यकाण्ड', 'किष्किन्धाकाण्ड', 'सुन्दरकाण्ड', 'लंकाकाण्ड', 'उत्तरकाण्ड'], KAND_EN = ['Balkand', 'Ayodhyakand', 'Aranyakand', 'Kishkindhakand', 'Sundarkand', 'Lankakand', 'Uttarkand'];

export function page(root, ctx) {
  const P = party(root, ctx, 'rp'), { c, win, still } = P, B = bits(P, root, ctx), Z = P.synth(), manjira = (n = 1) => { for (let i = 0; i < n; i++) { Z.note(3200, { d: .5, g: .02, type: 'sine', at: i * .3 }); Z.note(4300, { d: .4, g: .013, type: 'sine', at: i * .3 }); } }, patta = () => { Z.hiss({ d: .3, g: .07, hz: 2400, type: 'bandpass' }); };
  const nm = h('b', { lang: 'hi', text: KAND[0] }), leaf = h('i', { class: 'is-palat' }), scene = h('i', { class: 'rp-manch', 'aria-hidden': 'true' }, h('i', { class: 'pr-jyot' }, pic('jyot')), h('i', { class: 'pr-jyot is-dui' }, pic('jyot')), h('i', { class: 'pr-kitab' }, pic('kitab'), leaf), h('i', { class: 'is-patti' }, nm)), cover = B.cover('Turn the page', [h('i', { class: 'rp-bhoomi', 'aria-hidden': 'true' }), scene], n => { const k = n % 7; nm.textContent = KAND[k]; again(cover, 'is-palta'); patta(); B.buzz(8); return k ? `${KAND_EN[k]}. Turn again` : 'And from the first page again'; });

  const inv = B.sec('invite', 'is-pothi'); if (inv) { const card = inv.querySelector('.invite-card'); if (card) { const w = h('div', { class: 'rp-prishth' }, ...['b1', 'b2', 'b3', 'b4'].map(k => h('i', { class: `is-kinar ${k}`, 'aria-hidden': 'true' })), h('i', { class: 'is-suraj', 'aria-hidden': 'true' }, pic('suraj')), card); P.fill(inv, w); P.seen(w, 'is-likha', .12); } }

  const num = h('b'), chakra = h('button', { type: 'button', class: 'rp-chakra', 'aria-label': 'Turn the wheel of hours', onclick: () => { again(chakra, 'is-ghooma'); for (let i = 0; i < 8; i++) Z.note(900, { d: .04, g: .05, type: 'triangle', at: i * i * .03 }); B.buzz([4, 40, 4, 60, 4, 90, 8]); } }, h('i', { class: 'is-pahiya' }, pic('pahar')), h('i', { class: 'is-kaanta' }), num);
  B.count('is-pahar', d => { num.textContent = d; num.style.setProperty('--n', String(Math.max(2, String(d).length))); }, chakra, { hint: 'Turn the hours', today: 'The path begins today' });

  const ev = B.events('is-panne', (e, i, li) => [h('i', { class: 'is-neeche', 'aria-hidden': 'true' }), h('div', { class: 'is-patra' }, h('button', { type: 'button', class: 'rp-dora', 'aria-label': `Lift the leaf of ${e.name}`, onclick: () => { again(li, 'is-utha'); patta(); B.buzz(6); } }, h('b', { text: timeOf(e.at) })), h('h3', { text: e.name }), B.own(e), P.facts(e), P.act(e))], 'is-utha');

  const gl = B.photos('is-chitra', (q, i, img) => [h('span', {}, h('i', { class: 'is-kapad', 'aria-hidden': 'true' }), img, h('i', { class: 'is-mehrab', 'aria-hidden': 'true' })), q.caption ? h('p', { text: q.caption }) : null], 'is-khula');

  const vn = B.way('is-lalten', 'Where we read', W => { const H = [284, 206], R = [curve([30, 40], [190, 10], [330, 100], H), curve([28, 180], [110, 240], [200, 150], H), curve([44, 296], [150, 316], [250, 280], H), curve([372, 44], [360, 100], [330, 150], H), curve([372, 296], [380, 250], [330, 230], H)], map = h('i', { class: 'is-naksha' }), lamp = h('i', { class: 'rp-lalten' }), T = trail(win, still, W, R, (x, y) => { map.style.setProperty('--x', `${x / 4}%`); map.style.setProperty('--y', `${y / 3.2}%`); lamp.style.left = `${x / 4}%`; lamp.style.top = `${y / 3.2}%`; }, 11);
    map.append(svg(`<svg viewBox="0 0 400 320" aria-hidden="true"><rect width="400" height="320" fill="#EED9A6"/><path d="M0 0H60Q90 120 40 210T70 320H0Z" fill="#6FA0A8"/><g fill="#B5561F" stroke="#1E1410" stroke-width="1.4">${[[110, 70], [170, 96], [226, 40], [120, 200], [180, 236], [340, 60], [352, 236], [300, 292]].map(([x, y]) => `<path d="M${x} ${y}h34v24h-34ZM${x - 4} ${y}l21 -16l21 16Z"/>`).join('')}</g><g fill="#3E7A3A">${[[96, 140], [250, 110], [330, 120], [90, 270], [230, 300]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="13"/>`).join('')}</g>${T.used.map(i => `<path d="${T.d(i)}" fill="none" stroke="#FBF0CF" stroke-width="18" stroke-linecap="round"/><path d="${T.d(i)}" fill="none" stroke="#A8261A" stroke-width="2.2" stroke-dasharray="7 7"/>`).join('')}<g transform="translate(284 186)" stroke="#1E1410" stroke-width="1.6"><path d="M-32 28V-6H32V28Z" fill="#FBF0CF"/><path d="M-42 -4L0 -32L42 -4Z" fill="#A8261A"/><path d="M-9 28V8Q0 -2 9 8V28Z" fill="#D98B22"/></g></svg>`));
    return [[map, lamp], (i, me) => { T.go(i, me); if (me) manjira(4); }]; });

  const nf = B.notes('is-chai', 'Lift a glass of tea', () => h('i', { class: 'is-gilas', 'aria-hidden': 'true' }, h('i', { class: 'is-bhaap' }, h('i'), h('i')), h('i', { class: 'is-kaanch' })), () => { Z.note(1650, { d: .2, g: .05, type: 'sine' }); });
  P.rest();

  const rs = B.sec('rsvp', 'is-bahi'); if (rs) { const nmr = h('b', { text: 'Your name' }), set = n => { nmr.textContent = n; nmr.style.setProperty('--n', String(Math.max(6, [...n].length))); }; set('Your name'); P.reply(rs, { hint: 'Touch the register to answer', cls: 'rp-bahi', art: [h('i', { class: 'is-jild' }), h('i', { class: 'is-ghante' }, ...['1', '2', '3', '4', '5'].map((t, i) => h('i', { class: i === 2 ? 'is-mera' : '' }, h('span', { text: `${t} AM` }), i === 2 ? nmr : h('i', { class: 'is-koi', style: `width:${[46, 38, 0, 52, 41][i]}%` })))), h('i', { class: 'is-kalam' })], yes: n => { set(n); Z.hiss({ d: 1.1, g: .05, hz: 3400 }); win.setTimeout(() => manjira(3), 1200); B.buzz([4, 60, 4, 60, 4, 60, 10]); } }); }

  const cl = B.last('is-tulsi', 'Lay a tulsi leaf by the book', say => { let n = 0; const N = 9, L = Array.from({ length: N }, (_, i) => h('i', { class: 'is-dal', style: `left:${12 + (i * 37) % 76}%;bottom:${4 + (i * 23) % 26}px;--r:${(i * 67) % 160 - 80}deg` })), b = h('button', { type: 'button', class: 'rp-arpan', 'aria-label': 'Lay a tulsi leaf', onclick: () => { if (n === N) { n = 0; L.forEach(e => e.classList.remove('is-rakha')); b.classList.remove('is-poora'); say('Lay a tulsi leaf by the book'); return; } L[n].classList.add('is-rakha'); n++; B.buzz(5); Z.note(780 + n * 30, { d: .3, g: .03, type: 'sine' }); if (n === N) { b.classList.add('is-poora'); say('सियावर रामचन्द्र की जय'); manjira(5); } else say(n === 1 ? 'One leaf' : `${n} leaves`); } }, h('i', { class: 'pr-kitab' }, pic('kitab')), ...L); return b; });

  B.menu([['home', 'The book', cover], ['events', 'Noon to noon', ev], ['photos', 'Photos', gl], ['travel', 'Where we read', vn], ['info', 'Kindly note', nf], ['reply', 'Your hour', rs]], pic('suraj'), () => manjira());
}
