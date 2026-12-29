import { Motion } from '/motion/motion.js';
// NYOTLY Invitation Engine — TemplateRenderer + InvitationSections.
// Builds the invitation DOM from (template config, content). Customer text is
// only ever inserted with textContent, never innerHTML.
import { toneFor } from './fields.js';
import { eventInstant } from './schema.js';
import { pageOrder } from './library/details.js';
import { inviteMessage } from './library/message.js';
import { forHost, mixedSides, sideOf, SIDE_LABEL } from './library/host.js';
import { details } from './details.js';

export function h(tag, attrs = {}, ...kids) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === 'class') el.className = v;
    else if (k === 'text') el.textContent = v;
    else if (k.startsWith('on')) el.addEventListener(k.slice(2), v);
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const k of kids.flat()) if (k != null && k !== false) el.append(k.nodeType ? k : document.createTextNode(String(k)));
  return el;
}
const svgNS = 'http://www.w3.org/2000/svg';
function svgEl(markup) { const t = document.createElement('template'); t.innerHTML = markup.trim(); return t.content.firstElementChild; } // static, trusted markup only

const TZ = 'Asia/Kolkata';
export const fmtDate = (d, opts) => new Intl.DateTimeFormat('en-IN', { timeZone: TZ, ...opts }).format(d);
export const longDate = d => fmtDate(d, { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
export const timeOf = d => fmtDate(d, { hour: 'numeric', minute: '2-digit', hour12: true }).replace(' ', ' ').toUpperCase();

/** Resolve an image reference to {src, srcset, alt, w, h}. */
export function defaultImageResolver(config) {
  const base = `/engine/templates/${config.id}/assets/`;
  return ref => {
    if (!ref) return null;
    if (ref.startsWith('asset:')) {
      const name = ref.slice(6), a = config.assets[name];
      if (!a) return null;
      if (a.src) return { src: a.src, alt: a.alt, w: a.w, h: a.h };   // a picture kept once, in the shared library
      return { src: `${base}${name}.webp`, srcset: `${base}${name}-800.webp 800w, ${base}${name}.webp 1600w`, alt: a.alt, w: a.w, h: a.h };
    }
    if (ref.startsWith('media:')) {
      const id = ref.slice(6);
      return { src: `/media/${id}`, srcset: `/media/${id}?s=t 800w, /media/${id} 2000w`, alt: '' };
    }
    return null;
  };
}

export function img(res, sizes, cls, alt) {
  if (!res) return null;
  const el = h('img', { class: ['img-fade', cls].filter(Boolean).join(' '), src: res.src, srcset: res.srcset || null, sizes, alt: alt ?? res.alt ?? '', width: res.w || null, height: res.h || null, loading: 'lazy', decoding: 'async' });
  const done = () => el.classList.add('is-loaded');
  if (el.complete && el.naturalWidth) done(); else { el.addEventListener('load', done, { once: true }); el.addEventListener('error', done, { once: true }); }
  return el;
}

const ornament = () => svgEl(`<svg class="orn" viewBox="0 0 240 24" aria-hidden="true"><path d="M8 12h86M146 12h86" stroke="currentColor" stroke-width=".8"/><path d="M120 3l6 9-6 9-6-9z" fill="currentColor"/><circle cx="102" cy="12" r="2" fill="currentColor"/><circle cx="138" cy="12" r="2" fill="currentColor"/><path d="M94 12c4-6 8-6 8 0M146 12c-4-6-8-6-8 0" fill="none" stroke="currentColor" stroke-width=".8"/></svg>`);
const archFrame = () => svgEl(`<svg class="cover-arch" viewBox="0 0 400 640" preserveAspectRatio="none" aria-hidden="true">
  <path d="M20 630V250C20 150 90 70 160 44c18-7 30-18 40-34 10 16 22 27 40 34 70 26 140 106 140 206v380" fill="none" stroke="currentColor" stroke-width="1.4" vector-effect="non-scaling-stroke"/>
  <path d="M34 630V256c0-92 64-166 130-190 16-6 27-16 36-29 9 13 20 23 36 29 66 24 130 98 130 190v374" fill="none" stroke="currentColor" stroke-width=".7" opacity=".6" vector-effect="non-scaling-stroke"/></svg>`);
const rose = () => svgEl(`<svg class="rose" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="11" fill="currentColor"/><path d="M24 15c5 2 6 8 1 10-4 2-8-2-5-6M18 22c-1 6 4 10 9 8" fill="none" stroke="rgba(0,0,0,.35)" stroke-width="1.4"/><path d="M24 35c-3 5-9 7-14 6 2-5 7-8 12-8M24 35c3 5 9 7 14 6-2-5-7-8-12-8" fill="#5E7A55"/></svg>`);

/* Names stay inside the design however long they are: long names get a smaller size class. */
/** Names for titles/sharing: "A & B", or just "A" for single-name designs (birthday star, host family). */
export const namesText = c => [c?.partnerA, c?.partnerB].map(x => String(x || '').trim()).filter(Boolean).join(' & ');

export function nameSpan(name, extra, who) {
  const n = String(name || '').trim(), len = [...n].length, longest = Math.max(0, ...n.split(/\s+/).map(w => [...w].length));
  const fit = len > 22 || longest > 15 ? 'nm-xxl' : len > 15 || longest > 12 ? 'nm-xl' : len > 10 || longest > 9 ? 'nm-l' : '';
  return h('span', { class: [fit, extra].filter(Boolean).join(' ') || null, style: `--w:${Math.max(4, longest)}`, text: n, 'data-nm': who || null, 'data-nm-x': who && extra ? extra : null });
}

/* The language of a short line in its own script, so it gets the right letters and screen readers say it properly. */
const SCRIPTS = [['hi', /[\u0900-\u097F]/], ['ur', /[\u0600-\u06FF]/], ['bn', /[\u0980-\u09FF]/], ['pa', /[\u0A00-\u0A7F]/], ['gu', /[\u0A80-\u0AFF]/], ['ta', /[\u0B80-\u0BFF]/], ['te', /[\u0C00-\u0C7F]/], ['kn', /[\u0C80-\u0CFF]/], ['ml', /[\u0D00-\u0D7F]/], ['he', /[\u0590-\u05FF]/]];
let blessingLang = null;
export const scriptLang = t => blessingLang || SCRIPTS.find(([, re]) => re.test(t))?.[0] || 'en';

/* Add to calendar: Google Calendar link + .ics file (Apple Calendar, Outlook, Android). */
const icsDate = d => d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
const icsText = t => String(t || '').replace(/\\/g, '\\\\').replace(/\n/g, '\\n').replace(/([,;])/g, '\\$1');
export function calendarLinks({ title, start, end, location, details }, compact) {
  if (!start) return null;
  const stop = end && end > start ? end : new Date(start.getTime() + 3 * 3600e3);
  const g = compact ? '' : `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(title)}&dates=${icsDate(start)}/${icsDate(stop)}${location ? '&location=' + encodeURIComponent(location) : ''}${details ? '&details=' + encodeURIComponent(details) : ''}`;
  const ics = () => {
    const body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//NYOTLY//Invitation//EN', 'CALSCALE:GREGORIAN', 'BEGIN:VEVENT',
      `UID:${icsDate(start)}-${Math.random().toString(36).slice(2)}@nyotly.com`, `DTSTAMP:${icsDate(new Date())}`, `DTSTART:${icsDate(start)}`, `DTEND:${icsDate(stop)}`,
      `SUMMARY:${icsText(title)}`, location ? `LOCATION:${icsText(location)}` : '', details ? `DESCRIPTION:${icsText(details)}` : '', 'END:VEVENT', 'END:VCALENDAR'].filter(Boolean).join('\r\n');
    const url = URL.createObjectURL(new Blob([body], { type: 'text/calendar;charset=utf-8' }));
    const a = h('a', { href: url, download: `${title.replace(/[^\w\s-]/g, '').trim().replace(/\s+/g, '-').toLowerCase() || 'event'}.ics` });
    document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 4000);
  };
  if (compact) return h('p', { class: 'cal-links cal-compact' },
    h('button', { type: 'button', class: 'cal-link', onclick: ics, 'aria-label': `Add ${title} to your calendar` }, '+ Add to calendar'));
  return h('p', { class: 'cal-links' },
    h('a', { class: 'cal-link', href: g, target: '_blank', rel: 'noopener noreferrer', 'aria-label': `Add ${title} to Google Calendar` }, 'Google Calendar'),
    h('span', { class: 'cal-sep', 'aria-hidden': 'true', text: '·' }),
    h('button', { type: 'button', class: 'cal-link', onclick: ics, 'aria-label': `Download ${title} as a calendar file (Apple, Outlook)` }, 'Apple / Outlook'));
}


