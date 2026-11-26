// NYOTLY Invitation Engine — InvitationEditor / OwnerManagementPage.
// Access: /manage#t=<secret>. The token stays in the URL fragment, which browsers
// never send to the server, and is passed to the API only in an Authorization header.
// Manual save: edits stay a local draft until "Save changes" publishes a new version.
import { getTemplate } from './templates/registry.js';
import { validateContent, newId } from './schema.js';
import { renderInvitation, defaultImageResolver, h } from './render.js';
import { rsvpSection } from './rsvp.js';
import { resolveTrack, trackFiles } from './music/library.js';

const app = document.getElementById('ed-app');
let token = new URLSearchParams(location.hash.slice(1)).get('t') || '';
const api = (path, init = {}) => fetch(`/api/manage${path}`, { ...init, headers: { ...(init.headers || {}), Authorization: `Bearer ${token}` } });
const clone = o => JSON.parse(JSON.stringify(o));
const store = {
  get(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
  del(k) { try { localStorage.removeItem(k); } catch {} }
};

let S; // editor state

function fatal(title, text) {
  app.replaceChildren(h('div', { class: 'boot' }, h('div', {},
    h('img', { class: 'boot-seal', src: '/seal.webp', alt: '', width: '72', height: '72', style: 'animation:none' }),
    h('h1', { text: title }), h('p', { text }), h('p', {}, h('a', { href: '/' }, 'Go to NYOTLY')))));
}

/* ───────── toast ───────── */
let toastEl, toastTimer;
function toast(msg, kind = '') {
  toastEl ||= document.body.appendChild(h('div', { class: 'ed-toast', role: 'status', 'aria-live': 'polite' }));
  toastEl.className = `ed-toast show ${kind}`; toastEl.textContent = msg;
  clearTimeout(toastTimer); toastTimer = setTimeout(() => toastEl.classList.remove('show'), 3200);
}

/* ───────── media ───────── */
const blobCache = new Map();
async function mediaUrl(id, thumb = true) {
  const key = id + (thumb ? ':t' : '');
  if (blobCache.has(key)) return blobCache.get(key);
  const r = await api(`/media/${id}${thumb ? '?s=t' : ''}`);
  if (!r.ok) return null;
  const url = URL.createObjectURL(await r.blob());
  blobCache.set(key, url); return url;
}
function refPreview(ref, imgEl) {
  imgEl.removeAttribute('src');
  if (!ref) return;
  if (ref.startsWith('asset:')) { const r = defaultImageResolver(S.config)(ref); if (r) { imgEl.src = r.src.replace('.webp', '-800.webp'); imgEl.alt = r.alt; } return; }
  if (ref.startsWith('media:')) mediaUrl(ref.slice(6)).then(u => { if (u) imgEl.src = u; });
}

async function shrink(file, max, type, q) {
  const bmp = await createImageBitmap(file, { imageOrientation: 'from-image' });
  const scale = Math.min(1, max / Math.max(bmp.width, bmp.height));
  const w = Math.round(bmp.width * scale), hh = Math.round(bmp.height * scale);
  const c = document.createElement('canvas'); c.width = w; c.height = hh;
  c.getContext('2d').drawImage(bmp, 0, 0, w, hh); bmp.close?.();
  const blob = await new Promise(res => c.toBlob(res, type, q));
  return { blob, w, h: hh };
}
async function uploadPhoto(file) {
  if (!/^image\//.test(file.type)) throw new Error('Please choose a photo (JPG, PNG or WebP).');
  if (file.size > 25 * 1024 * 1024) throw new Error('That photo is too large. Please choose one under 25 MB.');
  let main, thumb;
  try {
    main = await shrink(file, 2000, 'image/webp', .86);
    if (!main.blob || main.blob.type !== 'image/webp') main = await shrink(file, 2000, 'image/jpeg', .86); // older Safari
    thumb = await shrink(file, 800, 'image/webp', .8);
  } catch { throw new Error('This photo format is not supported. Please choose a JPG or PNG.'); }
  // Re-encoding through a canvas also removes hidden location (EXIF) data.
  const fd = new FormData();
  fd.append('file', main.blob, 'photo');
  if (thumb.blob && thumb.blob.type === 'image/webp') fd.append('thumb', thumb.blob, 'thumb.webp');
  fd.append('width', String(main.w)); fd.append('height', String(main.h));
  const r = await api('/media', { method: 'POST', body: fd });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error || 'Upload failed. Please try again.');
  S.media.unshift({ id: j.id });
  return j.ref;
}

/* ───────── state helpers ───────── */
const getAt = (obj, path) => path.split('.').reduce((o, k) => (o == null ? o : o[k]), obj);
function setAt(obj, path, val) { const ks = path.split('.'); const last = ks.pop(); const t = ks.reduce((o, k) => o[k], obj); t[last] = val; }
const isDirty = () => JSON.stringify(S.draft) !== JSON.stringify(S.base);
let backupTimer;
function changed(rerender) {
  S.validation = validateContent(S.config.schema, S.draft);
  const dirty = isDirty();
  S.statusEl.textContent = dirty ? 'Unsaved changes' : 'All changes saved';
  S.statusEl.className = `ed-status ${dirty ? 'dirty' : 'saved'}`;
  S.saveBtns.forEach(b => { b.disabled = !dirty || S.saving; });
  clearTimeout(backupTimer);
  backupTimer = setTimeout(() => { dirty ? store.set(S.backupKey, { baseVersion: S.version, draft: S.draft }) : store.del(S.backupKey); }, 300);
  if (rerender) renderPanel(); else refreshErrors();
}
function errorsFor(path) { return (S.validation?.errors || []).filter(e => e.path === path); }
function refreshErrors() {
  S.panel.querySelectorAll('[data-path]').forEach(el => {
    const path = el.dataset.path, box = el.querySelector(':scope > .ed-err');
    const es = (S.touched.has(path) || S.showAllErrors) ? errorsFor(path) : [];
    if (box) { box.textContent = es.map(e => e.message).join(' '); box.hidden = !es.length; }
    el.classList.toggle('has-err', es.length > 0);
  });
  S.tabs.querySelectorAll('[data-sec]').forEach(t => {
    const bad = S.showAllErrors && (S.validation?.errors || []).some(e => e.path.split('.')[0] === t.dataset.sec);
    t.classList.toggle('has-err', bad);
  });
}

/* ───────── field widgets ───────── */
let uid = 0;
function fieldWidget(f, path) {
  if (f.type === 'id') return null;   // internal identifier, never shown
  const id = `f${++uid}`;
  const val = getAt(S.draft, path);
  const wrap = h('div', { class: `ed-field ed-${f.type}`, 'data-path': path });
  const label = h('label', { for: id, text: f.label });
  const help = f.help ? h('p', { class: 'ed-help', text: f.help }) : null;
  const errBox = h('p', { class: 'ed-err', hidden: true, role: 'alert' });
  const touch = () => { S.touched.add(path); };
  let input;
  switch (f.type) {
    case 'textarea':
      input = h('textarea', { id, rows: '3', maxlength: String(f.max || 300), placeholder: f.placeholder || null });
      input.value = val ?? '';
      break;
    case 'toggle': {
      input = h('input', { id, type: 'checkbox', role: 'switch' }); input.checked = !!val;
      input.addEventListener('change', () => { setAt(S.draft, path, input.checked); touch(); changed(); });
      wrap.append(h('label', { class: 'ed-switch', for: id }, input, h('span', { class: 'ed-switch-ui', 'aria-hidden': 'true' }), h('span', { text: f.label })), errBox);
      return wrap;
    }
    case 'select': {
      input = h('select', { id }, (f.options || []).map(([v, l]) => h('option', { value: v, text: l })));
      input.value = val ?? f.default ?? '';
      input.addEventListener('change', () => { setAt(S.draft, path, input.value); touch(); changed(); });
      wrap.append(label, input);
      if (path === 'music.track') {
        // let the owner listen before choosing (plays only on this button press)
        const btn = h('button', { type: 'button', class: 'ed-btn ed-btn-quiet' }, '▶ Preview track');
        let a = null;
        btn.addEventListener('click', () => {
          if (a && !a.paused) { a.pause(); btn.textContent = '▶ Preview track'; return; }
          const id = input.value === 'auto' ? resolveTrack(S.config, { music: { track: 'auto' } }) : input.value;
          const f = trackFiles(id); a?.pause();
          a = new Audio(document.createElement('audio').canPlayType('audio/webm; codecs="opus"') ? f.webm : f.m4a); a.volume = .5;
          a.play().then(() => { btn.textContent = '❚❚ Stop preview'; }).catch(() => toast('Could not play the preview.', 'bad'));
          a.onended = () => { btn.textContent = '▶ Preview track'; };
        });
        wrap.append(h('div', { class: 'ed-row' }, btn));
      }
      wrap.append(help, errBox);
      return wrap;
    }
    case 'number':
      input = h('input', { id, type: 'number', inputmode: 'numeric', min: String(f.min), max: String(f.max), step: '1' });
      input.value = val ?? f.default ?? f.min;
      input.addEventListener('input', () => { setAt(S.draft, path, input.value === '' ? NaN : Number(input.value)); changed(); });
      input.addEventListener('blur', () => { touch(); refreshErrors(); });
      wrap.append(label, input, help, errBox); return wrap;
    case 'image': {
      const preview = h('img', { class: 'ed-thumb', alt: '' });
      const empty = h('span', { class: 'ed-thumb-empty', text: 'No photo' });
      const fileIn = h('input', { type: 'file', accept: 'image/jpeg,image/png,image/webp,image/heic', class: 'sr-only', id });
      const busy = h('span', { class: 'ed-busy', hidden: true, text: 'Uploading…' });
      const sync = () => { const v = getAt(S.draft, path); empty.hidden = !!v; preview.hidden = !v; refPreview(v, preview); removeBtn.hidden = !v; };
      const removeBtn = h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => { setAt(S.draft, path, ''); touch(); sync(); changed(); } }, 'Remove');
      fileIn.addEventListener('change', async () => {
        const file = fileIn.files[0]; fileIn.value = '';
        if (!file) return;
        busy.hidden = false;
        try { const ref = await uploadPhoto(file); setAt(S.draft, path, ref); touch(); sync(); changed(); toast('Photo uploaded. Remember to save.'); }
        catch (e) { toast(e.message, 'bad'); }
        finally { busy.hidden = true; }
      });
      const chooser = h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => openLibrary(ref => { setAt(S.draft, path, ref); touch(); sync(); changed(); }) }, 'Choose existing');
      wrap.append(h('span', { class: 'ed-label', text: f.label }),
        h('div', { class: 'ed-image' }, h('div', { class: 'ed-thumb-box' }, preview, empty),
          h('div', { class: 'ed-image-actions' }, h('label', { class: 'ed-btn', for: id }, 'Upload photo'), fileIn, chooser, removeBtn, busy)), help, errBox);
      sync(); return wrap;
    }
    default:
      input = h('input', { id, type: { date: 'date', time: 'time', url: 'url', link: 'url', phone: 'tel' }[f.type] || 'text', maxlength: f.max ? String(f.max) : null, placeholder: f.placeholder || null, autocomplete: 'off', inputmode: { url: 'url', link: 'url', phone: 'tel' }[f.type] || null });
      input.value = val ?? '';
  }
  input.addEventListener('input', () => { setAt(S.draft, path, input.value); changed(); });
  input.addEventListener('blur', () => { touch(); refreshErrors(); });
  wrap.append(label, input, help, errBox);
  return wrap;
}

