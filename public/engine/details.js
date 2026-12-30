// NYOTLY Invitation Engine — the extra details of a page (library/details.js): each has a layout and a small act of its own, in the design's
// colours and letters. A part with nothing in it draws nothing.
import { h, secHead, para, img, safeLink, scriptLang, fmtDate, timeOf } from './render.js';
import { eventInstant } from './schema.js';
import { detailName } from './library/details.js';

const lum = c => { const v = (c.match(/[\d.]+/g) || []).map(Number), k = c.startsWith('color(') ? v.slice(0, 3) : v.slice(0, 3).map(x => x / 255), [r, g, b] = k.map(x => x <= .04 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; };
/* the design's card colour suits the words on it, or the panels take a tint instead */
const fit = (el, n = 0) => { if (!el.isConnected) return n < 240 && requestAnimationFrame(() => fit(el, n + 1)); const w = el.ownerDocument.defaultView, p = el.appendChild(h('i', { hidden: true, style: 'background:var(--dc)' })), t = lum(w.getComputedStyle(el).color), b = lum(w.getComputedStyle(p).backgroundColor); p.remove(); el.classList.toggle('is-tint', (Math.max(t, b) + .05) / (Math.min(t, b) + .05) < 4); };
const sec = (key, c, ctx, ...kids) => { const el = h('section', { class: `sec sec-${key} dt` }, secHead(c.title || detailName(ctx.config, key)), ...kids); requestAnimationFrame(() => { fit(el); const l = document.querySelector('link[href="/engine/details.css"]'); l && !l.sheet && l.addEventListener('load', () => fit(el), { once: true }); }); return el; };
const out = (url, text, cls = 'btn btn-line') => { const u = safeLink(url); return u ? h('a', { class: cls, href: u, target: '_blank', rel: 'noopener noreferrer' }, text) : null; };
const clock = t => t ? timeOf(new Date(`2000-01-01T${t}:00+05:30`)) : '';
const initial = n => h('span', { class: 'dt-initial', 'aria-hidden': 'true', text: (n || '?').trim().slice(0, 1) });

export const details = {
  // a portrait; the facts turn over one by one when touched
  star(c, ctx) {
    const facts = (c.facts || []).filter(f => f.k && f.v), pic = ctx.image(c.photo); if (!pic && !c.line && !c.text && !facts.length) return null;
    return sec('star', c, ctx, h('div', { class: 'dt-star' }, h('div', { class: `dt-portrait${pic ? '' : ' is-letter'}` }, img(pic, '(min-width: 700px) 320px, 62vw', null, ctx.content.cover.partnerA) || initial(ctx.content.cover.partnerA)),
      h('div', { class: 'dt-star-w' }, c.line ? h('p', { class: 'dt-line', text: c.line }) : null, para(c.text, 'dt-text'))),
      facts.length ? h('ul', { class: 'dt-facts' }, facts.map(f => { const b = h('button', { type: 'button', class: 'dt-fact', 'aria-expanded': 'false', onclick: () => { b.setAttribute('aria-expanded', String(!b.classList.toggle('is-shut'))); } }, h('span', { class: 'dt-q', text: f.k }), h('b', { class: 'dt-a', text: f.v })); b.setAttribute('aria-expanded', 'true'); return h('li', {}, b); })) : null);
  },
  // the years side by side: swipe through them, the bar below shows how far
  journey(c, ctx) {
    const l = (c.items || []).filter(x => x.title); if (!l.length) return null; const bar = h('i');
    const row = h('ol', { class: 'dt-years', tabindex: '0', 'aria-label': 'Swipe through the moments', onscroll: () => { const m = row.scrollWidth - row.clientWidth; bar.style.transform = `scaleX(${m > 0 ? .12 + .88 * row.scrollLeft / m : 1})`; } },
      l.map(x => h('li', { class: 'dt-year' }, img(ctx.image(x.photo), '(min-width: 700px) 300px, 74vw', 'dt-year-pic', x.title), x.when ? h('p', { class: 'dt-when', text: x.when }) : null, h('h3', { text: x.title }), para(x.text, 'dt-text'))));
    return sec('journey', c, ctx, para(c.intro, 'dt-intro'), row, l.length > 1 ? h('p', { class: 'dt-bar', 'aria-hidden': 'true' }, bar) : null);
  },
  // the auspicious time as a band of the day; the things to bring can be ticked off on the guest's own phone
  muhurat(c, ctx) {
    const bring = (c.bring || []).filter(x => x.name), mins = t => { const [a, b] = t.split(':').map(Number); return a * 60 + b; }; if (!c.tithi && !c.nakshatra && !c.from && !c.priest && !c.text && !bring.length) return null;
    const a = c.from ? mins(c.from) : 0, z = c.to ? mins(c.to) : a + 30, key = `nyotly-bring-${location.pathname}`; let got = []; try { got = JSON.parse(localStorage.getItem(key) || '[]'); } catch {}
    return sec('muhurat', c, ctx, h('div', { class: 'dt-muh' },
      c.tithi ? h('p', { class: 'dt-tithi', lang: scriptLang(c.tithi), text: c.tithi }) : null, c.nakshatra ? h('p', { class: 'dt-nak', lang: scriptLang(c.nakshatra), text: `Nakshatra: ${c.nakshatra}` }) : null,
      c.from ? h('div', { class: 'dt-day' }, h('p', { class: 'dt-span' }, h('b', { text: clock(c.from) }), c.to ? h('span', { text: ' to ' }) : null, c.to ? h('b', { text: clock(c.to) }) : null),
        h('div', { class: 'dt-sun', 'aria-hidden': 'true', style: `--a:${(a / 14.4).toFixed(2)}%;--w:${Math.max(3, (z > a ? z - a : 30) / 14.4).toFixed(2)}%` }, h('i')), h('p', { class: 'dt-hours', 'aria-hidden': 'true' }, h('span', { text: 'Midnight' }), h('span', { text: 'Noon' }), h('span', { text: 'Midnight' }))) : null,
      c.priest ? h('p', { class: 'dt-by' }, 'Performed by ', h('b', { text: c.priest })) : null, para(c.text, 'dt-text')),
      bring.length ? h('fieldset', { class: 'dt-bring' }, h('legend', { text: 'Please bring' }), bring.map(x => { const i = h('input', { type: 'checkbox', checked: got.includes(x.name), onchange: () => { got = i.checked ? [...got, x.name] : got.filter(v => v !== x.name); try { localStorage.setItem(key, JSON.stringify(got)); } catch {} } }); return h('label', {}, i, h('span', {}, h('b', { text: x.name }), x.note ? h('small', { text: x.note }) : null)); })) : null);
  },
  people(c, ctx) {
    const l = (c.items || []).filter(x => x.name); if (!l.length) return null;
    return sec('people', c, ctx, para(c.intro, 'dt-intro'), h('ul', { class: `dt-people n${Math.min(l.length, 4)}` }, l.map(x => h('li', {}, h('div', { class: 'dt-face' }, img(ctx.image(x.photo), '160px', null, x.name) || initial(x.name)), h('b', { text: x.name }), x.role ? h('span', { class: 'dt-role', text: x.role }) : null, para(x.text, 'dt-text')))));
  },
  // a swatch fills the card with its colour when touched
  dress(c, ctx) {
    const l = (c.colours || []).filter(x => x.name); if (!l.length && !c.text && !c.avoid) return null; const card = h('div', { class: 'dt-dress' });
    card.append(...[para(c.text, 'dt-text'), l.length ? h('ul', { class: 'dt-sw' }, l.map(x => h('li', {}, h('button', { type: 'button', class: `dt-c-${x.hue || 'gold'}`, 'aria-label': `Show ${x.name}`, onclick: e => { card.className = `dt-dress is-on dt-c-${x.hue || 'gold'}`; card.querySelectorAll('.dt-sw button').forEach(b => b.setAttribute('aria-pressed', String(b === e.currentTarget))); } }), h('span', { text: x.name })))) : null, c.avoid ? h('p', { class: 'dt-avoid' }, h('b', { text: 'Please avoid: ' }), c.avoid) : null].filter(Boolean));
    return sec('dress', c, ctx, card);
  },
  // a printed menu: one course open at a time
  menu(c, ctx) {
    const l = (c.items || []).filter(x => x.name), K = { veg: 'Vegetarian', jain: 'Jain', vegan: 'Vegan', nonveg: 'Non-vegetarian' }; if (!l.length) return null;
    return sec('menu', c, ctx, para(c.intro, 'dt-intro'), h('div', { class: 'dt-menu' }, l.map((x, i) => { const d = h('details', { open: i === 0, ontoggle: () => { if (d.open) d.parentNode.querySelectorAll('details[open]').forEach(o => { if (o !== d) o.open = false; }); } }, h('summary', {}, h('span', { text: x.name }), K[x.kind] ? h('em', { class: `dt-k is-${x.kind}`, text: K[x.kind] }) : null), h('ul', {}, String(x.dishes || '').split(/\n+/).filter(Boolean).map(t => h('li', { text: t })))); return d; })));
  },
  activities(c, ctx) {
    const l = (c.items || []).filter(x => x.name); if (!l.length) return null;
    return sec('activities', c, ctx, para(c.intro, 'dt-intro'), h('ol', { class: 'dt-acts' }, l.map(x => h('li', {}, h('div', { class: 'dt-act-top' }, h('h3', { text: x.name }), x.when ? h('span', { class: 'dt-when', text: x.when }) : null), x.who ? h('p', { class: 'dt-role', text: x.who }) : null, para(x.text, 'dt-text')))));
  },
  gifts(c, ctx) {
    const l = (c.items || []).filter(x => x.name && safeLink(x.url)); if (!c.text && !c.none && !l.length) return null;
    return sec('gifts', c, ctx, h('div', { class: 'dt-gift' }, h('span', { class: 'dt-bow', 'aria-hidden': 'true' }), c.none ? h('p', { class: 'dt-line', text: 'No gifts, please.' }) : null, para(c.text, 'dt-text'), l.length ? h('p', { class: 'dt-links' }, l.map(x => out(x.url, x.name))) : null));
  },
  // knows by itself whether it is before, during or after
  live(c, ctx) {
    const u = safeLink(c.url); if (!u && !c.text) return null; const cv = ctx.content.cover, at = eventInstant(c.date || cv.date, c.time || cv.time, ctx.config.timezoneOffset), now = Date.now(), on = at && now > at - 9e5 && now < +at + 216e5;
    return sec('live', c, ctx, h('div', { class: `dt-live${on ? ' is-now' : ''}` }, h('p', { class: 'dt-onair' }, h('i', { 'aria-hidden': 'true' }), on ? 'Live now' : at && now < at ? `Live on ${fmtDate(at, { day: 'numeric', month: 'long' })} at ${timeOf(at)}` : 'Watch again'), para(c.text, 'dt-text'), u ? out(u, on ? 'Watch now' : 'Open the link', 'btn btn-gold') : null));
  },
  tickets(c, ctx) {
    const l = (c.items || []).filter(x => x.name); if (!l.length && !safeLink(c.url) && !c.text) return null;
    return sec('tickets', c, ctx, para(c.text, 'dt-intro'), l.length ? h('ul', { class: 'dt-pass' }, l.map(x => h('li', {}, h('div', {}, h('b', { text: x.name }), x.note ? h('small', { text: x.note }) : null), x.price ? h('strong', { text: x.price }) : null))) : null, h('p', { class: 'dt-links' }, out(c.url, c.button || 'Register', 'btn btn-gold')));
  },
  social(c, ctx) {
    const l = (c.items || []).filter(x => x.name && safeLink(x.url)), tag = String(c.tag || ctx.content.cover.hashtag || '').replace(/\s+/g, ''); if (!tag && !l.length && !c.text) return null;
    const say = h('small', { 'aria-live': 'polite', text: 'Tap to copy' }), full = tag && !tag.startsWith('#') ? '#' + tag : tag;
    return sec('social', c, ctx, tag ? h('button', { type: 'button', class: 'dt-tag', onclick: async () => { try { await navigator.clipboard.writeText(full); say.textContent = 'Copied'; } catch { say.textContent = full; } } }, h('b', { text: full }), say) : null, para(c.text, 'dt-text'), l.length ? h('p', { class: 'dt-links' }, l.map(x => out(x.url, x.name))) : null);
  }
};
