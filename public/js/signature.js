// Nyota Signature (/signature): the blank card that fills with the visitor's idea, and the message they send us. Nothing typed here is stored.
import { SITE, reduceMotion } from '/js/site.js';

const $ = id => document.getElementById(id), form = $('idea'), card = $('card'), art = $('art'), stage = $('open');
const val = id => $(id).value.trim(), radio = n => form.querySelector(`input[name="${n}"]:checked`);
const ART = {   // picture, where it sits on the card
  Wedding: ['corner-l tl', 'corner-r br', 'couple foot'], Birthday: ['bunting top', 'balloons side', 'cake foot'], 'Griha Pravesh': ['toran top', 'urli foot'],
  'Baby celebration': ['corner-l tl', 'cradle foot'], Puja: ['jasmine top', 'ganesh foot'], Other: ['corner-l tl', 'lotus foot'],
};
const LINE = { Wedding: 'Together with their families', Birthday: 'You are invited to the birthday of', 'Griha Pravesh': 'Come and bless our new home', 'Baby celebration': 'Come and bless our little one', Puja: 'With the blessings of Shri Ganesh', Other: 'You are warmly invited' };
const nice = d => d ? new Date(d + 'T00:00:00').toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' }) : '';

export function message(a) {
  const rows = [['Occasion', a.occ], ['Names', a.names], ['Date', a.date], ['City or venue', a.city], ['Colours', a.tone], ['Opening', a.open], ['What must be in it', a.wish]].filter(r => r[1]);
  return ['Hi NYOTLY, I would like a Nyota Signature invitation, designed only for me.', ...(rows.length ? ['', ...rows.map(r => `${r[0]}: ${r[1]}`)] : [])].join('\n');
}
const answers = () => {
  const o = radio('occ')?.value || '';
  return { occ: o === 'Other' ? val('f-other') || 'Something else' : o, names: val('f-names'), date: nice(val('f-date')), city: val('f-city'), tone: radio('tone')?.value, open: radio('open')?.value, wish: val('f-wish') };
};

function draw() {
  const occ = radio('occ')?.value || '', a = answers();
  if (occ !== card.dataset.occ) {
    card.dataset.occ = occ; art.replaceChildren();
    for (const [i, s] of (ART[occ] || []).entries()) { const im = new Image(), [n, at] = s.split(' '); im.src = `/img/signature/${n}.webp`; im.alt = ''; im.className = `a-${at} n-${n}`; im.style.setProperty('--i', i); art.append(im); }
  }
  $('other-row').hidden = occ !== 'Other';
  const started = occ || a.names || a.date || a.city || a.tone;
  card.classList.toggle('is-on', !!started);
  $('c-occ').textContent = started ? (occ === 'Other' && val('f-other')) || LINE[occ] || LINE.Other : '';
  $('c-names').textContent = started ? a.names || 'Your names' : '';
  $('c-when').textContent = started ? [a.date || 'Your day', a.city || 'Your place'].join(' · ') : '';
  card.dataset.tone = radio('tone')?.dataset.t || 'ivory';
  card.setAttribute('aria-label', started ? `A sketch of your invitation: ${[a.occ, a.names, a.date, a.city, a.tone].filter(Boolean).join(', ')}` : 'A blank invitation card, waiting for your idea');
  const days = val('f-date') ? (new Date(val('f-date') + 'T00:00:00') - Date.now()) / 864e5 : 99;
  $('soon').hidden = !(days < 4);
  const t = encodeURIComponent(message(a));
  $('s-wa').href = `https://wa.me/${SITE.whatsapp}?text=${t}`;
  $('s-mail').href = `mailto:support@nyotly.com?subject=${encodeURIComponent('Nyota Signature' + (a.occ ? ': ' + a.occ : ''))}&body=${t}`;
}

let timer;
function play(kind) {
  clearTimeout(timer); stage.className = 'sg-open'; stage.replaceChildren(); $('replay').hidden = !kind;
  if (!kind) return;
  const el = (c, src) => { const e = document.createElement(src ? 'img' : 'i'); e.className = c; if (src) { e.src = src; e.alt = ''; } return e; };
  stage.append(...({ doors: [el('d-l', '/img/signature/door-l.webp'), el('d-r', '/img/signature/door-r.webp')], curtain: [el('k-l'), el('k-r')], envelope: [el('e-body'), el('e-flap'), el('e-seal', '/seal.webp')] })[kind]);
  stage.classList.add(kind, 'is-shut');
  const wait = reduceMotion.matches ? 1400 : 900;
  timer = setTimeout(() => { stage.classList.add('is-opening'); timer = setTimeout(() => { stage.className = 'sg-open'; stage.replaceChildren(); }, reduceMotion.matches ? 50 : 1700); }, wait);
}

form.addEventListener('input', draw);
form.addEventListener('change', e => { draw(); if (e.target.name === 'open') play(e.target.dataset.o); });
form.addEventListener('submit', e => e.preventDefault());
$('replay').addEventListener('click', () => play(radio('open')?.dataset.o));
$('s-ig').addEventListener('click', () => {
  const say = t => { $('s-note').textContent = t; };
  (navigator.clipboard?.writeText(message(answers())) ?? Promise.reject()).then(() => say('Copied. Paste it into the Instagram chat and press send.'), () => say('Instagram is open. We could not copy your idea on this browser, so please type it there or use WhatsApp.'));
});
document.querySelectorAll('[data-chat]').forEach(a => { a.href = `https://wa.me/${SITE.whatsapp}?text=${encodeURIComponent(message({}))}`; });
const g = $('g-name'), fit = () => { g.style.width = Math.max(3, g.value.length + .2) * .43 + 'em'; }; g.addEventListener('input', fit); fit();
const t = new Date(); $('f-date').min = `${t.getFullYear()}-${String(t.getMonth() + 1).padStart(2, '0')}-${String(t.getDate()).padStart(2, '0')}`;
draw();