/* ───── Timer (shared by the countdown section and each event card) ─────
   styles: classic | flip | rings | minimal. One interval per timer; stops at zero; cleaned up on destroy. */
export function timer(target, style = 'classic', ctx, opts = {}) {
  const units = opts.short ? [['d', 'Days', 864e5], ['h', 'Hours', 36e5], ['m', 'Min', 6e4]] : [['d', 'Days', 864e5], ['h', 'Hours', 36e5], ['m', 'Minutes', 6e4], ['s', 'Seconds', 1e3]];
  const max = { d: 365, h: 24, m: 60, s: 60 };
  const R = 26, C = 2 * Math.PI * R;
  const cells = units.map(([k, label]) => {
    const b = h('b', { text: '--' });
    let el, ring = null;
    if (style === 'rings') {
      ring = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
      const svgRoot = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      svgRoot.setAttribute('viewBox', '0 0 64 64'); svgRoot.setAttribute('aria-hidden', 'true'); svgRoot.classList.add('cd-ring');
      const track = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
      for (const c2 of [track, ring]) { c2.setAttribute('cx', '32'); c2.setAttribute('cy', '32'); c2.setAttribute('r', String(R)); }
      track.setAttribute('class', 'cd-ring-track'); ring.setAttribute('class', 'cd-ring-fill');
      ring.setAttribute('stroke-dasharray', `${C} ${C}`); ring.setAttribute('stroke-dashoffset', String(C));
      svgRoot.append(track, ring);
      el = h('div', { class: 'cd-cell' }, h('div', { class: 'cd-ring-box' }, svgRoot, b), h('span', { text: label }));
    } else if (style === 'flap') {
      const f = h('span', { class: 'm-flap cd-flap', 'aria-hidden': 'true' });
      el = h('div', { class: 'cd-cell' }, f, h('span', { text: label }));
      return { k, b: f, el, ring: null, last: null, flap: true };
    } else if (style === 'minimal') {
      el = h('span', { class: 'cd-cell' }, b, h('span', { text: label.toLowerCase() }));
    } else {
      el = h('div', { class: 'cd-cell' }, style === 'flip' ? h('span', { class: 'cd-card' }, b) : b, h('span', { text: label }));
    }
    return { k, b, el, ring, last: null };
  });
  const box = h('div', { class: `cd-grid cd-${style}${opts.short ? ' cd-short' : ''}`, role: 'timer', 'aria-live': 'off', 'aria-label': `Time remaining until ${longDate(target)}` }, cells.map(x => x.el));
  const done = h('p', { class: 'cd-done', hidden: true });
  const wrap = h('div', { class: 'cd-wrap' }, box, done);
  const tick = () => {
    const ms = target - Date.now();
    if (ms <= 0) { box.hidden = true; done.hidden = false; done.textContent = Date.now() - target < 864e5 ? 'Today is the day!' : `Celebrated on ${longDate(target)}`; return false; }
    const s = Math.floor(ms / 1000), v = { d: Math.floor(s / 86400), h: Math.floor(s / 3600) % 24, m: Math.floor(s / 60) % 60, s: s % 60 };
    for (const c3 of cells) {
      const val = v[c3.k]; if (val === c3.last) continue; c3.last = val;
      if (c3.flap) Motion.flap(c3.b, String(val).padStart(2, '0')); else c3.b.textContent = String(val).padStart(2, '0');
      if (c3.ring) c3.ring.setAttribute('stroke-dashoffset', String(C * (1 - Math.min(1, val / max[c3.k]))));
      if (style === 'flip' && c3.el.isConnected) { c3.el.classList.remove('flip'); void c3.el.offsetWidth; c3.el.classList.add('flip'); }
    }
    return true;
  };
  if (tick()) { const t = setInterval(() => { if (!tick()) clearInterval(t); }, opts.short ? 15000 : 1000); ctx?.cleanups?.push(() => clearInterval(t)); }
  return wrap;
}

/* ───── Events: one designed card per function ───── */
// Dress-code colour dots: read colour words in the dress code ("Shades of yellow", "Ivory and gold") and show matching swatches.
const DRESS_COLOURS = [['yellow', '#E9C23B'], ['haldi', '#E9C23B'], ['mustard', '#C99A22'], ['marigold', '#EE9B1E'], ['orange', '#E8822E'], ['saffron', '#EE8A1F'], ['peach', '#F4BE9C'],
  ['coral', '#EE7F6A'], ['red', '#B8242F'], ['maroon', '#741F2B'], ['wine', '#6B1E2E'], ['burgundy', '#6E1A2B'], ['pink', '#EBA0B5'], ['rose', '#D98A98'], ['blush', '#EDC3C3'], ['magenta', '#B0306A'],
  ['fuchsia', '#C13584'], ['lavender', '#B9A6D8'], ['lilac', '#C3A6D6'], ['purple', '#6C3D8F'], ['blue', '#3C64A8'], ['navy', '#1F2E55'], ['teal', '#1E7A78'], ['turquoise', '#3AB1B0'],
  ['mint', '#A8DCC0'], ['green', '#3E8A55'], ['emerald', '#1F7A55'], ['sage', '#A3B596'], ['olive', '#7A7B3A'], ['ivory', '#F6EEDB'], ['cream', '#F2E6C9'], ['white', '#FFFFFF'], ['beige', '#E3D2B4'],
  ['gold', 'linear-gradient(135deg,#F6E3A1,#C9A04A 55%,#8E6A22)'], ['silver', 'linear-gradient(135deg,#F4F4F4,#B8BCC2 55%,#80858C)'], ['black', '#1E1C1C'], ['grey', '#8E8E8E'], ['gray', '#8E8E8E'],
  ['pastel', ['#F6D6DE', '#D6E8DB', '#DCD6F0', '#F6E9C6']], ['jewel', ['#1F7A55', '#6B1E2E', '#1F2E55', '#C9A04A']], ['bright', ['#E9C23B', '#E8822E', '#C13584', '#3E8A55']]];
