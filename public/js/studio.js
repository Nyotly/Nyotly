// /create — the NYOTLY Studio: a guided start for a NEW invitation (separate from Explore, which is for browsing).
//   /create            → 1 · what are you celebrating? (the five launch occasions)
//   /create/<occasion> → 2 · choose a design (only that occasion's published designs)
//   Choose             → 3 · the existing guided builder with the design loaded (/build#new=<design id>)
// Occasion names come from the live catalogue (/api/catalogue); designs, prices and availability from catalogue.js.
// Nothing here is duplicated product data. Browser back/forward work between the screens (history.pushState).
import { h, icon, toast } from './site.js';
import { occasions, designs, shortName, inCategory } from '/engine/catalogue.js';
import { openCreate } from './create.js';

const $ = id => document.getElementById(id);
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const LAUNCH = ['wedding', 'birthday', 'housewarming', 'puja', 'baby', 'festivals', 'education', 'corporate', 'parties', 'entertainment', 'achievements', 'community', 'seasonal', 'religions-international', 'personal', 'christmas', 'new-years-eve'];     // display order of the categories
const MOTIF = new Set(Object.keys(shortName));
const OPENING = { envelope: 'Envelope opening', flaps: 'Envelope opening', door: 'Door opening', glitter: 'Scratch-glitter opening', curtain: 'Curtain opening', tree: 'Light-the-tree opening', ribbon: 'Untie-the-ribbon opening', bauble: 'Bauble opening', clock: 'Midnight clock opening', chandelier: 'Chandelier opening', fireworks: 'Fireworks opening', wish: 'Blow-out-the-candles opening', key: 'Turn-the-key opening', petals: 'Petal-offering opening', bangles: 'Stacking-bangles opening', steps: 'Little-footsteps opening', ghanti: 'Temple-bell opening', blueprint: 'Draw-the-house opening', sky: 'Sky-lantern opening', lori: 'Rock-the-cradle opening' };

/* designs grouped by occasion category (catalogue keys → categories, e.g. baby-shower → baby) */
const live = designs.filter(d => d.status === 'available');
const byCat = cat => live.filter(d => inCategory(d, cat));
const cats = LAUNCH.filter(c => occasions.some(o => o.category === c) && (MOTIF.has(c) || byCat(c).length));      // only categories that are active on the site

let names = {};                                                               // category → official name (from the catalogue API)
const nameOf = c => names[c] || occasions.find(o => o.category === c)?.label || c;
const from = list => { const p = list.map(d => d.price).filter(Boolean); return p.length ? Math.min(...p) : null; };
const rupee = n => `₹${Number(n).toLocaleString('en-IN')}`;

/* ── progress ── */
function progress(step) {
  $('cs-steps').querySelectorAll('li').forEach(li => {
    const s = Number(li.dataset.s);
    li.classList.toggle('is-done', s < step); li.classList.toggle('is-now', s === step);
    if (s === step) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current');
  });
}

/* ── screen 1 · occasions ── */
function artFor(cat, list) {
  if (!list.length) return h('span', { class: 'cs-art cs-art-solo' }, h('img', { src: `/img/occasions/invite-${cat}-400.webp`, alt: '', width: '400', height: '587', loading: 'lazy', decoding: 'async' }));
  return h('span', { class: `cs-art cs-art-${Math.min(list.length, 3)}` },
    ...list.slice(0, 3).map((d, i) => h('span', { class: 'cs-ph', style: `--k:${i}` }, h('img', { src: `${d.phone}-400.webp`, alt: '', width: '400', height: '866', loading: i ? 'lazy' : 'eager', decoding: 'async' }))));
}
function renderOccasions() {
  // a stationery box of index cards, one per celebration; tap a card and it is drawn out of the box
  const list = $('cs-occ-list'); list.className = 'cs-box';
  const shown = cats.filter(c => byCat(c).length);   // celebrations without live designs stay hidden
  list.replaceChildren(...shown.map((c, i) => {
    const ds = byCat(c), soon = !ds.length, low = from(ds);
    const meta = soon ? 'First designs coming soon' : `${ds.length} design${ds.length > 1 ? 's' : ''}${low ? ` · from ${rupee(low)}` : ''}`;
    const inner = [
      h('span', { class: 'cs-tab', 'aria-hidden': 'true', text: String(i + 1).padStart(2, '0') }),
      h('span', { class: 'cs-card-txt' }, h('b', { class: 'cs-occ-name', text: nameOf(c) }), h('small', { class: 'cs-occ-meta', text: meta }),
        soon ? null : h('span', { class: 'cs-go', 'aria-hidden': 'true' }, 'Draw this card', icon('M5 12h13M13 6l6 6-6 6'))),
      h('img', { class: 'cs-motif', src: MOTIF.has(c) ? `/img/occasions/motif/${c}.svg` : `/img/occasions/${c}-300.webp`, alt: '', width: '96', height: '96', loading: 'lazy', decoding: 'async' }),
      artFor(c, ds)
    ];
    const li = h('li', { class: `cs-card cs-c-${c}${soon ? ' is-soon' : ''}`, style: `--i:${i};--t:${i % 5};--n:${shown.length}` });
    if (soon) li.append(h('div', { class: 'cs-occ-a', 'aria-disabled': 'true' }, ...inner));
    else li.append(h('a', { class: 'cs-occ-a', href: `/create/${c}`, 'aria-label': `${nameOf(c)} — ${meta}`, onclick: e => {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault(); list.classList.add('has-pick'); li.classList.add('is-picked');
      setTimeout(() => go(c, true), reduce ? 0 : 720);
    } }, ...inner));
    return li;
  }), h('li', { class: 'cs-lip', 'aria-hidden': 'true' }, h('span', { text: 'NYOTLY · Studio' })));
}