function listWidget(f, path) {
  const items = getAt(S.draft, path) || [];
  const box = h('div', { class: 'ed-list', 'data-path': path });
  const move = (i, d) => { const a = getAt(S.draft, path); const j = i + d; if (j < 0 || j >= a.length) return; [a[i], a[j]] = [a[j], a[i]]; changed(true); };
  items.forEach((item, i) => {
    const title = item.name || item.caption || `${f.itemLabel} ${i + 1}`;
    box.append(h('fieldset', { class: 'ed-item' },
      h('legend', {}, h('span', { text: `${f.itemLabel} ${i + 1}` }), h('small', { text: title !== `${f.itemLabel} ${i + 1}` ? ` · ${title}` : '' })),
      h('div', { class: 'ed-item-tools' },
        h('button', { type: 'button', class: 'ed-icon', 'aria-label': `Move ${f.itemLabel} ${i + 1} up`, disabled: i === 0, onclick: () => move(i, -1) }, '↑'),
        h('button', { type: 'button', class: 'ed-icon', 'aria-label': `Move ${f.itemLabel} ${i + 1} down`, disabled: i === items.length - 1, onclick: () => move(i, 1) }, '↓'),
        h('button', { type: 'button', class: 'ed-icon ed-danger', 'aria-label': `Remove ${f.itemLabel} ${i + 1}`, onclick: () => { if (confirm(`Remove ${f.itemLabel.toLowerCase()} ${i + 1}?`)) { getAt(S.draft, path).splice(i, 1); changed(true); } } }, '✕')),
      f.itemFields.map(sf => fieldWidget(sf, `${path}.${i}.${sf.key}`))));
  });
  const blank = () => Object.fromEntries(f.itemFields.map(sf => [sf.key, sf.type === 'id' ? newId() : sf.type === 'toggle' ? !!sf.default : sf.type === 'select' ? (sf.default ?? sf.options?.[0]?.[0] ?? '') : '']));
  box.append(h('button', { type: 'button', class: 'ed-btn ed-add', disabled: items.length >= f.maxItems,
    onclick: () => { getAt(S.draft, path).push(blank()); changed(true); requestAnimationFrame(() => box.querySelector('.ed-item:last-of-type input')?.focus()); } },
    items.length >= f.maxItems ? `Maximum ${f.maxItems} reached` : `+ Add ${f.itemLabel.toLowerCase()}`),
  h('p', { class: 'ed-err', hidden: true }));
  return box;
}

