// NYOTLY PDF maker — the page /free-pdf-invitation. The details, the photo and the finished file stay on the visitor's own device.
import { h } from '../render.js';
import { LOOK } from '../studio/looks.js';
import { KIT, KITS, kitFor, NOTE, shift } from './kits.js';
import { coverPage, forget, pagesOf, paint, phoneOf, W } from './paint.js';
import { makePdf } from './file.js';

const KEY = 'ny_pdf2', $ = s => document.querySelector(s), root = $('#pdf'), hp = new URLSearchParams(location.search);
const SHARED = ['date', 'time', 'city', 'place', 'address', 'map', 'phone'];
const fresh = (id, from = {}) => { const k = KIT[id]; return { kit: id, look: k.looks[0], a: '', b: '', x: {}, ppl: {}, top: k.tops[0], fns: k.fns.map(([name, art, off]) => ({ name, art, off: off || 0, date: '', time: '', place: '', note: '' })), notes: {}, msg: k.msg, sign: '', photo: '', date: '', time: '', city: '', place: '', address: '', map: '', phone: '', ...Object.fromEntries(SHARED.map(f => [f, from[f] || ''])) }; };
let d; try { const old = JSON.parse(localStorage.getItem(KEY)); d = old && KIT[old.kit] ? { ...fresh(old.kit), ...old, photo: '' } : fresh(kitFor(JSON.parse(localStorage.getItem('ny_pdf'))?.occ || 'wedding').id, JSON.parse(localStorage.getItem('ny_pdf')) || {}); } catch { d = fresh('wedding'); }
const want = hp.get('occasion'); if (want && kitFor(want).id !== d.kit) d = fresh(kitFor(want).id, d);
let K = KIT[d.kit]; if (!K.looks.includes(d.look)) d.look = K.looks[0];
const keep = () => { try { const { photo, ...x } = d; localStorage.setItem(KEY, JSON.stringify(x)); } catch { /* private browsing: nothing is kept */ } };
/** Examples fill what is still empty, in the preview only. */
const ex = (v, e) => v || e, rowsEx = (have, rows) => Object.fromEntries(rows.map(([k, , e]) => [k, ex(have?.[k], e)]));
const shown = () => ({ ...d, a: ex(d.a, K.names[0][2]), b: K.names[1] ? ex(d.b, K.names[1][2]) : '', x: rowsEx(d.x, K.ask || []), ppl: rowsEx(d.ppl, K.people?.rows || []), notes: Object.fromEntries(Object.entries(K.notes).map(([k, e]) => [k, ex(d.notes[k], e)])), sign: ex(d.sign, K.sign) });

