// Ring Round the Garbo — tran taali. The ground is seen from above, the garbo already lit in the middle. The guest claps three times, and with each clap a ring of dancers comes in from the dark and starts to
// turn, anticlockwise, the way garba is danced. Below: rings to hurry along, a letter in a stitched and mirrored border, the days shining through the garbo, cards under small torans, photographs in round
// mirrors, a dancer who twirls along the lanes, ghungroo for the notes, the guest's name sewn in thread, and a chaniya to spin.
import { party, h, svg, clamp, timeOf } from '../../party-kit/party.js';
import { again, bits, box, curve, hold, pics, trail, words } from '../../party-kit/bits.js';
import { ownOpening } from '../../openings/shell.js';
const pic = pics('garba-001'), TC = ['#E3126E', '#FFC928', '#0FA39A', '#6A22B0', '#F26A1B'];
const RG = [[6, 25], [10, 40.5], [15, 56]], gher = () => h('i', { class: 'gq-gher', 'aria-hidden': 'true' }, RG.map(([n, r], k) => h('i', { class: `is-g g${k}` }, h('i', { class: 'is-ghoom' }, Array.from({ length: n }, (_, i) => { const a = i / n * 360; return h('i', { style: `--a:${a.toFixed(1)}deg;--r:${r}cqw` }, h('i', { class: 'is-jhuk', style: `--w:${i % 2 * -.3}s` }, pic(`ghaghra${(i + k * 2) % 7}`))); })))), pic('garbo', 'gq-garbo'));

export const opening = args => ownOpening(args, 'qg', s => {
  const W = words(s, args), G = gher(), wave = h('i', { class: 'qg-tarang' }), b = box(s, G, wave); s.stage.prepend(h('i', { class: 'gq-chowk', 'aria-hidden': 'true' })); let n = 0, busy = false, done = false;
  const clap = (x = 200, y = 480) => { if (done || busy) return; n++; busy = true; s.after(420, () => { busy = false; }); wave.style.left = `${x / 4}%`; wave.style.top = `${y / 8.2}%`; again(wave, 'is-taali'); s.set(`is-t${n}`); navigator.vibrate?.(n === 3 ? [16, 60, 16, 60, 30] : 18); s.prompt(['And two', 'And three', 'Garba!'][n - 1]); if (n === 3) { done = true; s.after(1700, W.show); s.after(6400, () => s.leave(1100)); } };
  const all = () => { s.begin(); if (s.still) { s.set('is-t1'); s.set('is-t2'); n = 2; busy = false; clap(); return; } clap(); if (!done) s.after(760, all); };
  if (s.still) return { auto: all };
  hold(s, b, { down: (x, y) => clap(x, y), up: () => {} }); return { auto: all };
});

