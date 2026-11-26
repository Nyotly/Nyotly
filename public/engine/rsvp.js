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
  return (c, ctx) => {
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
    // optional questions switched on by the host (Wedding library: askEvents / askDiet / askAccessibility / askStay / askTransport)
    const fns = c.askEvents ? (ctx?.content?.events?.show !== false ? (ctx?.content?.events?.items || []) : []).filter(e => e.name).slice(0, 12) : [];
    const fnBoxes = fns.map((e, i) => h('input', { type: 'checkbox', id: `rsvp-fn-${i}`, value: e.name, checked: true }));
    const txt = (id, label, ph) => { const el = h('input', { id, type: 'text', maxlength: '200', placeholder: ph || '' }); return [el, h('div', { class: 'field' }, h('label', { for: id, text: label }), el)]; };
    const yn = (id, label) => { const el = h('input', { type: 'checkbox', id }); return [el, h('label', { class: 'opt opt-check' }, el, h('span', { text: label }))]; };
    const [diet, dietRow] = c.askDiet ? txt('rsvp-diet', 'Dietary needs or allergies (optional)', 'e.g. Jain, no onion-garlic, nut allergy') : [null, null];
    const [access, accessRow] = c.askAccessibility ? txt('rsvp-access', 'Accessibility needs (optional)', 'e.g. wheelchair access') : [null, null];
    const [stay, stayRow] = c.askStay ? yn('rsvp-stay', 'I would like help with accommodation') : [null, null];
    const [travel, travelRow] = c.askTransport ? yn('rsvp-travel', 'I would like help with transport') : [null, null];
    const extras = h('div', { class: 'rsvp-extras' },
      fns.length ? h('fieldset', { class: 'field choice' }, h('legend', { text: 'Which functions will you attend?' }), fns.map((e, i) => h('label', { class: 'opt opt-check' }, fnBoxes[i], h('span', { text: e.name })))) : null,
      dietRow, accessRow, stayRow || travelRow ? h('div', { class: 'field choice' }, stayRow, travelRow) : null);
    const details = () => {
      const d = {};
      if (fns.length) d.functions = fnBoxes.filter(b => b.checked).map(b => b.value);
      if (diet?.value.trim()) d.diet = diet.value.trim();
      if (access?.value.trim()) d.accessibility = access.value.trim();
      if (stay?.checked) d.stay = true;
      if (travel?.checked) d.transport = true;
      return Object.keys(d).length ? d : undefined;
    };
    const submit = h('button', { type: 'submit', class: 'btn btn-burgundy' }, mode === 'preview' ? 'Submit (preview)' : 'Send my response');

    const form = h('form', { class: 'rsvp-form', novalidate: true },
      h('div', { class: 'field' }, h('label', { for: 'rsvp-name', text: 'Your name' }), name),
      h('fieldset', { class: 'field choice' }, h('legend', { text: 'Will you be attending?' }),
        h('label', { class: 'opt' }, yes, h('span', { text: 'Joyfully accepts' })),
        h('label', { class: 'opt' }, no, h('span', { text: 'Regretfully declines' }))),
      countRow,
      extras,
      h('div', { class: 'field' }, h('label', { for: 'rsvp-msg', text: 'Message for the couple (optional)' }), msg),
      submit, status);

    const syncCount = () => { if (countRow) countRow.hidden = !yes.checked; extras.hidden = !yes.checked || !extras.childElementCount; };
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
          body: JSON.stringify({ name: n, attending: yes.checked, guests, message: msg.value.trim(), clientKey, details: yes.checked ? details() : undefined })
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
