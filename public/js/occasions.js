// /occasions — catalogue browsing, search, occasion/tradition pages and the Cultural Wedding Finder.
// Data comes from the server (database-driven, edge-cached), embedded in the page.
import { h, icon, observeReveal } from './site.js';
import { namesPanel } from './names.js';
import { OCC } from '/engine/occasions.js';
import { designs as engineDesigns, productName } from '/engine/catalogue.js';
import { lookCard } from './cards.js';
import { ritual, lifeThread } from './rituals.js';
import { weddingBlocks } from './wedding.js';
import { included, howItWorks } from './occ-extras.js';
import { giftNote, memberNote } from './partners.js';
const occHref = s => ({ christmas: '/christmas', 'new-years-eve': '/new-years-eve' })[s] || `/occasions/${s}`; // seasonal occasions open their own festive page

const C = JSON.parse(document.getElementById('catalogue-data')?.textContent || 'null');
const app = document.getElementById('occ-app');
const q = document.getElementById('occ-q');
const crumbs = document.getElementById('occ-crumbs');
const sub = document.getElementById('occ-sub');
if (!C) { app.append(h('div', { class: 'empty' }, h('h2', { text: 'Occasions are loading slowly' }), h('p', { text: 'Please refresh the page.' }))); throw new Error('no catalogue'); }

const parts = location.pathname.split('/').filter(Boolean).slice(1).map(s => s.toLowerCase());
const catBy = new Map(C.categories.map(c => [c.slug, c]));
const occBy = new Map(C.occasions.map(o => [o.slug, o]));
const tradBy = new Map(C.traditions.map(t => [t.slug, t]));
const topCats = C.categories.filter(c => !c.parent).sort((a, b) => a.sort - b.sort);
const childrenOf = slug => C.categories.filter(c => c.parent === slug).sort((a, b) => a.sort - b.sort);
const inCat = slug => C.occasions.filter(o => o.categories.includes(slug)).sort((a, b) => a.sort - b.sort);
const catTree = slug => [slug, ...childrenOf(slug).map(c => c.slug)];
const occUrl = (o, cat) => `/occasions/${cat && o.categories.includes(cat) ? cat : (o.primary && o.categories.includes(o.primary) ? o.primary : o.categories[0])}/${o.slug}`;
const countIn = slug => [...new Set(catTree(slug).flatMap(s => inCat(s).map(o => o.slug)))].filter(o => designsFor({ occasions: [o] }).length).length;   // only occasions with a design to show

/* designs (templates are separate from occasions; linked many-to-many) */
const liveDesigns = engineDesigns.filter(d => d.status === 'available');
function designsFor({ occasions = [], traditions = [] } = {}) {
  const want = new Set(occasions);
  return liveDesigns.filter(d => {
    const occ = C.templateOccasions[d.id] || [], trad = C.templateTraditions[d.id] || [];
    const occOk = !want.size || occ.some(s => want.has(s));
    const tradOk = !traditions.length || !trad.length || trad.some(t => traditions.includes(t)); // untagged designs suit every tradition
    return occOk && tradOk;
  });
}
function designsBlock(list, emptyTitle, emptyBody) {
  if (!list.length) return h('div', { class: 'occ-empty' }, h('h3', { text: emptyTitle }), h('p', { text: emptyBody }), h('a', { class: 'btn btn-outline btn-sm', href: '/invitations' }, 'Browse all designs'));
  return h('div', { class: 'occ-designs' }, list.map(d => h('a', { class: 'occ-design', href: d.detailUrl },
    h('img', { src: `${d.cover}-400.webp`, alt: '', width: '400', height: '500', loading: 'lazy' }),
    h('span', {}, h('b', { text: d.name }), h('small', { text: `${d.style} · ${productName(d.product)}` })))));
}
const UPCOMING = 'Designs for this occasion are being created. Meanwhile, browse our live designs — every invitation can be personalised for your celebration.';

