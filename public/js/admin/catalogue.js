// Nyota HQ · Catalogue & invitations — the original catalogue admin tools, moved here unchanged in behaviour.
// Every write uses the admin's own signed-in session; Row Level Security allows it only for admins.
import { $, rest, write, toast, U } from './core.js';
import { index } from '/engine/templates/index.js';
import { PRICE } from '/engine/prices.js';
import { artworkLibrary } from './artwork-library.js';

const slugify = s => s.normalize('NFKD').replace(/[\u0300-\u036f’']/g, '').replace(/&/g, 'and').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60);
let current = null;                                    // { section, sub, panel } being shown
let shell = async () => { if (current) await renderCatalogue(current.section, current.panel, current.sub, true); };
async function act(fn, ok) { try { await fn(); toast(ok); await shell(); } catch (e) { toast(e.message, true); } }
/* ───────── data ───────── */
let D;
async function loadAll() {
  const [products, tpls, cats, occs, links, aliases, trads, otrad, fns, invs] = await Promise.all([
    rest('products?select=*&order=sort'), rest('templates?select=id,name,status,product_id,sort,occasion,price_inr&order=sort'),
    rest('occasion_categories?select=*&order=sort'), rest('occasions?select=*&order=sort'), rest('occasion_category_links?select=*'),
    rest('occasion_aliases?select=*'), rest('traditions?select=*&order=sort'), rest('occasion_traditions?select=*'), rest('occasion_functions?select=*&order=sort'), rest('invitations?select=id,slug,template_id,is_demo,payment_status,paid_at,created_at,updated_at&order=created_at.desc&limit=200').catch(() => [])]);
  D = { products, tpls, cats, occs, links, aliases, trads, otrad, fns, invs, cat: id => cats.find(c => c.id === id), occ: id => occs.find(o => o.id === id), trad: id => trads.find(t => t.id === id) };
}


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
const LIBRARIES = [['mithila-wedding', 'Mithila Wedding — Madhubani Heritage'], ['ivory-floral-wedding', 'Luxury Ivory Floral Wedding'], ['royal-mirror-garden', 'Royal Mirror Garden']];
async function viewLibrary(p) {
  p.append($('h2', { class: 'ed-h2', text: 'Design library' }), $('p', { class: 'ed-muted', text: 'Reusable artwork for invitation designs. Designs keep their own versioned copy, so replacing artwork here never changes a published invitation. Status and replacements are managed with the development team (new versions are added as -v2).' }));
  await artworkLibrary(p);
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
        $('figcaption', {}, $('b', { text: a.name.replace(/^(mithila|rmg)-/, '') }), $('small', { text: `${a.width}×${a.height} · ${a.transparent ? 'transparent' : 'opaque'} · v${a.version}` }),
          $('small', { text: a.usage }), $('span', { class: `lib-st lib-${a.approval_status}`, text: a.approval_status + (a.needs_regeneration ? ' · regenerate' : '') })))));
    };
    const sel = (opts, on) => $('select', { onchange: e => { on(e.target.value); draw(); } }, opts.map(([v, l]) => $('option', { value: v, text: l })));
    p.append($('section', { class: 'ed-item' }, $('h3', { text: title }),
      $('div', { class: 'lib-bar' }, $('input', { type: 'search', placeholder: 'Search artwork…', oninput: e => { q = e.target.value.trim().toLowerCase(); draw(); } }),
        sel([['all', 'All categories'], ...groups.map(g => [g, g])], v => { grp = v; }), sel([['all', 'Any status'], ['approved', 'Approved'], ['draft', 'Draft'], ['archived', 'Archived'], ['regenerate', 'To regenerate'], ['regen', 'Needs regeneration']], v => { st = v; })),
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

/* Prices — what customers pay for each design. Checkout reads this from the database at the moment of payment. */
const stdPrice = new Map(index.map(d => [d.id, d.price]));   // the price list is engine/prices.js; a blank box means "use the standard price"
const stdOf = t => stdPrice.get(t.id) ?? (t.occasion === 'wedding' ? PRICE.wedding : PRICE.standard);
const TIERS = `weddings ₹${PRICE.wedding}, corporate and big functions ₹${PRICE.big}, small events and regional festivals ₹${PRICE.small}, everything else ₹${PRICE.standard}; designs made in the Studio ₹499, ₹999 or ₹1999 by photos (a price set here for “Made by you” covers everything)`;
function viewPrices(p) {
  const list = [...D.tpls].sort((a, b) => a.sort - b.sort);
  const eff = t => t.price_inr ?? stdOf(t);
  const valid = v => Number.isInteger(v) && v >= 1 && v <= 100000;
  p.append($('h2', { class: 'ed-h2', text: 'Prices' }),
    $('p', { class: 'ed-muted', text: `The price a customer pays for each design, in rupees, inclusive of taxes. Leave a box empty to use the standard price: ${TIERS}. Payment always charges the price saved here at that moment; design pages show the new price within about 2 minutes. Orders already paid are never changed.` }));
  const all = $('input', { type: 'number', min: '1', max: '100000', step: '1', inputmode: 'numeric', placeholder: String(PRICE.standard), 'aria-label': 'Price for every design', style: 'max-width:120px' });
  p.append($('article', { class: 'ed-item adm-row adm-line' },
    $('div', { class: 'adm-grow' }, $('b', { text: 'Set every design to one price' }), $('small', { class: 'ed-muted', text: 'Useful for an offer. You can still change single designs afterwards.' })),
    $('span', { text: '₹' }), all,
    $('button', { type: 'button', class: 'ed-btn', onclick: () => {
      const v = Number(all.value); if (!valid(v)) { toast('Enter a whole number of rupees between 1 and 100000.', true); return; }
      if (!confirm(`Set all ${list.length} designs to ₹${v}? New orders will be charged ₹${v}.`)) return;
      act(() => write('templates?id=not.is.null', 'PATCH', { price_inr: v }), `Every design is now ₹${v}`);
    } }, 'Apply to all'),
    $('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => {
      if (!confirm(`Put every design back to the standard price (${TIERS})?`)) return;
      act(() => write('templates?id=not.is.null', 'PATCH', { price_inr: null }), `Every design is back to its standard price`);
    } }, 'Reset all to standard')));
  for (const t of list) {
    const inp = $('input', { type: 'number', min: '1', max: '100000', step: '1', inputmode: 'numeric', placeholder: String(stdOf(t)), value: t.price_inr ?? '', 'aria-label': `Price for ${t.name}`, style: 'max-width:120px' });
    const save = () => {
      const raw = inp.value.trim(), v = raw === '' ? null : Number(raw);
      if (v !== null && !valid(v)) { toast('Enter a whole number of rupees between 1 and 100000, or leave it empty for the standard price.', true); return; }
      const next = v === stdOf(t) ? null : v;
      if (next === (t.price_inr ?? null)) { toast('No change.'); return; }
      const shown = next ?? stdOf(t);
      if (shown < 99 && !confirm(`₹${shown} is a very low price for “${t.name}”. Save it?`)) return;
      act(() => write(`templates?id=eq.${t.id}`, 'PATCH', { price_inr: next }), `${t.name} is now ₹${shown}`);
    };
    inp.addEventListener('keydown', e => { if (e.key === 'Enter') save(); });
    p.append($('article', { class: `ed-item adm-row adm-line${t.status === 'published' ? '' : ' adm-off'}` },
      $('div', { class: 'adm-grow' }, $('b', { text: t.name }),
        $('small', { class: 'ed-muted', text: `${t.occasion} · ${t.status === 'published' ? 'on the website' : t.status} · now ₹${eff(t)}${t.price_inr == null ? ' (standard)' : ''}` })),
      $('span', { text: '₹' }), inp,
      $('button', { type: 'button', class: 'ed-btn', onclick: save }, 'Save'),
      t.price_inr != null ? $('button', { type: 'button', class: 'ed-btn ed-btn-quiet', onclick: () => act(() => write(`templates?id=eq.${t.id}`, 'PATCH', { price_inr: null }), `${t.name} is back to ₹${stdOf(t)}`) }, 'Use standard') : null));
  }
}

