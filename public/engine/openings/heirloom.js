// NYOTLY Invitation Engine — "Heirloom" opening: a sculptural keepsake card in folded paper (Heirloom Collection).
// Closed: a tall card wrapped by an arched top cap and two asymmetric wings (the left one bends in two hinged
// segments, each wing with a translucent vellum under it), tied with a silk cord under a wax seal pressed with the
// couple's initials. Tap the seal → it presses and lifts, the cord falls away, the cap folds back, the wings open one
// after the other, the card rises, the seal travels up and becomes the crest, and the card writes itself in: blessing,
// heading, the names letter by letter, date, place and family line. "View the invitation" (or a swipe up, or 4 s)
// dissolves it into the invitation. Music starts in the same tap. Skip · Escape · reduced motion (the opened card fades
// in; nothing folds) · lite mode on Save-Data or low-end phones (no vellum).
// GSAP drives it as one timeline when the motion layer is loaded (heirloomRitual); otherwise the CSS version runs.
// Without artwork (config.opening.art) it renders as the grey paper prototype with each panel labelled. With it: painted
// panels, an ivory paper card with two corner sprays, a gold wax seal pressed with live initials, and florets that drift
// down once the card rises.
// Every word is live text from the invitation's content; the artwork never carries text. Full names appear only after opening.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/heirloom.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(s => s.href && s.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

// clip shapes (percent of the element), drawn as polygons so the faces stay flat leaf layers inside the 3D groups
const N = 24, f2 = n => +n.toFixed(2);
const arch = (amp, y0 = 0) => Array.from({ length: N + 1 }, (_, i) => { const x = i / N; return [f2(x * 100), f2(y0 + amp * (1 - Math.sin(Math.PI * x)))]; });
const poly = pts => `polygon(${pts.map(([x, y]) => `${x}% ${y}%`).join(',')})`;
const flipX = pts => pts.map(([x, y]) => [f2(100 - x), y]);
const flipY = pts => pts.map(([x, y]) => [x, f2(100 - y)]);
const CARD = [...arch(5.5), [100, 100], [0, 100]];
const CAP = [...arch(16.2), ...Array.from({ length: N + 1 }, (_, i) => { const x = 1 - i / N; return [f2(x * 100), f2(82 + 18 * Math.sin(Math.PI * x))]; })];
const WR = [[12.5, 0], [100, 0], [100, 100], [0, 100]];          // right wing: leading edge leans in at the top
const WL1 = [[0, 0], [100, 0], [100, 100], [0, 100]];             // left wing, inner segment
const WL2 = [[0, 0], [52.9, 0], [100, 100], [0, 100]];            // left wing, outer segment: leading edge leans out at the foot
const VR = [[10, 0], [100, 0], [100, 100], [0, 100]];
const VL = [[0, 0], [80, 0], [100, 100], [0, 100]];

/** first letters of the two names, or the monogram the hosts set (kept short so it fits the seal) */
export function initials(content) {
  const mono = String(content?.closing?.monogram || '').trim();
  // the editor already keeps a monogram to 8 characters; cut by whole letters and never end on a lone '&'
  if (mono) return Array.from(mono.replace(/\s*&\s*/g, ' & ')).slice(0, 10).join('').replace(/\s*&\s*$/, '').trim();
  const first = s => (String(s || '').match(/[\p{L}\p{N}]/u) || [''])[0];   // skips brackets, quotes and titles' dots
  const c = content?.cover || {};
  return [first(c.partnerA), first(c.partnerB)].filter(Boolean).join(' & ').toUpperCase();
}

function time12(t) {
  const m = /^(\d{1,2}):(\d{2})/.exec(t || ''); if (!m) return '';
  const hh = +m[1], ap = hh < 12 ? 'AM' : 'PM';
  return `${(hh % 12) || 12}:${m[2]} ${ap}`;
}

/**
 * The keepsake card itself: paper, the frame lines and every word as live text from the content (blessing, heading,
 * names, date, time and place, family line). Used by the opening, and by a design's cover so the two match exactly.
 */
