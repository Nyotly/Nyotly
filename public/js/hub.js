// /hub — account-free customer hub
import { h } from './site.js';
import { designCard } from './cards.js';
import { getDesign, favourites, recent } from '/engine/catalogue.js';

function fill(gridId, emptyId, ids) {
  const list = ids.map(getDesign).filter(Boolean);
  document.getElementById(emptyId).hidden = list.length > 0;
  document.getElementById(gridId).replaceChildren(...list.map(d => designCard(d)));
}
const favs = () => { fill('fav-grid', 'fav-empty', favourites.list()); document.getElementById('fav-sub').textContent = `${favourites.list().length} saved`; };
addEventListener('nyotly:favs', favs); favs();
fill('recent-grid', 'recent-empty', recent.list());

const form = document.getElementById('open-link'), input = document.getElementById('owner-link'), msg = document.getElementById('link-msg');
form.addEventListener('submit', e => {
  e.preventDefault();
  let u; try { u = new URL(input.value.trim()); } catch { msg.textContent = 'Please paste the full link, starting with https://'; return; }
  const t = new URLSearchParams(u.hash.slice(1)).get('t');
  if (u.origin !== location.origin || u.pathname !== '/manage' || !/^[A-Za-z0-9_-]{43}$/.test(t || '')) { msg.textContent = 'That doesn’t look like a NYOTLY private editing link.'; return; }
  input.value = ''; location.href = `/manage#t=${t}`;
});

/* Invitations created or opened on this device (kept only in this browser) */
(() => {
  const box = document.getElementById('my-invites'); if (!box) return;
  let list = []; try { list = JSON.parse(localStorage.getItem('nyotly-my-invitations') || '[]'); } catch {}
  if (!list.length) { box.hidden = true; return; }
  box.replaceChildren(...list.map(x => h('article', { class: 'my-invite' },
    h('div', {}, h('b', { text: x.name || x.slug }), h('small', { text: `${x.design || ''}${x.paid ? ' · Published' : ' · Draft'}` })),
    h('div', { class: 'my-invite-actions' },
      h('a', { class: 'btn btn-wine', href: x.manage }, 'Edit'),
      x.paid ? h('a', { class: 'btn btn-outline', href: x.guest }, 'Open') : null))));
})();