function dressDots(text) {
  const t = String(text || '').toLowerCase(), out = [];
  for (const [word, col] of DRESS_COLOURS) if (new RegExp(`\\b${word}`).test(t)) for (const c of [].concat(col)) if (!out.includes(c) && out.length < 5) out.push(c);
  if (!out.length) return null;
  return h('span', { class: 'dress-dots', 'aria-hidden': 'true' }, out.map(c => h('i', { style: `background:${c}` })));
}
function eventIcon(name, icons) {
  if (!icons) return null; const n = String(name || '').toLowerCase();
  const hit = Object.keys(icons).find(k => k.split('|').some(w => n.includes(w)));
  return hit ? h('img', { class: 'evs-icon', src: icons[hit], alt: '', width: 120, height: 120, loading: 'lazy', decoding: 'async' }) : null;
}

function eventSpotlight(c, items, ctx) {
  const cover = ctx.content.cover;
  const timerStyle = c.timer || 'minimal', mixed = mixedSides(items);
  return h('section', { class: 'sec sec-events sec-events-spotlight' }, secHead(c.title),
    h('div', { class: 'evs-list' }, items.map(e => {
      const style = ['classic', 'photo', 'arch', 'minimal'].includes(e.style) ? e.style : 'classic';
      const tone = toneFor(e.name, e.tone);
      const res = ctx.image(e.photo);
      const q = encodeURIComponent([e.venue, e.address].filter(Boolean).join(', '));
      const maps = e.mapsUrl || (e.venue || e.address ? `https://www.google.com/maps/search/?api=1&query=${q}` : null);
      const when = `${fmtDate(e.at, { weekday: 'long', day: 'numeric', month: 'long' })}`;
      const time = `${timeOf(e.at)}${e.endAt ? ' – ' + timeOf(e.endAt) : ''}`;
      const media = res ? h('div', { class: 'evs-media' }, img(res, '(min-width: 700px) 600px, 92vw', null, e.name)) : (style === 'photo' || style === 'arch' ? h('div', { class: 'evs-media evs-media-empty', 'aria-hidden': 'true' }) : null);
      return h('article', { class: `evs evs-${style} tone-${tone}${res ? ' has-photo' : ''}`, 'data-ev': e.id || null },
        media,
        h('div', { class: 'evs-body' },
          eventIcon(e.name, ctx.config.eventIcons),
          h('p', { class: 'evs-when', text: when }),
          h('h3', { class: 'evs-name', text: e.name }),
          h('p', { class: 'evs-time' }, h('time', { datetime: e.at.toISOString(), text: time })),
          mixed && sideOf(e) !== 'both' ? h('p', { class: 'evs-venue evs-side', text: SIDE_LABEL[sideOf(e)] }) : null,
          e.venue || e.address ? h('p', { class: 'evs-venue', text: [e.venue, e.address].filter(Boolean).join(', ') }) : null,
          e.dressCode ? h('p', { class: 'evs-dress' }, h('span', { text: 'Dress code' }), ' ', h('b', { text: e.dressCode }), ctx.config.dressDots ? dressDots(e.dressCode) : null) : null,
          e.description ? h('p', { class: 'evs-desc', text: e.description }) : null,
          timerStyle !== 'none' && e.at > Date.now() ? timer(e.at, timerStyle, ctx, { short: true }) : null,
          h('div', { class: 'evs-actions' },
            maps ? h('a', { class: 'evs-link', href: maps, target: '_blank', rel: 'noopener noreferrer' }, 'Directions') : null,
            ctx.config.calendar !== false ? calendarLinks({ title: `${e.name} · ${namesText(cover)}`, start: e.at, end: e.endAt, location: [e.venue, e.address].filter(Boolean).join(', '), details: ctx.shareUrl ? `Invitation: ${ctx.shareUrl}` : '' }, true) : null)));
    })));
}

export const para = (txt, cls) => txt ? h('div', { class: cls }, String(txt).split(/\n+/).map(t => h('p', { text: t }))) : null;
const tel = p => String(p || '').replace(/[^\d+]/g, '');
export const safeLink = u => { try { return new URL(u).protocol === 'https:' ? u : null; } catch { return null; } };
const kv = (label, val) => val ? h('div', { class: 'kv' }, h('dt', { text: label }), h('dd', { text: val })) : null;

export function secHead(title, eyebrow) {
  return h('header', { class: 'sec-head' }, eyebrow ? h('p', { class: 'eyebrow', text: eyebrow }) : null, h('h2', { class: 'sec-title', text: title }), ornament());
}

/** "Scratch to reveal the date": day · month · year under gold foil. Works with finger, mouse and keyboard; motion-free fallback. */
function scratchDate(at, o) {
  const parts = [[fmtDate(at, { day: 'numeric' }), 'Day'], [fmtDate(at, { month: 'long' }), 'Month'], [fmtDate(at, { year: 'numeric' }), 'Year']];
  const status = h('p', { class: 'sd-status', 'aria-live': 'polite', text: 'Scratch the gold to reveal the date' });
  const cells = parts.map(([v, k]) => {
    const cv = h('canvas', { class: 'sd-foil', 'aria-hidden': 'true' });
    const cell = h('button', { type: 'button', class: 'sd-cell', 'aria-label': `Reveal the ${k.toLowerCase()}` }, h('b', { text: v }), h('small', { text: k }), cv);
    let ctx2, done = false, last = null, painted = 0;
    const reveal = () => { if (done) return; done = true; cell.classList.add('is-open'); cell.setAttribute('aria-label', `${k}: ${v}`); if (cells.every(c => c.classList.contains('is-open'))) status.textContent = `Save the date — ${parts.map(p => p[0]).join(' ')}`; };
    const setup = () => {
      const r = cell.getBoundingClientRect(); if (!r.width) return;
      const dpr = Math.min(2, devicePixelRatio || 1); cv.width = r.width * dpr; cv.height = r.height * dpr; ctx2 = cv.getContext('2d'); ctx2.scale(dpr, dpr);
      const im = new Image(); im.onload = () => { ctx2.drawImage(im, 0, 0, r.width, r.height); ctx2.fillStyle = 'rgba(255,255,255,.18)'; ctx2.font = '600 11px system-ui'; ctx2.textAlign = 'center'; ctx2.fillText('✦', r.width / 2, r.height / 2 + 4); }; im.src = o.foil;
      ctx2.fillStyle = '#D6A94A'; ctx2.fillRect(0, 0, r.width, r.height);
    };
    const scratch = e => {
      if (!ctx2 || done) return; const r = cv.getBoundingClientRect(); const x = e.clientX - r.left, y = e.clientY - r.top;
      ctx2.globalCompositeOperation = 'destination-out'; ctx2.lineWidth = 26; ctx2.lineCap = 'round';
      ctx2.beginPath(); ctx2.moveTo(last ? last[0] : x, last ? last[1] : y); ctx2.lineTo(x, y); ctx2.stroke(); last = [x, y];
      if (++painted % 6 === 0) { const d = ctx2.getImageData(0, 0, cv.width, cv.height).data; let clear = 0; for (let i = 3; i < d.length; i += 16) if (d[i] === 0) clear++; if (clear / (d.length / 16) > .45) reveal(); }
    };
    cv.addEventListener('pointerdown', e => { cv.setPointerCapture?.(e.pointerId); last = null; scratch(e); });
    cv.addEventListener('pointermove', e => { if (e.buttons || e.pointerType === 'touch') scratch(e); });
    cv.addEventListener('pointerup', () => { last = null; });
    cell.addEventListener('click', e => { if (e.detail === 0) reveal(); });   // keyboard: Enter/Space reveals
    requestAnimationFrame(() => requestAnimationFrame(setup));
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) cell.addEventListener('click', reveal);
    return cell;
  });
  return h('div', { class: 'sd' }, h('div', { class: 'sd-row' }, cells), status);
}

