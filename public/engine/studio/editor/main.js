// NYOTLY Studio — "Create Your Own Invitation". Start → design → details → preview → buy → publish. Private link in the address (#t=…), never sent to the server in a URL.
import { loadTemplate } from '../../templates/setup.js';
import { validateContent } from '../../schema.js';
import { count, S, api, backupKey, canRedo, canUndo, commit, doc, emit, flush, hp, keepPoint, loadMedia, on, objs, pick, redo, refsIn, replaceAll, secWith, sendJson, slugSession, startHistory, state, store, toast, token, undo, upload, blobOf } from './core.js';
import { btn, closePop, h, head, icon, note } from './ui.js';
import { elOf, mountCanvas, setZoom, showSel, zoomFit, zoomLevel, editText, addSection, scrollToSec, select } from './canvas.js';
import { shareDialog } from '../../share.js';
import { openPdf } from '../../pdf/go.js';
import { inspect } from './inspect.js';
import { PANEL, TOOLS } from './panels.js';
import { openingStage } from './first.js';
import { duplicate, keys, order, remove } from './actions.js';
import { review } from './check.js';
import { LAYOUTS, sectionPreset, startDoc } from '../ideas.js';
import { PLAN_PRICE } from '../../prices.js';
import { PLANS, planOf, upgradeCost } from '../plan.js';

const app = document.getElementById('sx'), phone = () => innerWidth < 900, WED = 'studio-wedding-001', OTHER = 'studio-celebration-001';
const say = (title, text, ...more) => app.replaceChildren(h('div', { class: 'sx-say-page' }, h('img', { src: '/seal.webp', alt: '', width: 72, height: 72 }), h('h1', { text: title }), h('p', { text }), ...more, h('p', {}, h('a', { href: '/create' }, 'Back to Create'))));

