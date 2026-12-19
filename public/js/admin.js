// NYOTLY Command Centre — shell, navigation and boot.
// Sign-in: login ID + password (see admin/auth.js; authenticator optional, off for now). Admin rights are enforced by the database.
// Sections not collecting data yet show what will appear and in which phase — never sample numbers.
import { $, svg, reduce, api, rest, saveSession, loadSession, fromTokens, isTwoStep, setOnExpired, session, toast, U, PK } from './admin/core.js';
import { startAuth, afterFirstStep, onAuthDone } from './admin/auth.js';

const P = {
  overview: '<path d="M4 13h6V4H4zM14 20h6v-9h-6zM4 20h6v-4H4zM14 7h6V4h-6z"/>',
  traffic: '<path d="M3 19h18"/><path d="M5 15l4-5 4 3 6-7"/>',
  geo: '<path d="M12 21s-7-6.1-7-11.5A7 7 0 0 1 19 9.5C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
  sources: '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M7.6 8 11 15.6M16.4 8 13 15.6"/>',
  journey: '<path d="M3 4h18l-7 8v7l-4 2v-9L3 4z"/>',
  devices: '<rect x="3" y="4" width="13" height="10" rx="1.5"/><path d="M7 18h5"/><rect x="17" y="8" width="4.5" height="11" rx="1"/>',
  orders: '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
  revenue: '<path d="M6 4h12M6 9h12M6 4c6 0 8 2.5 8 5s-2 5-8 5l8 6"/>',
  customers: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.8c2 .7 3.2 2.4 3.6 5.2"/>',
  invitations: '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="m3 8 9 6 9-6"/>',
  designs: '<path d="M6 3h12l3 6-9 12L3 9l3-6z"/><path d="M3 9h18"/>',
  occasions: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  products: '<path d="M3 7l9-4 9 4-9 4-9-4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/>',
  marketing: '<path d="M3 11v3l12 5V6L3 11z"/><path d="M15 9a3 3 0 0 1 0 6M6 14l1.5 5h3L9 15"/>',
  insights: '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.4 1.1 2.2h5c0-.8.4-1.6 1.1-2.2A6 6 0 0 0 12 3z"/>',
  alerts: '<path d="M6 16V11a6 6 0 1 1 12 0v5l2 2H4l2-2z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
  health: '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
  journal: '<path d="M4 4h11l5 5v11H4z"/><path d="M15 4v5h5M8 13h8M8 17h5"/>',
  'journal-perf': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  'journal-setup': '<path d="M4 6h16M4 12h10M4 18h6"/><circle cx="18" cy="16" r="3"/>',
  settings: '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
  more: '<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>',
  out: '<path d="M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3"/><path d="M10 8l-4 4 4 4M6 12h10"/>',
};
const ico = k => svg(P[k], 'cc-ico');