export const sections = {
  cover(c, ctx) {
    const when = eventInstant(c.date, c.time, ctx.config.timezoneOffset);
    return h('section', { class: 'sec sec-cover', id: 'cover' },
      h('div', { class: 'cover-inner' },
        archFrame(),
        h('div', { class: 'cover-content' },
          c.heading ? h('p', { class: 'cover-heading', text: c.heading }) : null,
          h('h1', { class: 'cover-names' + (c.partnerB ? '' : ' is-single') }, nameSpan(c.partnerA, null, 'a'), c.partnerB ? h('span', { class: 'amp', text: '&' }) : null, c.partnerB ? nameSpan(c.partnerB, null, 'b') : null),
          c.subtitle ? h('p', { class: 'cover-sub', text: c.subtitle }) : null,
          ornament(),
          c.message ? h('p', { class: 'cover-msg', text: c.message }) : null,
          when ? h('p', { class: 'cover-date' }, h('time', { datetime: when.toISOString(), text: longDate(when) })) : null,
          when ? h('p', { class: 'cover-time', text: timeOf(when) }) : null,
          c.city ? h('p', { class: 'cover-city', text: c.city }) : null,
          ctx.config.calendar !== false && when ? calendarLinks({ title: `${namesText(c)}${c.calendarTitle ? ' · ' + c.calendarTitle : ''}`, start: when, location: c.city, details: ctx.shareUrl ? `Invitation: ${ctx.shareUrl}` : '' }) : null
        )
      ),
      h('a', { class: 'scroll-cue', href: '#after-cover' }, h('span', { text: 'Scroll down' }), h('i', { 'aria-hidden': 'true' }))
    );
  },

  countdown(c, ctx) {
    const target = eventInstant(ctx.content.cover.date, ctx.content.cover.time, ctx.config.timezoneOffset);
    if (!target) return null;
    return h('section', { class: 'sec sec-countdown' }, secHead(c.title), ctx.config.scratchDate ? scratchDate(target, ctx.config.scratchDate) : null, timer(target, c.style || ctx.config.countdownStyle || 'classic', ctx));
  },

  events(c, ctx) {
    const items = (c.items || []).map(e => ({ ...e, at: eventInstant(e.date, e.start, ctx.config.timezoneOffset), endAt: e.end ? eventInstant(e.date, e.end, ctx.config.timezoneOffset) : null }))
      .filter(e => e.at).sort((a, b) => a.at - b.at);
    if (!items.length) return null;
    if ((c.layout || ctx.config.eventsLayout || 'timeline') === 'spotlight') return eventSpotlight(c, items, ctx);
    const days = []; let cur = null;
    for (const e of items) { const key = e.date; if (!cur || cur.key !== key) { cur = { key, at: e.at, items: [] }; days.push(cur); } cur.items.push(e); }
    return h('section', { class: 'sec sec-events' }, secHead(c.title),
      days.map(d => h('div', { class: 'ev-day' },
        h('p', { class: 'ev-date', text: fmtDate(d.at, { weekday: 'long', day: 'numeric', month: 'long' }) }),
        h('ol', { class: 'ev-list' }, d.items.map(e => h('li', { class: 'ev' },
          h('div', { class: 'ev-time' }, h('time', { datetime: e.at.toISOString(), text: timeOf(e.at) }), e.endAt ? h('small', { text: `to ${timeOf(e.endAt)}` }) : null),
          h('div', { class: 'ev-mark' }, rose()),
          h('div', { class: 'ev-body' },
            h('h3', { text: e.name }),
            mixedSides(items) && sideOf(e) !== 'both' ? h('p', { class: 'ev-venue ev-side', text: SIDE_LABEL[sideOf(e)] }) : null,
            e.venue || e.address ? h('p', { class: 'ev-venue', text: [e.venue, e.address].filter(Boolean).join(', ') }) : null,
            e.description ? h('p', { class: 'ev-desc', text: e.description }) : null,
            ctx.config.calendar !== false ? calendarLinks({ title: `${e.name} · ${namesText(ctx.content.cover)}`, start: e.at, end: e.endAt, location: [e.venue, e.address].filter(Boolean).join(', '), details: ctx.shareUrl ? `Invitation: ${ctx.shareUrl}` : '' }, true) : null,
            img(ctx.image(e.photo), '(min-width: 700px) 300px, 60vw', 'ev-photo', e.name))
        )))
      ))
    );
  },

  venue(c, ctx) {
    const locs = (c.locations || []).filter(l => l.name || l.address);
    if (locs.length) return venueTabs(c, locs, ctx);
    if (!c.name && !c.address) return null;
    const q = encodeURIComponent([c.name, c.address].filter(Boolean).join(', '));
    const maps = c.mapsUrl || `https://www.google.com/maps/search/?api=1&query=${q}`;
    const dir = `https://www.google.com/maps/dir/?api=1&destination=${q}`;
    return h('section', { class: 'sec sec-venue' }, secHead(c.title),
      c.photo ? h('figure', { class: 'venue-photo' }, img(ctx.image(c.photo), '(min-width: 700px) 560px, 88vw', null)) : null,
      h('h3', { class: 'venue-name', text: c.name }),
      c.address ? h('p', { class: 'venue-addr', text: c.address }) : null,
      h('div', { class: 'venue-actions' },
        h('a', { class: 'btn btn-gold', href: maps, target: '_blank', rel: 'noopener noreferrer' }, 'Open in Maps'),
        h('a', { class: 'btn btn-line', href: dir, target: '_blank', rel: 'noopener noreferrer' }, 'Get directions')),
      c.note ? h('p', { class: 'venue-note', text: c.note }) : null
    );
  },

  gallery(c, ctx) {
    const items = (c.items || []).map(it => ({ ...it, res: ctx.image(it.photo) })).filter(it => it.res);
    if (!items.length) return null;
    if (ctx.config.gallery?.variant === 'arc') return galleryArc(c, items);
    const grid = h('div', { class: 'gal-grid' }, items.map((it, i) => h('button', { type: 'button', class: 'gal-item', 'aria-label': `Open photo ${i + 1}${it.caption ? ': ' + it.caption : ''}`, onclick: () => openLightbox(items, i) },
      img(it.res, '(min-width: 900px) 30vw, 46vw', null, it.caption || it.res.alt))));
    return h('section', { class: 'sec sec-gallery' }, secHead(c.title), grid);
  },

  family(c, ctx) {
    const members = (c.members || []).filter(m => m.name);
    if (!c.brideFamily && !c.groomFamily && !c.bridePhoto && !c.groomPhoto && !c.message && !c.intro && !members.length && !c.hosts) return null;
    const col = (t, txt, ph) => { const res = ctx.image(ph); return txt || res ? h('div', { class: 'fam-col' }, img(res, '(min-width: 700px) 260px, 86vw', 'fam-side-photo', t), h('h3', { text: t }), txt ? h('p', { text: txt }) : null) : null; };
    const side = k => members.filter(m => m.side === k), own = l => ctx.content.cover?.hostSide === 'groom' ? l.reverse() : l;   // the family sending the card comes first
    const memberList = (title, list) => list.length ? h('div', { class: 'fam-members' }, title ? h('h3', { text: title }) : null,
      h('ul', {}, list.map(m => h('li', { class: 'fam-m' }, img(ctx.image(m.photo), '96px', 'fam-photo', m.name), h('b', { text: m.name }), m.relation ? h('span', { text: m.relation }) : null)))) : null;
    return h('section', { class: 'sec sec-family' },
      c.blessing ? h('p', { class: 'blessing', lang: scriptLang(c.blessing), text: c.blessing }) : null,
      secHead(c.title),
      para(c.intro, 'fam-intro'),
      h('div', { class: 'fam-grid' }, ...own([col(c.brideTitle, c.brideFamily, c.bridePhoto), col(c.groomTitle, c.groomFamily, c.groomPhoto)])),
      ...own([memberList(c.brideTitle, side('bride')), memberList(c.groomTitle, side('groom'))]), memberList(null, side('both')),
      c.hosts ? h('p', { class: 'fam-hosts' }, h('span', { text: 'Hosted by ' }), h('b', { text: c.hosts })) : null,
      c.message ? h('p', { class: 'fam-msg', text: c.message }) : null);
  },

  rsvp(c, ctx) { return ctx.rsvp ? ctx.rsvp(c, ctx) : null; },

  // Formal invitation card: blessing, hosts' request, names (Video A “path → card”).
  invite(c, ctx) {
    const cv = ctx.content.cover;
    return h('section', { class: 'sec sec-invite' },
      h('div', { class: 'invite-card' },
        archFrame(),
        h('div', { class: 'invite-in' },
          c.blessing ? h('p', { class: 'invite-blessing', lang: scriptLang(c.blessing), text: c.blessing }) : null,
          c.greeting ? h('p', { class: 'invite-greeting', text: c.greeting }) : null,
          c.verse ? h('p', { class: 'invite-verse', text: c.verse }) : null,
          c.hosts ? h('p', { class: 'invite-hosts', text: c.hosts }) : null,
          c.request ? h('p', { class: 'invite-request', text: c.request }) : null,
          h('p', { class: 'invite-names' + (cv.partnerB ? '' : ' is-single') }, nameSpan(cv.partnerA, null, 'a'), cv.partnerB ? h('span', { class: 'amp', text: c.connector || '&' }) : null, cv.partnerB ? nameSpan(cv.partnerB, null, 'b') : null),
          ornament(),
          c.message ? h('p', { class: 'invite-msg', text: c.message }) : null)));
  },

  // Couple / hosts introduction with two portraits and a short story.
  couple(c, ctx) {
    const cv = ctx.content.cover;
    const person = (k, first) => {
      const name = c['name' + k] || first;
      const facts = [['Fondly called', c['nickname' + k]], ['Education', c['edu' + k]], ['Profession', c['work' + k]], ['Loves', c['hobbies' + k]], ['Speaks', c['langs' + k]], ['Roots', c['roots' + k]], ['Journey', c['journey' + k]], ['World', c['world' + k]], ['Little secrets', c['secrets' + k]]].filter(x => x[1]);
      const face = img(ctx.image(c['photo' + k]), '(min-width: 700px) 260px, 40vw', null, name) || h('span', { class: 'cp-initial', text: (name || '?').slice(0, 1) });
      if (ctx.config.coupleFlip) {
        // Tap the portrait: it turns over like a carved keepsake to show the person's own words on the back.
        const back = h('div', { class: 'cp-back', 'aria-hidden': 'true' }, h('span', { class: 'cp-back-ini', text: (name || '?').slice(0, 1) }), h('b', { text: name }),
          c['message' + k] ? h('q', { text: c['message' + k] }) : (c['bio' + k] ? h('span', { text: c['bio' + k] }) : null));
        const card = h('button', { type: 'button', class: 'cp-portrait cp-flip', 'aria-pressed': 'false', 'aria-label': `Turn over ${name || 'portrait'}` }, h('span', { class: 'cp-face' }, face), back);
        card.addEventListener('click', () => { const on = card.classList.toggle('is-flipped'); card.setAttribute('aria-pressed', String(on)); back.setAttribute('aria-hidden', String(!on)); });
        return h('figure', { class: 'cp-person' }, card, h('figcaption', {}, h('b', { text: name }), c['bio' + k] ? h('span', { text: c['bio' + k] }) : null,
          facts.length ? h('dl', { class: 'cp-facts' }, facts.map(([l, v]) => kv(l, v))) : null, h('small', { class: 'cp-hint', text: 'Tap the portrait to turn it' })));
      }
      return h('figure', { class: 'cp-person' },
        h('div', { class: 'cp-portrait' }, face),
        h('figcaption', {}, h('b', { text: name }), c['bio' + k] ? h('span', { text: c['bio' + k] }) : null,
          facts.length ? h('dl', { class: 'cp-facts' }, facts.map(([l, v]) => kv(l, v))) : null,
          c['message' + k] ? h('q', { class: 'cp-msg', text: c['message' + k] }) : null));
    };
    return h('section', { class: 'sec sec-couple' }, secHead(c.title),
      h('div', { class: 'cp-pair' }, person('A', cv.partnerA), h('span', { class: 'cp-amp', 'aria-hidden': 'true', text: '&' }), person('B', cv.partnerB)),
      c.story ? h('div', { class: 'cp-story' }, c.story.split(/\n+/).map(t => h('p', { class: 'line', text: t }))) : null,
      (c.littleThings || []).length ? h('div', { class: 'cp-little' }, h('h3', { class: 'cp-little-t', text: 'The little things that make us, us' }),
        h('dl', {}, c.littleThings.map(x => h('div', { class: 'cp-little-row' }, h('dt', { text: x.label }), h('dd', {}, h('span', { text: x.a || '—' }), h('span', { text: x.b || '—' })))))) : null);
  },

  // 3 · Our Story — first meeting, milestones (a gentle timeline), proposal, engagement
  story(c, ctx) {
    const ms = (c.milestones || []).filter(m => m.title);
    if (!c.intro && !c.firstMet && !ms.length && !c.proposal && !c.engagement && !c.coupleMessage) return null;
    const block = (title, txt) => txt ? h('div', { class: 'st-block' }, h('h3', { text: title }), para(txt, 'st-text')) : null;
    const video = safeLink(c.video);
    return h('section', { class: 'sec sec-story' }, secHead(c.title),
      para(c.intro, 'st-intro'),
      block('How we met', c.firstMet), block('First impressions', c.firstImpression),
      ms.length ? h('ol', { class: 'st-line' }, ms.map(m => h('li', { class: 'st-ms' }, img(ctx.image(m.photo), '(min-width: 700px) 280px, 70vw', 'st-photo', m.title),
        h('div', {}, m.when ? h('p', { class: 'st-when', text: m.when }) : null, h('h3', { text: m.title }), para(m.text, 'st-text'))))) : null,
      block('The proposal', c.proposal), block('The engagement', c.engagement),
      video ? h('p', { class: 'st-video' }, h('a', { class: 'btn btn-line', href: video, target: '_blank', rel: 'noopener noreferrer' }, 'Watch our video')) : null,
      c.coupleMessage ? h('blockquote', { class: 'st-quote', text: c.coupleMessage }) : null);
  },

  // 4 · Our Roots — ancestral places, gotra, heritage, traditions
  roots(c) {
    const sides = (c.sides || []).filter(x => x.label), trads = (c.traditions || []).filter(x => x.title);
    if (!sides.length && !trads.length && !c.intro) return null;
    const place = x => [x.village, x.hometown, x.district, x.state, x.country].filter(Boolean).filter((v, i, a) => a.indexOf(v) === i).join(', ');
    return h('section', { class: 'sec sec-roots' }, secHead(c.title), para(c.intro, 'rt-intro'),
      sides.length ? h('div', { class: 'rt-grid' }, sides.map(x => h('article', { class: 'rt-side' }, h('h3', { text: x.label }),
        place(x) ? h('p', { class: 'rt-place', text: place(x) }) : null,
        h('dl', { class: 'rt-facts' }, kv('Ancestral village', x.village), kv('Gotra', x.gotra), kv('Matrigotra', x.matrigotra), kv('Mool', x.mool)),
        para(x.heritage, 'rt-text')))) : null,
      trads.length ? h('div', { class: 'rt-trads' }, h('h3', { text: 'Our traditions' }), h('ul', {}, trads.map(x => h('li', {}, h('b', { text: x.title }), x.text ? h('span', { text: x.text }) : null)))) : null);
  },

  // 10 · Guest Hospitality & Stay — hotels, pickups, shuttles, hospitality contacts
  stay(c) {
    const hotels = (c.hotels || []).filter(x => x.name), shuttles = (c.shuttles || []).filter(x => x.route), people = (c.contacts || []).filter(x => x.name && x.phone);
    if (!hotels.length && !c.pickup && !shuttles.length && !people.length && !c.intro) return null;
    const maps = x => x.mapsUrl || (x.address || x.name ? `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent([x.name, x.address].filter(Boolean).join(', '))}` : null);
    return h('section', { class: 'sec sec-stay' }, secHead(c.title), para(c.intro, 'sy-intro'),
      hotels.length ? h('div', { class: 'sy-hotels' }, hotels.map(x => h('article', { class: 'sy-hotel' },
        h('h3', { text: x.name }), x.address ? h('p', { class: 'sy-addr', text: x.address }) : null,
        h('dl', { class: 'sy-facts' }, kv('Rooms', x.rooms), kv('Check-in', x.checkIn ? timeOf(new Date(`2000-01-01T${x.checkIn}:00+05:30`)) : ''), kv('Check-out', x.checkOut ? timeOf(new Date(`2000-01-01T${x.checkOut}:00+05:30`)) : '')),
        x.note ? h('p', { class: 'sy-note', text: x.note }) : null,
        h('div', { class: 'sy-actions' },
          maps(x) ? h('a', { class: 'ct-btn', href: maps(x), target: '_blank', rel: 'noopener noreferrer' }, 'Directions') : null,
          safeLink(x.bookingUrl) ? h('a', { class: 'ct-btn', href: safeLink(x.bookingUrl), target: '_blank', rel: 'noopener noreferrer' }, 'Book') : null,
          x.phone ? h('a', { class: 'ct-btn', href: `tel:${tel(x.phone)}` }, 'Call') : null)))) : null,
      c.pickup ? h('div', { class: 'sy-block' }, h('h3', { text: 'Pickup & drop' }), para(c.pickup, 'sy-text')) : null,
      shuttles.length ? h('div', { class: 'sy-block' }, h('h3', { text: 'Shuttles' }), h('ul', { class: 'sy-shuttles' }, shuttles.map(x => h('li', {}, h('b', { text: x.route }), x.times ? h('span', { text: x.times }) : null)))) : null,
      people.length ? h('div', { class: 'sy-block' }, h('h3', { text: 'Hospitality desk' }), h('ul', { class: 'ct-list' }, people.map(x => h('li', { class: 'ct' },
        h('div', { class: 'ct-who' }, h('b', { text: x.name }), x.role ? h('span', { text: x.role }) : null),
        h('div', { class: 'ct-actions' }, h('a', { class: 'ct-btn', href: `tel:${tel(x.phone)}`, 'aria-label': `Call ${x.name}` }, 'Call')))))) : null);
  },

  // “Things to know” for guests.
  info(c) {
    const items = (c.items || []).filter(i => i.title || i.text);
    if (!items.length) return null;
    return h('section', { class: 'sec sec-info' }, secHead(c.title),
      c.intro ? h('p', { class: 'info-intro', text: c.intro }) : null,
      h('ul', { class: 'info-list' }, items.map(i => h('li', { class: 'info-item', 'data-icon': i.icon || 'info' },
        h('span', { class: 'info-ico', 'aria-hidden': 'true' }, infoIcon(i.icon)),
        h('b', { text: i.title }), i.text ? h('span', { text: i.text }) : null))));
  },

  contacts(c, ctx) {
    const items = (c.items || []).filter(x => x.name && x.phone);
    const form = c.enquiry && ctx?.enquiry ? ctx.enquiry(c) : null;
    if (!items.length && !form) return null;
    const tel = p => p.replace(/[^\d+]/g, ''), wa = p => { const d = p.replace(/\D/g, ''); return d.length === 10 ? '91' + d : d; };
    return h('section', { class: 'sec sec-contacts' }, secHead(c.title), para(c.intro, 'ct-intro'),
      h('ul', { class: 'ct-list' }, items.map(x => h('li', { class: 'ct' },
        h('div', { class: 'ct-who' }, h('b', { text: x.name }), x.role ? h('span', { text: x.role }) : null),
        h('div', { class: 'ct-actions' },
          h('a', { class: 'ct-btn', href: `tel:${tel(x.phone)}`, 'aria-label': `Call ${x.name}` }, 'Call'),
          x.whatsapp !== false ? h('a', { class: 'ct-btn ct-wa', href: `https://wa.me/${wa(x.phone)}`, target: '_blank', rel: 'noopener noreferrer', 'aria-label': `WhatsApp ${x.name}` }, 'WhatsApp') : null)))), form);
  },

  faq(c) {
    const items = (c.items || []).filter(x => x.q);
    if (!items.length) return null;
    const cats = [...new Set(items.map(x => x.category).filter(Boolean))];
    const entry = x => h('details', { class: 'faq', 'data-text': `${x.q} ${x.a || ''}`.toLowerCase() }, h('summary', { text: x.q }), x.a ? h('p', { text: x.a }) : null);
    const groups = cats.length ? [...cats.map(cat => h('div', { class: 'faq-group' }, h('h3', { text: cat }), items.filter(x => x.category === cat).map(entry))),
      ...items.filter(x => !x.category).map(entry)] : items.map(entry);
    const list = h('div', { class: 'faq-list' }, groups);
    const none = h('p', { class: 'faq-none', hidden: true, text: 'No matching questions.' });
    const search = c.search ? h('input', { type: 'search', class: 'faq-search', placeholder: 'Search questions', 'aria-label': 'Search questions', oninput: e => {
      const q = e.target.value.trim().toLowerCase(); let n = 0;
      list.querySelectorAll('.faq').forEach(d => { const hit = !q || d.dataset.text.includes(q); d.hidden = !hit; if (hit) n++; });
      list.querySelectorAll('.faq-group').forEach(g2 => { g2.hidden = ![...g2.querySelectorAll('.faq')].some(d => !d.hidden); }); none.hidden = n > 0; } }) : null;
    return h('section', { class: 'sec sec-faq' }, secHead(c.title), search, list, none);
  },

  custom(c, ctx) {
    const items = (c.items || []).filter(x => x.title || x.text);
    if (!items.length) return null;
    const safe = u => { try { return new URL(u).protocol === 'https:' ? u : null; } catch { return null; } };
    return h('div', { class: 'sec-custom-group' }, items.map(x => h('section', { class: 'sec sec-custom' },
      secHead(x.title),
      img(ctx.image(x.photo), '(min-width: 700px) 560px, 90vw', 'custom-photo', x.title),
      x.text ? h('div', { class: 'custom-text' }, x.text.split(/\n+/).map(t => h('p', { text: t }))) : null,
      x.linkUrl && safe(x.linkUrl) ? h('a', { class: 'btn btn-line', href: safe(x.linkUrl), target: '_blank', rel: 'noopener noreferrer' }, x.linkLabel || 'Open link') : null)));
  },

  closing(c, ctx) {
    const url = ctx.shareUrl;
    const text = inviteMessage(ctx.content, { url, occasion: ctx.config?.occasion, id: ctx.config?.id });
    const status = h('p', { class: 'share-status', 'aria-live': 'polite' });
    const share = async () => {
      try {
        if (navigator.share) { await navigator.share({ title: namesText(ctx.content.cover), text }); return; }
        await navigator.clipboard.writeText(url); status.textContent = 'Link copied.';
      } catch (e) { if (e && e.name !== 'AbortError') status.textContent = url; }
    };
    return h('section', { class: 'sec sec-closing' },
      c.monogram ? h('p', { class: 'closing-mono', 'aria-hidden': 'true', text: c.monogram }) : null,
      h('h2', { class: 'closing-title', text: c.title }),
      c.message ? h('p', { class: 'closing-msg', text: c.message }) : null,
      c.blessings ? h('p', { class: 'closing-bless', text: c.blessings }) : null,
      c.coupleMessage ? h('p', { class: 'closing-couple', text: c.coupleMessage }) : null,
      c.signature ? h('p', { class: 'closing-sig', text: c.signature }) : null,
      ornament(),
      url && c.share !== false ? h('div', { class: 'share-row' },
        h('button', { type: 'button', class: 'btn btn-gold', onclick: share }, 'Share invitation'),
        h('a', { class: 'btn btn-line', href: `https://wa.me/?text=${encodeURIComponent(text)}`, target: '_blank', rel: 'noopener noreferrer' }, 'Share on WhatsApp')) : null,
      status,
      h('a', { class: 'made-with', href: '/' }, 'Created with ', h('b', { text: 'NYOTLY' })));
  }
};