/* ───────── search (names, regional names, alternative spellings, categories, traditions, functions) ───────── */
const norm = s => (s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
const loose = s => norm(s).replace(/h/g, '').replace(/(.)\1+/g, '$1').replace(/aa/g, 'a').replace(/ee/g, 'i').replace(/oo/g, 'u');
function lev(a, b) { if (Math.abs(a.length - b.length) > 1) return 2; const d = Array.from({ length: a.length + 1 }, (_, i) => [i]); for (let j = 1; j <= b.length; j++) d[0][j] = j; for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) { d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1); } return d[a.length][b.length]; } // with swapped letters
const index = [
  ...C.occasions.map(o => ({ type: 'occasion', item: o, keys: [o.name, ...o.aliases], extra: [...o.categories.map(s => catBy.get(s)?.name), ...o.traditions.map(s => tradBy.get(s)?.name)] })),
  ...C.categories.map(c => ({ type: 'category', item: c, keys: [c.name], extra: [] })),
  ...C.traditions.map(t => ({ type: 'tradition', item: t, keys: [t.name, ...(t.languages || [])], extra: [] }))
].map(e => ({ ...e, k: e.keys.map(norm), kl: e.keys.map(loose), x: e.extra.filter(Boolean).map(norm) }));
export function search(term) {
  const t = norm(term), tl = loose(term); if (t.length < 2) return [];
  const words = t.split(' ');
  return index.map(e => {
    let score = 0;
    e.k.forEach((k, i) => {
      if (k === t) score = Math.max(score, 100 - i);
      else if (k.startsWith(t)) score = Math.max(score, 80 - i);
      else if (k.includes(t)) score = Math.max(score, 60 - i);
      else if (e.kl[i].includes(tl)) score = Math.max(score, 50 - i);                   // spelling variants: Mehndi/Mehendi, Grih/Griha
      else if (words.every(w => k.split(' ').some(kw => kw.startsWith(w) || (w.length >= 4 && lev(kw, w) <= 1)))) score = Math.max(score, 40 - i);
    });
    if (!score && e.x.some(x => x.includes(t))) score = 20;                                // by category / tradition
    if (score && e.type !== 'occasion') score += 5;
    return { ...e, score };
  }).filter(e => e.score).sort((a, b) => b.score - a.score).slice(0, 40);
}

/* ───────── views ───────── */
function catCard(c) {
  return h('a', { class: 'cat-card', href: occHref(c.slug) },
    c.image ? h('img', { src: c.image, alt: '', width: '300', height: '300', loading: 'lazy' }) : h('span', { class: 'cat-ico' }, icon(c.icon || '')),
    h('span', { class: 'cat-txt' }, h('b', { text: c.name }), h('small', { text: (n => n ? `${n} occasion${n > 1 ? 's' : ''}` : 'See the designs')(countIn(c.slug)) })));
}
const chip = (o, cat) => h('a', { class: 'occ-chip', href: occUrl(o, cat) }, o.name);

const POPULAR = ['haldi', 'mehendi', 'sangeet', 'first-birthday', 'griha-pravesh', 'satyanarayan-katha', 'godh-bharai', 'naamkaran'];
function viewIndex() {
  sub.textContent = 'Find the perfect invitation for every special moment — from Indian traditions to celebrations around the world.';
  const info = c => ({ occasions: countIn(c.slug), designs: designsFor({ occasions: [...new Set(catTree(c.slug).flatMap(s => inCat(s).map(o => o.slug)))] }).length });
  const pop = POPULAR.map(s => occBy.get(s)).filter(Boolean);
  const now = new Date(), names = [0, 1].map(k => new Date(now.getFullYear(), now.getMonth() + k, 1).toLocaleString('en', { month: 'long' }).toLowerCase());
  const have = new Set(liveDesigns.flatMap(d => [...d.for, ...(C.templateOccasions[d.id] || [])]));
  const soon = C.occasions.filter(o => have.has(o.slug) && (o.season || []).some(m => names.includes(m)))
    .sort((a, b) => names.indexOf(a.season.find(m => names.includes(m))) - names.indexOf(b.season.find(m => names.includes(m))) || a.season.length - b.season.length).slice(0, 12);
  app.replaceChildren(lifeThread(topCats.filter(c => c.featured && c.image), info),
    soon.length ? h('section', { class: 'occ-block occ-pop' }, h('h2', { class: 'occ-h2', text: 'Coming up this season' }), h('div', { class: 'rt-chips' }, soon.map(o => chip(o)))) : '',
    pop.length ? h('section', { class: 'occ-block occ-pop' }, h('h2', { class: 'occ-h2', text: 'Families often look for' }), h('div', { class: 'rt-chips' }, pop.map(o => chip(o)))) : '',
    h('section', { class: 'occ-block' }, h('h2', { class: 'occ-h2', text: 'All occasion categories' }), h('div', { class: 'cat-grid cat-mini' }, topCats.map(catCard))));
}

