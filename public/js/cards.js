// Reusable design card (homepage, catalogue, hub).
import { h, icon, HEART, toast } from './site.js';
import { favourites, occasionLabel } from '/engine/catalogue.js';
import { openCreate } from './create.js';

export function designCard(d, { eager = false } = {}) {
  const fav = h('button', { type: 'button', class: 'fav', 'aria-pressed': String(favourites.has(d.id)), 'aria-label': `Save ${d.name} to favourites` }, icon(HEART));
  fav.addEventListener('click', () => {
    const on = favourites.toggle(d.id); fav.setAttribute('aria-pressed', String(on));
    toast(on ? `${d.name} saved to favourites` : `${d.name} removed from favourites`);
  });
  const available = d.status === 'available';
  const img = available
    ? h('img', { src: `${d.phone}-400.webp`, srcset: `${d.phone}-400.webp 400w, ${d.phone}-800.webp 800w`, sizes: '(max-width:640px) 44vw, 260px', alt: `${d.name} — ${occasionLabel(d.occasion)} invitation design`, width: '400', height: '866', loading: eager ? 'eager' : 'lazy', decoding: 'async',
        onerror: e => { e.target.removeAttribute('srcset'); e.target.src = `${d.cover}-400.webp`; e.target.classList.add('is-cover'); } })
    : h('img', { src: `${d.cover}-400.webp`, alt: `${d.name} — ${occasionLabel(d.occasion)} invitation design (coming soon)`, width: '400', height: '500', loading: 'lazy', decoding: 'async', class: 'is-cover' });
  const card = h('article', { class: `dcard dcard-phone${available ? '' : ' is-soon'}`, 'data-id': d.id },
    h('div', { class: 'dcard-img' },
      h('a', { class: 'dcard-ph', href: available ? d.previewUrl : `/invitations?occasion=${d.occasion}`, tabindex: '-1', 'aria-hidden': 'true' }, h('span', { class: 'cm-phone dcard-screen' }, img)),
      available ? null : h('span', { class: 'dcard-badge soon', text: 'Coming soon' }),
      fav),
    h('div', { class: 'dcard-body' },
      h('h3', { text: d.name }),
      h('p', { class: 'dcard-meta', text: `${occasionLabel(d.occasion)} · ${d.style}` }),
      h('div', { class: 'dcard-actions' },
        available
          ? [h('a', { class: 'btn btn-outline', href: d.previewUrl, 'aria-label': `Preview ${d.name}` }, 'Preview'),
             h('button', { type: 'button', class: 'btn btn-wine', 'aria-label': `Buy ${d.name} for ₹${d.price || 499}`, onclick: () => openCreate(d, document.getElementById('your-names')?.typed?.() || {}) }, `Buy ₹${d.price || 499}`)]
          : h('span', { class: 'btn btn-outline', 'aria-disabled': 'true' }, 'Coming soon'))));
  if (tiltOK) {
    card.addEventListener('pointermove', e => {
      const r = card.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      card.classList.add('tilting'); card.style.setProperty('--px', x.toFixed(3)); card.style.setProperty('--py', y.toFixed(3));
      card.style.transform = `perspective(900px) rotateY(${x * 8}deg) rotateX(${-y * 8}deg) translateY(-5px)`;
    });
    card.addEventListener('pointerleave', () => { card.classList.remove('tilting'); card.style.transform = ''; });
  }
  return card;
}
const tiltOK = matchMedia('(hover: hover) and (pointer: fine)').matches && !matchMedia('(prefers-reduced-motion: reduce)').matches;
