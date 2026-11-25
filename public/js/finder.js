// /finder — optional guided Invitation Finder
import { h, observeReveal } from './site.js';
import { occasions, designs, occasionLabel } from '/engine/catalogue.js';

/* ── Invitation Finder (optional) ── */
const steps = [
  { name: 'occasion', q: 'What are you celebrating?', opts: occasions.map(o => [o.key, o.key === 'other' ? 'Something else' : o.label]) },
  { name: 'format', q: 'How will you share it?', opts: [['website', 'Interactive invitation link'], ['card', 'Image for WhatsApp'], ['pdf', 'Printable PDF'], ['any', 'Not sure yet']] },
  { name: 'style', q: 'Which style feels like you?', opts: [['Royal', 'Royal'], ['Traditional', 'Traditional'], ['Floral', 'Floral'], ['Minimal', 'Minimal'], ['Cinematic', 'Cinematic'], ['any', 'Surprise me']] },
  { name: 'must', q: 'Anything you’d love to include?', opts: [['rsvp', 'Guest RSVP'], ['gallery', 'Photo gallery'], ['schedule', 'Multiple functions'], ['music', 'Music'], ['any', 'Keep it simple']] }
];
const form = document.getElementById('finder-form');
const box = document.getElementById('finder-steps');
const nextBtn = document.getElementById('finder-next'), backBtn = document.getElementById('finder-back');
const bar = document.getElementById('finder-bar'), label = document.getElementById('finder-label');
const result = document.getElementById('finder-result'), actions = document.getElementById('finder-actions');
const sets = steps.map(s => h('fieldset', { hidden: true }, h('legend', { text: s.q }),
  h('div', { class: 'chips' }, s.opts.map(([v, l]) => h('label', { class: 'chip' }, h('input', { type: 'radio', name: s.name, value: v }), h('span', { text: l }))))));
box.append(...sets);
let step = 0;
const val = i => form.querySelector(`input[name="${steps[i].name}"]:checked`)?.value;
function render() {
  sets.forEach((f, i) => { f.hidden = i !== step; });
  backBtn.hidden = step === 0; nextBtn.disabled = !val(step);
  nextBtn.textContent = step === steps.length - 1 ? 'Show my designs' : 'Continue';
  bar.style.width = `${(step + 1) / steps.length * 100}%`; label.textContent = `Step ${step + 1} of ${steps.length}`;
}
function finish() {
  const occ = val(0), style = val(2);
  const avail = designs.filter(d => d.status === 'available');
  let matches = avail.filter(d => (occ === 'other' || d.occasion === occ) && (style === 'any' || d.style === style));
  if (!matches.length) matches = avail.filter(d => occ === 'other' || d.occasion === occ);
  const upcoming = designs.filter(d => d.status !== 'available' && d.occasion === occ);
  sets.forEach(f => { f.hidden = true; }); actions.hidden = true;
  bar.style.width = '100%'; label.textContent = 'Your suggestions';
  const restart = h('button', { type: 'button', class: 'btn-text', onclick: () => { form.reset(); step = 0; result.hidden = true; actions.hidden = false; render(); sets[0].querySelector('input').focus({ preventScroll: true }); } }, '↺ Start over');
  result.replaceChildren(
    h('h3', { text: matches.length ? 'Designs we think you’ll love' : `${occasionLabel(occ)} designs are on their way` }),
    ...matches.map(d => h('div', { class: 'match' },
      h('img', { src: `${d.cover}-400.webp`, alt: '', width: '400', height: '500', loading: 'lazy' }),
      h('div', {}, h('b', { text: d.name }), h('p', { text: d.summary }),
        h('div', { class: 'row' }, h('a', { class: 'btn btn-outline btn-sm', href: d.previewUrl }, 'Preview'), h('a', { class: 'btn btn-wine btn-sm', href: d.detailUrl }, 'View Details'))))),
    !matches.length ? h('p', { class: 'lead', text: upcoming.length ? `We’re crafting ${upcoming.map(u => u.name).join(', ')} right now. Meanwhile, explore our live designs.` : 'We’re designing for this occasion now. Meanwhile, explore our live designs.' }) : null,
    h('div', { class: 'row' }, h('a', { class: 'btn btn-outline btn-sm', href: occ && occ !== 'other' ? `/invitations?occasion=${occ}` : '/invitations' }, 'Browse all designs'), restart));
  result.hidden = false; result.focus({ preventScroll: true });
}
form.addEventListener('change', render);
form.addEventListener('submit', e => {
  e.preventDefault(); if (!val(step)) return;
  if (step < steps.length - 1) { step++; render(); sets[step].querySelector('input').focus({ preventScroll: true }); } else finish();
});
backBtn.addEventListener('click', () => { if (step > 0) { step--; render(); } });
render();
observeReveal();