export function heirloomCard({ content = {}, dateText = '', art = {} } = {}) {
  const c = content.cover || {}, inv = content.invite || {};
  const blessing = inv.show !== false ? inv.blessing : '';   // the blessing belongs to the invitation section; hidden with it
  // the card's words: all live text from the content, revealed only after opening
  const nameLen = Math.max([...(c.partnerA || '')].length, [...(c.partnerB || '')].length);
  const nf = nameLen > 9 ? Math.max(.58, Math.pow(9 / nameLen, .85)) : 1;   // long names step down
  const names = h('h2', { class: 'hl-names', style: `--nf:${f2(nf)}`, tabindex: '-1' },
    h('span', { 'data-nm': 'a', lang: /[\u0900-\u097F]/.test(c.partnerA || '') ? 'hi' : null }, c.partnerA || ''),
    c.partnerB ? h('span', { class: 'hl-conn' }, inv.connector || 'weds') : null,
    c.partnerB ? h('span', { 'data-nm': 'b', lang: /[\u0900-\u097F]/.test(c.partnerB) ? 'hi' : null }, c.partnerB) : null);
  const place = [time12(c.time), c.city].filter(Boolean).join(' · ');
  const text = h('div', { class: 'hl-text' },
    blessing ? h('p', { class: 'hl-t hl-bless', lang: /[\u0900-\u097F]/.test(blessing) ? 'hi' : null }, blessing) : null,
    c.heading ? h('p', { class: 'hl-t hl-head' }, c.heading) : null,
    names,
    dateText ? h('p', { class: 'hl-t hl-date' }, dateText) : null,
    place ? h('p', { class: 'hl-t hl-place' }, place) : null,
    c.familyLine ? h('p', { class: 'hl-t hl-fam' }, c.familyLine) : null);
  // the CSS version staggers the words with transition delays
  let d = 0; [...text.querySelectorAll('.hl-t,[data-nm],.hl-conn')].forEach(el => { el.style.setProperty('--d', `${d.toFixed(2)}s`); d += el.matches('[data-nm]') ? .35 : .12; });

  const svgNS = 'http://www.w3.org/2000/svg';
  const frame = document.createElementNS(svgNS, 'svg');
  frame.setAttribute('class', 'hl-frame'); frame.setAttribute('viewBox', '0 0 100 100'); frame.setAttribute('preserveAspectRatio', 'none'); frame.setAttribute('aria-hidden', 'true');
  const framePath = (inset, amp) => { const p = document.createElementNS(svgNS, 'path');
    const top = arch(amp).map(([x, y]) => [inset + x * (100 - 2 * inset) / 100, inset * .6 + y]);
    p.setAttribute('d', `M${inset} ${100 - inset * .6} L${top.map(([x, y]) => `${f2(x)} ${f2(y)}`).join(' L')} L${100 - inset} ${100 - inset * .6} Z`);
    p.setAttribute('pathLength', '1'); return p; };
  frame.append(framePath(6, 5.5), framePath(8, 5.2));

  const corner = (k, src) => src ? h('i', { class: `hl-corner hl-corner-${k}`, 'aria-hidden': 'true', style: `background-image:url("${src}")` }) : null;
  const card = h('div', { class: `hl-card${art.paper ? ' hl-card-art' : ''}`, style: `clip-path:${poly(CARD)};-webkit-clip-path:${poly(CARD)}` },
    corner('t', art.cornerTop), corner('b', art.cornerBottom), frame, text);
  if (art.paper) card.style.backgroundImage = `url("${art.paper}")`;
  return { card, names };
}

/** the wax seal pressed with the couple's initials (a real button) */
export function heirloomSeal(content, art = {}) {
  const ini = initials(content);
  const seal = h('button', { type: 'button', class: 'hl-seal', 'aria-label': 'Open the invitation' },
    h('span', { class: 'hl-seal-face' }, h('span', { class: 'hl-ini', 'aria-hidden': 'true' },
      ...ini.split(' & ').flatMap((s, i) => i ? [h('i', {}, '&'), s] : [s]))));
  if (art.seal) seal.firstChild.style.backgroundImage = `url("${art.seal}")`;
  return seal;
}

/** The same seal as a crest on the invitation's cover (not a button). */
export function heirloomCrest(content, art = {}) {
  const ini = initials(content);
  const crest = h('div', { class: 'hl-crest', 'aria-hidden': 'true' }, h('span', { class: 'hl-crest-ini' },
    ...ini.split(' & ').flatMap((s, i) => i ? [h('i', {}, '&'), s] : [s])));
  if (art.seal) crest.style.backgroundImage = `url("${art.seal}")`;
  return crest;
}

/**
 * Dresses the standard cover of a design that uses the Heirloom opening: the wax-seal crest with live initials sits on
 * the card's arch (the paper, frame and corner sprays come from the design's theme.css). Does nothing for other openings,
 * so the guest page and the editor's previews can call it for every design.
 */
