// Kosi aur Soop — five canes, one canopy. After the evening arghya the family stands five sugarcanes together over the clay elephant and its lamp. The guest lifts them, one stroke each; at the last the yellow
// cloth ties itself at the top and the lamps light. Below: lamps to light round the kosi, a letter on a geru wall with fish going round it, the days in a painted sun, the four days up one long cane, photographs
// in bamboo soops, a small procession with the daura, fruit hung from the canes for the notes, the name on a gamchha, and a soop to fill.
import { party, h, svg, clamp, timeOf } from '../../party-kit/party.js';
import { again, bits, box, curve, glide, hold, pics, trail, words } from '../../party-kit/bits.js';
import { ownOpening } from '../../openings/shell.js';
const pic = pics('chhath-puja-001'), sync = { decoding: 'sync' };
// foot x, foot y, lean when standing, where it lies before, size
const GANNA = [[66, 704, 17, -96, .96], [334, 704, -17, 96, .96], [128, 676, 9.4, -101, .92], [272, 676, -9.4, 101, .92], [200, 664, 0, 88, .9]];
const diya = (cls = '', st) => h('i', { class: `kq-diya ${cls}`, style: st }, h('i'));
const KOSI = [[86, 742], [314, 742], [128, 766], [272, 766], [172, 780], [228, 780], [104, 716], [296, 716], [200, 792], [58, 768], [342, 768], [150, 796]];
const kosi = up => h('i', { class: `kq-kosi ${up ? 'is-bandha' : ''}`, 'aria-hidden': 'true' }, h('i', { class: 'is-aripan' }), ...GANNA.map(([x, y, a, b, k]) => h('i', { class: 'kq-ganna', style: `left:${x / 4}%;top:${y / 8.2}%;--k:${k};--a:${up ? a : b}deg` }, pic('ganna', '', sync))), h('i', { class: 'kq-kapda' }, h('i'), h('i'), h('i')), h('i', { class: 'kq-hathi' }, pic('hathi', '', sync)), ...KOSI.map(([x, y], i) => diya('', `left:${x / 4}%;top:${y / 8.2}%;--w:${i * 90}ms`)));

export const opening = args => ownOpening(args, 'qk', s => {
  const W = words(s, args), K = kosi(false), b = box(s, K), G = [...K.querySelectorAll('.kq-ganna')]; s.stage.prepend(h('i', { class: 'kq-raat', 'aria-hidden': 'true' })); let q = 0, n = 0, done = false, busy = false;
  const SAY = ['Lift the first cane', 'And the second', 'The third', 'One more', 'The last one'], ease = v => v * v * (3 - 2 * v);
  const go = v => { q = Math.max(q, Math.min(5, v)); GANNA.forEach(([, , a, l], i) => { const t = ease(clamp(q - i)); G[i].style.setProperty('--a', `${(l + (a - l) * t).toFixed(2)}deg`); }); const f = Math.floor(q + .001); if (f > n) { n = f; navigator.vibrate?.(14); if (n < 5) s.prompt(SAY[n]); } if (n >= 5 && !done) { done = true; K.classList.add('is-bandha'); navigator.vibrate?.([16, 80, 26]); s.after(1500, W.show); s.after(6600, () => s.leave(1100)); } };
  const run = to => { if (busy || done) return; busy = true; if (s.still) { go(5); busy = false; return; } glide(window, q, to, 620 * (to - q) + 120, v => { go(v); if (v >= to - .001) { busy = false; go(to); } }); };
  const auto = () => { s.begin(); run(5); }; if (s.still) return { auto };
  hold(s, b, { move: (X, Y, dx, dy) => { if (busy || done) return; const i = Math.floor(q + .001); if (dy < 0) go(Math.min(i + 1, q - dy / 190)); }, up: mv => { if (busy || done) return; if (mv < 12) run(Math.min(5, Math.floor(q + .001) + 1)); else if (q % 1 > .08) run(Math.ceil(q - .001)); } });
  return { auto };
});

