// Hats Off — a graduate's cardboard model, still flat on the table. The guest pulls it up, the storeys rise one out of the other, and the cap lands on the terrace.
// Below: the house at sunset with lights to switch on, a blueprint that unfolds, the days cut out of card on a cutting mat, samosas, paper caps and biryani, photographs under masking tape,
// a pair of dividers that walks the way, studio tools for the notes, a card nameplate with the guest's own name, and paper caps to throw.
import { party, h, svg as likha, clamp, timeOf } from '../../party-kit/party.js';
import { paint } from '../../party-kit/paint.js';
import CHITRA from './paint.js';
import { again, bits, box, curve, hold, trail, words } from '../../party-kit/bits.js';
import { loop, ownOpening } from '../../openings/shell.js';

const svg = paint(likha, CHITRA);
export const opening = args => ownOpening(args, 'gmo', s => {
  const W = words(s, args), ghar = h('i', { class: 'gmo-ghar' }, ...[0, 1, 2].map(i => h('i', { class: `is-manzil m${i}`, style: `--i:${i}` })), h('i', { class: 'is-chhat' })), tp = h('i', { class: 'gmo-topi' }), b = box(s, h('i', { class: 'gmo-chatai' }), ghar, tp); s.stage.prepend(h('i', { class: 'gmo-mez' }));
  let k = 0, g = 0, auto = false, done = false, fl = 0; const TX = ['', 'First year', 'Second year', 'Nearly there'], lay = () => b.style.setProperty('--k', k.toFixed(3));
  const khada = () => { if (done) return; done = true; g = 1; s.prompt(''); navigator.vibrate?.([14, 60, 14, 60, 30]); s.set('is-khada'); s.after(900, W.show); s.after(6300, () => s.leave(1000)); }, go = () => { s.begin(); if (s.still) { k = 1; lay(); return khada(); } auto = true; };
  lay(); if (s.still) return { auto: go };
  loop(s, dt => { if (auto && !done) g = Math.min(1, g + dt / 1700); k += (g - k) * Math.min(1, dt / 80); const f = Math.min(3, k * 3.4 | 0); if (f > fl && !done) { fl = f; navigator.vibrate?.(14); s.prompt(TX[f]); } lay(); if (k > .95 && !done) khada(); });
  hold(s, b, { down: () => { auto = false; }, move: (x, y, dx, dy) => { if (!done) g = clamp(g - dy / 280, 0, 1); }, up: mv => { if (!done && mv < 12) go(); } });
  return { auto: go };
});