const keyOf = slug => Object.keys(OCC).find(k => OCC[k][0] === slug) || slug;
/* designs as a sideways lookbook strip, so the section stays one screen tall */
function designStrip(list, cat, total = list.length) {
  if (!list.length) return designsBlock(list, `${cat.name} designs are on their way`, UPCOMING);
  return h('div', { class: 'rt-strip-wrap' },
    h('div', { class: `rt-strip${list.length < 3 ? ' is-few' : ''}` }, list.map((d, i) => lookCard(d, i))),
    total > list.length ? h('p', { class: 'oz-all' }, h('a', { class: 'btn btn-wine', href: `/invitations?occasion=${keyOf(cat.slug)}` }, `See all ${total} designs`)) : '',
    list.length < 3 ? h('p', { class: 'occ-note rt-few' }, `${list.length === 1 ? 'One live design' : `${list.length} live designs`} so far — new ones are being made. `, h('a', { href: '/invitations', text: 'See every design' }), ', each can be personalised for this occasion.') : '');
}

function viewCategory(cat) {
  const made = 'made' in app.dataset;   // the server already made this page: only complete the breadcrumb
  const parent = cat.parent ? catBy.get(cat.parent) : null;
  crumbs.append(...(parent ? [h('span', { 'aria-hidden': 'true', text: '/' }), h('a', { href: `/occasions/${parent.slug}`, text: parent.name })] : []), h('span', { 'aria-hidden': 'true', text: '/' }), h('span', { 'aria-current': 'page', text: cat.name }));
  if (made) return;
  sub.textContent = cat.description || '';
  const kids = childrenOf(cat.slug);
  const blocks = [];
  const r = !cat.parent ? ritual(cat.slug) : null;
  if (r) blocks.push(r);
  const own = inCat(cat.slug).filter(o => o.kind !== 'umbrella');
  if (own.length) blocks.push(h('section', { class: 'occ-block' }, h('h2', { class: 'occ-h2', text: cat.slug === 'wedding' ? 'Wedding functions' : 'Occasions' }), h('div', { class: r ? 'rt-chips' : 'chips-wrap' }, own.map(o => chip(o, cat.slug)))));
  kids.forEach(k => blocks.push(h('section', { class: 'occ-block' }, h('h2', { class: 'occ-h2' }, h('a', { href: `/occasions/${k.slug}`, text: k.name })), h('div', { class: 'chips-wrap' }, inCat(k.slug).map(o => chip(o, k.slug))))));
  const ds = designsFor({ occasions: [...new Set(catTree(cat.slug).flatMap(s => inCat(s).map(o => o.slug)))] });
  blocks.push(h('section', { class: 'occ-block' }, h('h2', { class: 'occ-h2', text: 'Invitation designs' }), r ? designStrip(ds.slice(0, 12), cat, ds.length) : designsBlock(ds, `${cat.name} designs are on their way`, UPCOMING)));
  if (r && cat.slug !== 'wedding') blocks.push(included(cat.slug), howItWorks(cat.slug, ds, liveDesigns));
  if (!cat.parent && cat.slug !== 'wedding') { const g = giftNote(cat.slug, 'category'); if (g) blocks.push(g); }
  if (cat.slug === 'wedding') {
    const open = /[?&](t|f|lang|style)=/.test(location.search) || location.hash === '#wedding-finder';
    const finder = h('details', { class: 'wf-fold', open }, h('summary', {}, h('b', { text: 'Cultural Wedding Finder' }), h('span', { text: 'Filter by tradition, language and function' })), weddingFinder());
    const chips = own.length ? h('section', { class: 'occ-block' }, h('h2', { class: 'occ-h2', text: `All ${own.length} wedding functions` }), h('div', { class: 'rt-chips' }, own.map(o => chip(o, cat.slug)))) : '';
    app.replaceChildren(...weddingBlocks({ designs: liveDesigns.filter(d => d.occasion === 'wedding'), traditions: C.traditions, pheras: r, chips, finder, extras: [included('wedding'), howItWorks('wedding', liveDesigns.filter(d => d.occasion === 'wedding'), liveDesigns), memberNote('category-wedding'), giftNote('wedding', 'category')].filter(Boolean) }));
    clampSeo(); return;
  }
  app.replaceChildren(...blocks);
  clampSeo();
}

