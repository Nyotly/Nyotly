import { Motion } from '/motion/motion.js';
// NYOTLY Invitation Engine — RSVPModule.
import { h, longDate } from './render.js';
import { eventInstant } from './schema.js';
import { functionNames, guestLabel } from './library/host.js';
import { inviteLetter } from './library/letter.js';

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
const MEAL_LABEL = { veg: 'Vegetarian', nonveg: 'Non-vegetarian', vegan: 'Vegan', jain: 'Jain', other: 'Other' };
const FLABEL = { yes: 'Attending', no: 'Not attending', maybe: 'Maybe' };

/**
 * Factory for the RSVP section.
 * mode 'live'    → POST /api/i/:slug/rsvp
 * mode 'preview' → form works but nothing is sent
 * guest          → personal link: name fixed, party size within the host's allowance, earlier reply prefilled, can be changed
 * settings       → host's RSVP options (maybe, meals, per-function answers, custom questions, guest pass)
 */
export function rsvpSection({ slug, mode, guest = null, settings = null }) {
  const opt = settings?.rsvp || {};
  return (c, ctx) => {
    const deadline = c.deadline ? eventInstant(c.deadline, '23:59') : null;
    const closed = (deadline && Date.now() > deadline) || settings?.memories?.archived;
    const prior = mode === 'live' && !guest ? store.get(keyFor(slug)) : null;
    const reply = guest?.reply || null;
    const max = guest ? guest.allowed : c.allowGuestCount ? (c.maxGuests || 5) : 1;

    const status = h('p', { class: 'rsvp-status', role: 'status', 'aria-live': 'polite' });
    const name = guest ? null : h('input', { id: 'rsvp-name', name: 'name', required: true, maxlength: '80', autocomplete: 'name' });
    const radio = (v, label) => { const el = h('input', { type: 'radio', name: 'attending', value: v, id: `rsvp-${v}`, checked: reply?.response === v }); return [el, h('label', { class: 'opt' }, el, h('span', { text: label }))]; };
    const [yes, yesL] = radio('yes', 'Joyfully accepts'), [no, noL] = radio('no', 'Regretfully declines');
    const [maybe, maybeL] = opt.allowMaybe ? radio('maybe', 'Not sure yet') : [null, null];
    const answer = () => yes.checked ? 'yes' : no.checked ? 'no' : maybe?.checked ? 'maybe' : null;
    const count = h('input', { type: 'number', id: 'rsvp-count', name: 'guests', min: '1', max: String(max), value: String(reply?.count || 1), inputmode: 'numeric' });
    const countRow = max > 1 ? h('div', { class: 'field', id: 'rsvp-count-row' }, h('label', { for: 'rsvp-count', text: guest ? `How many of you will come? (invitation for up to ${max})` : `Number of guests (including you, up to ${max})` }), count) : null;
    const msg = h('textarea', { id: 'rsvp-msg', name: 'message', maxlength: '500', rows: '3' }); if (reply?.message) msg.value = reply.message;

    // functions: guest sees only those they are invited to
    const allFns = ctx?.content?.events?.show !== false ? functionNames(ctx?.content) : [];
    const myFns = guest?.functions?.length ? allFns.filter(f => guest.functions.includes(f)) : allFns;
    const say = f => guestLabel(ctx?.content, f);
    let fnRows = null, fnSel = [];
    if (opt.perFunction && myFns.length > 1) {
      fnSel = myFns.map((f, i) => {
        const sel = h('select', { id: `rsvp-fr-${i}`, 'aria-label': `${say(f)}: will you attend?` }, ['yes', 'no', ...(opt.allowMaybe ? ['maybe'] : [])].map(v => h('option', { value: v, text: FLABEL[v] })));
        const prev = reply?.functions?.[f]; if (prev?.r) sel.value = prev.r;
        return [f, sel];
      });
      fnRows = h('fieldset', { class: 'field choice rsvp-fns' }, h('legend', { text: 'Which functions will you attend?' }),
        fnSel.map(([f, sel]) => h('div', { class: 'rsvp-fn' }, h('label', { for: sel.id, text: say(f) }), sel)));
    }
    // older simple "which functions" checklist (design setting) when per-function answers are off
    const fns = !fnRows && c.askEvents ? myFns : [];
    const fnBoxes = fns.map((f, i) => h('input', { type: 'checkbox', id: `rsvp-fn-${i}`, value: f, checked: reply?.details?.functions ? reply.details.functions.includes(f) : true }));
    // meals
    const meals = opt.askMeal ? (opt.mealOptions || ['veg', 'nonveg']).map(k => { const el = h('input', { type: 'number', min: '0', max: String(max), value: String(reply?.meals?.[k] || 0), inputmode: 'numeric', id: `rsvp-meal-${k}` }); return [k, el]; }) : [];
    const mealRow = meals.length ? h('fieldset', { class: 'field choice rsvp-meals' }, h('legend', { text: 'Meal preference (how many of each)' }),
      meals.map(([k, el]) => h('div', { class: 'rsvp-fn' }, h('label', { for: el.id, text: MEAL_LABEL[k] || k }), el))) : null;
    // host's questions
    const qs = (opt.questions || []).map((q, i) => {
      const id = `rsvp-q-${i}`, prev = reply?.answers?.[q.id];
      let el;
      if (q.type === 'yesno') el = h('select', { id }, h('option', { value: '', text: 'Choose…' }), h('option', { value: 'yes', text: 'Yes' }), h('option', { value: 'no', text: 'No' }));
      else if (q.type === 'choice') el = h('select', { id }, h('option', { value: '', text: 'Choose…' }), q.options.map(o => h('option', { value: o, text: o })));
      else el = h('input', { id, type: 'text', maxlength: '300' });
      if (prev) el.value = prev;
      return [q, el, h('div', { class: 'field' }, h('label', { for: id, text: q.label + (q.required ? '' : ' (optional)') }), el)];
    });
    const txt = (id, label, ph, v) => { const el = h('input', { id, type: 'text', maxlength: '200', placeholder: ph || '' }); if (v) el.value = v; return [el, h('div', { class: 'field' }, h('label', { for: id, text: label }), el)]; };
    const yn = (id, label, v) => { const el = h('input', { type: 'checkbox', id, checked: !!v }); return [el, h('label', { class: 'opt opt-check' }, el, h('span', { text: label }))]; };
    const d0 = reply?.details || {};
    const [diet, dietRow] = c.askDiet ? txt('rsvp-diet', 'Dietary needs or allergies (optional)', 'e.g. Jain, no onion-garlic, nut allergy', d0.diet) : [null, null];
    const [access, accessRow] = c.askAccessibility ? txt('rsvp-access', 'Accessibility needs (optional)', 'e.g. wheelchair access', d0.accessibility) : [null, null];
    const [stay, stayRow] = c.askStay ? yn('rsvp-stay', 'I would like help with accommodation', d0.stay) : [null, null];
    const [travel, travelRow] = c.askTransport ? yn('rsvp-travel', 'I would like help with transport', d0.transport) : [null, null];
    const extras = h('div', { class: 'rsvp-extras' },
      fnRows,
      fns.length ? h('fieldset', { class: 'field choice' }, h('legend', { text: 'Which functions will you attend?' }), fns.map((f, i) => h('label', { class: 'opt opt-check' }, fnBoxes[i], h('span', { text: say(f) })))) : null,
      mealRow, qs.map(x => x[2]), dietRow, accessRow, stayRow || travelRow ? h('div', { class: 'field choice' }, stayRow, travelRow) : null);
    const details = () => {
      const d = {};
      if (fns.length) d.functions = fnBoxes.filter(b => b.checked).map(b => b.value);
      if (diet?.value.trim()) d.diet = diet.value.trim();
      if (access?.value.trim()) d.accessibility = access.value.trim();
      if (stay?.checked) d.stay = true;
      if (travel?.checked) d.transport = true;
      return Object.keys(d).length ? d : undefined;
    };
    const submitLabel = mode === 'preview' ? 'Submit (preview)' : reply ? 'Update my response' : 'Send my response';
    const submit = h('button', { type: 'submit', class: 'btn btn-burgundy' }, submitLabel);

    const form = h('form', { class: 'rsvp-form', novalidate: true },
      guest ? h('p', { class: 'rsvp-for' }, 'Responding for ', h('b', { text: guest.name }), guest.allowed > 1 ? ` · invitation for up to ${guest.allowed}` : '') :
        h('div', { class: 'field' }, h('label', { for: 'rsvp-name', text: 'Your name' }), name),
      h('fieldset', { class: 'field choice' }, h('legend', { text: 'Will you be attending?' }), yesL, noL, maybeL),
      countRow, extras,
      h('div', { class: 'field' }, h('label', { for: 'rsvp-msg', text: 'Message for the hosts (optional)' }), msg),
      submit, status);

    const sync = () => { const a = answer(); if (countRow) countRow.hidden = !a || a === 'no'; extras.hidden = !a || a === 'no' || !extras.childElementCount; if (mealRow) mealRow.hidden = a !== 'yes'; };
    form.addEventListener('change', sync); sync();

    let busy = false;
    let clientKey = uuid();
    const bad = (t, el) => { status.textContent = t; status.className = 'rsvp-status err'; el?.focus(); };
    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (busy) return;
      status.className = 'rsvp-status'; status.textContent = '';
      const n = guest ? guest.name : name.value.trim();
      const a = answer();
      if (!n) return bad('Please enter your name.', name);
      if (!a) return bad('Please choose whether you can attend.', yes);
      const guests = a === 'no' ? 0 : Math.max(1, Math.min(max, parseInt(count.value, 10) || 1));
      if (a !== 'no' && max > 1 && (parseInt(count.value, 10) || 0) > max) return bad(guest ? `Your invitation is for up to ${max} people. Please contact the hosts if more of you would like to come.` : `Up to ${max} guests, please.`, count);
      const mealsOut = {}; let mt = 0; for (const [k, el] of meals) { const v = parseInt(el.value, 10) || 0; if (v > 0) { mealsOut[k] = v; mt += v; } }
      if (a === 'yes' && mt > guests) return bad(`Meal choices add up to ${mt}, but you are ${guests}.`, meals[0]?.[1]);
      const answers = {}; for (const [q, el] of qs) { const v = el.value.trim(); if (v) answers[q.id] = v; else if (q.required && a !== 'no') return bad(`Please answer: ${q.label}`, el); }
      const functions = fnSel.length && a !== 'no' ? Object.fromEntries(fnSel.map(([f, sel]) => [f, { r: sel.value, n: guests }])) : undefined;
      if (mode === 'preview') { done(n, a, true, null); return; }
      busy = true; submit.disabled = true; submit.textContent = 'Sending…';
      try {
        const r = await fetch(`/api/i/${encodeURIComponent(slug)}/rsvp`, {
          method: 'POST', headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ g: guest?.token, name: n, response: a, attending: a === 'yes', guests, message: msg.value.trim(), clientKey,
            details: a !== 'no' ? details() : undefined, meals: a === 'yes' && mt ? mealsOut : undefined, answers: Object.keys(answers).length ? answers : undefined, functions })
        });
        const j = await r.json().catch(() => ({}));
        if (!r.ok) throw new Error(j.error || 'Something went wrong. Please try again.');
        if (!guest) store.set(keyFor(slug), { name: n, attending: a === 'yes', response: a, at: Date.now() });
        else guest.reply = { response: a, count: guests, meals: mealsOut, functions, answers, details: details(), message: msg.value.trim() };
        done(n, a, false, j.pass || null);
      } catch (err) {
        bad(err.message);
      } finally { busy = false; submit.disabled = false; submit.textContent = guest ? 'Update my response' : 'Send my response'; }
    });

    const thanks = h('div', { class: 'rsvp-thanks', hidden: true, tabindex: '-1' });
    function passView(code) {
      if (!code) return null;
      const box = h('div', { class: 'rsvp-pass' }, h('p', { class: 'rsvp-pass-t', text: 'Your entry pass' }), h('div', { class: 'rsvp-qr', 'aria-hidden': 'true' }),
        h('p', { class: 'rsvp-pass-code' }, 'Code ', h('b', { text: code.replace(/(.{4})/, '$1 ') })), h('p', { class: 'rsvp-pass-n', text: 'Show this at the entrance. A screenshot works too.' }));
      import('/js/dist/qr.js').then(m => box.querySelector('.rsvp-qr').append(m.qrSvg(`${location.origin}/p/${code}`))).catch(() => {});
      return box;
    }
    function done(n, a, preview, pass) {
      form.closest('.sec-rsvp')?.setAttribute('data-answer', a); if (busy || preview) document.dispatchEvent(new CustomEvent('nyotly:replied', { detail: a }));
      thanks.replaceChildren(
        h('p', { class: 'thanks-title', text: a === 'yes' ? `Thank you, ${n}!` : a === 'maybe' ? `Thank you, ${n} — we hope you can make it.` : `Thank you for letting us know, ${n}.` }),
        h('p', { text: preview ? 'Preview only — this response was not saved.' : a === 'yes' ? 'We can’t wait to celebrate with you.' : a === 'maybe' ? 'You can update your answer any time from this link.' : 'You will be missed.' }),
        ...[passView(pass)].filter(Boolean),
        guest ? h('button', { type: 'button', class: 'btn-text', onclick: () => { thanks.hidden = true; form.hidden = false; status.textContent = ''; } }, 'Change my response') :
          h('button', { type: 'button', class: 'btn-text', onclick: () => { clientKey = uuid(); form.reset(); sync(); thanks.hidden = true; form.hidden = false; status.textContent = ''; name.focus(); } }, 'Respond for another guest'));
      form.hidden = true; thanks.hidden = false; thanks.focus?.({ preventScroll: true });
      setTimeout(() => { const y = thanks.getBoundingClientRect().top; if (thanks.isConnected && !thanks.hidden && (y < 0 || y > innerHeight - 90)) thanks.scrollIntoView?.({ block: 'center' }); }, 160);   // the form was taller than the thank-you: keep it in view
      if (a === 'yes') requestAnimationFrame(() => { const r = thanks.getBoundingClientRect(); Motion.burst(r.left + r.width / 2, r.top + 30, { count: 40 }); });
    }

    const seal = h('button', { type: 'button', class: 'rsvp-seal', 'aria-expanded': 'false', 'aria-controls': 'rsvp-panel' }, h('span', { text: 'RSVP' }));
    const panel = h('div', { class: 'rsvp-panel', id: 'rsvp-panel', hidden: true }, form, thanks);
    seal.addEventListener('click', () => {
      const open = panel.hidden; panel.hidden = !open; seal.setAttribute('aria-expanded', String(open));
      if (open) { document.dispatchEvent(new CustomEvent('nyotly:ev', { detail: { k: 'rsvp_open' } })); (name || yes).focus({ preventScroll: true }); }
    });

    if (reply) { done(guest.name, reply.response, false, guest.pass); thanks.prepend(h('p', { class: 'rsvp-prev', text: 'Your response is saved.' })); }
    else if (prior) {
      form.hidden = true; thanks.hidden = false;
      thanks.append(h('p', { class: 'thanks-title', text: `You’ve already responded as ${prior.name}.` }),
        h('button', { type: 'button', class: 'btn-text', onclick: () => { store.del(keyFor(slug)); thanks.replaceChildren(); thanks.hidden = true; form.hidden = false; } }, 'Respond for another guest'));
    }

    const sec = h('section', { class: 'sec sec-rsvp' },
      h('h2', { class: 'sec-title', text: c.title }),
      inviteLetter({ content: ctx?.content, guest }),
      c.note ? h('p', { class: 'rsvp-note', text: c.note }) : null,
      deadline ? h('p', { class: 'rsvp-deadline', text: closed ? 'Responses are now closed.' : `Kindly respond by ${longDate(deadline)}` }) : null,
      closed ? (reply ? passView(guest.pass) : null) : [seal, h('p', { class: 'rsvp-hint', text: reply ? 'Tap the seal to see or change your response' : 'Tap the seal to respond' }), panel]);
    sec._guest = guest;   // for a design that writes the invitation message in its own style
    return sec;
  };
}
