// NYOTLY Studio editor — state, undo history, saving, photos. No page code here except small helpers.
import { h } from '../../render.js';
import { validateContent } from '../../schema.js';
import { LIMIT, syncContent } from '../model.js';

export const hp = new URLSearchParams(location.hash.slice(1)); export let token = hp.get('t') || '';
export const useToken = t => { token = t; };
export const slugSession = !token ? (hp.get('inv') || '').toLowerCase().replace(/[^a-z0-9-]/g, '') : '';
export const api = (path, init = {}) => fetch(`/api/manage${path}`, { ...init, credentials: 'same-origin', headers: { ...(init.headers || {}), ...(slugSession ? { 'X-Nyotly-Invitation': slugSession } : { Authorization: `Bearer ${token}` }) } });
export const sendJson = async (path, method, body) => { const r = await api(path, { method, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }); return [r, await r.json().catch(() => ({}))]; };
export const store = { get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* full or private mode */ } }, del(k) { try { localStorage.removeItem(k); } catch { /* */ } } };

/** Everything the editor knows. c: the invitation content (c.studio.doc is the design). sel: chosen object ids. sec: the current section. */
export const S = { c: null, config: null, sel: [], sec: null, rev: 0, version: 0, saved: '', media: [], ready: false };
export const doc = () => S.c.studio.doc;
export const secOf = id => doc().secs.find(s => s.id === id);
export const curSec = () => secOf(S.sec) || doc().secs[0];
export const objs = () => S.sel.map(findObj).filter(Boolean);
export function findObj(id) { for (const s of doc().secs) { const o = s.objs.find(x => x.id === id); if (o) return o; } return null; }
export const secWith = id => doc().secs.find(s => s.objs.some(o => o.id === id));
export const count = () => doc().secs.reduce((n, s) => n + s.objs.length, 0);
export const full = () => count() >= LIMIT.total;

const subs = {}; export const on = (e, f) => { (subs[e] ||= []).push(f); }; export const emit = (e, x) => (subs[e] || []).forEach(f => f(x));

let toastEl, tt; export function toast(msg, kind = '', act) {
  toastEl ||= document.body.appendChild(h('div', { class: 'sx-toast', role: 'status', 'aria-live': 'polite' }));
  toastEl.className = `sx-toast show ${kind}`; toastEl.replaceChildren(msg, act ? h('button', { type: 'button', onclick: () => { act[1](); toastEl.classList.remove('show'); } }, act[0]) : '');
  clearTimeout(tt); tt = setTimeout(() => toastEl.classList.remove('show'), act ? 7000 : 3600);
}

/* ───── undo and redo: whole snapshots, 80 steps; small quick changes to the same thing count as one ───── */
const hist = { past: [], future: [], now: '', key: '', at: 0 };
export const startHistory = () => { hist.past = []; hist.future = []; hist.now = JSON.stringify(S.c); };
export const canUndo = () => hist.past.length > 0, canRedo = () => hist.future.length > 0;
/** Call after every change. key: changes with the same key within a second are one step. */
export function commit(key = '') {
  syncContent(S.c); const j = JSON.stringify(S.c); if (j === hist.now) return;
  if (!(key && key === hist.key && Date.now() - hist.at < 900)) { hist.past.push(hist.now); if (hist.past.length > 80) hist.past.shift(); }
  hist.future = []; hist.now = j; hist.key = key; hist.at = Date.now(); emit('change'); scheduleSave();
}
function go(from, to) { if (!from.length) return; to.push(hist.now); hist.now = from.pop(); hist.key = ''; S.c = JSON.parse(hist.now); S.sel = S.sel.filter(findObj); if (!secOf(S.sec)) S.sec = doc().secs[0]?.id; emit('change'); emit('select'); emit('reset'); scheduleSave(); }
export const undo = () => go(hist.past, hist.future), redo = () => go(hist.future, hist.past);
export function replaceAll(content) { S.c = validateContent(S.config.schema, content).value; S.sel = []; S.sec = doc().secs[0]?.id || null; commit(); emit('select'); emit('reset'); }