const ICONS = {
  dress: 'M9 3l3 2 3-2 2 4-3 2v12H10V9L7 7z', weather: 'M12 3v2M5.6 5.6l1.4 1.4M3 12h2M17 12h4M12 8a4 4 0 0 1 3.9 4.9A3.5 3.5 0 0 1 15.5 20H8a4 4 0 0 1-.6-8A4 4 0 0 1 12 8z',
  parking: 'M5 3h14v18H5zM10 17V7h3a3 3 0 0 1 0 6h-3', stay: 'M3 18V8M3 14h18v4M21 18v-4a3 3 0 0 0-3-3h-7v3M7 11a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
  gift: 'M4 11h16v9H4zM3 7h18v4H3zM12 7v13M12 7c-2-4-6-3-5 0M12 7c2-4 6-3 5 0', food: 'M7 3v8M5 3v4a2 2 0 0 0 4 0V3M7 11v10M17 3c-2 0-3 3-3 6s1 3 3 3v9',
  transport: 'M5 16V7a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v9M5 16h14v2H5zM7 20v-2M17 20v-2M5 11h14M8 14h.01M16 14h.01', contact: 'M5 4h4l2 5-3 2a11 11 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z',
  info: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 11v6M12 7.5v.5',
  diet: 'M5 3v8a3 3 0 0 0 6 0V3M8 3v18M17 3c-2 0-3 3-3 7s1 4 3 4v7',
  medical: 'M10 3h4v7h7v4h-7v7h-4v-7H3v-4h7z',
  essentials: 'M5 8h14l-1.5 12h-11zM9 8a3 3 0 0 1 6 0',
  etiquette: 'M7 11V6a1.5 1.5 0 0 1 3 0v5M10 10V4.5a1.5 1.5 0 0 1 3 0V10M13 10V6a1.5 1.5 0 0 1 3 0v6c0 4-2.5 8-6 8s-5-2-6.5-5L3 12a1.4 1.4 0 0 1 2.3-1.6L7 13',
  kids: 'M12 7a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM8 22v-6l-2-1 2-6h8l2 6-2 1v6M10 22v-4h4v4',
  camera: 'M4 8h4l2-3h4l2 3h4v11H4zM12 17a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z',
  clock: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v5l3 2',
  accessible: 'M12 6a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM6 9h12M12 9v5M12 14l-3 7M12 14l3 7'
};
function infoIcon(k) { return svgEl(`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="${ICONS[k] || ICONS.info}"/></svg>`); }

