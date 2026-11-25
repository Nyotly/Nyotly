// /invitations/<id> — design detail
import { h, icon, HEART, toast } from './site.js';
import { getDesign, occasionLabel, favourites, recent, productName } from '/engine/catalogue.js';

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
      h('p', { class: 'meta', text: `${occasionLabel(d.occasion)} · ${d.style}${available ? '' : ' · Planned design'}` }),
      h('h1', { text: d.name }),
      h('p', { class: 'summary', text: d.summary }),
      d.features ? h('ul', { class: 'feat-list' }, d.features.map(f => h('li', { text: f }))) : null,
      h('p', { class: 'dcard-meta', text: productName(d.product) }),
      available && d.price ? h('p', { class: 'detail-price' }, h('b', { text: `₹${d.price}` }), ' per invitation · inclusive of applicable taxes · ', h('a', { href: '/pricing', text: 'what’s included' })) : null,
      h('div', { class: 'cta-row' },
        available ? h('button', { type: 'button', class: 'btn btn-wine', onclick: () => openCreate(d) }, 'Create my invitation') : null,
        available ? h('a', { class: 'btn btn-outline', href: d.previewUrl }, 'Watch the live demo ↗') : null,
        fav),
      h('div', { class: 'notice' }, available
        ? [h('b', { text: 'Free to create and edit. ' }), `Make your invitation now and preview it as much as you like. Pay ₹${d.price || 499} only when you publish it for your guests.`]
        : [h('b', { text: 'Planned design. ' }), 'This concept is planned for a future release and is not available yet. Save it to your favourites to find it again.']))));
}

/* Create my invitation: names + date → private draft + owner editing link */
function openCreate(d) {
  const wedding = d.occasion === 'wedding' || d.occasion === 'engagement';
  const field = (id, label, attrs) => h('label', { class: 'cr-field', for: id }, h('span', { text: label }), h('input', { id, ...attrs }));
  const status = h('p', { class: 'cr-status', role: 'status', 'aria-live': 'polite' });
  const btn = h('button', { type: 'submit', class: 'btn btn-wine' }, 'Create my invitation');
  const form = h('form', { class: 'cr-form', novalidate: true },
    h('h2', { text: `Create with ${d.name}` }),
    h('p', { class: 'cr-sub', text: 'Start with your names — you can change everything later.' }),
    field('cr-a', wedding ? 'Bride / first name' : 'First name', { required: true, maxlength: 30, autocomplete: 'off', placeholder: wedding ? 'e.g. Janaki' : '' }),
    field('cr-b', wedding ? 'Groom / second name' : 'Second name', { required: true, maxlength: 30, autocomplete: 'off', placeholder: wedding ? 'e.g. Amit' : '' }),
    field('cr-d', 'Main event date (optional)', { type: 'date' }),
    h('p', { class: 'cr-fine', text: `Free to create and edit · ₹${d.price || 499} when you publish · no account needed` }),
    status,
    h('div', { class: 'cr-actions' }, btn, h('button', { type: 'button', class: 'btn btn-outline', onclick: () => dlg.close() }, 'Cancel')));
  const dlg = h('dialog', { class: 'cr-dialog', 'aria-label': 'Create your invitation' }, form);
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const a = form.querySelector('#cr-a').value.trim(), b = form.querySelector('#cr-b').value.trim(), date = form.querySelector('#cr-d').value;
    if (!a || !b) { status.textContent = 'Please enter both names.'; (a ? form.querySelector('#cr-b') : form.querySelector('#cr-a')).focus(); return; }
    btn.disabled = true; status.textContent = 'Creating your invitation…';
    try {
      const r = await fetch('/api/create', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ templateId: d.id, partnerA: a, partnerB: b, date }) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(j.error || 'Could not create the invitation. Please try again.');
      status.textContent = 'Done! Opening your editor…';
      location.href = new URL(j.ownerUrl).pathname + new URL(j.ownerUrl).hash;   // the editor remembers it on this device (My Hub)
    } catch (err) { status.textContent = err.message; btn.disabled = false; }
  });
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg); dlg.showModal(); form.querySelector('#cr-a').focus();
}
