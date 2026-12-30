// NYOTLY — My Invitations: the customer's dashboard.
// Sign-in needs only the mobile number used at checkout + the Order ID. The session lives in an HttpOnly cookie;
// this script never sees it. Every number shown comes from the server's real records — nothing is invented here.
import { inviteMessage, timeText } from '/engine/library/message.js';
import { shareDialog } from '/engine/share.js';
import { openPdf, forgetPdfs } from '/engine/pdf/go.js';
const main = document.getElementById('my-main');
const topR = document.getElementById('my-top-r');

/* ───────── tiny helpers ───────── */
function h(tag, attrs, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === 'text') e.textContent = v;
    else if (k === 'class') e.className = v;
    else if (k.startsWith('on')) e.addEventListener(k.slice(2), v);
    else if (k === 'value') e.value = v;
    else if (k === 'checked' || k === 'disabled' || k === 'selected') e[k] = !!v;
    else e.setAttribute(k, v === true ? '' : v);
  }
  for (const c of kids.flat(Infinity)) if (c != null && c !== false) e.append(c instanceof Node ? c : String(c));
  return e;
}
const fmtDate = d => d ? new Date(/^\d{4}-\d{2}-\d{2}$/.test(d) ? d + 'T12:00:00+05:30' : d).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'Asia/Kolkata' }) : '';
const fmtTime = d => d ? new Date(d).toLocaleString('en-IN', { day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit', timeZone: 'Asia/Kolkata' }) : '';
const fmtFull = d => d ? new Date(d).toLocaleString('en-IN', { day: 'numeric', month: 'long', year: 'numeric', hour: 'numeric', minute: '2-digit', timeZone: 'Asia/Kolkata' }) + ' IST' : '';
const n = x => Number(x || 0).toLocaleString('en-IN');
const plural = (x, one, many = one + 's') => `${n(x)} ${Number(x) === 1 ? one : many}`;
let toastT;
function toast(msg, kind = '') { const t = document.getElementById('my-toast'); t.textContent = msg; t.className = `my-toast show ${kind}`; clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('show'), 3400); }
async function copy(text, done = 'Copied.') { try { await navigator.clipboard.writeText(text); toast(done, 'good'); } catch { prompt('Copy this:', text); } }
async function api(path, init = {}) {
  const r = await fetch(`/api/my${path}`, { credentials: 'same-origin', ...init, headers: { ...(init.body && !(init.body instanceof FormData) ? { 'Content-Type': 'application/json' } : {}), ...(init.headers || {}) } }).catch(() => { throw Object.assign(new Error('No connection. Please check your internet and try again.'), { status: 0 }); });
  const j = await r.json().catch(() => ({}));
  if (r.status === 401 && j.code === 'signin') { state.signedIn = false; route(); throw new Error('Please sign in again.'); }
  if (!r.ok) { const e = new Error(j.error || 'Something went wrong. Please try again.'); e.status = r.status; e.data = j; throw e; }
  return j;
}
// a button that fails must say so: anything not caught where it was pressed shows here
addEventListener('unhandledrejection', e => { if (e.reason instanceof Error && 'status' in e.reason) { e.preventDefault(); toast(e.reason.message, 'bad'); } });
const tableName = t => /^table\b/i.test(t) ? t : `Table ${t}`;
const send = (path, method, body) => api(path, { method, body: body === undefined ? undefined : JSON.stringify(body) });
function dialog(title, ...body) {
  const d = h('dialog', { class: 'dlg', 'aria-label': title }, h('div', { class: 'dlg-b' },
    h('button', { type: 'button', class: 'btn btn-q btn-sm dlg-x', onclick: () => d.close(), 'aria-label': 'Close' }, '✕'),
    h('h2', { class: 'my-h2', text: title }), ...body));
  d.addEventListener('close', () => d.remove()); document.body.append(d); d.showModal(); return d;
}
function csv(rows) { return rows.map(r => r.map(v => { const s = v == null ? '' : String(v); return /[",\n]/.test(s) || /^[=+\-@]/.test(s) ? `"${(/^[=+\-@]/.test(s) ? "'" : '') + s.replace(/"/g, '""')}"` : s; }).join(',')).join('\r\n'); }
function download(name, text, type = 'text/csv') { const a = h('a', { href: URL.createObjectURL(new Blob(['\ufeff' + text], { type })), download: name }); document.body.append(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); }
function parseCsv(text) {
  const rows = []; let row = [], cur = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) { if (c === '"') { if (text[i + 1] === '"') { cur += '"'; i++; } else q = false; } else cur += c; }
    else if (c === '"') q = true; else if (c === ',' || c === '\t' || c === ';' && false) { row.push(cur); cur = ''; }
    else if (c === '\n' || c === '\r') { if (c === '\r' && text[i + 1] === '\n') i++; row.push(cur); rows.push(row); row = []; cur = ''; }
    else cur += c;
  }
  if (cur || row.length) { row.push(cur); rows.push(row); }
  return rows.filter(r => r.some(x => x.trim()));
}
const waLink = (phone, text) => `https://wa.me/${String(phone || '').replace(/[^0-9]/g, '')}?text=${encodeURIComponent(text)}`;
const RESP = { yes: ['Attending', 'ok'], no: ['Not attending', 'bad'], maybe: ['Maybe', 'warn'] };
const fcList = o => Object.entries(o || {}).map(([name, v]) => ({ name, ...v }));
const MEAL = { veg: 'Vegetarian', nonveg: 'Non-vegetarian', vegan: 'Vegan', jain: 'Jain', other: 'Other' };

/* ───────── state & routing ───────── */
const state = { signedIn: null, list: null, ws: null, slug: null, tab: 'overview', cache: {} };
const hp = () => new URLSearchParams(location.hash.slice(1));
addEventListener('hashchange', () => route());

async function boot() {
  const join = hp().get('join');
  if (join) {
    history.replaceState(null, '', '/my-invitations');   // the invite code leaves the address bar at once
    try { await send('/join', 'POST', { code: join }); toast('Welcome! You can now help with this invitation.', 'good'); }
    catch (e) { main.replaceChildren(h('div', { class: 'signin' }, h('div', { class: 'card' }, h('h1', { class: 'my-h2', text: 'This link did not work' }), h('p', { class: 'my-muted', text: e.message }), h('a', { class: 'btn', href: '/my-invitations' }, 'Go to sign in')))); return; }
  }
  route();
}

async function route() {
  takePass();
  const p = hp(); state.slug = p.get('inv'); state.tab = p.get('t') || 'overview';
  if (state.signedIn !== false) {
    try { state.list = await api(''); state.signedIn = true; }
    catch (e) { if (state.signedIn !== false && e.status !== 401 && !state.list) { topBar(); return offline(e.message); } if (e.status === 401) state.signedIn = false; }   // a bad connection is not a sign-out
  }
  topBar();
  if (!state.signedIn) return signIn();
  if (state.pass && !openPass()) state.pass = null;
  if (state.slug) return workspace();
  return listView();
}
function offline(text) {
  main.replaceChildren(h('div', { class: 'empty', role: 'alert' }, h('h1', { class: 'my-h2', text: 'We could not load your invitations' }), h('p', { text }), h('p', { class: 'my-small', text: 'You are still signed in and nothing is lost.' }), h('button', { type: 'button', class: 'btn btn-p', onclick: () => { main.replaceChildren(h('p', { class: 'my-muted', text: 'Loading…' })); route(); } }, 'Try again')));
}
/* Entry pass opened with the phone's own camera (works on every phone): nyotly.com/p/<code> → #pass=<code> */
function takePass() { const c = hp().get('pass'); if (!c) return; if (/^[0-9A-Z]{8}$/i.test(c)) state.pass = c.toUpperCase(); history.replaceState(null, '', location.pathname); }
const lastDoor = v => { try { if (v) localStorage.setItem('ny-door', JSON.stringify(v)); else return JSON.parse(localStorage.getItem('ny-door') || 'null'); } catch { return null; } };
function openPass() {
  const list = state.list?.invitations || [], last = lastDoor(), hit = list.find(x => x.slug === last?.slug) || (list.length === 1 ? list[0] : null);
  if (!hit) { toast('Open the celebration, choose Event day, then scan the pass again.'); return false; }
  if (last?.slug === hit.slug) state.fn = last.fn;
  history.replaceState(null, '', `#inv=${encodeURIComponent(hit.slug)}&t=eventday`); state.slug = hit.slug; state.tab = 'eventday'; return true;
}
function topBar() {
  topR.replaceChildren(state.signedIn ? h('button', { type: 'button', class: 'btn btn-sm', onclick: logout }, 'Sign out') : h('a', { class: 'btn btn-sm btn-q', href: '/help' }, 'Help'));
}
async function logout() { try { await send('/logout', 'POST'); } catch {} forgetPdfs(); state.signedIn = false; state.list = null; location.hash = ''; route(); }
function go(slug, tab) { const q = new URLSearchParams(); if (slug) q.set('inv', slug); if (tab && tab !== 'overview') q.set('t', tab); location.hash = q.toString(); }

/* ───────── sign in ───────── */
function signIn() {
  document.title = 'Sign in · My Invitations · NYOTLY';
  const mob = h('input', { id: 'si-mob', type: 'tel', inputmode: 'tel', autocomplete: 'tel', maxlength: '20', required: true, placeholder: '98765 43210' });
  const ord = h('input', { id: 'si-ord', type: 'text', autocomplete: 'off', autocapitalize: 'characters', spellcheck: 'false', maxlength: '24', required: true, placeholder: 'NY-XXXX-XXXX-XXXX' });
  const msg = h('p', { class: 'msg', role: 'alert' });
  const btn = h('button', { type: 'submit', class: 'btn btn-p' }, 'Open my invitations');
  const form = h('form', { class: 'stack', novalidate: true },
    h('div', { class: 'field' }, h('label', { for: 'si-mob', text: 'Mobile number used at checkout' }), mob),
    h('div', { class: 'field' }, h('label', { for: 'si-ord', text: 'Order ID' }), ord, h('span', { class: 'my-small', text: 'On your payment receipt. It starts with NY-' })),
    btn, msg);
  form.addEventListener('submit', async e => {
    e.preventDefault(); msg.textContent = ''; msg.className = 'msg';
    if (mob.value.replace(/[^0-9]/g, '').length < 10) { msg.textContent = 'Please enter your 10-digit mobile number.'; msg.className = 'msg bad'; mob.focus(); return; }
    if (ord.value.replace(/[^0-9a-z]/gi, '').length < 12) { msg.textContent = 'Please enter the full Order ID from your receipt.'; msg.className = 'msg bad'; ord.focus(); return; }
    btn.disabled = true; btn.textContent = 'Checking…';
    try { await send('/login', 'POST', { mobile: mob.value, orderId: ord.value }); state.signedIn = true; mob.value = ord.value = ''; await route(); }
    catch (err) { msg.textContent = err.message; msg.className = 'msg bad'; btn.disabled = false; btn.textContent = 'Open my invitations'; }
  });
  main.replaceChildren(h('div', { class: 'signin' },
    h('p', { class: 'my-eyebrow', text: 'My Invitations' }),
    h('h1', { class: 'my-h1' }, 'Manage your ', h('em', { text: 'celebration' })),
    h('p', { class: 'my-muted', text: 'Guests, RSVPs, reminders, event-day check-in and memories — all in one place.' }),
    state.pass ? h('p', { class: 'card', role: 'status' }, h('b', { text: 'This is a guest’s entry pass. ' }), 'Guests: just show it at the entrance. Hosts and helpers: sign in to check this guest in.') : null,
    h('div', { class: 'card' }, form),
    h('ul', { class: 'signin-why' }, h('li', { text: 'No password, no OTP, no account to create' }), h('li', { text: 'You stay signed in on this device for 24 hours' }), h('li', { text: 'Helping a family member? Ask them for a helper link' })),
    h('div', { class: 'card lost-id', style: 'margin-top:14px' },
      h('h2', { class: 'my-h3', text: 'Lost or forgot to copy your Order ID?' }),
      h('p', { class: 'my-muted', style: 'margin:0 0 10px', text: 'Send us a WhatsApp message from the same mobile number you used for the order, or email us. We will share your Order ID with you.' }),
      h('div', { class: 'row', style: 'justify-content:flex-start' },
        h('a', { class: 'btn btn-wa btn-sm', href: `https://wa.me/919307449339?text=${encodeURIComponent('Hi NYOTLY, I need my Order ID. I am messaging from the mobile number I used for my order.')}`, target: '_blank', rel: 'noopener' }, 'WhatsApp us'),
        h('a', { class: 'btn btn-sm', href: `mailto:support@nyotly.com?subject=${encodeURIComponent('Order ID request')}&body=${encodeURIComponent('Hi NYOTLY,\n\nI need my Order ID. My mobile number used at checkout ends with: ____\nMy invitation link (if you have it): ____\n\nThank you')}` }, 'Email support@nyotly.com')),
      h('p', { class: 'my-small', style: 'margin:8px 0 0', text: 'WhatsApp +91 93074 49339 · We reply within 1 working day.' }))));
  mob.focus();
}

/* Another purchase: each Order ID opens its own invitation (a mobile number alone never does). */
function addOrder() {
  const mob = h('input', { id: 'ao-mob', type: 'tel', inputmode: 'tel', autocomplete: 'tel', maxlength: '20', placeholder: '98765 43210' });
  const ord = h('input', { id: 'ao-ord', type: 'text', autocomplete: 'off', autocapitalize: 'characters', spellcheck: 'false', maxlength: '24', placeholder: 'NY-XXXX-XXXX-XXXX' });
  const msg = h('p', { class: 'msg', role: 'alert' }), btn = h('button', { type: 'submit', class: 'btn btn-sm' }, 'Add invitation');
  return h('details', { class: 'card add-order' }, h('summary', { text: 'Bought another invitation? Add its Order ID' }),
    h('form', { class: 'stack', novalidate: true, onsubmit: async e => {
      e.preventDefault(); msg.textContent = ''; msg.className = 'msg'; btn.disabled = true;
      try { await send('/login', 'POST', { mobile: mob.value, orderId: ord.value }); try { sessionStorage.setItem('my-listed', '1'); } catch {} toast('Invitation added.', 'good'); if (state.slug) go(null); else await route(); }
      catch (err) { msg.textContent = err.message; msg.className = 'msg bad'; btn.disabled = false; }
    } }, h('div', { class: 'field' }, h('label', { for: 'ao-mob', text: 'Mobile number used for that order' }), mob), h('div', { class: 'field' }, h('label', { for: 'ao-ord', text: 'Order ID' }), ord), btn, msg));
}

/* ───────── list of invitations ───────── */
function listView() {
  document.title = 'My Invitations · NYOTLY';
  const { invitations } = state.list;
  if (invitations.length === 1 && !sessionStorage.getItem('my-listed')) { try { sessionStorage.setItem('my-listed', '1'); } catch {} return go(invitations[0].slug); }
  main.replaceChildren(
    h('p', { class: 'my-eyebrow', text: state.list.role === 'owner' ? 'Signed in with your mobile number' : `Signed in as ${state.list.actor}` }),
    h('h1', { class: 'my-h1' }, 'Your ', h('em', { text: 'invitations' })),
    invitations.length ? h('div', { class: 'inv-list' }, invitations.map(i => h('article', { class: 'card inv-card' },
      h('img', { class: 'inv-thumb', src: i.thumb, alt: '', width: '84', height: '150', loading: 'lazy', onerror: e => { e.target.style.visibility = 'hidden'; } }),
      h('div', {},
        h('div', { class: 'row' }, h('span', { class: `pill ${i.status === 'live' ? 'ok' : 'warn'}`, text: i.status === 'live' ? 'Live' : i.status === 'practice' ? 'Not published' : i.status === 'archived' ? 'Ended' : i.status }), h('span', { class: 'pill', text: i.roleLabel })),
        h('h3', { text: i.names }), h('p', { class: 'my-small', text: [i.design, i.date && fmtDate(i.date)].filter(Boolean).join(' · ') }),
        h('p', { class: 'my-small', text: `${n(i.guests)} guests · ${n(i.rsvp.attendees)} attending · ${n(i.opened)} opened` }),
        h('div', { class: 'row', style: 'margin-top:8px' }, h('button', { type: 'button', class: 'btn btn-p btn-sm', onclick: () => go(i.slug) }, 'Manage'), h('a', { class: 'btn btn-sm', href: i.guestUrl, target: '_blank', rel: 'noopener' }, 'View')))))) :
      h('div', { class: 'empty' }, h('p', { text: 'No invitations found for these details yet.' }), h('p', { class: 'my-small', text: 'If you paid recently, please wait a minute and refresh. Invitations activated by our team without online payment can be linked to your number on request.' })),
    state.list.role === 'owner' ? addOrder() : null,
    state.list.role === 'owner' ? h('p', { class: 'my-small', style: 'margin-top:18px' }, h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: async () => { if (!confirm('Sign out on every phone and computer?')) return; await send('/logout-all', 'POST').catch(() => {}); forgetPdfs(); state.signedIn = false; route(); } }, 'Sign out on all devices')) : null);
}

/* ───────── workspace ───────── */
const TABS = [
  ['overview', 'Overview', 'view'], ['guests', 'Guests', 'guests_read'], ['rsvp', 'RSVP', 'view'], ['messages', 'Messages', 'messages'],
  ['analytics', 'Analytics', 'analytics'], ['eventday', 'Event day', 'eventday'], ['memories', 'Memories', 'view'], ['editor', 'Editor', 'edit'], ['settings', 'Settings', 'view'],
];
async function workspace() {
  let ws;
  try { ws = await api(`/inv/${encodeURIComponent(state.slug)}`); } catch (e) { main.replaceChildren(h('div', { class: 'empty' }, h('p', { text: e.message }), e.status === 404 ? null : h('button', { class: 'btn btn-p', onclick: () => workspace() }, 'Try again'), h('button', { class: 'btn', onclick: () => go(null) }, 'Back to my invitations'))); return; }
  state.ws = ws; state.cache = {};
  const can = p => ws.perms.includes(p);
  const tabs = TABS.filter(([, , p]) => can(p));
  if (!tabs.some(t => t[0] === state.tab)) state.tab = 'overview';
  document.title = `${ws.names || 'Invitation'} · My Invitations · NYOTLY`;
  if (ws.status === 'archived') return endedView(ws);
  const pane = h('section', { id: 'ws-pane', role: 'tabpanel', tabindex: '-1' });
  const tabBtns = tabs.map(([id, label]) => h('button', { type: 'button', role: 'tab', class: 'tab', id: `tab-${id}`, 'aria-selected': String(id === state.tab), 'aria-controls': 'ws-pane', onclick: () => go(ws.slug, id) },
    ico(TAB_ICO[id]), label, id === 'memories' && (ws.counts.wishesPending + ws.counts.photosPending) ? h('span', { class: 'dot', text: String(ws.counts.wishesPending + ws.counts.photosPending) }) : null));
  main.replaceChildren(...[
    (state.list?.invitations.length > 1) ? h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: () => go(null), style: 'margin-left:-10px' }, '← All invitations') : null,
    hero(ws),
    h('nav', { class: 'tabs', role: 'tablist', 'aria-label': 'Invitation sections' }, tabBtns), pane].filter(Boolean));
  tabBtns.find(b => b.getAttribute('aria-selected') === 'true')?.scrollIntoView({ inline: 'center', block: 'nearest' });
  await renderTab(pane);
}
async function renderTab(pane, quiet) {
  if (!quiet) pane.replaceChildren(h('p', { class: 'my-muted', text: 'Loading…' }));
  const f = { overview, guests, rsvp, messages, analytics, eventday, memories, editor, settings }[state.tab];
  try { await f(pane, state.ws); } catch (e) { if (quiet) toast(e.message, 'bad'); else pane.replaceChildren(h('div', { class: 'empty' }, h('p', { text: e.message }), h('button', { type: 'button', class: 'btn', onclick: () => renderTab(pane) }, 'Try again'))); }
}
const P = path => `/inv/${encodeURIComponent(state.ws.slug)}${path}`;
const can = p => state.ws.perms.includes(p);
// reload the tab's records without losing the host's place, search or filter
const refresh = async () => { const p = document.getElementById('ws-pane'), y = scrollY; if (!p) return; p.style.minHeight = `${p.offsetHeight}px`; await renderTab(p, true); p.style.minHeight = ''; scrollTo({ top: y, behavior: 'instant' }); };

/* ── overview ── */
function rsvpBar(s) {
  const tot = Math.max(1, s.yes + s.no + s.maybe + (s.pending || 0));
  const seg = [['yes', s.yes, '#1F6B45', 'Attending'], ['maybe', s.maybe, '#C98A1B', 'Maybe'], ['no', s.no, '#A1242E', 'Not attending'], ['pending', s.pending || 0, '#D9CDBB', 'No reply yet']];
  return [h('div', { class: 'bar', role: 'img', 'aria-label': seg.map(x => `${x[3]} ${x[1]}`).join(', ') }, seg.map(([, v, c]) => v ? h('i', { style: `width:${v / tot * 100}%;background:${c}` }) : null)),
    h('div', { class: 'legend' }, seg.map(([, v, c, l]) => h('span', { style: `--c:${c}`, text: `${l} ${n(v)}` })))];
}
/* ── the dashboard: hero, journey, live numbers, actions ── */
/** The last day an invitation is online: 6 months after its event date (the nightly job removes it after this day). */
function removeOn(ws) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(ws.date || '')) return null;
  const [y, m, d] = ws.date.split('-').map(Number), t = new Date(Date.UTC(y, m - 1 + 6, 1));
  const last = new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth() + 1, 0)).getUTCDate();   // 31 Aug + 6 months → 28/29 Feb, like the database
  return `${t.getUTCFullYear()}-${String(t.getUTCMonth() + 1).padStart(2, '0')}-${String(Math.min(d, last)).padStart(2, '0')}`;
}
function endedView(ws) {
  document.title = 'Invitation ended · My Invitations · NYOTLY';
  main.replaceChildren(...[
    (state.list?.invitations.length > 1) ? h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: () => go(null), style: 'margin-left:-10px' }, '← All invitations') : null,
    h('section', { class: 'card ex-ended' },
      h('p', { class: 'my-eyebrow', text: ws.design || 'Invitation' }),
      h('h1', { class: 'my-h2', text: 'This invitation has ended' }),
      h('p', { class: 'my-muted', text: 'As in our Terms, it stayed online for 6 months after the event and has now been removed. The guest link no longer opens, and the guest list, RSVP replies, wishes and photos have been permanently deleted.' }),
      h('p', { class: 'my-muted', text: 'Your payment receipt is kept for your records.' }),
      can('payments') ? h('div', { class: 'row' }, h('button', { type: 'button', class: 'btn btn-p', onclick: () => showReceipts() }, 'View receipt')) : null)].filter(Boolean));
}
const SVGNS = 'http://www.w3.org/2000/svg';
const ICONS = {
  overview: 'M4 13h6V4H4zM14 20h6v-9h-6zM4 20h6v-4H4zM14 4v4h6V4z', guests: 'M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM2 21a7 7 0 0 1 14 0M17 11a3 3 0 1 0 0-6M22 20a5 5 0 0 0-4-5',
  rsvp: 'M4 5h16v14H4zM4 6l8 7 8-7', messages: 'M4 5h16v11H9l-5 4z', analytics: 'M4 20V10M10 20V4M16 20v-7M22 20H2',
  eventday: 'M4 6h16v14H4zM8 3v5M16 3v5M4 11h16M9 15l2 2 4-4', memories: 'M4 6h16v13H4zM8 15l3-3 3 3 2-2 4 4M15 9.5a1 1 0 1 0 0 .1',
  editor: 'M4 20h4L19 9l-4-4L4 16zM13 7l4 4', settings: 'M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM19 12l2-1-1-3-2 .2-1.3-1.3.2-2-3-1-1 2h-1.8l-1-2-3 1 .2 2L6.3 7.2l-2-.2-1 3 2 1v1.8l-2 1 1 3 2-.2 1.3 1.3-.2 2 3 1 1-2h1.8l1 2 3-1-.2-2 1.3-1.3 2 .2 1-3-2-1z',
  plus: 'M12 5v14M5 12h14', bell: 'M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4', pen: 'M4 20h4L19 9l-4-4L4 16z', link: 'M10 14a4 4 0 0 0 6 0l3-3a4 4 0 0 0-6-6l-1 1M14 10a4 4 0 0 0-6 0l-3 3a4 4 0 0 0 6 6l1-1',
  wa: 'M4 20l1.3-4A8 8 0 1 1 8 18.7zM9 9c0 3 3 6 6 6l1.5-1.5-2-1-1 1a5 5 0 0 1-3-3l1-1-1-2z', receipt: 'M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6M9 16h3', pdf: 'M7 3h7l4 4v14H7zM14 3v4h4M12.5 10v6m-2.5-2.5 2.5 2.5 2.5-2.5',
  qr: 'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 14h2v2M14 18h2v2M18 18h2v2', eye: 'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z',
  check: 'M5 12l5 5L20 7',
};
const TAB_ICO = { overview: 'overview', guests: 'guests', rsvp: 'rsvp', messages: 'messages', analytics: 'analytics', eventday: 'eventday', memories: 'memories', editor: 'editor', settings: 'settings' };
function ico(name) {
  const svg = document.createElementNS(SVGNS, 'svg'); svg.setAttribute('viewBox', '0 0 24 24'); svg.setAttribute('aria-hidden', 'true'); svg.setAttribute('class', 'ico');
  const p = document.createElementNS(SVGNS, 'path'); p.setAttribute('d', ICONS[name] || ''); svg.append(p); return svg;
}
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
function countUp(el, to) {
  to = Number(to) || 0; if (calm() || to === 0) { el.textContent = n(to); return; }
  const t0 = performance.now(), dur = Math.min(1400, 500 + to * 25);
  const step = t => { const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = n(Math.round(to * e)); if (k < 1 && el.isConnected) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}
function ring(frac, size = 56, stroke = 6, cls = '') {
  const r = (size - stroke) / 2, c = 2 * Math.PI * r, f = Math.max(0, Math.min(1, frac || 0));
  const svg = document.createElementNS(SVGNS, 'svg'); svg.setAttribute('viewBox', `0 0 ${size} ${size}`); svg.setAttribute('class', `ring ${cls}`); svg.setAttribute('aria-hidden', 'true');
  const mk = (k) => { const e = document.createElementNS(SVGNS, 'circle'); e.setAttribute('cx', size / 2); e.setAttribute('cy', size / 2); e.setAttribute('r', r); e.setAttribute('class', k); e.setAttribute('stroke-width', stroke); return e; };
  const bg = mk('ring-bg'), fg = mk('ring-fg');
  fg.style.strokeDasharray = c; fg.style.strokeDashoffset = c; fg.style.setProperty('--to', c * (1 - f));
  svg.append(bg, fg);
  requestAnimationFrame(() => requestAnimationFrame(() => { fg.style.strokeDashoffset = c * (1 - f); }));
  return svg;
}
function eventAt(ws) {
  if (!ws.date) return null;
  const t = /^\d{1,2}:\d{2}/.test(ws.time || '') ? ws.time.slice(0, 5).padStart(5, '0') : '10:00';
  const d = new Date(`${ws.date}T${t}:00+05:30`); return isNaN(d) ? null : d;
}
let cdTimer;
function countdown(ws) {
  clearInterval(cdTimer);
  const at = eventAt(ws); if (!at) return null;
  const box = h('div', { class: 'hx-cd', role: 'timer', 'aria-label': `Time until ${fmtDate(ws.date)}` });
  const cells = ['days', 'hrs', 'min', 'sec'].map(l => { const b = h('b', { text: '0' }); box.append(h('span', { class: 'hx-cd-c' }, b, h('small', { text: l }))); return b; });
  const tick = () => {
    if (!box.isConnected && cdTimer) { clearInterval(cdTimer); return; }
    let ms = at - Date.now();
    if (ms <= 0) {
      clearInterval(cdTimer);
      const today = new Date().toDateString() === at.toDateString() || ms > -12 * 3600e3;
      box.replaceChildren(h('p', { class: 'hx-cd-done', text: today ? 'The celebration is today ✨' : `Celebrated on ${fmtDate(ws.date)}` }));
      return;
    }
    const v = [Math.floor(ms / 864e5), Math.floor(ms / 36e5) % 24, Math.floor(ms / 6e4) % 60, Math.floor(ms / 1e3) % 60];
    v.forEach((x, i) => { const s = i ? String(x).padStart(2, '0') : n(x); if (cells[i].textContent !== s) cells[i].textContent = s; });
  };
  tick(); cdTimer = setInterval(tick, 1000);
  return box;
}
/* the full message (names, date, time, place, functions, link, wish), ready to read and send */
const share = ws => shareDialog({ content: ws.share, url: ws.guestUrl, occasion: ws.occasion, id: ws.templateId, sides: ws.sideLinks });
function showQr(ws) {
  const box = h('div', { class: 'qr-box' });
  dialog('Scan to open the invitation', box, h('p', { class: 'my-small', style: 'text-align:center', text: ws.guestUrl.replace(/^https?:\/\//, '') }),
    h('p', { class: 'my-muted', text: 'Print it on a welcome board, a card or a sweet box — guests scan it with their phone camera.' }),
    h('div', { class: 'row' }, h('button', { type: 'button', class: 'btn btn-p', onclick: () => printEl(h('div', { style: 'text-align:center;font-family:sans-serif' }, h('h2', { text: ws.names || 'Our invitation' }), box.cloneNode(true), h('p', { text: ws.guestUrl }))) }, 'Print QR'),
      h('button', { type: 'button', class: 'btn', onclick: () => copy(ws.guestUrl, 'Invitation link copied.') }, 'Copy link')));
  import('/js/dist/qr.js').then(m => box.append(m.qrSvg(ws.guestUrl))).catch(() => box.replaceChildren(h('p', { class: 'my-muted', text: 'Could not draw the QR code. Please try again.' })));
}
function hero(ws) {
  const first = state.heroFor !== ws.slug; state.heroFor = ws.slug;
  const live = ws.status === 'live';
  return h('section', { class: `hx${first && !calm() ? ' is-enter' : ''}${state.tab === 'overview' ? '' : ' hx-mini'}`, 'aria-label': 'Your invitation' },
    h('i', { class: 'hx-glow', 'aria-hidden': 'true' }),
    h('a', { class: 'hx-art', href: ws.guestUrl, target: '_blank', rel: 'noopener', 'aria-label': 'Open the invitation as guests see it' },
      h('img', { src: `/img/designs/${ws.templateId}-phone-400.webp`, alt: '', width: '400', height: '866', onerror: e => { const i = e.target, c = `/img/designs/${ws.templateId}-400.webp`; if (i.src.endsWith(c)) i.style.visibility = 'hidden'; else i.src = c; } }),
      h('span', { class: 'hx-art-tap' }, ico('eye'), 'View')),
    h('div', { class: 'hx-body' },
      h('p', { class: 'hx-eye' }, h('span', { class: `hx-live${live ? '' : ' is-off'}` }, h('i', { 'aria-hidden': 'true' }), live ? 'Live for guests' : 'Not published yet'),
        h('span', { text: [ws.design, ws.roleLabel !== 'Owner' ? `You: ${ws.roleLabel}` : null].filter(Boolean).join(' · ') })),
      h('h1', { class: 'hx-names', text: ws.names || 'Your invitation' }),
      h('p', { class: 'hx-when', text: [ws.date && fmtDate(ws.date), ws.venue].filter(Boolean).join(' · ') }),
      removeOn(ws) ? h('p', { class: 'hx-until', text: `Online until ${fmtDate(removeOn(ws))}` }) : null),
    countdown(ws),
    h('div', { class: 'hx-acts' },
        h('button', { type: 'button', class: 'hx-btn hx-btn-wa', onclick: () => share(ws) }, ico('wa'), 'Share'),
        h('button', { type: 'button', class: 'hx-btn', onclick: () => copy(ws.guestUrl, 'Invitation link copied.') }, ico('link'), 'Copy'),
        h('button', { type: 'button', class: 'hx-btn', onclick: () => showQr(ws) }, ico('qr'), 'QR')),
    // one combined card: each side's guests can get their own link
    ws.sideLinks?.length ? h('div', { class: 'hx-sides' }, h('p', { text: 'Or send each side its own link' }), h('div', { class: 'hx-acts' }, ws.sideLinks.map(l => h('button', { type: 'button', class: 'hx-btn', onclick: () => copy(l.url, 'Link copied.') }, ico('link'), l.side === 'bride' ? 'Bride’s guests' : 'Groom’s guests')))) : null);
}
function overview(pane, ws) {
  const c = ws.counts, r = ws.rsvp || {}, replies = (r.yes || 0) + (r.no || 0) + (r.maybe || 0);
  const at = eventAt(ws), past = at && at < Date.now();
  // the journey — each step is ticked only from real records
  const steps = [
    ['Invitation live', ws.status === 'live', null, 'Publish your invitation'],
    ['Guests added', c.guests > 0, can('guests_write') ? ['Add guests', () => go(ws.slug, 'guests')] : null, 'Add your guests'],
    ['Link shared', c.visits > 0 || c.opened > 0, ['Share on WhatsApp', () => share(ws)], 'Share your invitation'],
    ['Replies arriving', replies > 0, can('messages') ? ['Send reminders', () => go(ws.slug, 'messages')] : null, 'Collect replies'],
    ['Event day', !!past || c.checkedIn > 0, can('eventday') ? ['Open event day', () => go(ws.slug, 'eventday')] : null, 'Get ready for the big day'],
  ];
  const done = steps.filter(x => x[1]).length, nextStep = steps.find(x => !x[1]);
  const pct = Math.round(done / steps.length * 100);
  const pctEl = h('b', { text: '0' });
  const journey = h('section', { class: 'pj', 'aria-label': 'Your progress' },
    h('div', { class: 'pj-ring' }, ring(done / steps.length, 92, 9, 'ring-gold'), h('span', {}, pctEl, h('small', { text: '%' }))),
    h('div', { class: 'pj-body' },
      h('p', { class: 'pj-k', text: nextStep ? 'Your next step' : 'All set' }),
      h('h2', { class: 'pj-h', text: nextStep ? nextStep[3] : 'Everything is ready — enjoy the celebration!' }),
      h('ol', { class: 'pj-steps' }, steps.map(([t, ok], i) => h('li', { class: ok ? 'is-ok' : nextStep && nextStep[0] === t ? 'is-now' : '', style: `--i:${i}` }, h('span', { 'aria-hidden': 'true' }, ok ? ico('check') : String(i + 1)), h('em', { text: t }), h('span', { class: 'vh', text: ok ? ' — done' : ' — to do' })))),
      nextStep?.[2] ? h('button', { type: 'button', class: 'pj-go', onclick: nextStep[2][1] }, nextStep[2][0], ' →') : null));
  requestAnimationFrame(() => countUp(pctEl, pct));

  // live numbers with rings
  const tile = (icon, v, label, sub, frac, tone) => {
    const b = h('b', { text: '0' }); requestAnimationFrame(() => countUp(b, v));
    return h('div', { class: `kp kp-${tone}` }, h('div', { class: 'kp-top' }, h('span', { class: 'kp-ico' }, ico(icon)), frac != null ? ring(frac, 40, 5) : null), b, h('span', { class: 'kp-l', text: label }), sub ? h('span', { class: 'kp-s', text: sub }) : null);
  };
  const kpis = h('div', { class: 'kps' },
    tile('guests', c.guests, 'guests on your list', `${n(c.invitedPeople)} people invited`, null, 'a'),
    tile('check', r.attendees, 'people attending', `${n(r.yes)} ${Number(r.yes) === 1 ? 'reply' : 'replies'} said yes`, c.invitedPeople ? (r.attendees || 0) / c.invitedPeople : null, 'b'),
    tile('eye', c.opened, 'personal links opened', c.guests ? `${Math.round(c.opened / c.guests * 100)}% of your list` : 'Add guests to track this', c.guests ? c.opened / c.guests : null, 'c'),
    tile('analytics', c.uniqueVisitors, 'visitors', `${n(c.visits)} visits · link previews excluded`, null, 'd'));

  // one-tap actions
  const act = (icon, t, sub, on, cls = '') => h(typeof on === 'string' ? 'a' : 'button', { class: `qa ${cls}`, ...(typeof on === 'string' ? { href: on, ...(on.startsWith('http') ? { target: '_blank', rel: 'noopener' } : {}) } : { type: 'button', onclick: on }) },
    h('span', { class: 'qa-ico' }, ico(icon)), h('b', { text: t }), h('small', { text: sub }));
  const acts = h('div', { class: 'qas' }, [
    can('guests_write') ? act('plus', 'Add guests', 'Personal links by name', () => go(ws.slug, 'guests'), 'qa-p') : null,
    can('messages') ? act('bell', 'Reminders', 'Nudge who hasn’t replied', () => go(ws.slug, 'messages')) : null,
    can('edit') ? act('pen', 'Edit invitation', 'Change anything, any time', `/manage#inv=${ws.slug}`) : null,
    act('wa', 'WhatsApp', 'A full message, ready to send', () => share(ws)),
    can('edit') ? act('pdf', 'PDF invitation', 'Free, with the same details', () => openPdf({ inv: ws.slug })) : null,
    act('qr', 'QR code', 'For cards & welcome boards', () => showQr(ws)),
    can('payments') ? act('receipt', 'Receipt', 'Print or download', () => showReceipts()) : null,
  ].filter(Boolean));

  // replies donut
  const seg = [['Attending', r.yes || 0, '#1F6B45'], ['Maybe', r.maybe || 0, '#C98A1B'], ['Not attending', r.no || 0, '#A1242E'], ['No reply yet', c.pendingReplies || 0, '#E3D8C6']];
  const tot = seg.reduce((a, x) => a + x[1], 0);
  const donut = document.createElementNS(SVGNS, 'svg'); donut.setAttribute('viewBox', '0 0 42 42'); donut.setAttribute('class', 'dn'); donut.setAttribute('role', 'img');
  donut.setAttribute('aria-label', tot ? seg.map(x => `${x[0]} ${x[1]}`).join(', ') : 'No replies yet');
  { let off = 25; const C = 2 * Math.PI * 15.915;
    const base = document.createElementNS(SVGNS, 'circle'); Object.entries({ cx: 21, cy: 21, r: 15.915, class: 'dn-bg' }).forEach(([k, v]) => base.setAttribute(k, v)); donut.append(base);
    if (tot) seg.forEach(([, v, col], i) => { if (!v) return; const p = v / tot * 100; const e = document.createElementNS(SVGNS, 'circle');
      Object.entries({ cx: 21, cy: 21, r: 15.915, class: 'dn-s', stroke: col, 'stroke-dasharray': `${p} ${100 - p}`, 'stroke-dashoffset': off }).forEach(([k, v2]) => e.setAttribute(k, v2)); e.style.setProperty('--d', `${i * 120}ms`); donut.append(e); off -= p; }); }
  const repliesCard = h('div', { class: 'card rp' }, h('h2', { class: 'my-h3', text: 'Replies' }),
    h('div', { class: 'rp-in' }, h('div', { class: 'rp-dn' }, donut, h('span', {}, h('b', { text: n(replies) }), h('small', { text: replies === 1 ? 'reply' : 'replies' }))),
      h('ul', { class: 'rp-lg' }, seg.map(([l, v, col]) => h('li', { style: `--c:${col}` }, h('span', { text: l }), h('b', { text: n(v) }))))),
    fcList(ws.functionCounts).length ? h('div', { class: 'tbl-wrap', style: 'margin-top:12px' }, h('table', { class: 'tbl' }, h('thead', {}, h('tr', {}, h('th', { text: 'Function' }), h('th', { class: 'n', text: 'Yes' }), h('th', { class: 'n', text: 'People' }), h('th', { class: 'n', text: 'Maybe' }), h('th', { class: 'n', text: 'No' }))),
      h('tbody', {}, fcList(ws.functionCounts).map(f => h('tr', {}, h('td', { text: f.name }), h('td', { class: 'n', text: n(f.yes) }), h('td', { class: 'n', text: n(f.people) }), h('td', { class: 'n', text: n(f.maybe) }), h('td', { class: 'n', text: n(f.no) })))))) : null,
    ws.deadline ? h('p', { class: 'my-small', style: 'margin-top:10px', text: `RSVP deadline: ${fmtDate(ws.deadline)}` }) : null);

  const ro = removeOn(ws), daysLeft = ro ? Math.ceil((new Date(`${ro}T23:59:59+05:30`) - Date.now()) / 864e5) : null;
  const warn = daysLeft != null && daysLeft <= 30 ? h('div', { class: 'card ex-warn', role: 'status' },
    h('h2', { class: 'my-h3', text: daysLeft > 0 ? `Your invitation will be removed in ${plural(daysLeft, 'day')}` : 'Your invitation is being removed' }),
    h('p', { class: 'my-muted', text: `As in our Terms, invitations stay online for 6 months after the event. After ${fmtDate(ro)} the guest link stops working and the guest list, RSVP replies, wishes and photos are permanently deleted. Download anything you want to keep before then. Your receipt stays available.` }),
    h('div', { class: 'row' },
      can('guests_read') ? h('button', { type: 'button', class: 'btn btn-p btn-sm', onclick: () => go(ws.slug, 'guests') }, 'Download guests & RSVPs') : null,
      h('button', { type: 'button', class: 'btn btn-sm', onclick: () => go(ws.slug, 'memories') }, 'Open wishes & photos'))) : null;
  pane.replaceChildren(h('div', { class: 'stack ov' },
    warn, journey, kpis, acts,
    h('div', { class: 'cols' },
      h('div', { class: 'stack' }, repliesCard,
        c.wishesPending + c.photosPending ? h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Waiting for your approval' }), h('p', { class: 'my-muted', text: `${plural(c.wishesPending, 'wish', 'wishes')} · ${plural(c.photosPending, 'photo')}` }), h('button', { class: 'btn btn-sm', onclick: () => go(ws.slug, 'memories') }, 'Review')) : null),
      h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Insights' }),
        ws.insights.length ? h('div', { class: 'ins' }, ws.insights.map(i => h('div', { class: `in ${i.tone}` }, h('b', { text: i.title }), h('p', { text: i.text }),
          i.action ? h('button', { type: 'button', class: 'btn btn-q btn-sm', style: 'margin:4px 0 0 -10px', onclick: () => { const [k, v] = i.action.split(':'); if (k === 'tab') go(ws.slug, v); else { state.audience = v; go(ws.slug, 'messages'); } } }, i.action.startsWith('remind') ? 'Prepare reminders →' : 'Open →') : null,
          h('small', { text: `Based on: ${i.basis}` })))) : h('p', { class: 'my-muted', text: 'Insights appear once you add guests and replies start coming in.' })))));
}
function stat(v, label, sub) { return h('div', { class: 'stat' }, h('b', { text: n(v) }), h('span', { text: label }), sub ? h('span', { class: 'my-small', text: sub }) : null); }

/* ── receipts ── */
async function showReceipts() {
  const { receipts } = await api(P('/receipts'));
  if (!receipts.length) { dialog('Receipt', h('p', { class: 'my-muted', text: 'No online payment is recorded for this invitation under your mobile number. If our team activated it for you, ask support@nyotly.com for the receipt.' })); return; }
  const r = receipts[0];
  // the Order ID is never put into a link: WhatsApp gets the invitation only, the ID stays on the receipt
  const tp = thermal(r);
  dialog('Payment receipt', tp.el, h('div', { class: 'row tp-acts' },
    h('button', { type: 'button', class: 'btn btn-p', onclick: () => tp.reprint() }, 'Re-print'),
    h('button', { type: 'button', class: 'btn', onclick: () => tp.tear() }, 'Tear off'),
    h('button', { type: 'button', class: 'btn', onclick: () => copy(r.orderId, 'Order ID copied.') }, 'Copy Order ID'),
    h('button', { type: 'button', class: 'btn', onclick: () => printEl(receiptView(r)) }, 'Download PDF / Print'),
    h('button', { type: 'button', class: 'btn btn-wa', onclick: () => share(state.ws) }, 'Share invitation')),
    receipts.length > 1 ? h('p', { class: 'my-small', text: `${receipts.length} payments recorded; the latest is shown.` }) : null);
  tp.print();
}

/* A thermal printer: the slip feeds out line by line, gets its PAID stamp, and can be torn off and re-printed. */
function thermal(r) {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const line = (k, v, cls) => h('p', { class: 'tp-l' + (cls ? ' ' + cls : '') }, h('span', { text: k }), h('span', { text: v }));
  const bars = h('div', { class: 'tp-bars', 'aria-hidden': 'true' });
  let x = 0; for (const ch of String(r.orderId)) { x = (x * 31 + ch.charCodeAt(0)) >>> 0; }
  for (let i = 0; i < 44; i++) { x = (x * 1103515245 + 12345) >>> 0; bars.append(h('i', { style: `width:${1 + (x % 3)}px` })); }
  const test = r.mode === 'test';
  const stamp = h('div', { class: 'tp-stamp' + (test ? ' is-test' : ''), 'aria-hidden': 'true' }, h('b', { text: test ? 'TEST' : 'PAID' }), h('small', { text: test ? 'no money moved' : fmtDate(r.paidAt) }));
  const slip = h('article', { class: 'tp-slip', 'aria-label': 'Receipt' },
    h('div', { class: 'tp-head' }, h('img', { src: '/logo-t.webp', alt: 'NYOTLY', width: '120', height: '38' }), h('small', { text: 'Interactive invitation website' })),
    h('p', { class: 'tp-rule' }),
    line('ORDER', r.orderId, 'tp-strong'), line('DATE', fmtFull(r.paidAt)), line('PAYMENT', r.paymentId || '—'),
    r.mobile ? line('MOBILE', r.mobile) : null,
    h('p', { class: 'tp-rule' }),
    line(`1 × ${r.design}`, `₹${n(r.amount)}`),
    r.names ? h('p', { class: 'tp-sub tp-for', text: `For ${r.names}` }) : null,
    r.eventDate ? h('p', { class: 'tp-sub', text: [fmtDate(r.eventDate), r.venue].filter(Boolean).join(' · ') }) : null,
    h('p', { class: 'tp-rule' }),
    line('TOTAL', `₹${n(r.amount)}`, 'tp-total'),
    h('p', { class: 'tp-sub tp-c', text: 'Inclusive of applicable taxes · verified with Razorpay' }),
    h('p', { class: 'tp-rule' }),
    h('p', { class: 'tp-thanks' }, 'THANK YOU', h('span', { lang: 'hi', text: ' · धन्यवाद' })),
    bars, h('p', { class: 'tp-sub tp-c', text: r.orderId }),
    h('p', { class: 'tp-sub tp-c', text: 'Payment receipt — not a tax invoice' }),
    stamp);
  const feed = h('div', { class: 'tp-feed' }, slip);
  const note = h('div', { class: 'tp-note', hidden: true }, h('b', { text: 'Receipt torn off' }), h('span', { text: 'Tap Re-print for a fresh copy any time.' }));
  const led = h('i', { class: 'tp-led' });
  const el = h('div', { class: 'tp' }, h('div', { class: 'tp-printer', 'aria-hidden': 'true' }, h('span', { class: 'tp-brand', text: 'NYOTLY' }), led, h('span', { class: 'tp-slot' })), feed, note);
  let busy = false;
  async function print() {
    if (busy) return; busy = true;
    note.hidden = true; slip.hidden = false; stamp.classList.remove('is-on'); slip.getAnimations().forEach(a => a.cancel());
    const anchor = slip.querySelector('.tp-for') || slip.querySelector('.tp-total'); if (anchor) stamp.style.top = `${anchor.offsetTop - 8}px`;
    if (still) { stamp.classList.add('is-on'); busy = false; return; }
    led.classList.add('is-on');
    const H = slip.offsetHeight, steps = 14, kf = [];
    // a thermal printer feeds in short bursts, not one smooth slide
    for (let i = 0; i <= steps; i++) { const y = -H + (H * i) / steps; kf.push({ transform: `translateY(${y}px)`, offset: i / steps }); }
    await slip.animate(kf, { duration: 1900, easing: 'steps(28, end)', fill: 'both' }).finished.catch(() => {});
    led.classList.remove('is-on');
    stamp.classList.add('is-on');
    busy = false;
  }
  async function tear() {
    if (busy || slip.hidden) return; busy = true;
    slip.classList.add('is-torn');
    if (!still) await slip.animate([{ transform: 'none', opacity: 1 }, { transform: 'translate(6px,-4px) rotate(-1.5deg)', opacity: 1, offset: .15 }, { transform: 'translate(40px,420px) rotate(14deg)', opacity: 0 }], { duration: 900, easing: 'cubic-bezier(.5,0,.7,.4)', fill: 'both' }).finished.catch(() => {});
    slip.hidden = true; slip.classList.remove('is-torn'); note.hidden = false; busy = false;
  }
  return { el, print, reprint: print, tear };
}
function receiptView(r) {
  return h('div', { class: 'rcpt' },
    h('div', { class: 'rcpt-h' }, h('p', { class: 'my-eyebrow', text: 'NYOTLY · Payment receipt' }), h('h2', { text: r.names || 'Your invitation' }), h('p', { style: 'margin:0', text: `${r.product} · ${r.design}` })),
    h('div', { class: 'rcpt-b' },
      h('dl', {}, h('dt', { text: 'Order ID' }), h('dd', { text: r.orderId }), h('dt', { text: 'Payment ID' }), h('dd', { text: r.paymentId || '—' }),
        h('dt', { text: 'Paid on' }), h('dd', { text: fmtFull(r.paidAt) }), h('dt', { text: 'Status' }), h('dd', { text: r.mode === 'test' ? 'Test payment (no money moved)' : 'Paid · verified with Razorpay' }),
        r.mobile ? [h('dt', { text: 'Mobile' }), h('dd', { text: r.mobile })] : null,
        r.eventDate ? [h('dt', { text: 'Celebration' }), h('dd', { text: [fmtDate(r.eventDate), r.venue].filter(Boolean).join(' · ') })] : null,
        h('dt', { text: 'Invitation' }), h('dd', { text: location.origin.replace(/^https?:\/\//, '') + r.guestUrl })),
      h('div', { class: 'rcpt-tot' }, h('span', { text: 'Amount paid' }), h('b', { text: `₹${n(r.amount)}` }))),
    h('div', { class: 'rcpt-f', text: 'Payment receipt — not a tax invoice. Amount inclusive of applicable taxes. Manage your invitation at nyotly.com/my-invitations with your mobile number and Order ID. Help: support@nyotly.com' }));
}
function printEl(el) {
  const box = h('div', { class: 'print-only' }, el); document.body.append(box); document.body.classList.add('printing');
  const done = () => { document.body.classList.remove('printing'); box.remove(); removeEventListener('afterprint', done); };
  addEventListener('afterprint', done); setTimeout(() => { print(); setTimeout(done, 1500); }, 50);
}

/* ── guests ── */
async function guests(pane, ws) {
  const d = state.cache.guests = await api(P('/guests'));
  const PAGE = 40;
  let filter = state.gFilter || 'all', q = state.cache.gQ || '', group = state.cache.gGroup || '', sort = state.cache.gSort || 'added', shown = state.cache.gShown || PAGE;
  const listEl = h('ul', { class: 'list' }), moreEl = h('div', { class: 'row', style: 'justify-content:center' });
  const countEl = h('p', { class: 'my-small' });
  const F = { all: ['All', () => true], pending: ['No reply', g => !g.rsvp && g.linkStatus === 'active'], yes: ['Attending', g => g.rsvp?.response === 'yes'], maybe: ['Maybe', g => g.rsvp?.response === 'maybe'], no: ['Not attending', g => g.rsvp?.response === 'no'],
    notopened: ['Not opened', g => !g.firstOpen && g.linkStatus === 'active'], vip: ['VIP', g => g.vip], off: ['Link off', g => g.linkStatus !== 'active'] };
  const chips = h('div', { class: 'chips', role: 'group', 'aria-label': 'Filter guests' }, Object.entries(F).filter(([k, [, f]]) => k === 'all' || k === filter || d.guests.some(f)).map(([k, [l]]) => h('button', { type: 'button', class: 'chip', 'aria-pressed': String(k === filter), onclick: e => { filter = state.gFilter = k; shown = PAGE; chips.querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', String(c === e.currentTarget))); draw(); } }, l, h('i', { class: 'chip-n', text: n(d.guests.filter(F[k][1]).length) }))));
  const search = h('input', { class: 'inp', type: 'search', placeholder: 'Search name, family, table…', 'aria-label': 'Search guests', value: q, oninput: e => { q = state.cache.gQ = e.target.value.toLowerCase(); shown = PAGE; draw(); } });
  const groups = [...new Set(d.guests.map(g => g.category).filter(Boolean))].sort(), fns = (d.functions || []).length > 1 ? d.functions : [];
  const groupSel = groups.length || fns.length ? h('select', { class: 'inp sel', 'aria-label': 'Show one group or function', onchange: e => { group = state.cache.gGroup = e.target.value; shown = PAGE; draw(); } },
    h('option', { value: '', text: 'Everyone' }), groups.length ? h('optgroup', { label: 'Group' }, groups.map(x => h('option', { value: `g:${x}`, text: x, selected: group === `g:${x}` }))) : null, fns.length ? h('optgroup', { label: 'Invited to' }, fns.map(x => h('option', { value: `f:${x}`, text: x, selected: group === `f:${x}` }))) : null) : null;
  const sortSel = d.guests.length > 8 ? h('select', { class: 'inp sel', 'aria-label': 'Sort guests', onchange: e => { sort = state.cache.gSort = e.target.value; draw(); } }, [['added', 'In order added'], ['new', 'Newest first'], ['name', 'Name A–Z'], ['table', 'By table']].map(([k, l]) => h('option', { value: k, text: l, selected: k === sort }))) : null;
  const inGroup = g => !group || (group[0] === 'g' ? g.category === group.slice(2) : !g.functions?.length || g.functions.includes(group.slice(2)));
  const order = l => sort === 'new' ? [...l].reverse() : sort === 'name' ? [...l].sort((a, b) => a.name.localeCompare(b.name)) : sort === 'table' ? [...l].sort((a, b) => (a.table || '\uffff').localeCompare(b.table || '\uffff', undefined, { numeric: true })) : l;
  function draw() {
    const list = order(d.guests.filter(F[filter][1]).filter(inGroup)).filter(g => !q || [g.name, g.family, g.category, g.table].join(' ').toLowerCase().includes(q));
    countEl.textContent = `${n(list.length)} of ${n(d.guests.length)} guests`;
    listEl.replaceChildren(...(list.length ? list.slice(0, shown).map(guestItem) : [h('li', { class: 'empty', text: d.guests.length ? 'No guests match.' : 'No guests yet. Add them one by one, or import a list.' })]));
    state.cache.gShown = shown;
    moreEl.replaceChildren(...(list.length > shown ? [h('button', { type: 'button', class: 'btn', onclick: () => { const at = shown; shown += PAGE * 2; draw(); listEl.children[at]?.querySelector('button, a')?.focus({ preventScroll: true }); } }, `Show more (${n(list.length - shown)} left)`)] : []));
  }
  function guestItem(g) {
    const r = g.rsvp, msg = inviteText(ws, g);
    return h('li', { class: 'item' },
      h('div', {}, h('div', { class: 'item-t' }, g.name, g.family ? h('span', { class: 'my-small', text: ` · ${g.family}` }) : null, g.vip ? h('span', { class: 'pill info', style: 'margin-left:6px', text: 'VIP' }) : null),
        h('div', { class: 'item-s', text: [`${g.allowed} ${g.allowed > 1 ? 'people' : 'person'}`, g.category, g.table && tableName(g.table), g.functions?.length ? g.functions.join(', ') : null].filter(Boolean).join(' · ') }),
        h('div', { class: 'row', style: 'margin-top:4px;justify-content:flex-start' },
          r ? h('span', { class: `pill ${RESP[r.response][1]}`, text: `${RESP[r.response][0]}${r.response !== 'no' ? ` · ${r.count}` : ''}` }) : h('span', { class: 'pill', text: 'No reply' }),
          g.linkStatus !== 'active' ? h('span', { class: 'pill bad', text: 'Link switched off' }) : g.firstOpen ? h('span', { class: 'pill info', text: `Opened ${g.visits > 1 ? g.visits + '×' : ''}` }) : h('span', { class: 'pill', text: 'Not opened' }),
          g.checkins?.length ? h('span', { class: 'pill ok', text: 'Checked in' }) : null)),
      h('div', { class: 'row' },
        g.url && g.phone && g.phone !== 'hidden' && can('messages') ? h('a', { class: 'btn btn-wa btn-sm', href: waLink(g.phone, msg), target: '_blank', rel: 'noopener', onclick: () => logMsg('invite', [{ guestId: g.id, body: msg }]) }, 'WhatsApp') : null,
        g.url ? h('button', { type: 'button', class: 'btn btn-sm', onclick: () => copy(g.url, `${g.name}'s personal link copied.`) }, 'Copy link') : null,
        can('guests_write') ? h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: () => replyDlg(g) }, r ? 'Change reply' : 'Add reply') : null,
        can('guests_write') ? h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: () => guestForm(g) }, 'Edit') : null));
  }
  const tools = h('div', { class: 'toolbar' }, search,
    can('guests_write') ? h('button', { type: 'button', class: 'btn btn-p', onclick: () => guestForm() }, '+ Add guest') : null,
    can('guests_write') ? h('button', { type: 'button', class: 'btn', onclick: importDlg }, 'Import list') : null,
    can('export') ? h('button', { type: 'button', class: 'btn', onclick: () => exportGuests(d.guests) }, 'Export') : null,
    can('eventday') && d.guests.length ? h('button', { type: 'button', class: 'btn', onclick: () => printPasses(d.guests) }, 'Print passes') : null);
  pane.replaceChildren(h('div', { class: 'stack' }, tools, chips, groupSel || sortSel ? h('div', { class: 'toolbar' }, groupSel, sortSel) : null, countEl, listEl, moreEl,
    h('p', { class: 'my-small', text: 'Each guest gets a private link that greets them by name, remembers their reply and lets them change it. Switching a link off stops it working at once.' })));
  draw();
}
function inviteText(ws, g) {
  return inviteMessage(ws.share, { url: g.url, occasion: ws.occasion, id: ws.templateId, guest: g });
}
/* a reply given by phone or in person: the host records or corrects it; the earlier reply stays in History */
function replyDlg(g) {
  const cur = g.rsvp?.response || 'yes', msg = h('p', { class: 'msg', role: 'alert' });
  const radios = ['yes', 'maybe', 'no'].map(k => h('input', { type: 'radio', name: 'rp', value: k, checked: k === cur, onchange: () => { cnt.hidden = k === 'no'; } }));
  const count = h('input', { id: 'rp-n', type: 'number', min: '1', max: String(g.allowed), inputmode: 'numeric', value: String(g.rsvp?.count || g.allowed) });
  const cnt = h('div', { class: 'field' }, h('label', { for: 'rp-n', text: `How many people? (up to ${g.allowed})` }), count); cnt.hidden = cur === 'no';
  const save = h('button', { type: 'submit', class: 'btn btn-p' }, 'Save reply');
  const form = h('form', { class: 'stack', novalidate: true }, h('p', { class: 'my-muted', text: 'For guests who told you by phone or in person. They can still change it from their personal link.' }),
    h('fieldset', { class: 'field', style: 'border:0;padding:0;margin:0' }, h('legend', { class: 'lbl', text: 'Their reply' }), radios.map(r => h('label', { class: 'chk' }, r, h('span', { text: RESP[r.value][0] })))), cnt, msg,
    h('div', { class: 'row' }, save, g.rsvp?.id ? h('button', { type: 'button', class: 'btn btn-d btn-sm', onclick: async () => { if (await removeReply(g.rsvp.id, g.name)) dlg.close(); } }, 'Remove reply') : null));
  form.addEventListener('submit', async e => {
    e.preventDefault(); const response = radios.find(r => r.checked)?.value, k = Number(count.value);
    if (response !== 'no' && !(Number.isInteger(k) && k >= 1 && k <= g.allowed)) { msg.className = 'msg bad'; msg.textContent = `Please enter a number from 1 to ${g.allowed}. To allow more people, edit the guest.`; count.focus(); return; }
    save.disabled = true;
    try { await send(P(`/guests/${g.id}/reply`), 'POST', { response, count: k }); dlg.close(); toast('Reply saved.', 'good'); refresh(); } catch (err) { msg.className = 'msg bad'; msg.textContent = err.message; save.disabled = false; }
  });
  const dlg = dialog(`${g.name}'s reply`, form);
}
async function removeReply(id, name) {
  if (!confirm(`Remove ${name}'s reply? It leaves your totals and cannot be brought back.`)) return false;
  await send(P(`/rsvps/${id}`), 'DELETE'); toast('Reply removed.'); refresh(); return true;
}
async function logMsg(kind, items, channel = 'whatsapp_link') { try { await send(P('/messages'), 'POST', { kind, channel, items }); } catch {} }
function guestForm(g = null) {
  const fns = state.cache.guests?.functions || state.ws.functions || [];
  const f = {
    name: h('input', { id: 'gf-name', maxlength: '80', value: g?.name || '', required: true, autocomplete: 'off' }),
    family: h('input', { id: 'gf-family', maxlength: '80', value: g?.family || '', placeholder: 'e.g. Sharma family' }),
    phone: h('input', { id: 'gf-phone', type: 'tel', inputmode: 'tel', maxlength: '20', value: g?.phone && g.phone !== 'hidden' ? g.phone : '', placeholder: 'For WhatsApp' }),
    allowed: h('input', { id: 'gf-allowed', type: 'number', min: '1', max: '20', value: String(g?.allowed || 1), inputmode: 'numeric' }),
    category: h('input', { id: 'gf-cat', maxlength: '40', value: g?.category || '', placeholder: "e.g. Bride's side, Office", list: 'gf-cats' }),
    table: h('input', { id: 'gf-table', maxlength: '40', value: g?.table || '' }),
    greeting: h('input', { id: 'gf-greet', maxlength: '160', value: g?.greeting || '', placeholder: 'e.g. Respected Sharma ji,' }),
    message: h('textarea', { id: 'gf-inv', maxlength: '400', rows: '3', placeholder: 'e.g. Chacha ji, no celebration of ours is complete without you.' }, g?.message || ''),
    notes: h('textarea', { id: 'gf-notes', maxlength: '500', rows: '2' }, g?.notes || ''),
    vip: h('input', { type: 'checkbox', id: 'gf-vip', checked: g?.vip }),
  };
  const fnBoxes = fns.map(x => h('input', { type: 'checkbox', value: x, checked: !g?.functions?.length || g.functions.includes(x) }));
  const msg = h('p', { class: 'msg', role: 'alert' });
  const fld = (id, label, el, help) => h('div', { class: 'field' }, h('label', { for: id, text: label }), el, help ? h('span', { class: 'my-small', text: help }) : null);
  const save = h('button', { type: 'submit', class: 'btn btn-p' }, g ? 'Save' : 'Add guest');
  const form = h('form', { class: 'stack', novalidate: true },
    fld('gf-name', 'Name', f.name), h('div', { class: 'grid2' }, fld('gf-family', 'Family (optional)', f.family), fld('gf-phone', 'Mobile (optional)', f.phone)),
    h('div', { class: 'grid2' }, fld('gf-allowed', 'People on this invitation', f.allowed, 'They cannot RSVP for more.'), fld('gf-cat', 'Group (optional)', f.category)),
    fns.length > 1 ? h('fieldset', { class: 'field', style: 'border:0;padding:0;margin:0' }, h('legend', { class: 'lbl', text: 'Invited to' }), fns.map((x, i) => h('label', { class: 'chk' }, fnBoxes[i], h('span', { text: x })))) : null,
    h('div', { class: 'grid2' }, fld('gf-table', 'Table (optional)', f.table), fld('gf-greet', 'Personal greeting (optional)', f.greeting)),
    fld('gf-inv', 'Personal invitation message (optional)', f.message, 'Only this guest sees it, above the reply form on their link and in the WhatsApp message. Leave it empty to use the family message.'),
    fld('gf-notes', 'Private notes (optional)', f.notes), h('label', { class: 'chk' }, f.vip, h('span', { text: 'VIP guest' })),
    msg, h('div', { class: 'row' }, save,
      g ? h('button', { type: 'button', class: 'btn btn-sm', onclick: () => linkAction(g, 'relink', 'Create a new personal link? The old link stops working.') }, 'New link') : null,
      g ? h('button', { type: 'button', class: 'btn btn-sm', onclick: () => linkAction(g, g.linkStatus === 'active' ? 'revoke' : 'restore', g.linkStatus === 'active' ? `Switch off ${g.name}'s link? It stops working at once.` : null) }, g.linkStatus === 'active' ? 'Switch link off' : 'Switch link on') : null,
      g ? h('button', { type: 'button', class: 'btn btn-d btn-sm', onclick: async () => { if (!confirm(`Remove ${g.name} from the guest list? Their RSVP stays in your RSVP list.`)) return; await send(P(`/guests/${g.id}`), 'DELETE'); dlg.close(); toast('Guest removed.'); refresh(); } }, 'Remove') : null));
  form.addEventListener('submit', async e => {
    e.preventDefault(); msg.textContent = '';
    const body = { name: f.name.value, family: f.family.value, phone: f.phone.value, allowed: Number(f.allowed.value), category: f.category.value, table: f.table.value, greeting: f.greeting.value, message: f.message.value, notes: f.notes.value, vip: f.vip.checked,
      functions: fnBoxes.length > 1 ? fnBoxes.filter(b => b.checked).map(b => b.value) : null };
    if (!body.name.trim()) { msg.textContent = 'Please enter a name.'; msg.className = 'msg bad'; f.name.focus(); return; }
    if (fnBoxes.length > 1 && !body.functions.length) { msg.textContent = 'Choose at least one function.'; msg.className = 'msg bad'; return; }
    save.disabled = true;
    try {
      if (g) await send(P(`/guests/${g.id}`), 'PATCH', body);
      else { const r = await send(P('/guests'), 'POST', body); if (!r.added) throw new Error(r.skipped?.[0]?.reason || 'Not added.'); if (r.warning) alert(`${body.name.trim()} was added, but: ${r.warning}`); }
      dlg.close(); toast(g ? 'Saved.' : `${body.name.trim()} added.`, 'good'); refresh();
    } catch (err) { msg.textContent = err.message; msg.className = 'msg bad'; save.disabled = false; }
  });
  const dlg = dialog(g ? `Edit ${g.name}` : 'Add a guest', form);
  if (!g?.phone || g.phone !== 'hidden') {} else f.phone.placeholder = 'Hidden for your role';
  f.name.focus();
}
async function linkAction(g, what, confirmText) {
  if (confirmText && !confirm(confirmText)) return;
  const r = await send(P(`/guests/${g.id}/${what}`), 'POST');
  document.querySelector('dialog.dlg')?.close();
  if (r.url) await copy(r.url, what === 'relink' ? 'New personal link copied. The old one no longer works.' : 'Link is on again — copied.'); else toast('Link switched off.');
  refresh();
}
function importDlg() {
  const fns = state.cache.guests?.functions || [];
  const ta = h('textarea', { id: 'imp-ta', rows: '8', placeholder: 'Paste from Excel or Google Sheets, or one name per line.\n\nName, Phone, People, Group\nRahul Verma, 9876543210, 2, Office' });
  const file = h('input', { type: 'file', id: 'imp-file', accept: '.csv,text/csv,text/plain' });
  file.addEventListener('change', async () => { const f = file.files?.[0]; if (f && f.size < 2e6) { ta.value = await f.text(); ta.dispatchEvent(new Event('input')); } });
  const msg = h('p', { class: 'msg', role: 'status' });
  const go_ = h('button', { type: 'button', class: 'btn btn-p' }, 'Check the list'), peek = h('div', {});
  let ready = '';   // the text already shown in the preview
  ta.addEventListener('input', () => { ready = ''; go_.textContent = 'Check the list'; peek.replaceChildren(); });
  go_.addEventListener('click', async () => {
    const rows = parseCsv(ta.value.trim());
    if (!rows.length) { msg.textContent = 'Nothing to import.'; msg.className = 'msg bad'; return; }
    const head = rows[0].map(x => x.trim().toLowerCase());
    const NAME = /^((full|guest|guest'?s|invitee|contact)?\s*name|guests?|invitee|नाम)$/;
    const has = head.some(x => NAME.test(x));
    const idx = k => head.findIndex(x => k.test(x));
    const col = has ? { name: idx(NAME), family: idx(/family|surname|last name/), phone: idx(/phone|mobile|whatsapp|cell|contact (no|num)|^(number|contact)$/), email: idx(/mail/), allowed: idx(/people|person|count|pax|allowed|members|(no|number)\.? of|heads/), category: idx(/group|category|side|relation/), table: idx(/table/), functions: idx(/function|event/), greeting: idx(/greet|salutation/), notes: idx(/note/), vip: idx(/vip/) } : { name: 0, phone: 1, allowed: 2, category: 3 };
    const out = (has ? rows.slice(1) : rows).map(r => {
      const v = k => col[k] >= 0 ? (r[col[k]] || '').trim() : '';
      const g = { name: v('name') };
      for (const k of ['family', 'phone', 'email', 'category', 'table', 'greeting', 'notes']) if (v(k)) g[k] = v(k);
      if (v('allowed')) g.allowed = parseInt(v('allowed'), 10) || 1;
      if (v('vip')) g.vip = /^(y|yes|1|true|vip)$/i.test(v('vip'));
      if (v('functions')) g.functions = v('functions').split(/[;|/]/).map(x => x.trim()).filter(x => fns.includes(x));
      return g;
    }).filter(g => g.name);
    if (!out.length) { msg.textContent = 'No names found.'; msg.className = 'msg bad'; return; }
    if (ready !== ta.value) {   // show what we understood before anything is saved
      ready = ta.value; msg.textContent = ''; go_.textContent = `Import ${plural(out.length, 'guest')}`;
      peek.replaceChildren(...[h('p', { class: 'lbl', text: 'Please check the first few:' }), h('div', { class: 'tbl-wrap' }, h('table', { class: 'tbl' }, h('thead', {}, h('tr', {}, ['Name', 'Mobile', 'People', 'Group'].map(x => h('th', { text: x })))),
        h('tbody', {}, out.slice(0, 5).map(g => h('tr', {}, [g.name, g.phone || '–', String(g.allowed || 1), g.category || '–'].map(x => h('td', { text: x }))))))), out.length > 5 ? h('p', { class: 'my-small', text: `and ${n(out.length - 5)} more` }) : null].filter(Boolean));
      return;
    }
    go_.disabled = true; msg.className = 'msg'; msg.textContent = `Importing ${out.length}…`;
    try {
      let added = 0, skipped = [];
      for (let i = 0; i < out.length; i += 1000) { const r = await send(P('/guests'), 'POST', { guests: out.slice(i, i + 1000) }); added += r.added; skipped = skipped.concat(r.skipped || []); }
      msg.className = 'msg good'; msg.textContent = `${added} added.${skipped.length ? ` ${skipped.length} skipped: ${skipped.slice(0, 5).map(s => `${s.name} (${s.reason})`).join('; ')}${skipped.length > 5 ? '…' : ''}` : ''}`;
      refresh();
    } catch (e) { msg.className = 'msg bad'; msg.textContent = e.message; } finally { go_.disabled = false; }
  });
  dialog('Import guests', h('p', { class: 'my-muted', text: 'Columns we understand: Name, Family, Phone, Email, People, Group, Table, Functions (separate with ;), Greeting, Notes, VIP. Names already on the list are skipped.' }),
    h('div', { class: 'stack' }, h('div', { class: 'field' }, h('label', { for: 'imp-file', text: 'CSV file (optional)' }), file), h('div', { class: 'field' }, h('label', { for: 'imp-ta', text: 'Or paste here' }), ta), peek, msg,
      h('div', { class: 'row' }, go_, h('button', { type: 'button', class: 'btn', onclick: () => download('nyotly-guest-template.csv', csv([['Name', 'Family', 'Phone', 'People', 'Group', 'Table', 'Functions', 'VIP'], ['Rahul Verma', 'Verma family', '9876543210', '2', 'Office', '', fns.join(';'), 'no']])) }, 'Download template'))));
}
function exportGuests(list) {
  const fns = state.cache.guests?.functions || [];
  const rows = [['Name', 'Family', 'Phone', 'Email', 'People invited', 'Group', 'Table', 'VIP', 'Invited to', 'Reply', 'Attending count', ...fns.map(f => `${f}`), 'Meals', 'Message', 'Opened', 'Visits', 'Personal link']];
  for (const g of list) { const r = g.rsvp;
    rows.push([g.name, g.family, g.phone === 'hidden' ? '' : g.phone, g.email, g.allowed, g.category, g.table, g.vip ? 'yes' : '', (g.functions || fns).join('; '), r ? RESP[r.response][0] : 'No reply', r?.count ?? '',
      ...fns.map(f => r?.functions?.[f] ? `${RESP[r.functions[f].r]?.[0] || ''} ${r.functions[f].n || ''}`.trim() : ''), r?.meals ? Object.entries(r.meals).map(([k, v]) => `${MEAL[k] || k}: ${v}`).join('; ') : '', r?.message || '', g.firstOpen ? fmtTime(g.firstOpen) : '', g.visits || 0, g.url || '']); }
  download(`guests-${state.ws.slug}.csv`, csv(rows));
}
async function printPasses(list) {
  const { qrSvg } = await import('/js/dist/qr.js');
  const items = list.filter(g => g.pass && g.linkStatus === 'active');
  printEl(h('div', {}, h('h1', { style: 'font:400 22px var(--serif);margin:0 0 10px', text: `${state.ws.names} · Entry passes` }),
    h('div', { class: 'passes' }, items.map(g => h('div', { class: 'pass' }, qrSvg(`${location.origin}/p/${g.pass}`, { size: 130 }), h('b', { text: g.name }), h('div', { text: `${g.allowed} ${g.allowed > 1 ? 'people' : 'person'}${g.table ? ` · ${tableName(g.table)}` : ''}` }), h('div', { style: 'font-family:monospace;letter-spacing:.1em', text: g.pass }))))));
}

/* ── RSVP ── */
async function rsvp(pane, ws) {
  const d = await api(P('/rsvps'));
  let filter = 'all';
  const listEl = h('ul', { class: 'list' });
  const qmap = Object.fromEntries((d.questions || []).map(q => [q.id, q.label]));
  const chips = h('div', { class: 'chips', role: 'group', 'aria-label': 'Filter replies' }, [['all', 'All'], ['yes', 'Attending'], ['maybe', 'Maybe'], ['no', 'Not attending']].map(([k, l]) => h('button', { type: 'button', class: 'chip', 'aria-pressed': String(k === filter), onclick: e => { filter = k; chips.querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', String(c === e.currentTarget))); draw(); } }, l)));
  function draw() {
    const list = d.responses.filter(r => filter === 'all' || r.response === filter);
    listEl.replaceChildren(...(list.length ? list.map(r => h('li', { class: 'item' },
      h('div', {}, h('div', { class: 'item-t' }, r.name, h('span', { class: `pill ${RESP[r.response][1]}`, style: 'margin-left:8px', text: `${RESP[r.response][0]}${r.response !== 'no' ? ` · ${r.count}` : ''}` })),
        h('div', { class: 'item-s', text: [fmtTime(r.at), r.personal ? 'Personal link' : 'General link', r.revision > 1 ? `changed ${r.revision - 1}×` : null].filter(Boolean).join(' · ') }),
        r.functions ? h('div', { class: 'item-s', text: Object.entries(r.functions).map(([f, v]) => `${f}: ${RESP[v.r]?.[0] || v.r}${v.r !== 'no' && v.n ? ` (${v.n})` : ''}`).join(' · ') }) : null,
        r.meals ? h('div', { class: 'item-s', text: 'Meals: ' + Object.entries(r.meals).map(([k, v]) => `${MEAL[k] || k} ${v}`).join(', ') }) : null,
        r.answers ? h('div', { class: 'item-s', text: Object.entries(r.answers).map(([k, v]) => `${qmap[k] || k}: ${v}`).join(' · ') }) : null,
        r.details && (r.details.diet || r.details.accessibility || r.details.stay || r.details.transport) ? h('div', { class: 'item-s', text: [r.details.diet && `Diet: ${r.details.diet}`, r.details.accessibility && `Access: ${r.details.accessibility}`, r.details.stay && 'Needs stay', r.details.transport && 'Needs transport'].filter(Boolean).join(' · ') }) : null,
        r.message ? h('p', { style: 'margin:6px 0 0;font-style:italic', text: `“${r.message}”` }) : null),
      r.revision > 1 || can('guests_write') ? h('div', { class: 'row' }, r.revision > 1 ? h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: () => history_(r) }, 'History') : null,
        can('guests_write') ? h('button', { type: 'button', class: 'btn btn-q btn-sm', 'aria-label': `Remove ${r.name}'s reply`, onclick: () => removeReply(r.id, r.name) }, 'Remove') : null) : null)) : [h('li', { class: 'empty', text: 'No replies yet.' })]));
  }
  async function history_(r) {
    const { history } = await api(P(`/rsvps/${r.id}/history`));
    dialog(`${r.name}: earlier replies`, h('ul', { class: 'list' }, history.map(x => h('li', { class: 'item' }, h('div', {}, h('div', { class: 'item-t', text: `${RESP[x.snapshot.response || (x.snapshot.attending ? 'yes' : 'no')]?.[0]} · ${x.snapshot.guest_count}` }), h('div', { class: 'item-s', text: `Replaced ${fmtTime(x.created_at)}` }))))));
  }
  const s = d.summary, mealTot = Object.entries(s.meals || {}).filter(([, v]) => v);
  pane.replaceChildren(h('div', { class: 'stack' },
    h('div', { class: 'stats' }, stat(s.yes, 'replied yes', `${n(s.attendees)} people`), stat(s.maybe, 'maybe'), stat(s.no, 'cannot come'), stat(s.accompanying, 'accompanying guests')),
    fcList(d.functions).length ? h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'By function' }), h('div', { class: 'tbl-wrap' }, h('table', { class: 'tbl' }, h('thead', {}, h('tr', {}, h('th', { text: 'Function' }), h('th', { class: 'n', text: 'People' }), h('th', { class: 'n', text: 'Yes' }), h('th', { class: 'n', text: 'Maybe' }), h('th', { class: 'n', text: 'No' }))),
      h('tbody', {}, fcList(d.functions).map(f => h('tr', {}, h('td', { text: f.name }), h('td', { class: 'n', text: n(f.people) }), h('td', { class: 'n', text: n(f.yes) }), h('td', { class: 'n', text: n(f.maybe) }), h('td', { class: 'n', text: n(f.no) }))))))) : null,
    mealTot.length ? h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Meals (confirmed guests)' }), h('p', { style: 'margin:0', text: mealTot.map(([k, v]) => `${MEAL[k] || k}: ${n(v)}`).join(' · ') })) : null,
    h('div', { class: 'toolbar' }, chips, can('export') ? h('button', { type: 'button', class: 'btn btn-sm', style: 'margin-left:auto', onclick: () => download(`rsvps-${ws.slug}.csv`, csv([['Name', 'Reply', 'People', 'Functions', 'Meals', 'Answers', 'Diet', 'Accessibility', 'Stay', 'Transport', 'Message', 'When', 'Link'],
      ...d.responses.map(r => [r.name, RESP[r.response][0], r.count, r.functions ? Object.entries(r.functions).map(([f, v]) => `${f}: ${v.r} ${v.n || ''}`).join('; ') : '', r.meals ? Object.entries(r.meals).map(([k, v]) => `${MEAL[k] || k}: ${v}`).join('; ') : '',
        r.answers ? Object.entries(r.answers).map(([k, v]) => `${qmap[k] || k}: ${v}`).join('; ') : '', r.details?.diet || '', r.details?.accessibility || '', r.details?.stay ? 'yes' : '', r.details?.transport ? 'yes' : '', r.message || '', fmtTime(r.at), r.personal ? 'personal' : 'general'])])) }, 'Export') : null),
    listEl));
  draw();
}

/* ── messages (click-to-chat: WhatsApp opens with the text ready; you press send) ── */
const whenWhere = ws => { const l = [ws.date && `*Date:* ${fmtDate(ws.date)}`, ws.time && `*Time:* ${timeText(ws.time)}`, ws.venue && `*Place:* ${ws.venue}`].filter(Boolean); return l.length ? `${l.join('\n')}\n\n` : ''; };
const TEMPLATES = {
  invite: ['Invitation', g => inviteText(state.ws, g)],
  reminder: ['Gentle reminder', g => `Dear ${g.name},\n\nA gentle reminder to let us know if you can join ${state.ws.names}'s celebration.\n\n${whenWhere(state.ws)}Reply here: ${g.url}\n\nThank you!`],
  deadline: ['RSVP deadline', g => `Dear ${g.name},\n\nWe are finalising arrangements${state.ws.deadline ? ` and would love your reply by ${fmtDate(state.ws.deadline)}` : ''}. It takes a few seconds: ${g.url}\n\nWith love`],
  venue: ['Venue & directions', g => `Dear ${g.name},\n\nHere are the details for ${state.ws.names}'s celebration.\n\n${whenWhere(state.ws)}Venue, map and directions: ${g.url}\n\nSee you there!`],
  thanks: ['Thank you', g => `Dear ${g.name},\n\nThank you for being part of our celebration. Your presence and blessings meant the world to us.\n\nWith love, ${state.ws.names}`],
};
async function messages(pane, ws) {
  const [gd, ml] = await Promise.all([state.cache.guests ? Promise.resolve(state.cache.guests) : api(P('/guests')), api(P('/messages'))]);
  state.cache.guests = gd;
  const A = { pending: ['No reply yet', g => !g.rsvp], opened_no_reply: ['Opened, no reply', g => g.firstOpen && !g.rsvp], not_opened: ['Not opened', g => !g.firstOpen], yes: ['Attending', g => g.rsvp?.response === 'yes'], maybe: ['Maybe', g => g.rsvp?.response === 'maybe'], all: ['Everyone', () => true] };
  let aud = A[state.audience] ? state.audience : 'pending'; state.audience = null;
  let kind = 'reminder';
  const audSel = h('select', { id: 'm-aud', onchange: e => { aud = e.target.value; draw(); } }, Object.entries(A).map(([k, [l]]) => h('option', { value: k, text: l, selected: k === aud })));
  const kindSel = h('select', { id: 'm-kind', onchange: e => { kind = e.target.value; draw(); } }, Object.entries(TEMPLATES).map(([k, [l]]) => h('option', { value: k, text: l, selected: k === kind })));
  const listEl = h('ul', { class: 'list' }), info = h('p', { class: 'my-small' });
  const sent = new Set(ml.messages.filter(m => Date.now() - Date.parse(m.created_at) < 864e5).map(m => m.guest_id + '|' + m.kind));
  function draw() {
    const list = gd.guests.filter(g => g.linkStatus === 'active' && g.url).filter(A[aud][1]);
    const withPhone = list.filter(g => g.phone && g.phone !== 'hidden');
    info.textContent = `${n(list.length)} guests · ${n(withPhone.length)} with a mobile number. WhatsApp opens with the message ready — you press send. Nothing is sent automatically.`;
    listEl.replaceChildren(...(list.length ? list.slice(0, 300).map(g => { const text = TEMPLATES[kind][1](g); const done = sent.has(g.id + '|' + kind);
      return h('li', { class: 'item' }, h('div', {}, h('div', { class: 'item-t', text: g.name }), h('div', { class: 'item-s', text: done ? 'Prepared in the last 24 hours' : (g.phone && g.phone !== 'hidden' ? g.phone : 'No mobile number — copy the message instead') })),
        h('div', { class: 'row' },
          g.phone && g.phone !== 'hidden' ? h('a', { class: `btn btn-sm ${done ? '' : 'btn-wa'}`, href: waLink(g.phone, text), target: '_blank', rel: 'noopener', onclick: e => { sent.add(g.id + '|' + kind); e.currentTarget.classList.remove('btn-wa'); logMsg(kind, [{ guestId: g.id, body: text }]); } }, done ? 'Open again' : 'WhatsApp') : null,
          h('button', { type: 'button', class: 'btn btn-sm', onclick: () => { copy(text, 'Message copied.'); logMsg(kind, [{ guestId: g.id, body: text }], 'copied'); } }, 'Copy'))); }) : [h('li', { class: 'empty', text: 'Nobody in this group.' })]));
  }
  pane.replaceChildren(h('div', { class: 'stack' },
    h('div', { class: 'card' }, h('div', { class: 'grid2' }, h('div', { class: 'field' }, h('label', { for: 'm-aud', text: 'Who' }), audSel), h('div', { class: 'field' }, h('label', { for: 'm-kind', text: 'Message' }), kindSel)), info),
    listEl,
    h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Message history' }), ml.messages.length ? h('ul', { class: 'list' }, ml.messages.slice(0, 30).map(m => h('li', { class: 'item' }, h('div', {},
      h('div', { class: 'item-t', text: `${TEMPLATES[m.kind]?.[0] || m.kind} · ${(gd.guests.find(g => g.id === m.guest_id) || {}).name || 'Guest'}` }), h('div', { class: 'item-s', text: `${m.channel === 'copied' ? 'Copied' : 'WhatsApp opened'} by ${m.actor} · ${fmtTime(m.created_at)}` }))))) :
      h('p', { class: 'my-muted', text: 'Messages you prepare are listed here. We record that WhatsApp was opened — not whether it was delivered or read.' }))));
  draw();
}

/* ── analytics ── */
async function analytics(pane, ws) {
  let days = state.days || 30;
  const d = await api(P(`/analytics?days=${days}`));
  const vals = Object.entries(d.daily), max = Math.max(1, ...vals.map(([, v]) => v.visits));
  const LBL = { rsvp_open: 'Opened RSVP', rsvp_submit: 'Sent RSVP', map: 'Opened map', calendar: 'Added to calendar', gallery: 'Viewed photos', audio: 'Played music', video: 'Played video', share: 'Shared', countdown: 'Countdown', wish: 'Wishes', photo: 'Photos' };
  pane.replaceChildren(h('div', { class: 'stack' },
    h('div', { class: 'chips' }, [7, 30, 90].map(x => h('button', { type: 'button', class: 'chip', 'aria-pressed': String(x === days), onclick: () => { state.days = x; refresh(); } }, `${x} days`))),
    h('div', { class: 'stats' }, stat(d.visits, 'visits', 'Same browser within 30 min counts once'), stat(d.unique, 'unique visitors'), stat(d.repeat, 'repeat visits'), stat(d.personalOpened, 'personal links opened', `of ${n(d.guests)} guests`)),
    h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Visits per day' }),
      h('div', { class: 'chart', role: 'img', 'aria-label': `Visits per day over ${days} days, highest ${max}` }, vals.map(([k, v]) => h('div', { class: v.visits ? '' : 'z', style: `height:${v.visits / max * 100}%`, title: `${fmtDate(k)}: ${v.visits} visits, ${v.rsvps} RSVPs` }))),
      h('div', { class: 'chart-x' }, h('span', { text: fmtDate(vals[0]?.[0]) }), h('span', { text: fmtDate(vals.at(-1)?.[0]) }))),
    h('div', { class: 'grid2' },
      h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'What guests did' }), Object.keys(d.interactions).length ? h('ul', { class: 'list' }, Object.entries(d.interactions).sort((a, b) => b[1] - a[1]).map(([k, v]) => h('li', { class: 'item' }, h('span', { text: LBL[k] || k }), h('b', { text: n(v) })))) : h('p', { class: 'my-muted', text: 'Nothing recorded yet.' })),
      h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Sections seen' }), Object.keys(d.sections).length ? h('ul', { class: 'list' }, Object.entries(d.sections).sort((a, b) => b[1] - a[1]).map(([k, v]) => h('li', { class: 'item' }, h('span', { text: k[0].toUpperCase() + k.slice(1) }), h('b', { text: n(v) })))) : h('p', { class: 'my-muted', text: 'Nothing recorded yet.' }))),
    h('p', { class: 'my-small', text: `Link previews by WhatsApp and other apps (${n(d.previews)} of ${n(d.requests)} page loads) are not counted as visits. We never record who a general-link visitor is — only counts.` })));
}

/* ── event day ── */
async function eventday(pane, ws) {
  const d = await api(P('/eventday'));
  let fn = state.fn && d.functions.includes(state.fn) ? state.fn : (d.functions[0] || ''), shown = 40;
  lastDoor({ slug: ws.slug, fn });
  const res = h('div', { 'aria-live': 'assertive' });
  const code = h('input', { class: 'inp', id: 'ci-code', placeholder: 'Pass code, e.g. 7KQ2 M9XA', autocapitalize: 'characters', autocomplete: 'off', maxlength: '12' });
  const search = h('input', { class: 'inp', type: 'search', placeholder: 'Search guest name', 'aria-label': 'Search guest name' });
  const listEl = h('ul', { class: 'list' }), totals = h('div', { class: 'stats' });
  const inFn = g => !fn || !g.functions?.length || g.functions.includes(fn);
  const checked = g => g.checkins.find(c => c.fn === fn);
  const reply = g => g.fnResponses ? g.fnResponses[fn]?.r || (fn ? null : g.response) : g.response;   // the answer for THIS function when the guest gave one
  async function checkIn(body) {
    try {
      const r = await send(P('/eventday/checkin'), 'POST', { ...body, fn });
      res.replaceChildren(h('div', { class: 'ci-res ok' }, `✓ ${r.guest.name} — welcome! `, `${r.arrived} of ${r.guest.allowed}`, r.guest.table ? ` · ${tableName(r.guest.table)}` : '', r.guest.vip ? ' · VIP' : ''));
      const g = d.guests.find(x => x.id === r.guest.id); if (g) g.checkins.push({ id: r.id, fn, arrived: r.arrived, at: r.at }); draw();
      navigator.vibrate?.(60);
    } catch (e) {
      const dup = e.data?.duplicate;
      res.replaceChildren(h('div', { class: `ci-res ${dup ? 'warn' : 'bad'}` }, dup ? `Already checked in: ${e.data.guest?.name}${e.data.at ? ` at ${fmtTime(e.data.at)}` : ''}${e.data.by ? ` by ${e.data.by}` : ''}` : e.message));
      navigator.vibrate?.([40, 60, 40]);
    }
  }
  function draw() {
    const pool = d.guests.filter(inFn), q = search.value.toLowerCase();
    const arrived = pool.reduce((a, g) => a + (checked(g)?.arrived || 0), 0), expected = pool.reduce((a, g) => a + (reply(g) === 'yes' ? Number(g.fnResponses?.[fn]?.n) || g.count || 1 : 0), 0);
    totals.replaceChildren(stat(arrived, 'people arrived'), stat(expected, 'people expected', 'From “yes” replies'), stat(pool.filter(checked).length, 'invitations checked in'), stat(pool.length, 'invitations for this function'));
    const list = pool.filter(g => !q || (g.name + ' ' + (g.family || '')).toLowerCase().includes(q));
    listEl.replaceChildren(...list.slice(0, shown).map(g => { const c = checked(g); return h('li', { class: 'item' },
      h('div', {}, h('div', { class: 'item-t' }, g.name, g.vip ? h('span', { class: 'pill info', style: 'margin-left:6px', text: 'VIP' }) : null), h('div', { class: 'item-s', text: [RESP[reply(g)]?.[0] || 'No reply', `${g.allowed} invited`, g.table && tableName(g.table)].filter(Boolean).join(' · ') })),
      h('div', { class: 'row' }, c ? [h('span', { class: 'pill ok', text: `In · ${c.arrived}` }), h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: async () => { if (!confirm('Undo this check-in?')) return; await send(P(`/eventday/checkin/${c.id}`), 'DELETE'); g.checkins = g.checkins.filter(x => x !== c); draw(); } }, 'Undo')] :
        h('button', { type: 'button', class: 'btn btn-p btn-sm', onclick: () => { const k = g.allowed > 1 ? parseInt(prompt(`How many arrived with ${g.name}? (up to ${g.allowed})`, String(g.count || g.allowed)), 10) : 1; if (k) checkIn({ guestId: g.id, arrived: k }); } }, 'Check in'))); }));
    if (list.length > shown) listEl.append(h('li', { style: 'text-align:center;list-style:none' }, h('button', { type: 'button', class: 'btn', onclick: () => { shown += 80; draw(); } }, `Show more (${n(list.length - shown)} left)`)));
  }
  search.addEventListener('input', () => { shown = 40; draw(); });
  const scanBox = h('div', {});
  const scanBtn = 'BarcodeDetector' in window ? h('button', { type: 'button', class: 'btn btn-p', onclick: () => startScan(scanBox, c => checkIn({ code: c })) }, 'Scan QR pass') : null;
  const form = h('form', { class: 'toolbar', onsubmit: e => { e.preventDefault(); if (code.value.trim()) { checkIn({ code: code.value }); code.value = ''; } } }, code, h('button', { type: 'submit', class: 'btn' }, 'Check in'));
  const fnSel = d.functions.length > 1 ? h('div', { class: 'field' }, h('label', { for: 'ci-fn', text: 'Function' }), h('select', { id: 'ci-fn', onchange: e => { fn = state.fn = e.target.value; lastDoor({ slug: ws.slug, fn }); res.replaceChildren(); draw(); } }, d.functions.map(f => h('option', { value: f, text: f, selected: f === fn })))) : null;
  pane.replaceChildren(h('div', { class: 'stack' }, fnSel, totals,
    h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Check guests in' }), h('div', { class: 'row', style: 'margin-bottom:8px' }, scanBtn), scanBox, form, res,
      !scanBtn ? h('p', { class: 'my-small', text: 'On this phone, open the normal Camera app and point it at the guest’s pass. It opens here, ready to check in. You can also type the code under the QR, or search the name below.' }) : null),
    search, listEl,
    can('export') ? h('div', { class: 'row' }, h('button', { type: 'button', class: 'btn', onclick: () => catering(d, fn) }, 'Catering report'), h('button', { type: 'button', class: 'btn', onclick: () => tables(d) }, 'Table plan')) : null));
  draw();
  if (state.pass) {   // came from the phone's camera: one tap to confirm, so a guest is never checked in to the wrong function
    const c = state.pass, g = d.guests.find(x => x.code === c); state.pass = null; code.value = c;
    res.replaceChildren(h('div', { class: 'ci-res warn' }, h('p', { style: 'margin:0 0 8px', text: `${g ? g.name : `Pass ${c}`}${fn ? ` · ${fn}` : ''}` }), h('button', { type: 'button', class: 'btn btn-p', onclick: () => { code.value = ''; checkIn({ code: c }); } }, 'Check in now')));
    res.scrollIntoView({ block: 'center' });
  }
}
let stream = null;
async function startScan(box, onCode) {
  if (stream) { stopScan(box); return; }
  const video = h('video', { playsinline: true, muted: true, autoplay: true, 'aria-label': 'Camera' });
  box.replaceChildren(h('div', { class: 'scan' }, video), h('button', { type: 'button', class: 'btn btn-sm', style: 'margin:8px 0', onclick: () => stopScan(box) }, 'Stop camera'));
  try { stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' }, audio: false }); } catch { box.replaceChildren(h('p', { class: 'msg bad', text: 'Camera permission was not given. Type the code instead.' })); return; }
  video.srcObject = stream; await video.play().catch(() => {});
  const det = new BarcodeDetector({ formats: ['qr_code'] }); let last = '', lastAt = 0;
  const tick = async () => {
    if (!stream) return;
    try { for (const c of await det.detect(video)) { const m = /\/p\/([0-9A-Za-z]{8})$/.exec(c.rawValue || ''); if (m && (m[1] !== last || Date.now() - lastAt > 4000)) { last = m[1]; lastAt = Date.now(); onCode(m[1]); } } } catch {}
    setTimeout(tick, 350);
  };
  tick();
}
function stopScan(box) { stream?.getTracks().forEach(t => t.stop()); stream = null; box.replaceChildren(); }
function catering(d, fn) {
  const rows = [['Function', 'Confirmed people', ...Object.values(MEAL), 'Meal not chosen', 'Checked in so far']];
  for (const f of d.functions.length ? d.functions : ['']) {
    const g = d.guests.filter(x => !f || !x.functions?.length || x.functions.includes(f));
    const yes = g.filter(x => x.fnResponses?.[f] ? x.fnResponses[f].r === 'yes' : x.response === 'yes');
    const people = yes.reduce((a, x) => a + (x.fnResponses?.[f]?.n || x.count || 0), 0);
    const meals = Object.keys(MEAL).map(k => yes.reduce((a, x) => a + (x.meals?.[k] || 0), 0));
    rows.push([f || 'Celebration', people, ...meals, Math.max(0, people - meals.reduce((a, b) => a + b, 0)), g.reduce((a, x) => a + (x.checkins.find(c => c.fn === f)?.arrived || 0), 0)]);
  }
  dialog('Catering report', h('p', { class: 'my-muted', text: 'From replies through personal links. Replies from the general link appear in RSVP totals.' }),
    h('div', { class: 'tbl-wrap' }, h('table', { class: 'tbl' }, h('thead', {}, h('tr', {}, rows[0].map(x => h('th', { text: x })))), h('tbody', {}, rows.slice(1).map(r => h('tr', {}, r.map((x, i) => h('td', { class: i ? 'n' : '', text: i ? n(x) : x }))))))),
    h('div', { class: 'row', style: 'margin-top:12px' }, h('button', { type: 'button', class: 'btn', onclick: () => download(`catering-${state.ws.slug}.csv`, csv(rows)) }, 'Download CSV')));
}
function tables(d) {
  const by = {}; for (const g of d.guests) { const t = g.table || 'No table'; (by[t] ||= []).push(g); }
  dialog('Table plan', Object.keys(by).length ? h('div', { class: 'stack' }, Object.entries(by).sort().map(([t, gs]) => h('div', { class: 'card' }, h('h3', { class: 'my-h3', text: `${t === 'No table' ? t : tableName(t)} · ${gs.reduce((a, g) => a + (g.response === 'yes' ? g.count : 0), 0)} confirmed` }), h('p', { class: 'my-small', text: gs.map(g => g.name).join(', ') })))) : h('p', { text: 'No guests yet.' }),
    h('p', { class: 'my-small', text: 'Set tables when editing each guest.' }));
}

/* ── memories ── */
async function memories(pane, ws) {
  const [w, p] = await Promise.all([api(P('/wishes')), api(P('/photos'))]);
  const mod = can('moderate');
  const setSt = async (kind, item, st) => { await send(P(`/${kind}/${item.id}`), 'PATCH', { status: st }); item.status = st; draw(); };
  const wishEl = h('ul', { class: 'list' }), photoEl = h('div', { style: 'display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px' });
  function draw() {
    wishEl.replaceChildren(...(w.items.length ? w.items.map(x => h('li', { class: 'item' }, h('div', {}, h('div', { class: 'item-t' }, x.name, h('span', { class: `pill ${x.status === 'approved' ? 'ok' : x.status === 'hidden' ? 'bad' : 'warn'}`, style: 'margin-left:6px', text: x.status === 'pending' ? 'Waiting' : x.status === 'approved' ? 'Shown' : 'Hidden' })), h('p', { style: 'margin:4px 0 0', text: x.message }), h('div', { class: 'item-s', text: fmtTime(x.created_at) })),
      mod ? h('div', { class: 'row' }, x.status !== 'approved' ? h('button', { type: 'button', class: 'btn btn-sm', onclick: () => setSt('wishes', x, 'approved') }, 'Show') : null, x.status !== 'hidden' ? h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: () => setSt('wishes', x, 'hidden') }, 'Hide') : null) : null)) : [h('li', { class: 'empty', text: 'No wishes yet.' })]));
    photoEl.replaceChildren(...(p.items.length ? p.items.map(x => h('figure', { class: 'card', style: 'padding:6px;margin:0' }, h('img', { src: `/api/my${P(`/photos/${x.id}/t`)}`, alt: `Photo from ${x.uploader || 'a guest'}`, loading: 'lazy', style: 'width:100%;aspect-ratio:1;object-fit:cover;border-radius:8px', onerror: e => { e.target.src = `/api/my${P(`/photos/${x.id}`)}`; } }),
      h('figcaption', { class: 'my-small', text: `${x.uploader || 'Guest'} · ${x.status === 'pending' ? 'Waiting' : x.status === 'approved' ? 'Shown' : 'Hidden'}` }),
      mod ? h('div', { class: 'row' }, x.status !== 'approved' ? h('button', { type: 'button', class: 'btn btn-sm', onclick: () => setSt('photos', x, 'approved') }, 'Show') : null, x.status !== 'hidden' ? h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: () => setSt('photos', x, 'hidden') }, 'Hide') : null) : null)) : [h('p', { class: 'empty', text: 'No photos yet.' })]));
  }
  let set = null; if (can('settings')) { const s = await api(P('/settings')); set = { ...s.memories, inStudio: s.photosInStudio }; }
  pane.replaceChildren(h('div', { class: 'stack' },
    set ? memSettings(set) : null,
    h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Wishes' }), h('p', { class: 'my-muted', text: 'Guests’ wishes stay private until you choose “Show”.' }), wishEl),
    h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Guest photos' }), h('p', { class: 'my-muted', text: 'Only guests with a personal link can share photos, and only while you allow it.' }), photoEl)));
  draw();
}
function memSettings(m) {
  const c = (id, label, v, help) => { const el = h('input', { type: 'checkbox', id, checked: v }); return [el, h('label', { class: 'chk' }, el, h('span', {}, label, help ? h('span', { class: 'my-small', style: 'display:block', text: help }) : null))]; };
  const [wo, woL] = c('m-wo', 'Guests can send wishes', m.wishesOpen), [po, poL] = c('m-po', 'Guests can share photos', m.photosOpen, m.inStudio ? 'To add this, open your design in the Studio, press Update and choose Guest photos' : 'Personal links only'), [sh, shL] = c('m-sh', 'Show the memories section on the invitation', m.show, 'Shows approved wishes and photos to everyone with the link'), [ar, arL] = c('m-ar', 'Archive: close RSVP', m.archived, removeOn(state.ws) ? `The invitation stays online until ${fmtDate(removeOn(state.ws))}` : 'The invitation stays online for 6 months after the event');
  po.disabled = !!m.inStudio;
  const ty = h('textarea', { id: 'm-ty', maxlength: '1000', rows: '3', placeholder: 'Thank you for celebrating with us…' }, m.thankYou || '');
  const an = h('input', { id: 'm-an', maxlength: '600', value: m.announcement || '', placeholder: 'e.g. Photos from the wedding are now up!' });
  const vu = h('input', { id: 'm-vu', type: 'url', maxlength: '300', value: m.videoUrl || '', placeholder: 'YouTube or Google Drive link' });
  const msg = h('p', { class: 'msg', role: 'status' });
  return h('details', { class: 'card' }, h('summary', { class: 'my-h3', style: 'cursor:pointer;margin:0', text: 'Memories page settings' }),
    h('form', { class: 'stack', style: 'margin-top:10px', onsubmit: async e => { e.preventDefault();
      try { await send(P('/settings'), 'PUT', { memories: { wishesOpen: wo.checked, photosOpen: po.checked, show: sh.checked, archived: ar.checked, thankYou: ty.value, announcement: an.value, videoUrl: vu.value } }); msg.className = 'msg good'; msg.textContent = 'Saved.'; }
      catch (err) { msg.className = 'msg bad'; msg.textContent = err.message; } } },
      woL, poL, shL, h('div', { class: 'field' }, h('label', { for: 'm-ty', text: 'Thank-you message' }), ty), h('div', { class: 'field' }, h('label', { for: 'm-an', text: 'Announcement' }), an), h('div', { class: 'field' }, h('label', { for: 'm-vu', text: 'Celebration video link' }), vu), arL,
      h('div', { class: 'row' }, h('button', { type: 'submit', class: 'btn btn-p' }, 'Save')), msg));
}

/* ── editor & versions ── */
async function editor(pane, ws) {
  const d = await api(P('/versions'));
  pane.replaceChildren(h('div', { class: 'stack' },
    h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Edit your invitation' }),
      h('p', { class: 'my-muted', text: 'Changes save as a private draft while you work. Guests see them only after you press “Save changes” (publish). You can always restore an earlier version.' }),
      d.draftSavedAt ? h('p', { class: 'my-small', text: `Unpublished draft saved ${fmtTime(d.draftSavedAt)}` }) : null,
      h('div', { class: 'row' }, h('a', { class: 'btn btn-p', href: `/manage#inv=${ws.slug}` }, 'Open editor'), h('a', { class: 'btn', href: ws.guestUrl, target: '_blank', rel: 'noopener' }, 'View live invitation'))),
    h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Version history' }),
      h('ul', { class: 'list' }, d.versions.map(v => h('li', { class: 'item' }, h('div', {}, h('div', { class: 'item-t' }, `Version ${v.version}`, v.version === d.published ? h('span', { class: 'pill ok', style: 'margin-left:6px', text: 'Live' }) : null), h('div', { class: 'item-s', text: [fmtTime(v.at), v.names, v.date && fmtDate(v.date)].filter(Boolean).join(' · ') })),
        v.version !== d.published ? h('div', { class: 'row' }, h('button', { type: 'button', class: 'btn btn-sm', onclick: async () => {
          if (!confirm(`Copy version ${v.version} into your draft? Your live invitation does not change until you publish from the editor.`)) return;
          try { await send(P('/versions/restore'), 'POST', { version: v.version }); toast(`Version ${v.version} is now your draft. Open the editor to review and publish.`, 'good'); refresh(); } catch (e) { toast(e.message, 'bad'); }
        } }, 'Restore to draft')) : null))))));
}

