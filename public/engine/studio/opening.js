// NYOTLY Studio — the opening of an invitation made from scratch: envelope, wax seal, curtain, doors or scroll, in the document's colours.
// Contract of every NYOTLY opening: the names are not shown before it opens, music may start only in this same tap, Skip and Escape
// work, and people who prefer reduced motion get the invitation at once after the tap.
import { h } from '../render.js';
import { contrast, hexOf } from './model.js';

const HINT = { envelope: 'Tap the seal to open', seal: 'Press the seal', curtain: 'Tap to raise the curtain', doors: 'Tap to open the doors', scroll: 'Tap to unroll' };
export async function mountStudioOpening({ music, content, host = document.body }) {
  const doc = content.studio.doc, op = doc.open; if (!op || op.t === 'none') return;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, c = hexOf(op.c, doc.pal) || doc.pal[3], c2 = hexOf(op.c2, doc.pal) || doc.pal[4], on = contrast(c.slice(0, 7), '#ffffff') > 3.4 ? '#ffffff' : '#241a1c';
  const initials = op.m || [content.cover?.partnerA, content.cover?.partnerB].filter(Boolean).map(x => [...x.trim()][0]).join('') || '✦';
  const seal = h('button', { type: 'button', class: 'so-seal', 'aria-label': HINT[op.t] }, h('span', { text: initials }));
  const half = x => h('i', { class: `so-half ${x}`, 'aria-hidden': 'true' }), i = cls => h('i', { class: cls, 'aria-hidden': 'true' });
  const kids = { envelope: () => [h('div', { class: 'so-env' }, i('so-back'), i('so-card'), i('so-pocket'), i('so-flap'), seal)], seal: () => [i('so-ring'), i('so-ring'), seal], curtain: () => [half('l'), half('r'), i('so-pelmet'), seal], doors: () => [half('l'), half('r'), seal], scroll: () => [h('div', { class: 'so-paper' }), i('so-rod'), i('so-rod b'), seal] }[op.t]();
  const snd = h('button', { type: 'button', class: 'so-snd', 'aria-pressed': String(!!music?.wanted), 'aria-label': 'Music', hidden: !music?.enabled }), skip = h('button', { type: 'button', class: 'so-skip' }, 'Skip'); const face = () => { snd.textContent = music?.wanted ? '♪ On' : '♪ Off'; snd.setAttribute('aria-pressed', String(!!music?.wanted)); }; face();
  const el = h('div', { class: `so so-${op.t === 'seal' ? 'sealed' : op.t}`, role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Your invitation is ready to open' }, i('so-bg'), ...kids, h('p', { class: 'so-hint', text: op.s || HINT[op.t] }), h('div', { class: 'so-ctl' }, snd, skip));
  const root = document.querySelector('.st-doc'); el.style.cssText = `--c:${c};--c2:${c2};--c3:${op.t === 'envelope' ? `color-mix(in srgb,${c} 78%,#fff)` : c};--on:${on};--p1:${doc.pal[1]};--fh:${root?.style.getPropertyValue('--fh') || 'serif'};--fb:${root?.style.getPropertyValue('--fb') || 'sans-serif'}`;
  document.documentElement.classList.add('st-lock'); host.append(el); requestAnimationFrame(() => seal.focus({ preventScroll: true, focusVisible: false }));
  snd.addEventListener('click', () => { music.setWanted(!music.wanted); face(); });
  return new Promise(done => {
    let gone = false, begun = false;
    const finish = () => { if (gone) return; gone = true; removeEventListener('keydown', key); document.documentElement.classList.remove('st-lock'); el.classList.add('is-done'); done(); setTimeout(() => el.remove(), 850); };
    const start = fast => { if (begun) { if (fast) finish(); return; } begun = true; if (music?.enabled && music.wanted) music.start?.(); if (fast || calm) return finish(); el.classList.add('is-open'); setTimeout(finish, op.t === 'seal' ? 950 : 1900); };
    const key = e => { if (e.key === 'Escape') start(true); };
    addEventListener('keydown', key); seal.addEventListener('click', () => start(false)); skip.addEventListener('click', () => start(true));
    if (op.t !== 'envelope') el.addEventListener('click', e => { if (!e.target.closest('button')) start(false); });
  });
}
