// "See every design with your names" — shared by the wedding page and Explore (Wedding).
// Each live design renders the visitor's names in a still preview; nothing is saved.
import { h } from './site.js';
import { openCreate } from './create.js';

/* ───────── "See every design with your names" — each live design renders the visitor's names, live ───────── */
// opts.screenFor(d) → an existing phone screen (Explore's design cards): names are written there and no extra row is drawn.
export function namesPanel(list, opts = {}) {
  if (!list.length) return '';
  const a = h('input', { id: 'nm-a', type: 'text', autocomplete: 'off', autocapitalize: 'words', maxlength: '30', placeholder: 'Janaki', enterkeyhint: 'next' });
  const b = h('input', { id: 'nm-b', type: 'text', autocomplete: 'off', autocapitalize: 'words', maxlength: '30', placeholder: 'Amit', enterkeyhint: 'done' });
  const cards = list.map(d => {
    const screen = h('span', { class: 'nm-screen' }, h('img', { src: `${d.phone}-400.webp`, alt: '', width: '400', height: '866', loading: 'lazy', decoding: 'async', onerror: e => { e.target.src = `${d.cover}-400.webp`; } }));
    const card = h('li', { class: 'nm-card' }, h('a', { href: d.detailUrl, 'aria-label': `${d.name} — explore this design` }, h('span', { class: 'cm-phone nm-phone' }, screen)),
      h('p', { class: 'nm-name' }, h('b', { text: d.name }), h('small', { text: d.style })),
      h('div', { class: 'nm-btns' }, h('a', { class: 'nm-try', href: d.previewUrl }, 'Preview'), h('button', { type: 'button', class: 'nm-buy', onclick: () => openCreate(d, { a: a.value.trim(), b: b.value.trim() }) }, `Buy ₹${d.price || 499}`)));
    return { d, card, screen, frame: null };
  });
  const names = () => ({ a: a.value.trim() || 'Janaki', b: b.value.trim() || 'Amit' });   // an empty box keeps its example name
  let t = 0;
  function update() {
    if (!a.value.trim() && !b.value.trim()) return; const n = names();
    const q = `a=${encodeURIComponent(n.a)}&b=${encodeURIComponent(n.b)}`;
    list.forEach((d, i) => {
      const own = cards[i], screen = opts.screenFor ? opts.screenFor(d) : own.screen; if (!screen) return;
      const pv = opts.screenFor ? (screen.closest('.dcard')?.querySelector('.dcard-actions a') || screen.closest('.lc')?.querySelector('a.lc-pv')) : own.card.querySelector('.nm-try');
      if (pv) pv.href = `${d.previewUrl}?${q}`;
      let frame = screen.querySelector('iframe');
      if (!frame) {   // first keystroke: swap the picture for the real invitation, already showing the names
        frame = h('iframe', { src: `${d.previewUrl}?open&still&${q}`, title: `${d.name} with your names`, tabindex: '-1', loading: 'eager', 'aria-hidden': 'true' });
        frame.addEventListener('load', () => { screen.classList.add('is-live'); post(frame); });
        screen.append(frame); fit(screen);
      } else post(frame);
    });
  }
  const fit = el => { const k = () => { const pad = parseFloat(getComputedStyle(el).paddingLeft) || 0; el.style.setProperty('--k', ((el.clientWidth - pad * 2) / 390).toFixed(4)); }; k(); if ('ResizeObserver' in window) new ResizeObserver(k).observe(el); };
  const post = f => { try { f.contentWindow.postMessage({ type: 'nyotly:names', ...names() }, location.origin); } catch {} };
  [a, b].forEach(i => i.addEventListener('input', () => { clearTimeout(t); t = setTimeout(update, 140); }));
  a.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); b.focus(); } });
  b.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); b.blur(); } });
  const box = h('section', { class: 'nm' + (opts.screenFor ? ' nm-inline' : ''), id: 'your-names', 'aria-labelledby': 'nm-title' },
    h('div', { class: 'nm-box' },
      h('h2', { class: 'nm-title', id: 'nm-title' }, h('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true' }, h('path', { d: 'M12 3l1.6 4.4L18 9l-4.4 1.6L12 15l-1.6-4.4L6 9l4.4-1.6zM19 14l.8 2.2L22 17l-2.2.8L19 20l-.8-2.2L16 17l2.2-.8zM5 15l.6 1.4L7 17l-1.4.6L5 19l-.6-1.4L3 17l1.4-.6z' })), 'See every design with your names'),
      h('div', { class: 'nm-fields' },
        h('label', { class: 'nm-f', for: 'nm-a' }, h('span', { text: 'Bride’s name' }), a),
        h('span', { class: 'nm-amp', 'aria-hidden': 'true', text: '&' }),
        h('label', { class: 'nm-f', for: 'nm-b' }, h('span', { text: 'Groom’s name' }), b)),
      h('p', { class: 'nm-help', text: 'Every design below redraws with your names as you type. Hindi and other scripts work too. Nothing is saved.' })),
    opts.screenFor ? null : h('ul', { class: 'nm-row' }, cards.map(c => c.card)));
  box.refresh = update; box.typed = () => ({ a: a.value.trim(), b: b.value.trim() });
  return box;
}

