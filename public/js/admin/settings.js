// Command Centre · Settings — your sign-in, the admin team, and the activity log (sign-ins + every admin change).
import { $, api, rest, toast, when, session } from './core.js';

const ROLE = { owner: 'Owner — everything', admin: 'Admin — everything except managing admins', analyst: 'Analyst — numbers only', support: 'Support — invitations and customers' };
const EVENT = { signin: 'Signed in', signin_password: 'Access cipher step', pin_ok: 'Access code accepted', pin_bad: 'Wrong access code', pin_locked: 'Access code paused (too many tries)', pin_set: 'Access code changed', signin_locked: 'Sign-in paused (too many tries)', customer_signin_locked: 'Customer sign-in paused (too many tries)', order_mobile_set: 'Linked a mobile number to an order', insert: 'Added', update: 'Changed', delete: 'Removed' };
const TABLE = { products: 'product', templates: 'design', occasion_categories: 'category', occasions: 'occasion', occasion_category_links: 'occasion link', occasion_aliases: 'search word', traditions: 'tradition', occasion_traditions: 'tradition link', occasion_functions: 'wedding function', invitations: 'invitation', admin_users: 'admin' };
const SUBS = [['security', 'Your sign-in'], ['team', 'Admins'], ['activity', 'Activity log']];

export async function renderSettings(panel, sub = 'security') {
  sub = SUBS.some(s => s[0] === sub) ? sub : 'security';
  const body = $('div', { class: 'cc-tool' });
  panel.replaceChildren($('nav', { class: 'cc-subtabs', 'aria-label': 'Settings' }, SUBS.map(([k, l]) => $('button', { type: 'button', 'aria-pressed': String(k === sub), onclick: () => renderSettings(panel, k) }, l))), body);
  try { await ({ security, team, activity })[sub](body); } catch (e) { body.replaceChildren($('p', { class: 'cc-error', text: e.message })); }
}

async function security(p) {
  const user = await api('/auth/v1/user');
  const me = (await rest(`admin_users?select=role,login_id&user_id=eq.${user.id}`))?.[0] || {};
  const factors = (user.factors || []).filter(f => f.status === 'verified');
  const p1 = $('input', { type: 'password', id: 'cc-chg1', autocomplete: 'new-password', minlength: '10', maxlength: '128', required: true });
  const p2 = $('input', { type: 'password', id: 'cc-chg2', autocomplete: 'new-password', minlength: '10', maxlength: '128', required: true });
  const st = $('p', { class: 'cc-hint', role: 'status' });
  p.replaceChildren(
    $('div', { class: 'cc-cards2' },
      $('article', { class: 'cc-panel' }, $('h3', { text: 'Your account' }),
        $('dl', { class: 'cc-dl' },
          $('div', {}, $('dt', { text: 'Callsign' }), $('dd', { text: me.login_id || 'Not set yet' })),
          $('div', {}, $('dt', { text: 'Email (backup sign-in)' }), $('dd', { text: user.email })),
          $('div', {}, $('dt', { text: 'Role' }), $('dd', { text: ROLE[me.role] || me.role })),
          $('div', {}, $('dt', { text: 'Two-step sign-in' }), $('dd', { class: factors.length ? 'is-ok' : 'is-warn', text: factors.length ? `On — authenticator app (${factors.length})` : 'Off for now — login ID and password only' })),
          $('div', {}, $('dt', { text: 'This session' }), $('dd', { text: `Ends by ${new Date(((session?.signed_at || Date.now() / 1000) + 12 * 3600) * 1000).toLocaleTimeString('en-IN', { timeStyle: 'short' })} at the latest` })))),
      $('form', { class: 'cc-panel cc-form', onsubmit: async e => {
        e.preventDefault(); st.textContent = '';
        if (p1.value !== p2.value) { st.textContent = 'The two ciphers don’t match.'; return; }
        try { await api('/auth/v1/user', { method: 'PUT', body: JSON.stringify({ password: p1.value }) }); p1.value = p2.value = ''; toast('Access cipher changed'); }
        catch (err) { st.textContent = err.message; }
      } }, $('h3', { text: 'Change access cipher' }),
        $('div', { class: 'cc-field' }, $('label', { for: 'cc-chg1', text: 'New access cipher' }), p1, $('small', { class: 'cc-hint', text: 'At least 10 characters.' })),
        $('div', { class: 'cc-field' }, $('label', { for: 'cc-chg2', text: 'Repeat new access cipher' }), p2),
        $('button', { class: 'cc-btn cc-btn-gold', type: 'submit' }, 'Change access cipher'), st)),
    $('p', { class: 'cc-note', text: 'Forgot your access cipher? On the sign-in screen, use the secure email uplink and choose a new one.' }));
}

async function team(p) {
  const list = await rest('admin_users?select=email,role,login_id,created_at&order=created_at');
  p.replaceChildren($('article', { class: 'cc-panel' }, $('h3', { text: 'Admins' }),
    $('ul', { class: 'cc-list' }, list.map(a => $('li', {}, $('span', { class: 'cc-list-main' }, a.email || '—', a.login_id ? $('small', { text: ` · ${a.login_id}` }) : null), $('small', { text: ROLE[a.role] || a.role })))),
    $('p', { class: 'cc-hint', text: 'Adding an admin is done with the development team for now (it needs an account and a role). Each admin sets their own callsign and access cipher with an email sign-in link.' })));
}

async function activity(p) {
  const rows = await rest('admin_audit_log?select=at,event,ok,detail,country,region&order=at.desc&limit=60');
  if (!rows.length) { p.replaceChildren($('p', { class: 'cc-hint', text: 'No activity yet.' })); return; }
  p.replaceChildren($('article', { class: 'cc-panel' }, $('h3', { text: 'Latest activity' }),
    $('ul', { class: 'cc-log' }, rows.map(r => {
      const d = r.detail || {};
      const what = d.table ? `${EVENT[r.event] || r.event} ${TABLE[d.table] || d.table}${d.name ? ` “${d.name}”` : ''}${d.changed && Object.keys(d.changed).length ? ` — ${Object.keys(d.changed).join(', ')}` : ''}`
        : `${EVENT[r.event] || r.event}${d.method ? ` (${d.method})` : ''}${d.login_id ? ` · ${d.login_id}` : ''}`;
      return $('li', { class: r.ok ? '' : 'is-bad' }, $('span', { class: 'cc-dot', 'aria-hidden': 'true' }), $('div', {}, $('p', { text: what + (r.ok ? '' : ' — failed') }), $('small', { text: [when(r.at), r.region, r.country].filter(Boolean).join(' · ') })));
    })),
    $('p', { class: 'cc-hint', text: 'Locations are approximate (from the network). Sign-in passwords and codes are never recorded.' })));
}