function venueTabs(c, locs, ctx) {
  const mapFrame = h('iframe', { class: 'vn-map', title: 'Map', loading: 'lazy', referrerpolicy: 'no-referrer-when-downgrade', allowfullscreen: true });
  const card = h('div', { class: 'vn-card' });
  const tabs = h('div', { class: 'vn-tabs', role: 'tablist', 'aria-label': 'Venues' });
  const show = i => {
    const l = locs[i], q = encodeURIComponent([l.name, l.address].filter(Boolean).join(', '));
    [...tabs.children].forEach((b, j) => { b.setAttribute('aria-selected', String(i === j)); b.tabIndex = i === j ? 0 : -1; });
    if (c.showMap !== false) mapFrame.src = `https://maps.google.com/maps?q=${q}&z=15&output=embed`;
    card.replaceChildren(
      l.label ? h('p', { class: 'vn-label', text: l.label }) : null,
      h('h3', { class: 'venue-name', text: l.name }),
      l.address ? h('p', { class: 'venue-addr', text: l.address }) : null,
      h('div', { class: 'venue-actions' },
        h('a', { class: 'btn btn-gold', href: l.mapsUrl || `https://www.google.com/maps/search/?api=1&query=${q}`, target: '_blank', rel: 'noopener noreferrer' }, 'Open in Maps'),
        h('a', { class: 'btn btn-line', href: `https://www.google.com/maps/dir/?api=1&destination=${q}`, target: '_blank', rel: 'noopener noreferrer' }, 'Directions')));
  };
  locs.forEach((l, i) => tabs.append(h('button', { type: 'button', role: 'tab', class: 'vn-tab', onclick: () => show(i),
    onkeydown: e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { const j = (i + (e.key === 'ArrowRight' ? 1 : -1) + locs.length) % locs.length; show(j); tabs.children[j].focus(); } } }, l.label || l.name)));
  show(0);
  return h('section', { class: 'sec sec-venue sec-venue-tabs' }, secHead(c.title),
    locs.length > 1 ? tabs : null,
    h('div', { class: 'vn-wrap' }, c.showMap !== false ? h('div', { class: 'vn-map-box' }, mapFrame) : null, card),
    c.note ? h('p', { class: 'venue-note', text: c.note }) : null);
}