/* long guide text below the page: show the start, open the rest on request (all of it stays in the page) */
function clampSeo() {
  const seo = document.querySelector('.occ-seo'); if (!seo || seo.scrollHeight < 640) return;
  seo.classList.add('is-clamped');
  const b = h('button', { type: 'button', class: 'btn btn-outline btn-sm occ-seo-more', 'aria-expanded': 'false' }, 'Read the full guide');
  b.addEventListener('click', () => { seo.classList.remove('is-clamped'); b.remove(); });
  seo.after(h('div', { class: 'wrap occ-seo-btn' }, b));
}

function viewOccasion(cat, o) {
  crumbs.append(h('span', { 'aria-hidden': 'true', text: '/' }), h('a', { href: `/occasions/${cat.slug}`, text: cat.name }), h('span', { 'aria-hidden': 'true', text: '/' }), h('span', { 'aria-current': 'page', text: o.name }));
  if ('made' in app.dataset) return;
  sub.textContent = o.description || `Create a beautiful digital ${o.name} invitation — personalise it, share one link and collect RSVPs.`;
  const parents = Object.entries(C.functions).filter(([, fs]) => fs.includes(o.slug)).map(([p]) => p);
  const fns = (C.functions[o.slug] || []).map(s => occBy.get(s)).filter(Boolean);
  const facts = [];
  if (o.aliases.length) facts.push(h('p', {}, h('b', { text: 'Also known as: ' }), o.aliases.join(', ')));
  if (o.categories.length > 1) facts.push(h('p', {}, h('b', { text: 'Found in: ' }), ...o.categories.flatMap((s, i) => [i ? ', ' : '', h('a', { href: `/occasions/${s}`, text: catBy.get(s)?.name || s })])));
  if (o.traditions.length) facts.push(h('p', {}, h('b', { text: 'Traditions: ' }), ...o.traditions.flatMap((s, i) => [i ? ', ' : '', h('a', { href: `/occasions/wedding/${s}`, text: tradBy.get(s)?.name || s })])));
  if (o.supportsAge) facts.push(h('p', {}, h('b', { text: 'Any age: ' }), 'you choose the age when you personalise your invitation.'));
  const ds = designsFor({ occasions: [o.slug, ...parents] });
  app.replaceChildren(
    facts.length ? h('section', { class: 'occ-facts' }, facts) : '',
    fns.length ? h('section', { class: 'occ-block' }, h('h2', { class: 'occ-h2', text: 'Functions' }), h('div', { class: 'chips-wrap' }, fns.map(f => chip(f, cat.slug)))) : '',
    h('section', { class: 'occ-block' }, h('h2', { class: 'occ-h2', text: 'Invitation designs' }), designsBlock(ds, `${o.name} designs are on their way`, UPCOMING)));
}

