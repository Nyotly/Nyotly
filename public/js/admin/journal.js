// Command Centre · Journal — the editorial CMS for /blog.
// Workflow: Draft → Review → (Scheduled) → Published → Archived. Writing needs the owner/admin role (enforced by the database).
// AI-assisted drafts cannot be published until a reviewer (a real person) is set. Nothing is published automatically except a
// Scheduled article whose time has come — and only an editor can put an article into Scheduled.
import { $, rest, write, rpc, toast, num, when, session, U, PK } from './core.js';
import { render, readingMinutes, slugify } from '../journal-md.js';

const STATUS = [['draft', 'Draft'], ['review', 'In review'], ['scheduled', 'Scheduled'], ['published', 'Published'], ['archived', 'Archived']];
const LANGS = [['en', 'English'], ['hi', 'हिन्दी Hindi'], ['mai', 'Maithili'], ['mr', 'Marathi'], ['bn', 'Bengali'], ['gu', 'Gujarati'], ['ta', 'Tamil'], ['te', 'Telugu'], ['pa', 'Punjabi']];
const STATIC_PATHS = ['/', '/invitations', '/occasions', '/create', '/finder', '/pricing', '/about', '/help', '/contact', '/terms', '/privacy', '/refund-policy', '/delivery-policy', '/blog', '/guides', '/hub', '/my-invitations'];
const SITE = 'https://nyotly.com';
let D = null;

async function load() {
  const [posts, cats, authors, tags, cat] = await Promise.all([
    rest('journal_posts?select=*&order=updated_at.desc&limit=1000'),
    rest('journal_categories?select=*&order=sort'),
    rest('journal_authors?select=*&order=name'),
    rest('journal_tags?select=*&order=name'),
    fetch('/api/catalogue').then(r => r.json()).catch(() => null)]);
  const designs = (cat?.templates || []).filter(t => t.status === 'published').map(t => t.id);
  const occ = (cat?.categories || []).map(c => c.id || c.slug).filter(Boolean);
  D = { posts, cats, authors, tags, designs, occ };
}
const pathOf = p => `${p.lang === 'en' ? '' : '/' + p.lang}/blog/${p.slug}`;
const pill = s => $('span', { class: `jn-pill jn-${s}`, text: (STATUS.find(x => x[0] === s) || [s, s])[1] });

export async function renderJournal(k, view, sub) {
  view.replaceChildren($('p', { class: 'cc-hint', text: 'Loading…' }));
  await load();
  if (k === 'journal-perf') return performance(view);
  if (k === 'journal-setup') return setup(view);
  if (sub && sub.startsWith('edit')) return editor(view, sub.split(':')[1] || null);
  if (sub === 'calendar') return calendar(view);
  return list(view);
}

/* ───────── list ───────── */
function list(view) {
  let st = 'all', q = '';
  const counts = Object.fromEntries(STATUS.map(([s]) => [s, D.posts.filter(p => p.status === s).length]));
  const box = $('div', { class: 'jn-list' });
  const draw = () => {
    const ps = D.posts.filter(p => (st === 'all' || p.status === st) && (!q || `${p.title} ${p.slug}`.toLowerCase().includes(q)));
    box.replaceChildren(...(ps.length ? ps.map(p => {
      const c = D.cats.find(x => x.slug === p.category), w = render(p.body).words;
      return $('a', { class: 'jn-item', href: `#journal/edit:${p.id}` },
        $('div', { class: 'jn-item-m' }, pill(p.status), p.ai_assisted ? $('span', { class: 'jn-pill jn-ai', text: 'AI-assisted' }) : null, p.lang !== 'en' ? $('span', { class: 'jn-pill', text: p.lang }) : null),
        $('b', { text: p.title }),
        $('small', { text: [c?.name, `${num(w)} words`, p.status === 'scheduled' && p.publish_at ? `goes live ${when(p.publish_at)}` : p.published_at ? `published ${when(p.published_at)}` : `edited ${when(p.updated_at)}`].filter(Boolean).join(' · ') }));
    }) : [$('p', { class: 'ed-muted', text: 'No articles here yet.' })]));
  };
  view.replaceChildren(
    $('div', { class: 'jn-bar' },
      $('a', { class: 'cc-btn cc-btn-gold cc-btn-sm', href: '#journal/edit' }, '+ New article'),
      $('a', { class: 'cc-btn cc-btn-ghost cc-btn-sm', href: '#journal/calendar' }, 'Calendar'),
      $('a', { class: 'cc-btn cc-btn-ghost cc-btn-sm', href: '#journal-setup' }, 'Categories, tags & authors'),
      $('a', { class: 'cc-btn cc-btn-ghost cc-btn-sm', href: '/blog', target: '_blank', rel: 'noopener' }, 'View Journal')),
    $('p', { class: 'cc-lede', text: 'Drafts and articles in review are private. An article reaches the public Journal only when someone publishes it (or schedules it).' }),
    $('div', { class: 'jn-tabs', role: 'tablist' }, [['all', `All ${D.posts.length}`], ...STATUS.map(([s, l]) => [s, `${l} ${counts[s]}`])].map(([s, l]) =>
      $('button', { type: 'button', role: 'tab', 'aria-selected': String(s === st), class: 'jn-tab', onclick: e => { st = s; e.target.parentNode.querySelectorAll('button').forEach(b => b.setAttribute('aria-selected', String(b === e.target))); draw(); } }, l))),
    $('input', { type: 'search', class: 'adm-search', placeholder: 'Search titles…', oninput: e => { q = e.target.value.trim().toLowerCase(); draw(); } }),
    box);
  draw();
}

