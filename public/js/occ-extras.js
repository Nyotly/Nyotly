// Occasion pages: "Included with every invitation" and "How it works".
//   included · a red bahi-khata ledger; a gold thread stitches down its spine as you scroll, ticking each line it passes
//   how      · a phone that acts out the four steps — pick, the builder types your names, preview, share the link
// Everything listed here is a real feature of the invitation builder (engine/library/wedding.js, celebration.js) or the
// pricing page. Nothing is invented.
import { h, reduceMotion } from './site.js';

const still = () => reduceMotion.matches;
const em = t => h('em', { text: t });

const BASE = {
  opening: ['Animated opening', 'Envelope, temple doors, curtain — as in your design'],
  map: ['Venue with Google Maps', 'One-tap directions, landmark, more venues as tabs'],
  countdown: ['Live countdown', 'Days, hours and minutes to the moment'],
  gallery: ['Photos & music', 'A gallery, and music that plays when a guest taps'],
  rsvp: ['RSVP with headcount', 'See every reply; download the list as a spreadsheet'],
  info: ['Dress code & good to know', 'Parking, weather, timings, FAQs and help contacts'],
  edit: ['Edit any time', 'A private editing link — guests see updates when you save'],
  online: ['Online for 12 months', 'At least a year after your event'],
  guests: ['Nothing to install', 'No app, no account, no password for your guests']
};
const OWN = {
  wedding: [['names', 'Your names, any script', 'English, Hindi or any language, with a blessing line'], ['events', 'Every function', 'Haldi to Reception, each with its own day, venue and dress code'], ['family', 'Families, story & roots', 'Both families, how you met, village and gotra if you wish'], ['stay', 'Stay & travel', 'Hotels, transport and arrival help for outstation guests']],
  birthday: [['names', 'The birthday star', 'Their name, and a line like “turns 30” or “is one!”'], ['events', 'The party plan', 'Cake cutting, dinner, games — each with its time']],
  housewarming: [['names', 'Your family’s name', 'With a line such as “Griha Pravesh” or “New beginnings”'], ['events', 'Puja & programme', 'Muhurat, puja, lunch — each with its time'], ['stay', 'Stay & travel', 'For family travelling from out of town']],
  puja: [['names', 'The hosts', 'Your family’s name and the puja you are holding'], ['events', 'Programme', 'Katha, havan, aarti, prasad — each with its time']],
  baby: [['names', 'The little one & parents', 'Names, and a line such as “Naamkaran” or “Godh Bharai”'], ['events', 'Every ceremony', 'Godh Bharai to Naamkaran, each with its own day and venue']]
};
const ORDER = ['opening', 'names', 'events', 'map', 'countdown', 'family', 'gallery', 'rsvp', 'stay', 'info', 'edit', 'online', 'guests'];
const TICK = 'M5 12.5l4.2 4L19 7';
const tick = () => { const s = h('span', { class: 'ik-tick', 'aria-hidden': 'true' }); s.innerHTML = `<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10.5"/><path pathLength="1" d="${TICK}"/></svg>`; return s; };