function viewTradition(t) {
  crumbs.append(h('span', { 'aria-hidden': 'true', text: '/' }), h('a', { href: '/occasions/wedding', text: 'Marriage & Wedding' }), h('span', { 'aria-hidden': 'true', text: '/' }), h('span', { 'aria-current': 'page', text: t.name }));
  sub.textContent = t.description || `Digital invitations for ${t.name} weddings — every function, beautifully presented.`;
  const kids = C.traditions.filter(x => x.parent === t.slug);
  const linked = C.occasions.filter(o => o.traditions.includes(t.slug));
  const ds = designsFor({ occasions: ['wedding-celebration', ...(C.functions['wedding-celebration'] || [])], traditions: [t.slug] });
  app.replaceChildren(
    h('section', { class: 'occ-facts' },
      t.languages.length ? h('p', {}, h('b', { text: 'Languages: ' }), t.languages.join(', ')) : '',
      kids.length ? h('p', {}, h('b', { text: 'Includes: ' }), ...kids.flatMap((k, i) => [i ? ', ' : '', h('a', { href: `/occasions/wedding/${k.slug}`, text: k.name })])) : ''),
    h('section', { class: 'occ-block' }, h('h2', { class: 'occ-h2', text: linked.length ? `${t.name} wedding functions` : 'Wedding functions' }),
      linked.length ? h('div', { class: 'chips-wrap' }, linked.map(o => chip(o, 'wedding'))) : h('p', { class: 'occ-note', text: 'Function details for this tradition are being curated. All general wedding functions are available.' })),
    h('section', { class: 'occ-block' }, h('h2', { class: 'occ-h2', text: 'Invitation designs' }), designsBlock(ds, `${t.name} wedding designs are on their way`, UPCOMING)),
    h('p', { class: 'more-link' }, h('a', { class: 'link-arrow', href: `/occasions/wedding?t=${t.slug}#wedding-finder` }, 'Open in the Wedding Finder →')));
}