// Gallery as photos arranged on an arc around a title, then one feature photo (Video A).
function galleryArc(c, items) {
  const [feature, ...rest] = items;
  const ring = rest.slice(0, 8);
  return h('section', { class: 'sec sec-gallery sec-gallery-arc' },
    h('div', { class: 'arc-stage' },
      h('h2', { class: 'sec-title arc-title', text: c.title }),
      ring.map((it, i) => {
        const a = Math.PI * (1.08 + i * (0.84 / Math.max(1, ring.length - 1)));   // spread along the upper arc
        return h('button', { type: 'button', class: 'arc-photo', style: `--x:${(Math.cos(a) * 39 + 50).toFixed(1)}%;--y:${(Math.sin(a) * 40 + 60).toFixed(1)}%;--r:${((i % 2 ? 1 : -1) * (4 + i * 1.5)).toFixed(1)}deg;--i:${i}`,
          'aria-label': `Open photo${it.caption ? ': ' + it.caption : ''}`, onclick: () => openLightbox(items, i + 1) }, img(it.res, '160px', null, it.caption || it.res.alt));
      })),
    feature ? h('figure', { class: 'arc-feature' }, h('button', { type: 'button', 'aria-label': 'Open photo', onclick: () => openLightbox(items, 0) }, img(feature.res, '100vw', null, feature.caption || feature.res.alt)),
      feature.caption ? h('figcaption', { text: feature.caption }) : null) : null);
}