/* ───────── library dialog ───────── */
function openLibrary(onPick) {
  const grid = h('div', { class: 'ed-lib' });
  const dlg = h('dialog', { class: 'ed-dialog', 'aria-label': 'Choose a photo' },
    h('div', { class: 'ed-dialog-head' }, h('h2', { text: 'Choose a photo' }), h('button', { type: 'button', class: 'ed-icon', 'aria-label': 'Close', onclick: () => dlg.close() }, '✕')), grid);
  const pick = ref => { onPick(ref); dlg.close(); };
  const add = (ref, label) => { const im = h('img', { alt: label || '' }); refPreview(ref, im); grid.append(h('button', { type: 'button', class: 'ed-lib-item', 'aria-label': label || 'Use this photo', onclick: () => pick(ref) }, im)); };
  if (!S.media.length && !Object.keys(S.config.assets).length) grid.append(h('p', { text: 'No photos yet. Use “Upload photo”.' }));
  S.media.forEach(m => add(`media:${m.id}`, 'Your photo'));
  if (S.media.length) grid.append(h('p', { class: 'ed-lib-sep', text: 'Design artwork' }));
  Object.entries(S.config.assets).forEach(([k, a]) => add(`asset:${k}`, a.alt));
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg); dlg.showModal();
}

/* ───────── panels ───────── */
function sectionPanel(sec) {
  const parts = [h('h2', { class: 'ed-h2', text: sec.label })];
  if (sec.toggleable) {
    const path = `${sec.key}.show`, id = `show-${sec.key}`;
    const cb = h('input', { id, type: 'checkbox', role: 'switch' }); cb.checked = getAt(S.draft, path) !== false;
    cb.addEventListener('change', () => { setAt(S.draft, path, cb.checked); changed(true); });
    parts.push(h('label', { class: 'ed-switch ed-show', for: id }, cb, h('span', { class: 'ed-switch-ui', 'aria-hidden': 'true' }), h('span', { text: 'Show this section on the invitation' })));
    if (!cb.checked) { parts.push(h('p', { class: 'ed-muted', text: 'This section is hidden from guests. Turn it on to edit and show it.' })); return parts; }
  }
  let grp = null;
  for (const f of sec.fields) { if (f.group && f.group !== grp) { grp = f.group; parts.push(h('h3', { class: 'ed-group', text: f.group })); }
    parts.push(f.type === 'list' ? h('div', { class: 'ed-field' }, h('span', { class: 'ed-label', text: f.label }), listWidget(f, `${sec.key}.${f.key}`)) : fieldWidget(f, `${sec.key}.${f.key}`)); }
  return parts;
}