/* ───────── Cultural Wedding Finder ───────── */
function weddingFinder() {
  const params = new URLSearchParams(location.search);
  const sel = new Set((params.get('t') || '').split(',').filter(s => tradBy.has(s)));
  let fn = params.get('f') || '', lang = params.get('lang') || '', style = params.get('style') || '';
  const allFns = (C.functions['wedding-celebration'] || []).map(s => occBy.get(s)).filter(Boolean);
  const langs = [...new Set(C.traditions.flatMap(t => t.languages))].sort();
  const styles = [...new Set(liveDesigns.map(d => d.style))].sort();
  const box = h('section', { class: 'wf', id: 'wedding-finder', 'aria-labelledby': 'wf-title' });
  const sync = () => { const p = new URLSearchParams(); if (sel.size) p.set('t', [...sel].join(',')); if (fn) p.set('f', fn); if (lang) p.set('lang', lang); if (style) p.set('style', style); history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : '') + '#wedding-finder'); };
  function render() {
    const visibleTrads = C.traditions.filter(t => !lang || t.languages.includes(lang) || C.traditions.some(k => k.parent === t.slug && k.languages.includes(lang)));
    const groups = [['regional', 'Regional cultures'], ['religious', 'Religious traditions'], ['other', 'Other']];
    // functions: those confirmed for a chosen tradition + general ones (not tied to any tradition)
    const fnList = allFns.filter(f => !sel.size || !f.traditions.length || f.traditions.some(t => sel.has(t)));
    if (fn && !fnList.some(f => f.slug === fn)) fn = '';
    const ds = designsFor({ occasions: fn ? [fn, 'wedding-celebration'] : ['wedding-celebration', ...allFns.map(f => f.slug)], traditions: [...sel] }).filter(d => !style || d.style === style);
    box.replaceChildren(
      h('div', { class: 'wf-head' }, h('p', { class: 'eyebrow', text: 'Cultural Wedding Finder' }), h('h2', { class: 'occ-h2', id: 'wf-title', text: 'Find invitations for your wedding traditions' }),
        h('p', { class: 'occ-note', text: 'Choose one or more traditions — many weddings blend cultures. Everything here is optional.' })),
      h('div', { class: 'wf-filters' },
        h('label', { class: 'wf-sel' }, h('span', { text: 'Language' }), h('select', { onchange: e => { lang = e.target.value; sync(); render(); } }, h('option', { value: '', text: 'Any language' }), langs.map(l => h('option', { value: l, text: l, selected: l === lang })))),
        h('label', { class: 'wf-sel' }, h('span', { text: 'Wedding function' }), h('select', { onchange: e => { fn = e.target.value; sync(); render(); } }, h('option', { value: '', text: 'All functions' }), fnList.map(f => h('option', { value: f.slug, text: f.name, selected: f.slug === fn })))),
        h('label', { class: 'wf-sel' }, h('span', { text: 'Design style' }), h('select', { onchange: e => { style = e.target.value; sync(); render(); } }, h('option', { value: '', text: 'Any style' }), styles.map(s => h('option', { value: s, text: s, selected: s === style }))))),
      ...groups.map(([g, label]) => {
        const ts = visibleTrads.filter(t => t.group === g && !t.parent);
        if (!ts.length) return '';
        return h('fieldset', { class: 'wf-group' }, h('legend', { text: label }), h('div', { class: 'chips' }, ts.flatMap(t => [t, ...visibleTrads.filter(k => k.parent === t.slug)]).map(t =>
          h('label', { class: `chip${t.parent ? ' chip-sub' : ''}` }, h('input', { type: 'checkbox', value: t.slug, checked: sel.has(t.slug), onchange: e => { e.target.checked ? sel.add(t.slug) : sel.delete(t.slug); sync(); render(); } }), h('span', { text: t.name })))));
      }),
      h('div', { class: 'wf-result', 'aria-live': 'polite' },
        h('p', { class: 'wf-summary', text: `${sel.size ? [...sel].map(s => tradBy.get(s)?.name).join(' + ') : 'All traditions'}${fn ? ' · ' + occBy.get(fn)?.name : ''}${lang ? ' · ' + lang : ''}${style ? ' · ' + style : ''}` }),
        sel.size || fn || lang || style ? h('button', { type: 'button', class: 'btn-text', onclick: () => { sel.clear(); fn = lang = style = ''; sync(); render(); } }, 'Clear filters') : '',
        designsBlock(ds, 'No live designs match these filters yet', 'Try fewer filters — or browse all designs. New wedding designs are being added.')));
  }
  render();
  return box;
}

/* ───────── search UI ───────── */
let baseView = null;
function showSearch(term) {
  if (!baseView) baseView = [...app.childNodes];
  if (norm(term).length < 2) { app.replaceChildren(...baseView); return; }
  const res = search(term);
  const label = r => r.type === 'occasion' ? r.item.categories.map(s => catBy.get(s)?.name).join(' · ') : r.type === 'category' ? 'Category' : 'Wedding tradition';
  const href = r => r.type === 'occasion' ? occUrl(r.item) : r.type === 'category' ? `/occasions/${r.item.slug}` : `/occasions/wedding/${r.item.slug}`;
  app.replaceChildren(h('p', { class: 'result-count', text: res.length ? `${res.length} result${res.length > 1 ? 's' : ''} for “${term}”` : `No occasions match “${term}”` }),
    res.length ? h('ul', { class: 'search-list' }, res.map(r => {
      const matched = r.type === 'occasion' && !norm(r.item.name).includes(norm(term)) ? r.item.aliases.find(a => loose(a).includes(loose(term))) : null;
      return h('li', {}, h('a', { href: href(r) }, h('b', { text: r.item.name }), matched ? h('em', { text: ` (also “${matched}”)` }) : '', h('small', { text: label(r) })));
    })) : h('div', { class: 'occ-empty' }, h('p', { text: 'Try another spelling, or browse the categories.' }), h('a', { class: 'btn btn-outline btn-sm', href: '/occasions' }, 'All occasions')));
}
let tmr; q.addEventListener('input', () => { clearTimeout(tmr); tmr = setTimeout(() => showSearch(q.value), 120); });