const peek = h('button', { type: 'button', class: 'pm-peek', 'aria-label': 'See the preview', onclick: () => root.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }) }, h('canvas'));
/* ───── the preview: a small stack of cards; tap or swipe to put the front card at the back ───── */
let front = 0, pages = [], busy = 0; const stack = h('div', { class: 'pm-stack', tabindex: 0, role: 'group', 'aria-roledescription': 'pages', 'aria-live': 'polite' }), dots = h('p', { class: 'pm-dots' });
const place = () => { const n = pages.length; [...stack.children].forEach((e, i) => { const p = (i - front + n) % n; e.dataset.p = Math.min(p, 3); e.style.zIndex = n - p; }); stack.setAttribute('aria-label', `Page ${front + 1} of ${n}: ${pages[front]?.name}. Tap for the next page.`); dots.replaceChildren(h('button', { type: 'button', class: 'pm-arrow', 'aria-label': 'Previous page', onclick: () => turn(-1) }, '‹'), h('span', {}, `${pages[front]?.name} · ${front + 1} of ${n}`), h('button', { type: 'button', class: 'pm-arrow', 'aria-label': 'Next page', onclick: () => turn(1) }, '›')); };
function turn(by) { const n = pages.length, out = stack.children[by > 0 ? front : (front - 1 + n) % n]; if (n < 2) return; out.classList.remove('is-out'); void out.offsetWidth; out.classList.add('is-out'); out.onanimationend = () => out.classList.remove('is-out'); front = (front + by + n) % n; place(); }
let sx = null; stack.onpointerdown = e => { sx = e.clientX; }; stack.onpointerup = e => { if (sx === null) return; const m = e.clientX - sx; sx = null; turn(m > 24 ? -1 : 1); }; stack.onkeydown = e => { const m = { ArrowRight: 1, ArrowLeft: -1, Enter: 1, ' ': 1 }[e.key]; if (m) { e.preventDefault(); turn(m); } };
async function show(to) {
  const run = ++busy; pages = pagesOf(shown()); stack.style.aspectRatio = `${W}/${pages[0].H}`; if (to !== undefined) { const i = typeof to === 'string' ? pages.findIndex(p => p.name === to) : to; front = to === 'last' ? pages.length - 1 : i < 0 ? front : i; } front = Math.min(front, pages.length - 1);
  while (stack.children.length > pages.length) stack.lastChild.remove(); while (stack.children.length < pages.length) stack.append(h('canvas', { class: 'pm-page' })); place();
  const px = Math.min(900, Math.round((stack.clientWidth || 300) * Math.min(3, devicePixelRatio || 1))); for (let i = 0; i < pages.length; i++) { const j = (front + i) % pages.length; await paint(stack.children[j], pages[j], px); if (run !== busy) return; } root.classList.add('is-ready'); const s = stack.children[front], m = peek.firstChild; m.width = 116; m.height = 116 * s.height / s.width; m.getContext('2d').drawImage(s, 0, 0, m.width, m.height);
}
let t1, t2; const change = to => { keep(); clearTimeout(t1); t1 = setTimeout(() => show(to), 140); }, renamed = to => { change(to); clearTimeout(t2); t2 = setTimeout(cards, 500); };

/* ───── designs, on the visitor's own words ───── */
const rail = h('div', { class: 'pm-rail', role: 'radiogroup', 'aria-label': 'Design' }); let eye, turnNo = 0;
function cards() {
  const mine = ++turnNo, list = K.looks.map(id => LOOK[id]), q = []; let on = false; eye?.disconnect();
  if ([...rail.children].map(x => x.dataset.id).join() !== list.map(l => l.id).join()) { rail.replaceChildren(...list.map(l => h('button', { type: 'button', role: 'radio', class: 'pm-look', 'data-id': l.id, onclick: () => { d.look = l.id; mark(); change(0); } }, h('canvas', { width: 116, height: 214 }), h('span', { text: l.n })))); rail.scrollLeft = 0; } mark();
  const next = async () => { if (on) return; on = true; while (q.length && mine === turnNo) { const b = q.shift(); await paint(b.firstChild, coverPage({ ...shown(), look: b.dataset.id }), 116 * Math.min(2, devicePixelRatio || 1)); b.classList.add('is-in'); } on = false; };
  eye = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting) { eye.unobserve(e.target); q.push(e.target); } next(); }, { root: rail, rootMargin: '0px 240px' }); [...rail.children].forEach(b => eye.observe(b));
}
const mark = () => [...rail.children].forEach(b => { const on = b.dataset.id === d.look; b.setAttribute('aria-checked', String(on)); b.tabIndex = on ? 0 : -1; });
rail.onkeydown = e => { const m = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!m) return; e.preventDefault(); const l = [...rail.children], b = l[(l.findIndex(x => x.dataset.id === d.look) + m + l.length) % l.length]; b.click(); b.focus(); };

