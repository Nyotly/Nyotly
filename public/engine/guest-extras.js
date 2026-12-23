// NYOTLY — guest page extras: personal greeting, privacy-friendly interaction counts for the hosts,
// wishes, guest photos and the post-event memories page. Never runs for previews or demo invitations.
import { h } from './render.js';

const rnd = () => [...crypto.getRandomValues(new Uint8Array(16))].map(b => b.toString(16).padStart(2, '0')).join('');
/* A random id for this browser + invitation, kept on this device only; the server stores just a hash of it. */
function visitorId(slug) {
  const k = `nyotly-v-${slug}`;
  try { let v = localStorage.getItem(k); if (!/^[0-9a-f]{32}$/.test(v || '')) { v = rnd(); localStorage.setItem(k, v); } return v; } catch { return rnd(); }
}

export function mountExtras({ root, slug, guest, settings, isDemo }) {
  if (!slug || isDemo) return;
  const v = visitorId(slug);
  const send = (k, d) => {
    const body = JSON.stringify({ k, v, d: d || undefined, g: guest?.token || undefined });
    try { if (navigator.sendBeacon?.(`/api/i/${encodeURIComponent(slug)}/ev`, new Blob([body], { type: 'text/plain' }))) return; } catch {}
    fetch(`/api/i/${encodeURIComponent(slug)}/ev`, { method: 'POST', body, keepalive: true, headers: { 'Content-Type': 'text/plain' } }).catch(() => {});
  };
  const once = new Set(); const one = (k, d) => { const key = k + '|' + (d || ''); if (once.has(key)) return; once.add(key); send(k, d); };

  // personal greeting on the cover
  if (guest?.name) {
    const cover = root.querySelector('.sec-cover');
    const g = h('p', { class: 'guest-greet' }, h('span', { text: guest.greeting || 'With love, we invite' }), h('b', { text: guest.family ? `${guest.name} & family` : guest.name }));
    cover ? cover.prepend(g) : root.prepend(g);
  }

  document.addEventListener('nyotly:opened', () => one('visit'), { once: true });
  document.addEventListener('nyotly:ev', e => e.detail?.k && one(e.detail.k, e.detail.d));
  // which sections were seen (counts only)
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { const m = /sec-([a-z]+)/.exec(e.target.className); if (m) one('section', m[1]); io.unobserve(e.target); } }), { threshold: .5 });
    root.querySelectorAll('.sec').forEach(s => io.observe(s));
  }
  root.addEventListener('click', e => {
    const a = e.target.closest('a, button'); if (!a) return;
    const href = a.getAttribute('href') || '';
    if (/maps\.google|google\.[a-z.]+\/maps|maps\.app\.goo\.gl|goo\.gl\/maps/.test(href) || a.classList.contains('venue-map')) one('map');
    else if (a.classList.contains('cal-link') || href.includes('calendar.google')) one('calendar');
    else if (/share|whatsapp/i.test(a.className + ' ' + href)) one('share');
    else if (a.closest('.gal-item, .sec-gallery')) one('gallery');
  }, { capture: true });
  document.addEventListener('click', e => { if (e.target.closest?.('.music-toggle, .mus-btn, [data-music]')) one('audio'); }, { capture: true });

  memoriesSection({ root, slug, guest, settings });
}

