// /hub — account-free customer hub: invitations on this device, favourites, recently viewed, private-link opener
import { h, toast } from './site.js';
import { designs, getDesign, favourites, recent } from '/engine/catalogue.js';
import { tagOf } from '/engine/occasions.js';
import { sideLinks } from '/engine/library/host.js';
import { shareDialog } from '/engine/share.js';
import { detailsOf, keyOf, openPdf } from '/engine/pdf/go.js';

const $ = id => document.getElementById(id);

/* greeting by time of day */
(() => { const hr = new Date().getHours(); if (!$('hb-greet')) return; $('hb-greet').textContent = hr < 5 ? 'Good evening' : hr < 12 ? 'Good morning' : hr < 17 ? 'Good afternoon' : 'Good evening'; })();
const badge = (el, n) => { if (!el) return; el.hidden = !n; el.textContent = n > 9 ? '9+' : String(n); };

/* small floating phone for a design (live designs show their real screen; planned ones their artwork) */
function phoneCard(d, onRemove) {
  const live = d.status === 'available';
  return h('li', { class: 'hb-ph' },
    h('a', { href: live ? d.detailUrl : `/invitations?occasion=${d.occasion}`, 'aria-label': `${d.name} — ${tagOf(d)}` },
      h('span', { class: 'cm-phone hb-phone' }, h('img', { src: live ? `${d.phone}-400.webp` : `${d.cover}-400.webp`, alt: '', width: '400', height: live ? '866' : '500', loading: 'lazy', decoding: 'async', class: live ? '' : 'is-cover', onerror: e => { e.target.src = `${d.cover}-400.webp`; e.target.classList.add('is-cover'); } })),
      live ? null : h('span', { class: 'hb-soon', text: 'Soon' })),
    h('p', { class: 'hb-ph-name' }, h('b', { text: d.name }), h('small', { text: `${tagOf(d)} · ${d.style}` })),
    h('div', { class: 'hb-ph-acts' },
      live ? h('a', { href: d.previewUrl, class: 'hb-mini' }, 'Preview') : null,
      onRemove ? h('button', { type: 'button', class: 'hb-mini hb-heart', 'aria-label': `Remove ${d.name} from favourites`, title: 'Remove from favourites', onclick: onRemove }, '♥') : null));
}

/* favourites */
function favs() {
  const list = favourites.list().map(getDesign).filter(Boolean);
  $('fav-empty').hidden = list.length > 0;
  $('fav-sub').textContent = list.length ? `${list.length} saved` : 'Saved designs';
  badge($('fav-count'), list.length);
  $('fav-grid').replaceChildren(...list.map(d => phoneCard(d, () => { favourites.toggle(d.id); toast(`${d.name} removed from favourites`); })));
}
if ($('fav-grid')) { addEventListener('nyotly:favs', favs); favs(); }

/* recently viewed */
function recents() {
  const list = recent.list().map(getDesign).filter(Boolean);
  $('recent-empty').hidden = list.length > 0; $('recent-clear').hidden = !list.length;
  $('recent-grid').replaceChildren(...list.map(d => phoneCard(d)));
}
if ($('recent-grid')) { recents();
$('recent-clear').addEventListener('click', () => { try { localStorage.removeItem('nyotly-recent'); } catch {} recents(); toast('Recently viewed cleared'); }); }

