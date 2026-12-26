// Nyota HQ · Ready to publish — designs that are finished in the code but not yet on sale. The owner taps Publish after
// checking the preview; the server only accepts designs from the built design index (POST /api/admin/designs/publish).
import { $, session } from './core.js';

export async function publishSection() {
  let pending = [];
  try {
    const r = await fetch('/api/admin/designs', { headers: { Authorization: `Bearer ${session.access_token}` } });
    if (!r.ok) return null;
    pending = (await r.json()).pending || [];
  } catch { return null; }
  if (!pending.length) return null;
  const row = d => {
    const btn = $('button', { type: 'button', class: 'cc-btn cc-btn-gold' }, 'Publish');
    const note = $('small', { class: 'pd-note' });
    btn.addEventListener('click', async () => {
      if (!confirm(`Put “${d.name}” on sale on nyotly.com now?`)) return;
      btn.disabled = true; btn.textContent = 'Publishing…';
      try {
        const r = await fetch('/api/admin/designs/publish', { method: 'POST', headers: { Authorization: `Bearer ${session.access_token}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ id: d.id }) });
        const j = await r.json().catch(() => ({}));
        if (!r.ok) throw new Error(j.error || `Could not publish (${r.status})`);
        btn.textContent = 'Live ✓'; note.textContent = 'On sale now. It can take a minute to appear on the website.';
      } catch (e) { btn.disabled = false; btn.textContent = 'Publish'; note.textContent = e.message; }
    });
    return $('li', { class: 'pd-item' }, $('div', {}, $('b', { text: d.name }), $('a', { href: d.preview, target: '_blank', rel: 'noopener', text: 'Open preview' }), note), btn);
  };
  return $('section', { class: 'cc-sec pd', 'aria-labelledby': 'pd-h' },
    $('h3', { class: 'cc-sec-h', id: 'pd-h', text: 'Ready to publish' }),
    $('p', { class: 'cc-hint', text: 'New designs waiting for your OK. Open the preview, and when you are happy, tap Publish.' }),
    $('ul', { class: 'pd-list' }, pending.map(row)));
}