export function included(slug) {
  const own = Object.fromEntries((OWN[slug] || OWN.birthday).map(([k, a, b]) => [k, [a, b]]));
  const rows = ORDER.map(k => own[k] || BASE[k]).filter(Boolean);
  const items = rows.map(([a, b], i) => h('li', { class: 'ik-row', style: `--i:${i}` },
    tick(),
    h('span', { class: 'ik-txt' }, h('b', { text: a }), h('small', { text: b }))));
  const thread = h('span', { class: 'ik-thread', 'aria-hidden': 'true' }, h('i'));
  const list = h('ol', { class: 'ik-list' }, items);
  const book = h('div', { class: 'ik-book' }, h('span', { class: 'ik-spine', 'aria-hidden': 'true' }, thread), h('div', { class: 'ik-page' },
    h('p', { class: 'ik-top' }, h('span', { lang: 'hi', text: 'शुभ लाभ' }), h('span', { text: `${rows.length} things, one link` })), list));
  const sec = h('section', { class: 'ik', 'aria-labelledby': `ik-h` },
    h('div', { class: 'wk-head' }, h('p', { class: 'rt-eye', text: 'Included with every invitation' }), h('h2', { class: 'rt-h', id: 'ik-h' }, 'Everything your guests ', em('need'), ', in one link'), h('p', { class: 'rt-p', text: 'Switch any section on or off in the builder. One invitation, one price.' })),
    book);
  // the thread follows the scroll: progress = how far the ledger has travelled up the screen
  if (still() || !('IntersectionObserver' in window)) { sec.classList.add('is-done'); return sec; }
  let on = false, raf = 0;
  const upd = () => {
    raf = 0; const r = list.getBoundingClientRect(), vh = innerHeight;
    const p = Math.max(0, Math.min(1, (vh * .78 - r.top) / (r.height || 1)));
    thread.style.setProperty('--p', p.toFixed(3));
    const lim = r.top + p * r.height;
    items.forEach(li => li.classList.toggle('is-on', li.getBoundingClientRect().top + 12 <= lim));
  };
  const onScroll = () => { if (on && !raf) raf = requestAnimationFrame(upd); };
  new IntersectionObserver(es => { on = es[0].isIntersecting; if (on) upd(); }).observe(sec);
  addEventListener('scroll', onScroll, { passive: true }); addEventListener('resize', onScroll);
  return sec;
}