/* what each section is; `phase` = not collecting yet, with the plan of what appears */
const NAV = [
  { items: [{ k: 'overview', l: 'Overview' }] },
  { g: 'Audience', items: [
    { k: 'traffic', l: 'Traffic', tool: 'analytics', plan: ['Visitors online now, today, unique visitors, page views', 'Daily and hourly graphs, week-on-week and month growth', 'New vs returning visitors, sessions vs visitors', 'Date filters: today, yesterday, 7/30/90 days, this or last month, custom — with comparison'] },
    { k: 'geo', l: 'Geography', tool: 'analytics', plan: ['Interactive India map shaded by visits — tap a state for its numbers', 'Top 10 states and cities, countries, trends by state', 'State conversion rates once a state has enough visits', 'Approximate location from the network only — never one person'] },
    { k: 'sources', l: 'Acquisition', tool: 'analytics', plan: ['Direct, Google, Instagram, Facebook, WhatsApp, referrals, paid, campaigns, unknown', 'UTM campaigns → visitors → previews → checkouts → orders', 'Which campaigns actually lead to purchases'] },
    { k: 'journey', l: 'Behaviour', tool: 'analytics', plan: ['Funnel: Visit → Explore → Preview → Personalise → Checkout → Paid, with drop-off at each step', 'Popular, landing and exit pages; engaged time', 'What people search for — including searches with no result'] },
    { k: 'devices', l: 'Devices', tool: 'analytics', plan: ['Mobile, desktop, tablet; browsers, systems, screen sizes', 'Conversion and errors by device — flags when phones struggle'] },
  ] },
  { g: 'Business', items: [
    { k: 'orders', l: 'Orders', tool: 'business' },
    { k: 'revenue', l: 'Revenue', tool: 'business' },
    { k: 'customers', l: 'Customers', tool: 'business' },
    { k: 'invitations', l: 'Invitations', tool: 'catalogue' },
  ] },
  { g: 'Catalogue', items: [{ k: 'designs', l: 'Designs', tool: 'catalogue' }, { k: 'occasions', l: 'Occasions', tool: 'catalogue' }, { k: 'products', l: 'Products', tool: 'catalogue' }] },
  { g: 'Journal', items: [{ k: 'journal', l: 'Articles', tool: 'journal' }, { k: 'journal-perf', l: 'Content performance', tool: 'journal' }, { k: 'journal-setup', l: 'Authors & categories', tool: 'journal' }] },
  { g: 'Growth', items: [{ k: 'marketing', l: 'Marketing & SEO', phase: 6, plan: ['Announcement bar, homepage banner, FAQs', 'SEO titles, descriptions and share images per page — on top of the current SEO set-up', 'Discount codes and how often they are used'] }] },
  { g: 'Intelligence', items: [
    { k: 'insights', l: 'Insights', phase: 7, plan: ['Plain-language findings with the numbers behind each one', 'e.g. “Previews of Royal Burgundy doubled this week but purchases did not”', 'Rule-based and honest; AI only if you choose to add it later'] },
    { k: 'alerts', l: 'Alerts', phase: 7, plan: ['Choose what to be told about: new order, payment failures, errors, site down', 'Email alerts'] },
    { k: 'health', l: 'Health', phase: 7, plan: ['Is the website up; Worker, database and payment errors', 'Real page speed from visitors (Core Web Vitals)', 'Invitations that failed to load; storage used'] },
  ] },
  { items: [{ k: 'settings', l: 'Settings' }] },
];
const ALL = NAV.flatMap(g => g.items);
const DOCK = [['overview', 'Overview'], ['audience', 'Audience'], ['business', 'Business'], ['catalogue', 'Catalogue'], ['more', 'More']];
const GROUP_OF = { audience: 'Audience', business: 'Business', catalogue: 'Catalogue', more: ['Journal', 'Growth', 'Intelligence', null] };

const app = document.getElementById('cc');
let current = '';

/* ── shell ── */
function navList(onPick) {
  return NAV.map(g => $('div', { class: 'cc-nav-g' }, g.g ? $('p', { class: 'cc-nav-h', text: g.g }) : null,
    g.items.map(it => $('a', { class: 'cc-nav-a', href: `#${it.k}`, 'data-k': it.k, onclick: onPick }, ico(it.k), $('span', { text: it.l }), it.phase ? $('small', { class: 'cc-soon', text: `P${it.phase}` }) : null))));
}
function buildShell(email) {
  const side = $('aside', { class: 'cc-side', 'aria-label': 'Command Centre' },
    $('a', { class: 'cc-brand', href: '#overview' }, $('img', { src: '/icon-192.png', alt: '', width: '34', height: '34' }), $('span', {}, $('b', { text: 'NYOTLY' }), $('small', { text: 'Command Centre' }))),
    $('nav', { class: 'cc-nav' }, navList()),
    $('div', { class: 'cc-side-foot' }, $('p', { class: 'cc-me', text: email }), $('button', { class: 'cc-btn cc-btn-ghost cc-btn-sm', onclick: () => signOut('Signed out.') }, ico('out'), 'Sign out')));
  const top = $('header', { class: 'cc-top' },
    $('a', { class: 'cc-top-brand', href: '#overview', 'aria-label': 'Overview' }, $('img', { src: '/icon-192.png', alt: '', width: '30', height: '30' })),
    $('div', { class: 'cc-top-t' }, $('p', { class: 'cc-crumb', id: 'cc-crumb' }), $('h1', { class: 'cc-title', id: 'cc-title', tabindex: '-1' })),
    $('span', { class: 'cc-live', title: 'Signed in securely' }, $('i', { 'aria-hidden': 'true' }), 'Secure'),
    $('a', { class: 'cc-btn cc-btn-ghost cc-btn-sm cc-site', href: '/', target: '_blank', rel: 'noopener' }, 'View site'));
  const main = $('main', { class: 'cc-main', id: 'cc-main' }, $('div', { class: 'cc-view', id: 'cc-view' }));
  const dock = $('nav', { class: 'cc-dock', 'aria-label': 'Sections' }, DOCK.map(([k, l], i) => $('button', { type: 'button', 'data-d': k, style: `--i:${i}`, onclick: () => k === 'overview' ? go('overview') : sheet(k) }, ico(k === 'audience' ? 'traffic' : k === 'business' ? 'invitations' : k === 'catalogue' ? 'designs' : k), $('span', { text: l }))));
  app.replaceChildren(side, $('div', { class: 'cc-body' }, top, main), dock);
  app.classList.add('is-in');
}

