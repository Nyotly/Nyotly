// NYOTLY Invitation Engine — InvitationEditor / OwnerManagementPage.
// Access: /manage#t=<secret>. The token stays in the URL fragment, which browsers
// never send to the server, and is passed to the API only in an Authorization header.
// Manual save: edits stay a local draft until "Save changes" publishes a new version.
import { coverNames, fieldSide, sideOf, sideLinks, FUNCTION_PICKS } from './library/host.js';
import { inviteMessage, waHref } from './library/message.js';
import { shareDialog } from './share.js';
import { openPdf } from './pdf/go.js';
import { PLANS, planOf, upgradeCost } from './studio/plan.js';
import { makeBook } from './book.js';
import { loadTemplate } from './templates/setup.js';
import { validateContent, newId } from './schema.js';
import { renderInvitation, defaultImageResolver, h } from './render.js';
import { stepsFor, pathsOf } from './builder/steps.js';
import { detailsFor, pageOrder } from './library/details.js';
import { journey, ticket, updateTicket, petals, markFilled } from './builder/delight.js';
import { rsvpSection } from './rsvp.js';
import { dressHeirloomCover } from './openings/heirloom.js';
import { resolveTrack, trackFiles } from './songs.js';

const app = document.getElementById('ed-app');
let token = new URLSearchParams(location.hash.slice(1)).get('t') || '';
// Opened from /my-invitations: no private link; the sign-in cookie (HttpOnly) plus the invitation's address.
const sessionSlug = !token ? (new URLSearchParams(location.hash.slice(1)).get('inv') || '').toLowerCase().replace(/[^a-z0-9-]/g, '') : '';
const api = (path, init = {}) => fetch(`/api/manage${path}`, { ...init, credentials: 'same-origin',
  headers: { ...(init.headers || {}), ...(sessionSlug ? { 'X-Nyotly-Invitation': sessionSlug } : { Authorization: `Bearer ${token}` }) } });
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
  if (ref.startsWith('asset:')) { const r = defaultImageResolver(S.config)(ref); if (r) { imgEl.src = r.srcset ? r.src.replace('.webp', '-800.webp') : r.src; imgEl.alt = r.alt; } return; }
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
// Builder: a section whose on/off switch is not offered in the guided steps (e.g. Family on a wedding) switches itself on
// as soon as the host fills in one of its details — otherwise what they typed would be saved but never shown to guests.
const filled = (f, v) => f.type === 'list' ? Array.isArray(v) && v.length > 0
  : ['toggle', 'number', 'select'].includes(f.type) ? false : String(v ?? '').trim() !== '' && v !== (f.default ?? '');
function autoShow() {
  let on = false;
  for (const [k, fs] of S.autoSecs || []) {
    const d = S.draft[k]; if (!d || d.show !== false) continue;
    if (fs.some(f => filled(f, d[f.key]))) { d.show = true; on = true; }
  }
  return on;
}
function changed(rerender) {
  if (S.mode === 'builder' && !S.tracked) { S.tracked = true; globalThis.nyTrack?.('personalise_start', { d: S.config?.id }); }   // first edit in the builder
  if (S.mode === 'builder') autoShow();
  S.validation = validateContent(S.config.schema, S.draft);
  if (S.mode === 'builder') { scheduleDraftSave(); scheduleLivePreview(); if (rerender) renderStep(); else refreshErrors(); return; }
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
      if (f.look === 'cards') {   // a question with a few big answers
        const now = val || f.default, box = h('div', { class: 'ed-cards', role: 'radiogroup', 'aria-label': f.label }, f.options.map(([v, l]) => { const r = h('input', { type: 'radio', name: id, value: v }); r.checked = v === now;
          r.addEventListener('change', () => { setAt(S.draft, path, v); touch(); changed(true); S.panel.querySelector(`[data-path="${path}"] input[value="${v}"]`)?.focus({ preventScroll: true }); });
          return h('label', { class: 'ed-card-opt' }, r, h('span', {}, h('b', { text: l }), f.notes?.[v] ? h('small', { text: f.notes[v] }) : null)); }));
        wrap.append(h('span', { class: 'ed-label', text: f.label }), box, ...[help, errBox].filter(Boolean)); return wrap;
      }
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
        const row = h('div', { class: 'ed-row' }, btn);
        wrap.append(row);
        // "Our own song from YouTube": show its link box only when chosen; the preview button is for NYOTLY tracks
        const sync = () => { const yt = input.value === 'youtube'; row.hidden = yt; const box = document.querySelector('[data-path="music.youtube"]'); if (box) box.hidden = !yt; };
        input.addEventListener('change', () => { a?.pause(); btn.textContent = '▶ Preview track'; sync(); });
        requestAnimationFrame(sync);
      }
      wrap.append(...[help, errBox].filter(Boolean));
      return wrap;
    }
    case 'number':
      input = h('input', { id, type: 'number', inputmode: 'numeric', min: String(f.min), max: String(f.max), step: '1' });
      input.value = val ?? f.default ?? f.min;
      input.addEventListener('input', () => { setAt(S.draft, path, input.value === '' ? NaN : Number(input.value)); changed(); });
      input.addEventListener('blur', () => { touch(); refreshErrors(); });
      wrap.append(...[label, input, help, errBox].filter(Boolean)); return wrap;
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
          h('div', { class: 'ed-image-actions' }, h('label', { class: 'ed-btn', for: id }, 'Upload photo'), fileIn, chooser, removeBtn, busy)), ...[help, errBox].filter(Boolean));
      sync(); return wrap;
    }
    default:
      input = h('input', { id, type: { date: 'date', time: 'time', url: 'url', link: 'url', youtube: 'url', phone: 'tel' }[f.type] || 'text', maxlength: f.max ? String(f.max) : null, placeholder: f.placeholder || null, autocomplete: 'off', inputmode: { url: 'url', link: 'url', youtube: 'url', phone: 'tel' }[f.type] || null });
      input.value = val ?? '';
  }
  input.addEventListener('input', () => { setAt(S.draft, path, input.value); changed(); });
  input.addEventListener('blur', () => { touch(); refreshErrors(); });
  wrap.append(...[label, input, help, errBox].filter(Boolean));
  return wrap;
}

/** Whose card is being made: 'bride', 'groom' or 'both'. */
const hostNow = () => sideOf({ side: S.draft?.cover?.hostSide });
/** One family's card: its own fields come first, the other family's are folded away and optional. rows: [{ sec, f, make }] */
function ownSideFirst(rows) {
  const host = hostNow(), other = host === 'bride' ? 'groom' : 'bride', of = r => r.f && fieldSide(r.sec.key, r.f.key);
  if (host === 'both' || !rows.some(r => of(r) === other)) return rows.flatMap(r => r.make());
  const theirs = rows.filter(r => of(r) === other), last = rows.reduce((n, r, i) => of(r) ? i : n, 0), out = [];
  rows.forEach((r, i) => {
    if (of(r) !== other) out.push(...[r.make()].flat());
    if (i !== last) return;
    const filled = theirs.some(r => { const v = getAt(S.draft, `${r.sec.key}.${r.f.key}`); return v && v !== r.f.default; }), key = `side-${theirs[0].sec.key}`;
    const d = h('details', { class: 'ed-other' }, h('summary', { text: `Add the ${other}’s side too (optional)` }), theirs.flatMap(r => r.make())); d.open = (S.openSides ||= {})[key] ?? filled;
    d.addEventListener('toggle', () => { S.openSides[key] = d.open; }); out.push(d);
  });
  return out;
}

/** Usual functions to add with one tap; the wedding itself takes the date and time already given. */
function functionPicks(path) {
  if (S.config.occasion !== 'wedding') return null;
  const have = new Set((getAt(S.draft, path) || []).map(e => String(e.name || '').trim().toLowerCase())), left = FUNCTION_PICKS[hostNow()].filter(n => !have.has(n.toLowerCase()));
  if (!left.length || (getAt(S.draft, path) || []).length >= 16) return null;
  const f = S.config.schema.sections.find(x => x.key === 'events').fields.find(x => x.key === 'items'), cv = S.draft.cover || {};
  return h('div', { class: 'ed-picks' }, h('p', { class: 'ed-help', text: 'Tap the functions you are having. Skip the rest.' }), h('div', { class: 'ed-row' }, left.map(n => h('button', { type: 'button', class: 'ed-pick', onclick: () => {
    const e = Object.fromEntries(f.itemFields.map(sf => [sf.key, sf.type === 'id' ? newId() : sf.default ?? (sf.type === 'toggle' ? false : '')])); e.name = n; if (n === 'Wedding') { e.date = cv.date || ''; e.start = cv.time || ''; }
    if (!Array.isArray(getAt(S.draft, path))) setAt(S.draft, path, []); getAt(S.draft, path).push(e); changed(true); S.panel.querySelector('.ed-pick')?.focus({ preventScroll: true }); } }, `+ ${n}`))));
}
/** Many functions share a place: copy it from a function that already has one. */
function samePlace(path, i) {
  const all = getAt(S.draft, path), e = all[i]; if (e.venue || e.address || e.mapsUrl) return null;
  const seen = new Set(), from = all.filter(o => o !== e && (o.venue || o.address) && !seen.has(o.venue + '|' + o.address) && seen.add(o.venue + '|' + o.address)).slice(0, 4); if (!from.length) return null;
  return h('div', { class: 'ed-picks' }, h('p', { class: 'ed-help', text: 'Same place as another function?' }), h('div', { class: 'ed-row' }, from.map(o => h('button', { type: 'button', class: 'ed-pick', onclick: () => { for (const k of ['venue', 'address', 'mapsUrl']) e[k] = o[k] || ''; changed(true); } }, `${o.venue || o.address}${o.name ? ` (${o.name})` : ''}`))));
}
/* the full message for WhatsApp, from what guests see now (the saved invitation), and the free PDF with the same details */
const about = () => ({ url: S.guestUrl, occasion: S.config.occasion, id: S.config.id }), share = () => shareDialog({ content: S.base, ...about(), sides: sideLinks(S.base, S.guestUrl) });
const pdfBtn = () => h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => { if (isDirty() && !confirm('You have changes that are not saved yet. The PDF uses your saved details. Open it now?')) return; openPdf(sessionSlug ? { inv: sessionSlug } : { manage: `#t=${token}` }); } }, 'Free PDF with these details');
/** One combined card, separate links: each side's guests see their own functions and the shared ones. */
const linkRows = () => { const l = sideLinks(S.draft, S.guestUrl); return l.length ? h('div', { class: 'ed-sidelinks' }, h('h3', { text: 'Separate links for each side' }), h('p', { class: 'ed-muted', text: 'Each side’s guests see their own functions and the shared ones. The main link shows everything.' }),
  l.map(x => h('div', { class: 'ed-row' }, h('b', { text: x.label }), h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => copy(x.url, 'Link copied.') }, 'Copy link'), h('a', { class: 'ed-btn ed-btn-quiet', href: x.url, target: '_blank', rel: 'noopener' }, 'Open')))) : null; };