/* ───────── how it works: the phone acts it out ───────── */
const TYPED = {
  wedding: [['Bride’s name', 'Janaki'], ['Groom’s name', 'Amit'], ['Wedding date', 'Sunday, 14 February']],
  birthday: [['Name', 'Amit'], ['Line below the name', 'turns 30'], ['Party date', 'Saturday, 6 March']],
  housewarming: [['Family name', 'Amit & Janaki'], ['Line below the name', 'Griha Pravesh'], ['Puja date', 'Sunday, 11 April']],
  puja: [['Hosts', 'Amit & Janaki'], ['Puja', 'Satyanarayan Katha'], ['Date', 'Thursday, 20 May']],
  baby: [['Parents', 'Amit & Janaki'], ['Ceremony', 'Naamkaran'], ['Date', 'Sunday, 13 June']]
};
export function howItWorks(slug, designs, allDesigns) {
  const mine = designs[0] || allDesigns[0]; if (!mine) return '';
  const price = mine.price || 499;
  const steps = [
    ['Choose a design', 'Preview any design in full, free. Press Buy on the one you love.'],
    ['The builder asks, you answer', 'Names, date, functions and venues — one simple step at a time.'],
    ['Preview as often as you like', 'Creating and editing is free. Change anything, see it instantly.'],
    ['Publish & share one link', `Publish for ₹${price}, then send it on WhatsApp. Replies arrive in My Invitations.`]
  ];
  const thumbs = [mine, ...allDesigns.filter(d => d.id !== mine.id)].slice(0, 4);
  const typed = TYPED[slug] || TYPED.birthday;
  const fields = typed.map(([l]) => h('span', { class: 'hw2-field' }, h('small', { text: l }), h('b', {})));
  const scr = [
    h('div', { class: 'hw2-s hw2-pick' }, h('p', { class: 'hw2-bar', text: 'Designs' }), h('div', { class: 'hw2-grid' }, thumbs.map((d, i) => h('span', { class: `hw2-th${i === 0 ? ' is-pick' : ''}` }, h('img', { src: `${d.cover}-400.webp`, alt: '', loading: 'lazy', width: '400', height: '500' })))), h('span', { class: 'hw2-buy', text: `Buy ₹${price}` })),
    h('div', { class: 'hw2-s hw2-form' }, h('p', { class: 'hw2-bar', text: 'Step 1 · Main details' }), ...fields, h('span', { class: 'hw2-next', text: 'Next →' })),
    h('div', { class: 'hw2-s hw2-prev' }, h('img', { src: `${mine.phone}-400.webp`, alt: '', loading: 'lazy', width: '400', height: '866', onerror: e => { e.target.src = `${mine.cover}-400.webp`; } }), h('span', { class: 'hw2-tag', text: 'Preview · free' })),
    h('div', { class: 'hw2-s hw2-chat' }, h('p', { class: 'hw2-bar hw2-wa', text: 'Family group' }),
      h('div', { class: 'hw2-msg' }, h('span', { class: 'hw2-card' }, h('img', { src: `${mine.cover}-400.webp`, alt: '', loading: 'lazy', width: '400', height: '500' }), h('b', { text: 'You’re invited 💌' }), h('small', { text: 'nyotly.com/i/…' })), h('i', { text: '✓✓' })))
  ];
  const screen = h('div', { class: 'hw2-screen' }, scr);
  const phone = h('div', { class: 'hw2-phone', 'aria-hidden': 'true' }, screen);
  const tabs = steps.map(([t, d], i) => h('button', { type: 'button', class: 'hw2-tab', role: 'tab', 'aria-selected': 'false', id: `hw2-t${i}` },
    h('span', { class: 'hw2-n', text: String(i + 1) }), h('span', { class: 'hw2-tt' }, h('b', { text: t }), h('small', { text: d })), h('span', { class: 'hw2-prog', 'aria-hidden': 'true' })));
  const list = h('div', { class: 'hw2-tabs', role: 'tablist', 'aria-label': 'How it works' }, tabs);
  let cur = -1, timer = 0, typing = 0, auto = true;
  const DUR = 3600;
  function type() {
    clearInterval(typing); fields.forEach(f => { f.lastChild.textContent = ''; f.classList.remove('is-on'); });
    if (still()) { fields.forEach((f, k) => { f.lastChild.textContent = typed[k][1]; }); return; }
    let k = 0, c = 0; fields[0].classList.add('is-on');
    typing = setInterval(() => {
      const full = typed[k][1]; fields[k].lastChild.textContent = full.slice(0, ++c);
      if (c >= full.length) { fields[k].classList.remove('is-on'); k++; c = 0; if (k >= fields.length) return clearInterval(typing); fields[k].classList.add('is-on'); }
    }, 85);
  }
  function show(i, user) {
    if (user) auto = false;
    cur = i; tabs.forEach((t, k) => { t.setAttribute('aria-selected', String(k === i)); t.classList.toggle('is-done', k < i); t.style.setProperty('--dur', auto && !still() ? `${DUR}ms` : '0ms'); });
    screen.dataset.s = String(i); scr.forEach((s, k) => s.classList.toggle('is-on', k === i));
    if (i === 1) type();
    clearTimeout(timer); if (auto && !still()) timer = setTimeout(() => show((i + 1) % steps.length), DUR);
  }
  tabs.forEach((t, i) => t.addEventListener('click', () => show(i, true)));
  list.addEventListener('keydown', e => { const k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key]; if (!k) return; e.preventDefault(); const n = (cur + k + 4) % 4; show(n, true); tabs[n].focus(); });
  const sec = h('section', { class: 'hw2', id: 'how-it-works', 'aria-labelledby': 'hw2-h' },
    h('div', { class: 'wk-head' }, h('p', { class: 'rt-eye', text: 'How it works' }), h('h2', { class: 'rt-h', id: 'hw2-h' }, 'Ready in ', em('four'), ' simple steps'), h('p', { class: 'rt-p', text: 'No designer needed, and nothing for your guests to install.' })),
    h('div', { class: 'hw2-body' }, phone, list));
  if ('IntersectionObserver' in window) new IntersectionObserver(es => { const v = es[0].isIntersecting; if (v && cur < 0) show(0); else if (!v) clearTimeout(timer); else if (auto && !still()) show(cur); }, { threshold: .35 }).observe(sec);
  else show(0);
  return sec;
}