/* invitations created or opened on this device (kept only in this browser) */
(() => {
  const box = $('my-invites');
  let list = []; try { list = JSON.parse(localStorage.getItem('nyotly-my-invitations') || '[]'); } catch {}
  badge($('inv-count'), list.length);
  if (!box) return;                                  // the list lives on /my-invites; the hub only shows the count
  if (!list.length) {
    box.replaceChildren(h('div', { class: 'hb-start' },
      h('span', { class: 'hb-env', 'aria-hidden': 'true' }, h('img', { src: '/seal.webp', alt: '', width: '120', height: '120' })),
      h('div', {}, h('h3', { text: 'Your first invitation is waiting' }),
        h('p', { text: 'Choose a design, add your names and details, and share one beautiful link. Your invitation will appear here on this device.' }),
        h('div', { class: 'hb-start-btns' }, h('a', { class: 'hb-btn hb-gold', href: '/create' }, 'Create an invitation →'), h('a', { class: 'hb-btn hb-ghost', href: '/finder' }, 'Help me choose')))));
    return;
  }
  const byName = name => designs.find(d => d.name === name);
  box.replaceChildren(...list.map((x, i) => {
    const d = byName(x.design), guest = x.guest ? new URL(x.guest, location.origin).href : '';
    const initials = (x.name || '').split('&').map(s => s.trim()[0] || '').join('&');
    return h('article', { class: 'hb-inv', style: `--i:${i}` },
      h('div', { class: 'hb-inv-art' }, d ? h('img', { src: `${d.phone}-400.webp`, alt: '', width: '400', height: '866', loading: 'lazy', onerror: e => { e.target.replaceWith(h('span', { class: 'hb-mono', text: initials })); } }) : h('span', { class: 'hb-mono', text: initials })),
      h('div', { class: 'hb-inv-body' },
        h('span', { class: 'hb-pill' + (x.paid ? ' is-live' : ''), text: x.paid ? '● Published' : 'Draft' }),
        h('h3', { text: x.name || x.slug }),
        h('p', { class: 'hb-inv-meta', text: [x.design, x.at ? 'Updated ' + new Date(x.at).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' }) : ''].filter(Boolean).join(' · ') }),
        h('div', { class: 'hb-inv-acts' },
          h('a', { class: 'hb-btn hb-gold', href: x.manage }, 'Edit'),
          x.paid && guest ? h('a', { class: 'hb-btn hb-ghost', href: guest }, 'Open') : null,
          x.paid && guest ? h('button', { type: 'button', class: 'hb-btn hb-ghost', onclick: async () => { try { await navigator.clipboard.writeText(guest); toast('Invitation link copied'); } catch { toast(guest); } } }, 'Copy link') : null,
          x.paid && guest ? h('button', { type: 'button', class: 'hb-btn hb-wa', onclick: () => shareDialog(async () => { const d = await detailsOf(keyOf(x)); return { content: d.content, url: guest, occasion: d.occasion, id: d.templateId, sides: sideLinks(d.content, guest) }; }) }, 'WhatsApp') : null,
          keyOf(x) ? h('button', { type: 'button', class: 'hb-btn hb-pdf', onclick: () => openPdf(x) }, 'Free PDF') : null),
        x.paid ? null : h('p', { class: 'hb-inv-note', text: 'Only you can see a draft. It goes live for guests once it’s published.' })));
  }));
})();

/* open an invitation from another device with the private editing link */
const form = $('open-link'), input = $('owner-link'), msg = $('link-msg');
form?.addEventListener('submit', e => {
  e.preventDefault();
  let u; try { u = new URL(input.value.trim()); } catch { msg.textContent = 'Please paste the full link, starting with https://'; return; }
  const t = new URLSearchParams(u.hash.slice(1)).get('t');
  if (u.origin !== location.origin || !['/manage', '/studio'].includes(u.pathname) || !/^[A-Za-z0-9_-]{43}$/.test(t || '')) { msg.textContent = 'That doesn’t look like a NYOTLY private editing link.'; return; }
  input.value = ''; location.href = `${u.pathname}#t=${t}`;
});

/* ===== the writing desk ===== */
const NS = 'http://www.w3.org/2000/svg';
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* sky arc: the sun (or moon) sits where it really is right now; it rises from the horizon on arrival */
(() => {
  const box = $('hb-sky'); if (!box) return;
  const now = new Date(), hr = now.getHours() + now.getMinutes() / 60, day = hr >= 6 && hr < 18;
  const t = day ? (hr - 6) / 12 : ((hr + 6) % 24) / 12;           // 0 at rise, 1 at set
  box.innerHTML = `<svg viewBox="0 0 300 90"><defs><radialGradient id="skg"><stop offset="0" stop-color="${day ? '#F7D27A' : '#E4C98E'}"/><stop offset="1" stop-color="${day ? '#F7D27A' : '#E4C98E'}" stop-opacity="0"/></radialGradient></defs>
    <line class="sk-ground" x1="0" y1="80" x2="300" y2="80"/><path class="sk-arc" id="sk-arc" d="M20 80 A130 70 0 0 1 280 80"/>
    <text class="sk-tick" x="20" y="89" text-anchor="middle">${day ? 'SUNRISE' : 'MOONRISE'}</text><text class="sk-tick" x="280" y="89" text-anchor="middle">${day ? 'SUNSET' : 'DAWN'}</text>
    <g id="sk-b"><circle class="sk-glow" r="22" fill="url(#skg)"/>${day
      ? '<circle class="sk-body" r="8" fill="#E9B44C"/>'
      : '<path class="sk-body" d="M3 -8a8 8 0 1 0 5 13.5A7 7 0 0 1 3 -8z" fill="#C9A15A"/>'}</g></svg>`;
  const arc = box.querySelector('#sk-arc'), b = box.querySelector('#sk-b'), L = arc.getTotalLength();
  const at = f => { const p = arc.getPointAtLength(L * f); b.setAttribute('transform', `translate(${p.x} ${p.y})`); };
  if (reduce) return at(t);
  const t0 = performance.now(), D = 1800;
  const step = n => { const k = Math.min(1, (n - t0) / D), e = 1 - Math.pow(1 - k, 3); at(t * e); if (k < 1) requestAnimationFrame(step); };
  at(0); requestAnimationFrame(step);
})();

/* gilt frames tilt toward the finger / pointer */
(() => {
  const g = $('fav-grid'); if (!g || reduce) return;
  g.addEventListener('pointermove', e => {
    const a = e.target.closest('.hb-ph>a'); if (!a) return;
    const r = a.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    a.style.setProperty('--ry', `${(x - .5) * 16}deg`); a.style.setProperty('--rx', `${(.5 - y) * 14}deg`);
    a.style.setProperty('--gx', `${x * 100}%`); a.style.setProperty('--gy', `${y * 100}%`);
  });
  g.addEventListener('pointerout', e => { const a = e.target.closest('.hb-ph>a'); if (a && !a.contains(e.relatedTarget)) { a.style.removeProperty('--rx'); a.style.removeProperty('--ry'); } });
})();

/* postcards: each recently viewed design gets a postmark — 1 is the latest */
function postmarks() {
  const g = $('recent-grid'); if (!g) return;
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add('is-in'); io.unobserve(x.target); } }), { threshold: .4 }) : null;
  [...g.children].forEach((li, k) => {
    const a = li.querySelector('a'); if (!a || a.querySelector('.hb-pm')) return;
    li.style.setProperty('--k', k);
    const s = document.createElementNS(NS, 'svg'); s.setAttribute('class', 'hb-pm'); s.setAttribute('viewBox', '0 0 60 60'); s.setAttribute('aria-hidden', 'true');
    s.innerHTML = `<circle cx="30" cy="30" r="22"/><circle cx="30" cy="30" r="17" style="fill:none"/><text x="30" y="22">VIEWED</text><text class="pm-n" x="30" y="40">${k + 1}</text><path d="M-6 50q8-5 16 0t16 0 16 0 16 0"/><path d="M-6 56q8-5 16 0t16 0 16 0 16 0"/>`;
    a.append(s);
    if (io) io.observe(li); else li.classList.add('is-in');
  });
}
if ($('recent-grid')) { postmarks(); new MutationObserver(postmarks).observe($('recent-grid'), { childList: true }); }
