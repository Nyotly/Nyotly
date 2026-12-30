// Nyota HQ · Overview — only real numbers. Where data isn't collected yet, an honest empty state says when it arrives.
import { missionSection } from './mission.js';
import { publishSection } from './designs.js';
import { $, svg, rpc, rest, num, when, countUp, session } from './core.js';

const I = {
  eye: '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.8c2 .7 3.2 2.4 3.6 5.2"/>',
  rupee: '<path d="M6 4h12M6 9h12M6 4c6 0 8 2.5 8 5s-2 5-8 5l8 6"/>',
  globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z"/>',
  card: '<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M8 8h8M8 12h8M8 16h5"/>',
  draft: '<path d="M4 20h4L19 9l-4-4L4 16v4z"/><path d="M13.5 6.5l4 4"/>',
  reply: '<path d="M4 6h16v10H8l-4 4V6z"/><path d="M8 10h8M8 13h5"/>',
  gem: '<path d="M6 3h12l3 6-9 12L3 9l3-6z"/><path d="M3 9h18M9 3l3 18 3-18"/>',
  map: '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/>',
  funnel: '<path d="M3 4h18l-7 8v7l-4 2v-9L3 4z"/>',
};
const ico = k => svg(I[k], 'cc-ico');

function stat(label, value, icon, foot, tone) {
  const n = $('b', { class: 'cc-stat-n', text: '0' });
  queueMicrotask(() => countUp(n, value));
  return $('article', { class: `cc-stat${tone ? ' is-' + tone : ''}` }, $('div', { class: 'cc-stat-top' }, ico(icon), $('span', { class: 'cc-stat-l', text: label })), n, foot ? $('p', { class: 'cc-stat-f' }, foot) : null);
}
const change = (now, prev) => {
  if (!prev && !now) return $('span', { class: 'cc-chg', text: 'No change vs the 7 days before' });
  if (!prev) return $('span', { class: 'cc-chg is-up', text: `↑ new this week (none the 7 days before)` });
  const p = Math.round((now - prev) / prev * 100);
  return $('span', { class: `cc-chg ${p >= 0 ? 'is-up' : 'is-down'}`, text: `${p >= 0 ? '↑' : '↓'} ${Math.abs(p)}% vs the 7 days before` });
};
function soon(title, icon, text, phase) {
  return $('article', { class: 'cc-empty' }, $('div', { class: 'cc-empty-ico' }, ico(icon)), $('div', {}, $('h3', { text: title }), $('p', { text }), $('span', { class: 'cc-phase', text: phase })));
}

const vsYesterday = (now, prev) => {
  if (!prev && !now) return $('span', { class: 'cc-chg', text: 'Same as yesterday by now' });
  if (!prev) return $('span', { class: 'cc-chg is-up', text: 'None by this time yesterday' });
  const p = Math.round((now - prev) / prev * 100);
  return $('span', { class: `cc-chg ${p > 0 ? 'is-up' : p < 0 ? 'is-down' : ''}`, text: `${p > 0 ? '↑' : p < 0 ? '↓' : ''} ${Math.abs(p)}% vs this time yesterday` });
};
/* Visitors today — real counts from admin_live(); refreshes every minute while the Overview is open. */
function liveSection(l, go) {
  const head = $('div', { class: 'cc-sec-row' }, $('h3', { class: 'cc-sec-h', id: 'ov-live', text: 'Visitors today' }),
    $('button', { class: 'cc-link', onclick: () => go('traffic') }, 'Open Traffic →'));
  if (!l) return $('section', { class: 'cc-sec', 'aria-labelledby': 'ov-live' }, head, $('p', { class: 'cc-hint', text: 'Visitor numbers could not be loaded just now.' }));
  if (!l.since) return $('section', { class: 'cc-sec', 'aria-labelledby': 'ov-live' }, head,
    soon('No visits recorded yet', 'eye', 'Counting starts the moment this update goes live — privately, without cookies. Your own admin browser is left out.', 'Waiting for first visit'));
  const online = $('b', { class: 'cc-stat-n cc-live-n' }, $('i', { 'aria-hidden': 'true' }), $('span', { text: num(l.online) }));
  const sec = $('section', { class: 'cc-sec', 'aria-labelledby': 'ov-live' }, head,
    $('div', { class: 'cc-stats' },
      $('article', { class: 'cc-stat' }, $('div', { class: 'cc-stat-top' }, ico('eye'), $('span', { class: 'cc-stat-l', text: 'On the site now' })), online, $('p', { class: 'cc-stat-f', text: `Active in the last 5 minutes · ${num(l.active)} visits in the last 30` })),
      stat('Visitors', l.today.visitors, 'users', vsYesterday(l.today.visitors, l.yesterday.visitors)),
      stat('Page views', l.today.pageviews, 'card', vsYesterday(l.today.pageviews, l.yesterday.pageviews)),
      stat('New visitors', l.today.new_visitors, 'gem', 'First visit to NYOTLY')));
  const timer = setInterval(async () => {
    if (!sec.isConnected) return clearInterval(timer);
    try { const n = await rpc('admin_live'); online.lastChild.textContent = num(n.online); } catch {}
  }, 60e3);
  return sec;
}

