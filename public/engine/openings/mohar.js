// NYOTLY Invitation Engine — "Mohar" opening and page touches: a wedding that arrives as a letter on handmade paper.
// Opening: a deckled cotton-paper envelope tied with red silk thread and closed with a vermilion wax seal (a lotus in the
// wax). Tap the seal (or Enter / Space) → it presses, cracks in two and falls with the thread, the flap lifts towards
// you (its lehariya lining shows as it turns), the card inside rises out of the envelope and the couple's names are
// written on it (filled in only now); then the letter gives way to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (the card shown with the names, then a fade).
// Page (enhance, run by the guest page after it is drawn, with or without the opening): a save-the-date sealed with a
// perforated paper band that the guest tears open; a dress code for each function, drawn as a rack of outfits that
// change colour with the function's dress code; and the RSVP reply sealed into an envelope once it is sent.
// Artwork: scripts/art/mohar_paint.py. Only transform and opacity move (garment colours ease between functions).
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/mohar.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}
const fit = (el, s, base) => el.style.setProperty('--k', String(Math.min(1, base / Math.max(1, [...s].length))));

/**
 * opts: { config, music, names, dateText, content }
 * config.opening: { type: 'mohar', back, card, pocket, flap, flapIn, thread, sealL, sealR, note, kicker, kickerHi, cardKick, joiner, prompt, label }
 */