/** A wedding function needs a name, day, time and place; everything else waits under one line until it is wanted. */
const FN_MAIN = ['id', 'name', 'date', 'start', 'end', 'side', 'venue', 'address', 'mapsUrl'];
function foldMore(path, i, item, els, f) {
  if (path !== 'events.items' || S.config.occasion !== 'wedding') return els;
  const last = `${path}.${i}.`, more = els.filter(el => { const k = el?.dataset?.path; return k && !FN_MAIN.includes(k.replace(last, '')); }); if (!more.length) return els;
  const used = f.itemFields.some(sf => !FN_MAIN.includes(sf.key) && !['toggle', 'select'].includes(sf.type) && item[sf.key]), key = `fn-${item.id || i}`;
  const d = h('details', { class: 'ed-other' }, h('summary', { text: 'More details: photo, dress code, rituals… (optional)' }), more); d.open = (S.openSides ||= {})[key] ?? used;
  d.addEventListener('toggle', () => { S.openSides[key] = d.open; });
  return [...els.filter(el => !more.includes(el)), d];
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
      foldMore(path, i, item, f.itemFields.filter(sf => !(path === 'events.items' && sf.key === 'side' && hostNow() !== 'both' && [undefined, 'both', hostNow()].includes(item.side || undefined))).flatMap(sf => [path === 'events.items' && sf.key === 'venue' && S.config.occasion === 'wedding' ? samePlace(path, i) : null, fieldWidget(sf, `${path}.${i}.${sf.key}`)]), f)));
  });
  const blank = () => Object.fromEntries(f.itemFields.map(sf => [sf.key, sf.type === 'id' ? newId() : sf.type === 'toggle' ? !!sf.default : sf.type === 'select' ? (sf.default ?? sf.options?.[0]?.[0] ?? '') : '']));
  if (path === 'events.items') { const pk = functionPicks(path); if (pk) box.append(pk); }
  box.append(h('button', { type: 'button', class: 'ed-btn ed-add', disabled: items.length >= f.maxItems,
    onclick: () => { const b = blank(); if (path === 'family.members' && hostNow() !== 'both') b.side = hostNow(); getAt(S.draft, path).push(b); changed(true); requestAnimationFrame(() => box.querySelector('.ed-item:last-of-type input')?.focus()); } },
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
  Object.entries(S.config.assets).filter(([, a]) => !a.sample).forEach(([k, a]) => add(`asset:${k}`, a.alt));
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg); dlg.showModal();
}

/* ───────── panels ───────── */
function sectionPanel(sec, inside) {
  const parts = [h('h2', { class: 'ed-h2', text: sec.label })];
  if (sec.toggleable && !inside) {
    const path = `${sec.key}.show`, id = `show-${sec.key}`;
    const cb = h('input', { id, type: 'checkbox', role: 'switch' }); cb.checked = getAt(S.draft, path) !== false;
    cb.addEventListener('change', () => { setAt(S.draft, path, cb.checked); changed(true); });
    parts.push(h('label', { class: 'ed-switch ed-show', for: id }, cb, h('span', { class: 'ed-switch-ui', 'aria-hidden': 'true' }), h('span', { text: 'Show this section on the invitation' })));
    if (!cb.checked) { parts.push(h('p', { class: 'ed-muted', text: 'This section is hidden from guests. Turn it on to edit and show it.' })); return parts; }
  }
  let grp = null;
  parts.push(...ownSideFirst(sec.fields.map(f => ({ sec, f, make: () => { const out = []; if (f.group && f.group !== grp) { grp = f.group; out.push(h('h3', { class: 'ed-group', text: f.group })); }
    out.push(f.type === 'list' ? h('div', { class: 'ed-field' }, h('span', { class: 'ed-label', text: f.label }), listWidget(f, `${sec.key}.${f.key}`)) : fieldWidget(f, `${sec.key}.${f.key}`)); return out; } }))));
  return parts;
}