/* ───────── route ───────── */
const [a, b] = parts;
const cat = a && catBy.get(a);
if (!a) viewIndex();
else if (!cat) app.replaceChildren(h('div', { class: 'empty' }, h('h2', { text: 'We couldn’t find that occasion' }), h('p', { text: 'It may have moved. Search above or browse all occasions.' }), h('a', { class: 'btn btn-wine', href: '/occasions' }, 'All occasions')));
else if (!b) viewCategory(cat);
else if (cat.slug === 'wedding' && tradBy.has(b)) viewTradition(tradBy.get(b));
else if (occBy.get(b)?.categories.includes(cat.slug)) viewOccasion(cat, occBy.get(b));
else app.replaceChildren(h('div', { class: 'empty' }, h('h2', { text: 'We couldn’t find that occasion' }), h('a', { class: 'btn btn-wine', href: `/occasions/${cat.slug}` }, `Back to ${cat.name}`)));
const initial = new URLSearchParams(location.search).get('q');
if (initial) { q.value = initial; showSearch(initial); }
observeReveal();

/* Other ways to invite for the same celebration: the free PDF (and, for weddings, the video), only where one exists. */
(() => {
  const m = location.pathname.match(/^\/occasions\/([a-z-]+)\/?$/); if (!m) return;
  const pdf = { wedding: 'wedding', birthday: 'birthday', housewarming: 'griha-pravesh', puja: 'puja', baby: 'naamkaran', festivals: 'diwali', corporate: 'opening' }[m[1]];
  const vid = m[1] === 'wedding';
  if (!pdf && !vid) return;
  // fixed artwork markup (no user data), same tiles as the Explore page
  const tile = (cls, href, art, k, t, go) => `<a class="kx-t ${cls}" href="${href}">${art}<span class="kx-tx"><small>${k}</small><b>${t}</b><span class="kx-go">${go} <i>→</i></span></span></a>`;
  const sec = h('section', { class: 'wrap owx', 'aria-labelledby': 'owx-h' }, h('h2', { id: 'owx-h', text: 'Other ways to invite' }));
  const row = h('div', { class: 'kx is-deal' + (pdf && vid ? ' kx-2' : ' kx-1') });
  row.innerHTML = (pdf ? tile('kx-pdf', `/free-pdf-invitation?occasion=${pdf}`, "<span class=\"kx-art\" aria-hidden=\"true\"><span class=\"kx-pg\"><img src=\"/img/pdf/sample-3.webp\" alt=\"\" width=\"420\" height=\"822\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/pdf/sample-2.webp\" alt=\"\" width=\"420\" height=\"822\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/pdf/sample-1.webp\" alt=\"\" width=\"420\" height=\"822\" loading=\"lazy\" decoding=\"async\"></span></span>", 'Free', 'PDF', 'Make one') : '')
    + (vid ? tile('kx-vid', '/video-invitation?category=wedding', "<span class=\"kx-art\" aria-hidden=\"true\"><span class=\"kx-reel\"><span class=\"kx-roll\"><img src=\"/img/video/shiv-vivah.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/video/ganesh-swing.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/video/retro-tv.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/video/train-journey.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/video/ganesh-kailash.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/video/shiv-vivah.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/video/ganesh-swing.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/video/retro-tv.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/video/train-journey.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"><img src=\"/img/video/ganesh-kailash.webp\" alt=\"\" width=\"240\" height=\"360\" loading=\"lazy\" decoding=\"async\"></span></span><i class=\"kx-play\"></i></span>", 'From ₹499', 'Video', 'Wedding films') : '');
  sec.append(row); app.after(sec);
})();
