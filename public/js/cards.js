// Reusable design card (homepage, catalogue, hub).
import { h, icon, HEART, toast } from './site.js';
import { favourites, occasionLabel } from '/engine/catalogue.js';

export function designCard(d, { eager = false } = {}) {
  const fav = h('button', { type: 'button', class: 'fav', 'aria-pressed': String(favourites.has(d.id)), 'aria-label': `Save ${d.name} to favourites` }, icon(HEART));
  fav.addEventListener('click', () => {
    const on = favourites.toggle(d.id); fav.setAttribute('aria-pressed', String(on));
    toast(on ? `${d.name} saved to favourites` : `${d.name} removed from favourites`);
  });
  const available = d.status === 'available';
  const card = h('article', { class: 'dcard' },
    h('div', { class: 'dcard-img' },
      h('img', { src: `${d.cover}-400.webp`, srcset: `${d.cover}-400.webp 400w, ${d.cover}.webp 800w`, sizes: '(max-width:640px) 44vw, 300px', alt: `${d.name} — ${occasionLabel(d.occasion)} invitation design`, width: '400', height: '500', loading: eager ? 'eager' : 'lazy', decoding: 'async' }),
      h('span', { class: `dcard-badge${available ? '' : ' soon'}`, text: available ? 'Live demo' : 'Coming soon' }),
      fav),
    h('div', { class: 'dcard-body' },
      h('h3', { text: d.name }),
      h('p', { class: 'dcard-meta', text: `${occasionLabel(d.occasion)} · ${d.style}` }),
      d.price ? h('p', { class: 'dcard-price', text: `From ₹${d.price}` }) : null,
      h('div', { class: 'dcard-actions' },
        available
          ? [h('a', { class: 'btn btn-outline', href: d.previewUrl }, 'Preview'), h('a', { class: 'btn btn-wine', href: d.detailUrl }, 'View Details')]
          : h('span', { class: 'btn btn-outline', 'aria-disabled': 'true' }, 'In the studio'))));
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