/* Parts of the page: everything the invitation shows, top to bottom. Switch a part off, move it, open it, or add one from the list below. */
const partName = k => detailsFor(S.config).find(d => d.key === k)?.name || S.config.schema.sections.find(s => s.key === k)?.label || k;
function partsPanel() {
  const secs = Object.fromEntries(S.config.schema.sections.filter(s => !s.internal).map(s => [s.key, s])), D = S.draft, order = pageOrder(S.config, D).filter(k => secs[k]), isOn = k => k === 'cover' || (D[k] && D[k].show !== false && !(secs[k].optional && D[k].show !== true));
  const keep = l => { D.page = { ...(D.page || {}), order: l.filter(k => k !== 'cover' && k !== 'closing') }; };
  const say = h('p', { class: 'sr-only', role: 'status', 'aria-live': 'polite', text: S.partSay || '' }); S.partSay = '';
  const move = (k, d) => { const l = [...order], i = l.indexOf(k), j = i + d; [l[i], l[j]] = [l[j], l[i]]; keep(l); S.partSay = `${partName(k)} moved ${d < 0 ? 'up' : 'down'}.`; changed(true); const b = S.panel.querySelector(`[data-part="${k}"] [data-move="${d}"]`); (b && !b.disabled ? b : S.panel.querySelector(`[data-part="${k}"] .pt-name`))?.focus({ preventScroll: true }); };
  const add = k => { D[k] ||= {}; D[k].show = true; const s = secs[k]; for (const f of s.fields) if (D[k][f.key] === undefined) D[k][f.key] = f.type === 'list' ? [] : f.type === 'toggle' ? !!f.default : f.default ?? '';
    if (s.optional && !D[k].title) D[k].title = partName(k); if (!s.optional && !order.includes(k)) { const near = pageOrder(S.config, { ...D, page: { order: [k] } }), prev = near.slice(0, near.indexOf(k)).reverse().find(x => order.includes(x)), l = [...order]; l.splice(l.indexOf(prev) + 1, 0, k); keep(l); } S.openPart = k; S.partSay = `${partName(k)} added.`; changed(true); requestAnimationFrame(() => S.panel.querySelector(`[data-part="${k}"]`)?.scrollIntoView({ block: 'start', behavior: 'smooth' })); };
  const row = (k, i) => { const fixed = k === 'cover' || k === 'closing', on = isOn(k), open = S.openPart === k && on, id = `part-${k}`;
    const cb = h('input', { id, type: 'checkbox', role: 'switch' }); cb.checked = on; cb.addEventListener('change', () => { D[k].show = cb.checked; S.openPart = cb.checked ? k : null; changed(true); });
    return h('li', { class: `pt-row${on ? '' : ' is-off'}${open ? ' is-open' : ''}`, 'data-part': k },
      h('div', { class: 'pt-top' }, k === 'cover' ? h('span', { class: 'pt-lock', 'aria-hidden': 'true', text: 'Always' }) : h('label', { class: 'ed-switch', for: id }, cb, h('span', { class: 'ed-switch-ui', 'aria-hidden': 'true' }), h('span', { class: 'sr-only', text: `Show ${partName(k)}` })),
        h('button', { type: 'button', class: 'pt-name', 'aria-expanded': String(open), disabled: !on, onclick: () => { S.openPart = open ? null : k; renderPanel(); S.panel.querySelector(`[data-part="${k}"] .pt-name`)?.focus({ preventScroll: true }); } }, h('b', { text: partName(k) }), h('small', { text: !on ? 'Hidden from guests' : open ? 'Close' : 'Edit' })),
        fixed ? null : h('button', { type: 'button', class: 'ed-icon', 'data-move': '-1', 'aria-label': `Move ${partName(k)} up`, disabled: i <= 1, onclick: () => move(k, -1) }, '↑'),
        fixed ? null : h('button', { type: 'button', class: 'ed-icon', 'data-move': '1', 'aria-label': `Move ${partName(k)} down`, disabled: order[i + 1] === 'closing' || i === order.length - 1, onclick: () => move(k, 1) }, '↓')),
      open ? h('div', { class: 'pt-body' }, sectionPanel(secs[k], true).slice(1), secs[k].optional ? h('button', { type: 'button', class: 'ed-btn ed-btn-quiet pt-del', onclick: () => { if (!confirm(`Take “${partName(k)}” out of the invitation? What you wrote in it is kept until you save.`)) return; D[k].show = false; S.openPart = null; changed(true); } }, 'Remove this part') : null) : null); };
  const offer = [...detailsFor(S.config), ...Object.values(secs).filter(s => s.toggleable && !s.optional).map(s => ({ key: s.key, name: s.label, help: EXTRA_HELP[s.key] || '' }))].filter(d => secs[d.key] && !order.includes(d.key) && d.key !== 'custom');
  return [h('h2', { class: 'ed-h2', text: 'Parts of your invitation' }), h('p', { class: 'ed-muted', text: 'Guests see these from top to bottom. Switch a part off, move it with the arrows, or tap it to edit.' }), say, ...[lookCard()].filter(Boolean), h('ol', { class: 'pt-list' }, order.map(row)),
    ...(offer.length ? [h('h3', { class: 'ed-group', text: 'Add more details' }), h('div', { class: 'pt-offer' }, offer.map(d => h('button', { type: 'button', class: 'pt-add', onclick: () => add(d.key) }, h('b', { text: d.name }), d.help ? h('small', { text: d.help }) : null)))] : [])];
}
/* A design that was rebuilt after this invitation was made: the owner keeps the look they chose until they say otherwise, and can always go back. */
function lookCard() {
  const c = S.config, old = !!c.former; if (!c.since || S.isNew || S.isDemo || (!old && Date.parse(S.made) >= Date.parse(c.since))) return null;
  const go = async e => { e.target.disabled = true; const look = old ? 'new' : 'was'; let next;
    try { next = await loadTemplate(c.id, { made: S.made, look }); } catch { e.target.disabled = false; return toast('Could not load the other look. Please try again.', 'bad'); }
    S.draft.page = { ...(S.draft.page || {}), look }; S.config = next; document.querySelectorAll(`link[rel=stylesheet][href="${c.theme.stylesheet}"]`).forEach(l => l.remove());
    S.liveBook?.destroy(); S.liveView?.destroy?.(); S.liveView = S.liveBook = S.liveDoc = null;   // the preview is a page of its own: a new one for the other look
    S.partSay = look === 'new' ? 'New look on. Save to show it to your guests.' : 'Your former look is back. Save to show it to your guests.'; changed(true); S.panel.querySelector('.pt-look button')?.focus({ preventScroll: true }); };
  return h('div', { class: 'pt-look' }, h('b', { text: old ? 'This design has a new look' : 'You are using the new look' }),
    h('p', { class: 'ed-muted', text: old ? 'It has a new opening and new page layouts. Your invitation stays as you made it unless you switch. Your words, photos and replies stay the same.' : 'Your words, photos and replies are the same in both. You can go back whenever you like.' }),
    h('button', { type: 'button', class: 'ed-btn', onclick: go }, old ? 'Try the new look' : 'Go back to my former look'));
}
const EXTRA_HELP = { couple: 'Portraits and a few lines about each', story: 'How you met, the proposal, your milestones', roots: 'Ancestral places, gotra and traditions', family: 'Parents, grandparents and hosts', stay: 'Hotels, rooms, pickups and shuttles', gallery: 'Your photos', faq: 'Questions guests ask', contacts: 'People guests can call', info: 'Parking, children, weather' };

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
        h('button', { type: 'button', class: 'ed-btn', onclick: share }, 'Share on WhatsApp'),
        h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => copy(S.guestUrl, 'Guest link copied.') }, 'Copy guest link'),
        h('a', { class: 'ed-btn ed-btn-quiet', href: S.guestUrl, target: '_blank', rel: 'noopener' }, 'Open guest page')), linkRows()),
    h('div', { class: 'ed-card' }, h('h3', { text: 'PDF invitation, free' }), h('p', { class: 'ed-muted', text: 'The same names, dates, functions and venue as a PDF you can send on WhatsApp. Nothing to type again.' }), h('div', { class: 'ed-row' }, pdfBtn())),
    sessionSlug ? h('div', { class: 'ed-card' }, h('h3', { text: 'Signed in with your mobile number' }),
      h('p', { class: 'ed-muted', text: 'You opened this editor from My Invitations. Guest lists, RSVPs, helpers and receipts are in your dashboard.' }),
      h('a', { class: 'ed-btn', href: `/my-invitations#inv=${sessionSlug}` }, 'Back to dashboard')) :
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
  if (S.mode === 'builder') return renderStep();
  S.panel.replaceChildren(...(S.tab === 'responses' ? [] : S.tab === 'parts' ? partsPanel() : S.tab === 'security' ? securityPanel() : sectionPanel(S.config.schema.sections.find(s => s.key === S.tab))).filter(Boolean));
  if (S.tab === 'responses') responsesPanel().then(p => S.panel.replaceChildren(...p));
  S.tabs.querySelectorAll('button').forEach(b => b.setAttribute('aria-selected', String(b.dataset.tab === S.tab)));
  refreshErrors();
}

/* ───────── publish (payment) ───────── */
// With Razorpay switched on (Worker secrets), the owner pays here; the server verifies the payment with Razorpay
// and publishes. Practice keys (test mode) never publish. Without keys, the email-to-publish path remains.
const SUPPORT = 'support@nyotly.com';
let rzpLoad = null;
const loadRazorpay = () => rzpLoad ||= new Promise((ok, no) => {
  if (globalThis.Razorpay) return ok();
  const s = document.createElement('script'); s.src = 'https://checkout.razorpay.com/v1/checkout.js'; s.async = true;
  s.onload = () => ok(); s.onerror = () => { rzpLoad = null; no(new Error('The payment window could not load. Please check your connection and try again.')); };
  document.head.append(s);
});

function emailPublish(subjectNote = '') {
  const subject = `Publish my invitation (${S.slug})`;
  const body = `Hello NYOTLY,\n\nI would like to publish my invitation.\nDesign: ${S.config.name}\nInvitation: ${S.guestUrl}${subjectNote}\n\nThank you.`;
  return h('a', { class: 'ed-btn' + (S.payments ? ' ed-btn-quiet' : ''), href: `mailto:${SUPPORT}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}` }, S.payments ? 'Need help? Email us' : 'Email us to publish');
}

const MOBILE_OK = v => /^(\+91|91|0)?[6-9][0-9]{9}$/.test(v.replace(/[\s-]/g, '')) || /^\+[1-9][0-9]{7,14}$/.test(v.replace(/[\s-]/g, ''));
/* After a confirmed live payment: the Order ID the customer needs (with their mobile number) to manage the invitation. */
function paidDialog(ref) {
  const dlg = h('dialog', { class: 'ed-dialog', 'aria-label': 'Payment received' },
    h('h2', { class: 'ed-h2', text: 'Payment received — your invitation is live 🎉' }),
    ref ? h('div', { class: 'ed-card' }, h('p', { class: 'ed-muted', text: 'Your Order ID' }), h('code', { class: 'ed-url', text: ref }),
      h('p', { class: 'ed-muted', text: 'Keep it safe. With your mobile number and this Order ID you can open your dashboard (guests, RSVPs, receipt) any time at nyotly.com/my-invitations — no password needed.' }),
      h('div', { class: 'ed-row' }, h('button', { type: 'button', class: 'ed-btn', onclick: () => copy(ref, 'Order ID copied.') }, 'Copy Order ID'),
        h('a', { class: 'ed-btn ed-btn-quiet', href: '/my-invitations' }, 'Open My Invitations'))) : null,
    h('div', { class: 'ed-row' }, h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => dlg.close() }, 'Continue editing')));
  dlg.addEventListener('close', () => location.reload());
  document.body.append(dlg); dlg.showModal();
}

/* Mithila Jodi member offer: the member's own Mithila Jodi mobile number is the code. The server checks it (twice) and sets
   the price; this only shows the answer. `onPrice` refreshes the button and price text of the screen it sits on. */
