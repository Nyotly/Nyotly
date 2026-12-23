// NYOTLY Studio editor — the owner's details (functions, venue, RSVP…): forms made from the same field list every NYOTLY invitation uses.
import { isSafeMapsUrl, newId } from '../../schema.js';
import { S, commit, loadMedia, pick, thumbOf, toast, upload } from './core.js';
import { btn, h, note } from './ui.js';

const MAIN = { events: ['title', 'items', 'timer'], venue: ['title', 'name', 'address', 'mapsUrl', 'photo', 'note'], rsvp: ['title', 'note', 'deadline', 'allowGuestCount', 'maxGuests', 'askEvents', 'askDiet'], family: ['title', 'blessing', 'brideTitle', 'brideFamily', 'groomTitle', 'groomFamily', 'hosts', 'message'], couple: ['title', 'photoA', 'nameA', 'bioA', 'photoB', 'nameB', 'bioB'], story: ['title', 'intro', 'milestones', 'video'], stay: ['title', 'intro', 'hotels', 'pickup'], gallery: ['title', 'items'], closing: ['title', 'message', 'signature', 'share'], cover: ['partnerA', 'partnerB', 'date', 'time', 'city'], item: ['name', 'date', 'start', 'end', 'venue', 'description', 'dressCode', 'mapsUrl', 'photo', 'title', 'when', 'text', 'icon', 'phone', 'role', 'address', 'caption', 'url', 'q', 'a', 'label', 'whatsapp', 'side', 'relation', 'rsvp', 'times', 'route'] };
export const FUNCTIONS = { wedding: ['Roka', 'Engagement', 'Haldi', 'Mehendi', 'Sangeet', 'Wedding Ceremony', 'Reception'], birthday: ['Party', 'Cake cutting', 'Dinner', 'Games'], puja: ['Sthapana', 'Puja', 'Aarti', 'Prasad'], festivals: ['Puja', 'Celebration', 'Dinner'], housewarming: ['Griha Pravesh', 'Havan', 'Lunch'], baby: ['Ceremony', 'Lunch', 'Games'], corporate: ['Registration', 'Keynote', 'Panel', 'Networking dinner'], education: ['Welcome', 'Performances', 'Prize giving'], other: ['Ceremony', 'Lunch', 'Dinner', 'Party'] };
let n = 0;
export function field(f, obj, redraw) {
  const id = `fx${++n}`, val = obj[f.key], set = v => { obj[f.key] = v; commit(`f-${id}`); }, lab = h('label', { for: id, text: f.label + (f.required ? ' *' : '') }), hint = f.help ? h('small', { text: f.help }) : '', err = h('p', { class: 'sx-err', hidden: true, role: 'alert' });
  if (f.type === 'id') return ''; if (f.type === 'list') return list(f, obj, redraw);
  if (f.type === 'toggle') { const i = h('input', { type: 'checkbox', role: 'switch', id }); i.checked = !!val; i.onchange = () => set(i.checked); return h('label', { class: 'sx-row sx-check' }, h('span', { class: 'sx-l' }, f.label, hint), i); }
  if (f.type === 'image') return photo(f.label, val, v => { set(v); redraw(); });
  let i; if (f.type === 'select') { i = h('select', { id }, (f.options || []).map(([v, t]) => h('option', { value: v, text: t }))); i.value = val ?? f.default ?? ''; i.onchange = () => set(i.value); }
  else if (f.type === 'textarea') { i = h('textarea', { id, rows: 3, maxlength: f.max || null, placeholder: f.placeholder || null }); i.value = val || ''; i.oninput = () => set(i.value); }
  else if (f.type === 'number') { i = h('input', { id, type: 'number', min: f.min, max: f.max, inputmode: 'numeric' }); i.value = val ?? f.default ?? f.min; i.onchange = () => { const v = Math.min(f.max, Math.max(f.min, Math.round(+i.value) || f.min)); i.value = v; set(v); }; }
  else { i = h('input', { id, type: { date: 'date', time: 'time', url: 'url', link: 'url', phone: 'tel' }[f.type] || 'text', maxlength: f.max || (f.type === 'text' ? 120 : 500), placeholder: f.placeholder || (f.type === 'url' ? 'https://maps.app.goo.gl/…' : null), autocomplete: 'off' }); i.value = val || '';
    i.oninput = () => set(i.value); i.onblur = () => { const v = i.value.trim(), m = !v ? '' : f.type === 'url' && !isSafeMapsUrl(v) ? 'Please paste a Google Maps link: in Google Maps tap Share, then Copy link.' : f.type === 'link' && !/^https:\/\/.+\..+/.test(v) ? 'Please paste a full link starting with https://' : f.type === 'phone' && !/^[+\d][\d\s-]{6,18}$/.test(v) ? 'Please enter a phone number, for example +91 98765 43210.' : ''; err.textContent = m; err.hidden = !m; i.setAttribute('aria-invalid', String(!!m)); }; }
  return h('div', { class: 'sx-f' }, lab, hint, i, err);
}
export function photo(label, val, set) {
  const im = h('img', { alt: '' }); if (val?.startsWith('media:')) thumbOf(val.slice(6)).then(u => { if (u) im.src = u; });
  return h('div', { class: 'sx-f sx-photo' }, h('span', { class: 'sx-lab', text: label }), h('div', {}, val ? im : '', btn(val ? 'Replace' : 'Choose a photo', async e => { const b = e.currentTarget, [f] = await pick(); if (!f) return; b.disabled = true; b.lastChild.textContent = 'Uploading…'; try { const m = await upload(f); await loadMedia(m.id); set(m.ref); } catch (x) { toast(x.message, 'bad'); b.disabled = false; b.lastChild.textContent = 'Choose a photo'; } }, { icon: 'photo', text: 1 }), val ? btn('Remove photo', () => set(''), { icon: 'bin' }) : ''));
}
function group(fields, obj, main, redraw) { const a = fields.filter(f => main.includes(f.key)), b = fields.filter(f => !main.includes(f.key) && f.type !== 'id' && !['style', 'tone'].includes(f.key)); return [...a.map(f => field(f, obj, redraw)), b.length ? h('details', { class: 'sx-fold' }, h('summary', { text: 'More options' }), h('div', {}, b.map(f => field(f, obj, redraw)))) : '']; }
const blank = f => Object.fromEntries(f.itemFields.map(x => [x.key, x.type === 'id' ? newId() : x.type === 'toggle' ? !!x.default : x.type === 'select' ? x.default ?? x.options?.[0]?.[0] ?? '' : x.type === 'list' ? [] : '']));
export function addItem(f, obj, more = {}) { obj[f.key] ||= []; const it = { ...blank(f), ...more }; obj[f.key].push(it); return it; }
function list(f, obj, redraw) {
  obj[f.key] ||= []; const l = obj[f.key], box = h('div', { class: 'sx-list' }, h('p', { class: 'sx-cap', text: f.label })), done = open => { commit(); redraw(open); };
  l.forEach((it, i) => { const t = it.name || it.title || it.caption || it.q || it.route || `${f.itemLabel} ${i + 1}`; box.append(h('details', { class: 'sx-item', open: it === list.open }, h('summary', {}, h('span', { text: t })), h('div', {}, group(f.itemFields, it, MAIN.item, () => { list.open = it; redraw(); }), h('div', { class: 'sx-acts' }, btn('Move up', () => { [l[i - 1], l[i]] = [it, l[i - 1]]; done(); }, { icon: 'up', off: !i }), btn('Move down', () => { [l[i + 1], l[i]] = [it, l[i + 1]]; done(); }, { icon: 'down', off: i === l.length - 1 }), btn('Remove', () => { l.splice(i, 1); done(); }, { icon: 'bin', text: 1 }))))); });
  if (l.length < f.maxItems) {
    if (f.itemLabel === 'Function') box.append(h('div', { class: 'sx-chips' }, (FUNCTIONS[S.c.studio.doc.occ] || FUNCTIONS.other).filter(x => !l.some(i => i.name === x)).map(x => btn(`+ ${x}`, () => { list.open = addItem(f, obj, { name: x, date: S.c.cover.date || '', venue: S.c.venue?.name || '', rsvp: true }); done(); }))));
    if (f.itemFields.some(x => x.type === 'image' && x.required)) box.append(btn('Add photos', async e => { const b = e.currentTarget, fs = (await pick(true)).slice(0, f.maxItems - l.length); if (!fs.length) return; b.disabled = true; let k = 0; for (const x of fs) { b.lastChild.textContent = `Uploading ${++k} of ${fs.length}…`; try { const m = await upload(x); addItem(f, obj, { photo: m.ref }); } catch (er) { toast(`${x.name}: ${er.message}`, 'bad'); } } done(); }, { icon: 'photo', text: 1, cls: 'is-wide' }));
    else box.append(btn(`Add ${f.itemLabel.toLowerCase()}`, () => { list.open = addItem(f, obj, f.itemLabel === 'Function' ? { date: S.c.cover.date || '', rsvp: true } : {}); done(); }, { icon: 'plus', text: 1, cls: 'is-wide' }));
  }
  return box;
}
/** One tile per function: tap it to put a photo beside that function. */
function shots(c, draw) {
  const secs = S.c.studio.doc.secs.filter(s => ['events', 'function'].includes(s.k)), off = secs.filter(s => s.st?.cards !== 'photo');
  return h('div', { class: 'sx-shots' }, h('p', { class: 'sx-cap', text: 'Photo beside each function' }), h('div', {}, c.items.map(it => {
    const has = it.photo?.startsWith('media:'), im = has ? h('img', { alt: '' }) : h('i', { text: '+' }), t = h('span', { text: it.name || 'Function' }); if (has) thumbOf(it.photo.slice(6)).then(u => { if (u) im.src = u; });
    return h('button', { type: 'button', 'aria-label': `${has ? 'Change' : 'Add'} the photo for ${it.name || 'this function'}`, onclick: async e => { const b = e.currentTarget, [f] = await pick(); if (!f) return; b.disabled = true; t.textContent = 'Uploading…'; try { const m = await upload(f); await loadMedia(m.id); it.photo = m.ref; for (const s of off) (s.st ||= {}).cards = 'photo'; commit(); draw(); } catch (x) { toast(x.message, 'bad'); b.disabled = false; t.textContent = it.name || 'Function'; } } }, h('b', {}, im), t);
  })), off.length ? btn('Show pictures beside the words', () => { for (const s of off) (s.st ||= {}).cards = 'photo'; commit(); draw(); }, { icon: 'photo', text: 1, cls: 'is-wide' }) : h('small', { text: 'No photo yet? Guests see our drawing for that function.' }));
}
/** The form for one part of the invitation, e.g. 'venue'. only: a single function by its id. */
export function details(key, only) {
  const sec = S.config.schema.sections.find(s => s.key === key), box = h('div', { class: 'sx-form' }); if (!sec) return box; const c = S.c[key] ||= {};
  const draw = () => { const y = box.closest('.sx-scroll')?.scrollTop;
    if (only) { const f = sec.fields.find(x => x.key === 'items'), it = c.items?.find(x => x.id === only); box.replaceChildren(...(it ? group(f.itemFields, it, MAIN.item, draw) : [note('This function was removed. Choose another one.')])); }
    else box.replaceChildren(key === 'events' && c.items?.length ? shots(c, draw) : '', ...group(sec.fields.filter(f => !(key === 'events' && f.key === 'layout')), c, MAIN[key] || sec.fields.map(f => f.key), draw), key === 'rsvp' ? note('Want to ask your own questions, set a guest limit or send personal links? After publishing, open your dashboard in My Hub.') : '');
    if (y) box.closest('.sx-scroll').scrollTop = y; };
  draw(); return box;
}
