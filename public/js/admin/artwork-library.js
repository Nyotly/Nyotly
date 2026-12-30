// Nyota HQ · Artwork libraries (wedding, birthday, housewarming): find a piece, look at it closely, copy its ID or file location. Read only.
import { $, toast } from './core.js';
const STEP = 60, label = k => k.replace(/-/g, ' ').replace(/^./, c => c.toUpperCase());
const ST = { ready: 'Ready', draft: 'Draft', concept: 'Concept only', regenerate: 'To be redrawn' };
const KINDS = {
  wedding: { name: 'Wedding', folder: 'nyotly-wedding', hint: 'haldi, lotus, palace, groom…', miss: 'haldi, lotus or palace', kept: 'pieces with an unofficial “N”' },
  birthday: { name: 'Birthday', folder: 'nyotly-birthday', hint: 'cake, balloon, princess, 50th…', miss: 'cake, balloon or princess', kept: 'pieces with painted-in words, fixed numbers or a film character’s emblem' },
  housewarming: { name: 'Housewarming', folder: 'nyotly-housewarming', hint: 'key, lamp, toran, family…', miss: 'key, lamp or toran', kept: '' },
};
export async function artworkLibrary(p, kind = 'wedding', old) {
  const K = KINDS[kind], box = $('section', { class: 'ed-item wl' }); if (old) old.replaceWith(box); else p.append(box);
  box.append($('h3', { text: `${K.name} artwork library` }), $('div', { class: 'wl-kinds', role: 'group', 'aria-label': 'Which library' }, Object.entries(KINDS).map(([k, v]) => $('button', { class: 'ed-btn', type: 'button', 'aria-pressed': String(k === kind), onclick: () => { if (k !== kind) artworkLibrary(p, k, box); } }, v.name))),
    $('p', { class: 'ed-muted', text: `Every ${kind} picture we own, ready to reuse in any invitation. Search here before asking for new artwork.` }));
  let m; try { m = await (await fetch(`/assets/${K.folder}/asset-manifest.json`)).json(); } catch { box.append($('p', { class: 'ed-muted', text: 'The catalogue could not be loaded. Please refresh the page.' })); return; }
  let q = '', cat = 'all', bg = 'all', st = 'ready', shown = STEP, list = [];
  const copy = async (t, what) => { try { await navigator.clipboard.writeText(t); toast(`${what} copied`); } catch { toast('Copy did not work. Please select the text and copy it.', true); } };
  const count = $('p', { class: 'ed-muted', role: 'status' }), grid = $('div', { class: 'lib-grid' }), more = $('button', { class: 'ed-btn', type: 'button', onclick: () => { shown += STEP; paint(); } }, 'Show more');
  const dlg = $('dialog', { class: 'wl-dlg', 'aria-label': 'Artwork preview' }); dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  const open = a => { const stage = $('div', { class: 'wl-stage' }, $('img', { src: a.webPath, alt: a.name }));
    const row = (k, v) => v ? [$('dt', { text: k }), $('dd', { text: v })] : [];
    dlg.replaceChildren($('button', { class: 'wl-x', type: 'button', 'aria-label': 'Close', onclick: () => dlg.close() }, '×'), stage,
      $('div', { class: 'wl-bgs', role: 'group', 'aria-label': 'Preview background' }, [['', 'Chequered'], ['is-ivory', 'Ivory'], ['is-maroon', 'Maroon'], ['is-green', 'Green']].map(([c, t]) => $('button', { type: 'button', onclick: () => { stage.className = `wl-stage ${c}`; } }, t))),
      $('h4', { text: a.name }), $('dl', {}, row('ID', a.id), row('Category', label(a.category)), row('Size', `${a.width} × ${a.height} px, ${a.transparent ? 'transparent' : 'with background'}`), row('Crisp up to', `${a.sharpUpTo.width} × ${a.sharpUpTo.height} on a phone screen`), row('File', a.path), row('Good for', (a.recommendedUsage || []).join(', ').replace(/-/g, ' ')), row('Can be animated', a.animationReady == null ? '' : a.animationReady ? 'Yes' : 'No'), row('Character', a.character), row('Status', ST[a.status]), row('Source', a.source), row('Note', a.notes)),
      $('div', { class: 'wl-acts' }, $('button', { class: 'ed-btn', type: 'button', onclick: () => copy(a.id, 'ID') }, 'Copy ID'), $('button', { class: 'ed-btn', type: 'button', onclick: () => copy(a.path, 'File location') }, 'Copy file location'), $('a', { class: 'ed-btn', href: a.path, target: '_blank', rel: 'noopener' }, 'Open file')));
    dlg.showModal(); };
  const paint = () => { count.textContent = `${list.length} of ${m.assets.length} pieces`; more.hidden = shown >= list.length;
    grid.replaceChildren(...list.slice(0, shown).map(a => $('figure', { class: `lib-item${a.transparent ? ' is-alpha' : ''}` }, $('button', { type: 'button', class: 'wl-open', 'aria-label': `Preview ${a.name}`, onclick: () => open(a) }, $('img', { src: a.webPath, alt: '', loading: 'lazy', decoding: 'async' })),
      $('figcaption', {}, $('b', { text: a.name }), $('small', { text: label(a.category) }), $('small', { text: `${a.width}×${a.height} · ${a.transparent ? 'transparent' : 'with background'}` }), $('small', { class: 'wl-path', text: a.path }), a.status === 'ready' ? null : $('span', { class: 'lib-st', text: ST[a.status] })))));
    if (!list.length) grid.append($('p', { class: 'ed-muted', text: `Nothing matches. Try one word, such as ${K.miss}.` })); };
  const run = () => { const w = q.split(/\s+/).filter(Boolean); shown = STEP;
    list = m.assets.filter(a => (cat === 'all' || a.category === cat) && (bg === 'all' || a.transparent === (bg === 'yes')) && (st === 'all' || a.status === st) && w.every(x => `${a.id} ${a.name} ${a.tags.join(' ')} ${a.collection || ''} ${(a.recommendedUsage || []).join(' ')}`.toLowerCase().includes(x))); paint(); };
  const sel = (name, opts, on) => $('select', { 'aria-label': name, onchange: e => { on(e.target.value); run(); } }, opts.map(([v, t]) => $('option', { value: v, text: t })));
  box.append($('div', { class: 'lib-bar' }, $('input', { type: 'search', 'aria-label': `Search ${kind} artwork`, placeholder: `Search: ${K.hint}`, oninput: e => { q = e.target.value.trim().toLowerCase(); run(); } }),
    sel('Category', [['all', 'All categories'], ...m.categories.map(c => [c.key, `${label(c.key)} (${c.count})`])], v => { cat = v; }), sel('Background', [['all', 'Any background'], ['yes', 'Transparent'], ['no', 'With background']], v => { bg = v; }), sel('Status', [['ready', 'Ready to use'], ['all', 'Any status'], ['draft', 'Draft'], ['concept', 'Concept only'], ['regenerate', 'To be redrawn']], v => { st = v; })), count, grid, more, dlg,
    $('p', { class: 'ed-muted', text: `${m.referenceSheets.length} original sheets${m.referencePieces.length ? ` and ${m.referencePieces.length} ${K.kept}` : ''} are kept safely in the project for reference and are not offered here.` }));
  run();
}