const payPrice = () => S.member?.price ?? S.price;
function memberField(id, onPrice) {
  S.member = null;
  if (!S.memberOffer || !S.payments) return null;
  const o = S.memberOffer;
  const input = h('input', { type: 'tel', class: 'ed-input', id, inputmode: 'tel', autocomplete: 'off', maxlength: '16', placeholder: 'Mithila Jodi mobile number', 'aria-describedby': `${id}-help` });
  const out = h('p', { class: 'mj-out', role: 'status', 'aria-live': 'polite', hidden: true });
  const show = (t, good) => { out.textContent = t; out.className = `mj-out ${good ? 'good' : 'bad'}`; out.hidden = !t; };
  const apply = h('button', { type: 'button', class: 'ed-btn ed-btn-quiet mj-apply', onclick: async () => {
    const v = input.value.trim();
    if (!/^(\+91|91|0)?[6-9][0-9]{9}$/.test(v.replace(/[\s-]/g, ''))) { show('Please enter the 10-digit mobile number of your Mithila Jodi profile.'); input.focus(); return; }
    apply.disabled = true; apply.textContent = 'Checking…'; show('');
    try {
      const r = await api('/checkout/offer', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ memberMobile: v }) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(j.error || 'We could not check this number. Please try again.');
      if (input.value.trim() !== v) return;
      S.member = { mobile: v, price: j.price }; box.classList.add('is-on');
      show(`Member discount applied: ₹${j.list} is now ₹${j.price}. You save ₹${j.list - j.price}.`, true); onPrice();
    } catch (e) { show(e.message); }
    finally { apply.disabled = false; apply.textContent = 'Apply'; }
  } }, 'Apply');
  input.addEventListener('input', () => { if (S.member) { S.member = null; box.classList.remove('is-on'); onPrice(); } show(''); });
  input.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); apply.click(); } });
  const box = h('div', { class: 'mj-offer' },
    h('label', { for: id }, h('b', { text: 'Mithila Jodi member? ' }), `Get ${o.percent}% off: ₹${o.price} instead of ₹${S.price}`),
    h('div', { class: 'mj-row' }, input, apply), out,
    h('p', { class: 'ed-muted', id: `${id}-help`, text: 'Enter the mobile number you created your Mithila Jodi profile with. We ask Mithila Jodi only whether this number has a profile, nothing else. Once per member.' }));
  return box;
}
const priceLine = (el, tail) => el.replaceChildren(...[S.member ? h('s', { class: 'mj-was', text: `₹${S.price}` }) : null, h('b', { text: `₹${payPrice()}` }), tail].filter(Boolean));

async function payNow(dlg, btn, msg, mobile = '', up = null) {   // up: { plan, done } moves a paid Studio invitation up a level
  // Our <dialog> sits in the browser's top layer, above everything — it must close before Razorpay's window opens,
  // so from then on messages appear as toasts.
  const say = (t, kind = '') => { msg.textContent = t; msg.className = 'ed-paymsg' + (kind ? ' ' + kind : ''); msg.hidden = !t; };
  btn.disabled = true; const label = btn.textContent; btn.textContent = 'Opening secure payment…'; say('');
  const done = () => { btn.disabled = false; btn.textContent = label; };
  try {
    await loadRazorpay();
    const r = await api('/checkout', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ mobile, ...(S.member ? { memberMobile: S.member.mobile } : {}), ...(up ? { upgrade: up.plan } : {}) }) });
    const o = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(o.error || 'Could not start the payment. Please try again.');
    globalThis.nyTrack?.('checkout_start', { d: S.config?.id, price: payPrice() || 0, step: 'razorpay' });
    const rz = new globalThis.Razorpay({
      key: o.keyId, order_id: o.orderId, amount: o.amount, currency: o.currency, name: o.name, description: o.description,
      image: `${location.origin}/icon-192.png`, theme: { color: '#650D25' }, notes: { invitation: S.slug },
      prefill: mobile ? { contact: mobile.replace(/[\s-]/g, '') } : undefined,
      modal: { ondismiss: () => { done(); toast(`Payment window closed. Nothing was charged — tap ${gated() ? 'Pay' : 'Publish'} to try again.`); } },
      handler: async (res) => {
        // A neutral "confirming" screen first; the celebration plays only once the server has verified the payment.
        const start = gated();
        const cel = up ? null : await import('./builder/celebrate.js').then(m => m.open({ config: S.config, draft: S.draft, guestUrl: S.guestUrl, price: payPrice(), start, waText: inviteMessage(S.draft, about()) })).catch(() => null);
        if (!cel) toast('Confirming your payment… please keep this page open.');
        try {
          const v = await api('/checkout/verify', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(res) });
          const j = await v.json().catch(() => ({}));
          if (v.status === 202 && j.pending) { cel?.close(); toast(j.error, 'bad'); return; }
          if (!v.ok || !j.ok) throw new Error(j.error || 'We could not confirm the payment yet. If money was taken, it will be matched automatically or refunded.');
          if (up && j.published) return up.done();
          if (j.published) {
            if (start) { await flushDraft(); store.set(`nyotly-step-${S.slug}`, S.steps[1]?.id); if (!S.isNew) history.replaceState(null, '', `#t=${token}&s=${S.steps[1]?.id || ''}`); }
            if (cel) cel.success({ orderRef: j.orderRef, receipt: j.receipt, mobile: mobile ? prettyMobile(mobile) : '' }); else { toast(start ? 'Payment received — now add your details. 🎉' : 'Payment received — your invitation is now live for guests! 🎉', 'good'); paidDialog(j.orderRef); }
          }
          else { cel?.close(); toast('Practice payment successful (test mode). Nothing was charged and the invitation stays a private draft.', 'good'); }
        } catch (e) { cel?.close(); toast(e.message, 'bad'); }
      },
    });
    rz.on('payment.failed', (e) => toast(`The payment did not go through${e?.error?.description ? ` (${e.error.description})` : ''}. No money was taken — please try again.`, 'bad'));
    dlg?.close();
    rz.open();
  } catch (e) { done(); say(e.message, 'bad'); }
}

function openPublish() {
  if (isDirty()) { toast('Please save your changes first.', 'bad'); return; }
  globalThis.nyTrack?.('checkout_start', { d: S.config?.id, price: S.price || 0 });
  const msg = h('p', { class: 'ed-paymsg', role: 'status', 'aria-live': 'polite', hidden: true });
  const mob = S.payments ? h('input', { type: 'tel', class: 'ed-input', id: 'ed-pay-mobile', inputmode: 'tel', autocomplete: 'tel', maxlength: '20', placeholder: '98765 43210', 'aria-describedby': 'ed-pay-mobile-help' }) : null;
  const payBtn = S.payments ? h('button', { type: 'button', class: 'ed-btn ed-pay', onclick: () => {
    const v = mob.value.trim();
    if (!MOBILE_OK(v)) { msg.textContent = 'Please enter your mobile number — you will use it with your Order ID to manage this invitation.'; msg.className = 'ed-paymsg bad'; msg.hidden = false; mob.focus(); return; }
    payNow(dlg, payBtn, msg, v);
  } }, S.price ? `Pay ₹${S.price} & publish` : 'Pay & publish') : null;
  const priceEl = S.price ? h('p', { class: 'ed-price' }) : null, tail = ' one-time · inclusive of applicable taxes';
  const memberBox = memberField('ed-member-mobile', () => { priceLine(priceEl, tail); payBtn.textContent = `Pay ₹${payPrice()} & publish`; });
  if (priceEl) priceLine(priceEl, tail);
  const dlg = h('dialog', { class: 'ed-dialog', 'aria-label': 'Publish your invitation' },
    h('h2', { class: 'ed-h2', text: 'Publish & share' }),
    priceEl,
    h('ul', { class: 'ed-list' }, h('li', { text: 'Your guest link goes live — share it on WhatsApp and anywhere else.' }), h('li', { text: 'Keep editing any time; guests see changes after you save.' }), h('li', { text: 'RSVPs, music, maps and countdowns all switch on for guests.' })),
    S.payments
      ? h('div', { class: 'ed-note' }, S.payments === 'test' ? h('b', { text: 'Test mode — practice payments only. ' }) : h('b', { text: 'Secure payment by Razorpay. ' }),
          S.payments === 'test' ? 'Use Razorpay test details; no money moves and the invitation is not published.' : 'UPI, cards, net banking and wallets. Your invitation goes live as soon as the payment is confirmed.')
      : h('div', { class: 'ed-note' }, h('b', { text: 'Online payment is opening very soon. ' }), 'To publish today, email us your invitation link — we’ll send a secure payment request and activate your invitation within a few hours. Never share your private editing link with anyone, including us.'),
    mob ? h('div', { class: 'ed-field' }, h('label', { for: 'ed-pay-mobile', text: 'Your mobile number' }), mob, numberEcho(mob),
      h('p', { class: 'ed-muted', id: 'ed-pay-mobile-help', text: 'With this number and your Order ID you can manage guests, RSVPs and your receipt at nyotly.com/my-invitations. No password, no OTP. We store only a protected fingerprint and the last 4 digits.' })) : null,
    memberBox,
    S.payments ? payTerms() : null,
    msg,
    h('div', { class: 'ed-row' },
      payBtn,
      emailPublish(),
      S.payments ? null : h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => copy(S.guestUrl, 'Invitation link copied — paste it in your email.') }, 'Copy invitation link'),
      h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => dlg.close() }, 'Close')));
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg); dlg.showModal();
}

/* Remember invitations on this device so the owner can find them again from My Hub (stored only here). */
function rememberInvite(d, config) {
  if (d.isDemo) return;
  try {
    const key = 'nyotly-my-invitations', list = JSON.parse(localStorage.getItem(key) || '[]').filter(x => x.slug !== d.slug);
    list.unshift({ slug: d.slug, name: coverNames(d.content), design: config.name, manage: (location.pathname === '/build' ? '/build' : '/manage') + location.hash, guest: d.guestUrl, paid: d.paymentStatus !== 'unpaid', at: Date.now() });
    localStorage.setItem(key, JSON.stringify(list.slice(0, 20)));
  } catch { /* private mode: nothing stored */ }
}