/* ───────── calendar (publication plan) ───────── */
function calendar(view) {
  let m = new Date(); m.setDate(1);
  const grid = $('div', { class: 'jn-cal' }), title = $('h3', { class: 'jn-cal-t' });
  const draw = () => {
    title.textContent = m.toLocaleDateString('en-IN', { month: 'long', year: 'numeric' });
    const first = new Date(m), days = new Date(m.getFullYear(), m.getMonth() + 1, 0).getDate(), pad = (first.getDay() + 6) % 7;
    const at = p => p.status === 'scheduled' ? p.publish_at : p.status === 'published' ? p.published_at : null;
    const cells = [...'MTWTFSS'].map(d => $('span', { class: 'jn-cal-h', text: d }));
    for (let i = 0; i < pad; i++) cells.push($('span'));
    for (let d = 1; d <= days; d++) {
      const day = new Date(m.getFullYear(), m.getMonth(), d).toDateString();
      const ps = D.posts.filter(p => at(p) && new Date(at(p)).toDateString() === day);
      cells.push($('div', { class: 'jn-cal-d' }, $('small', { text: String(d) }), ps.map(p => $('a', { href: `#journal/edit:${p.id}`, class: `jn-cal-p jn-${p.status}`, text: p.title }))));
    }
    grid.replaceChildren(...cells);
  };
  view.replaceChildren($('a', { class: 'cc-btn cc-btn-ghost cc-btn-sm', href: '#journal' }, '← All articles'),
    $('div', { class: 'jn-bar' }, $('button', { class: 'cc-btn cc-btn-ghost cc-btn-sm', onclick: () => { m.setMonth(m.getMonth() - 1); draw(); } }, '‹'), title, $('button', { class: 'cc-btn cc-btn-ghost cc-btn-sm', onclick: () => { m.setMonth(m.getMonth() + 1); draw(); } }, '›')),
    $('p', { class: 'ed-muted', text: 'Published and scheduled articles by date. Unscheduled drafts and reviews are listed below.' }), grid,
    $('h3', { class: 'cc-sec-h', text: 'Not yet scheduled' }),
    $('div', { class: 'jn-list' }, D.posts.filter(p => p.status === 'draft' || p.status === 'review').map(p => $('a', { class: 'jn-item', href: `#journal/edit:${p.id}` }, pill(p.status), $('b', { text: p.title })))));
  draw();
}