async function responsesPanel() {
  const box = h('div', {}, h('h2', { class: 'ed-h2', text: 'RSVP responses' }), h('p', { class: 'ed-muted', text: 'Loading…' }));
  (async () => {
    const r = await api('/rsvps'); const j = await r.json().catch(() => null);
    if (!r.ok || !j) { box.lastChild.textContent = 'Could not load responses.'; return; }
    const csv = () => {
      const esc = v => { let s = String(v ?? ''); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; return `"${s.replace(/"/g, '""')}"`; };
      const dx = d => d || {};
      const lines = [['Name', 'Attending', 'Guests', 'Functions', 'Dietary', 'Accessibility', 'Needs stay', 'Needs transport', 'Message', 'Received'], ...j.responses.map(x => [x.guest_name, x.attending ? 'Yes' : 'No', x.guest_count, (dx(x.details).functions || []).join('; '), dx(x.details).diet || '', dx(x.details).accessibility || '', dx(x.details).stay ? 'Yes' : '', dx(x.details).transport ? 'Yes' : '', x.message || '', new Date(x.created_at).toLocaleString('en-IN')])];
      const blob = new Blob(['﻿' + lines.map(l => l.map(esc).join(',')).join('\r\n')], { type: 'text/csv' });
      const a = h('a', { href: URL.createObjectURL(blob), download: `rsvps-${S.slug}.csv` }); document.body.append(a); a.click(); a.remove();
    };
    box.lastChild.replaceWith(
      h('div', { class: 'ed-stats' },
        h('div', {}, h('b', { text: String(j.headcount) }), h('span', { text: 'Guests coming' })),
        h('div', {}, h('b', { text: String(j.attending) }), h('span', { text: 'Accepted' })),
        h('div', {}, h('b', { text: String(j.declined) }), h('span', { text: 'Declined' }))),
      j.total ? h('button', { type: 'button', class: 'ed-btn', onclick: csv }, 'Download as spreadsheet (CSV)') : h('p', { class: 'ed-muted', text: 'No responses yet. Share your guest link to start receiving RSVPs.' }),
      h('ul', { class: 'ed-rsvps' }, j.responses.map(x => h('li', {},
        h('div', {}, h('b', { text: x.guest_name }), h('span', { class: x.attending ? 'yes' : 'no', text: x.attending ? ` · Attending (${x.guest_count})` : ' · Declined' })),
        x.details ? h('p', { class: 'ed-muted', text: [x.details.functions?.length ? 'Functions: ' + x.details.functions.join(', ') : '', x.details.diet ? 'Dietary: ' + x.details.diet : '', x.details.accessibility ? 'Accessibility: ' + x.details.accessibility : '', x.details.stay ? 'Needs stay' : '', x.details.transport ? 'Needs transport' : ''].filter(Boolean).join(' · ') }) : null,
        x.message ? h('p', { text: x.message }) : null,
        h('small', { text: new Date(x.created_at).toLocaleString('en-IN', { dateStyle: 'medium', timeStyle: 'short' }) })))));
  })();
  return [box];
}