/* ───────── preview ───────── */
/** Preview content: what the owner entered; empty names show their field label in brackets — nothing is invented. */
function previewContent() {
  const c = clone(S.draft); const cov = S.config.schema.sections.find(x => x.key === 'cover');
  for (const k of ['partnerA', 'partnerB']) { const f = cov?.fields.find(x => x.key === k); if (f?.required && !String(c.cover?.[k] || '').trim()) c.cover[k] = `[${f.label}]`; }
  return c;
}
async function previewImages() {
  const refs = JSON.stringify(S.draft).match(/media:[0-9a-f-]{36}/g) || [];
  await Promise.all(refs.map(r => mediaUrl(r.slice(6), false)));
  const base = defaultImageResolver(S.config);
  if (!document.querySelector(`link[rel="stylesheet"][href="${S.config.theme.stylesheet}"]`)) {
    document.head.append(h('link', { rel: 'stylesheet', href: S.config.theme.fonts }), h('link', { rel: 'stylesheet', href: S.config.theme.stylesheet }));
  }
  return ref => ref?.startsWith('media:') ? (blobCache.get(ref.slice(6)) ? { src: blobCache.get(ref.slice(6)), alt: '' } : null) : base(ref);
}
async function openPreview() {
  globalThis.nyTrack?.('builder_preview', { d: S.config?.id });
  const image = await previewImages();
  const view = renderInvitation({ config: S.config, content: previewContent(), isDemo: false, image, shareUrl: null, rsvp: rsvpSection({ slug: S.slug, mode: 'preview' }) });
  const box = h('div', { class: 'ed-preview-page' }); let book = null;
  const dlg = h('dialog', { class: 'ed-preview', 'data-theme': S.config.id, 'aria-label': 'Invitation preview' },
    h('div', { class: 'ed-preview-bar' }, h('span', { text: S.mode === 'builder' ? 'Preview — everything entered so far' : isDirty() ? 'Preview — includes unsaved changes' : 'Preview' }),
      h('button', { type: 'button', class: 'ed-btn ed-btn-light', onclick: () => dlg.close() }, S.mode === 'builder' ? 'Back to editing' : 'Close preview')),
    box);
  dlg.addEventListener('close', () => { book?.destroy(); view.destroy(); dlg.remove(); });
  document.body.append(dlg); dlg.showModal();
  const doc = await phonePage(box);
  if (dlg.open) book = placeView(doc, view);
}

/* ───────── save ───────── */
async function save() {
  if (S.saving || !isDirty()) return;
  S.validation = validateContent(S.config.schema, S.draft);
  if (S.validation.errors.length) {
    S.showAllErrors = true;
    const first = S.validation.errors[0].path.split('.')[0];
    if (S.config.schema.sections.find(s => s.key === first)?.optional) { S.tab = 'parts'; S.openPart = first; renderPanel(); } else if (S.tab !== first) { S.tab = first; renderPanel(); }
    refreshErrors();
    toast('Please fix the highlighted fields before saving.', 'bad');
    S.panel.querySelector('.has-err')?.scrollIntoView({ behavior: 'smooth', block: 'center' });
    return;
  }
  S.saving = true; S.saveBtns.forEach(b => { b.disabled = true; b.textContent = 'Saving…'; });
  try {
    const r = await api('/content', { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content: S.draft, baseVersion: S.version, draftRev: S.rev }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) {
      if (j.errors) { S.showAllErrors = true; S.validation = { errors: j.errors }; refreshErrors(); }
      throw new Error(j.error || 'Could not save. Please try again.');
    }
    S.version = j.version; S.base = clone(j.content); S.draft = clone(j.content); if (j.draftRev != null) S.rev = j.draftRev;
    store.del(S.backupKey);
    toast('Saved. Guests now see the updated invitation.', 'good');
  } catch (e) { toast(e.message, 'bad'); }
  finally { S.saving = false; S.saveBtns.forEach(b => { b.textContent = 'Save changes'; }); changed(true); }
}

/* ───────── buying an invitation made in the Studio: a clear summary, then the same verified payment as every design ───────── */
function studioCheckout() {
  const c = S.base.cover, back = `/studio${location.hash.replace(/&.*$/, '')}`;
  if (isDirty() || !S.base.studio?.doc?.secs?.length) { location.replace(back); return; }   // not yet sent for publishing: the Studio checks it first
  app.replaceChildren(h('main', { class: 'ed-main sc-buy', style: 'max-width:560px;margin:0 auto;padding:7vh 20px 60px' },
    h('p', { class: 'ed-kicker', text: 'Your own design' }), h('h1', { style: 'font:400 clamp(2rem,7vw,2.8rem)/1.1 "Instrument Serif",serif;margin:.2em 0 .4em', text: coverNames(S.base) || 'Your invitation' }),
    h('div', { class: 'ed-card' }, h('p', {}, h('b', { text: S.config.occasion === 'wedding' ? 'Wedding invitation website' : 'Invitation website' })),
      h('ul', { class: 'ed-list' }, ['Designed by you in NYOTLY Studio', `${PLANS[planOf(S.base)].name}: ${PLANS[planOf(S.base)].text.toLowerCase()}`, `${S.base.studio.doc.secs.filter(s => !s.hide).length} sections, ready for phones and computers`, 'Your own link, guest replies, maps and music', 'Edit any time after publishing'].map(t => h('li', { text: t }))), S.price ? h('p', { class: 'ed-price' }, h('b', { text: `₹${S.price}` }), ' one-time · inclusive of applicable taxes') : null),
    h('div', { class: 'ed-row', style: 'margin:18px 0 12px' }, h('button', { type: 'button', class: 'ed-btn ed-publish', onclick: openPublish }, S.price ? `Buy & publish · ₹${S.price}` : 'Buy & publish'), h('a', { class: 'ed-btn ed-btn-quiet', href: back }, 'Back to the Studio')),
    h('p', { class: 'ed-muted', text: 'Guests can open your invitation only after the payment is confirmed.' })));
  openPublish();
}

/* a paid Studio invitation that now uses more photos: only the difference is paid, then the Studio publishes the change */
function studioUpgrade(want) {
  const have = S.paidPlan, back = `/studio${location.hash.replace(/&.*$/, '')}`, cost = upgradeCost(have, want);
  if (!cost) { location.replace(back); return; }
  S.price = cost; const msg = h('p', { class: 'ed-paymsg', role: 'status', 'aria-live': 'polite', hidden: true });
  const pay = h('button', { type: 'button', class: 'ed-btn ed-publish', disabled: !S.payments, onclick: () => payNow(null, pay, msg, '', { plan: want, done: () => { toast('Payment received. Taking you back to your design…', 'good'); setTimeout(() => location.replace(back), 1600); } }) }, `Pay ₹${cost}`);
  app.replaceChildren(h('main', { class: 'ed-main sc-buy', style: 'max-width:560px;margin:0 auto;padding:7vh 20px 60px' },
    h('p', { class: 'ed-kicker', text: 'Add to your invitation' }), h('h1', { style: 'font:400 clamp(2rem,7vw,2.8rem)/1.1 "Instrument Serif",serif;margin:.2em 0 .4em', text: PLANS[want].name }),
    h('div', { class: 'ed-card' }, h('p', { text: `${PLANS[want].text}. You have already paid for “${PLANS[have].name}”, so you pay only the difference.` }), h('p', { class: 'ed-price' }, h('b', { text: `₹${cost}` }), ' one-time · inclusive of applicable taxes'), S.payments ? payTerms() : null),
    msg, h('div', { class: 'ed-row', style: 'margin:18px 0 12px' }, pay, h('a', { class: 'ed-btn ed-btn-quiet', href: back }, 'Back to the Studio')),
    h('p', { class: 'ed-muted', text: 'After the payment, press “Update” in the Studio and guests will see your new version.' })));
}