function memoriesSection({ root, slug, guest, settings }) {
  const m = settings?.memories || {};
  if (!m.wishesOpen && !m.photosOpen && !m.show) return;
  const sec = h('section', { class: 'sec sec-memories', 'aria-labelledby': 'mem-title' }, h('h2', { class: 'sec-title', id: 'mem-title', text: m.show ? 'Memories' : 'Send your wishes' }));
  if (m.show && m.thankYou) sec.append(h('p', { class: 'mem-thanks', text: m.thankYou }));
  if (m.show && m.announcement) sec.append(h('p', { class: 'mem-ann', text: m.announcement }));
  const feed = h('div', { class: 'mem-feed' });
  if (m.show) sec.append(feed);

  if (m.wishesOpen) {
    const status = h('p', { class: 'rsvp-status', role: 'status', 'aria-live': 'polite' });
    const nm = guest ? null : h('input', { id: 'wish-name', maxlength: '80', autocomplete: 'name', required: true });
    const tx = h('textarea', { id: 'wish-msg', maxlength: '500', rows: '3', required: true });
    const btn = h('button', { type: 'submit', class: 'btn btn-burgundy' }, 'Send my wishes');
    const key = crypto.randomUUID ? crypto.randomUUID() : rnd().replace(/^(.{8})(.{4})(.{4})(.{4})(.{12})$/, '$1-$2-4$3-a$4-$5').slice(0, 36);
    const form = h('form', { class: 'rsvp-form wish-form', novalidate: true },
      nm ? h('div', { class: 'field' }, h('label', { for: 'wish-name', text: 'Your name' }), nm) : null,
      h('div', { class: 'field' }, h('label', { for: 'wish-msg', text: 'Your wishes for the hosts' }), tx), btn, status);
    form.addEventListener('submit', async e => {
      e.preventDefault(); status.className = 'rsvp-status';
      const name = guest?.name || nm.value.trim(), message = tx.value.trim();
      if (!name) { status.textContent = 'Please enter your name.'; status.classList.add('err'); nm.focus(); return; }
      if (!message) { status.textContent = 'Please write your wishes.'; status.classList.add('err'); tx.focus(); return; }
      btn.disabled = true;
      try {
        const r = await fetch(`/api/i/${encodeURIComponent(slug)}/wish`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ g: guest?.token, name, message, clientKey: key }) });
        const j = await r.json().catch(() => ({})); if (!r.ok) throw new Error(j.error || 'Could not send. Please try again.');
        form.replaceChildren(h('p', { class: 'thanks-title', text: 'Thank you for your wishes!' }), h('p', { text: 'The hosts will see them soon.' }));
        document.dispatchEvent(new CustomEvent('nyotly:ev', { detail: { k: 'share', d: 'wish' } }));
      } catch (err) { status.textContent = err.message; status.classList.add('err'); btn.disabled = false; }
    });
    sec.append(form);
  }

  if (m.photosOpen && guest?.token) {
    const status = h('p', { class: 'rsvp-status', role: 'status', 'aria-live': 'polite' });
    const file = h('input', { type: 'file', id: 'mem-file', accept: 'image/jpeg,image/png,image/webp' });
    file.addEventListener('change', async () => {
      const f = file.files?.[0]; if (!f) return;
      if (f.size > 25 * 1024 * 1024) { status.textContent = 'Please choose a photo under 25 MB.'; status.className = 'rsvp-status err'; return; }
      status.className = 'rsvp-status'; status.textContent = 'Uploading…';
      // made smaller on the phone first: about 300 KB instead of several MB, and its hidden location data is removed
      let small = null; try { small = await thumb(f, 1600, .84, true); } catch {}
      if (!small && f.size > 8 * 1024 * 1024) { status.textContent = 'Please choose a photo under 8 MB.'; status.className = 'rsvp-status err'; return; }
      const fd = new FormData(); fd.append('g', guest.token); fd.append('file', small || f, 'photo');
      try { const t = await thumb(f); if (t) fd.append('thumb', t, 'thumb.webp'); } catch {}
      try {
        const r = await fetch(`/api/i/${encodeURIComponent(slug)}/photo`, { method: 'POST', body: fd });
        const j = await r.json().catch(() => ({})); if (!r.ok) throw new Error(j.error || 'Upload failed. Please try again.');
        status.textContent = 'Thank you! Your photo will appear after the hosts approve it.'; file.value = '';
      } catch (err) { status.textContent = err.message; status.className = 'rsvp-status err'; }
    });
    sec.append(h('div', { class: 'rsvp-form mem-up' }, h('div', { class: 'field' }, h('label', { for: 'mem-file', text: 'Share a photo from the celebration' }), file), status));
  }

  const rsvp = root.querySelector('.sec-rsvp'), closing = root.querySelector('.sec-closing');
  (closing || rsvp)?.before ? (closing ? closing.before(sec) : rsvp.after(sec)) : root.append(sec);

  if (m.show) fetch(`/api/i/${encodeURIComponent(slug)}/memories`).then(r => r.ok ? r.json() : null).then(d => {
    if (!d?.show) return;
    if (d.videoUrl && /^https:\/\/(www\.)?(youtube\.com|youtu\.be|drive\.google\.com)\//.test(d.videoUrl)) feed.append(h('p', {}, h('a', { class: 'btn btn-burgundy', href: d.videoUrl, target: '_blank', rel: 'noopener' }, 'Watch the celebration video')));
    if (d.photos?.length) feed.append(h('div', { class: 'mem-photos' }, d.photos.map(p => h('a', { href: `/mem/${p.id}`, target: '_blank', rel: 'noopener', class: 'mem-ph' }, h('img', { src: `/mem/${p.id}?s=t`, alt: p.by ? `Photo shared by ${p.by}` : 'Shared photo', loading: 'lazy', width: '400', height: '400' })))));
    if (d.wishes?.length) feed.append(h('ul', { class: 'mem-wishes' }, d.wishes.map(w => h('li', {}, h('p', { text: w.message }), h('b', { text: `— ${w.name}` })))));
  }).catch(() => {});
}

async function thumb(f, max = 800, q = .82, jpeg = false) {
  const bmp = await createImageBitmap(f, { imageOrientation: 'from-image' });
  const s = Math.min(1, max / Math.max(bmp.width, bmp.height));
  const c = document.createElement('canvas'); c.width = Math.round(bmp.width * s); c.height = Math.round(bmp.height * s);
  c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height);
  const webp = await new Promise(res => c.toBlob(b => res(b && b.type === 'image/webp' ? b : null), 'image/webp', q));
  return webp || !jpeg ? webp : new Promise(res => c.toBlob(b => res(b && b.type === 'image/jpeg' ? b : null), 'image/jpeg', q));   // older iPhones cannot make WebP
}