/* phone: bottom sheet with a group's sections */
function sheet(k) {
  const groups = [].concat(GROUP_OF[k]);
  const items = NAV.filter(g => groups.includes(g.g ?? null) && (k === 'more' ? g.g !== undefined || g.items[0].k === 'settings' : true)).flatMap(g => g.items).filter(it => it.k !== 'overview');
  const close = () => { s.classList.remove('is-open'); setTimeout(() => s.remove(), reduce ? 0 : 260); };
  const s = $('div', { class: 'cc-sheet', role: 'dialog', 'aria-modal': 'true', 'aria-label': DOCK.find(d => d[0] === k)[1], onclick: e => { if (e.target === s) close(); } },
    $('div', { class: 'cc-sheet-p' }, $('span', { class: 'cc-sheet-grip', 'aria-hidden': 'true' }),
      $('div', { class: 'cc-sheet-grid' }, items.map(it => $('a', { href: `#${it.k}`, class: `cc-sheet-a${current === it.k ? ' is-cur' : ''}`, onclick: close }, ico(it.k), $('span', { text: it.l }), it.phase ? $('small', { class: 'cc-soon', text: `Phase ${it.phase}` }) : null))),
      k === 'more' ? $('button', { class: 'cc-btn cc-btn-ghost cc-btn-block', onclick: () => { close(); signOut('Signed out.'); } }, ico('out'), 'Sign out') : null));
  document.body.append(s); requestAnimationFrame(() => s.classList.add('is-open'));
  addEventListener('keydown', function esc(e) { if (e.key === 'Escape') { close(); removeEventListener('keydown', esc); } });
  s.querySelector('a')?.focus();
}

function comingView(it) {
  return $('div', { class: 'cc-coming' },
    $('div', { class: 'cc-coming-ico' }, ico(it.k)),
    $('p', { class: 'cc-eyebrow', text: `Arrives in Phase ${it.phase}` }),
    $('h2', { class: 'cc-h1', text: it.l }),
    $('p', { class: 'cc-lede', text: it.phase === 4 ? 'Nothing to show yet — NYOTLY does not take online payments yet. This fills with real orders once Razorpay is connected.' : 'Nothing is being collected for this yet, so there is nothing to show — and no sample numbers.' }),
    $('ul', { class: 'cc-plan' }, it.plan.map(t => $('li', { text: t }))));
}