/* ───────── boot ───────── */
async function main() {
  const hp = new URLSearchParams(location.hash.slice(1));
  if (document.body.dataset.mode === 'builder' && hp.get('new')) return newInvitation(hp);
  if (!sessionSlug && !/^[A-Za-z0-9_-]{43}$/.test(token)) return fatal('This link is incomplete', 'Please open the full private link from your order confirmation, or sign in at nyotly.com/my-invitations.');
  let r;
  try { r = await api(''); } catch { return fatal('Connection problem', 'Please check your internet connection and try again.'); }
  if (r.status === 401 && sessionSlug) { location.replace('/my-invitations'); return; }
  if (r.status === 401) return fatal('This link is not valid', 'It may have been replaced with a new one. Please use your latest private link.');
  if (r.status === 429) return fatal('Too many attempts', 'Please wait a few minutes and try again.');
  if (!r.ok) return fatal('Something went wrong', 'Please try again in a moment.');
  const d = await r.json();
  const config = await loadTemplate(d.templateId, { made: d.made, look: (d.draft ?? d.content)?.page?.look, isDemo: d.isDemo });
  if (!config) return fatal('Design unavailable', 'Please contact NYOTLY support.');
  const studio = !!config.studio, tools = studio && hp.has('tools');   // made from scratch: edited in the Studio; only its payment and its replies & links open here
  const upTo = studio && d.paymentStatus !== 'unpaid' && [2, 3].includes(+hp.get('upgrade')) ? +hp.get('upgrade') : 0;
  if (studio && !tools && !upTo && !(hp.has('pay') && d.paymentStatus === 'unpaid')) { location.replace(`/studio${location.hash.replace(/&.*$/, '')}`); return; }
  const base = validateContent(config.schema, d.content || {}).value;
  S = { config, made: d.made ?? null, slug: d.slug, guestUrl: d.guestUrl, version: d.version, paid: d.paymentStatus !== 'unpaid', price: d.price, paidPlan: d.paidPlan || 3, payments: d.payments || null, memberOffer: d.memberOffer || null, isDemo: d.isDemo, base, draft: clone(base), media: d.media || [], tab: config.schema.sections[0].key,
        touched: new Set(), showAllErrors: false, saving: false, backupKey: `nyotly-draft-${d.slug}` };

  S.rev = d.draftRev || 0;
  if (d.draft) S.draft = validateContent(config.schema, d.draft).value;   // unpublished work from the guided builder
  if (upTo) return studioUpgrade(upTo);
  if (studio && !tools) return studioCheckout();
  if (!studio) rememberInvite(d, config);
  if (document.body.dataset.mode === 'builder') return builderMain(d);
  const backup = store.get(S.backupKey);
  const c = base.cover;
  S.statusEl = h('span', { class: 'ed-status saved', role: 'status', 'aria-live': 'polite', text: 'All changes saved' });
  if (tools) S.tab = 'responses';
  const saveTop = h('button', { type: 'button', class: 'ed-btn ed-save', disabled: true, onclick: save }, 'Save changes');
  const saveBottom = h('button', { type: 'button', class: 'ed-btn ed-save', disabled: true, onclick: save }, 'Save changes');
  S.saveBtns = [saveTop, saveBottom];
  S.tabs = h('nav', { class: 'ed-tabs', 'aria-label': 'Invitation sections', role: 'tablist' },
    [...(tools ? [] : [['parts', 'All parts'], ...config.schema.sections.filter(s => !s.optional && !s.internal).map(s => [s.key, s.label])]), ['responses', 'Responses'], ['security', 'Links & security']].map(([k, l]) =>
      h('button', { type: 'button', role: 'tab', 'data-tab': k, 'data-sec': k, onclick: () => { S.tab = k; renderPanel(); S.panel.focus({ preventScroll: true }); scrollTo({ top: 0 }); } }, l)));
  S.panel = h('section', { class: 'ed-panel', tabindex: '-1', 'aria-live': 'off' });

  app.replaceChildren(...[
    h('header', { class: 'ed-top' },
      h('div', { class: 'ed-brand' }, h('img', { src: '/icon-192.png', alt: '', width: '36', height: '36' }),
        h('div', {}, h('p', { class: 'ed-kicker', text: d.isDemo ? `Sample invitation · ${config.name}` : S.paid ? `${config.name} · design locked` : `${config.name} · draft (only you can see it)` }), h('h1', { text: coverNames(base) }))),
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
      saveBottom)].filter(Boolean));

  addEventListener('beforeunload', e => { if (isDirty()) { e.preventDefault(); e.returnValue = ''; } });
  addEventListener('keydown', e => { if ((e.metaKey || e.ctrlKey) && e.key === 's') { e.preventDefault(); save(); } });
  renderPanel(); changed();
  if (d.draft && isDirty()) toast('You have unpublished changes from the guided builder. Save to publish them.');
}
/* ═════════ Guided builder (/build#t=…) — one step at a time, auto-saved private draft, live preview ═════════ */
let draftTimer = 0, inFlight = false, again = false, previewTimer = 0;
function setSave(state, msg) {
  S.saveState = state;
  const txt = { pending: 'Unsaved changes…', saving: 'Saving…', saved: 'Saved', error: 'Unable to save — retrying', conflict: 'Changed elsewhere — reload', offline: 'Offline — will save when back online' }[state];
  S.statusEl.textContent = msg || txt; S.statusEl.className = `bd-save is-${state}`;
}
function scheduleDraftSave() {
  if (S.isNew) { setSave('pending', 'Not saved yet'); return; }
  if (S.saveState === 'conflict') return;
  if (JSON.stringify(S.draft) === S.savedJson) { if (!inFlight) setSave('saved'); return; }
  setSave('pending'); store.set(S.backupKey, { rev: S.rev, draft: S.draft, at: Date.now() });   // local safety copy until the server confirms
  clearTimeout(draftTimer); draftTimer = setTimeout(flushDraft, 1200);
}
async function flushDraft() {
  clearTimeout(draftTimer);
  if (S.isNew) return;
  if (S.saveState === 'conflict') return;
  if (inFlight) { again = true; return; }
  const snapshot = JSON.stringify(S.draft);
  if (snapshot === S.savedJson) { setSave('saved'); return; }
  if (!navigator.onLine) { setSave('offline'); return; }
  inFlight = true; setSave('saving');
  try {
    const r = await api('/draft', { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content: JSON.parse(snapshot), baseRev: S.rev }) });
    const j = await r.json().catch(() => ({}));
    if (r.status === 409) { setSave('conflict'); toast(j.error || 'This invitation was changed on another device. Please reload.', 'bad'); return; }
    if (!r.ok) throw new Error(j.error);
    S.rev = j.rev; S.savedJson = snapshot;   // only what the server confirmed counts as saved
    if (JSON.stringify(S.draft) === snapshot) { setSave('saved'); store.del(S.backupKey); } else setSave('pending');
  } catch { setSave('error'); draftTimer = setTimeout(flushDraft, 5000); }
  finally { inFlight = false; if (again || (S.saveState === 'pending' && JSON.stringify(S.draft) !== S.savedJson)) { again = false; draftTimer = setTimeout(flushDraft, 400); } }
}
addEventListener('online', () => { if (S?.mode === 'builder' && S.saveState === 'offline') flushDraft(); });

function scheduleLivePreview() { clearTimeout(previewTimer); previewTimer = setTimeout(renderLive, 450); }
async function renderLive() {
  if (!S.live || !S.live.isConnected || getComputedStyle(S.live).display === 'none') return;
  const image = await previewImages();
  const doc = await (S.liveDoc ||= phonePage(S.live)), y = doc.scrollingElement?.scrollTop || 0, page = S.liveBook?.page || 0;
  S.liveBook?.destroy(); S.liveView?.destroy?.();
  S.liveView = renderInvitation({ config: S.config, content: previewContent(), isDemo: false, image, shareUrl: null, rsvp: rsvpSection({ slug: S.slug, mode: 'preview' }) });
  S.liveBook = placeView(doc, S.liveView); if (page) S.liveBook?.go(page);
  if (doc.scrollingElement) doc.scrollingElement.scrollTop = y;
}
/* A preview is a real page of its own, so every design lays itself out exactly as for guests (sizes in vw, media queries, fixed art). */
function placeView(doc, view) {
  doc.body.replaceChildren(view.el);
  const book = S.config.layout === 'book' ? makeBook(view.el, S.config, doc) : null;
  dressHeirloomCover(view.el, S.config, previewContent());
  return book;
}
function phonePage(host) {
  return new Promise(res => {
    const f = h('iframe', { title: 'Preview of your invitation' }); let ready = false;
    f.addEventListener('load', () => { if (ready) return; ready = true;   // wait for load: Firefox swaps the empty document once
    const d = f.contentDocument, hrefs = ['/fonts/fonts.css', '/engine/engine.css', '/motion/motion.css', '/engine/live.css', '/engine/details.css', S.config.theme.fonts, S.config.theme.stylesheet];
    { const b = d.createElement('base'); b.target = '_blank'; d.head.append(b); }
    d.addEventListener('click', e => { const a = e.target.closest?.('a[href^="#"]'); if (!a) return; e.preventDefault(); if (S.config.layout !== 'book' && a.getAttribute('href').length > 1) d.querySelector(a.getAttribute('href'))?.scrollIntoView({ behavior: 'smooth' }); });
    d.addEventListener('keydown', e => { if (e.key === 'Escape') host.closest('dialog')?.close(); });
    d.documentElement.lang = 'en'; d.body.className = 'inv-host'; d.body.dataset.theme = S.config.id; d.body.style.margin = '0';
    Promise.all(hrefs.map(u => new Promise(ok => { const l = d.createElement('link'); l.rel = 'stylesheet'; l.href = new URL(u, location.origin).href; l.onload = l.onerror = ok; d.head.append(l); setTimeout(ok, 4000); }))).then(() => res(d));
    });
    host.replaceChildren(f);
  });
}