export function page(root, ctx) {
  const P = party(root, ctx, 'gq'), { c, win, still } = P, B = bits(P, root, ctx), Z = P.synth(), taali = (at = 0, g = .22) => { Z.hiss({ d: .06, g, hz: 1500, type: 'bandpass', at }); Z.hiss({ d: .04, g: g * .7, hz: 2600, type: 'bandpass', at: at + .012 }); }, ghungroo = (at = 0) => [0, .03, .07, .1].forEach((t, i) => Z.note(3600 + i * 420, { d: .12, g: .025, type: 'triangle', at: at + t }));
  const G = gher(), cover = B.cover('Clap with them', [h('i', { class: 'gq-chowk', 'aria-hidden': 'true' }), h('i', { class: 'gq-kendra', 'aria-hidden': 'true' }, G)], n => { again(G, 'is-taali'); [0, .42, .84].forEach(t => { taali(t); ghungroo(t + .06); }); B.buzz([12, 400, 12, 400, 12]); return ['Tran taali', 'And again, together', 'Now a little faster', 'Everybody in'][(n - 1) % 4]; });

  const inv = B.sec('invite', 'is-bharat'); if (inv) { const card = inv.querySelector('.invite-card'); if (card) { const ab = (x, y, i) => h('i', { class: 'is-abhla', style: `left:${x}%;top:${y}%;--w:${i * 90}ms` }, pic('abhla')), w = h('div', { class: 'gq-bharat' }, h('i', { class: 'is-tanka', 'aria-hidden': 'true' }), [[0, 0], [50, 0], [100, 0], [0, 33], [100, 33], [0, 66], [100, 66], [0, 100], [50, 100], [100, 100]].map((q, i) => ab(...q, i)), card); P.fill(inv, w); P.seen(w, 'is-siya', .15); } }

  const num = h('b'), diyo = h('button', { type: 'button', class: 'gq-matki', 'aria-label': 'Turn the garbo', onclick: () => { again(diyo, 'is-ghumi'); ghungroo(); ghungroo(.3); B.buzz(8); } }, h('i', { class: 'is-kiran' }), h('i', { class: 'is-matka' }, h('i', { class: 'is-chhed' }), num), h('i', { class: 'is-lau' }));
  B.count('is-garbo', d => { num.textContent = d; num.style.setProperty('--n', String(Math.max(2, String(d).length))); }, diyo, { hint: 'Turn the garbo', today: 'Tonight we dance' });

  const ev = B.events('is-toran', (e, i, li) => [h('button', { type: 'button', class: 'gq-toran', 'aria-label': `Swing the toran over ${e.name}`, onclick: () => { again(li, 'is-hila'); ghungroo(); ghungroo(.14); } }, pic('toran')), h('b', { class: 'is-samay', text: timeOf(e.at) }), h('h3', { text: e.name }), B.own(e), P.facts(e), P.act(e)], 'is-hila');

  const gl = B.photos('is-aarsi', (q, i, img) => [h('span', { style: `--c:${TC[i % 5]};--d:${TC[(i + 1) % 5]}` }, img, h('i', { class: 'is-chamak', 'aria-hidden': 'true' })), q.caption ? h('p', { text: q.caption }) : null], 'is-jhilmil');

  const vn = B.way('is-sheri', 'The ground', W => { const H = [200, 206], R = [curve([42, 50], [160, 60], [60, 200], H), curve([358, 50], [240, 60], [340, 200], H), curve([42, 282], [150, 300], [70, 206], H), curve([358, 282], [250, 300], [330, 206], H), curve([200, 32], [130, 80], [250, 130], H)], me2 = h('i', { class: 'gq-naachi' }, pic('ghaghra0')), T = trail(win, still, W, R, (x, y) => { me2.style.left = `${x / 4}%`; me2.style.top = `${y / 3.2}%`; me2.firstChild.style.transform = `rotate(${(x * 5 + y * 5).toFixed(0)}deg)`; }, 9);
    return [[svg(`<svg viewBox="0 0 400 320" aria-hidden="true"><rect width="400" height="320" rx="20" fill="#0B7F79"/>${T.used.map(i => `<path d="${T.d(i)}" fill="none" stroke="#FFF3D6" stroke-width="36" stroke-linecap="round"/>`).join('')}${T.used.map(i => `<path d="${T.d(i)}" fill="none" stroke="#E3126E" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round"/>`).join('')}<circle cx="200" cy="206" r="54" fill="#7E0D55" stroke="#FFC928" stroke-width="6"/><circle cx="200" cy="206" r="40" fill="none" stroke="#FFF3D6" stroke-width="4" stroke-dasharray="1 10" stroke-linecap="round"/></svg>`), h('i', { class: 'gq-ghar' }, pic('garbo')), me2], (i, me) => { T.go(i, me); if (me && !still) for (let q = 0; q < 8; q++) ghungroo(q * .24); }]; });

  const nf = B.notes('is-ghungroo', 'Shake the ghungroo', (q, i) => h('i', { class: 'is-payal', 'aria-hidden': 'true', style: `--c:${TC[(i + 2) % 5]}` }, Array.from({ length: 12 }, (_, k) => h('i', { style: `--a:${k * 30}deg` }))), () => { ghungroo(); ghungroo(.12); ghungroo(.24); });
  P.rest();

  const rs = B.sec('rsvp', 'is-silai'); if (rs) { const nm = h('b', { text: 'Your name' }), set = n => { nm.textContent = n; nm.style.setProperty('--n', String(Math.max(6, [...n].length))); }; set('Your name'); P.reply(rs, { hint: 'Touch the cloth to answer', cls: 'gq-rumal', art: [h('i', { class: 'is-kapdu' }), [[6, 12], [94, 12], [6, 88], [94, 88], [50, 7], [50, 93]].map(([x, y], i) => h('i', { class: 'is-abhla', style: `left:${x}%;top:${y}%;--w:${i * 80}ms` }, pic('abhla'))), h('i', { class: 'is-naam' }, nm, h('i', { class: 'is-soy' }))].flat(), yes: n => { set(n); for (let i = 0; i < 9; i++) Z.hiss({ d: .05, g: .06, hz: 4200, at: i * .13 }); taali(1.4); taali(1.8); taali(2.2); } }); }

  const cl = B.last('is-chakkar', 'Spin the chaniya', say => { let a = 0, v = 0, n = 0, run = 0, best = 0; const g = h('i', { class: 'is-ghaghro' }, pic('ghaghra1')), b = h('button', { type: 'button', class: 'gq-chakkar', 'aria-label': 'Spin the chaniya', onclick: () => { ghungroo(); B.buzz(8); if (still) { n++; say(`${n} ${n === 1 ? 'turn' : 'turns'}`); return; } v = Math.min(26, v + 7.5); if (!run) { a = 0; run = win.requestAnimationFrame(go); } } }, g); const go = () => { a += v; v *= .985; g.style.transform = `translate(-50%, -50%) rotate(${-a}deg) scale(${(1 + v * .014).toFixed(3)})`; const t = Math.floor(a / 360); if (t !== n) { n = t; if (n) say(n >= 20 ? `${n} turns. Somebody hold her hand` : `${n} ${n === 1 ? 'turn' : 'turns'}`); } if (v > .25 && root.isConnected) run = win.requestAnimationFrame(go); else { run = 0; best = Math.max(best, n); if (n) say(`${n} turns${n === best && n > 3 ? ', your best' : ''}. Spin again`); n = 0; } }; return b; });

  B.menu([['home', 'The circle', cover], ['events', 'The night', ev], ['photos', 'Photos', gl], ['travel', 'The ground', vn], ['info', 'Come ready', nf], ['reply', 'Reply', rs]], pic('garbo-side'), () => ghungroo());
}
