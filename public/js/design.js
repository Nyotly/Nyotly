// /invitations/<id> — design detail
import { h, icon, HEART, toast } from './site.js';
import { getDesign, occasionLabel, favourites, recent, productName } from '/engine/catalogue.js';
import { openCreate } from './create.js';
import { giftNote, memberNote, MJ_DESIGN } from './partners.js';

const id = location.pathname.split('/').filter(Boolean)[1] || '';
const d = getDesign(id);
const root = document.getElementById('detail');
if (!d) {
  document.title = 'Design not found · NYOTLY';
  root.replaceChildren(h('div', { class: 'empty' }, h('h2', { text: 'We couldn’t find that design' }), h('p', { text: 'It may have moved. Browse all our designs instead.' }), h('a', { class: 'btn btn-wine', href: '/invitations' }, 'Browse designs')));
} else {
  recent.add(d.id);
  if (!document.querySelector('.crumbs [aria-current]')) document.querySelector('.crumbs').append(h('span', { 'aria-hidden': 'true', text: '/' }), h('span', { 'aria-current': 'page', text: d.name }));
  const fav = h('button', { type: 'button', class: 'btn btn-outline', 'aria-pressed': String(favourites.has(d.id)) }, icon(HEART), h('span', { text: favourites.has(d.id) ? 'Saved' : 'Save' }));
  fav.addEventListener('click', () => { const on = favourites.toggle(d.id); fav.setAttribute('aria-pressed', String(on)); fav.querySelector('span').textContent = on ? 'Saved' : 'Save'; toast(on ? 'Saved to favourites' : 'Removed from favourites'); });
  const available = d.status === 'available';
  const notes = () => [available && d.id === MJ_DESIGN ? memberNote('design-wedding') : null, available ? giftNote(d.occasion, 'design') : null].filter(Boolean);
  const ready = root.querySelector('.detail .cta-row');
  if (ready) {   // the server already drew this page: only add what needs the browser
    ready.append(fav);
    ready.querySelector('.btn-wine')?.addEventListener('click', e => { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); openCreate(d); });
    root.querySelector('.detail').after(...notes());
  } else root.replaceChildren(...[h('div', { class: 'detail' },
    h('div', { class: 'detail-media' }, h('img', { src: `${d.cover}.webp`, alt: `${d.name} invitation design`, width: '800', height: '1000', fetchpriority: 'high' }),
      d.phone ? h('figure', { class: 'detail-inside' }, h('img', { src: `${d.phone}-400.webp`, alt: `Inside the ${d.name} invitation, as guests see it on a phone`, width: '400', height: '866', loading: 'lazy' }), h('figcaption', { text: 'Inside, on a guest’s phone' })) : null),
    h('div', { class: 'detail-copy' },
      h('p', { class: 'meta', text: `${occasionLabel(d.occasion)} · ${d.style}${available ? '' : ' · Planned design'}` }),
      h('h1', { text: d.name }),
      h('p', { class: 'summary', text: d.summary }),
      d.features ? h('ul', { class: 'feat-list' }, d.features.map(f => h('li', { text: f }))) : null,
      h('p', { class: 'dcard-meta', text: productName(d.product) }),
      available && d.price ? h('p', { class: 'detail-price' }, h('b', { text: `₹${d.price}` }), ' per invitation · inclusive of applicable taxes · ', h('a', { href: '/pricing', text: 'what’s included' })) : null,
      h('div', { class: 'cta-row' },
        available ? h('button', { type: 'button', class: 'btn btn-wine', onclick: () => openCreate(d) }, `Buy ₹${d.price || 499}`) : null,
        available ? h('a', { class: 'btn btn-outline', href: d.previewUrl }, 'Preview') : null,
        fav),
      h('div', { class: 'notice' }, available
        ? [h('b', { text: 'Pay once, edit any time. ' }), `Try the full preview free. Enter your names and date, pay ₹${d.price || 499}, then add everything else and change it as often as you like.`]
        : [h('b', { text: 'Planned design. ' }), 'This concept is planned for a future release and is not available yet. Save it to your favourites to find it again.']))),
    ...notes()].filter(Boolean));
}