/* ───── start: occasion, names, and how to begin ───── */
const OCC = [['wedding', 'Wedding'], ['birthday', 'Birthday'], ['puja', 'Puja & religious'], ['festivals', 'Festival'], ['housewarming', 'Housewarming'], ['baby', 'Baby'], ['parties', 'Party'], ['education', 'School or college function'], ['corporate', 'Work event'], ['other', 'Something else']];
function start() {
  const f = { occ: OCC.some(o => o[0] === hp.get('occasion')) ? hp.get('occasion') : 'wedding', how: 'blank', file: null }, err = h('p', { class: 'sx-err', role: 'alert', hidden: true }), box = h('main', { class: 'st-start' });
  const a = h('input', { id: 'sa', maxlength: 30, autocomplete: 'off', required: '' }), b = h('input', { id: 'sb', maxlength: 30, autocomplete: 'off' }), d = h('input', { id: 'sd', type: 'date', min: new Date(Date.now() - 864e5).toISOString().slice(0, 10) }), la = h('label', { for: 'sa' }), lb = h('label', { for: 'sb' });
  const words = () => { const w = f.occ === 'wedding'; la.textContent = w ? 'First name' : 'Name of the person, family or event'; lb.textContent = w ? 'Second name' : 'Second name (optional)'; }; words();
  const occ = h('div', { class: 'st-occ', role: 'group', 'aria-label': 'What are you celebrating?' }, OCC.map(([k, t]) => h('button', { type: 'button', 'aria-pressed': String(k === f.occ), onclick: e => { f.occ = k; occ.childNodes.forEach(x => x.setAttribute('aria-pressed', String(x === e.currentTarget))); words(); } }, t)));
  const pic = h('span', { class: 'st-file' }), ways = h('div', { class: 'st-ways', role: 'radiogroup', 'aria-label': 'How would you like to begin?' });
  const way = (k, t, x, art) => h('button', { type: 'button', role: 'radio', 'aria-checked': String(f.how === k), 'data-k': k, onclick: async () => { if (k === 'image') { const [file] = await pick(); if (!file && !f.file) return; if (file) { f.file = file; pic.textContent = file.name; } } f.how = k; ways.querySelectorAll('[role=radio]').forEach(b => b.setAttribute('aria-checked', String(b.dataset.k === k || k !== 'blank' && k !== 'image' && b.dataset.k === k))); } }, h('i', { class: `st-art is-${art}`, 'aria-hidden': 'true' }, art === 'lay' ? [1, 2, 3, 4].map(() => h('b')) : ''), h('span', {}, h('b', { text: t }), h('small', { text: x }), k === 'image' ? pic : ''));
  ways.append(way('blank', 'Blank page', 'An empty page. Build it yourself, or try on a design.', 'blank'), way('image', 'My own picture', 'Start from a photo, a card or artwork you have.', 'pic'), h('p', { class: 'st-or', text: 'Or a simple layout: plain sections in place, then choose a design on the dial' }), ...LAYOUTS.map(l => way(l.id, l.name, l.text, 'lay')));
  const go = h('button', { type: 'submit', class: 'sx-b is-main' }, h('span', { text: 'Open the Studio' }));
  const form = h('form', { novalidate: '', onsubmit: async e => { e.preventDefault(); const fail = (m, el) => { err.textContent = m; err.hidden = false; el?.focus(); go.disabled = false; go.firstChild.textContent = 'Open the Studio'; };
    if (!a.value.trim()) return fail(f.occ === 'wedding' ? 'Please enter the first name.' : 'Please enter a name.', a); if (f.occ === 'wedding' && !b.value.trim()) return fail('Please enter the second name too.', b); err.hidden = true; go.disabled = true; go.firstChild.textContent = 'Setting out your page…';
    try { await create(f, a.value.trim(), b.value.trim(), d.value); } catch (x) { fail(x.message || 'Something went wrong. Please try again.'); } } },
    h('fieldset', {}, h('legend', {}, 'What are you celebrating?'), occ), h('fieldset', { class: 'st-names' }, h('legend', {}, 'Who is it for?'), h('div', {}, la, a), h('div', {}, lb, b), h('div', {}, h('label', { for: 'sd' }, 'Date (you can add it later)'), d)), h('fieldset', {}, h('legend', {}, 'How would you like to begin?'), ways), err, h('div', { class: 'st-go' }, go, h('div', { class: 'st-fee' }, h('p', { class: 'sx-note', text: 'Free to design, no account needed. You pay once, when you publish. The price depends on photos:' }), h('ul', { class: 'sx-plans is-plain' }, [1, 2, 3].map(n => h('li', {}, h('span', {}, h('b', { text: PLANS[n].name }), h('small', { text: PLANS[n].text })), h('strong', { text: `₹${PLAN_PRICE[n]}` })))))));
  box.append(h('header', {}, h('a', { href: '/create', class: 'st-back' }, icon('back'), 'Create'), h('img', { src: '/icon-192.png', alt: 'NYOTLY', width: 44, height: 44 })), h('h1', { text: 'Create your own invitation' }), h('p', { class: 'st-lede', text: 'Start with a blank canvas and build it your way: colours, artwork, photos, music and a real RSVP.' }), form); app.replaceChildren(box); document.body.classList.add('is-start');
}
async function create(f, a, b, date) {
  const wedding = f.occ === 'wedding', r = await fetch('/api/create', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ templateId: wedding ? WED : OTHER, partnerA: a, partnerB: b, date }) }).catch(() => { throw new Error('No connection. Please check your internet and try again.'); }), j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error || 'The Studio could not open. Please try again.');
  globalThis.nyTrack?.('builder_start', { d: wedding ? WED : OTHER }); store.set(`nyotly-studio-start-${j.slug}`, { occ: f.occ, how: f.how }); const t = new URL(j.ownerUrl).hash; startFile = f.file; history.replaceState(null, '', `/studio${t}`); location.hash === t ? open(t.slice(3)) : location.reload();
}
let startFile = null;