const CHALE = '<svg viewBox="0 0 96 74" aria-hidden="true">' + [[16, '#E2471B', '#FFC24A'], [48, '#FFC24A', '#A3201A'], [79, '#1C5A60', '#FFEBCB']].map(([x, a, b], i) => `<g class="is-qadam" style="--w:${i * -.21}s"><g transform="translate(${x} 0)"><path d="M-5 56L-8 72M5 56L8 72" stroke="#4A1A0E" stroke-width="4" stroke-linecap="round"/><path d="M-9 60Q-11 38 0 34Q11 38 9 60Z" fill="${a}"/><path d="M-9 57Q0 61 9 57V60H-9Z" fill="${b}"/><circle cy="26" r="7.5" fill="#8A4A2A"/><path d="M-8 26Q-8 17 0 17Q8 17 8 26Q4 20 0 20Q-4 20 -8 26Z" fill="${i === 1 ? '#2A0E08' : a}"/>${i === 1 ? '<path d="M-14 8H14L10 18H-10Z" fill="#E5B45E" stroke="#8A4B16" stroke-width="1.5"/><path d="M-13 8Q0 -4 13 8Z" fill="#FFC24A"/><path d="M-7 36L-11 14M7 36L11 14" stroke="#8A4A2A" stroke-width="3.4" stroke-linecap="round"/>' : `<path d="M7 40L13 32V6" fill="none" stroke="#7FA63A" stroke-width="2.6"/><path d="M13 8Q7 0 4 4M13 8Q19 0 22 4M13 8V0" fill="none" stroke="#4F8A34" stroke-width="2"/>`}</g></g>`).join('') + '</svg>';

