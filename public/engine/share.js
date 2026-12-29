// "Share on WhatsApp": the finished message, ready to read, change and send. Used by the editor, My Hub, My Invitations and the Studio.
import { inviteMessage, waHref } from './library/message.js';
const el = (t, a = {}, ...kids) => { const e = document.createElement(t); for (const [k, v] of Object.entries(a)) { if (k === 'text') e.textContent = v; else if (k.startsWith('on')) e[k] = v; else if (v !== false && v != null) e.setAttribute(k, v === true ? '' : v); } e.append(...kids.filter(Boolean)); return e; };
/**
 * load: async () => ({ content, url, occasion, id, sides: [{ side, label, url }] }) — or the object itself.
 * Nothing is sent or stored by us: WhatsApp opens with the words, and the person chooses who gets them.
 */
export function shareDialog(load) {
  if (!document.querySelector('link[href="/engine/share.css"]')) document.head.append(el('link', { rel: 'stylesheet', href: '/engine/share.css' }));
  const say = el('p', { class: 'nys-say', role: 'status', 'aria-live': 'polite' }), body = el('div', { class: 'nys-b' }, el('p', { class: 'nys-wait', text: 'Writing your message…' }));
  const d = el('dialog', { class: 'nys', 'aria-labelledby': 'nys-h' }, el('div', { class: 'nys-top' }, el('h2', { id: 'nys-h', text: 'Your message is ready' }), el('button', { type: 'button', class: 'nys-x', 'aria-label': 'Close', onclick: () => d.close() }, '×')), body);
  d.addEventListener('close', () => d.remove()); d.addEventListener('click', e => { if (e.target === d) d.close(); }); document.body.append(d); d.showModal();
  Promise.resolve(typeof load === 'function' ? load() : load).then(o => {
    let side = ''; const name = el('input', { id: 'nys-n', maxlength: 80, autocomplete: 'off', placeholder: 'e.g. Sharma ji & family' }), box = el('textarea', { id: 'nys-t', rows: 14, spellcheck: false }), send = el('a', { class: 'nys-go', target: '_blank', rel: 'noopener' }, 'Send on WhatsApp');
    const link = () => { send.href = waHref(box.value); };
    const write = () => { const url = side ? o.sides.find(s => s.side === side).url : o.url, n = name.value.trim(); box.value = inviteMessage(o.content, { url, side, occasion: o.occasion, id: o.id, guest: n ? { greeting: /[,!]$/.test(n) ? n : `Dear ${n},` } : null }); link(); };
    name.oninput = write; box.oninput = link;
    const pills = o.sides?.length ? el('div', { class: 'nys-sides', role: 'group', 'aria-label': 'Whose guests?' }, ...[['', 'Everyone'], ...o.sides.map(s => [s.side, s.side === 'bride' ? 'Bride’s guests' : 'Groom’s guests'])].map(([k, t]) => el('button', { type: 'button', 'aria-pressed': String(!k), onclick: e => { side = k; [...pills.children].forEach(b => b.setAttribute('aria-pressed', String(b === e.currentTarget))); write(); } }, t))) : null;
    const copy = el('button', { type: 'button', class: 'nys-line', onclick: async () => { try { await navigator.clipboard.writeText(box.value); say.textContent = 'Message copied. Paste it anywhere.'; } catch { box.select(); say.textContent = 'Please copy the selected message.'; } } }, 'Copy message');
    body.replaceChildren(...[pills, el('label', { for: 'nys-n' }, 'Who is it for? ', el('small', { text: 'Optional. Leave empty for a group.' })), name, el('label', { for: 'nys-t' }, 'Message ', el('small', { text: 'Change any word you like.' })), box, el('div', { class: 'nys-acts' }, send, copy), say].filter(Boolean)); write();
    if (matchMedia('(pointer:fine)').matches) name.focus();
  }).catch(() => body.replaceChildren(el('p', { class: 'nys-wait', text: 'Your invitation could not be reached. Please check your connection and try again.' })));
  return d;
}
