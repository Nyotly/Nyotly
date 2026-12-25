// NYOTLY Guided Builder — the parts that make filling details feel like making an invitation, not a form:
// a journey of step medallions, a live invitation ticket that writes the names as they are typed,
// a gold check on each completed field, and a small burst of petals when a step is done.
import { h, namesText } from '../render.js';

const NS = 'http://www.w3.org/2000/svg';
const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const ICON = {
  details: '<path d="M4 7.5 12 3l8 4.5V20H4z"/><path d="M4 8l8 5.5L20 8"/>',
  parts: '<rect x="4" y="4" width="16" height="4.5" rx="1.5"/><rect x="4" y="11" width="9" height="4.5" rx="1.5"/><path d="M18 11.5v7M14.5 15h7"/>',
  couple: '<circle cx="9" cy="14" r="5"/><circle cx="15" cy="14" r="5"/><path d="M10.5 5.5 12 3.5l1.5 2L12 7z"/>',
  celebrant: '<path d="M4 20h16M5 20v-7h14v7M5 16c2 1.5 4-1.5 7 0s5-1.5 7 0M9 13v-3M12 13v-3M15 13v-3"/><path d="M9 8.5c0-1 .8-1.5 0-2.5M12 8.5c0-1 .8-1.5 0-2.5M15 8.5c0-1 .8-1.5 0-2.5"/>',
  child: '<path d="M4 11h16a8 8 0 0 1-16 0z"/><path d="M8 19l-1 2M16 19l1 2M12 3v8"/><circle cx="12" cy="3.5" r="1"/>',
  ceremony: '<path d="M12 4c1.6 2 2.2 3.6 0 5.6C9.8 7.6 10.4 6 12 4z"/><path d="M5 14c2 3.5 12 3.5 14 0H5zM9 18.5l-1 2.5h8l-1-2.5"/>',
  family: '<circle cx="8" cy="8" r="3"/><circle cx="16.5" cy="9" r="2.5"/><path d="M2.5 20c.6-3.4 2.8-5.5 5.5-5.5s4.9 2.1 5.5 5.5M13.5 14.6c.9-.7 1.9-1.1 3-1.1 2.3 0 4 1.8 4.5 4.5"/>',
  events: '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4M8 14h3M8 17h6"/>',
  programme: '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.5 2"/>',
  venue: '<path d="M12 21s-7-6.1-7-11.5A7 7 0 0 1 19 9.5C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
  photos: '<rect x="3" y="6.5" width="18" height="13" rx="2"/><circle cx="12" cy="13" r="3.6"/><path d="M8.5 6.5 10 4h4l1.5 2.5"/>',
  message: '<path d="M4 20c3-1 5.5-3.5 7.5-6.5L19 4l1 1-9.5 7.5C7.5 14.5 5 17 4 20z"/><path d="M4 20l3.5-2"/>',
  experience: '<path d="M9 18V6l11-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
  rsvp: '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="m3 8 9 6 9-6"/><path d="M15.5 17.5l1.5 1.5 3-3"/>',
  review: '<circle cx="12" cy="11" r="6.5"/><path d="M9.5 11l1.8 1.8 3.3-3.3M8.5 16.5 7 21l5-2 5 2-1.5-4.5"/>',
};
const svg = (inner, cls) => { const s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true'); if (cls) s.setAttribute('class', cls); s.innerHTML = inner; return s; };

/** Step medallions on a gold thread. Past steps carry a tick; the current one glows; the thread fills up to it. */
export function journey(steps, cur, go, canJump) {
  const n = steps.length;
  const ol = h('ol', { class: 'bj', tabindex: '0', style: `--n:${n};--p:${n > 1 ? cur / (n - 1) : 1}`, 'aria-label': 'Your progress' });
  // one word for each step; when two steps start with the same word the later one goes by its last (“Party”, then “Plan”)
  const first = t => t.split(' ')[0], short = (st, i) => steps.findIndex(o => first(o.title) === first(st.title)) < i ? st.title.split(' ').pop() : first(st.title);
  steps.forEach((st, i) => {
    const state = i < cur ? 'done' : i === cur ? 'now' : 'next';
    const btn = h(canJump && i !== cur ? 'button' : 'span', { class: `bj-m is-${state}`, ...(canJump && i !== cur ? { type: 'button', onclick: () => go(i), 'aria-label': `Go to ${st.title}` } : { 'aria-current': i === cur ? 'step' : null }) },
      svg(ICON[st.id] || ICON.review, 'bj-ico'), i < cur ? h('i', { class: 'bj-tick', 'aria-hidden': 'true', text: '✓' }) : null);
    ol.append(h('li', { style: `--i:${i}` }, btn, h('span', { class: 'bj-l', text: short(st, i) })));
  });
  requestAnimationFrame(() => ol.querySelector('.is-now')?.scrollIntoView?.({ inline: 'center', block: 'nearest', behavior: reduce() ? 'auto' : 'smooth' }));
  const wrap = h('div', { class: 'bj-wrap' }, h('span', { class: 'bj-thread', 'aria-hidden': 'true' }, h('i')), ol);
  return wrap;
}

/** A small invitation card at the top: the design, and the names / date / place appearing as they are typed. */
export function ticket(config, onOpen) {
  const el = h('button', { type: 'button', class: 'bt', onclick: onOpen, 'aria-label': 'See the full preview of your invitation' },
    h('span', { class: 'bt-art' }, h('img', { src: `/img/designs/${config.id}-phone-400.webp`, alt: '', width: '400', height: '866', onerror: e => { e.target.src = `/img/designs/${config.id}-400.webp`; } })),
    h('span', { class: 'bt-body' },
      h('span', { class: 'bt-k', text: config.name }),
      h('span', { class: 'bt-names', 'data-k': 'names' }),
      h('span', { class: 'bt-when', 'data-k': 'when' }),
      h('span', { class: 'bt-go', text: 'Tap to preview →' })),
    h('span', { class: 'bt-shine', 'aria-hidden': 'true' }));
  return el;
}
let lastNames = '';
export function updateTicket(el, draft, config) {
  if (!el) return;
  const c = draft?.cover || {};
  const names = namesText(c) || '';
  const when = [c.date ? new Date(`${c.date}T12:00:00`).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' }) : '', c.city].filter(Boolean).join(' · ');
  const n = el.querySelector('[data-k=names]'), w = el.querySelector('[data-k=when]');
  n.textContent = names || 'Your names appear here';
  n.classList.toggle('is-empty', !names);
  w.textContent = when || 'Date and place follow';
  w.classList.toggle('is-empty', !when);
  if (names && names !== lastNames && !reduce()) { el.classList.remove('is-ink'); void el.offsetWidth; el.classList.add('is-ink'); }
  lastNames = names;
}

/** A gold check beside every field that has a value (cheap; runs on input). */
export function markFilled(root) {
  root.querySelectorAll('.ed-field').forEach(f => {
    const inp = f.querySelector(':scope > input:not([type=checkbox]):not([type=file]), :scope > textarea, :scope > select');
    if (inp) f.classList.toggle('is-filled', !!String(inp.value || '').trim());
  });
}

/** A short burst of marigold and gold petals from the Next button. */
export function petals(from) {
  if (reduce() || !from?.getBoundingClientRect) return;
  const r = from.getBoundingClientRect(), cols = ['#E9A23B', '#F2C14E', '#C9A15A', '#8D233D', '#E4C98E'];
  for (let k = 0; k < 16; k++) {
    const p = h('i', { class: 'bd-petal', 'aria-hidden': 'true' });
    p.style.cssText = `left:${r.left + r.width / 2}px;top:${r.top + r.height / 2}px;background:${cols[k % cols.length]}`;
    document.body.append(p);
    const a = -Math.PI / 2 + (Math.random() - .5) * 2.2, d = 70 + Math.random() * 90;
    p.animate([{ transform: 'translate(-50%,-50%) scale(.4) rotate(0)', opacity: 1 },
      { transform: `translate(calc(-50% + ${Math.cos(a) * d}px), calc(-50% + ${Math.sin(a) * d}px)) scale(1) rotate(${200 + Math.random() * 300}deg)`, opacity: 1, offset: .55 },
      { transform: `translate(calc(-50% + ${Math.cos(a) * d * 1.2}px), calc(-50% + ${Math.sin(a) * d + 90}px)) scale(.8) rotate(${400 + Math.random() * 300}deg)`, opacity: 0 }],
      { duration: 900 + Math.random() * 400, easing: 'cubic-bezier(.2,.7,.3,1)' }).onfinish = () => p.remove();
  }
}