/* ───── the form ───── */
let ids = 0; function row(label, key, o = {}, obj = d, then = change) { const id = `pm${++ids}`, i = h(o.area ? 'textarea' : 'input', { id, maxlength: o.max || 60, placeholder: o.ph || null, autocomplete: 'off', ...(o.area ? { rows: o.rows || 3 } : { type: o.type || 'text' }), ...(o.type === 'tel' ? { inputmode: 'tel' } : {}), ...(o.num ? { inputmode: 'numeric' } : {}) }); i.value = o.value ?? obj[key] ?? ''; i.oninput = () => { obj[key] = i.value; then(o.page); }; const e = o.check ? h('small', { class: 'pm-bad', hidden: true, role: 'alert' }) : ''; if (o.check) i.onblur = () => { const m = i.value.trim() && o.check(i.value.trim()); e.textContent = m || ''; e.hidden = !m; i.setAttribute('aria-invalid', String(!!m)); };
  const sug = o.chips ? h('div', { class: 'pm-sug', role: 'group', 'aria-label': `Suggestions for ${label}` }, o.chips.map(c => h('button', { type: 'button', 'aria-pressed': String((obj[key] || '') === c), onclick: () => { obj[key] = c; i.value = c; then(o.page); if (o.redraw) o.redraw(); else [...sug.children].forEach(b => b.setAttribute('aria-pressed', String(b.textContent === (c || 'None')))); } }, c || 'None'))) : '';
  return h('div', { class: `pm-f${o.half ? ' is-half' : ''}` }, h('label', { for: id }, label), i, sug, o.note ? h('small', { text: o.note }) : '', e); }
