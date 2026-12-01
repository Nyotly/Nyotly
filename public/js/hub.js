// /hub — account-free customer hub: invitations on this device, favourites, recently viewed, private-link opener
import { h, toast } from './site.js';
import { designs, getDesign, favourites, recent, occasionLabel } from '/engine/catalogue.js';

const $ = id => document.getElementById(id);

/* greeting by time of day */
(() => { const hr = new Date().getHours(); if (!$('hb-greet')) return; $('hb-greet').textContent = hr < 5 ? 'Good evening' : hr < 12 ? 'Good morning' : hr < 17 ? 'Good afternoon' : 'Good evening'; })();
const badge = (el, n) => { if (!el) return; el.hidden = !n; el.textContent = n > 9 ? '9+' : String(n); };

/* small floating phone for a design (live designs show their real screen; planned ones their artwork) */
function phoneCard(d, onRemove) {
  const live = d.status === 'available';
  return h('li', { class: 'hb-ph' },
    h('a', { href: live ? d.detailUrl : `/invitations?occasion=${d.occasion}`, 'aria-label': `${d.name} — ${occasionLabel(d.occasion)}` },
      h('span', { class: 'cm-phone hb-phone' }, h('img', { src: live ? `${d.phone}-400.webp` : `${d.cover}-400.webp`, alt: '', width: '400', height: live ? '866' : '500', loading: 'lazy', decoding: 'async', class: live ? '' : 'is-cover', onerror: e => { e.target.src = `${d.cover}-400.webp`; e.target.classList.add('is-cover'); } })),
      live ? null : h('span', { class: 'hb-soon', text: 'Soon' })),
    h('p', { class: 'hb-ph-name' }, h('b', { text: d.name }), h('small', { text: `${occasionLabel(d.occasion)} · ${d.style}` })),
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
          x.paid && guest ? h('a', { class: 'hb-btn hb-wa', href: `https://wa.me/?text=${encodeURIComponent(`You're invited! ${x.name}\n${guest}`)}`, target: '_blank', rel: 'noopener' }, 'WhatsApp') : null),
        x.paid ? null : h('p', { class: 'hb-inv-note', text: 'Only you can see a draft. It goes live for guests once it’s published.' })));
  }));
})();

/* open an invitation from another device with the private editing link */
const form = $('open-link'), input = $('owner-link'), msg = $('link-msg');
form?.addEventListener('submit', e => {
  e.preventDefault();
  let u; try { u = new URL(input.value.trim()); } catch { msg.textContent = 'Please paste the full link, starting with https://'; return; }
  const t = new URLSearchParams(u.hash.slice(1)).get('t');
  if (u.origin !== location.origin || u.pathname !== '/manage' || !/^[A-Za-z0-9_-]{43}$/.test(t || '')) { msg.textContent = 'That doesn’t look like a NYOTLY private editing link.'; return; }
  input.value = ''; location.href = `/manage#t=${t}`;
});