function securityPanel() {
  const out = h('div', { class: 'ed-linkbox', hidden: true });
  return [h('h2', { class: 'ed-h2', text: 'Links & security' }),
    !S.paid ? h('div', { class: 'ed-card' }, h('h3', { text: 'Guest link' }), h('p', { class: 'ed-muted', text: 'Your guest link becomes active as soon as the invitation is published. Until then nobody else can open it.' }),
      h('code', { class: 'ed-url', text: S.guestUrl }), h('div', { class: 'ed-row' }, h('button', { type: 'button', class: 'ed-btn ed-publish', onclick: openPublish }, 'Publish & share'))) :
    h('div', { class: 'ed-card' }, h('h3', { text: 'Guest link (public)' }), h('p', { class: 'ed-muted', text: 'Share this with your guests. They can view the invitation and RSVP, but cannot edit anything.' }),
      h('code', { class: 'ed-url', text: S.guestUrl }), h('div', { class: 'ed-row' },
        h('button', { type: 'button', class: 'ed-btn', onclick: () => copy(S.guestUrl, 'Guest link copied.') }, 'Copy guest link'),
        h('a', { class: 'ed-btn ed-btn-quiet', href: S.guestUrl, target: '_blank', rel: 'noopener' }, 'Open guest page'))),
    h('div', { class: 'ed-card' }, h('h3', { text: 'Your private management link' }),
      h('p', { class: 'ed-muted', text: 'Anyone with this page’s link can edit your invitation. Keep it private. If you shared it by mistake, create a new one — the old link stops working immediately.' }),
      h('button', { type: 'button', class: 'ed-btn ed-danger-btn', onclick: async () => {
        if (!confirm('Create a new private link? Your current link will stop working immediately.')) return;
        const r = await api('/rotate', { method: 'POST' }); const j = await r.json().catch(() => ({}));
        if (!r.ok) { toast(j.error || 'Could not create a new link.', 'bad'); return; }
        token = new URLSearchParams(new URL(j.manageUrl).hash.slice(1)).get('t');
        history.replaceState(null, '', '/manage' + new URL(j.manageUrl).hash); // keep this tab working with the new token
        try { const key = 'nyotly-my-invitations', l = JSON.parse(localStorage.getItem(key) || '[]'); l.forEach(x => { if (x.slug === S.slug) x.manage = '/manage' + new URL(j.manageUrl).hash; }); localStorage.setItem(key, JSON.stringify(l)); } catch {}
        out.replaceChildren(h('p', { text: 'Your new private link — copy and keep it safe:' }), h('code', { class: 'ed-url', text: j.manageUrl }),
          h('button', { type: 'button', class: 'ed-btn', onclick: () => copy(j.manageUrl, 'New private link copied.') }, 'Copy new link'));
        out.hidden = false; toast('New private link created. The old one no longer works.');
      } }, 'Create a new private link'), out)];
}