/* ── settings ── */
async function settings(pane, ws) {
  const blocks = [];
  if (can('settings')) {
    const s = await api(P('/settings'));
    blocks.push(rsvpSettings(s), tableSettings(s));
  }
  if (can('collaborators')) blocks.push(await collaborators());
  if (can('payments')) blocks.push(h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Payment receipt' }), h('p', { class: 'my-muted', text: 'Re-print, tear off, download or print your receipt.' }), h('button', { type: 'button', class: 'btn', onclick: () => showReceipts() }, 'View receipt')));
  if (ws.role === 'owner') blocks.push(h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Private editing link' }),
    h('p', { class: 'my-muted', text: 'Forwarded your private editing link by mistake? Replace it here. The old link stops working at once; your guest link, guests and replies do not change.' }),
    h('button', { type: 'button', class: 'btn btn-d', onclick: async e => {
      if (!confirm('Replace your private editing link? Anyone using the old link (including on your other devices) will lose access to editing.')) return;
      e.target.disabled = true;
      try {
        const r = await fetch('/api/manage/rotate', { method: 'POST', credentials: 'same-origin', headers: { 'X-Nyotly-Invitation': ws.slug } });
        const j = await r.json().catch(() => ({}));
        if (!r.ok) throw new Error(j.error || 'Could not replace the link. Please try again.');
        dialog('Your new private link', h('p', { class: 'my-muted', text: 'The old link no longer works. Keep this one private — anyone with it can edit your invitation. You can always edit from here with your mobile number and Order ID too.' }),
          h('code', { class: 'ed-url', style: 'display:block;overflow-wrap:anywhere;padding:10px;border-radius:10px;background:#fff;border:1px solid var(--line)', text: j.manageUrl }),
          h('div', { class: 'row', style: 'margin-top:10px' }, h('button', { type: 'button', class: 'btn btn-p', onclick: () => copy(j.manageUrl, 'New private link copied.') }, 'Copy new link')));
        toast('Private link replaced. The old one no longer works.', 'good');
      } catch (err) { toast(err.message, 'bad'); } finally { e.target.disabled = false; }
    } }, 'Replace private link')));
  if (can('settings')) blocks.push(await activity());
  blocks.push(h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Privacy & sign-out' }), h('p', { class: 'my-muted', text: 'Guest phone numbers are visible only to you and helpers you allow. We never message your guests ourselves.' }),
    h('div', { class: 'row' }, h('button', { type: 'button', class: 'btn', onclick: logout }, 'Sign out'), state.list?.role === 'owner' ? h('button', { type: 'button', class: 'btn btn-q', onclick: async () => { if (!confirm('Sign out on every phone and computer?')) return; await send('/logout-all', 'POST').catch(() => {}); forgetPdfs(); state.signedIn = false; route(); } }, 'Sign out on all devices') : null)));
  if (state.list?.role === 'owner') blocks.push(addOrder());
  pane.replaceChildren(h('div', { class: 'stack' }, blocks));
}
function rsvpSettings(s) {
  const r = s.rsvp;
  const c = (id, label, v, help) => { const el = h('input', { type: 'checkbox', id, checked: v }); return [el, h('label', { class: 'chk' }, el, h('span', {}, label, help ? h('span', { class: 'my-small', style: 'display:block', text: help }) : null))]; };
  const [mb, mbL] = c('r-mb', 'Allow “Not sure yet” (maybe)', r.allowMaybe), [pf, pfL] = c('r-pf', 'Ask about each function separately', r.perFunction), [ml, mlL] = c('r-ml', 'Ask meal preference', r.askMeal), [ps, psL] = c('r-ps', 'Give attending guests a QR entry pass', r.showPass, 'Personal links only');
  const meals = Object.entries(MEAL).map(([k, l]) => { const el = h('input', { type: 'checkbox', value: k, checked: r.mealOptions.includes(k) }); return [el, h('label', { class: 'chk' }, el, h('span', { text: l }))]; });
  const qWrap = h('div', { class: 'stack' });
  const addQ = (q = { label: '', type: 'text', options: [], required: false }) => {
    const lab = h('input', { class: 'inp', maxlength: '120', value: q.label, placeholder: 'Question, e.g. Arrival date', 'aria-label': 'Question' });
    const typ = h('select', { class: 'inp', 'aria-label': 'Answer type' }, [['text', 'Short answer'], ['yesno', 'Yes / No'], ['choice', 'Choose one']].map(([v, l]) => h('option', { value: v, text: l, selected: q.type === v })));
    const opts = h('input', { class: 'inp', maxlength: '300', value: (q.options || []).join(', '), placeholder: 'Options, separated by commas', 'aria-label': 'Options', hidden: q.type !== 'choice' });
    const req = h('input', { type: 'checkbox', checked: q.required });
    typ.addEventListener('change', () => { opts.hidden = typ.value !== 'choice'; });
    const box = h('div', { class: 'card', style: 'padding:10px' }, lab, h('div', { class: 'row', style: 'margin-top:6px' }, typ, h('label', { class: 'chk' }, req, h('span', { text: 'Required' })), h('button', { type: 'button', class: 'btn btn-q btn-sm', onclick: () => box.remove() }, 'Remove')), opts);
    box._get = () => ({ id: q.id, label: lab.value, type: typ.value, options: opts.value.split(',').map(x => x.trim()).filter(Boolean), required: req.checked });
    qWrap.append(box);
  };
  r.questions.forEach(addQ);
  const msg = h('p', { class: 'msg', role: 'status' });
  return h('details', { class: 'card', open: true }, h('summary', { class: 'my-h3', style: 'cursor:pointer;margin:0', text: 'RSVP options' }),
    h('form', { class: 'stack', style: 'margin-top:10px', onsubmit: async e => { e.preventDefault();
      const questions = [...qWrap.children].map(b => b._get()).filter(q => q.label.trim());
      try { await send(P('/settings'), 'PUT', { rsvp: { allowMaybe: mb.checked, perFunction: pf.checked, askMeal: ml.checked, showPass: ps.checked, mealOptions: meals.filter(([el]) => el.checked).map(([el]) => el.value), questions } }); msg.className = 'msg good'; msg.textContent = 'Saved. Guests see the new options right away.'; }
      catch (err) { msg.className = 'msg bad'; msg.textContent = err.message; } } },
      mbL, pfL, mlL, h('div', { style: 'padding-left:30px' }, meals.map(x => x[1])), psL,
      h('p', { class: 'lbl', style: 'margin:6px 0 0', text: 'Your own questions (up to 8)' }), qWrap, h('div', { class: 'row' }, h('button', { type: 'button', class: 'btn btn-sm', onclick: () => qWrap.children.length < 8 && addQ() }, '+ Add question')),
      h('div', { class: 'row' }, h('button', { type: 'submit', class: 'btn btn-p' }, 'Save RSVP options')), msg));
}
function tableSettings(s) {
  const ta = h('textarea', { id: 'tb-list', rows: '3', placeholder: 'Table 1, Table 2, Family table…' }, (s.tables || []).join(', '));
  const msg = h('p', { class: 'msg', role: 'status' });
  return h('details', { class: 'card' }, h('summary', { class: 'my-h3', style: 'cursor:pointer;margin:0', text: 'Tables' }),
    h('form', { class: 'stack', style: 'margin-top:10px', onsubmit: async e => { e.preventDefault(); try { await send(P('/settings'), 'PUT', { tables: ta.value.split(/[,\n]/).map(x => x.trim()).filter(Boolean) }); msg.className = 'msg good'; msg.textContent = 'Saved.'; } catch (err) { msg.className = 'msg bad'; msg.textContent = err.message; } } },
      h('div', { class: 'field' }, h('label', { for: 'tb-list', text: 'Your table names' }), ta), h('div', { class: 'row' }, h('button', { type: 'submit', class: 'btn btn-p' }, 'Save')), msg));
}
async function collaborators() {
  const d = await api(P('/collaborators'));
  const name = h('input', { class: 'inp', id: 'co-name', maxlength: '60', placeholder: 'Their name' });
  const role = h('select', { class: 'inp', id: 'co-role', 'aria-label': 'What they can do' }, [['admin', 'Administrator — everything except payments and helpers'], ['guest_manager', 'Guest manager — guests, RSVPs and messages'], ['coordinator', 'Event coordinator — check-in on the day'], ['viewer', 'Viewer — can only look']].map(([v, l]) => h('option', { value: v, text: l })));
  const msg = h('p', { class: 'msg', role: 'status' });
  return h('div', { class: 'card' }, h('h2', { class: 'my-h3', text: 'Family & helpers' }),
    h('p', { class: 'my-muted', text: 'Give a helper their own link. They do not need your mobile number or Order ID, and you can remove them any time.' }),
    d.collaborators.length ? h('ul', { class: 'list', style: 'margin-bottom:12px' }, d.collaborators.map(c => h('li', { class: 'item' }, h('div', {}, h('div', { class: 'item-t', text: c.name }), h('div', { class: 'item-s', text: `${c.roleLabel} · ${c.status === 'active' ? 'Joined' : c.status === 'invited' ? 'Invited' : 'Removed'}` })),
      c.status !== 'revoked' ? h('div', { class: 'row' }, h('a', { class: 'btn btn-wa btn-sm', href: `https://wa.me/?text=${encodeURIComponent(`Please help me manage our invitation on NYOTLY: ${c.link}`)}`, target: '_blank', rel: 'noopener' }, 'WhatsApp'), h('button', { type: 'button', class: 'btn btn-sm', onclick: () => copy(c.link, 'Helper link copied.') }, 'Copy link'),
        h('button', { type: 'button', class: 'btn btn-d btn-sm', onclick: async () => { if (!confirm(`Remove ${c.name}? Their access stops at once.`)) return; await send(P(`/collaborators/${c.id}`), 'DELETE'); refresh(); } }, 'Remove')) : null))) : null,
    h('form', { class: 'stack', onsubmit: async e => { e.preventDefault(); try { const r = await send(P('/collaborators'), 'POST', { name: name.value, role: role.value }); await copy(r.link, 'Helper added — their link is copied. Send it to them privately.'); refresh(); } catch (err) { msg.className = 'msg bad'; msg.textContent = err.message; } } },
      h('div', { class: 'grid2' }, h('div', { class: 'field' }, h('label', { for: 'co-name', text: 'Name' }), name), h('div', { class: 'field' }, h('label', { for: 'co-role', text: 'What they can do' }), role)),
      h('div', { class: 'row' }, h('button', { type: 'submit', class: 'btn btn-p' }, 'Add helper')), msg));
}
async function activity() {
  const d = await api(P('/audit'));
  const L = { settings_changed: 'Changed settings', guest_removed: 'Removed a guest', guest_link_relink: 'Made a new guest link', guest_link_revoke: 'Switched off a guest link', guest_link_restore: 'Switched a guest link on', collaborator_added: 'Added a helper', collaborator_removed: 'Removed a helper', collaborator_joined: 'Helper joined', version_restored_to_draft: 'Restored a version to draft', guests_added: 'Added guests', wishes_approved: 'Showed a wish', wishes_hidden: 'Hid a wish', photos_approved: 'Showed a photo', photos_hidden: 'Hid a photo', checkin: 'Checked a guest in', checkin_undone: 'Undid a check-in' };
  return h('details', { class: 'card' }, h('summary', { class: 'my-h3', style: 'cursor:pointer;margin:0', text: 'Activity' }),
    d.items.length ? h('ul', { class: 'list', style: 'margin-top:10px' }, d.items.slice(0, 60).map(x => h('li', { class: 'item' }, h('div', {}, h('div', { class: 'item-t', text: L[x.action] || x.action.replace(/_/g, ' ') }), h('div', { class: 'item-s', text: `${x.actor} · ${fmtTime(x.created_at)}${x.detail?.name ? ` · ${x.detail.name}` : ''}` }))))) : h('p', { class: 'my-muted', text: 'Nothing yet.' }));
}

boot();