export function dressHeirloomCover(root, config, content) {
  if (config?.opening?.type !== 'heirloom') return;
  const inner = root?.querySelector('.sec-cover .cover-inner');
  if (!inner) return;
  inner.querySelector('.hl-crest')?.remove();
  inner.prepend(heirloomCrest(content, config.opening.art || {}));
}

/** a hinged panel: front (art or grey), edge (thickness) and back (embossed), each clipped to the same outline */
function panel(cls, pts, { art, label, axis = 'y', kids = [] } = {}) {
  const back = axis === 'x' ? flipY(pts) : flipX(pts);
  const face = (k, shape, extra) => h('div', { class: `hl-face ${k}`, style: `clip-path:${poly(shape)};-webkit-clip-path:${poly(shape)}` }, extra);
  const front = face('f', pts, [h('i', { class: 'hl-sh' }), label ? h('span', { class: 'hl-lbl' }, label) : null]);
  if (art) front.style.backgroundImage = `url("${art}")`;
  return h('div', { class: cls }, face('e', pts), face('b', back, h('i', { class: 'hl-sh' })), front, kids);
}

/**
 * config.opening: { type: 'heirloom', art?: { cap, left, right, seal, paper, cornerTop, cornerBottom, florets: [] }, prompt? }
 * (left and right are already cropped to the wing's shape, so one painting spans the two left segments without stretching)
 * opts: { config, music, content, dateText, motion }  — content is the invitation's saved content (live text)
 */