const stepErrors = st => { const ps = pathsOf(st); return (S.validation?.errors || []).filter(e => ps.some(p => e.path === p || e.path.startsWith(p.endsWith('.') ? p : p + '.'))); };
function goStep(i, focus = true) {
  S.dir = i < S.step ? 'back' : 'next';
  S.step = Math.max(0, Math.min(S.steps.length - 1, i)); S.showAllErrors = false; S.touched = new Set();
  store.set(`nyotly-step-${S.slug}`, S.steps[S.step].id);
  if (!S.isNew) history.replaceState(null, '', `#t=${token}&s=${S.steps[S.step].id}`);
  renderStep(); scrollTo({ top: 0, behavior: 'instant' in window ? 'instant' : 'auto' });
  if (focus) S.panel.querySelector('h1')?.focus({ preventScroll: true });
}
function stepItem(it) {
  if (it.kind === 'parts') return partsPanel().slice(1);
  if (it.kind === 'section') return sectionPanel(it.sec).slice(1);   // keeps the section's on/off switch and fields
  const f = it.f, path = `${it.sec.key}.${f.key}`;
  const el = f.type === 'list' ? h('div', { class: 'ed-field' }, h('span', { class: 'ed-label', text: f.label }), listWidget(f, path)) : fieldWidget(f, path);
  const lab = el?.querySelector(':scope > label, :scope > .ed-label');
  if (lab && f.type !== 'toggle') lab.append(h('span', { class: f.required ? 'bd-req' : 'bd-opt', text: f.required ? 'Required' : 'Optional' }));
  if (f.look === 'cards') lab?.querySelector('.bd-opt')?.remove();
  return el;
}
function reviewStep() {
  const rows = S.steps.filter(st => !st.review).map((st, i) => {
    const n = stepErrors(st).length;
    return h('li', { class: n ? 'is-bad' : 'is-ok' }, h('span', { class: 'bd-tick', 'aria-hidden': 'true', text: n ? '!' : '✓' }),
      h('div', {}, h('b', { text: st.title }), h('small', { text: n ? `${n} detail${n > 1 ? 's' : ''} still needed` : 'Complete' })),
      h('button', { type: 'button', class: 'bd-link', onclick: () => { goStep(i); if (n) { S.showAllErrors = true; refreshErrors(); } } }, n ? 'Fix' : 'Edit'));
  });
  const missing = (S.validation?.errors || []).length;
  const c = S.draft.cover || {}, when = c.date ? new Date(`${c.date}T12:00:00`).toLocaleDateString('en-IN', { weekday: 'short', day: 'numeric', month: 'long', year: 'numeric' }) : '';
  const summary = h('div', { class: 'bd-sum' },                       // what they are buying: design · their details · the real price
    h('img', { src: `/img/designs/${S.config.id}-phone-400.webp`, alt: '', width: '400', height: '866', onerror: e => e.target.remove() }),
    h('div', {}, h('small', { text: 'Your design' }), h('b', { text: S.config.name }),
      h('p', { text: [coverNames(S.draft), when, c.city].filter(Boolean).join(' · ') }),
      S.price ? h('p', { class: 'bd-sum-price' }, h('b', { text: `₹${S.price}` }), S.paid ? ' · paid' : ' · one-time') : null));
  return [summary, h('ul', { class: 'bd-review' }, rows),
    h('button', { type: 'button', class: 'bd-wide', onclick: openPreview }, 'Preview the complete invitation'),
    h('p', { class: 'bd-note', text: missing ? 'Fill in the details marked above, then save your invitation.' :
      S.paid ? 'Everything looks good. “Save & publish” updates the invitation your guests see — you can change it again any time.' : 'Everything looks good. Save your invitation, then publish it when you are ready to share it with guests.' })];
}
function renderStep() {
  const st = S.steps[S.step], n = S.steps.length;
  S.progress.replaceChildren(journey(S.steps, S.step, i => goStep(i), !S.isNew), h('p', { class: 'bd-count', text: `Step ${S.step + 1} of ${n}` }), h('h1', { tabindex: '-1', class: 'bd-title', 'aria-label': st.title }, ...st.title.split(' ').map((w, k) => h('span', { style: `--w:${k}`, text: w }))),
    h('span', { class: 'bd-bar', 'aria-hidden': 'true' }, h('i', { style: `width:${((S.step + 1) / n) * 100}%` })));
  S.panel.dataset.dir = S.dir || 'next'; S.panel.classList.remove('is-enter'); void S.panel.offsetWidth; S.panel.classList.add('is-enter');
  S.panel.replaceChildren(...[st.help ? h('p', { class: 'bd-help', text: st.help }) : null, ...(st.review ? reviewStep() : ownSideFirst(st.items.map(it => ({ sec: it.sec, f: it.f, make: () => [stepItem(it)].flat() }))))].filter(Boolean));
  S.back.textContent = S.step === 0 ? 'Exit' : 'Back';
  S.next.textContent = st.review ? (S.paid ? 'Save & publish' : 'Save invitation') : 'Next';
  S.next.classList.toggle('is-final', !!st.review);
  document.body.classList.toggle('bd-gated', gated());
  if (gated()) payGate(n);
  markFilled(S.panel); updateTicket(S.ticket, S.draft, S.config);
  refreshErrors();
}
async function finish() {
  await flushDraft();
  S.validation = validateContent(S.config.schema, S.draft);
  const bad = S.steps.findIndex(st => !st.review && stepErrors(st).length);
  if (bad >= 0) { toast(`Please complete “${S.steps[bad].title}” first.`, 'bad'); goStep(bad); S.showAllErrors = true; refreshErrors(); return; }
  S.next.disabled = true; S.next.textContent = 'Saving…';
  try {
    const r = await api('/content', { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content: S.draft, baseVersion: S.version, draftRev: S.rev }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.error || 'Could not save. Please try again.');
    S.version = j.version; S.base = clone(j.content); S.draft = clone(j.content); S.savedJson = JSON.stringify(S.draft); if (j.draftRev != null) S.rev = j.draftRev;
    store.del(S.backupKey); setSave('saved', S.paid ? 'Published' : 'Saved');
    if (S.paid) sharedDialog(); else openPublish();
  } catch (e) { toast(e.message, 'bad'); }
  finally { S.next.disabled = false; renderStep(); }
}
/* Pay first: once step 1 (names & date) has created the private draft, payment comes next; every later step opens after
   the server has verified the payment. Only with live payments — in test mode or without online payment the old
   "publish at the end" path stays, so nobody is ever stuck. */
const gated = () => S.mode === 'builder' && S.payments === 'live' && !S.paid && !S.isNew && !S.isDemo && S.step > 0;
function payGate(n) {
  const c = S.draft.cover || {}, when = c.date ? new Date(`${c.date}T12:00:00`).toLocaleDateString('en-IN', { weekday: 'short', day: 'numeric', month: 'long', year: 'numeric' }) : '';
  S.progress.replaceChildren(journey(S.steps, 1, i => goStep(i), false), h('p', { class: 'bd-count', text: 'Names & date saved ✓ · one step before the details' }),
    h('h1', { tabindex: '-1', class: 'bd-title', 'aria-label': 'Book your invitation' }, ...'Book your invitation'.split(' ').map((w, k) => h('span', { style: `--w:${k}`, text: w }))),
    h('span', { class: 'bd-bar', 'aria-hidden': 'true' }, h('i', { style: `width:${(2 / n) * 100}%` })));
  S.gateMsg = h('p', { class: 'ed-paymsg', role: 'status', 'aria-live': 'polite', hidden: true });
  S.gateMob = h('input', { type: 'tel', class: 'ed-input', id: 'bd-pay-mobile', inputmode: 'tel', autocomplete: 'tel', maxlength: '20', placeholder: '98765 43210', 'aria-describedby': 'bd-pay-mobile-help' });
  const priceEl = S.price ? h('p', { class: 'bd-sum-price' }) : null, tail = ' · one-time · inclusive of applicable taxes';
  const memberBox = memberField('bd-member-mobile', () => { priceLine(priceEl, tail); S.next.textContent = `Pay ₹${payPrice()} & continue`; });
  if (priceEl) priceLine(priceEl, tail);
  S.panel.replaceChildren(...[
    h('div', { class: 'bd-sum bd-gate-sum' },
      h('div', {}, h('small', { text: 'Your design' }), h('b', { text: S.config.name }),
        h('p', { text: [coverNames(S.draft), when].filter(Boolean).join(' · ') }),
        priceEl)),
    h('ol', { class: 'bd-gate-steps' },
      h('li', {}, h('b', { text: 'Pay once, securely' }), h('span', { text: 'UPI, cards, net banking or wallets.' })),
      h('li', {}, h('b', { text: 'Then add your details' }), h('span', { text: 'Events, venue, family, photos, music.' })),
      h('li', {}, h('b', { text: 'Edit any time' }), h('span', { text: 'No extra cost. Share when you are happy.' }))),
    h('div', { class: 'ed-field' }, h('label', { for: 'bd-pay-mobile', text: 'Your mobile number' }), S.gateMob, numberEcho(S.gateMob),
      h('p', { class: 'ed-muted', id: 'bd-pay-mobile-help', text: 'With this number and your Order ID you can open your invitation, guests and receipt at nyotly.com/my-invitations. No password, no OTP.' })),
    memberBox,
    S.gateMsg,
    h('p', { class: 'bd-note', text: 'Names or date wrong? Tap Back — they stay editable after payment too.' }),
    payTerms()].filter(Boolean));
  S.next.textContent = S.price ? `Pay ₹${payPrice()} & continue` : 'Pay & continue';
  S.next.classList.add('is-final');
}
/* the number is the key to the dashboard: read it back in groups while it is typed, so a slip is seen before paying */
function numberEcho(input) {
  const out = h('p', { class: 'ed-echo', role: 'status', 'aria-live': 'polite', hidden: true });
  input.addEventListener('input', () => { const v = input.value.trim(), ok = MOBILE_OK(v); out.hidden = !ok; if (ok) out.replaceChildren('You will sign in with ', h('b', { text: prettyMobile(v) }), '. Please check it.'); });
  return out;
}
const prettyMobile = v => { const d = v.replace(/[^0-9+]/g, ''), m = /^(?:\+91|91|0)?([6-9][0-9]{4})([0-9]{5})$/.exec(d); return m ? `+91 ${m[1]} ${m[2]}` : d; };
const payTerms = () => h('p', { class: 'bd-note bd-terms' }, h('a', { href: '/refund-policy', target: '_blank', rel: 'noopener' }, 'Refund policy'), ' · ', h('a', { href: '/terms', target: '_blank', rel: 'noopener' }, 'Terms'), ' · ',
  h('a', { href: 'https://wa.me/919307449339', target: '_blank', rel: 'noopener' }, 'Ask us on WhatsApp'));
