// Shared 'Buy / Create my invitation' dialog: names + date → POST /api/create → private draft + owner editing link.
// Used by design cards (Buy ₹price), the design page and the Finder. Payment happens when the invitation is published.
import { h } from './site.js';

/* Create my invitation: names + date → private draft + owner editing link */
export
function openCreate(d, prefill = {}) {
  const wedding = d.occasion === 'wedding' || d.occasion === 'engagement';
  const field = (id, label, attrs) => h('label', { class: 'cr-field', for: id }, h('span', { text: label }), h('input', { id, ...attrs }));
  const status = h('p', { class: 'cr-status', role: 'status', 'aria-live': 'polite' });
  const btn = h('button', { type: 'submit', class: 'btn btn-wine' }, 'Create my invitation');
  const form = h('form', { class: 'cr-form', novalidate: true },
    h('h2', { text: `Create with ${d.name}` }),
    h('p', { class: 'cr-sub', text: 'Start with your names — you can change everything later.' }),
    field('cr-a', d.single ? (d.nameLabel || 'Name') : wedding ? 'Bride / first name' : 'First name', { required: true, maxlength: 30, autocomplete: 'off', placeholder: wedding ? 'e.g. Janaki' : '' }),
    d.single ? null : field('cr-b', wedding ? 'Groom / second name' : 'Second name', { required: true, maxlength: 30, autocomplete: 'off', placeholder: wedding ? 'e.g. Amit' : '' }),
    field('cr-d', 'Main event date (optional)', { type: 'date' }),
    h('p', { class: 'cr-fine', text: `Free to create and edit · ₹${d.price || 499} when you publish · no account needed` }),
    status,
    h('div', { class: 'cr-actions' }, btn, h('button', { type: 'button', class: 'btn btn-outline', onclick: () => dlg.close() }, 'Cancel')));
  const dlg = h('dialog', { class: 'cr-dialog', 'aria-label': 'Create your invitation' }, form);
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const a = form.querySelector('#cr-a').value.trim(), b = form.querySelector('#cr-b')?.value.trim() || '', date = form.querySelector('#cr-d').value;
    if (!a || (!d.single && !b)) { status.textContent = d.single ? 'Please enter a name.' : 'Please enter both names.'; (a ? form.querySelector('#cr-b') : form.querySelector('#cr-a')).focus(); return; }
    btn.disabled = true; status.textContent = 'Creating your invitation…';
    try {
      const r = await fetch('/api/create', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ templateId: d.id, partnerA: a, partnerB: b, date }) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(j.error || 'Could not create the invitation. Please try again.');
      status.textContent = 'Done! Opening your editor…';
      location.href = '/build' + new URL(j.ownerUrl).hash;   // the guided builder; it remembers the invitation on this device (My Hub)
    } catch (err) { status.textContent = err.message; btn.disabled = false; }
  });
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg); dlg.showModal(); if (prefill.a) form.querySelector('#cr-a').value = prefill.a; if (prefill.b && form.querySelector('#cr-b')) form.querySelector('#cr-b').value = prefill.b;
  form.querySelector('#cr-a').focus();
}
