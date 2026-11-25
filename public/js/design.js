// /invitations/<id> — design detail
import { h, icon, HEART, toast } from './site.js';
import { getDesign, occasionLabel, favourites, recent } from '/engine/catalogue.js';

const id = location.pathname.split('/').filter(Boolean)[1] || '';
const d = getDesign(id);
const root = document.getElementById('detail');
if (!d) {
  document.title = 'Design not found · NYOTLY';
  root.append(h('div', { class: 'empty' }, h('h2', { text: 'We couldn’t find that design' }), h('p', { text: 'It may have moved. Browse all our designs instead.' }), h('a', { class: 'btn btn-wine', href: '/invitations' }, 'Browse designs')));
} else {
  recent.add(d.id);
  document.title = `${d.name} — ${occasionLabel(d.occasion)} Invitation · NYOTLY`;
  document.querySelector('meta[name="description"]')?.setAttribute('content', d.summary);
  document.querySelector('.crumbs').append(h('span', { 'aria-hidden': 'true', text: '/' }), h('span', { 'aria-current': 'page', text: d.name }));
  const fav = h('button', { type: 'button', class: 'btn btn-outline', 'aria-pressed': String(favourites.has(d.id)) }, icon(HEART), h('span', { text: favourites.has(d.id) ? 'Saved' : 'Save' }));
  fav.addEventListener('click', () => { const on = favourites.toggle(d.id); fav.setAttribute('aria-pressed', String(on)); fav.querySelector('span').textContent = on ? 'Saved' : 'Save'; toast(on ? 'Saved to favourites' : 'Removed from favourites'); });
  const available = d.status === 'available';
  root.append(h('div', { class: 'detail' },
    h('div', { class: 'detail-media' }, h('img', { src: `${d.cover}.webp`, alt: `${d.name} invitation design`, width: '800', height: '1000', fetchpriority: 'high' })),
    h('div', { class: 'detail-copy' },
      h('p', { class: 'meta', text: `${occasionLabel(d.occasion)} · ${d.style}${available ? '' : ' · Coming soon'}` }),
      h('h1', { text: d.name }),
      h('p', { class: 'summary', text: d.summary }),
      d.features ? h('ul', { class: 'feat-list' }, d.features.map(f => h('li', { text: f }))) : null,
      d.formats ? h('p', { class: 'dcard-meta', text: `Format: ${d.formats.join(', ')}` }) : null,
      h('div', { class: 'cta-row' },
        available ? h('a', { class: 'btn btn-wine', href: d.previewUrl }, 'Watch the live demo ↗') : null,
        fav),
      h('div', { class: 'notice' }, available
        ? [h('b', { text: 'Online checkout opens soon. ' }), 'You can already experience this design in full — open the live demo, tap the seal and try the RSVP.']
        : [h('b', { text: 'In the studio. ' }), 'This design is being crafted now. Save it to your favourites and we’ll have it ready soon.']))));
}
