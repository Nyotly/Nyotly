// The PDF a guest opens from the link in the invitation message (/i/<name>?pdf). It is made on the guest's own phone from exactly what this
// link may show (one family's card, or one guest's functions), so it is always up to date and no copy is kept anywhere.
import { h } from '../render.js';
import { functionNames } from '../library/host.js';
import { fromContent } from './from.js';
import { buildPdf } from './build.js';
import { LOOK } from '../studio/looks.js';

export async function guestPdf({ app, config, content, guest = null }) {
  const u = new URL(location.href), look = u.searchParams.get('pdf') || ''; u.searchParams.delete('pdf'); const site = u.href;
  if (guest?.functions?.length && content.events?.items) { const n = functionNames(content), items = content.events.items.map((e, i) => ({ ...e, name: n[i] || e.name })).filter(e => guest.functions.includes(e.name)); if (items.length) content = { ...content, events: { ...content.events, items } }; }
  const d = { off: 0, phone: '', photo: '', map: '', city: '', time: '', date: '', notes: {}, ppl: {}, fns: [], b: '', ...fromContent(content, { id: config.id, occasion: content.studio?.doc?.occ || config.occasion, web: site }), src: { name: '' } };   // src: filled in from a website, so every note is kept
  if (Object.hasOwn(LOOK, look)) d.look = look;
  if (d.pic) d.photo = `/media/${encodeURIComponent(d.pic.slice(6))}`;
  await Promise.all(['/fonts/fonts.css', '/engine/pdf/guest.css'].map(href => new Promise(r => { const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = r; document.head.append(l); })));
  const names = [d.a, d.b].filter(Boolean).join(' & '), open = () => h('a', { class: 'gp-line', href: site }, 'Open the invitation website'); document.title = `${names} · PDF invitation`; document.body.classList.add('gp');
  const page = (...kids) => app.replaceChildren(h('main', { class: 'gp-in' }, h('header', {}, h('h1', { text: names }), ...kids)));
  page(h('p', { role: 'status', text: 'Preparing your PDF invitation…' }), open());
  try {
    const { file, title, shots } = await buildPdf(d, { shots: true }), url = URL.createObjectURL(file), share = navigator.canShare?.({ files: [file] });
    page(h('p', { text: `PDF invitation · ${shots.length} pages · ${(file.size / 1048576).toFixed(1)} MB` }), h('div', { class: 'gp-acts' }, h('a', { class: 'gp-go', href: url, download: file.name }, 'Save the PDF'), share ? h('button', { type: 'button', class: 'gp-line', onclick: () => navigator.share({ files: [file], title }).catch(() => {}) }, 'Send the PDF') : null, open()));
    app.firstChild.append(h('div', { class: 'gp-pages' }, shots.map((src, i) => h('img', { src, alt: `Page ${i + 1} of the invitation` }))));
  } catch (e) { console.error(e); page(h('p', { role: 'alert', text: 'The PDF could not be made on this phone. The invitation website has every detail.' }), open()); }
}