/* ── screen 2 · designs ── */
let io, wants = '', subNames = {};
/* a category with many occasions (Diwali, Lohri, Onam …) gets a small menu above its designs */
function pickFor(cat, all) {
  let box = $('cs-pick'); const subs = [...new Set(all.flatMap(d => d.for || []))].filter(s => subNames[s]).sort((a, b) => subNames[a].localeCompare(subNames[b]));
  if (subs.length < 3) { box?.remove(); wants = ''; return all; }
  if (!subs.includes(wants)) wants = '';
  if (!box) { box = h('label', { id: 'cs-pick', class: 'cs-pick' }); $('cs-stage').before(box); }
  box.replaceChildren(h('span', { text: 'What is it for?' }), h('select', { onchange: e => { wants = e.target.value; renderDesigns(cat); } },
    h('option', { value: '', text: 'Show all' }), ...subs.map(s => h('option', { value: s, text: subNames[s], selected: s === wants }))));
  return wants ? all.filter(d => d.for?.includes(wants)) : all;
}
function renderDesigns(cat) {
  const list = pickFor(cat, byCat(cat)), stage = $('cs-stage'), dots = $('cs-dots');
  $('cs-occ-name').textContent = nameOf(cat);
  io?.disconnect();
  if (!list.length) {
    $('cs-count').textContent = 'Our first designs for this celebration are being finished.';
    stage.replaceChildren(h('div', { class: 'wrap cs-soon' },
      h('img', { src: `/img/occasions/invite-${cat}-400.webp`, alt: '', width: '400', height: '587' }),
      h('div', {}, h('h2', { text: 'Coming soon' }), h('p', { text: 'Choose another celebration for now, or explore every design we have today.' }),
        h('div', { class: 'cs-soon-btns' }, h('a', { class: 'cs-btn cs-btn-wine', href: '/create' }, 'Choose another celebration'), h('a', { class: 'cs-btn cs-btn-ghost', href: '/invitations' }, 'Explore designs')))));
    dots.replaceChildren(); return;
  }
  $('cs-count').textContent = list.length === 1 ? 'One design, made for this celebration. Preview it, then make it yours.' : `${list.length} designs, made for this celebration. Swipe, preview, then choose.`;
  const last = (() => { try { return JSON.parse(sessionStorage.getItem('nyotly-create-last') || 'null'); } catch { return null; } })();
  stage.replaceChildren(h('ul', { class: `cs-rail${list.length === 1 ? ' is-one' : ''}`, id: 'cs-rail' }, ...list.map((d, i) => {
    const chosen = last?.id === d.id;
    return h('li', { class: `cs-d${chosen ? ' is-last' : ''}`, style: `--i:${i}`, 'data-id': d.id },
      h('figure', { class: 'cs-d-fig' },
        h('a', { class: 'cs-d-phone', href: d.previewUrl, 'aria-label': `Preview ${d.name}` },
          h('img', { src: `${d.phone}-400.webp`, srcset: `${d.phone}-400.webp 400w, ${d.phone}-800.webp 800w`, sizes: '(min-width: 900px) 260px, 62vw', alt: `${d.name} invitation — opening screen`, width: '400', height: '866', loading: i < 5 ? 'eager' : 'lazy', decoding: 'async' })),
        h('figcaption', { class: 'cs-d-cap' },
          h('span', { class: 'cs-d-avail', text: 'Available now' }),
          h('b', { class: 'cs-d-name' }, d.name, d.price ? h('span', { class: 'cs-d-price', text: rupee(d.price) }) : null),
          h('small', { class: 'cs-d-meta', text: [d.style, d.opens || OPENING[d.opening]].filter(Boolean).join(' · ') }),
          h('span', { class: 'cs-d-acts' },
            h('a', { class: 'cs-btn cs-btn-ghost', href: d.previewUrl }, 'Preview'),
            h('button', { type: 'button', class: 'cs-btn cs-btn-wine', onclick: e => choose(d, cat, e.currentTarget) }, 'Choose this design')))));
  })));
  dots.replaceChildren(...(list.length > 1 && list.length < 13 ? list.map((d, i) => h('i', { 'data-i': i })) : []));
  const rail = $('cs-rail');
  if ('IntersectionObserver' in window && list.length > 1) {
    io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { const i = [...rail.children].indexOf(en.target); dots.querySelectorAll('i').forEach((x, k) => x.classList.toggle('on', k === i)); rail.querySelectorAll('.cs-d').forEach((x, k) => x.classList.toggle('is-focus', k === i)); } }), { root: rail, threshold: .6 });
    [...rail.children].forEach(x => io.observe(x));
  }
  const back = rail.querySelector('.is-last');                                 // returning from the builder: show the design they chose
  if (back) requestAnimationFrame(() => rail.scrollTo({ left: back.offsetLeft - (rail.clientWidth - back.clientWidth) / 2, behavior: 'instant' }));
}