/* ── sections ── */
const SECTIONS = {
  invitations: { subs: [['invitations', 'All invitations', viewInvites]] },
  designs: { subs: [['templates', 'Designs', viewTemplates], ['prices', 'Prices', viewPrices], ['library', 'Artwork library', viewLibrary]] },
  occasions: { subs: [['categories', 'Categories', viewCats], ['occasions', 'Occasions', viewOccs], ['traditions', 'Traditions', viewTrads], ['functions', 'Wedding functions', viewFns], ['review', 'Needs review', viewReview]] },
  products: { subs: [['products', 'Products', viewProducts]] },
};
export async function renderCatalogue(section, panel, sub, reload) {
  const def = SECTIONS[section]; if (!def) return;
  if (!D || reload) {
    try { await loadAll(); } catch (e) { panel.replaceChildren($('p', { class: 'ed-muted', text: 'Could not load: ' + e.message })); return; }
  }
  sub = def.subs.some(s => s[0] === sub) ? sub : def.subs[0][0];
  current = { section, sub, panel };
  const body = $('section', { class: 'ed-panel cc-tool' });
  const kids = [];
  if (def.subs.length > 1) kids.push($('nav', { class: 'cc-subtabs', 'aria-label': 'Sub-sections' }, def.subs.map(([k, l]) =>
    $('button', { type: 'button', 'aria-pressed': String(k === sub), onclick: () => renderCatalogue(section, panel, k) },
      l, k === 'review' && D.otrad.filter(x => x.status === 'needs_review').length ? $('span', { class: 'cc-pill', text: String(D.otrad.filter(x => x.status === 'needs_review').length) }) : null))));
  kids.push($('p', { class: 'ed-help', text: 'Changes save immediately and are recorded in the activity log. The public website updates within about 2 minutes.' }), body);
  panel.replaceChildren(...kids);
  await def.subs.find(s => s[0] === sub)[2](body);
}
