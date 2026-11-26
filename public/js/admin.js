// NYOTLY catalogue admin. Sign-in by secure email link (Supabase Auth, no passwords).
// Every write goes straight to the database with the admin's own session; Row Level
// Security allows it only for users listed in admin_users.
import { SUPABASE_URL as U, SUPABASE_PUBLISHABLE_KEY as PK } from './supabase-public.js';

const $ = (tag, attrs = {}, ...kids) => {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === 'class') el.className = v; else if (k === 'text') el.textContent = v;
    else if (k.startsWith('on')) el.addEventListener(k.slice(2), v); else if (k === 'value') el.value = v; else if (k === 'checked') el.checked = !!v; else el.setAttribute(k, v === true ? '' : v);
  }
  for (const c of kids.flat()) if (c != null && c !== false && c !== '') el.append(c.nodeType ? c : document.createTextNode(String(c)));
  return el;
};
const main = document.getElementById('adm'), who = document.getElementById('who');
const KEY = 'nyotly-admin-session';
let session = null;
const slugify = s => s.normalize('NFKD').replace(/[̀-ͯ’']/g, '').replace(/&/g, 'and').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60);

let toastT; function toast(msg, bad) { let t = document.querySelector('.ed-toast'); if (!t) { t = $('div', { class: 'ed-toast', role: 'status', 'aria-live': 'polite' }); document.body.append(t); } t.className = `ed-toast show ${bad ? 'bad' : 'good'}`; t.textContent = msg; clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('show'), 3000); }

/* ───────── auth ───────── */
function save(s) { session = s; try { sessionStorage.setItem(KEY, JSON.stringify(s)); } catch {} }
function load() { try { return JSON.parse(sessionStorage.getItem(KEY) || 'null'); } catch { return null; } }
async function refresh() {
  const r = await fetch(`${U}/auth/v1/token?grant_type=refresh_token`, { method: 'POST', headers: { apikey: PK, 'Content-Type': 'application/json' }, body: JSON.stringify({ refresh_token: session.refresh_token }) });
  if (!r.ok) throw new Error('expired');
  const j = await r.json(); save({ access_token: j.access_token, refresh_token: j.refresh_token, expires_at: Date.now() / 1000 + j.expires_in, email: session.email });
}
async function api(path, init = {}) {
  if (session && session.expires_at - 60 < Date.now() / 1000) await refresh().catch(() => signOut('Your session expired. Please sign in again.'));
  const r = await fetch(`${U}${path}`, { ...init, headers: { apikey: PK, Authorization: `Bearer ${session?.access_token || PK}`, ...(init.body && !(init.body instanceof Blob) ? { 'Content-Type': 'application/json' } : {}), ...(init.headers || {}) } });
  if (!r.ok) { const j = await r.json().catch(() => ({})); throw new Error(j.message || j.error_description || j.msg || `Request failed (${r.status})`); }
  return r.status === 204 ? null : r.json().catch(() => null);
}
const rest = (p, init) => api(`/rest/v1/${p}`, init);
const write = (p, method, body) => rest(p, { method, body: JSON.stringify(body), headers: { Prefer: 'return=representation' } });
function signOut(msg) { save(null); try { sessionStorage.removeItem(KEY); } catch {} loginView(msg); }

function loginView(msg) {
  who.replaceChildren();
  const email = $('input', { type: 'email', id: 'email', required: true, autocomplete: 'email', placeholder: 'you@example.com' });
  const status = $('p', { class: 'ed-muted', role: 'status' }, msg || '');
  const form = $('form', { class: 'ed-card adm-login', onsubmit: async e => {
    e.preventDefault(); status.textContent = 'Sending…';
    try {
      await api(`/auth/v1/otp?redirect_to=${encodeURIComponent(location.origin + '/admin')}`, { method: 'POST', body: JSON.stringify({ email: email.value.trim(), create_user: false }) });
      status.textContent = 'If this email belongs to a NYOTLY admin, a sign-in link is on its way. Open it on this device.';
    } catch (err) { status.textContent = /rate|seconds/i.test(err.message) ? 'Too many sign-in emails. Please wait a few minutes and try again.' : 'Could not send the link. Please try again.'; }
  } }, $('h2', { class: 'ed-h2', text: 'Admin sign-in' }), $('p', { class: 'ed-muted', text: 'Enter your admin email. We’ll send a one-time sign-in link — no password needed.' }),
    $('div', { class: 'ed-field' }, $('label', { for: 'email', text: 'Email' }), email), $('button', { class: 'ed-btn', type: 'submit' }, 'Email me a sign-in link'), status);
  main.replaceChildren(form);
}

/* ───────── data ───────── */
let D;
async function loadAll() {
  const [products, tpls, cats, occs, links, aliases, trads, otrad, fns, invs] = await Promise.all([
    rest('products?select=*&order=sort'), rest('templates?select=id,name,status,product_id,sort,occasion&order=sort'),
    rest('occasion_categories?select=*&order=sort'), rest('occasions?select=*&order=sort'), rest('occasion_category_links?select=*'),
    rest('occasion_aliases?select=*'), rest('traditions?select=*&order=sort'), rest('occasion_traditions?select=*'), rest('occasion_functions?select=*&order=sort'), rest('invitations?select=id,slug,template_id,is_demo,payment_status,paid_at,created_at,updated_at&order=created_at.desc&limit=200').catch(() => [])]);
  D = { products, tpls, cats, occs, links, aliases, trads, otrad, fns, invs, cat: id => cats.find(c => c.id === id), occ: id => occs.find(o => o.id === id), trad: id => trads.find(t => t.id === id) };
}

/* ───────── views ───────── */
let tab = 'invitations';
async function shell() {
  who.replaceChildren($('span', { class: 'ed-status saved', text: session.email || 'Admin' }), $('button', { class: 'ed-btn ed-btn-quiet', onclick: () => signOut('Signed out.') }, 'Sign out'));
  try { await loadAll(); } catch (e) { main.replaceChildren($('p', { class: 'ed-muted', text: 'Could not load the catalogue: ' + e.message })); return; }
  const tabs = [['invitations', `Invitations (${(D.invs || []).filter(x => x.payment_status === 'unpaid').length} drafts)`], ['products', 'Products'], ['templates', 'Templates'], ['library', 'Design library'], ['categories', 'Categories'], ['occasions', 'Occasions'], ['traditions', 'Traditions'], ['functions', 'Wedding functions'], ['review', `Needs review (${D.otrad.filter(x => x.status === 'needs_review').length})`]];
  const panel = $('section', { class: 'ed-panel' });
  main.replaceChildren($('nav', { class: 'ed-tabs', role: 'tablist' }, tabs.map(([k, l]) => $('button', { type: 'button', role: 'tab', 'aria-selected': String(k === tab), onclick: () => { tab = k; shell(); } }, l))),
    $('p', { class: 'ed-help', text: 'Changes save immediately. The public website updates within about 5 minutes.' }), panel);
  ({ invitations: viewInvites, products: viewProducts, templates: viewTemplates, library: viewLibrary, categories: viewCats, occasions: viewOccs, traditions: viewTrads, functions: viewFns, review: viewReview })[tab](panel);
}
async function act(fn, ok) { try { await fn(); toast(ok); await shell(); } catch (e) { toast(e.message, true); } }
const toggle = (label, on, change) => $('label', { class: 'ed-switch' }, $('input', { type: 'checkbox', checked: on, role: 'switch', onchange: e => change(e.target.checked) }), $('span', { class: 'ed-switch-ui', 'aria-hidden': 'true' }), $('span', { text: label }));

function viewProducts(p) {
  p.append($('h2', { class: 'ed-h2', text: 'Products' }), $('p', { class: 'ed-muted', text: 'Switching a product off hides it everywhere on the website (pages, homepage sections, search, sitemap) and makes its designs non-purchasable. Nothing is deleted — switch it back on at any time.' }));
  for (const x of D.products) p.append($('article', { class: `ed-item adm-row adm-line${x.status === 'active' ? '' : ' adm-off'}` },
    $('div', { class: 'adm-grow' }, $('b', { text: x.name }), $('small', { class: 'ed-muted', text: `${x.id} · ${x.description || ''}` })),
    toggle(x.status === 'active' ? 'Active' : 'Inactive', x.status === 'active', v => {
      if (!v && D.products.filter(y => y.status === 'active').length === 1) { toast('At least one product must stay active.', true); shell(); return; }
      if (v && !confirm(`Make “${x.name}” live? Its pages and homepage section will become public. Only do this when the product is ready.`)) { shell(); return; }
      act(() => write(`products?id=eq.${x.id}`, 'PATCH', { status: v ? 'active' : 'inactive' }), v ? 'Product activated' : 'Product deactivated');
    })));
}

/* Design library — artwork kept for reuse across designs (read-only here; masters live in the repository's design-library/) */
const LIBRARIES = [['mithila-wedding', 'Mithila Wedding — Madhubani Heritage'], ['ivory-floral-wedding', 'Luxury Ivory Floral Wedding']];
async function viewLibrary(p) {
  p.append($('h2', { class: 'ed-h2', text: 'Design library' }), $('p', { class: 'ed-muted', text: 'Reusable artwork for invitation designs. Designs keep their own versioned copy, so replacing artwork here never changes a published invitation. Status and replacements are managed with the development team (new versions are added as -v2).' }));
  for (const [key, title] of LIBRARIES) {
    let cat; try { cat = await (await fetch(`/library/${key}/catalogue.json`, { cache: 'no-store' })).json(); } catch { p.append($('p', { class: 'ed-muted', text: `${title}: could not load the catalogue.` })); continue; }
    const groups = [...new Set(cat.assets.map(a => a.category))];
    let q = '', grp = 'all', st = 'all';
    const grid = $('div', { class: 'lib-grid' }), count = $('p', { class: 'ed-muted' });
    const draw = () => {
      const list = cat.assets.filter(a => (grp === 'all' || a.category === grp) && (st === 'all' || a.approval_status === st || (st === 'regen' && a.needs_regeneration)) && (!q || `${a.name} ${a.usage}`.toLowerCase().includes(q)));
      count.textContent = `${list.length} of ${cat.assets.length} assets`;
      grid.replaceChildren(...list.map(a => $('figure', { class: `lib-item${a.transparent ? ' is-alpha' : ''}` },
        $('a', { href: a.delivery[0], target: '_blank', rel: 'noopener', title: 'Open full size' }, $('img', { src: a.delivery[a.delivery.length - 1], alt: a.name, loading: 'lazy' })),
        $('figcaption', {}, $('b', { text: a.name.replace(/^mithila-/, '') }), $('small', { text: `${a.width}×${a.height} · ${a.transparent ? 'transparent' : 'opaque'} · v${a.version}` }),
          $('small', { text: a.usage }), $('span', { class: `lib-st lib-${a.approval_status}`, text: a.approval_status + (a.needs_regeneration ? ' · regenerate' : '') })))));
    };
    const sel = (opts, on) => $('select', { onchange: e => { on(e.target.value); draw(); } }, opts.map(([v, l]) => $('option', { value: v, text: l })));
    p.append($('section', { class: 'ed-item' }, $('h3', { text: title }),
      $('div', { class: 'lib-bar' }, $('input', { type: 'search', placeholder: 'Search artwork…', oninput: e => { q = e.target.value.trim().toLowerCase(); draw(); } }),
        sel([['all', 'All categories'], ...groups.map(g => [g, g])], v => { grp = v; }), sel([['all', 'Any status'], ['approved', 'Approved'], ['draft', 'Draft'], ['archived', 'Archived'], ['regen', 'Needs regeneration']], v => { st = v; })),
      count, grid));
    draw();
  }
}

function viewTemplates(p) {
  p.append($('h2', { class: 'ed-h2', text: 'Templates' }), $('p', { class: 'ed-muted', text: 'Published templates of an active product appear on the website in this order. Draft = being built; Inactive = hidden (existing customer invitations keep working).' }));
  const list = [...D.tpls].sort((a, b) => a.sort - b.sort);
  list.forEach((t, i) => {
    const swap = j => list[j] && act(async () => { await write(`templates?id=eq.${t.id}`, 'PATCH', { sort: list[j].sort === t.sort ? t.sort + (j > i ? 1 : -1) : list[j].sort }); await write(`templates?id=eq.${list[j].id}`, 'PATCH', { sort: t.sort }); }, 'Order updated');
    const st = $('select', { onchange: e => act(() => write(`templates?id=eq.${t.id}`, 'PATCH', { status: e.target.value }), 'Template status updated') },
      [['draft', 'Draft'], ['published', 'Published'], ['inactive', 'Inactive']].map(([v, l]) => $('option', { value: v, text: l, selected: t.status === v })));
    const pr = $('select', { onchange: e => act(() => write(`templates?id=eq.${t.id}`, 'PATCH', { product_id: e.target.value }), 'Product updated') },
      D.products.map(x => $('option', { value: x.id, text: x.name + (x.status === 'active' ? '' : ' (inactive)'), selected: t.product_id === x.id })));
    p.append($('article', { class: 'ed-item adm-row adm-line' }, $('div', { class: 'adm-grow' }, $('b', { text: t.name }), $('small', { class: 'ed-muted', text: `${t.id} · ${t.occasion}` })),
      st, pr, $('button', { class: 'ed-icon', 'aria-label': 'Move up', onclick: () => swap(i - 1) }, '↑'), $('button', { class: 'ed-icon', 'aria-label': 'Move down', onclick: () => swap(i + 1) }, '↓')));
  });
  p.append($('p', { class: 'ed-help', text: 'New templates are added by the development team (code + design files); they then appear here as Draft until you publish them.' }));
}

function viewCats(p) {
  const tops = D.cats.filter(c => !c.parent_id);
  const ordered = tops.flatMap(c => [c, ...D.cats.filter(k => k.parent_id === c.id)]);
  const move = async (c, d) => { const sib = D.cats.filter(x => x.parent_id === c.parent_id).sort((a, b) => a.sort - b.sort); const i = sib.indexOf(c), j = i + d; if (j < 0 || j >= sib.length) return;
    await act(async () => { await write(`occasion_categories?id=eq.${c.id}`, 'PATCH', { sort: sib[j].sort }); await write(`occasion_categories?id=eq.${sib[j].id}`, 'PATCH', { sort: c.sort }); }, 'Order updated'); };
  p.append($('h2', { class: 'ed-h2', text: 'Categories' }));
  for (const c of ordered) {
    const name = $('input', { value: c.name, maxlength: '80', 'aria-label': 'Name' }), desc = $('textarea', { rows: '2', maxlength: '400', 'aria-label': 'Description' }); desc.value = c.description || '';
    const file = $('input', { type: 'file', accept: 'image/png,image/jpeg,image/webp,image/svg+xml', class: 'sr-only', id: `f-${c.id}` });
    file.onchange = () => act(async () => {
      const f = file.files[0]; if (!f) return; if (f.size > 2 * 1024 * 1024) throw new Error('Image must be under 2 MB.');
      const path = `${c.slug}-${Date.now()}.${(f.name.split('.').pop() || 'png').toLowerCase().replace(/[^a-z]/g, '')}`;
      await api(`/storage/v1/object/catalogue-art/${path}`, { method: 'POST', body: f, headers: { 'Content-Type': f.type } });
      await write(`occasion_categories?id=eq.${c.id}`, 'PATCH', { image_url: `${U}/storage/v1/object/public/catalogue-art/${path}` });
    }, 'Artwork uploaded');
    p.append($('article', { class: `ed-item adm-row${c.parent_id ? ' adm-sub' : ''}${c.is_active ? '' : ' adm-off'}` },
      $('div', { class: 'adm-line' },
        c.image_url ? $('img', { class: 'adm-thumb', src: c.image_url, alt: '' }) : $('span', { class: 'adm-thumb' }),
        $('div', { class: 'adm-grow' }, $('div', { class: 'ed-field' }, name), $('div', { class: 'ed-field' }, desc), $('small', { class: 'ed-muted', text: `/occasions/${c.slug}${c.parent_id ? ' · inside ' + D.cat(c.parent_id)?.name : ''}` }))),
      $('div', { class: 'adm-actions' },
        $('button', { class: 'ed-icon', 'aria-label': 'Move up', onclick: () => move(c, -1) }, '↑'), $('button', { class: 'ed-icon', 'aria-label': 'Move down', onclick: () => move(c, 1) }, '↓'),
        toggle('Active', c.is_active, v => act(() => write(`occasion_categories?id=eq.${c.id}`, 'PATCH', { is_active: v }), v ? 'Category shown' : 'Category hidden')),
        c.parent_id ? '' : toggle('Featured', c.is_featured, v => act(() => write(`occasion_categories?id=eq.${c.id}`, 'PATCH', { is_featured: v }), v ? 'Featured on homepage' : 'Removed from homepage')),
        $('label', { class: 'ed-btn ed-btn-quiet', for: `f-${c.id}` }, 'Upload artwork'), file,
        $('button', { class: 'ed-btn', onclick: () => act(() => write(`occasion_categories?id=eq.${c.id}`, 'PATCH', { name: name.value.trim(), description: desc.value.trim() || null }), 'Category saved') }, 'Save'))));
  }
  const nn = $('input', { placeholder: 'New category name', maxlength: '80' }), parent = $('select', {}, $('option', { value: '', text: 'Top-level category' }), tops.map(c => $('option', { value: c.id, text: `Inside: ${c.name}` })));
  p.append($('div', { class: 'ed-card' }, $('h3', { text: 'Add a category' }), $('div', { class: 'ed-field' }, nn), $('div', { class: 'ed-field' }, parent),
    $('button', { class: 'ed-btn', onclick: () => act(() => { if (!nn.value.trim()) throw new Error('Enter a name.'); return write('occasion_categories', 'POST', { name: nn.value.trim(), slug: slugify(nn.value), parent_id: parent.value || null, sort: 1 + Math.max(0, ...D.cats.map(c => c.sort)), is_active: false }); }, 'Category added (hidden until you activate it)') }, 'Add category')));
}

let occFilter = '', occQ = '';
function viewOccs(p) {
  const fsel = $('select', { onchange: e => { occFilter = e.target.value; shell(); } }, $('option', { value: '', text: 'All categories' }), D.cats.map(c => $('option', { value: c.id, text: (c.parent_id ? '— ' : '') + c.name, selected: c.id === occFilter })));
  const qi = $('input', { type: 'search', placeholder: 'Search occasions', value: occQ, oninput: e => { occQ = e.target.value; clearTimeout(window._t); window._t = setTimeout(shell, 250); } });
  let list = D.occs; if (occFilter) list = list.filter(o => D.links.some(l => l.occasion_id === o.id && l.category_id === occFilter)); if (occQ) list = list.filter(o => o.name.toLowerCase().includes(occQ.toLowerCase()));
  p.append($('h2', { class: 'ed-h2', text: `Occasions (${list.length})` }), $('div', { class: 'adm-filters' }, fsel, qi));
  for (const o of list.slice(0, 120)) {
    const cats = D.links.filter(l => l.occasion_id === o.id).map(l => D.cat(l.category_id)?.name).filter(Boolean);
    const als = D.aliases.filter(a => a.occasion_id === o.id).map(a => a.alias);
    p.append($('details', { class: `ed-item adm-occ${o.is_active ? '' : ' adm-off'}` },
      $('summary', {}, $('b', { text: o.name }), $('small', { class: 'ed-muted', text: ` · ${cats.join(', ')}${o.kind !== 'occasion' ? ' · ' + o.kind : ''}` })),
      occEditor(o, als)));
  }
  if (list.length > 120) p.append($('p', { class: 'ed-muted', text: 'Showing the first 120 — filter or search to narrow down.' }));
  const nn = $('input', { placeholder: 'New occasion name', maxlength: '100' }), cs = $('select', {}, D.cats.map(c => $('option', { value: c.id, text: (c.parent_id ? '— ' : '') + c.name })));
  p.append($('div', { class: 'ed-card' }, $('h3', { text: 'Add an occasion' }), $('div', { class: 'ed-field' }, nn), $('div', { class: 'ed-field' }, cs),
    $('button', { class: 'ed-btn', onclick: () => act(async () => { if (!nn.value.trim()) throw new Error('Enter a name.'); const [o] = await write('occasions', 'POST', { name: nn.value.trim(), slug: slugify(nn.value), primary_category_id: cs.value, sort: 1 + Math.max(0, ...D.occs.map(x => x.sort)) }); await write('occasion_category_links', 'POST', { occasion_id: o.id, category_id: cs.value, sort: 999 }); }, 'Occasion added') }, 'Add occasion')));
}
function occEditor(o, als) {
  const name = $('input', { value: o.name, maxlength: '100' }), desc = $('textarea', { rows: '2', maxlength: '500' }); desc.value = o.description || '';
  const aliases = $('input', { value: als.join(', '), placeholder: 'e.g. Mehndi, Mehandi' });
  const catBoxes = D.cats.map(c => $('label', { class: 'adm-check' }, $('input', { type: 'checkbox', value: c.id, checked: D.links.some(l => l.occasion_id === o.id && l.category_id === c.id) }), (c.parent_id ? '— ' : '') + c.name));
  const tradRows = D.trads.map(t => { const l = D.otrad.find(x => x.occasion_id === o.id && x.tradition_id === t.id);
    return $('label', { class: 'adm-check' }, $('select', { 'data-t': t.id }, $('option', { value: '', text: '—', selected: !l }), $('option', { value: 'confirmed', text: 'Yes', selected: l?.status === 'confirmed' }), $('option', { value: 'needs_review', text: 'Review', selected: l?.status === 'needs_review' })), t.name); });
  const saveAll = () => act(async () => {
    await write(`occasions?id=eq.${o.id}`, 'PATCH', { name: name.value.trim(), description: desc.value.trim() || null });
    const want = catBoxes.filter(b => b.firstChild.checked).map(b => b.firstChild.value); if (!want.length) throw new Error('Choose at least one category.');
    const have = D.links.filter(l => l.occasion_id === o.id).map(l => l.category_id);
    for (const c of want.filter(c => !have.includes(c))) await write('occasion_category_links', 'POST', { occasion_id: o.id, category_id: c, sort: 999 });
    for (const c of have.filter(c => !want.includes(c))) await rest(`occasion_category_links?occasion_id=eq.${o.id}&category_id=eq.${c}`, { method: 'DELETE' });
    const newA = [...new Set(aliases.value.split(',').map(s => s.trim()).filter(Boolean))];
    await rest(`occasion_aliases?occasion_id=eq.${o.id}`, { method: 'DELETE' }); if (newA.length) await write('occasion_aliases', 'POST', newA.map(alias => ({ occasion_id: o.id, alias })));
    for (const s of tradRows.map(r => r.firstChild)) { const t = s.dataset.t, cur = D.otrad.find(x => x.occasion_id === o.id && x.tradition_id === t);
      if (!s.value && cur) await rest(`occasion_traditions?occasion_id=eq.${o.id}&tradition_id=eq.${t}`, { method: 'DELETE' });
      else if (s.value && !cur) await write('occasion_traditions', 'POST', { occasion_id: o.id, tradition_id: t, status: s.value });
      else if (s.value && cur && cur.status !== s.value) await write(`occasion_traditions?occasion_id=eq.${o.id}&tradition_id=eq.${t}`, 'PATCH', { status: s.value }); }
  }, 'Occasion saved');
  return $('div', { class: 'adm-edit' },
    $('div', { class: 'ed-field' }, $('label', { text: 'Name' }), name), $('div', { class: 'ed-field' }, $('label', { text: 'Description (shown on its page)' }), desc),
    $('div', { class: 'ed-field' }, $('label', { text: 'Regional names & alternative spellings (comma-separated, used by search)' }), aliases),
    $('div', { class: 'ed-field' }, $('span', { class: 'ed-label', text: 'Categories' }), $('div', { class: 'adm-checks' }, catBoxes)),
    $('details', {}, $('summary', { text: 'Traditions (wedding finder)' }), $('div', { class: 'adm-checks' }, tradRows)),
    $('div', { class: 'ed-row' }, $('button', { class: 'ed-btn', onclick: saveAll }, 'Save occasion'),
      toggle('Active', o.is_active, v => act(() => write(`occasions?id=eq.${o.id}`, 'PATCH', { is_active: v }), v ? 'Occasion shown' : 'Occasion hidden')),
      $('button', { class: 'ed-btn ed-danger-btn', onclick: () => confirm(`Permanently remove “${o.name}”? Hiding it (Active off) is usually better.`) && act(() => rest(`occasions?id=eq.${o.id}`, { method: 'DELETE' }), 'Occasion removed') }, 'Remove')));
}

function viewTrads(p) {
  p.append($('h2', { class: 'ed-h2', text: 'Traditions' }));
  for (const t of D.trads) {
    const name = $('input', { value: t.name, maxlength: '80' }), langs = $('input', { value: (t.languages || []).join(', '), placeholder: 'Languages, comma-separated' });
    const grp = $('select', {}, ['regional', 'religious', 'other'].map(g => $('option', { value: g, text: g, selected: g === t.group_name })));
    const par = $('select', {}, $('option', { value: '', text: 'No parent' }), D.trads.filter(x => x.id !== t.id && !x.parent_id).map(x => $('option', { value: x.id, text: `Inside: ${x.name}`, selected: x.id === t.parent_id })));
    p.append($('article', { class: `ed-item adm-row${t.is_active ? '' : ' adm-off'}` }, $('div', { class: 'adm-grid4' }, name, grp, par, langs),
      $('div', { class: 'adm-actions' }, toggle('Active', t.is_active, v => act(() => write(`traditions?id=eq.${t.id}`, 'PATCH', { is_active: v }), 'Saved')),
        $('button', { class: 'ed-btn', onclick: () => act(() => write(`traditions?id=eq.${t.id}`, 'PATCH', { name: name.value.trim(), group_name: grp.value, parent_id: par.value || null, languages: langs.value.split(',').map(s => s.trim()).filter(Boolean) }), 'Tradition saved') }, 'Save'))));
  }
  const nn = $('input', { placeholder: 'New tradition, e.g. Konkani', maxlength: '80' });
  p.append($('div', { class: 'ed-card' }, $('h3', { text: 'Add a tradition' }), nn, $('button', { class: 'ed-btn', onclick: () => act(() => { if (!nn.value.trim()) throw new Error('Enter a name.'); return write('traditions', 'POST', { name: nn.value.trim(), slug: slugify(nn.value), sort: 1 + Math.max(0, ...D.trads.map(t => t.sort)) }); }, 'Tradition added') }, 'Add tradition')));
}

function viewFns(p) {
  const umbrella = D.occs.find(o => o.slug === 'wedding-celebration');
  if (!umbrella) { p.append($('p', { text: 'The “Wedding Celebration” occasion is missing.' })); return; }
  const list = D.fns.filter(f => f.parent_occasion_id === umbrella.id).sort((a, b) => a.sort - b.sort);
  p.append($('h2', { class: 'ed-h2', text: 'Wedding functions' }), $('p', { class: 'ed-muted', text: 'The order customers see in the Wedding Finder. Link functions to traditions in the Occasions tab.' }));
  list.forEach((f, i) => { const o = D.occ(f.function_occasion_id); if (!o) return;
    const swap = j => list[j] && act(async () => { await write(`occasion_functions?parent_occasion_id=eq.${umbrella.id}&function_occasion_id=eq.${o.id}`, 'PATCH', { sort: list[j].sort }); await write(`occasion_functions?parent_occasion_id=eq.${umbrella.id}&function_occasion_id=eq.${list[j].function_occasion_id}`, 'PATCH', { sort: f.sort }); }, 'Order updated');
    p.append($('div', { class: 'ed-item adm-row adm-line' }, $('b', { class: 'adm-grow', text: o.name }), $('button', { class: 'ed-icon', onclick: () => swap(i - 1), 'aria-label': 'Move up' }, '↑'), $('button', { class: 'ed-icon', onclick: () => swap(i + 1), 'aria-label': 'Move down' }, '↓'),
      $('button', { class: 'ed-icon ed-danger', 'aria-label': `Remove ${o.name}`, onclick: () => confirm(`Remove “${o.name}” from wedding functions?`) && act(() => rest(`occasion_functions?parent_occasion_id=eq.${umbrella.id}&function_occasion_id=eq.${o.id}`, { method: 'DELETE' }), 'Function removed') }, '✕'))); });
  const pick = $('select', {}, D.occs.filter(o => o.id !== umbrella.id && !list.some(f => f.function_occasion_id === o.id)).map(o => $('option', { value: o.id, text: o.name })));
  p.append($('div', { class: 'ed-card' }, $('h3', { text: 'Add a wedding function' }), pick, $('button', { class: 'ed-btn', onclick: () => act(async () => { await write('occasion_functions', 'POST', { parent_occasion_id: umbrella.id, function_occasion_id: pick.value, sort: 1 + Math.max(0, ...list.map(f => f.sort)) }); if (!D.links.some(l => l.occasion_id === pick.value && D.cat(l.category_id)?.slug === 'wedding')) await write('occasion_category_links', 'POST', { occasion_id: pick.value, category_id: D.cats.find(c => c.slug === 'wedding').id, sort: 999 }); }, 'Function added') }, 'Add function')));
}

function viewReview(p) {
  const list = D.otrad.filter(x => x.status === 'needs_review');
  p.append($('h2', { class: 'ed-h2', text: 'Tradition links needing review' }), $('p', { class: 'ed-muted', text: 'These are hidden from customers until confirmed.' }));
  if (!list.length) p.append($('p', { class: 'ed-muted', text: 'Nothing to review.' }));
  for (const l of list) { const o = D.occ(l.occasion_id), t = D.trad(l.tradition_id); if (!o || !t) continue;
    p.append($('div', { class: 'ed-item adm-row adm-line' }, $('span', { class: 'adm-grow' }, $('b', { text: o.name }), ' → ', t.name),
      $('button', { class: 'ed-btn', onclick: () => act(() => write(`occasion_traditions?occasion_id=eq.${o.id}&tradition_id=eq.${t.id}`, 'PATCH', { status: 'confirmed' }), 'Confirmed — now visible') }, 'Confirm'),
      $('button', { class: 'ed-btn ed-btn-quiet', onclick: () => act(() => rest(`occasion_traditions?occasion_id=eq.${o.id}&tradition_id=eq.${t.id}`, { method: 'DELETE' }), 'Link removed') }, 'Remove'))); }
}

/* ───────── boot ───────── */
(async () => {
  const h = new URLSearchParams(location.hash.slice(1));
  if (h.get('access_token')) {
    save({ access_token: h.get('access_token'), refresh_token: h.get('refresh_token'), expires_at: Number(h.get('expires_at')) || Date.now() / 1000 + Number(h.get('expires_in') || 3600) });
    history.replaceState(null, '', '/admin');                                      // remove tokens from the address bar
  } else if (h.get('error_description')) { history.replaceState(null, '', '/admin'); return loginView(h.get('error_description').replace(/\+/g, ' ')); }
  else session = load();
  if (!session) return loginView();
  try {
    const user = await api('/auth/v1/user'); session.email = user.email; save(session);
    const me = await rest(`admin_users?select=role&user_id=eq.${user.id}`);
    if (!me?.length) return signOut('This account is not a NYOTLY admin.');
    await shell();
  } catch { signOut('Please sign in again.'); }
})();

function viewInvites(p) {
  p.append($('h2', { class: 'ed-h2', text: 'Invitations' }),
    $('p', { class: 'ed-muted', text: 'Customers create invitations themselves from a design page. Drafts are private until published. Until online payment is live: after a customer has paid you, find their invitation link here and press “Mark as paid” — their guest link goes live immediately.' }));
  const q = $('input', { type: 'search', placeholder: 'Search by link, e.g. janaki-weds-amit', class: 'adm-search', oninput: () => draw() });
  const filter = $('select', { onchange: () => draw() }, [['all', 'All'], ['unpaid', 'Drafts (unpaid)'], ['paid', 'Paid'], ['complimentary', 'Complimentary / demo']].map(([v, l]) => $('option', { value: v, text: l })));
  const list = $('div');
  p.append($('div', { class: 'adm-row' }, q, filter), list);
  const tplName = id => D.tpls.find(t => t.id === id)?.name || id;
  const draw = () => {
    const term = q.value.trim().toLowerCase();
    const rows = (D.invs || []).filter(x => (filter.value === 'all' || x.payment_status === filter.value) && (!term || x.slug.includes(term)));
    list.replaceChildren(...(rows.length ? rows.map(x => $('article', { class: `ed-item adm-row adm-line${x.payment_status === 'unpaid' ? ' adm-off' : ''}` },
      $('div', { class: 'adm-grow' }, $('b', { text: `nyotly.com/i/${x.slug}` }),
        $('small', { class: 'ed-muted', text: `${tplName(x.template_id)} · created ${new Date(x.created_at).toLocaleString('en-IN', { dateStyle: 'medium', timeStyle: 'short' })} · ${({ unpaid: 'Draft (unpaid)', paid: 'Paid' + (x.paid_at ? ' ' + new Date(x.paid_at).toLocaleDateString('en-IN') : ''), complimentary: 'Complimentary' })[x.payment_status]}` })),
      x.payment_status === 'unpaid'
        ? $('button', { class: 'ed-btn', onclick: () => { if (confirm(`Mark nyotly.com/i/${x.slug} as PAID? Its guest link goes live immediately.`)) act(() => write(`invitations?id=eq.${x.id}`, 'PATCH', { payment_status: 'paid', paid_at: new Date().toISOString() }), 'Invitation published'); } }, 'Mark as paid')
        : x.is_demo ? null : $('button', { class: 'ed-btn ed-btn-quiet', onclick: () => { if (confirm(`Move nyotly.com/i/${x.slug} back to draft? Guests will no longer be able to open it.`)) act(() => write(`invitations?id=eq.${x.id}`, 'PATCH', { payment_status: 'unpaid' }), 'Moved back to draft'); } }, 'Back to draft'),
      x.payment_status !== 'unpaid' ? $('a', { class: 'ed-btn ed-btn-quiet', href: `/i/${x.slug}`, target: '_blank', rel: 'noopener' }, 'Open') : null))
      : [$('p', { class: 'ed-muted', text: 'No invitations match.' })]));
  };
  draw();
}
