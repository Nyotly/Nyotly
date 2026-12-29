// NYOTLY PDF maker — the page /free-pdf-invitation. The details, the photo and the finished file stay on the visitor's own device.
import { h } from '../render.js';
import { LOOK } from '../studio/looks.js';
import { KIT, KITS, kitFor, NOTE, shift } from './kits.js';
import { coverPage, forget, pagesOf, paint, phoneOf, W } from './paint.js';
import { makePdf } from './file.js';
import { authOf, detailsOf, DRAFT, HAND, keyOf } from './go.js';
import { fromContent, fromVideo, refresh } from './from.js';
import { inviteMessage } from '../library/message.js';

const KEY = 'ny_pdf2', $ = s => document.querySelector(s), root = $('#pdf'), hp = new URLSearchParams(location.search);
const SHARED = ['date', 'time', 'city', 'place', 'address', 'map', 'phone'];
const fresh = (id, from = {}) => { const k = KIT[id]; return { kit: id, look: k.looks[0], a: '', b: '', x: {}, ppl: {}, top: k.tops[0], fns: k.fns.map(([name, art, off]) => ({ name, art, off: off || 0, date: '', time: '', place: '', note: '' })), notes: {}, msg: k.msg, sign: '', photo: '', date: '', time: '', city: '', place: '', address: '', map: '', phone: '', ...Object.fromEntries(SHARED.map(f => [f, from[f] || ''])) }; };
let d; try { const old = JSON.parse(localStorage.getItem(KEY)); d = old && KIT[old.kit] ? { ...fresh(old.kit), ...old, photo: '' } : fresh(kitFor(JSON.parse(localStorage.getItem('ny_pdf'))?.occ || 'wedding').id, JSON.parse(localStorage.getItem('ny_pdf')) || {}); } catch { d = fresh('wedding'); }
const want = hp.get('occasion'); if (want && kitFor(want).id !== d.kit) d = fresh(kitFor(want).id, d);
/* ───── details already typed for an invitation website or the video: nothing to fill in again ─────
   d.src = { key, name, video } marks them. They have a draft of their own, so a PDF typed by hand here is never touched. */