function choose(d, cat, btn) {
  try { sessionStorage.setItem('nyotly-create-last', JSON.stringify({ cat, id: d.id })); } catch {}
  btn.closest('.cs-d').classList.add('is-chosen'); btn.textContent = 'Opening your studio…'; btn.disabled = true;
  setTimeout(() => openCreate(d), reduce ? 0 : 320);                         // same hand-off as Buy in Explore: /build#new=<id>
}

/* ── routing ── */
function route() {
  const seg = location.pathname.replace(/\/+$/, '').split('/')[2] || '';
  const cat = cats.includes(seg) ? seg : '';
  if (seg && !cat) { history.replaceState(null, '', '/create'); }
  $('cs-occasions').hidden = !!cat; $('cs-designs').hidden = !cat;
  document.querySelectorAll('.cs-card.is-picked').forEach(x => x.classList.remove('is-picked')); $('cs-occ-list').classList.remove('has-pick');
  progress(cat ? 2 : 1);
  if (cat) { renderDesigns(cat); document.title = `Choose your ${nameOf(cat)} design · NYOTLY`; }
  else document.title = 'Create Your Invitation · NYOTLY';
  return cat;
}
function go(cat, push) {
  if (push) history.pushState(null, '', `/create/${cat}`);
  route(); window.nyTrack?.page?.(); scrollTo({ top: 0, behavior: 'instant' });
  $(cat ? 'cs-h2' : 'cs-h1').focus({ preventScroll: true });
}
addEventListener('popstate', () => { route(); window.nyTrack?.page?.(); scrollTo({ top: 0, behavior: 'instant' }); });
$('cs-back').addEventListener('click', e => { e.preventDefault(); history.pushState(null, '', '/create'); route(); scrollTo({ top: 0, behavior: 'instant' }); $('cs-h1').focus({ preventScroll: true }); });

renderOccasions(); route();
document.documentElement.classList.add('cs-ready');

/* official occasion names from the live catalogue (same source as Explore); the page works without them */
fetch('/api/catalogue').then(r => r.ok ? r.json() : null).then(j => {
  if (!j?.categories) return;
  names = Object.fromEntries(j.categories.filter(c => !c.parent).map(c => [c.slug, c.name]));
  subNames = Object.fromEntries((j.occasions || []).map(o => [o.slug, o.name]));
  renderOccasions();
  const seg = location.pathname.split('/')[2]; if (cats.includes(seg)) { renderDesigns(seg); $('cs-occ-name').textContent = nameOf(seg); document.title = `Choose your ${nameOf(seg)} design · NYOTLY`; }
}).catch(() => {});
if (!live.length) toast('Designs are loading — please refresh in a moment.');