export function mountMohar(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const [a = '', b = ''] = (opts.names || []).map(n => String(n || '').trim());
  const when = String(opts.dateText || '').trim();
  const city = String(opts.content?.cover?.city || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'mh-ctrl mh-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'mh-ctrl mh-skip' }, 'Skip');
  const layer = (cls, src) => h('img', { class: 'mh-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' });

  const nA = h('b', { class: 'mh-n' }), nB = h('b', { class: 'mh-n' }), whenEl = h('span', { class: 'mh-when' });
  const words = h('div', { class: 'mh-words', 'aria-hidden': 'true' },
    h('span', { class: 'mh-ck', text: o.cardKick || 'The wedding of' }), nA, h('i', { class: 'mh-j', text: o.joiner || 'weds' }), nB, whenEl);
  const flap = h('div', { class: 'mh-flapw' }, layer('mh-flap', o.flap), layer('mh-flapin', o.flapIn),
    o.note ? h('span', { class: 'mh-note', 'aria-hidden': 'true', text: o.note }) : null);
  const tap = h('button', { type: 'button', class: 'mh-tap', 'aria-label': o.prompt || 'Break the seal' });

  const overlay = h('div', { class: 'env mh', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a letter sealed with wax' },
    h('div', { class: 'mh-plaque' },
      o.kickerHi ? h('span', { class: 'mh-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'mh-kick', text: o.kicker || 'A letter for you' })),
    h('div', { class: 'mh-stage' },
      h('span', { class: 'mh-shadow', 'aria-hidden': 'true' }), layer('mh-back', o.back), h('div', { class: 'mh-cardw' }, layer('mh-card', o.card), words), layer('mh-pocket', o.pocket),
      flap, layer('mh-thread', o.thread), layer('mh-seal mh-sl', o.sealL), layer('mh-seal mh-sr', o.sealR), tap),
    h('p', { class: 'mh-prompt' }, h('span', { class: 'mh-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap the seal to open'),
    h('div', { class: 'mh-ctrls' }, soundBtn, skip));

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => tap.focus({ preventScroll: true, focusVisible: false }));
    let started = false, closed = false;
    const timers = [];
    const set = c => overlay.classList.add('s-' + c);
    const at = (ms, c) => timers.push(setTimeout(() => set(c), ms));
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 600);
    };
    const open = () => {
      if (started) return; started = true;
      setTimeout(() => finish(true), 8000);           // a last net: the letter always gives way to the invitation
      music?.start();                                   // same user gesture
      nA.textContent = a; nB.textContent = b; fit(nA, a, 9); fit(nB, b, 9);   // the names exist only once the guest taps
      whenEl.textContent = [when, city].filter(Boolean).join(' · ');
      if (!b) words.classList.add('one');
      if (reduce()) { set('set'); at(3000, 'fade'); timers.push(setTimeout(() => finish(false), 3600)); return; }
      set('press');                                     // the seal is pressed
      at(220, 'crack');                                 // it cracks and falls with the thread
      at(520, 'open');                                  // the flap lifts towards you
      at(1250, 'rise');                                 // the card rises; the envelope slips away
      at(1750, 'name');                                 // the names are written on the card
      at(5600, 'lift');
      timers.push(setTimeout(() => finish(false), 6200));
    };
    // a tap anywhere opens the letter; once it is opening, another tap goes straight to the invitation, so nothing can hold
    // the guest on the envelope
    let t0 = 0;
    const go = e => {
      if (e.target.closest?.('.mh-ctrls')) return;
      if (!started) { t0 = Date.now(); open(); } else if (Date.now() - t0 > 700) finish(true);
    };
    tap.addEventListener('click', e => { e.stopPropagation(); go(e); });
    overlay.addEventListener('click', go);
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}

/* ── page touches ── */
// colours for a dress code, read from its own words ("Yellow & white", "Pastels", "Something bright"…)
const SHADES = [
  [/haldi|yellow|turmeric|mustard|lemon/i, ['#F2C230', '#FBE7A1', '#D99A1E']],
  [/mehendi|mehndi|green|emerald|sage|mint|olive/i, ['#5E8F3E', '#B9D49A', '#2F5E2A']],
  [/pastel|blush|powder|soft/i, ['#F4BFCB', '#CFE6D6', '#F8E1B4']],
  [/pink|rani|fuchsia|magenta|rose/i, ['#DB4C83', '#F5B3CB', '#A3165A']],
  [/red|maroon|vermilion|sindoor|crimson|bridal/i, ['#B3122B', '#E7A79A', '#6E0A18']],
  [/orange|saffron|kesari|marigold|peach/i, ['#EF8F1E', '#F8CE8E', '#B95A0E']],
  [/blue|navy|indigo|royal|teal/i, ['#2C4D8F', '#A9C3E8', '#18294F']],
  [/purple|lavender|lilac|violet|wine/i, ['#7A4BA0', '#D3C0EA', '#4A2667']],
  [/black|evening|formal|cocktail|tux/i, ['#24202B', '#C9973A', '#57506A']],
  [/white|ivory|cream|chikan|beige/i, ['#FBF6EE', '#E3D3B8', '#C9B48E']],
  [/gold|metallic|silver|shimmer/i, ['#C9973A', '#F0D58A', '#8A6118']],
  [/bright|festive|colour|color|traditional|ethnic/i, ['#B3122B', '#EF8F1E', '#2E8B57']]
];
const GENERIC = /black|evening|formal|cocktail|tux|bright|festive|colour|color|traditional|ethnic/i;
const shadesFor = t => { let hit = SHADES.filter(([re]) => re.test(t || '')); if (hit.length > 1) hit = hit.filter(([re]) => !GENERIC.test(re.source)) .concat(hit.filter(([re]) => GENERIC.test(re.source))); hit = hit.map(([, c]) => c); if (!hit.length) return ['#B3122B', '#F0D58A', '#6E0A18']; return hit.length > 1 ? [hit[0][0], hit[1][0], hit[0][2]] : hit[0]; };

const RACK = `<svg class="mh-rack-art" viewBox="0 0 400 250" aria-hidden="true">
<path d="M20 26 H380" stroke="#B88A3A" stroke-width="5" stroke-linecap="round"/><path d="M28 26 V246 M372 26 V246" stroke="#B88A3A" stroke-width="4"/><path d="M14 246 H46 M354 246 H386" stroke="#B88A3A" stroke-width="5" stroke-linecap="round"/>
<g class="mh-g" style="--d:0ms"><path d="M78 26 q0 8 -6 10 l-22 12 h56 l-22 -12 q-6 -2 -6 -10" fill="none" stroke="#8A6118" stroke-width="2"/>
 <path d="M58 48 h40 l4 30 h-48z" fill="var(--c1)"/><path d="M54 78 h48 l34 150 h-116z" fill="var(--c1)"/><path d="M20 216 h116 l4 12 h-124z" fill="var(--c3)"/><path d="M54 78 h48 l6 22 h-60z" fill="var(--c2)" opacity=".8"/>
 <path d="M60 100 L44 214 M78 100 V214 M96 100 L112 214" stroke="var(--c2)" stroke-width="1.4" opacity=".7"/></g>
<g class="mh-g" style="--d:70ms"><path d="M162 26 q0 8 -6 10 l-24 14 h60 l-24 -14 q-6 -2 -6 -10" fill="none" stroke="#8A6118" stroke-width="2"/>
 <path d="M134 50 h56 v14 h-56z" fill="var(--c2)"/><path d="M138 64 h48 l10 148 h-68z" fill="var(--c2)"/><path d="M134 64 L190 64 L150 200 L128 196z" fill="var(--c1)"/><path d="M128 192 l22 8 l-2 10 l-22 -8z" fill="var(--c3)"/></g>
<g class="mh-g" style="--d:140ms"><path d="M234 26 q0 8 -6 10 l-22 12 h56 l-22 -12 q-6 -2 -6 -10" fill="none" stroke="#8A6118" stroke-width="2"/>
 <path d="M208 48 h52 l10 28 l-8 6 l-4 -10 v116 h-48 v-116 l-4 10 l-8 -6z" fill="var(--c3)"/><path d="M228 48 h12 v140 h-12z" fill="var(--c2)" opacity=".75"/>
 <g fill="var(--c2)"><circle cx="234" cy="70" r="2.4"/><circle cx="234" cy="90" r="2.4"/><circle cx="234" cy="110" r="2.4"/><circle cx="234" cy="130" r="2.4"/></g></g>
<g class="mh-g" style="--d:210ms"><path d="M314 26 q0 8 -6 10 l-24 12 h60 l-24 -12 q-6 -2 -6 -10" fill="none" stroke="#8A6118" stroke-width="2"/>
 <path d="M286 48 h56 l12 34 l-10 6 l-6 -14 v140 h-48 v-140 l-6 14 l-10 -6z" fill="var(--c1)"/><path d="M286 48 h56 l-28 26z" fill="var(--c2)"/><path d="M292 200 h44 v14 h-44z" fill="var(--c2)" opacity=".7"/>
 <path d="M314 74 V214" stroke="var(--c3)" stroke-width="2"/></g>
</svg>`;

const BEADS = '/engine/templates/mohar-wedding-001/assets/beads';
const PETALS = ['/engine/templates/mohar-wedding-001/assets/petal-1.webp', '/engine/templates/mohar-wedding-001/assets/petal-2.webp', '/engine/templates/mohar-wedding-001/assets/petal-3.webp', '/engine/templates/mohar-wedding-001/assets/petal-4.webp'];

// a few rose petals drift down over the page (not in a still picture, not with reduced motion; eight at most)
function petals(root, content, still) {
  if (still || reduce() || document.querySelector('.mh-petals')) return;
  const layer = h('div', { class: 'mh-petals', 'aria-hidden': 'true' });
  for (let i = 0; i < 8; i++) {
    const el = h('i'); const r = (k) => ((Math.sin((i + 1) * 12.9898 * k) * 43758.5453) % 1 + 1) % 1;
    el.style.cssText = `--x:${Math.round(r(1) * 96)}%;--s:${Math.round(16 + r(2) * 14)}px;--t:${(11 + r(3) * 9).toFixed(1)}s;--d:${(-r(4) * 18).toFixed(1)}s;--w:${Math.round((r(5) - .5) * 120)}px;--p:url(${PETALS[i % 4]})`;
    layer.append(el);
  }
  document.body.append(layer);
}

function parseDate(iso) { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || ''); return m ? new Date(Date.UTC(+m[1], +m[2] - 1, +m[3], 12)) : null; }

function saveTheDate(root, content, still) {
  const d = parseDate(content.cover?.date); if (!d) return;
  const host = root.querySelector('.sec-countdown') || root.querySelector('.sec-invite'); if (!host || root.querySelector('.mh-std')) return;
  const day = String(d.getUTCDate()), mon = d.toLocaleString('en-IN', { month: 'long', timeZone: 'UTC' }), yr = String(d.getUTCFullYear()), wd = d.toLocaleString('en-IN', { weekday: 'long', timeZone: 'UTC' });
  const tear = h('button', { type: 'button', class: 'mh-tear', 'aria-label': `Tear open to see the date: ${wd}, ${day} ${mon} ${yr}` },
    h('span', { class: 'mh-date', 'aria-hidden': 'true' }, h('span', { class: 'mh-dw', text: wd }), h('b', { class: 'mh-dd', text: day }), h('span', { class: 'mh-dm', text: `${mon} ${yr}` })),
    h('span', { class: 'mh-band mh-b1', 'aria-hidden': 'true' }, h('span', { text: 'Save' })), h('span', { class: 'mh-band mh-b2', 'aria-hidden': 'true' }, h('span', { text: 'the date' })));
  const hint = h('p', { class: 'mh-hint', text: 'Tap to tear it open' });
  const box = h('div', { class: 'mh-std' }, h('p', { class: 'mh-std-k', text: 'Mark your calendar' }), tear, hint);
  const beadSrc = BEADS;
  const beads = h('div', { class: 'mh-beads', 'aria-hidden': 'true' }, ...[0, 1].map(() => h('img', { src: beadSrc + '-800.webp', srcset: `${beadSrc}-800.webp 800w, ${beadSrc}.webp 1600w`, sizes: '(min-width: 640px) 820px, 130vw', alt: '', width: '1600', height: '260', loading: 'lazy', decoding: 'async' })));
  const open = () => { if (box.classList.contains('torn')) return; box.classList.add('torn'); hint.textContent = `${wd}, ${day} ${mon} ${yr}`; document.dispatchEvent(new CustomEvent('nyotly:ev', { detail: { k: 'save-date' } })); };
  tear.addEventListener('click', open);
  let x0 = null; tear.addEventListener('pointerdown', e => { x0 = e.clientX; }); tear.addEventListener('pointermove', e => { if (x0 !== null && Math.abs(e.clientX - x0) > 24) { open(); x0 = null; } });
  if (still) box.classList.add('torn');
  const head = host.querySelector('.sec-head');
  head ? head.after(box) : host.prepend(box);
  box.after(beads);
}

function dressCode(root, content, still) {
  const items = (content.events?.items || []).filter(e => String(e.dressCode || '').trim());
  const after = root.querySelector('.sec-events'); if (!items.length || !after || root.querySelector('.sec-dress')) return;
  const rack = h('div', { class: 'mh-rack' }); rack.innerHTML = RACK;
  const note = h('p', { class: 'mh-dnote', role: 'status', 'aria-live': 'polite' });
  const paint = (e, i) => {
    const [c1, c2, c3] = shadesFor(`${e.dressCode} ${e.name}`);
    rack.style.setProperty('--c1', c1); rack.style.setProperty('--c2', c2); rack.style.setProperty('--c3', c3);
    note.replaceChildren(h('b', { text: e.name }), document.createTextNode(` · ${e.dressCode}`));
    chips.forEach((c, k) => c.setAttribute('aria-pressed', String(k === i)));
    if (!still && !reduce()) { rack.classList.remove('swing'); void rack.offsetWidth; rack.classList.add('swing'); }
  };
  const chips = items.map((e, i) => h('button', { type: 'button', class: 'mh-chip', 'aria-pressed': 'false', onclick: () => paint(e, i) }, h('span', { class: 'mh-sw', style: `--s:${shadesFor(`${e.dressCode} ${e.name}`)[0]}` }), e.name));
  const sec = h('section', { class: 'sec sec-dress', 'data-section': 'dress' },
    h('div', { class: 'sec-head' }, h('p', { class: 'eyebrow', text: 'What to wear' }), h('h2', { class: 'sec-title', text: 'Dress code' })),
    h('div', { class: 'mh-chips', role: 'group', 'aria-label': 'Choose a function' }, chips), rack, note);
  after.after(sec);
  paint(items[0], 0);
  if (document.documentElement.classList.contains('js-reveal')) sec.classList.add('in');
}

function sealedReply(root) {
  if (typeof MutationObserver === 'undefined') return;
  const sec = root.querySelector('.sec-rsvp'); const thanks = sec?.querySelector('.rsvp-thanks'); if (!thanks || sec.dataset.mh) return;
  sec.dataset.mh = '1';
  const env = h('div', { class: 'mh-sent', 'aria-hidden': 'true' }, h('span', { class: 'mh-sent-card' }), h('span', { class: 'mh-sent-pocket' }), h('span', { class: 'mh-sent-flap' }), h('span', { class: 'mh-sent-seal' }));
  const play = () => { if (thanks.hidden) { env.classList.remove('go'); return; } if (!thanks.contains(env)) thanks.prepend(env); env.classList.remove('go'); void env.offsetWidth; env.classList.add('go'); };
  new MutationObserver(play).observe(thanks, { attributes: true, attributeFilter: ['hidden'] });
}

/** Runs after the page is drawn, with or without the opening. */
export function enhance(root, { config, content, still } = {}) {
  if (!root || !content) return;
  loadCss(CSS);
  for (const part of [saveTheDate, dressCode, sealedReply, petals]) { try { part(root, content, still); } catch { /* a touch that cannot run leaves the page as it is */ } }
}