export function page(root, ctx) {
  const P = party(root, ctx, 'gma'), { c, win, still } = P, B = bits(P, root, ctx), Z = P.synth(), click = (at = 0) => Z.hiss({ d: .03, g: .3, hz: 2600, type: 'bandpass', at }), up = () => [523, 659, 784, 1047].forEach((f, i) => Z.note(f, { d: .22, g: .11, type: 'triangle', at: i * .08 }));
  const KE = ['The samosas are on the ground floor', 'Somebody is dancing already', 'The terrace is ready', 'Hats off'], mz = [0, 1, 2].map(i => h('i', { class: `is-manzil m${i}`, style: `--i:${i}` }, h('i'))), tp = h('i', { class: 'is-topi' }); let n = 0; const cover = B.cover('Switch on a light', [h('i', { class: 'gma-shaam', 'aria-hidden': 'true' }), h('i', { class: 'gma-manch', 'aria-hidden': 'true' }, ...mz, h('i', { class: 'is-chhat' }, ...[0, 1, 2, 3, 4, 5].map(i => h('u', { style: `--i:${i}` }))), tp)], () => { const k = n++ % 4; if (k === 0) mz.forEach(e => e.classList.remove('is-jala')); mz[k]?.classList.add('is-jala'); if (k === 3) { again(tp, 'is-uchhla'); up(); } else click(); B.buzz(k === 3 ? [10, 80, 10, 80, 30] : 10); return KE[k]; });

  const inv = B.sec('invite', 'gma-naksha-sec'); if (inv) { const card = inv.querySelector('.invite-card'); if (card) { const w = h('div', { class: 'gma-naksha' }, card, h('i', { class: 'is-moda a', 'aria-hidden': 'true' }), h('i', { class: 'is-moda b', 'aria-hidden': 'true' })); P.fill(inv, w); P.seen(w, 'is-khula', .15); } }

  const gt = h('button', { type: 'button', class: 'gma-kata', 'aria-label': 'Cut the numbers out again', onclick: () => { again(gt, 'is-gira'); [0, .14, .28].forEach(click); B.buzz([10, 120, 10, 120, 10]); } }); B.count('gma-kata-sec', d => { gt.replaceChildren(...String(d).split('').map((q, i) => h('b', { style: `--i:${i};--r:${[-5, 4, -3, 6][i % 4]}deg`, text: q }))); gt.style.setProperty('--n', String(Math.max(2, String(d).length))); }, gt, { hint: 'Cut by hand. Mind the glue', today: 'It is tonight' });

  const RS = ['samosa', 'topi', 'biryani'], ev = B.events('gma-sham-sec', (e, i, li) => [h('button', { type: 'button', class: `gma-cheez r-${RS[i % 3]}`, 'aria-label': `Have a look: ${e.name}`, onclick: () => { again(li, 'is-chhua'); [() => Z.hiss({ d: .9, g: .1, hz: 5400, type: 'highpass' }), up, () => [0, .1].forEach(t => Z.note(620, { d: .18, g: .14, type: 'triangle', to: 520, at: t }))][i % 3](); B.buzz([10, 60, 10]); } }, h('i')), h('div', { class: 'gma-likha' }, h('b', { text: timeOf(e.at) }), h('h3', { text: e.name }), B.own(e), P.facts(e), P.act(e))], 'is-chhua');

  const gl = B.photos('gma-tape-sec', (q, i, img) => [h('span', { class: 'is-photo' }, img, h('i', { class: 'is-tape a', 'aria-hidden': 'true' }), h('i', { class: 'is-tape b', 'aria-hidden': 'true' })), q.caption ? h('p', { text: q.caption }) : null], 'is-chipka');

  const vn = B.way('gma-raah-sec', 'The party house', W => { const H = [250, 246], R = [curve([-20, 316], [60, 330], [150, 276], H, 14), curve([420, 316], [370, 330], [330, 276], H, 14), curve([-20, 60], [60, 60], [120, 200], H, 14), curve([420, 60], [380, 80], [360, 200], H, 14)], g = h('i', { class: 'gma-parkaar' }); let q = 0; const T = trail(win, still, W, R, (x, y) => { g.style.left = `${x / 4}%`; g.style.top = `${y / 3.4}%`; const w = Math.floor((x + y) / 26); if (w !== q) { q = w; g.classList.toggle('is-ulta'); } }, 7);
    return [[svg(`<svg viewBox="0 0 400 340" aria-hidden="true"><rect width="400" height="340" rx="4" fill="#24407A"/><path d="${Array.from({ length: 19 }, (_, i) => `M${20 + i * 20} 0V340`).join('')}${Array.from({ length: 16 }, (_, i) => `M0 ${20 + i * 20}H400`).join('')}" stroke="#fff" stroke-opacity=".13" stroke-width="1"/><g class="is-raah">${T.used.map(i => `<path d="${T.d(i)}" fill="none" stroke="#FFC857" stroke-width="3" stroke-dasharray="9 9" stroke-linecap="round"/>`).join('')}</g><g fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"><path d="M160 236V104H340V236ZM160 148H340M160 192H340M150 104H350M176 104V82M208 104V82M240 104V82M272 104V82M304 104V82M330 104V82M168 84H338"/><path d="M180 114H206V138H180ZM222 114H248V138H222ZM294 114H320V138H294ZM180 158H206V182H180ZM264 158H290V182H264ZM304 158H330V182H304ZM180 202H206V226H180ZM296 202H322V226H296ZM234 236V202H268V236M268 236A34 34 0 0 1 234 202"/><path d="M362 104V236M357 104H367M357 236H367M160 252H340M160 247V257M340 247V257" stroke-width="1.800"/><circle cx="84" cy="186" r="26"/><path d="M84 212V240M66 176L84 200L104 172M40 300H90M65 288V312" stroke-width="2.200"/></g></svg>`), g], (i, me) => { T.go(i, me); if (me) [0, .16, .32, .48].forEach(click); }]; });

  const NS = ['guniya', 'gond', 'cutter', 'naksha'], nf = B.notes('gma-auzaar-sec', 'Borrow something', (q, i) => h('i', { class: `gma-auzaar s-${NS[i % 4]}`, 'aria-hidden': 'true' }, h('i')), (b, i) => { again(b, 'is-utha'); click(); Z.note([520, 390, 660, 460][i % 4], { d: .14, g: .12, type: 'triangle', at: .04 }); });
  P.rest();

  const rs = B.sec('rsvp', 'gma-takhti-sec'); if (rs) { const nm = h('b', { text: 'Your name' }), set = q => { nm.textContent = q; nm.style.setProperty('--n', String(Math.max(6, [...q].length))); }; set('Your name'); P.reply(rs, { hint: 'We are cutting out the names. Touch it to answer', cls: 'gma-takhti', art: [h('i', { class: 'is-gatta' }), nm, h('i', { class: 'is-blade' })], yes: q => { set(q); [0, .2, .4, .6].forEach(t => Z.hiss({ d: .14, g: .2, hz: 3600, type: 'bandpass', at: t })); B.buzz([8, 120, 8, 120, 8, 120, 16]); } }); }

  const cl = B.last('gma-udao-sec', 'On three. One, two', say => { let k = 0; const KE = ['Higher', 'That one was yours', 'Mind the lamp', 'Again. All of us'], b = h('button', { type: 'button', class: 'gma-udao', 'aria-label': 'Throw the caps', onclick: () => { again(b, 'is-uda'); up(); B.buzz([10, 80, 30]); say(KE[k++ % 4]); } }, ...Array.from({ length: 5 }, (_, i) => h('i', { style: `--i:${i};--x:${[-104, -54, 0, 54, 104][i]}px;--u:${[-150, -205, -240, -190, -160][i]}px;--r:${[-300, 220, 380, -240, 320][i]}deg;--h:${[0, 130, 0, 190, 40][i]}deg` }))); return b; });

  B.menu([['home', 'The model', cover], ['events', 'The evening', ev], ['photos', 'The jury', gl], ['travel', 'The party house', vn], ['info', 'Studio tools', nf], ['reply', 'Your nameplate', rs]], h('i', { class: 'gma-mb' }), () => click());
}