async function copy(text, msg) {
  try { await navigator.clipboard.writeText(text); toast(msg); }
  catch { prompt('Copy this link:', text); }
}

function renderPanel() {
  S.panel.replaceChildren(...(S.tab === 'responses' ? [] : S.tab === 'security' ? securityPanel() : sectionPanel(S.config.schema.sections.find(s => s.key === S.tab))));
  if (S.tab === 'responses') responsesPanel().then(p => S.panel.replaceChildren(...p));
  S.tabs.querySelectorAll('button').forEach(b => b.setAttribute('aria-selected', String(b.dataset.tab === S.tab)));
  refreshErrors();
}

/* ───────── publish (payment) ───────── */
const SUPPORT = 'support@nyotly.com';
function openPublish() {
  if (isDirty()) { toast('Please save your changes first.', 'bad'); return; }
  const subject = `Publish my invitation (${S.slug})`;
  const body = `Hello NYOTLY,\n\nI would like to publish my invitation.\nDesign: ${S.config.name}\nInvitation: ${S.guestUrl}\n\nThank you.`;
  const dlg = h('dialog', { class: 'ed-dialog', 'aria-label': 'Publish your invitation' },
    h('h2', { class: 'ed-h2', text: 'Publish & share' }),
    S.price ? h('p', { class: 'ed-price' }, h('b', { text: `₹${S.price}` }), ' one-time · inclusive of applicable taxes') : null,
    h('ul', { class: 'ed-list' }, h('li', { text: 'Your guest link goes live — share it on WhatsApp and anywhere else.' }), h('li', { text: 'Keep editing any time; guests see changes after you save.' }), h('li', { text: 'RSVPs, music, maps and countdowns all switch on for guests.' })),
    h('div', { class: 'ed-note' }, h('b', { text: 'Online payment is opening very soon. ' }), 'To publish today, email us your invitation link — we’ll send a secure payment request and activate your invitation within a few hours. Never share your private editing link with anyone, including us.'),
    h('div', { class: 'ed-row' },
      h('a', { class: 'ed-btn', href: `mailto:${SUPPORT}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}` }, 'Email us to publish'),
      h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => copy(S.guestUrl, 'Invitation link copied — paste it in your email.') }, 'Copy invitation link'),
      h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => dlg.close() }, 'Close')));
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg); dlg.showModal();
}

/* Remember invitations on this device so the owner can find them again from My Hub (stored only here). */
function rememberInvite(d, config) {
  if (d.isDemo) return;
  try {
    const key = 'nyotly-my-invitations', list = JSON.parse(localStorage.getItem(key) || '[]').filter(x => x.slug !== d.slug);
    list.unshift({ slug: d.slug, name: [d.content?.cover?.partnerA, d.content?.cover?.partnerB].filter(Boolean).join(' & '), design: config.name, manage: '/manage' + location.hash, guest: d.guestUrl, paid: d.paymentStatus !== 'unpaid', at: Date.now() });
    localStorage.setItem(key, JSON.stringify(list.slice(0, 20)));
  } catch { /* private mode: nothing stored */ }
}