/* ── routing ── */
async function go(k, sub) { const h = `#${k}${sub ? '/' + sub : ''}`; if (location.hash === h) route(); else location.hash = h; }
async function route() {
  const [k0, sub] = location.hash.slice(1).split('/');
  const it = ALL.find(x => x.k === k0) || ALL[0], k = it.k;
  current = k;
  const g = NAV.find(g => g.items.includes(it));
  document.getElementById('cc-crumb').textContent = g.g || 'NYOTLY';
  const title = document.getElementById('cc-title'); title.textContent = it.l;
  document.title = `${it.l} · NYOTLY Command Centre`;
  app.querySelectorAll('.cc-nav-a').forEach(a => a.toggleAttribute('aria-current', a.dataset.k === k));
  const dk = k === 'overview' ? 'overview' : g.g === 'Audience' ? 'audience' : g.g === 'Business' ? 'business' : g.g === 'Catalogue' ? 'catalogue' : 'more';
  app.querySelectorAll('.cc-dock button').forEach(b => b.classList.toggle('is-cur', b.dataset.d === dk));
  app.querySelector('.cc-dock')?.style.setProperty('--i', DOCK.findIndex(d => d[0] === dk));

  const old = document.getElementById('cc-view');
  const view = $('div', { class: 'cc-view', id: 'cc-view' });
  old.replaceWith(view);
  scrollTo({ top: 0, behavior: 'instant' });
  try {
    if (it.phase) view.append(comingView(it));
    else if (k === 'overview') await (await import('./admin/overview.js')).renderOverview(view, go);
    else if (k === 'settings') await (await import('./admin/settings.js')).renderSettings(view, sub);
    else if (it.tool === 'analytics') await (await import('./admin/analytics.js')).renderAnalytics(k, view);
    else if (it.tool === 'business') await (await import('./admin/business.js')).renderBusiness(k, view);
    else if (it.tool === 'journal') await (await import('./admin/journal.js')).renderJournal(k, view, sub);
    else if (it.tool === 'catalogue') await (await import('./admin/catalogue.js')).renderCatalogue(k, view, sub);
  } catch (e) {
    if (e.status === 401 || e.status === 403 || /JWT|permission|not allowed/i.test(e.message)) return signOut('Please sign in again.');
    view.replaceChildren($('p', { class: 'cc-error', text: 'Something went wrong: ' + e.message }));
  }
}
addEventListener('hashchange', () => session && isTwoStep() && route());

/* ── auth glue ── */
function signOut(msg) {
  const t = session?.access_token;
  saveSession(null);
  if (t) fetch(`${U}/auth/v1/logout`, { method: 'POST', headers: { apikey: PK, Authorization: `Bearer ${t}` } }).catch(() => {});
  showAuth(msg);
}
setOnExpired(msg => signOut(msg));
function showAuth(msg) {
  app.classList.remove('is-in');
  const stage = $('div', { class: 'cc-auth' });
  app.replaceChildren($('div', { class: 'cc-auth-bg', 'aria-hidden': 'true' }), stage);
  startAuth(stage, enter, msg);
}
async function enter(msg) {
  const user = await api('/auth/v1/user');
  const me = (await rest(`admin_users?select=role&user_id=eq.${user.id}`))?.[0];
  if (!me || !isTwoStep()) return signOut('Please sign in again.');
  try { localStorage.setItem('nyotly-internal', '1'); } catch {}           // this browser's own visits stay out of the numbers
  buildShell(user.email);
  if (!location.hash) history.replaceState(null, '', '#overview');
  await route();
  if (msg) toast(msg);
}

/* ── boot ── */
(async () => {
  const h = new URLSearchParams(location.hash.slice(1));
  if (h.get('error_description')) { history.replaceState(null, '', '/admin'); return showAuth(h.get('error_description').replace(/\+/g, ' ')); }
  if (h.get('access_token')) {                                                  // arrived from the email sign-in link
    saveSession(fromTokens({ access_token: h.get('access_token'), refresh_token: h.get('refresh_token'), expires_at: h.get('expires_at'), expires_in: h.get('expires_in') }, { signed_at: Date.now() / 1000 }));
    history.replaceState(null, '', '/admin');                                    // remove tokens from the address bar
    const stage = $('div', { class: 'cc-auth' });
    app.replaceChildren($('div', { class: 'cc-auth-bg', 'aria-hidden': 'true' }), stage);
    onAuthDone(enter);
    try { return await afterFirstStep(stage, 'email'); } catch { return signOut('Please sign in again.'); }
  }
  if (!loadSession()) return showAuth();
  if (!isTwoStep()) return signOut();
  try { await enter(); } catch { signOut('Please sign in again.'); }
})();