/* ───── open an invitation ───── */
async function open(tok) {
  if (tok) (await import('./core.js')).useToken(tok); let r; try { r = await api(''); } catch { return say('No connection', 'Please check your internet and open this page again.'); }
  if (r.status === 401 && slugSession) return location.replace('/my-invitations'); if (r.status === 401) return say('This link does not work any more', 'It may have been replaced by a newer private link. You can also open your invitation from My Hub with your Order ID.'); if (!r.ok) return say('One moment', r.status === 429 ? 'Too many tries. Please wait a few minutes.' : 'Something went wrong. Please try again shortly.');
  const d = await r.json(), config = await loadTemplate(d.templateId); if (!config?.studio) return location.replace(`/manage${location.hash}`);
  Object.assign(S, { config, slug: d.slug, guestUrl: d.guestUrl, version: d.version, rev: d.draftRev || 0, paid: d.paymentStatus !== 'unpaid', flat: d.flatPrice || null, have: d.paidPlan || 0, payments: d.payments, media: d.media || [], savedAt: d.draftSavedAt });
  S.c = validateContent(config.schema, d.draft || d.content || {}).value; const begin = store.get(`nyotly-studio-start-${d.slug}`); let image = null;
  if (begin && !doc().secs.length) { if (startFile) try { const m = await upload(startFile); image = { ref: m.ref, r: m.r }; } catch (e) { setTimeout(() => toast(e.message, 'bad'), 1500); } S.c.studio.doc = startDoc(begin.how, begin.occ, image); S.c.music.enabled = false; fresh = begin.how; store.del(`nyotly-studio-start-${d.slug}`); }
  if (!doc().secs.length) S.c.studio.doc = startDoc('blank', config.id === WED ? 'wedding' : 'other');
  S.saved = d.draft ? JSON.stringify(validateContent(config.schema, d.draft).value) : ''; const back = store.get(backupKey()); let found = '';
  if (back?.c && JSON.stringify(back.c) !== JSON.stringify(S.c)) { if (back.rev === S.rev) { S.c = validateContent(config.schema, back.c).value; found = 'Your last changes on this device are back.'; } else found = back; } else store.del(backupKey());
  await Promise.all(refsIn(S.c).slice(0, 40).map(loadMedia)); S.sec = doc().secs[0].id; remember(d); startHistory(); await shell(); S.ready = true;
  if (typeof found === 'string') { if (found) toast(found); } else toast('This device has other, older unsaved changes.', '', ['See them', () => { replaceAll(found.c); store.del(backupKey()); }]);
  if (JSON.stringify(S.c) !== S.saved) flush(); else state('saved');
}
function remember(d) { if (d.isDemo) return; const k = 'nyotly-my-invitations', l = (store.get(k) || []).filter(x => x.slug !== d.slug), c = S.c.cover; l.unshift({ slug: d.slug, name: [c.partnerA, c.partnerB].filter(Boolean).join(' & '), design: 'My own design', manage: `/studio${location.hash}`, guest: d.guestUrl, paid: S.paid, at: Date.now() }); store.set(k, l.slice(0, 20)); }

const shareNow = () => shareDialog({ content: S.c, url: S.guestUrl, occasion: S.c.studio.doc.occ === 'other' ? '' : S.c.studio.doc.occ, id: S.config.id });