/* ───── saving: a copy on this device at once, then the private draft on NYOTLY ───── */
let timer = 0, busy = false, again = false; export const backupKey = () => `nyotly-studio-${S.slug}`;
export function state(k, msg) { S.save = k; emit('save', msg || { pending: 'Saving soon…', saving: 'Saving…', saved: 'Saved', error: 'Not saved yet. Trying again…', offline: 'Offline. Kept on this device', conflict: 'Changed on another device' }[k]); }
export function scheduleSave() {
  if (S.save === 'conflict') return; const j = JSON.stringify(S.c);
  if (j === S.saved) { if (!busy) state('saved'); return; }
  state('pending'); store.set(backupKey(), { rev: S.rev, c: S.c, at: Date.now() }); clearTimeout(timer); timer = setTimeout(flush, 1500);
}
export async function flush() {
  clearTimeout(timer); if (S.save === 'conflict') return false; if (busy) { again = true; await new Promise(r => setTimeout(r, 350)); return flush(); }
  const snap = JSON.stringify(S.c); if (snap === S.saved) { state('saved'); return true; }
  if (snap.length > 140000) { state('error', 'This invitation is too large to save. Please remove a few objects.'); return false; }
  if (!navigator.onLine) { state('offline'); return false; }
  busy = true; state('saving'); let ok = false;
  try {
    const [r, j] = await sendJson('/draft', 'PUT', { content: JSON.parse(snap), baseRev: S.rev });
    if (r.status === 409) { state('conflict'); emit('conflict'); return false; }
    if (r.status === 422) { state('error', j.error); return false; }
    if (!r.ok) throw new Error(j.error);
    S.rev = j.rev; S.saved = snap; S.savedAt = j.savedAt || new Date().toISOString(); ok = true;
    if (JSON.stringify(S.c) === snap) { state('saved'); store.del(backupKey()); } else state('pending');
    keepPoint();
  } catch { state('error'); timer = setTimeout(flush, 5000); } finally { busy = false; if (again || S.save === 'pending') { again = false; clearTimeout(timer); timer = setTimeout(flush, 500); } }
  return ok;
}
addEventListener('online', () => { if (S.ready && S.save === 'offline') flush(); });
addEventListener('pagehide', () => { if (S.ready && JSON.stringify(S.c) !== S.saved) store.set(backupKey(), { rev: S.rev, c: S.c, at: Date.now() }); });
document.addEventListener('visibilitychange', () => { if (document.hidden && S.ready && S.save === 'pending') flush(); });
/* a restore point every ten minutes of work, and whenever the owner presses Save */
let last = 0; export async function keepPoint(label = '') { if (!label && Date.now() - last < 600000) return true; last = Date.now(); const [r] = await sendJson('/history', 'POST', { label }).catch(() => [{ ok: false }]); return r.ok; }

/* ───── photos ───── */
const blobs = new Map(), sizes = new Map();
export const blobOf = id => blobs.get(id) || null; export const ratioOf = id => sizes.get(id) || null;
export async function loadMedia(id) { if (blobs.has(id)) return blobs.get(id); const r = await api(`/media/${id}`).catch(() => null); if (!r?.ok) return null; const u = URL.createObjectURL(await r.blob()); blobs.set(id, u); return u; }
const thumbs = new Map(); export async function thumbOf(id) { if (thumbs.has(id)) return thumbs.get(id); const r = await api(`/media/${id}?s=t`).catch(() => null); if (!r?.ok) return null; const u = URL.createObjectURL(await r.blob()); thumbs.set(id, u); return u; }
export const refsIn = c => [...new Set(JSON.stringify(c).match(/media:[0-9a-f-]{36}/g) || [])].map(r => r.slice(6));
export const imageOf = ref => ref?.startsWith('media:') && blobs.get(ref.slice(6)) ? { src: blobs.get(ref.slice(6)), alt: '' } : null;
async function shrink(file, max, type, q) {
  const bmp = await createImageBitmap(file, { imageOrientation: 'from-image' }), k = Math.min(1, max / Math.max(bmp.width, bmp.height)), c = document.createElement('canvas');
  c.width = Math.round(bmp.width * k); c.height = Math.round(bmp.height * k); c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height); bmp.close?.();
  const a = { w: c.width, h: c.height, blob: await new Promise(r => c.toBlob(r, type, q)) }; c.width = 1; return a;
}
/** One photo: checked, made smaller on the device (which also removes its hidden location), then stored privately. Transparent PNGs stay transparent. */
export async function upload(file) {
  if (!/^image\/(jpeg|png|webp|heic|heif|avif|gif)$/.test(file.type) && !/\.(jpe?g|png|webp|heic)$/i.test(file.name)) throw new Error(/svg/.test(file.type) ? 'SVG files cannot be uploaded for safety. Please save it as PNG.' : 'Please choose a photo: JPG, PNG or WebP.');
  if (file.size > 25 * 1048576) throw new Error('This photo is over 25 MB. Please choose a smaller one.');
  let main, thumb; try { main = await shrink(file, 2000, 'image/webp', .86); if (main.blob?.type !== 'image/webp') main = await shrink(file, 2000, file.type === 'image/png' ? 'image/png' : 'image/jpeg', .86); thumb = await shrink(file, 800, 'image/webp', .8); } catch { throw new Error('This photo cannot be opened here. Please choose a JPG or PNG.'); }
  const fd = new FormData(); fd.append('file', main.blob, 'photo'); if (thumb.blob?.type === 'image/webp') fd.append('thumb', thumb.blob, 'thumb.webp'); fd.append('width', String(main.w)); fd.append('height', String(main.h));
  let r; try { r = await api('/media', { method: 'POST', body: fd }); } catch { throw new Error('The connection dropped. Please try the photo again.'); }
  const j = await r.json().catch(() => ({})); if (!r.ok) throw new Error(j.error || 'The photo could not be uploaded. Please try again.');
  blobs.set(j.id, URL.createObjectURL(main.blob)); sizes.set(j.id, main.h / main.w); S.media.unshift({ id: j.id, width: main.w, height: main.h }); emit('media'); return { ref: j.ref || `media:${j.id}`, id: j.id, r: main.h / main.w };
}
export const pick = (many = false) => new Promise(res => { const i = h('input', { type: 'file', accept: 'image/jpeg,image/png,image/webp,image/heic,image/avif', hidden: true, ...(many ? { multiple: '' } : {}) }); i.onchange = () => { res([...i.files]); i.remove(); }; i.oncancel = () => { res([]); i.remove(); }; document.body.append(i); i.click(); });