export function page(root, ctx) {
  const P = party(root, ctx, 'kq'), { c, win, still } = P, B = bits(P, root, ctx), Z = P.synth(), geet = L => L.forEach((f, i) => Z.note(f, { d: .55, g: .045, type: 'triangle', at: i * .24 })), thap = (f = 150) => Z.note(f, { d: .16, g: .16, type: 'triangle', to: 70 });
  const K = kosi(true), D = [...K.querySelectorAll('.kq-diya')], cover = (D.forEach(d => d.classList.add('is-jala')), B.cover('Light the lamps one by one', [h('i', { class: 'kq-raat', 'aria-hidden': 'true' }), h('i', { class: 'kq-manch', 'aria-hidden': 'true' }, K)], n => { const k = (n - 1) % 4 + 1; D.forEach((d, i) => { d.classList.toggle('is-jala', i < k * 3); }); geet([[392, 440], [440, 494], [494, 587], [587, 523, 440, 392]][k - 1]); B.buzz(8); return ['Three lamps. And three more', 'Half the kosi is lit', 'The last three', 'Chhathi Maiya ki jai'][k - 1]; }));

  const inv = B.sec('invite', 'is-bhitti'); if (inv) { const card = inv.querySelector('.invite-card'); if (card) { const w = h('div', { class: 'kq-bhitti' }, ...['m1', 'm2', 'm3', 'm4'].map(k => h('i', { class: `is-machhli ${k}`, 'aria-hidden': 'true' }, ...[0, 1, 2, 3].map(i => pic('machhli', '', { style: `--i:${i}` })))), card); P.fill(inv, w); P.seen(w, 'is-tair', .1); } }

  const num = h('b'), sun = h('button', { type: 'button', class: 'kq-suraj', 'aria-label': 'Turn the sun', onclick: () => { again(sun, 'is-ghooma'); geet([523, 587, 659]); B.buzz(8); } }, h('i', { class: 'is-surya' }, pic('surya')), num);
  B.count('is-suraj', d => { num.textContent = d; num.style.setProperty('--n', String(Math.max(2, String(d).length))); }, sun, { hint: 'Turn the sun', today: 'The evening arghya is today' });

  const ev = B.events('is-lambi', (e, i, li) => [h('button', { type: 'button', class: 'kq-gaanth', 'aria-label': `The leaves at ${e.name}`, onclick: () => { again(li, 'is-hila'); Z.hiss({ d: .4, g: .07, hz: 3400 }); } }, h('i', { class: 'is-patti p1' }), h('i', { class: 'is-patti p2' }), h('i', { class: 'is-patti p3' })), h('div', { class: 'is-din' }, h('b', { text: timeOf(e.at).replace(/\s/g, ' ') }), h('h3', { text: e.name }), B.own(e), P.facts(e), P.act(e))], 'is-ugi');

  const gl = B.photos('is-soopon', (q, i, img) => [h('span', {}, h('i', { class: 'is-bunai', 'aria-hidden': 'true' }), img, h('i', { class: 'is-kinar', 'aria-hidden': 'true' })), q.caption ? h('p', { text: q.caption }) : null], 'is-phatka');

  const vn = B.way('is-julus', 'The ghat', W => { const H = [318, 176], R = [curve([40, 44], [160, 10], [240, 80], H), curve([30, 150], [120, 220], [220, 120], H), curve([44, 290], [170, 310], [230, 210], H), curve([200, 26], [260, 30], [270, 110], H), curve([210, 296], [270, 300], [280, 220], H)], jl = h('i', { class: 'kq-julus' }, svg(CHALE)), T = trail(win, still, W, R, (x, y, side) => { jl.style.left = `${x / 4}%`; jl.style.top = `${y / 3.2}%`; jl.style.setProperty('--s', side < 0 ? '-1' : '1'); }, 11);
    return [[svg(`<svg viewBox="0 0 400 320" aria-hidden="true"><rect width="400" height="320" rx="14" fill="#FFC24A"/><path d="M340 0Q316 90 344 170T336 320H400V0Z" fill="#1C5A60"/><g fill="none" stroke="#7FC2C0" stroke-width="2.5" stroke-linecap="round">${[30, 84, 138, 206, 262, 300].map(y => `<path d="M360 ${y}Q370 ${y - 7} 380 ${y}T398 ${y}"/>`).join('')}</g><g stroke="#A63A1A" stroke-width="5"><path d="M322 150H350M320 162H354M319 174H356M319 186H356M320 198H354"/></g>${T.used.map(i => `<path d="${T.d(i)}" fill="none" stroke="#6E2416" stroke-width="17" stroke-linecap="round"/><path d="${T.d(i)}" fill="none" stroke="#FFEBCB" stroke-width="3" stroke-dasharray="1 9" stroke-linecap="round"/>`).join('')}</svg>`), jl], (i, me) => { T.go(i, me); if (me) { geet([392, 440, 494, 440]); jl.classList.add('is-chale'); win.setTimeout(() => jl.classList.remove('is-chale'), 4600); } }]; });

  const PHAL = ['kela', 'nariyal', 'nimbu', 'haldi'], nf = B.notes('is-latka', 'Swing the fruit', (q, i) => h('i', { class: 'is-dor', 'aria-hidden': 'true' }, pic(PHAL[i % 4])), () => { thap(220); Z.hiss({ d: .2, g: .04, hz: 3000 }); });
  P.rest();

  const rs = B.sec('rsvp', 'is-gamchha'); if (rs) { const nm = h('b', { text: 'Your name' }), set = n => { nm.textContent = n; nm.style.setProperty('--n', String(Math.max(6, [...n].length))); }; set('Your name'); P.reply(rs, { hint: 'Touch the gamchha to answer', cls: 'kq-gamchha', art: [h('i', { class: 'is-jhalar j1' }), h('i', { class: 'is-jhalar j2' }), nm], yes: n => { set(n); Z.hiss({ d: .3, g: .1, hz: 1200 }); geet([440, 494, 587, 659]); B.buzz([20, 40, 10]); } }); }

  const cl = B.last('is-bharo', 'Fill the soop with us', say => { const ITEM = ['kela', 'nariyal', 'nimbu', 'thekua', 'haldi'], SAY = ['Bananas, a whole hand', 'A coconut, tied with red', 'The big nimbu', 'Thekua, still warm', 'And green turmeric. The soop is full']; let n = 0; const T = ITEM.map(k => pic(k, `is-prasad s-${k}`)), b = h('button', { type: 'button', class: 'kq-soop', 'aria-label': 'Place the next offering', onclick: () => { if (n === 5) { n = 0; T.forEach(e => e.classList.remove('is-rakha')); b.classList.remove('is-poora'); say('Fill the soop with us'); return; } T[n].classList.add('is-rakha'); say(SAY[n]); n++; thap(120 + n * 24); B.buzz(12); if (n === 5) { b.classList.add('is-poora'); geet([392, 440, 494, 587, 494, 440]); } } }, h('i', { class: 'is-ujala' }), pic('soop-back', 'is-peeche'), ...T, pic('soop-front', 'is-aage')); return b; });

  B.menu([['home', 'The kosi', cover], ['events', 'Four days', ev], ['photos', 'Photos', gl], ['travel', 'The ghat', vn], ['info', 'Please remember', nf], ['reply', 'Reply', rs]], pic('surya'), () => geet([587, 659]));
}