/* ───── the page ───── */
let fresh = '', tool = null, panel, side, sheet, bar, ui = {};
async function shell() {
  document.body.classList.remove('is-start'); const cv = h('div', { class: 'sx-stage' });
  ui.save = h('span', { class: 'sx-save', role: 'status', 'aria-live': 'polite' }); ui.undo = btn('Undo', undo, { icon: 'undo' }); ui.redo = btn('Redo', redo, { icon: 'redo' }); ui.zoom = h('button', { type: 'button', class: 'sx-b sx-pc', title: 'Fit to screen', onclick: zoomFit }, '100%');
  ui.pub = h('button', { type: 'button', class: 'sx-b is-main', onclick: publish }, h('span', { text: S.paid ? 'Update' : 'Publish' }), ui.cost = h('span', { class: 'sx-pc' }));
  const more = h('details', { class: 'sx-menu' }, h('summary', { 'aria-label': 'More', title: 'More' }, icon('more')), h('div', {}, ...[['Save now', () => saveNow()], ['Earlier versions', versions], S.paid ? ['Share on WhatsApp', shareNow] : null, S.paid ? ['Copy guest link', () => copyText(S.guestUrl, 'Guest link copied.')] : null, ['Free PDF with these details', async () => { await flush(); openPdf({ manage: location.hash }); }], ['Copy my private link', () => copyText(location.href, 'Copied. Keep this link safe: anyone who has it can edit your invitation.')], S.paid ? ['Guest replies & links', () => { location.href = `/manage${location.hash}&tools=1`; }] : null, ['Keyboard shortcuts', shortcuts], ['Ask us on WhatsApp', () => window.open('https://wa.me/919307449339', '_blank', 'noopener')], ['My Hub', async () => { await flush(); location.href = '/my-invites'; }]].filter(Boolean).map(([t, f]) => h('button', { type: 'button', onclick: () => { more.open = false; f(); } }, t))));
  addEventListener('pointerdown', e => { if (more.open && !more.contains(e.target)) more.open = false; });
  panel = h('div', { class: 'sx-scroll' }); side = h('div', { class: 'sx-scroll' }); sheet = h('aside', { class: 'sx-panel', 'aria-label': 'Tools', hidden: true }, h('div', { class: 'sx-panel-h' }, h('h2', {}), btn('Close', () => openTool(null), { icon: 'close' })), panel); bar = h('div', { class: 'sx-ctx', hidden: true, role: 'toolbar', 'aria-label': 'Chosen object' });
  const nav = h('nav', { class: 'sx-nav', 'aria-label': 'Tools' }, TOOLS.map(([k, t]) => h('button', { type: 'button', 'data-k': k, 'aria-pressed': 'false', onclick: () => openTool(tool === k ? null : k) }, icon({ sections: 'sections', details: 'details', style: 'style', motion: 'motion', layers: 'layers' }[k] || k), h('span', { text: t }))));
  app.replaceChildren(h('header', { class: 'sx-top' }, h('a', { href: '/my-invites', class: 'sx-logo', 'aria-label': 'NYOTLY, My Hub', onclick: async e => { if (S.save !== 'saved') { e.preventDefault(); await flush(); location.href = '/my-invites'; } } }, h('img', { src: '/icon-192.png', alt: '', width: 36, height: 36 })), h('div', { class: 'sx-name' }, h('b', { text: [S.c.cover.partnerA, S.c.cover.partnerB].filter(Boolean).join(' & ') || 'My invitation' }), ui.save), h('div', { class: 'sx-hist' }, ui.undo, ui.redo), h('div', { class: 'sx-zoom sx-pc' }, btn('Zoom out', () => setZoom(zoomLevel() - .1), { icon: 'minus' }), ui.zoom, btn('Zoom in', () => setZoom(zoomLevel() + .1), { icon: 'plus' })), more, h('button', { type: 'button', class: 'sx-b sx-prev', onclick: preview, 'aria-label': 'Preview' }, icon('eye'), h('span', { text: 'Preview' })), ui.pub),
    nav, sheet, h('main', { class: 'sx-main' }, cv), h('aside', { class: 'sx-side', 'aria-label': 'Settings of what is chosen' }, side), bar, h('p', { class: 'sr-only', id: 'sx-say', 'aria-live': 'polite' }));
  on('save', m => { ui.save.textContent = m; ui.save.dataset.s = S.save; }); on('zoom', z => { ui.zoom.textContent = `${Math.round(z * 100)}%`; }); on('change', changed); on('select', chosen); on('reset', () => { drawTool(); drawSide(); }); on('tool', k => openTool(k)); on('inspect', () => phone() ? openTool('inspect') : side.scrollTo(0, 0)); on('play', play); on('save-now', () => keepNow()); on('conflict', conflict);
  on('words', () => { if (phone()) openTool('inspect'); requestAnimationFrame(() => { const w = document.querySelector('#sx-words'); if (w) { w.focus(); w.select(); } else if (!phone()) editText(); }); }); on('add-section', k => addSection(sectionPreset(k, doc().occ)));
  await mountCanvas(cv); keys(); changed(); drawSide(); if (fresh && fresh !== 'image') openTool('looks'); else if (!phone()) openTool(doc().secs[0].objs.length ? 'text' : 'art');
  let wide = !phone(); addEventListener('resize', () => { if (wide !== !phone()) { wide = !phone(); drawSide(); chosen(); } });
}
/* The price follows the design: it is on the Publish button, and a step up is said at once. */
const priceNow = () => S.flat ?? PLAN_PRICE[planOf(S.c)], owes = () => S.paid ? upgradeCost(S.have, planOf(S.c)) : 0; let level = 0;
function showPrice() {
  const p = planOf(S.c), was = level; level = p; ui.cost.textContent = S.paid ? (owes() ? ` · ₹${owes()}` : '') : ` · ₹${priceNow()}`;
  if (!was || p <= was || S.flat || S.paid && p <= S.have || p === 3) return;
  setTimeout(() => toast(S.paid ? `Photos after the card are part of “${PLANS[p].name}”: ₹${owes()} more when you update.` : `Photos after the card: the price is now ₹${priceNow()}.`, '', ['See prices', publish]), 900);
}
function changed() { showPrice(); ui.undo.disabled = !canUndo(); ui.redo.disabled = !canRedo(); if (['sections', 'layers'].includes(tool)) drawTool(); }
let lastSec = '';
function chosen() {
  drawSide(); const l = objs(); if (tool === 'layers' || tool === 'sections' || tool === 'back2' && lastSec !== S.sec) drawTool(); lastSec = S.sec;
  bar.hidden = !phone() || !l.length || (tool === 'inspect'); if (tool === 'inspect') { l.length || S.sec ? drawTool() : openTool(null); } else if (phone() && tool && l.length && !['layers', 'back2', 'looks', 'opening'].includes(tool)) openTool(null);
  if (!bar.hidden) { const t = l.length === 1 ? l[0].t : ''; bar.replaceChildren(...[t === 'text' || t === 'btn' ? ['Edit', 'edit', () => emit('words')] : null, ['Style', 'style', () => go('style')], ['Position', 'align', () => go('place')], ['Motion', 'motion', () => go('move')], ['Copy', 'copy', duplicate], ['Forward', 'up', () => order(1)], ['Back', 'down', () => order(-1)], ['Delete', 'bin', remove]].filter(Boolean).map(([n, i, f]) => h('button', { type: 'button', onclick: f }, icon(i), h('span', { text: n })))); }
}
const go = async t => { (await import('./inspect.js')).setTab(t); openTool('inspect'); };
function openTool(k) { closePop(); tool = k; sheet.hidden = !k; document.body.dataset.tool = k || ''; document.querySelectorAll('.sx-nav button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.k === k))); panel.scrollTop = 0; openingStage(k === 'opening'); drawTool(); if (phone()) { chosenBar(); requestAnimationFrame(() => objs().length && showSel()); } }
const chosenBar = () => { bar.hidden = !phone() || !objs().length || tool === 'inspect'; };
let run = 0;
async function drawTool() {
  if (!tool) return; const n = ++run, y = panel.scrollTop, box = h('div', { class: `sx-p is-${tool}` }), open = [...panel.querySelectorAll('details')].map(d => d.open), again = () => drawTool(); sheet.querySelector('h2').textContent = tool === 'inspect' ? (objs().length ? 'This object' : 'This section') : TOOLS.find(t => t[0] === tool)[1];
  if (tool === 'inspect') inspect(box, () => { drawTool(); }); else await PANEL[tool](box, again); if (n !== run) return; const same = panel.firstChild?.className === box.className; panel.replaceChildren(box); if (same) { const ds = [...box.querySelectorAll('details')]; if (ds.length === open.length) ds.forEach((d, i) => { d.open = open[i] || d.open; }); panel.scrollTop = y; }
}
function drawSide() { if (phone()) return side.replaceChildren(); const y = side.scrollTop, key = S.sel.join() || S.sec, open = [...side.querySelectorAll('details')].map(d => d.open), box = h('div', { class: 'sx-p' }, head(objs().length > 1 ? `${objs().length} objects` : objs().length ? { text: 'Text', btn: 'Button', art: 'Artwork', img: 'Photo', shape: 'Shape' }[objs()[0].t] : 'Section')); inspect(box, drawSide); side.replaceChildren(box); if (side.dataset.k === key) { const ds = [...box.querySelectorAll('details')]; if (ds.length === open.length) ds.forEach((d, i) => { d.open = open[i]; }); side.scrollTop = y; } side.dataset.k = key; }
/** Play the motion of what is chosen, right on the canvas. */
function play() { requestAnimationFrame(() => { for (const o of objs()) { const e = elOf(o.id), r = e?.closest('.st-doc'); if (!e) return; r.classList.add('is-live'); r.querySelectorAll('.st-o,.st-sec').forEach(x => x !== e && x.classList.add('in')); e.classList.remove('in', 'on'); void e.offsetWidth; e.classList.add('in', 'on'); clearTimeout(play.t); play.t = setTimeout(() => { r.classList.remove('is-live'); }, 4600); } }); }

/* ───── saving, versions, conflict ───── */
const copyText = (t, m) => navigator.clipboard.writeText(t).then(() => toast(m), () => prompt('Copy this link:', t));
const keepNow = async () => { if (await flush()) { await keepPoint('Saved by you'); toast('Saved. You can come back to this version later.'); } }, saveNow = keepNow;
const dialog = (title, ...kids) => { const d = h('dialog', { class: 'sx-dlg', 'aria-label': title }, h('div', { class: 'sx-panel-h' }, h('h2', { text: title }), btn('Close', () => d.close(), { icon: 'close' })), h('div', { class: 'sx-dlg-b' }, ...kids)); d.addEventListener('close', () => d.remove()); document.body.append(d); d.showModal(); return d; };
async function versions() {
  await flush(); const r = await api('/history').catch(() => null), j = r?.ok ? await r.json() : null; const list = j?.items || [], when = x => new Date(x).toLocaleString('en-IN', { day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' });
  const d = dialog('Earlier versions', !j ? note('Versions could not load. Please try again.') : list.length ? note('Saved for you every few minutes while you work, and whenever you press Save. Going back keeps your present version in this list.') : note('Nothing here yet. The first version is kept after a few minutes of work, or when you press Save.'), h('ul', { class: 'sx-vers' }, list.map(v => h('li', {}, h('span', {}, h('b', { text: when(v.at) }), h('small', { text: v.label || 'Kept automatically' })), btn('Go back to this', async e => { e.currentTarget.disabled = true; await keepPoint('Before going back'); const q = await api(`/history/${v.id}`), c = q.ok ? await q.json() : null; if (!c) return toast('This version could not open. Please try again.', 'bad'); replaceAll(c.content); emit('reset'); d.close(); toast('You are back at that version.', '', ['Undo', undo]); })))));
}
function conflict() { const d = dialog('Changed somewhere else', note('This invitation was changed in another window or on another phone. Which one would you like to keep?'), h('div', { class: 'sx-acts' }, btn('Open the newer one', () => { store.del(backupKey()); location.reload(); }, { cls: 'is-main' }), btn('Keep what I see here', async () => { const r = await api(''), j = r.ok ? await r.json() : null; if (!j) return toast('No connection. Please try again.', 'bad'); S.rev = j.draftRev; S.save = 'pending'; await flush(); d.close(); }))); }
const shortcuts = () => dialog('Keyboard shortcuts', h('dl', { class: 'sx-keys' }, [['Undo / redo', 'Ctrl Z / Ctrl Shift Z'], ['Save', 'Ctrl S'], ['Copy, cut, paste', 'Ctrl C, X, V'], ['Duplicate', 'Ctrl D'], ['Choose all in the section', 'Ctrl A'], ['Group / ungroup', 'Ctrl G / Ctrl Shift G'], ['Forward / back', 'Ctrl ] / Ctrl ['], ['Move', 'Arrows (Shift: 10 steps)'], ['Next object', 'Tab'], ['Write', 'Enter or double click'], ['No snapping', 'Hold Alt while dragging'], ['Choose several', 'Shift click, or drag over them']].flatMap(([a, b]) => [h('dt', { text: a }), h('dd', { text: b })])));

/* ───── preview: the very page guests get, with unsaved work, inside a phone, tablet or computer ───── */
export async function preview() {
  const ids = refsIn(S.c); await Promise.all(ids.map(loadMedia)); globalThis.nyTrack?.('builder_preview', { d: S.config.id });
  const sizes = { phone: [390, 844], small: [360, 640], tablet: [820, 1100], desktop: [1366, 800] }; let dev = phone() ? 'full' : 'phone', f; const hold = h('div', { class: 'pv-hold' }), seg = h('div', { class: 'sx-seg', role: 'group', 'aria-label': 'Screen' });
  const give = e => { if (e.origin !== location.origin || e.source !== f?.contentWindow || e.data !== 'nyotly:studio-ready') return; const content = validateContent(S.config.schema, S.c).value; f.contentWindow.postMessage({ type: 'nyotly:studio', content, media: Object.fromEntries(ids.map(i => [i, blobOf(i)]).filter(x => x[1])), play: true }, location.origin); };
  addEventListener('message', give); const d = h('dialog', { class: 'pv', 'aria-label': 'Preview' }, h('div', { class: 'pv-bar' }, seg, btn('Play again', () => draw(), { icon: 'redo', text: !phone() }), h('button', { type: 'button', class: 'sx-b is-main', onclick: () => d.close() }, 'Back to editing')), hold, h('p', { class: 'pv-note', text: 'This is a private preview. Try the RSVP, links and music: practice replies are not saved.' }));
  const draw = () => { seg.replaceChildren(...[['phone', 'Phone', 'phone'], ['small', 'Small phone', 'phone'], ['tablet', 'Tablet', 'tablet'], ['desktop', 'Computer', 'desktop'], ['full', 'Full screen', 'full']].map(([k, t, i]) => h('button', { type: 'button', 'aria-pressed': String(k === dev), 'aria-label': t, title: t, onclick: () => { dev = k; draw(); } }, icon(i), phone() ? '' : t))); f = h('iframe', { title: 'Preview of your invitation', src: `/preview/${S.config.id}`, allow: 'autoplay; fullscreen; web-share; clipboard-write' }); hold.dataset.d = dev; hold.replaceChildren(f);
    if (dev !== 'full') { const [w, hh] = sizes[dev], k = Math.min(1, (hold.clientWidth - 24) / w, (hold.clientHeight - 24) / hh); Object.assign(f.style, { width: `${w}px`, height: `${hh}px`, transform: `translate(-50%,-50%) scale(${k})` }); } };
  d.addEventListener('close', () => { removeEventListener('message', give); d.remove(); }); document.body.append(d); d.showModal(); draw();
}

/* ───── buy and publish: the same verified checkout as every NYOTLY invitation ───── */
async function publish() {
  const v = validateContent(S.config.schema, S.c), list = review(v.errors), must = list.filter(x => x.must); if (count() === 0 && doc().secs.every(s => !s.st)) return toast('Your page is still empty. Add some words or artwork first.');
  const open = x => { d.close(); if (x.id) { select([x.id]); showSel(); } else if (x.sec) { S.sel = []; S.sec = x.sec; emit('select'); scrollToSec(x.sec); if (phone()) emit('inspect'); } else openTool('details'); };
  const msg = h('p', { class: 'sx-err', role: 'alert', hidden: true }), goBtn = h('button', { type: 'button', class: 'sx-b is-main is-wide', disabled: !!must.length, onclick: async () => { goBtn.disabled = true; goBtn.textContent = 'One moment…'; const fail = m => { msg.textContent = m; msg.hidden = false; goBtn.disabled = false; label(); };
    if (!(await flush())) return fail('Your latest changes could not be saved. Please check your connection and try again.'); await keepPoint(S.paid ? 'Published' : 'Before publishing'); if (owes()) { location.href = `/manage${location.hash.replace(/&.*$/, '')}&upgrade=${planOf(S.c)}`; return; }
    const [r, j] = await sendJson('/content', 'PUT', { content: S.c, baseVersion: S.version, draftRev: S.rev }).catch(() => [{ ok: false }, {}]); if (!r.ok) return fail(j.errors?.[0]?.message || j.error || 'This could not be published. Please try again.');
    S.version = j.version; if (j.draftRev != null) S.rev = j.draftRev; S.saved = JSON.stringify(S.c); if (S.paid) { d.close(); toast('Published. Guests now see this version.', 'good', ['Share on WhatsApp', shareNow]); } else location.href = `/manage${location.hash.replace(/&.*$/, '')}&pay=1`; } });
  const label = () => { goBtn.textContent = owes() ? `Pay ₹${owes()} and update` : S.paid ? 'Update for guests' : `Continue to payment · ₹${priceNow()}`; }; label();
  const plans = h('div', { class: 'sx-plans', role: 'group', 'aria-label': 'Price' }), drawPlans = () => { const p = planOf(S.c); label();
    plans.replaceChildren(...[1, 2, 3].map(n => h('div', { class: n === p ? 'is-on' : '' }, h('span', {}, h('b', { text: PLANS[n].name }), h('small', { text: PLANS[n].text }), n === p ? h('em', { text: S.paid && S.have >= n ? 'Included' : 'Your invitation now' }) : ''), h('strong', { text: S.paid && S.have >= n ? 'Paid' : `₹${S.paid ? upgradeCost(S.have, n) : PLAN_PRICE[n]}` }))),
      h('label', { class: 'sx-gp' }, h('input', { type: 'checkbox', checked: !!doc().gp, onchange: e => { if (e.target.checked) doc().gp = true; else delete doc().gp; commit(); drawPlans(); plans.querySelector('input').focus(); } }), h('span', {}, 'Let guests add their photos', h('small', { text: 'Guests you send a personal link to can add photos. You approve each one before others see it.' }))),
      p === 2 ? note('To pay less, keep photos on your card only and take them off the other sections.') : ''); }; if (!S.flat) drawPlans();
  const kind = S.config.id === WED ? 'Wedding invitation' : 'Invitation'; const d = dialog(S.paid ? 'Update your invitation' : 'Ready to publish?', ...[must.length ? h('div', { class: 'sx-check-l is-must' }, h('b', { text: 'Please complete first' }), ...must.map(x => h('button', { type: 'button', onclick: () => open(x) }, x.text))) : '', list.length > must.length ? h('details', { class: 'sx-check-l', open: list.length - must.length < 5 }, h('summary', { text: `Worth a look (${list.length - must.length})` }), ...list.filter(x => !x.must).slice(0, 20).map(x => h('button', { type: 'button', onclick: () => open(x) }, x.text))) : must.length ? '' : note('Everything looks good.'),
    S.paid ? note('Guests see your changes as soon as you update.') : h('div', { class: 'sx-buy' }, h('p', {}, h('span', { text: `${kind} website, your own design` }), S.flat ? h('b', { text: `₹${S.flat}` }) : ''), h('ul', {}, ['One payment, taxes included', 'Your own link to share on WhatsApp', 'Guest replies, maps, countdown and music', 'Edit any time after publishing'].map(t => h('li', { text: t })))), S.flat ? '' : plans, msg, goBtn, btn('Preview first', () => { d.close(); preview(); }, { cls: 'is-wide' })].filter(Boolean));
}
addEventListener('beforeunload', e => { if (S.ready && S.save && S.save !== 'saved' && JSON.stringify(S.c) !== S.saved) { e.preventDefault(); e.returnValue = ''; } });
/^[A-Za-z0-9_-]{43}$/.test(token) || slugSession ? open() : hp.get('t') ? say('This link is not complete', 'Please open the full private link you saved, or find your invitation in My Hub.') : start();