/* ───────── checks (SEO, structure, trust) ───────── */
function knownPaths(self) {
  const s = new Set(STATIC_PATHS);
  D.posts.forEach(p => { if (p.status === 'published' || p.id === self) s.add(pathOf(p)); });
  D.cats.forEach(c => { s.add(`/blog/category/${c.slug}`); if (c.occasion) s.add(`/occasions/${c.occasion}`); });
  D.designs.forEach(id => { s.add(`/invitations/${id}`); s.add(`/preview/${id}`); });
  ['wedding', 'birthday', 'housewarming', 'puja', 'baby'].forEach(o => { s.add(`/occasions/${o}`); s.add(`/create/${o}`); });
  D.authors.forEach(a => s.add(`/blog/author/${a.slug}`));
  return s;
}
function checks(p, r) {
  const out = [], add = (ok, text, level = ok ? 'ok' : 'warn') => out.push({ ok, text, level });
  const seoT = p.seo_title || `${p.title} · NYOTLY Journal`, desc = p.meta_description || p.dek || '';
  add(seoT.length >= 30 && seoT.length <= 65, `Search title ${seoT.length} characters (aim for 30–65).`);
  add(desc.length >= 70 && desc.length <= 160, desc ? `Description ${desc.length} characters (aim for 70–160).` : 'Description missing.', desc ? undefined : 'bad');
  add(/^[a-z0-9][a-z0-9-]{2,100}$/.test(p.slug || ''), p.slug ? `Address: /blog/${p.slug}` : 'Address (slug) missing.', p.slug ? undefined : 'bad');
  const dup = D.posts.find(x => x.id !== p.id && x.slug === p.slug && x.lang === p.lang);
  if (dup) add(false, `Another article already uses this address: “${dup.title}”.`, 'bad');
  const sameTitle = D.posts.find(x => x.id !== p.id && x.title.trim().toLowerCase() === (p.title || '').trim().toLowerCase());
  if (sameTitle) add(false, 'Another article has the same title — choose a distinct angle.', 'bad');
  add(!!p.category, p.category ? 'Category set.' : 'Choose a category.');
  add(!!p.author_id, p.author_id ? 'Author set.' : 'Choose an author.', p.author_id ? undefined : 'bad');
  if (p.ai_assisted) add(!!p.reviewer_id, p.reviewer_id ? 'AI-assisted: a reviewer is recorded.' : 'AI-assisted: a person must review it (set Reviewed by) before publishing.', p.reviewer_id ? undefined : 'bad');
  add(/class="jr-answer"/.test(r.html), r.html.includes('jr-answer') ? 'Has a short answer near the top.' : 'Add a :::answer block near the top (clear answer for readers and answer engines).');
  add(r.toc.length >= 2, `${r.toc.length} section headings.`);
  add(r.words >= 300, `${num(r.words)} words · ${readingMinutes(r.words)} min read.`);
  if (p.hero_image) add(!!(p.hero_alt || '').trim(), p.hero_alt ? 'Main image has alt text.' : 'Main image needs alt text.', p.hero_alt ? undefined : 'bad');
  else add(true, 'No main image — the category ornament is shown instead.');
  const known = knownPaths(p.id), internal = r.links.filter(l => l.startsWith('/')), broken = internal.filter(l => !known.has(l.split(/[?#]/)[0].replace(/\/$/, '') || '/'));
  add(internal.length >= 2, `${internal.length} internal link${internal.length === 1 ? '' : 's'} to NYOTLY pages.`);
  if (broken.length) add(false, `Links that may not exist: ${[...new Set(broken)].join(', ')}`, 'bad');
  const ext = r.links.filter(l => /^https:/.test(l) && !l.startsWith(SITE));
  add(true, ext.length ? `${ext.length} external reference${ext.length === 1 ? '' : 's'}.` : 'No external references — add sources for any factual, cultural or legal claim.', ext.length ? 'ok' : 'info');
  const ldOk = p.title && p.author_id && (p.published_at || p.publish_at || p.status !== 'published');
  add(!!ldOk, ldOk ? 'Structured data (BlogPosting + Breadcrumb): ready.' : 'Structured data incomplete (title, author, date).');
  if (p.canonical_url && p.canonical_url !== SITE + pathOf(p)) add(false, `Canonical points elsewhere (${p.canonical_url}) — this page will not be listed in the sitemap.`, 'info');
  if (p.noindex) add(false, 'Hidden from search (noindex) — it will not appear on the Journal.', 'info');
  return out;
}

/* ───────── images: resized and converted to WebP in the browser, then uploaded to the journal-media bucket ───────── */
async function uploadImage(file, maxW = 1600) {
  if (!/^image\/(jpeg|png|webp|avif)$/.test(file.type)) throw new Error('Please choose a JPEG, PNG or WebP image.');
  if (file.size > 15e6) throw new Error('That image is too large (15 MB max before resizing).');
  const bmp = await createImageBitmap(file);
  const s = Math.min(1, maxW / bmp.width), c = document.createElement('canvas');
  c.width = Math.round(bmp.width * s); c.height = Math.round(bmp.height * s);
  c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height);
  const blob = await new Promise(r => c.toBlob(r, 'image/webp', .84));
  const name = `${new Date().toISOString().slice(0, 7)}/${crypto.randomUUID()}.webp`;
  const r = await fetch(`${U}/storage/v1/object/journal-media/${name}`, { method: 'POST', headers: { apikey: PK, Authorization: `Bearer ${session.access_token}`, 'Content-Type': 'image/webp', 'x-upsert': 'false' }, body: blob });
  if (!r.ok) throw new Error('Upload failed. Please try again.');
  return `${U}/storage/v1/object/public/journal-media/${name}`;
}

/* ───────── editor ───────── */
const TOOLS = [
  ['H2', '\n## Section heading\n'], ['H3', '\n### Sub-heading\n'], ['B', '**bold**'], ['Link', '[text](/occasions/wedding)'], ['List', '\n- First\n- Second\n'], ['Checklist', '\n- [ ] Task\n- [ ] Task\n'],
  ['Table', '\n| | Option A | Option B |\n|---|---|---|\n| Row | … | … |\n'], ['Answer', '\n:::answer\nOne or two sentences that answer the question directly.\n:::\n'], ['Tip', '\n:::tip\nA practical tip.\n:::\n'],
  ['Wording', '\n:::wording Formal invitation\nWith the blessings of …\n:::\n'], ['FAQ', '\n:::faq\nQ: A common question?\nA: A clear answer.\n:::\n'], ['Sources', '\n:::sources\n- [Source title](https://…) — what it supports\n:::\n'], ['Designs', '\n::designs wedding\n']];

function editor(view, id) {
  const orig = id ? D.posts.find(p => p.id === id) : null;
  if (id && !orig) { view.replaceChildren($('p', { class: 'cc-error', text: 'Article not found.' })); return; }
  const team = D.authors.find(a => a.slug === 'nyotly-editorial');
  const p = orig ? structuredClone(orig) : { title: '', slug: '', lang: 'en', status: 'draft', dek: '', body: '', category: null, tags: [], author_id: team?.id || null, reviewer_id: null, ai_assisted: false, seo_title: '', meta_description: '', canonical_url: '', hero_image: '', hero_alt: '', og_image: '', related_slugs: [], related_designs: [], supersedes: '', featured: false, noindex: false, publish_at: null, updated_display: null, editor_notes: '', translation_of: null };
  let slugTouched = !!orig, dirty = false;
  const right = $('div', { class: 'jn-right' }), checksBox = $('ul', { class: 'jn-checks' });
  const field = (label, el, help) => $('label', { class: 'ed-field' }, $('span', { text: label }), el, help ? $('small', { class: 'ed-help', text: help }) : null);
  const counter = (el, lo, hi) => { const c = $('small', { class: 'jn-count' }); const f = () => { const n = el.value.length; c.textContent = `${n} / ${hi}`; c.className = `jn-count ${n && (n < lo || n > hi) ? 'is-warn' : ''}`; }; el.addEventListener('input', f); f(); return c; };
  const inp = (k, attrs = {}) => { const el = $(attrs.rows ? 'textarea' : 'input', { ...attrs, value: Array.isArray(p[k]) ? p[k].join(', ') : (p[k] ?? '') }); el.addEventListener('input', () => { p[k] = Array.isArray(p[k]) ? el.value.split(',').map(s => s.trim()).filter(Boolean) : el.value; dirty = true; refresh(); }); return el; };
  const sel = (k, opts, empty) => { const el = $('select', {}, empty ? $('option', { value: '', text: empty }) : null, opts.map(([v, l]) => $('option', { value: v, text: l }))); el.value = p[k] ?? ''; el.addEventListener('change', () => { p[k] = el.value || null; dirty = true; refresh(); }); return el; };
  const chk = (k, label) => $('label', { class: 'ed-switch' }, $('input', { type: 'checkbox', checked: !!p[k], onchange: e => { p[k] = e.target.checked; dirty = true; refresh(); } }), $('span', { class: 'ed-switch-ui', 'aria-hidden': 'true' }), $('span', { text: label }));

  const title = inp('title', { maxlength: '160', placeholder: 'A clear, specific title' });
  const slug = inp('slug', { maxlength: '100', placeholder: 'auto-from-title' });
  title.addEventListener('input', () => { if (!slugTouched) { p.slug = slugify(title.value).replace(/[^a-z0-9-]/g, '').slice(0, 90); slug.value = p.slug; refresh(); } });
  slug.addEventListener('input', () => { slugTouched = true; slug.value = slug.value.toLowerCase().replace(/[^a-z0-9-]/g, '-'); p.slug = slug.value; });
  const body = inp('body', { rows: '24', class: 'jn-body', spellcheck: 'true', placeholder: 'Write the article. Use the toolbar for headings, the short answer, wording cards, FAQs and sources.' });
  const toolbar = $('div', { class: 'jn-tools', role: 'toolbar', 'aria-label': 'Formatting' }, TOOLS.map(([l, snip]) => $('button', { type: 'button', onclick: () => {
    const s = body.selectionStart, e = body.selectionEnd, sel = body.value.slice(s, e);
    let text = snip; if (sel && l === 'B') text = `**${sel}**`; else if (sel && l === 'Link') text = `[${sel}](/)`;
    body.setRangeText(text, s, e, 'end'); body.dispatchEvent(new Event('input')); body.focus(); } }, l)));
  const seoT = inp('seo_title', { maxlength: '90', placeholder: 'Defaults to “Title · NYOTLY Journal”' }), desc = inp('meta_description', { rows: '3', maxlength: '200', placeholder: 'Defaults to the summary' });
  const dek = inp('dek', { rows: '2', maxlength: '400', placeholder: 'One or two sentences under the title' });
  const pubAt = $('input', { type: 'datetime-local', value: p.publish_at ? new Date(Date.parse(p.publish_at) + 5.5 * 3600e3).toISOString().slice(0, 16) : '' });
  pubAt.addEventListener('input', () => { p.publish_at = pubAt.value ? new Date(pubAt.value + ':00+05:30').toISOString() : null; dirty = true; refresh(); });
  const imgField = (k, altK) => {
    const prev = $('img', { class: 'jn-img', alt: '', hidden: !p[k], src: p[k] || '' });
    const up = $('input', { type: 'file', accept: 'image/jpeg,image/png,image/webp', onchange: async e => { const f = e.target.files[0]; if (!f) return; try { toast('Uploading…'); p[k] = await uploadImage(f); prev.src = p[k]; prev.hidden = false; dirty = true; refresh(); toast('Image uploaded'); } catch (x) { toast(x.message, true); } } });
    return $('div', { class: 'jn-imgf' }, prev, up, p[k] ? $('button', { type: 'button', class: 'cc-btn cc-btn-ghost cc-btn-sm', onclick: () => { p[k] = ''; prev.hidden = true; dirty = true; refresh(); } }, 'Remove') : null,
      altK ? field('Alt text (describe the image)', inp(altK, { maxlength: '250' })) : null);
  };
  const authors = D.authors.map(a => [a.id, a.name]);

  const save = async (status, extra = {}) => {
    const r = render(p.body), list = checks(p, r), bad = list.filter(c => c.level === 'bad');
    const next = status || p.status;
    if (!p.title.trim() || !p.slug) return toast('A title and address are needed.', true);
    if (['published', 'scheduled'].includes(next) && bad.length) return toast(`Fix before publishing: ${bad[0].text}`, true);
    if (next === 'scheduled' && !(p.publish_at && Date.parse(p.publish_at) > Date.now())) return toast('Choose a future publish date and time first.', true);
    if (next === 'published' && p.status !== 'published' && !confirm(`Publish “${p.title}” now? It becomes public on the Journal within about 5 minutes.`)) return;
    const row = { title: p.title.trim(), slug: p.slug, lang: p.lang, status: next, dek: p.dek || null, body: p.body, category: p.category || null, tags: p.tags, author_id: p.author_id || null, reviewer_id: p.reviewer_id || null,
      ai_assisted: !!p.ai_assisted, seo_title: p.seo_title || null, meta_description: p.meta_description || null, canonical_url: p.canonical_url || null, hero_image: p.hero_image || null, hero_alt: p.hero_alt || null,
      og_image: p.og_image || null, related_slugs: p.related_slugs, related_designs: p.related_designs, supersedes: p.supersedes || null, featured: !!p.featured, noindex: !!p.noindex,
      publish_at: p.publish_at || null, updated_display: p.updated_display || null, editor_notes: p.editor_notes || null, translation_of: p.translation_of || null, ...extra };
    try {
      const out = orig || p.id ? await write(`journal_posts?id=eq.${p.id}`, 'PATCH', row) : await write('journal_posts', 'POST', row);
      Object.assign(p, out[0]); dirty = false;
      toast({ draft: 'Saved as draft', review: 'Sent to review', scheduled: 'Scheduled', published: 'Published', archived: 'Archived' }[next] || 'Saved');
      if (!orig) { location.hash = `#journal/edit:${p.id}`; return; }
      Object.assign(orig, out[0]); editor(view, p.id);
    } catch (e) { toast(/duplicate|unique/i.test(e.message) ? 'That address is already used by another article.' : e.message, true); }
  };
  const del = async () => {
    if (p.status === 'published') return toast('Unpublish or archive it first.', true);
    const typed = prompt(`Delete “${p.title}” permanently? This cannot be undone. Type DELETE to confirm.`);
    if (typed !== 'DELETE') return;
    try { await rest(`journal_posts?id=eq.${p.id}`, { method: 'DELETE' }); toast('Deleted'); location.hash = '#journal'; } catch (e) { toast(e.message, true); }
  };

  const actions = () => {
    const b = (label, fn, cls = 'cc-btn-ghost') => $('button', { type: 'button', class: `cc-btn ${cls} cc-btn-sm`, onclick: fn }, label);
    const s = p.status;
    return $('div', { class: 'jn-actions' },
      b('Save', () => save()),
      s === 'draft' ? b('Send to review', () => save('review')) : null,
      ['draft', 'review'].includes(s) ? b('Schedule', () => save('scheduled')) : null,
      s !== 'published' ? b('Publish', () => save('published'), 'cc-btn-gold') : b('Unpublish', () => save('draft')),
      s === 'published' ? b('Mark genuinely updated today', () => save(null, { updated_display: new Date().toISOString() })) : null,
      s !== 'archived' && p.id ? b('Archive', () => save('archived')) : null,
      p.id && s !== 'published' ? b('Delete…', del) : null);
  };

  let tab = 'preview';
  function refresh() {
    const r = render(p.body);
    checksBox.replaceChildren(...checks(p, r).map(c => $('li', { class: `jn-ck jn-ck-${c.level}`, text: c.text })));
    if (tab === 'preview') {
      const doc = `<!doctype html><html lang="${p.lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="/site.css"><link rel="stylesheet" href="/journal.css"><style>body{background:#FBF7F0;padding:0 16px}</style></head><body><main class="jr-main"><article class="jr-article"><header class="jr-head"><p class="jr-kicker">${(D.cats.find(c => c.slug === p.category)?.name || 'Journal').replace(/</g, '&lt;')}</p><h1 class="jr-h1">${(p.title || 'Untitled').replace(/</g, '&lt;')}</h1>${p.dek ? `<p class="jr-dek">${p.dek.replace(/</g, '&lt;')}</p>` : ''}<p class="jr-dates">Preview · ${readingMinutes(r.words)} min read</p></header>${p.hero_image ? `<figure class="jr-hero"><img class="jr-img" src="${p.hero_image.replace(/"/g, '')}" alt=""></figure>` : ''}<div class="jr-wrap"><div class="jr-body">${r.html}</div></div></article></main></body></html>`;
      const fr = right.querySelector('iframe'); if (fr) fr.srcdoc = doc;
    } else if (tab === 'seo') {
      const seoTitle = p.seo_title || `${p.title} · NYOTLY Journal`, d = p.meta_description || p.dek || '';
      right.querySelector('.jn-serp').replaceChildren($('small', { text: `nyotly.com › blog › ${p.slug || '…'}` }), $('b', { text: seoTitle.length > 62 ? seoTitle.slice(0, 60) + '…' : seoTitle }), $('p', { text: d.length > 158 ? d.slice(0, 156) + '…' : d || 'No description yet.' }));
      const img = p.og_image || p.hero_image || '/img/about/about-og.jpg';
      right.querySelector('.jn-social').replaceChildren($('img', { src: img, alt: '' }), $('div', {}, $('small', { text: 'NYOTLY.COM' }), $('b', { text: p.seo_title || p.title || 'Untitled' }), $('p', { text: d })));
    }
  }
  const tabs = $('div', { class: 'jn-tabs' }, [['preview', 'Preview'], ['seo', 'Search & social'], ['checks', 'Checks']].map(([k, l]) =>
    $('button', { type: 'button', class: 'jn-tab', 'aria-selected': String(k === tab), onclick: e => { tab = k; tabs.querySelectorAll('button').forEach(x => x.setAttribute('aria-selected', String(x === e.target))); paneFor(); } }, l)));
  const paneFor = () => {
    right.replaceChildren(tab === 'preview' ? $('iframe', { class: 'jn-preview', title: 'Article preview', sandbox: 'allow-same-origin' })
      : tab === 'seo' ? $('div', {}, $('p', { class: 'cc-eyebrow', text: 'Google result (approximate)' }), $('div', { class: 'jn-serp' }), $('p', { class: 'cc-eyebrow', text: 'Shared link (WhatsApp, Facebook, X)' }), $('div', { class: 'jn-social' }))
      : checksBox);
    refresh();
  };

  view.replaceChildren(
    $('div', { class: 'jn-bar' }, $('a', { class: 'cc-btn cc-btn-ghost cc-btn-sm', href: '#journal' }, '← All articles'), pill(p.status), p.status === 'published' ? $('a', { class: 'cc-btn cc-btn-ghost cc-btn-sm', href: pathOf(p), target: '_blank', rel: 'noopener' }, 'Open live') : null),
    $('div', { class: 'jn-ed' },
      $('div', { class: 'jn-left' },
        field('Title', title), field('Address', slug, `nyotly.com${p.lang === 'en' ? '' : '/' + p.lang}/blog/${p.slug || '…'} · changing it later keeps the old address working`),
        field('Summary (shown under the title)', dek),
        $('div', { class: 'jn-grid' }, field('Category', sel('category', D.cats.map(c => [c.slug, c.name]), 'Choose…')), field('Language', sel('lang', LANGS)),
          field('Author', sel('author_id', authors, 'Choose…')), field('Reviewed by', sel('reviewer_id', authors, 'Not reviewed yet'))),
        chk('ai_assisted', 'Drafted with AI assistance (must be reviewed by a person before publishing)'),
        $('div', { class: 'ed-field' }, $('span', { class: 'ed-label', text: 'Article' }), toolbar, body, $('small', { class: 'ed-help', text: 'Format: ## heading · **bold** · [link](/path) · :::answer / :::tip / :::wording / :::faq / :::sources blocks · ::designs wedding. Raw HTML is not allowed.' })),
        $('details', { class: 'jn-more', open: true }, $('summary', { text: 'Search, sharing & images' }),
          field('Search title', seoT, 'Shown in Google. 30–65 characters.'), counter(seoT, 30, 65),
          field('Meta description', desc, '70–160 characters. Describe what the reader will learn.'), counter(desc, 70, 160),
          $('p', { class: 'ed-label', text: 'Main image (optional)' }), imgField('hero_image', 'hero_alt'),
          $('p', { class: 'ed-label', text: 'Social sharing image (optional; defaults to the main image)' }), imgField('og_image'),
          field('Canonical URL (leave empty unless this article is a copy of another page)', inp('canonical_url', { placeholder: 'https://nyotly.com/blog/…' }))),
        $('details', { class: 'jn-more' }, $('summary', { text: 'Links, publishing & notes' }),
          field('Tags (comma separated)', inp('tags', { placeholder: 'wording, hindi, rsvp' })),
          field('Related articles (addresses, comma separated)', inp('related_slugs', { placeholder: 'wedding-rsvp-guide, …' })),
          field('Related designs (design ids, comma separated)', inp('related_designs', { placeholder: D.designs.slice(0, 2).join(', ') })),
          field('Replaces an older page (e.g. /guides/…) — it redirects here once published', inp('supersedes', { placeholder: '/guides/…' })),
          field('Translation of (for Hindi and other languages)', sel('translation_of', D.posts.filter(x => x.id !== p.id && x.lang === 'en').map(x => [x.id, x.title]), 'Not a translation')),
          field('Publish at (India time, for Schedule)', pubAt),
          chk('featured', 'Feature on the Journal front page'), chk('noindex', 'Hide from search engines and the Journal (noindex)'),
          field('Private editor notes', inp('editor_notes', { rows: '3', maxlength: '4000', placeholder: 'Fact-check notes, sources to verify, review comments…' }))),
        actions()),
      $('div', { class: 'jn-side' }, tabs, right)));
  paneFor();
  addEventListener('beforeunload', e => { if (dirty) { e.preventDefault(); e.returnValue = ''; } }, { once: true });
}

/* ───────── categories, tags, authors ───────── */
function setup(view) {
  const rowForm = (fields, onSave, label = 'Add') => {
    const vals = {};
    const els = fields.map(([k, ph, req]) => { const el = $('input', { placeholder: ph, required: req, oninput: e => { vals[k] = e.target.value; } }); return el; });
    return $('form', { class: 'jn-form', onsubmit: async e => { e.preventDefault(); try { await onSave(vals); toast('Saved'); renderJournal('journal-setup', view); } catch (x) { toast(x.message, true); } } }, els, $('button', { class: 'cc-btn cc-btn-gold cc-btn-sm', type: 'submit' }, label));
  };
  view.replaceChildren(
    $('a', { class: 'cc-btn cc-btn-ghost cc-btn-sm', href: '#journal' }, '← All articles'),
    $('h2', { class: 'ed-h2', text: 'Authors' }),
    $('p', { class: 'ed-muted', text: 'Only real people (or the NYOTLY team). Add roles and experience that are true; never invent experts or qualifications.' }),
    $('div', { class: 'jn-list' }, D.authors.map(a => $('div', { class: 'jn-item' }, $('b', { text: a.name }), $('small', { text: [a.kind === 'person' ? 'Person' : 'Team', a.role, `/blog/author/${a.slug}`].filter(Boolean).join(' · ') }), a.bio ? $('small', { text: a.bio }) : null,
      $('button', { type: 'button', class: 'cc-btn cc-btn-ghost cc-btn-sm', onclick: async () => {
        const role = prompt('Role (true, e.g. “Co-founder, NYOTLY”)', a.role || ''); if (role == null) return;
        const bio = prompt('Short biography (real experience only)', a.bio || ''); if (bio == null) return;
        try { await write(`journal_authors?id=eq.${a.id}`, 'PATCH', { role: role || null, bio: bio || null }); toast('Saved'); renderJournal('journal-setup', view); } catch (x) { toast(x.message, true); } } }, 'Edit')))),
    rowForm([['name', 'Full name', true], ['role', 'Role (optional)'], ['bio', 'Short bio (optional)']], v => write('journal_authors', 'POST', { name: v.name, slug: slugify(v.name).replace(/[^a-z0-9-]/g, ''), kind: 'person', role: v.role || null, bio: v.bio || null }), 'Add author'),
    $('h2', { class: 'ed-h2', text: 'Categories' }),
    $('div', { class: 'jn-list' }, D.cats.map(c => $('div', { class: 'jn-item' }, $('b', { text: c.name }), $('small', { text: `/blog/category/${c.slug} · ${D.posts.filter(p => p.category === c.slug).length} articles` }), c.description ? $('small', { text: c.description }) : null))),
    rowForm([['name', 'Category name', true], ['description', 'Description']], v => write('journal_categories', 'POST', { name: v.name, slug: slugify(v.name).replace(/[^a-z0-9-]/g, ''), description: v.description || null, sort: 200 }), 'Add category'),
    $('h2', { class: 'ed-h2', text: 'Tags' }),
    $('p', { class: 'ed-muted', text: [...new Set(D.posts.flatMap(p => p.tags))].sort().join(' · ') || 'No tags used yet.' }));
}

/* ───────── performance ───────── */
async function performance(view) {
  let days = 28;
  const box = $('div');
  const draw = async () => {
    box.replaceChildren($('p', { class: 'cc-hint', text: 'Loading…' }));
    const to = new Date(), from = new Date(Date.now() - days * 864e5);
    let d; try { d = await rpc('admin_journal_performance', { p_from: from.toISOString(), p_to: to.toISOString() }); } catch (e) { box.replaceChildren($('p', { class: 'cc-error', text: e.message })); return; }
    const titleOf = path => D.posts.find(p => pathOf(p) === path)?.title || path;
    const rows = (d.articles || []).filter(a => /^\/(?:[a-z]{2,3}\/)?blog\/[a-z0-9-]+$/.test(a.path) && !a.path.startsWith('/blog/category') && !a.path.startsWith('/blog/author'));
    const total = rows.reduce((s, a) => s + a.views, 0);
    const old = D.posts.filter(p => p.status === 'published' && Date.now() - Date.parse(p.updated_display || p.published_at) > 180 * 864e5);
    const declining = rows.filter(a => a.prev_views >= 20 && a.views < a.prev_views * .7);
    const tbl = (list, cols) => list.length ? $('div', { class: 'jn-table' }, $('table', {}, $('thead', {}, $('tr', {}, cols.map(c => $('th', { text: c[0] })))), $('tbody', {}, list.map(a => $('tr', {}, cols.map(c => $('td', { text: c[1](a) }))))))) : $('p', { class: 'ed-muted', text: 'Nothing to show for this period yet.' });
    box.replaceChildren(
      $('div', { class: 'cc-stats' },
        $('article', { class: 'cc-stat' }, $('span', { class: 'cc-stat-l', text: 'Article views' }), $('b', { class: 'cc-stat-n', text: num(total) })),
        $('article', { class: 'cc-stat' }, $('span', { class: 'cc-stat-l', text: 'From search engines' }), $('b', { class: 'cc-stat-n', text: num(rows.reduce((s, a) => s + a.organic, 0)) })),
        $('article', { class: 'cc-stat' }, $('span', { class: 'cc-stat-l', text: 'Clicks to designs' }), $('b', { class: 'cc-stat-n', text: num(rows.reduce((s, a) => s + a.cta, 0)) })),
        $('article', { class: 'cc-stat' }, $('span', { class: 'cc-stat-l', text: 'Checkouts started after landing on an article' }), $('b', { class: 'cc-stat-n', text: num(rows.reduce((s, a) => s + a.checkouts, 0)) }))),
      $('h3', { class: 'cc-sec-h', text: 'Articles' }),
      tbl(rows, [['Article', a => titleOf(a.path)], ['Views', a => num(a.views)], ['Visitors', a => num(a.visitors)], ['Search', a => num(a.organic)], ['Referral', a => num(a.referral)], ['Avg. time', a => a.engaged_ms ? `${Math.round(a.engaged_ms / 1000)}s` : '—'], ['Read 75%+', a => num(a.read_75)], ['To designs', a => num(a.cta)], ['Checkouts', a => num(a.checkouts)], ['vs previous', a => a.prev_views ? `${a.views >= a.prev_views ? '+' : ''}${Math.round((a.views / a.prev_views - 1) * 100)}%` : 'new']]),
      $('h3', { class: 'cc-sec-h', text: 'Declining (30%+ fewer views than the previous period, from at least 20)' }), tbl(declining, [['Article', a => titleOf(a.path)], ['Now', a => num(a.views)], ['Before', a => num(a.prev_views)]]),
      $('h3', { class: 'cc-sec-h', text: 'Due for a review (published or last updated over 6 months ago)' }), old.length ? $('div', { class: 'jn-list' }, old.map(p => $('a', { class: 'jn-item', href: `#journal/edit:${p.id}` }, $('b', { text: p.title }), $('small', { text: `last ${when(p.updated_display || p.published_at)}` })))) : $('p', { class: 'ed-muted', text: 'None.' }),
      $('h3', { class: 'cc-sec-h', text: 'Google Search Console' }),
      $('p', { class: 'ed-muted', text: 'Not connected. Search rankings, impressions and search terms are not available here, so none are shown. They can be seen in Google Search Console directly; connecting it to this dashboard needs Google API access to be set up.' }),
      $('p', { class: 'ed-muted', text: '“Checkouts” counts visits that started on an article and later began a checkout in the same visit — a guide, not proof that the article caused the purchase. Visits from admin browsers are excluded.' }));
  };
  view.replaceChildren($('div', { class: 'jn-bar' }, $('a', { class: 'cc-btn cc-btn-ghost cc-btn-sm', href: '#journal' }, '← Articles'),
    $('select', { onchange: e => { days = Number(e.target.value); draw(); } }, [[7, 'Last 7 days'], [28, 'Last 28 days'], [90, 'Last 90 days']].map(([v, l]) => $('option', { value: v, text: l, selected: v === 28 })))), box);
  draw();
}