/* Lightbox (shared) */
function openLightbox(items, start) {
  let i = start;
  const image = h('img', { class: 'lb-img', alt: '' });
  const cap = h('p', { class: 'lb-cap' });
  const count = h('span', { class: 'lb-count' });
  const show = () => { const it = items[i]; image.src = it.res.src; image.alt = it.caption || it.res.alt || ''; cap.textContent = it.caption || ''; count.textContent = `${i + 1} / ${items.length}`; };
  const go = d => { i = (i + d + items.length) % items.length; show(); };
  const dlg = h('dialog', { class: 'lightbox', 'aria-label': 'Photo viewer' },
    h('button', { type: 'button', class: 'lb-close', 'aria-label': 'Close', onclick: () => dlg.close() }, '×'),
    h('button', { type: 'button', class: 'lb-nav lb-prev', 'aria-label': 'Previous photo', onclick: () => go(-1) }, '‹'),
    h('figure', {}, image, cap),
    h('button', { type: 'button', class: 'lb-nav lb-next', 'aria-label': 'Next photo', onclick: () => go(1) }, '›'),
    count);
  dlg.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(-1); if (e.key === 'ArrowRight') go(1); });
  let x0 = null;
  dlg.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  dlg.addEventListener('touchend', e => { if (x0 == null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) go(dx < 0 ? 1 : -1); x0 = null; });
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg); show(); dlg.showModal();
}

/**
 * Render an invitation.
 * opts: { config, content, image?, rsvp?, shareUrl?, isDemo? }
 * Returns { el, destroy }.
 */
/* Illustrated scene: layered artwork (depth for parallax) + the sections that sit on it.
   Presets are played by the story engine (/js/dist/story.js); without it the scene is a static backdrop. */
function buildScene(sc, config, eager) {
  const base = `/engine/templates/${config.id}/assets/`;
  const art = h('div', { class: 'scene-art', 'aria-hidden': 'true' },
    (sc.layers || []).map((l, i) => h('img', { class: `layer ${l.className || ''}`, 'data-depth': String(l.depth ?? i), alt: '', decoding: 'async',
      src: `${base}${l.src}-m.webp`, srcset: `${base}${l.src}-m.webp 1000w, ${base}${l.src}.webp 2400w`, sizes: l.sizes || '100vw',
      loading: eager ? 'eager' : 'lazy', fetchpriority: eager && i < 3 ? 'high' : null })),
    sc.glow ? h('div', { class: 'scene-glow' }) : null);
  return h('div', { class: `scene scene-${sc.id} mode-${sc.mode || 'backdrop'}`, 'data-preset': sc.preset || 'static' }, art, h('div', { class: 'scene-content' }));
}

export function renderInvitation(opts) {
  opts = { ...opts, content: forHost(opts.content) };
  const { config, content } = opts;
  const ctx = { ...opts, image: opts.image || defaultImageResolver(config), cleanups: [] };
  const root = h('article', { class: config.layout === 'story' ? 'inv inv-story' : 'inv', 'data-template': config.id });
  blessingLang = config.blessingLang || null;
  for (const k in config.look || {}) root.dataset['l' + k] = config.look[k];   // layout choices of kit designs (kit.css)
  if (opts.isDemo) root.append(h('p', { class: 'demo-badge', text: 'Demo invitation · sample content' }));
  let anchored = false, css;
  const sceneOf = key => (config.scenes || []).find(sc => sc.sections?.includes(key));
  const built = new Map();
  pageOrder(config, content).forEach((key, idx) => {
    const c = content[key];
    if (!c || (key !== 'cover' && c.show === false)) return;
    if (details[key]) { if (c.show !== true) return; css ||= document.querySelector('link[href="/engine/details.css"]') || document.head.appendChild(h('link', { rel: 'stylesheet', href: '/engine/details.css' })); }
    const el = details[key] ? details[key](c, ctx) : sections[key] && sections[key](c, ctx);
    if (!el) return;
    if (key !== 'cover' && !anchored) { el.id = 'after-cover'; anchored = true; }
    const eyebrow = config.eyebrows?.[key];
    const head = el.querySelector('.sec-head');
    const same = t => (t || '').toLowerCase().replace(/^the /, '').trim();   // “Where” over “Where” says nothing
    if (eyebrow && head && !head.querySelector('.eyebrow') && same(eyebrow) !== same(head.querySelector('.sec-title')?.textContent)) head.prepend(h('p', { class: 'eyebrow', text: eyebrow }));
    el.dataset.section = key;
    const wish = config.parts?.[key], at = /left|right/.test(wish) && (c.title || '').length > 24 ? 'top' : wish;   // a small moving picture from the design's own art (parts.js)
    if (at) {
      const spot = h('div', { class: 'pt', 'data-sec': key, 'aria-hidden': 'true' }); el.classList.add('has-pt', `pt-${at}`);
      if (head && (at === 'left' || at === 'right')) { const words = h('div', { class: 'pt-words' }, [...head.childNodes]); head.classList.add('has-pt-in'); head.append(spot, words); } else el.prepend(spot);
    }
    const decor = config.decor?.[key];
    if (decor?.length) { el.classList.add('has-decor'); el.prepend(h('div', { class: 'sec-decor', 'aria-hidden': 'true' }, decor.map(d => h('img', { class: d.cls || '', src: d.src, srcset: d.srcset || null, sizes: d.srcset ? (d.sizes || '100vw') : null, alt: '', decoding: 'async', draggable: 'false', loading: key === 'cover' ? 'eager' : 'lazy', fetchpriority: key === 'cover' && d.priority ? 'high' : null })))); }
    const sc = sceneOf(key);
    if (!sc) { root.append(el); return; }
    if (!built.has(sc.id)) { const w = buildScene(sc, config, idx === 0); built.set(sc.id, w); root.append(w); }
    built.get(sc.id).querySelector('.scene-content').append(el);
  });
  // a living cover keeps its first screen for the picture: “add to calendar” moves down to the countdown
  if (config.live) { const cal = root.querySelector('.sec-cover .cal-links'), cd = root.querySelector('.sec-countdown'); if (cal && cd) cd.append(cal); }
  if (config.live) import('./live.js').then(m => m.mountLive(root)).catch(() => {});   // the moving parts of the cover
  if (config.own) root.classList.add('inv-own');   // (a page that clips instead of scrolling, so art can stay with the screen)
  if (config.own) import(`/engine/templates/${config.id}/${config.dir ? `${config.dir}/` : ''}own.js`).then(m => m.page?.(root, { config, content, image: ctx.image, shareUrl: ctx.shareUrl, cleanups: ctx.cleanups, still: matchMedia('(prefers-reduced-motion: reduce)').matches })).catch(() => {});   // the page this design builds from the parts
  if (config.parts) import('./parts.js').then(m => m.mountParts(root, config.id)).catch(() => {});
  return { el: root, destroy: () => ctx.cleanups.forEach(f => f()) };
}