const read = k => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }; let base = null, trouble = '';
let from = null; try { from = JSON.parse(sessionStorage.getItem(HAND)); sessionStorage.removeItem(HAND); } catch { /* none */ }
if (from) history.replaceState({ ...history.state, pdf: from }, ''); else from = history.state?.pdf || null;   // a reload keeps them; a new visit starts clean
async function use(k) {
  let now, key, name;
  if (k.video) { now = fromVideo(read('ny_video_form') || {}); key = 'video'; }
  else { const v = await detailsOf(k); now = fromContent(v.content, { id: v.templateId, occasion: v.occasion, web: v.live ? v.guestUrl : '' }); key = v.slug; }
  name = [now.a, now.b].filter(Boolean).join(' & '); const old = read(DRAFT + key), next = { ...fresh(now.kit), ...refresh(old?.d, old?.base, now), src: { key, name, video: !!k.video }, photo: '' };
  if (now.pic && !next.noPhoto) { const r = await fetch(`/api/manage/media/${now.pic.slice(6)}`, { credentials: 'same-origin', headers: authOf(k) }).catch(() => null); if (r?.ok) next.photo = URL.createObjectURL(await r.blob()); }
  base = now; d = next;
}
if (from) try { await use(from); } catch (e) { trouble = e.status === 401 ? 'Please open the PDF from My Hub or My Invitations again, so we can find your details.' : 'Your details could not be loaded. Please check your connection and open the PDF again from My Hub.'; from = null; }
let K = KIT[d.kit]; const multi = () => K.multi || !!d.multi; if (!K.looks.includes(d.look)) d.look = K.looks[0];
const keep = () => { try { const { photo, src, ...x } = d; if (src) localStorage.setItem(DRAFT + src.key, JSON.stringify({ d: x, base })); else localStorage.setItem(KEY, JSON.stringify(x)); } catch { /* private browsing: nothing is kept */ } };
/** Examples fill what is still empty, in the preview only. */
const ex = (v, e) => v || e, rowsEx = (have, rows) => Object.fromEntries(rows.map(([k, , e]) => [k, ex(have?.[k], e)]));
const shown = () => d.src ? d : ({ ...d, a: ex(d.a, K.names[0][2]), b: K.names[1] ? ex(d.b, K.names[1][2]) : '', x: rowsEx(d.x, K.ask || []), ppl: rowsEx(d.ppl, K.people?.rows || []), notes: Object.fromEntries(Object.entries(K.notes).map(([k, e]) => [k, ex(d.notes[k], e)])), sign: ex(d.sign, K.sign) });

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
const hint = h('p', { class: 'pm-note pm-hint', text: d.src ? 'Empty boxes are left out of the PDF.' : 'The grey examples show in the preview until you type your own. Empty boxes are left out of the PDF.' });
const called = ([key, label]) => d.lab?.[key] || label;
const photo = (label, page) => h('div', { class: 'pm-f is-half' }, h('span', { class: 'pm-lab', text: label }), h('div', { class: 'pm-photo' }, h('label', { class: 'pm-up' }, d.photo ? 'Change photo' : 'Add a photo', h('input', { type: 'file', accept: 'image/*', onchange: e => { const f = e.target.files[0]; if (!f) return; if (d.photo) { forget(d.photo); URL.revokeObjectURL(d.photo); } d.photo = URL.createObjectURL(f); d.noPhoto = false; change(page); tab(now); } })), d.photo ? h('button', { type: 'button', class: 'pm-text', onclick: () => { d.photo = ''; d.noPhoto = true; change(page); tab(now); } }, 'Remove') : ''));
const pick = id => { if (id === d.kit) return; d = fresh(id, d); K = KIT[id]; front = 0; keep(); tab(0); cards(); show(0); };
const fnPage = () => multi() ? 'Functions' : 'Programme';
const TABS = [
  ['Occasion', () => [d.src ? '' : h('div', { class: 'pm-occ pm-kits', role: 'group', 'aria-label': 'What are you celebrating?' }, KITS.filter(k => !k.any).map(k => h('button', { type: 'button', 'aria-pressed': String(k.id === d.kit), onclick: () => pick(k.id) }, k.n))),
    ...[...K.names, ...(d.b && !K.names[1] ? [['b', 'Second name', '']] : [])].map(([key, label, e], i) => row(called([key, label]), key, { ph: e, half: K.names.length > 1, max: 44, page: 0, chips: i === 0 && K.chipList, redraw: () => tab(0) }, d, renamed)),
    ...(d.src ? [row('Line below the name', 'line', { max: 60, page: 0 })] : K.ask || []).map(x => x instanceof Node ? x : [x].map(([key, label, e, chips, max]) => row(label, key, { ph: e, half: !chips, max: max || 40, num: max === 3, page: 0, chips, redraw: () => tab(0) }, d.x))[0]),
    row('Date', 'date', { type: 'date', half: true, page: 0 }), row('Time', 'time', { type: 'time', half: true, page: 0 }), row('City', 'city', { ph: 'Jaipur', half: true, max: 40, page: 0 }),
    row('Line at the top', 'top', { max: 70, page: 0, chips: K.tops, redraw: () => tab(0) })]],
  [K.people.title, () => [hint, ...(K.people.photo ? [photo('Photo of your loved one', K.people.title)] : []), ...K.people.rows.map(([key, label, e, long]) => row(called([key, label]), key, { ph: e, area: !!long, rows: 2, max: d.src ? 170 : long ? 140 : 70, page: K.people.title }, d.ppl))]],
  [multi() ? 'Functions' : 'Programme', () => { const chips = (K.chips || []).filter(n => !d.fns.some(f => f.name === n)); return [h('p', { class: 'pm-note', text: multi() ? 'Each function gets its own drawing. Add the time and place to each.' : 'The order of the day, with a small drawing for each. Add the times.' }),
    ...d.fns.map((f, i) => h('details', { class: 'pm-fn', name: 'fn', open: i === open }, h('summary', {}, [f.name || 'Function', f.time ? ` · ${f.time}` : ''].join('')), h('div', { class: 'pm-grid' }, row('Name', 'name', { max: 40, half: true, page: fnPage() }, f),
      multi() ? row('Date', 'date', { type: 'date', half: true, page: fnPage(), value: f.date || shift(d.date, f.off) }, f) : '', row('Time', 'time', { type: 'time', half: true, page: fnPage() }, f), row(multi() ? 'Place' : 'Where (if different)', 'place', { max: 60, half: true, page: fnPage() }, f), row('Note (optional)', 'note', { max: 60, ph: multi() ? 'Dress: yellow' : '', half: !multi(), page: fnPage() }, f),
      h('div', { class: 'pm-moves' }, i ? h('button', { type: 'button', class: 'pm-text', onclick: () => { d.fns.splice(i - 1, 0, d.fns.splice(i, 1)[0]); open = i - 1; change(fnPage()); tab(2); } }, 'Move up') : '', h('button', { type: 'button', class: 'pm-text', onclick: () => { d.fns.splice(i, 1); open = -1; change(fnPage()); tab(2); } }, 'Remove'))))),
    d.fns.length < (d.src ? 16 : 9) ? h('div', { class: 'pm-occ pm-sug' }, [...chips, 'Another'].map(n => h('button', { type: 'button', onclick: () => { d.fns.push({ name: n === 'Another' ? '' : n, off: 0, date: '', time: '', place: '', note: '' }); open = d.fns.length - 1; change(fnPage()); tab(2); setTimeout(() => form.querySelector('details[open] input')?.focus()); } }, `+ ${n}`))) : '']; }],
  ['Venue & notes', () => [row(K.where || 'Venue', 'place', { ph: K.id === 'griha-pravesh' ? 'Flat 402, Shanti Kunj' : 'Lotus Garden', max: 60, half: true, page: 'last' }), row(K.reply ? 'WhatsApp number for replies' : 'Contact number', 'phone', { type: 'tel', ph: '98765 43210', max: 16, half: true, page: 'last', check: v => phoneOf(v) ? '' : 'Please check this number.' }), row('Address', 'address', { max: d.src ? 200 : 120, page: 'last' }), row('Google Maps link (optional)', 'map', { ph: 'https://maps.app.goo.gl/…', max: 500, page: 'last', check: v => /^https:\/\/(maps\.app\.goo\.gl|goo\.gl|(www\.|maps\.)?google\.[a-z.]+)\//.test(v) ? '' : 'Please paste a Google Maps link, or leave this empty: we use the address.' }),
    d.src && base?.web ? h('label', { class: 'pm-check' }, h('input', { type: 'checkbox', checked: !!d.web, onchange: e => { d.web = e.target.checked ? base.web : ''; change('last'); } }), h('span', { text: d.rsvp ? 'Add a button to our invitation website, where guests can reply' : 'Add a button to our invitation website' })) : '',
    h('p', { class: 'pm-lab pm-sub', text: 'Good to know' }), ...Object.keys(NOTE).filter(key => key in K.notes || (d.src && d.notes[key])).map(key => row(NOTE[key][1], key, { ph: K.notes[key] || '', max: d.src ? 130 : 90, page: 'Good to know' }, d.notes)),
    h('p', { class: 'pm-lab pm-sub', text: 'Message' }), row(d.title || K.msgTitle, 'msg', { area: true, rows: 4, max: 300, page: 'last' }), row('From', 'sign', { ph: K.sign, max: 70, half: true, page: 'last' }), K.people.photo ? '' : photo('Your photo (optional)', 'last')]]];
let open = -1, now = 0; const bar = h('div', { class: 'pm-tabs', role: 'tablist', 'aria-label': 'Your details' }), form = h('div', { class: 'pm-grid', role: 'tabpanel', id: 'pm-panel', tabindex: -1 });
const pageOfTab = [0, () => K.people.title, fnPage, 'last'];
function tab(i) { now = i; const n = TABS.length; bar.replaceChildren(...TABS.map(([t], j) => h('button', { type: 'button', role: 'tab', id: `pm-t${j}`, 'aria-controls': 'pm-panel', 'aria-selected': String(j === i), tabindex: j === i ? 0 : -1, onclick: () => { tab(j); const p = pageOfTab[j]; show(typeof p === 'function' ? p() : p); }, onkeydown: e => { const m = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (m) { bar.children[(j + m + n) % n].click(); bar.children[now].focus(); } } }, j === 1 ? K.people.title : j === 2 ? (multi() ? 'Functions' : 'Programme') : t))); form.setAttribute('aria-labelledby', `pm-t${i}`); form.replaceChildren(...TABS[i][1]().flat().filter(Boolean)); }

/* ───── the finished file ───── */
const go = h('button', { type: 'button', class: 'pm-go', onclick: make }, h('b', { text: 'Make my free PDF' })), done = h('dialog', { class: 'pm-done', 'aria-labelledby': 'pm-dt' }); let last;
/** The WhatsApp message that goes with the PDF: greeting, names, date, time, place, functions and wish, from what is on the pages. */
const words = () => inviteMessage({ cover: { partnerA: d.a, partnerB: d.b, date: d.date, time: d.time, city: d.city, subtitle: (d.src ? d.line : K.sub(d)).split('\n').join(' · ') }, invite: { blessing: /[^\u0000-\u024F\u2000-\u206F]/.test(d.top) ? d.top : '', message: d.msg, hosts: d.sign.replace(/^(with [\w ]+|love),\s*/i, '') }, venue: { name: d.place, address: d.address },
  events: { items: d.fns.filter(f => f.name && (d.src || f.time || f.place)).map(f => ({ name: f.name, date: f.date || shift(d.date, f.off), start: f.time, venue: f.place })) }, rsvp: { show: !!(d.web && d.rsvp) } }, { url: d.web || '', occasion: K.id === 'nikah' ? 'nikah' : { 'griha-pravesh': 'housewarming', naamkaran: 'baby-shower', mundan: 'baby-shower', 'godh-bharai': 'baby-shower', 'ganesh-chaturthi': 'puja', opening: 'corporate' }[K.id] || K.id, id: K.quiet ? 'memorial-' : K.id === 'nikah' ? 'nikah' : '' });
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
      h('button', { type: 'button', class: 'pm-text pm-words', onclick: async e => { const b = e.currentTarget; try { await navigator.clipboard.writeText(words()); b.textContent = 'Message copied. Paste it with the PDF.'; } catch { b.textContent = 'This phone did not allow copying.'; } } }, 'Copy a message to send with it'),
      K.quiet || (d.src && !d.src.video) ? '' : h('p', { class: 'pm-more' }, 'Want replies counted, music, and changes after sharing? ', h('a', { href: `/invitations?occasion=${K.occ}` }, K.occ === 'wedding' ? 'See invitation websites, ₹999' : 'See invitation websites, from ₹299'))); done.showModal();
  } catch (e) { console.error(e); go.after(h('p', { class: 'pm-bad', role: 'alert', text: 'The PDF could not be made on this phone. Please try again, or remove the photo.' })); }
  go.disabled = false; go.firstChild.textContent = 'Make my free PDF';
}
/* where the details come from, in one line above everything */
const bar1 = h('div', { class: 'pm-src', hidden: true });
if (d.src) bar1.replaceChildren(h('p', {}, h('b', { text: d.src.video ? 'Filled in from your video invitation' : 'Filled in from your invitation website' }), h('span', { text: `${d.src.name}. Pick a design and save. You can still change any word here.` })), h('button', { type: 'button', class: 'pm-text', onclick: () => { history.replaceState({ ...history.state, pdf: null }, ''); location.reload(); } }, 'Make a different PDF'));
else {
  const mine = (read('nyotly-my-invitations') || []).filter(x => x?.name && keyOf(x)).slice(0, 4), v = read('ny_video_form'), go1 = async (k, b) => { b.disabled = true; b.textContent = 'Filling in…'; history.replaceState({ ...history.state, pdf: k }, ''); location.reload(); };
  const list = [...mine.map(x => [x.name, 'website', keyOf(x)]), ...(v?.bride?.trim() && v?.groom?.trim() ? [[`${v.bride.trim()} & ${v.groom.trim()}`, 'video', { video: 1 }]] : [])];
  if (trouble) bar1.append(h('p', { role: 'alert' }, h('b', { text: trouble })));
  if (list.length) bar1.append(h('p', {}, h('b', { text: 'No need to type again' }), h('span', { text: 'Use the details from your:' })), h('div', { class: 'pm-occ' }, list.map(([n, t, k]) => h('button', { type: 'button', onclick: e => go1(k, e.currentTarget) }, `${n} · ${t}`))));
}
bar1.hidden = !bar1.childNodes.length;
root.replaceChildren(bar1, h('div', { class: 'pm-view' }, stack, dots), h('div', { class: 'pm-side' }, h('p', { class: 'pm-lab', text: 'Pick a design' }), rail, bar, form, h('div', { class: 'pm-end' }, go, h('p', { class: 'pm-note' }, 'Free. No sign-up. Your details stay on this device. ', h('button', { type: 'button', class: 'pm-text', onclick: () => { try { localStorage.removeItem(d.src ? DRAFT + d.src.key : KEY); } catch {} if (d.src) return location.reload(); d = fresh(d.kit); front = 0; tab(0); cards(); show(0); } }, d.src ? 'Undo my changes' : 'Start again')))), peek, done);
let seen = true, near = true; const eyes = new IntersectionObserver(es => { for (const e of es) { if (e.target === root) near = e.isIntersecting; else seen = e.isIntersecting; } peek.classList.toggle('is-on', near && !seen); }, { threshold: 0 }); eyes.observe(stack); eyes.observe(root);
document.fonts.load('600 12px Manrope').finally(() => { tab(0); show(0).then(cards); });