export function mountHeirloom(opts) {
  const { config, music, motion, dateText = '' } = opts;
  const content = opts.content || {};
  const o = config.opening || {};
  const art = o.art || {};

  const { card } = heirloomCard({ content, dateText, art });
  const seal = heirloomSeal(content, art);
  const leftWing = h('div', { class: 'hl-pan hl-wl' },
    panel('hl-seg hl-s1', WL1, { art: art.left, label: art.left ? null : '03 · left wing', kids: [panel('hl-seg hl-s2', WL2, { art: art.left })] }));
  // one painting spans both left segments: each shows its own part of it
  if (art.left) { const [f1] = leftWing.querySelectorAll(':scope > .hl-s1 > .f'), f2el = leftWing.querySelector('.hl-s2 > .f');
    f1.style.backgroundSize = '181.8% 100%'; f1.style.backgroundPosition = '0 0'; f2el.style.backgroundSize = '222.2% 100%'; f2el.style.backgroundPosition = '100% 0'; }
  const obj = h('div', { class: 'hl-obj' },
    h('i', { class: 'hl-shadow', 'aria-hidden': 'true' }),
    card,
    h('i', { class: 'hl-cast hl-cast-l', 'aria-hidden': 'true' }), h('i', { class: 'hl-cast hl-cast-r', 'aria-hidden': 'true' }),
    h('i', { class: 'hl-spill', 'aria-hidden': 'true' }),
    h('div', { class: 'hl-vel hl-vr', 'aria-hidden': 'true', style: `clip-path:${poly(VR)}` }),
    panel('hl-pan hl-wr', WR, { art: art.right, label: art.right ? null : '04 · right wing' }),
    h('div', { class: 'hl-vel hl-vl', 'aria-hidden': 'true', style: `clip-path:${poly(VL)}` }),
    leftWing,
    panel('hl-pan hl-cap', CAP, { art: art.cap, axis: 'x', label: art.cap ? null : '02 · top cap' }),
    h('div', { class: 'hl-cord hl-cord-l', 'aria-hidden': 'true' }),
    h('div', { class: 'hl-cord hl-cord-r', 'aria-hidden': 'true' }, h('i', { class: 'hl-tassel' })),
    h('i', { class: 'hl-glint', 'aria-hidden': 'true', style: `clip-path:${poly(CARD)}` }),
    seal);
  const tilt = h('div', { class: 'hl-tilt' }, obj);

  const soundBtn = h('button', { type: 'button', class: 'hl-ctrl hl-sound', 'aria-pressed': String(!!music?.wanted), 'aria-label': 'Music' }, music?.wanted ? '♪' : '♪̸');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'hl-ctrl hl-skip' }, 'Skip');
  const go = h('button', { type: 'button', class: 'hl-go' }, o.cta || 'View the invitation');
  const lite = navigator.connection?.saveData || (navigator.hardwareConcurrency || 8) <= 4;
  // florets that drift down once the card has risen (art only; fewer on lite phones; none with reduced motion)
  const fl = (art.florets || []).filter(Boolean);
  const petals = fl.length ? h('div', { class: 'hl-petals', 'aria-hidden': 'true' },
    ...Array.from({ length: lite ? 5 : 9 }, (_, i) => { const r = n => ((Math.sin((i + 1) * n) + 1) / 2);
      return h('i', { style: `background-image:url("${fl[i % fl.length]}");--x:${f2(4 + i * 92 / (lite ? 5 : 9) + r(7.1) * 8)}%;--s:${f2(18 + r(3.3) * 18)}px;--t:${f2(6.5 + r(5.7) * 4)}s;--dl:${f2(i * .55 + r(2.9) * .6)}s;--dx:${f2((r(4.4) - .5) * 120)}px;--r0:${Math.round(r(8.8) * 90 - 45)}deg;--r1:${Math.round(r(6.2) * 360 - 180)}deg` }); })) : null;
  const hasArt = !!(art.left || art.right || art.cap || art.seal || art.paper);
  const overlay = h('div', { class: `env hl${hasArt ? ' hl-art' : ''}${lite ? ' hl-lite' : ''}`, role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Invitation card',
      style: art.paper ? `--paper-img:url("${art.paper}")` : null },
    h('div', { class: 'hl-stage' }, tilt),
    petals,
    h('p', { class: 'hl-prompt' }, o.prompt || 'Tap the seal to open'),
    h('div', { class: 'hl-cta' }, go, h('i', { class: 'hl-cue', 'aria-hidden': 'true' })),
    h('div', { class: 'hl-ctrls' }, soundBtn, skip));

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪' : '♪̸'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => seal.focus({ preventScroll: true, focusVisible: false }));

    let started = false, ready = false, closed = false, tl = null, out = null, auto = 0, gsapRun = false;
    const timers = [];
    const set = s => overlay.classList.add('s-' + s);
    const at = (ms, fn) => timers.push(setTimeout(fn, ms));
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout); clearTimeout(auto); tl?.kill(); out?.kill();
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); const n = document.querySelector('.cover-names'); if (n) { n.tabIndex = -1; n.focus({ preventScroll: true }); } }, fast ? 250 : (out ? 0 : 720));
    };
    // the guest has read the card: it dissolves into the invitation (wings slide away first when GSAP runs)
    const proceed = () => {
      if (!ready || closed) return; ready = false; clearTimeout(auto);
      const m = motion?.();
      if (gsapRun && m?.heirloomDepart && !reduce()) { out = m.heirloomDepart(overlay, { onDone: () => finish(false) }); return; }   // only after a GSAP opening
      finish(false);
    };
    const onReady = () => {
      ready = true;
      set('cta');
      requestAnimationFrame(() => go.focus({ preventScroll: true, focusVisible: false }));
      auto = setTimeout(proceed, o.autoMs ?? 4000);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      tilt.style.transform = '';
      if (reduce()) {                                   // nothing folds: the opened card fades in
        set('press'); set('calm');
        at(420, () => { set('calm2'); set('text'); });
        at(1000, onReady);
        return;
      }
      const m = motion?.();
      if (m?.heirloomRitual) { set('press'); gsapRun = true; tl = m.heirloomRitual(overlay, { onReady }); return; }
      set('press');                                     // 1 · seal pressed, prompt steps back
      at(160, () => set('lift'));                       // 2 · seal lifts, the cord falls away
      at(400, () => set('open'));                       // 3 · cap folds back, wings open one after the other
      at(1900, () => { set('rise'); set('petals'); });  // 4 · card rises, seal becomes the crest, frame draws in, florets fall
      at(2600, () => set('text'));                      // 5 · the card writes itself in
      at(4500, onReady);                                // 6 · "View the invitation"
    };
    seal.addEventListener('click', open);
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.hl-ctrls')) open(); });
    go.addEventListener('click', e => { e.stopPropagation(); proceed(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
    // a swipe up or a scroll down also moves on, once the card is written
    let y0 = null;
    overlay.addEventListener('touchstart', e => { y0 = e.touches[0].clientY; }, { passive: true });
    overlay.addEventListener('touchend', e => { if (y0 != null && y0 - e.changedTouches[0].clientY > 40) proceed(); y0 = null; }, { passive: true });
    overlay.addEventListener('wheel', e => { if (e.deltaY > 12) proceed(); }, { passive: true });
    // before the tap, a finger or mouse tilts the card a little (up to 3°)
    if (!reduce()) overlay.addEventListener('pointermove', e => {
      if (started || e.pointerType === 'touch') return;
      const rx = (.5 - e.clientY / innerHeight) * 6, ry = (e.clientX / innerWidth - .5) * 6;
      tilt.style.transform = `rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg)`;
    });
  }));
}