/* ───────── preview ───────── */
async function openPreview() {
  const refs = JSON.stringify(S.draft).match(/media:[0-9a-f-]{36}/g) || [];
  await Promise.all(refs.map(r => mediaUrl(r.slice(6), false)));
  const base = defaultImageResolver(S.config);
  const image = ref => ref?.startsWith('media:') ? (blobCache.get(ref.slice(6)) ? { src: blobCache.get(ref.slice(6)), alt: '' } : null) : base(ref);
  if (!document.querySelector(`link[rel="stylesheet"][href="${S.config.theme.stylesheet}"]`)) {
    document.head.append(h('link', { rel: 'stylesheet', href: S.config.theme.fonts }), h('link', { rel: 'stylesheet', href: S.config.theme.stylesheet }));
  }
  const view = renderInvitation({ config: S.config, content: clone(S.draft), isDemo: false, image, shareUrl: null, rsvp: rsvpSection({ slug: S.slug, mode: 'preview' }) });
  const dlg = h('dialog', { class: 'ed-preview', 'data-theme': S.config.id, 'aria-label': 'Invitation preview' },
    h('div', { class: 'ed-preview-bar' }, h('span', { text: isDirty() ? 'Preview — includes unsaved changes' : 'Preview' }),
      h('button', { type: 'button', class: 'ed-btn ed-btn-light', onclick: () => dlg.close() }, 'Close preview')),
    view.el);
  dlg.addEventListener('close', () => { view.destroy(); dlg.remove(); });
  document.body.append(dlg); dlg.showModal();
}

/* ───────── save ───────── */
async function save() {
  if (S.saving || !isDirty()) return;
  S.validation = validateContent(S.config.schema, S.draft);
  if (S.validation.errors.length) {
    S.showAllErrors = true;
    const first = S.validation.errors[0].path.split('.')[0];
    if (S.tab !== first) { S.tab = first; renderPanel(); }
    refreshErrors();
    toast('Please fix the highlighted fields before saving.', 'bad');
    S.panel.querySelector('.has-err')?.scrollIntoView({ behavior: 'smooth', block: 'center' });
    return;
  }
  S.saving = true; S.saveBtns.forEach(b => { b.disabled = true; b.textContent = 'Saving…'; });
  try {
    const r = await api('/content', { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content: S.draft, baseVersion: S.version }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) {
      if (j.errors) { S.showAllErrors = true; S.validation = { errors: j.errors }; refreshErrors(); }
      throw new Error(j.error || 'Could not save. Please try again.');
    }
    S.version = j.version; S.base = clone(j.content); S.draft = clone(j.content);
    store.del(S.backupKey);
    toast('Saved. Guests now see the updated invitation.', 'good');
  } catch (e) { toast(e.message, 'bad'); }
  finally { S.saving = false; S.saveBtns.forEach(b => { b.textContent = 'Save changes'; }); changed(true); }
}