function gatePay() {
  const v = S.gateMob?.value.trim() || '';
  if (!MOBILE_OK(v)) { S.gateMsg.textContent = 'Please enter your mobile number — you will use it with your Order ID to manage this invitation.'; S.gateMsg.className = 'ed-paymsg bad'; S.gateMsg.hidden = false; S.gateMob.focus(); return; }
  globalThis.nyTrack?.('checkout_start', { d: S.config?.id, price: S.price || 0, step: 'gate' });
  payNow(null, S.next, S.gateMsg, v);
}
function sharedDialog() {
  const dlg = h('dialog', { class: 'ed-dialog', 'aria-label': 'Invitation saved' },
    h('h2', { class: 'ed-h2', text: 'Saved — guests now see your latest invitation' }),
    h('code', { class: 'ed-url', text: S.guestUrl }),
    linkRows(),
    h('p', { class: 'ed-muted', text: 'You can come back and change anything, any time. Guests always see the latest saved version.' }),
    h('div', { class: 'ed-row' },
      h('button', { type: 'button', class: 'ed-btn', onclick: share }, 'Share on WhatsApp'),
      h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => copy(S.guestUrl, 'Guest link copied.') }, 'Copy link'), pdfBtn(),
      h('a', { class: 'ed-btn ed-btn-quiet', href: S.guestUrl, target: '_blank', rel: 'noopener' }, 'Open invitation'),
      h('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => dlg.close() }, 'Keep editing')));
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg); dlg.showModal();
}
function builderMain(d) {
  S.mode = 'builder'; S.steps = stepsFor(S.config);
  { const own = new Map(), sw = new Set();
    for (const st of S.steps) for (const it of st.items || []) {
      if (it.kind === 'parts') continue;
      if (it.kind === 'section') sw.add(it.sec.key);
      else if (typeof S.draft[it.sec.key]?.show === 'boolean') own.set(it.sec.key, [...(own.get(it.sec.key) || []), it.f]);
    }
    S.autoSecs = [...own].filter(([k]) => !sw.has(k)); autoShow(); } S.tabs = h('div'); S.savedJson = JSON.stringify(S.draft); S.saveState = 'saved';
  S.backupKey = `nyotly-build-${d.slug}`;
  const want = new URLSearchParams(location.hash.slice(1)).get('s') || store.get(`nyotly-step-${d.slug}`);
  S.step = Math.max(0, S.steps.findIndex(st => st.id === want));
  S.statusEl = h('span', { class: 'bd-save is-saved', role: 'status', 'aria-live': 'polite', text: d.draft ? 'Draft restored' : 'Saved' });
  S.progress = h('div', { class: 'bd-progress' });
  S.panel = h('div', { class: 'bd-form ed-panel', tabindex: '-1' });
  S.ticket = ticket(S.config, () => { flushDraft(); openPreview(); });
  S.panel.addEventListener('input', () => { markFilled(S.panel); updateTicket(S.ticket, S.draft, S.config); });
  S.panel.addEventListener('change', () => { markFilled(S.panel); updateTicket(S.ticket, S.draft, S.config); });
  S.live = h('div', { class: 'bd-live' });
  S.back = h('button', { type: 'button', class: 'bd-nav-back', onclick: () => S.step === 0 ? (S.isNew && history.length > 1 ? history.back() : (location.href = S.isNew ? '/invitations' : '/hub')) : goStep(S.step - 1) });
  S.next = h('button', { type: 'button', class: 'bd-nav-next', onclick: () => {
    if (gated()) return gatePay();
    const st = S.steps[S.step]; if (st.review) return finish();
    S.validation = validateContent(S.config.schema, S.draft);
    const errs = stepErrors(st);
    if (errs.length) { S.showAllErrors = true; refreshErrors(); toast(errs.length === 1 ? errs[0].message : `Please complete the ${errs.length} highlighted details.`, 'bad'); S.panel.querySelector('.has-err')?.scrollIntoView({ behavior: 'smooth', block: 'center' }); S.panel.querySelector('.has-err input, .has-err textarea, .has-err select')?.focus({ preventScroll: true }); return; }
    if (S.isNew) return createFromStep1();
    petals(S.next); flushDraft(); goStep(S.step + 1);
  } });
  const backup = store.get(S.backupKey);
  app.replaceChildren(...[
    h('header', { class: 'bd-top' },
      h('a', { class: 'bd-brand', href: '/hub', 'aria-label': 'NYOTLY — My Hub' }, h('img', { src: '/logo-t.webp', alt: 'NYOTLY', width: '126', height: '40' })),
      h('p', { class: 'bd-design', text: `${S.config.name}${S.paid ? '' : ' · draft'}` }), S.statusEl),
    backup && backup.rev === S.rev && JSON.stringify(backup.draft) !== S.savedJson
      ? h('div', { class: 'bd-banner', role: 'region', 'aria-label': 'Unsaved changes found' }, h('span', { text: 'Some changes from your last visit were not saved yet.' }),
          h('button', { type: 'button', onclick: e => { S.draft = validateContent(S.config.schema, backup.draft).value; e.target.closest('.bd-banner').remove(); changed(true); } }, 'Restore them'),
          h('button', { type: 'button', class: 'bd-link', onclick: e => { store.del(S.backupKey); e.target.closest('.bd-banner').remove(); } }, 'Discard'))
      : null,
    h('div', { class: 'bd-layout' },
      h('main', { class: 'bd-main' }, S.ticket, S.progress, S.panel,
        S.isNew ? null : h('p', { class: 'bd-more' }, 'Need more options? ', h('a', { href: `/manage#t=${token}` }, 'Open the full editor'))),
      h('aside', { class: 'bd-side', 'aria-label': 'Live preview' }, h('p', { class: 'bd-side-k', text: 'Live preview' }), h('div', { class: 'bd-phone' }, S.live))),
    h('nav', { class: 'bd-nav', 'aria-label': 'Builder navigation' }, S.back,
      h('button', { type: 'button', class: 'bd-nav-prev', onclick: async () => { await flushDraft(); openPreview(); } }, 'Preview'), S.next)].filter(Boolean));
  delete document.body.dataset.theme;
  addEventListener('beforeunload', e => { if (JSON.stringify(S.draft) !== S.savedJson) { flushDraft(); e.preventDefault(); e.returnValue = ''; } });
  // keep the focused field above the keyboard and the navigation bar
  document.addEventListener('focusin', e => { if (e.target.matches('input, textarea, select')) setTimeout(() => e.target.scrollIntoView({ block: 'center', behavior: 'smooth' }), 260); });
  S.validation = validateContent(S.config.schema, S.draft);
  renderStep(); renderLive();
}

/* Buy → /build#new=<design>: step 1 runs before anything exists; Next creates the private draft invitation, then continues. */
async function newInvitation(hp) {
  const config = await loadTemplate(hp.get('new') || '');
  if (!config) return fatal('Design not found', 'Please choose a design from the collection.');
  const clean = v => String(v || '').replace(/[<>]/g, '').trim().slice(0, 30);
  const base = validateContent(config.schema, { cover: { partnerA: clean(hp.get('a')), partnerB: clean(hp.get('b')) } }).value;
  S = { config, slug: 'new', version: 0, paid: false, price: config.catalogue?.price ?? null, isDemo: false, isNew: true, base, draft: clone(base), media: [],
        touched: new Set(), showAllErrors: false, saving: false, rev: 0 };
  token = '';
  builderMain({ slug: `new-${config.id}`, draft: null });
  S.statusEl.textContent = 'Not saved yet'; S.statusEl.className = 'bd-save is-pending';
  S.next.textContent = 'Next';
}
async function createFromStep1() {
  const c = S.draft.cover || {};
  S.next.disabled = true; S.next.textContent = 'Creating…';
  try {
    const r = await fetch('/api/create', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ templateId: S.config.id, partnerA: c.partnerA, partnerB: c.partnerB || '', date: c.date || '' }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.error || 'Could not create the invitation. Please try again.');
    token = new URLSearchParams(new URL(j.ownerUrl).hash.slice(1)).get('t');
    // carry over everything entered on step 1 (time, city, heading…) into the new private draft
    const d = await (await api('')).json();
    const content = d.content; const step = S.steps[0];
    for (const it of step.items) { if (it.kind === 'field') { content[it.sec.key] ||= {}; content[it.sec.key][it.f.key] = S.draft[it.sec.key]?.[it.f.key]; } else content[it.sec.key] = clone(S.draft[it.sec.key]); }
    await api('/draft', { method: 'PUT', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ content, baseRev: d.draftRev || 0 }) });
    store.del(`nyotly-step-${d.slug}`);
    location.replace(`/build#t=${token}&s=${S.steps[1]?.id || S.steps[0].id}`); location.reload();
  } catch (e) { toast(e.message, 'bad'); S.next.disabled = false; S.next.textContent = 'Next'; }
}

main().catch(() => fatal('Something went wrong', 'Please refresh the page.'));
