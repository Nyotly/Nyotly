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

/* Lookbook card (/invitations and occasion pages): the whole card opens the design page;
   the heart saves it and "Live preview" opens the real invitation. */
const OPENS = { envelope: 'Opens like an envelope', doors: 'Temple doors open', curtain: 'A curtain rises', glitter: 'Glitter reveal', flaps: 'Folded card opens', gatefold: 'Gatefold opens', tree: 'Light the tree', ribbon: 'Untie the ribbon', bauble: 'Tap the bauble', clock: 'The clock strikes twelve', chandelier: 'Light the chandelier', fireworks: 'Fireworks over the city', wish: 'Blow out the candles', key: 'Turn the first key', petals: 'An offering of petals', bangles: 'Bangles stack and shine', steps: 'Little footsteps walk in', ghanti: 'Ring the temple bell', blueprint: 'The new home is drawn', sky: 'Light the sky lantern', lori: 'Rock the moon cradle' };
export function lookCard(d, i = 0) {
  const live = d.status === 'available';
  const fav = h('button', { type: 'button', class: 'lc-fav', 'aria-pressed': String(favourites.has(d.id)), 'aria-label': `Save ${d.name} to favourites` }, icon(HEART));
  fav.addEventListener('click', () => { const on = favourites.toggle(d.id); fav.setAttribute('aria-pressed', String(on)); toast(on ? `${d.name} saved to favourites` : `${d.name} removed from favourites`); });
  const img = h('img', live
    ? { src: `${d.phone}-400.webp`, srcset: `${d.phone}-400.webp 400w, ${d.phone}-800.webp 800w`, sizes: '(max-width:640px) 46vw, 280px', alt: `${d.name} — ${occasionLabel(d.occasion)} invitation design`, width: '400', height: '866', loading: i < 4 ? 'eager' : 'lazy', decoding: 'async', onerror: e => { e.target.removeAttribute('srcset'); e.target.src = `${d.cover}-400.webp`; } }
    : { src: `${d.cover}-400.webp`, alt: `${d.name} — ${occasionLabel(d.occasion)} invitation design (coming soon)`, width: '400', height: '500', loading: 'lazy', decoding: 'async' });
  return h('article', { class: `lc${live ? '' : ' is-soon'}`, 'data-id': d.id, style: `--i:${i % 2}` },
    h('div', { class: 'lc-card' },
      h('div', { class: 'lc-face' },
        h('span', { class: 'lc-frame dcard-screen lc-screen' }, img),
        live ? h('a', { class: 'lc-pv', href: d.previewUrl, 'aria-label': `Live preview of ${d.name}` }, h('span', { 'aria-hidden': 'true', class: 'lc-eye' }), 'Live preview') : h('span', { class: 'lc-soon', text: 'Coming soon' }),
        fav),
      h('span', { class: 'lc-back', 'aria-hidden': 'true' }, h('b', { text: 'N' }))),
    h('div', { class: 'lc-body' },
      h('h3', {}, h('a', { class: 'lc-link', href: live ? d.detailUrl : `/invitations?occasion=${d.occasion}`, text: d.name })),
      h('p', { class: 'lc-meta', text: `${occasionLabel(d.occasion)} · ${d.style}` }),
      live && (d.opens || OPENS[d.opening]) ? h('p', { class: 'lc-open', text: d.opens || OPENS[d.opening] }) : null,
      h('p', { class: 'lc-row' }, live ? h('b', { class: 'lc-price', text: `₹${d.price || 499}` }) : h('span', { class: 'lc-price is-soon', text: 'Soon' }), h('span', { class: 'lc-go', 'aria-hidden': 'true', text: '→' }))));
}
