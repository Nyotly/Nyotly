import { Motion } from '/motion/motion.js';
// NYOTLY Invitation Engine — RSVPModule.
import { h, longDate } from './render.js';
import { eventInstant } from './schema.js';

const keyFor = slug => `nyotly-rsvp-${slug}`;
const store = {
  get(k) { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
  del(k) { try { localStorage.removeItem(k); } catch {} }
};
const uuid = () => (crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, c => { const r = crypto.getRandomValues(new Uint8Array(1))[0] & 15; return (c === 'x' ? r : (r & 3) | 8).toString(16); }));

/**
 * Factory for the RSVP section.
 * mode 'live'    → POST /api/i/:slug/rsvp
 * mode 'preview' → form works but nothing is sent
 */
export function rsvpSection({ slug, mode }) {
  return (c) => {
    const deadline = c.deadline ? eventInstant(c.deadline, '23:59') : null;
    const closed = deadline && Date.now() > deadline;
    const prior = mode === 'live' ? store.get(keyFor(slug)) : null;

    const status = h('p', { class: 'rsvp-status', role: 'status', 'aria-live': 'polite' });
    const name = h('input', { id: 'rsvp-name', name: 'name', required: true, maxlength: '80', autocomplete: 'name' });
    const yes = h('input', { type: 'radio', name: 'attending', value: 'yes', required: true, id: 'rsvp-yes' });
    const no = h('input', { type: 'radio', name: 'attending', value: 'no', id: 'rsvp-no' });
    const count = h('input', { type: 'number', id: 'rsvp-count', name: 'guests', min: '1', max: String(c.maxGuests || 5), value: '1', inputmode: 'numeric' });
    const countRow = c.allowGuestCount ? h('div', { class: 'field', id: 'rsvp-count-row' }, h('label', { for: 'rsvp-count', text: `Number of guests (including you, up to ${c.maxGuests || 5})` }), count) : null;
    const msg = h('textarea', { id: 'rsvp-msg', name: 'message', maxlength: '500', rows: '3' });
    const submit = h('button', { type: 'submit', class: 'btn btn-burgundy' }, mode === 'preview' ? 'Submit (preview)' : 'Send my response');

    const form = h('form', { class: 'rsvp-form', novalidate: true },
      h('div', { class: 'field' }, h('label', { for: 'rsvp-name', text: 'Your name' }), name),
      h('fieldset', { class: 'field choice' }, h('legend', { text: 'Will you be attending?' }),
        h('label', { class: 'opt' }, yes, h('span', { text: 'Joyfully accepts' })),
        h('label', { class: 'opt' }, no, h('span', { text: 'Regretfully declines' }))),
      countRow,
      h('div', { class: 'field' }, h('label', { for: 'rsvp-msg', text: 'Message for the couple (optional)' }), msg),
      submit, status);

    const syncCount = () => { if (countRow) countRow.hidden = !yes.checked; };
    form.addEventListener('change', syncCount); syncCount();

    let busy = false;
    let clientKey = uuid();
    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (busy) return;
      status.className = 'rsvp-status';
      const n = name.value.trim();
      if (!n) { status.textContent = 'Please enter your name.'; status.classList.add('err'); name.focus(); return; }
      if (!yes.checked && !no.checked) { status.textContent = 'Please choose whether you can attend.'; status.classList.add('err'); yes.focus(); return; }
      const guests = yes.checked ? (c.allowGuestCount ? Math.max(1, Math.min(c.maxGuests || 5, parseInt(count.value, 10) || 1)) : 1) : 0;
      if (mode === 'preview') { done(n, yes.checked, true); return; }
      busy = true; submit.disabled = true; submit.textContent = 'Sending…';
      try {
        const r = await fetch(`/api/i/${encodeURIComponent(slug)}/rsvp`, {
          method: 'POST', headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ name: n, attending: yes.checked, guests, message: msg.value.trim(), clientKey })
        });
        const j = await r.json().catch(() => ({}));
        if (!r.ok) throw new Error(j.error || 'Something went wrong. Please try again.');
        store.set(keyFor(slug), { name: n, attending: yes.checked, at: Date.now() });
        done(n, yes.checked, false);
      } catch (err) {
        status.textContent = err.message; status.classList.add('err');
      } finally { busy = false; submit.disabled = false; submit.textContent = 'Send my response'; }
    });

    const thanks = h('div', { class: 'rsvp-thanks', hidden: true });
    function done(n, attending, preview) {
      thanks.replaceChildren(
        h('p', { class: 'thanks-title', text: attending ? `Thank you, ${n}!` : `Thank you for letting us know, ${n}.` }),
        h('p', { text: preview ? 'Preview only — this response was not saved.' : attending ? 'We can’t wait to celebrate with you.' : 'You will be missed.' }),
        h('button', { type: 'button', class: 'btn-text', onclick: () => { clientKey = uuid(); form.reset(); syncCount(); thanks.hidden = true; form.hidden = false; status.textContent = ''; name.focus(); } }, 'Respond for another guest'));
      form.hidden = true; thanks.hidden = false; thanks.focus?.();
      if (attending) requestAnimationFrame(() => { const r = thanks.getBoundingClientRect(); Motion.burst(r.left + r.width / 2, r.top + 30, { count: 40 }); });
    }

    const seal = h('button', { type: 'button', class: 'rsvp-seal', 'aria-expanded': 'false', 'aria-controls': 'rsvp-panel' }, h('span', { text: 'RSVP' }));
    const panel = h('div', { class: 'rsvp-panel', id: 'rsvp-panel', hidden: true }, form, thanks);
    seal.addEventListener('click', () => { const open = panel.hidden; panel.hidden = !open; seal.setAttribute('aria-expanded', String(open)); if (open) name.focus({ preventScroll: true }); });

    if (prior) {
      form.hidden = true; thanks.hidden = false;
      thanks.append(h('p', { class: 'thanks-title', text: `You’ve already responded as ${prior.name}.` }),
        h('button', { type: 'button', class: 'btn-text', onclick: () => { store.del(keyFor(slug)); thanks.replaceChildren(); thanks.hidden = true; form.hidden = false; } }, 'Respond for another guest'));
    }

    return h('section', { class: 'sec sec-rsvp' },
      h('h2', { class: 'sec-title', text: c.title }),
      c.note ? h('p', { class: 'rsvp-note', text: c.note }) : null,
      deadline ? h('p', { class: 'rsvp-deadline', text: closed ? 'Responses are now closed.' : `Kindly respond by ${longDate(deadline)}` }) : null,
      closed ? null : [seal, h('p', { class: 'rsvp-hint', text: 'Tap the seal to respond' }), panel]);
  };
}