/* the owner's photo — served only to signed-in admins (/api/admin/portrait); kept for this tab once loaded */
let photo = null;
async function portrait() {
  const ring = $('div', { class: 'ov-avatar', 'aria-hidden': 'true' }, $('span', { class: 'cc-holo-r1' }), $('span', { class: 'cc-holo-r2' }));
  try {
    if (!photo) { const r = await fetch('/api/admin/portrait', { headers: { Authorization: `Bearer ${session.access_token}` } }); if (r.ok) photo = URL.createObjectURL(await r.blob()); }
  } catch {}
  if (!photo) return null;
  ring.prepend($('img', { src: photo, alt: '', width: '96', height: '96' }));
  return ring;
}

export async function renderOverview(panel, go) {
  panel.replaceChildren($('div', { class: 'cc-skel-grid' }, Array.from({ length: 6 }, () => $('div', { class: 'cc-skel' }))));
  let o, drafts = [], live = null;
  try {
    [o, drafts, live] = await Promise.all([rpc('admin_overview'), rest('invitations?select=slug,template_id,created_at&is_demo=eq.false&payment_status=eq.unpaid&order=created_at.desc&limit=5').catch(() => []), rpc('admin_live').catch(() => null)]);
  } catch (e) { panel.replaceChildren($('p', { class: 'cc-error', text: 'Could not load the overview: ' + e.message })); return; }
  const [mission, ready] = await Promise.all([missionSection(go), publishSection()]);
  const avatar = await portrait();
  const hour = new Date().getHours();
  const hello = hour < 12 ? 'Good morning' : hour < 17 ? 'Good afternoon' : 'Good evening';

  const needs = [];
  if (o.invitations_drafts) needs.push($('button', { class: 'cc-todo', onclick: () => go('invitations') }, $('b', { text: num(o.invitations_drafts) }), ` draft invitation${o.invitations_drafts === 1 ? '' : 's'} waiting for payment`, svg('<path d="M9 6l6 6-6 6"/>', 'cc-ico-s')));
  if (o.tradition_reviews) needs.push($('button', { class: 'cc-todo', onclick: () => go('occasions', 'review') }, $('b', { text: num(o.tradition_reviews) }), ` tradition link${o.tradition_reviews === 1 ? '' : 's'} to review`, svg('<path d="M9 6l6 6-6 6"/>', 'cc-ico-s')));

  panel.replaceChildren(
    $('header', { class: avatar ? 'cc-hero ov-hero' : 'cc-hero' }, avatar,
      $('p', { class: 'cc-eyebrow', text: new Date().toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'long' }) }),
      $('h2', { class: 'cc-h1' }, `${hello}, AJ 🫶`),
      $('p', { class: 'cc-lede', text: 'Here is NYOTLY today. Every number below is real; sections that are not collecting data yet say so. Times are India time.' })),

    ...(ready ? [ready] : []),
    mission,
    liveSection(live, go),

    $('section', { class: 'cc-sec', 'aria-labelledby': 'ov-biz' },
      $('h3', { class: 'cc-sec-h', id: 'ov-biz', text: 'Invitations' }),
      $('div', { class: 'cc-stats' },
        stat('Published', o.invitations_paid, 'card', 'Paid and live for guests'),
        stat('Drafts', o.invitations_drafts, 'draft', 'Created, not yet paid', o.invitations_drafts ? 'warm' : ''),
        stat('Created this week', o.invitations_7d, 'gem', change(o.invitations_7d, o.invitations_prev_7d)),
        stat('Guest RSVPs', o.rsvps_total, 'reply', `${num(o.rsvps_7d)} in the last 7 days`))),

    needs.length ? $('section', { class: 'cc-sec', 'aria-labelledby': 'ov-todo' }, $('h3', { class: 'cc-sec-h', id: 'ov-todo', text: 'Needs your attention' }), $('div', { class: 'cc-todos' }, needs)) : null,

    drafts.length ? $('section', { class: 'cc-sec', 'aria-labelledby': 'ov-recent' }, $('h3', { class: 'cc-sec-h', id: 'ov-recent', text: 'Latest drafts' }),
      $('ul', { class: 'cc-list' }, drafts.map(d => $('li', {}, $('span', { class: 'cc-list-main', text: `nyotly.com/i/${d.slug}` }), $('small', { text: when(d.created_at) }))))) : null,

    $('section', { class: 'cc-sec', 'aria-labelledby': 'ov-cat' },
      $('h3', { class: 'cc-sec-h', id: 'ov-cat', text: 'Catalogue' }),
      $('div', { class: 'cc-stats cc-stats-3' },
        stat('Live designs', o.designs_live, 'gem', `${num(o.designs_total)} designs in total`),
        stat('Active categories', o.categories_active, 'map', 'Shown on the website'),
        stat('Active occasions', o.occasions_active, 'globe', 'Searchable by customers'))),

    $('p', { class: 'cc-foot', text: `Updated ${when(o.generated_at)} · Demo invitations are not counted.` }));
}