/* ───────── boot ───────── */
async function main() {
  if (!/^[A-Za-z0-9_-]{43}$/.test(token)) return fatal('This link is incomplete', 'Please open the full private link from your order confirmation.');
  let r;
  try { r = await api(''); } catch { return fatal('Connection problem', 'Please check your internet connection and try again.'); }
  if (r.status === 401) return fatal('This link is not valid', 'It may have been replaced with a new one. Please use your latest private link.');
  if (r.status === 429) return fatal('Too many attempts', 'Please wait a few minutes and try again.');
  if (!r.ok) return fatal('Something went wrong', 'Please try again in a moment.');
  const d = await r.json();
  const config = getTemplate(d.templateId);
  if (!config) return fatal('Design unavailable', 'Please contact NYOTLY support.');
  const base = validateContent(config.schema, d.content || {}).value;
  S = { config, slug: d.slug, guestUrl: d.guestUrl, version: d.version, paid: d.paymentStatus !== 'unpaid', price: d.price, isDemo: d.isDemo, base, draft: clone(base), media: d.media || [], tab: config.schema.sections[0].key,
        touched: new Set(), showAllErrors: false, saving: false, backupKey: `nyotly-draft-${d.slug}` };

  rememberInvite(d, config);
  const backup = store.get(S.backupKey);
  const c = base.cover;
  S.statusEl = h('span', { class: 'ed-status saved', role: 'status', 'aria-live': 'polite', text: 'All changes saved' });
  const saveTop = h('button', { type: 'button', class: 'ed-btn ed-save', disabled: true, onclick: save }, 'Save changes');
  const saveBottom = h('button', { type: 'button', class: 'ed-btn ed-save', disabled: true, onclick: save }, 'Save changes');
  S.saveBtns = [saveTop, saveBottom];
  S.tabs = h('nav', { class: 'ed-tabs', 'aria-label': 'Invitation sections', role: 'tablist' },
    [...config.schema.sections.map(s => [s.key, s.label]), ['responses', 'Responses'], ['security', 'Links & security']].map(([k, l]) =>
      h('button', { type: 'button', role: 'tab', 'data-tab': k, 'data-sec': k, onclick: () => { S.tab = k; renderPanel(); S.panel.focus({ preventScroll: true }); scrollTo({ top: 0 }); } }, l)));
  S.panel = h('section', { class: 'ed-panel', tabindex: '-1', 'aria-live': 'off' });

  app.replaceChildren(
    h('header', { class: 'ed-top' },
      h('div', { class: 'ed-brand' }, h('img', { src: '/icon-192.png', alt: '', width: '36', height: '36' }),
        h('div', {}, h('p', { class: 'ed-kicker', text: d.isDemo ? `Demo invitation · ${config.name}` : S.paid ? `${config.name} · design locked` : `${config.name} · draft (only you can see it)` }), h('h1', { text: `${c.partnerA} & ${c.partnerB}` }))),
      h('div', { class: 'ed-actions' }, S.statusEl,
        h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: openPreview }, 'Preview'),
        S.paid ? h('button', { type: 'button', class: 'ed-btn ed-btn-quiet ed-hide-sm', onclick: () => copy(S.guestUrl, 'Guest link copied.') }, 'Copy guest link')
          : h('button', { type: 'button', class: 'ed-btn ed-publish ed-hide-sm', onclick: openPublish }, S.price ? `Publish · ₹${S.price}` : 'Publish'),
        saveTop)),
    !S.paid ? h('div', { class: 'ed-banner ed-draft', role: 'region', 'aria-label': 'Draft invitation' },
      h('span', {}, h('b', { text: 'Draft · only you can see this invitation. ' }), 'Edit everything and use Preview. Guests can open it once it is published', S.price ? ` (₹${S.price}).` : '.'),
      h('button', { type: 'button', class: 'ed-btn', onclick: openPublish }, 'Publish & share')) : null,
    backup && backup.baseVersion === S.version && JSON.stringify(backup.draft) !== JSON.stringify(base)
      ? h('div', { class: 'ed-banner', role: 'region', 'aria-label': 'Unsaved draft found' }, h('span', { text: 'You have unsaved changes from an earlier visit.' }),
          h('button', { type: 'button', class: 'ed-btn', onclick: e => { S.draft = validateContent(config.schema, backup.draft).value; e.target.closest('.ed-banner').remove(); changed(true); toast('Unsaved changes restored. Save to publish them.'); } }, 'Restore'),
          h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: e => { store.del(S.backupKey); e.target.closest('.ed-banner').remove(); } }, 'Discard'))
      : null,
    S.tabs,
    h('main', { class: 'ed-main' }, S.panel),
    h('footer', { class: 'ed-bottom' },
      h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: openPreview }, 'Preview'),
      S.paid ? h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => copy(S.guestUrl, 'Guest link copied.') }, 'Copy link')
        : h('button', { type: 'button', class: 'ed-btn ed-publish', onclick: openPublish }, 'Publish'),
      saveBottom));

  addEventListener('beforeunload', e => { if (isDirty()) { e.preventDefault(); e.returnValue = ''; } });
  addEventListener('keydown', e => { if ((e.metaKey || e.ctrlKey) && e.key === 's') { e.preventDefault(); save(); } });
  renderPanel(); changed();
}
main().catch(() => fatal('Something went wrong', 'Please refresh the page.'));