const hint = h('p', { class: 'pm-note pm-hint', text: 'The grey examples show in the preview until you type your own. Empty boxes are left out of the PDF.' });
const photo = (label, page) => h('div', { class: 'pm-f is-half' }, h('span', { class: 'pm-lab', text: label }), h('div', { class: 'pm-photo' }, h('label', { class: 'pm-up' }, d.photo ? 'Change photo' : 'Add a photo', h('input', { type: 'file', accept: 'image/*', onchange: e => { const f = e.target.files[0]; if (!f) return; if (d.photo) { forget(d.photo); URL.revokeObjectURL(d.photo); } d.photo = URL.createObjectURL(f); change(page); tab(now); } })), d.photo ? h('button', { type: 'button', class: 'pm-text', onclick: () => { d.photo = ''; change(page); tab(now); } }, 'Remove') : ''));
const pick = id => { if (id === d.kit) return; d = fresh(id, d); K = KIT[id]; front = 0; keep(); tab(0); cards(); show(0); };
const fnPage = () => K.multi ? 'Functions' : 'Programme';
const TABS = [
  ['Occasion', () => [h('div', { class: 'pm-occ pm-kits', role: 'group', 'aria-label': 'What are you celebrating?' }, KITS.map(k => h('button', { type: 'button', 'aria-pressed': String(k.id === d.kit), onclick: () => pick(k.id) }, k.n))),
    ...K.names.map(([key, label, e], i) => row(label, key, { ph: e, half: K.names.length > 1, max: 44, page: 0, chips: i === 0 && K.chipList, redraw: () => tab(0) }, d, renamed)),
    ...(K.ask || []).map(([key, label, e, chips, max]) => row(label, key, { ph: e, half: !chips, max: max || 40, num: max === 3, page: 0, chips, redraw: () => tab(0) }, d.x)),
    row('Date', 'date', { type: 'date', half: true, page: 0 }), row('Time', 'time', { type: 'time', half: true, page: 0 }), row('City', 'city', { ph: 'Jaipur', half: true, max: 40, page: 0 }),
    row('Line at the top', 'top', { max: 70, page: 0, chips: K.tops, redraw: () => tab(0) })]],
  [K.people.title, () => [hint, ...(K.people.photo ? [photo('Photo of your loved one', K.people.title)] : []), ...K.people.rows.map(([key, label, e, long]) => row(label, key, { ph: e, area: !!long, rows: 2, max: long ? 140 : 70, page: K.people.title }, d.ppl))]],
  [K.multi ? 'Functions' : 'Programme', () => { const chips = (K.chips || []).filter(n => !d.fns.some(f => f.name === n)); return [h('p', { class: 'pm-note', text: K.multi ? 'Each function gets its own drawing. Add the time and place to each.' : 'The order of the day, with a small drawing for each. Add the times.' }),
    ...d.fns.map((f, i) => h('details', { class: 'pm-fn', name: 'fn', open: i === open }, h('summary', {}, [f.name || 'Function', f.time ? ` · ${f.time}` : ''].join('')), h('div', { class: 'pm-grid' }, row('Name', 'name', { max: 40, half: true, page: fnPage() }, f),
      K.multi ? row('Date', 'date', { type: 'date', half: true, page: fnPage(), value: f.date || shift(d.date, f.off) }, f) : '', row('Time', 'time', { type: 'time', half: true, page: fnPage() }, f), row(K.multi ? 'Place' : 'Where (if different)', 'place', { max: 60, half: true, page: fnPage() }, f), row('Note (optional)', 'note', { max: 60, ph: K.multi ? 'Dress: yellow' : '', half: !K.multi, page: fnPage() }, f),
      h('div', { class: 'pm-moves' }, i ? h('button', { type: 'button', class: 'pm-text', onclick: () => { d.fns.splice(i - 1, 0, d.fns.splice(i, 1)[0]); open = i - 1; change(fnPage()); tab(2); } }, 'Move up') : '', h('button', { type: 'button', class: 'pm-text', onclick: () => { d.fns.splice(i, 1); open = -1; change(fnPage()); tab(2); } }, 'Remove'))))),
    d.fns.length < 9 ? h('div', { class: 'pm-occ pm-sug' }, [...chips, 'Another'].map(n => h('button', { type: 'button', onclick: () => { d.fns.push({ name: n === 'Another' ? '' : n, off: 0, date: '', time: '', place: '', note: '' }); open = d.fns.length - 1; change(fnPage()); tab(2); setTimeout(() => form.querySelector('details[open] input')?.focus()); } }, `+ ${n}`))) : '']; }],
  ['Venue & notes', () => [row(K.where || 'Venue', 'place', { ph: K.id === 'griha-pravesh' ? 'Flat 402, Shanti Kunj' : 'Lotus Garden', max: 60, half: true, page: 'last' }), row(K.reply ? 'WhatsApp number for replies' : 'Contact number', 'phone', { type: 'tel', ph: '98765 43210', max: 16, half: true, page: 'last', check: v => phoneOf(v) ? '' : 'Please check this number.' }), row('Address', 'address', { max: 120, page: 'last' }), row('Google Maps link (optional)', 'map', { ph: 'https://maps.app.goo.gl/…', max: 400, page: 'last', check: v => /^https:\/\/(maps\.app\.goo\.gl|goo\.gl|(www\.|maps\.)?google\.[a-z.]+)\//.test(v) ? '' : 'Please paste a Google Maps link, or leave this empty: we use the address.' }),
    h('p', { class: 'pm-lab pm-sub', text: 'Good to know' }), ...Object.entries(K.notes).map(([key, e]) => row(NOTE[key][1], key, { ph: e, max: 90, page: 'Good to know' }, d.notes)),
    h('p', { class: 'pm-lab pm-sub', text: 'Message' }), row(K.msgTitle, 'msg', { area: true, rows: 4, max: 300, page: 'last' }), row('From', 'sign', { ph: K.sign, max: 70, half: true, page: 'last' }), K.people.photo ? '' : photo('Your photo (optional)', 'last')]]];
let open = -1, now = 0; const bar = h('div', { class: 'pm-tabs', role: 'tablist', 'aria-label': 'Your details' }), form = h('div', { class: 'pm-grid', role: 'tabpanel', id: 'pm-panel', tabindex: -1 });
const pageOfTab = [0, () => K.people.title, fnPage, 'last'];
function tab(i) { now = i; const n = TABS.length; bar.replaceChildren(...TABS.map(([t], j) => h('button', { type: 'button', role: 'tab', id: `pm-t${j}`, 'aria-controls': 'pm-panel', 'aria-selected': String(j === i), tabindex: j === i ? 0 : -1, onclick: () => { tab(j); const p = pageOfTab[j]; show(typeof p === 'function' ? p() : p); }, onkeydown: e => { const m = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (m) { bar.children[(j + m + n) % n].click(); bar.children[now].focus(); } } }, j === 1 ? K.people.title : j === 2 ? (K.multi ? 'Functions' : 'Programme') : t))); form.setAttribute('aria-labelledby', `pm-t${i}`); form.replaceChildren(...TABS[i][1]().flat().filter(Boolean)); }

/* ───── the finished file ───── */
const go = h('button', { type: 'button', class: 'pm-go', onclick: make }, h('b', { text: 'Make my free PDF' })), done = h('dialog', { class: 'pm-done', 'aria-labelledby': 'pm-dt' }); let last;
async function make() {
  if (!d.a.trim()) { tab(0); const i = form.querySelector('input'); i.focus(); i.closest('.pm-f').append(h('small', { class: 'pm-bad', role: 'alert', text: 'Please add the name first.' })); return; }
  go.disabled = true; go.firstChild.textContent = 'Making your PDF…';
  try {
    const list = pagesOf(d), out = [], cv = document.createElement('canvas');
    for (const p of list) { const links = await paint(cv, p, W * 4), b = await new Promise(r => cv.toBlob(r, 'image/jpeg', .9)); if (!b) throw Error('no picture'); out.push({ jpg: new Uint8Array(await b.arrayBuffer()), w: cv.width, h: cv.height, W, H: p.H, links }); } cv.width = cv.height = 0;
    const names = [d.a, d.b].map(x => x.trim()).filter(Boolean).join(' & '), file = new File([makePdf(out, { title: `${names} · ${K.n}` })], `${names.replace(/&/g, 'and').replace(/[\\/:*?"<>|.\s]+/g, '-')}-invitation.pdf`, { type: 'application/pdf' }); if (last) URL.revokeObjectURL(last); last = URL.createObjectURL(file); window.nyTrack?.('create_click', { w: 'pdf-created' });   /* counted (no names or details) for the Command Centre's PDF total */
    const share = navigator.canShare?.({ files: [file] }), pic = h('canvas', { class: 'pm-mini', 'aria-hidden': 'true' }); paint(pic, list[0], 300);
    done.replaceChildren(h('button', { type: 'button', class: 'pm-x', 'aria-label': 'Close', onclick: () => done.close() }, '×'), pic, h('h2', { id: 'pm-dt', text: 'Your invitation is ready' }), h('p', {}, `${out.length} pages · ${(file.size / 1048576).toFixed(1)} MB · free`),
      share ? h('button', { type: 'button', class: 'pm-go', onclick: () => navigator.share({ files: [file], title: `${names} · ${K.n}` }).catch(() => {}) }, h('b', { text: 'Share on WhatsApp' })) : '', h('a', { class: share ? 'pm-line' : 'pm-go', href: last, download: file.name }, h('b', { text: 'Save the PDF' })),
      K.quiet ? '' : h('p', { class: 'pm-more' }, 'Want replies counted, music, and changes after sharing? ', h('a', { href: `/invitations?occasion=${K.occ}` }, K.occ === 'wedding' ? 'See invitation websites, ₹999' : 'See invitation websites, from ₹299'))); done.showModal();
  } catch (e) { console.error(e); go.after(h('p', { class: 'pm-bad', role: 'alert', text: 'The PDF could not be made on this phone. Please try again, or remove the photo.' })); }
  go.disabled = false; go.firstChild.textContent = 'Make my free PDF';
}
root.replaceChildren(h('div', { class: 'pm-view' }, stack, dots), h('div', { class: 'pm-side' }, h('p', { class: 'pm-lab', text: 'Pick a design' }), rail, bar, form, h('div', { class: 'pm-end' }, go, h('p', { class: 'pm-note' }, 'Free. No sign-up. Your details stay on this device. ', h('button', { type: 'button', class: 'pm-text', onclick: () => { try { localStorage.removeItem(KEY); } catch {} d = fresh(d.kit); front = 0; tab(0); cards(); show(0); } }, 'Start again')))), peek, done);
let seen = true, near = true; const eyes = new IntersectionObserver(es => { for (const e of es) { if (e.target === root) near = e.isIntersecting; else seen = e.isIntersecting; } peek.classList.toggle('is-on', near && !seen); }, { threshold: 0 }); eyes.observe(stack); eyes.observe(root);
document.fonts.load('600 12px Manrope').finally(() => { tab(0); show(0).then(cards); });
