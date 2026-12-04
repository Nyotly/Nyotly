// Command Centre · Traffic, Behaviour, Devices — real visitor numbers from admin_analytics (India time).
// No sample data: an empty period says so, and says when counting started.
import { $, svg, rpc, num, countUp } from './core.js';
import { lineChart, barChart, barList, funnel } from './charts.js';

const DAY = 864e5, OFF = 330 * 6e4;                                  // India is UTC+05:30 all year
const d0 = ms => Math.floor((ms + OFF) / DAY) * DAY - OFF;            // start of that India day
const monthStart = (ms, back = 0) => { const d = new Date(ms + OFF); return Date.UTC(d.getUTCFullYear(), d.getUTCMonth() - back, 1) - OFF; };
const fmtDay = ms => new Date(ms + OFF).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', timeZone: 'UTC' });
const fmtIso = ms => new Date(ms + OFF).toISOString().slice(0, 10);
const fromIso = s => Date.parse(s + 'T00:00:00Z') - OFF;

const PERIODS = [['today', 'Today'], ['yesterday', 'Yesterday'], ['7d', '7 days'], ['30d', '30 days'], ['90d', '90 days'], ['month', 'This month'], ['lastmonth', 'Last month'], ['custom', 'Custom']];
const KEY = 'nyotly-cc-period';
let state = (() => { try { return JSON.parse(sessionStorage.getItem(KEY)) || { k: '30d' }; } catch { return { k: '30d' }; } })();
const cache = new Map();

/** {from,to,pf,pt,label,cmp,days} — the period and the one just before it, of the same length. */
function range(p) {
  const now = Date.now(), t0 = d0(now);
  let from, to, pf, pt;
  switch (p.k) {
    case 'today': from = t0; to = now; pf = t0 - DAY; pt = now - DAY; break;
    case 'yesterday': from = t0 - DAY; to = t0; pf = t0 - 2 * DAY; pt = t0 - DAY; break;
    case 'month': from = monthStart(now); to = now; pf = monthStart(now, 1); pt = Math.min(pf + (to - from), from); break;
    case 'lastmonth': from = monthStart(now, 1); to = monthStart(now); pf = monthStart(now, 2); pt = from; break;
    case 'custom': { from = fromIso(p.from); to = Math.min(fromIso(p.to) + DAY, now); const len = to - from; pf = from - len; pt = from; break; }
    default: { const n = { '7d': 7, '30d': 30, '90d': 90 }[p.k] || 30; from = t0 - (n - 1) * DAY; to = now; pf = from - n * DAY; pt = to - n * DAY; }
  }
  const days = Math.round((d0(to - 1) - d0(from)) / DAY) + 1;
  const span = (a, b) => d0(a) === d0(b - 1) ? fmtDay(a) : `${fmtDay(a)} – ${fmtDay(b - 1)}`;
  return { from, to, pf, pt, days, label: span(from, to), cmp: p.k === 'today' ? 'yesterday at this time' : span(pf, pt) };
}

async function load(r, fn = 'admin_analytics') {
  const key = `${fn}|${r.from}|${r.to}`;
  if (cache.has(key) && Date.now() - cache.get(key).t < 60e3) return cache.get(key).v;
  const iso = ms => new Date(ms).toISOString();
  const v = await Promise.all([rpc(fn, { p_from: iso(r.from), p_to: iso(r.to) }), rpc(fn, { p_from: iso(r.pf), p_to: iso(r.pt) })]);
  cache.set(key, { t: Date.now(), v });
  return v;
}

/* ── small pieces (shared with geo.js) ── */
const I = {
  users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.8c2 .7 3.2 2.4 3.6 5.2"/>',
  visit: '<path d="M4 12h12M12 6l6 6-6 6"/><path d="M20 4v16"/>',
  page: '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
  spark: '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  pulse: '<path d="M3 12h4l3-7 4 14 3-7h4"/>',
};
const dur = s => { s = Math.round(s || 0); return s < 60 ? `${s}s` : `${Math.floor(s / 60)}m ${String(s % 60).padStart(2, '0')}s`; };
function chg(now, prev, cmp) {
  if (cmp == null) return $('span', { class: 'cc-chg', text: 'No earlier data to compare' });
  if (!prev && !now) return $('span', { class: 'cc-chg', text: `Same as ${cmp}` });
  if (!prev) return $('span', { class: 'cc-chg is-up', text: `New — none in ${cmp}` });
  const p = Math.round((now - prev) / prev * 100);
  return $('span', { class: `cc-chg ${p > 0 ? 'is-up' : p < 0 ? 'is-down' : ''}`, text: `${p > 0 ? '↑' : p < 0 ? '↓' : ''} ${Math.abs(p)}% vs ${cmp}` });
}
function kpi(label, value, prev, icon, r, fmt) {
  const n = $('b', { class: 'cc-stat-n', text: fmt ? fmt(value) : '0' });
  if (!fmt) queueMicrotask(() => countUp(n, value));
  return $('article', { class: 'cc-stat' }, $('div', { class: 'cc-stat-top' }, svg(I[icon], 'cc-ico'), $('span', { class: 'cc-stat-l', text: label })), n,
    $('p', { class: 'cc-stat-f' }, chg(value, prev, r.cmp)));
}
const panel = (title, hint, ...kids) => $('section', { class: 'cc-panel cc-an' }, $('div', { class: 'cc-an-h' }, $('h3', { text: title }), hint ? $('p', { class: 'cc-hint', text: hint }) : null), ...kids);
const page = p => p === '/' ? 'Home' : p || '—';

/* ── period bar ── */
function periodBar(r, rerender) {
  const custom = $('form', { class: 'cc-custom', hidden: state.k !== 'custom', onsubmit: e => {
    e.preventDefault(); const f = e.target.elements;
    if (!f.from.value || !f.to.value || f.from.value > f.to.value) return;
    state = { k: 'custom', from: f.from.value, to: f.to.value }; save(); rerender();
  } },
    $('label', {}, 'From', $('input', { type: 'date', name: 'from', required: true, max: fmtIso(Date.now()), value: state.from || fmtIso(Date.now() - 6 * DAY) })),
    $('label', {}, 'To', $('input', { type: 'date', name: 'to', required: true, max: fmtIso(Date.now()), value: state.to || fmtIso(Date.now()) })),
    $('button', { class: 'cc-btn cc-btn-gold cc-btn-sm', type: 'submit' }, 'Show'));
  return $('div', { class: 'cc-period' },
    $('div', { class: 'cc-subtabs', role: 'group', 'aria-label': 'Period' }, PERIODS.map(([k, l]) => $('button', { type: 'button', 'aria-pressed': String(state.k === k), onclick: () => {
      if (k === 'custom') { custom.hidden = false; custom.querySelector('input').focus(); return; }
      state = { k }; save(); rerender();
    } }, l))),
    custom,
    $('p', { class: 'cc-hint' }, $('b', { text: r.label }), ` · compared with ${r.cmp} · India time`));
}
const save = () => { try { sessionStorage.setItem(KEY, JSON.stringify(state)); } catch {} };

function emptyState(cur) {
  const since = cur.since ? new Date(cur.since).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' }) : null;
  return $('article', { class: 'cc-empty cc-an-empty' }, $('div', { class: 'cc-empty-ico' }, svg(I.pulse, 'cc-ico')),
    $('div', {}, $('h3', { text: since ? 'No visits in this period' : 'No visits recorded yet' }),
      $('p', { text: since ? `Counting started on ${since}. Choose a longer period to see more.` : 'Counting starts the moment this update goes live. Visits from your own browser while you use the Command Centre are left out.' })));
}

/* ── screens ── */
function traffic(cur, prev, r0) {
  const t = cur.totals, p = prev.totals;
  const start = cur.since ? d0(Date.parse(cur.since)) : null;             // first India day with any visit
  const r = start != null && r0.pt <= start ? { ...r0, cmp: null } : r0;     // the period before is entirely before counting began
  const dayMs = d => Date.parse(d + 'T00:00:00Z') - OFF;
  const multi = r.days > 1;
  const daily = cur.daily.map(d => start != null && dayMs(d.day) < start ? null : d.visitors);
  const pd = prev.daily.map(d => start != null && dayMs(d.day) < start ? null : d.visitors);
  const returning = Math.max(0, t.visitors - t.new_visitors);
  return [
    $('div', { class: 'cc-stats cc-stats-an' },
      kpi('Visitors', t.visitors, p.visitors, 'users', r),
      kpi('Visits', t.sessions, p.sessions, 'visit', r),
      kpi('Page views', t.pageviews, p.pageviews, 'page', r),
      kpi('New visitors', t.new_visitors, p.new_visitors, 'spark', r),
      kpi('Time per visit', t.sessions ? t.engaged_s / t.sessions : 0, p.sessions ? p.engaged_s / p.sessions : 0, 'clock', r, dur)),
    multi
      ? panel('Visitors by day', r.cmp == null ? 'Days before counting began are left blank.' : 'Gold line: this period. Dotted line: the period before.',
          lineChart({ labels: cur.daily.map(d => fmtDay(dayMs(d.day))), summary: `Daily visitors, ${r.label}`,
            series: [{ name: 'Visitors', values: daily, tone: 'gold' }, ...(r.cmp == null ? [] : [{ name: 'Period before', values: daily.map((_, i) => pd[i] ?? null), tone: 'ghost' }])] }))
      : null,
    panel('When people visit', 'Page views by hour of the day, India time.',
      barChart({ labels: cur.hourly.map(h => `${String(h.h).padStart(2, '0')}:00`), summary: 'Page views by hour', series: [{ name: 'Page views', values: cur.hourly.map(h => h.pageviews), tone: 'gold' }], every: 3 })),
    $('div', { class: 'cc-an-2' },
      panel('New and returning', 'A visitor is one browser — the same person on a phone and a laptop counts twice.',
        $('div', { class: 'cc-split', style: `--a:${t.visitors ? t.new_visitors / t.visitors * 100 : 0}%` }, $('i')),
        $('dl', { class: 'cc-dl' },
          $('div', {}, $('dt', { text: 'New' }), $('dd', { text: `${num(t.new_visitors)} · ${t.visitors ? Math.round(t.new_visitors / t.visitors * 100) : 0}%` })),
          $('div', {}, $('dt', { text: 'Returning' }), $('dd', { text: `${num(returning)} · ${t.visitors ? Math.round(returning / t.visitors * 100) : 0}%` })))),
      panel('Visits at a glance', null,
        $('dl', { class: 'cc-dl' },
          $('div', {}, $('dt', { text: 'Pages per visit' }), $('dd', { text: t.sessions ? (t.pageviews / t.sessions).toFixed(1) : '0' })),
          $('div', {}, $('dt', { text: 'Visits per visitor' }), $('dd', { text: t.visitors ? (t.sessions / t.visitors).toFixed(1) : '0' })),
          $('div', {}, $('dt', { text: 'Total time spent' }), $('dd', { text: dur(t.engaged_s) })),
          $('div', {}, $('dt', { text: 'A visit ends after' }), $('dd', { text: '30 quiet minutes' }))))),
  ];
}

function behaviour(cur) {
  const f = cur.funnel;
  return [
    panel('Customer journey', 'Each step counts visitors who got at least that far in this period.',
      funnel([
        { label: 'Visited NYOTLY', n: f.visit },
        { label: 'Explored designs or occasions', n: f.explore },
        { label: 'Opened a design', n: f.design },
        { label: 'Started personalising', n: f.personalise },
        { label: 'Reached checkout', n: f.checkout },
        { label: 'Paid', n: 0, note: 'Arrives with Razorpay · Phase 4' },
      ])),
    $('div', { class: 'cc-an-2' },
      panel('Most viewed pages', null, barList(cur.pages, { label: r => page(r.path), value: r => r.pageviews, sub: r => `${num(r.visitors)} visitor${r.visitors === 1 ? '' : 's'}` })),
      panel('Where visits start', 'The first page of each visit.', barList(cur.landing, { label: r => page(r.path), value: r => r.n })),
      panel('Where visits end', 'The last page seen before leaving.', barList(cur.exits, { label: r => page(r.path), value: r => r.n })),
      panel('What people search for', 'Searches on the designs page, and how often nothing was found.',
        barList(cur.searches, { label: r => r.q, value: r => r.n, sub: r => r.zero ? `${num(r.zero)}× no results` : '', empty: 'No searches in this period.' }))),
  ];
}

const RATE = { lcp: [2500, 4000], cls: [0.1, 0.25], inp: [200, 500] };
function vital(name, k, v, samples) {
  if (v == null) return $('div', { class: 'cc-vital' }, $('span', { text: name }), $('b', { text: '—' }), $('small', { text: 'No readings yet' }));
  const [good, poor] = RATE[k], grade = v <= good ? ['Good', 'ok'] : v <= poor ? ['Needs work', 'warn'] : ['Slow', 'bad'];
  return $('div', { class: `cc-vital is-${grade[1]}` }, $('span', { text: name }),
    $('b', { text: k === 'cls' ? Number(v).toFixed(2) : `${(v / 1000).toFixed(v < 1000 ? 2 : 1)}s` }),
    $('small', { text: samples < 20 ? `${grade[0]} · too few readings to judge` : grade[0] }));
}
function devices(cur) {
  const dv = cur.devices.map(d => ({ ...d, rate: d.visitors ? d.checkouts / d.visitors : 0 }));
  const m = dv.find(d => d.device === 'mobile'), dk = dv.find(d => d.device === 'desktop');
  const flag = m && dk && m.visitors >= 50 && dk.visitors >= 50 && dk.rate > 0 && m.rate < dk.rate / 2;
  const NAME = { mobile: 'Phones', desktop: 'Computers', tablet: 'Tablets' };
  const vt = cur.vitals || {};
  return [
    flag ? $('p', { class: 'cc-error cc-flag', text: `Phones reach checkout at ${(m.rate * 100).toFixed(1)}% — less than half the rate of computers (${(dk.rate * 100).toFixed(1)}%). Worth checking the phone experience.` }) : null,
    panel('Devices', 'Visitors, and how many of them reached checkout.',
      barList(dv, { label: d => NAME[d.device] || d.device, value: d => d.visitors, sub: d => `${num(d.checkouts)} reached checkout · ${(d.rate * 100).toFixed(1)}%` })),
    $('div', { class: 'cc-an-2' },
      panel('Browsers', null, barList(cur.browsers, { label: r => r.browser, value: r => r.visitors })),
      panel('Systems', null, barList(cur.os, { label: r => r.os, value: r => r.visitors })),
      panel('Screen sizes', 'Small phone < 400px · Phone < 768 · Tablet < 1100 · Laptop < 1600.', barList(cur.screens, { label: r => r.screen, value: r => r.visitors })),
      panel('Real page speed', `From visitors’ own devices (75th percentile) · ${num(vt.samples || 0)} readings.`,
        $('div', { class: 'cc-vitals' },
          vital('Main content shows', 'lcp', vt.lcp_p75, vt.samples || 0),
          vital('Layout stays still', 'cls', vt.cls_p75, vt.samples || 0),
          vital('Responds to taps', 'inp', vt.inp_p75, vt.samples || 0)))),
  ];
}

export async function renderAnalytics(k, view) {
  const draw = async () => {
    let r = range(state);
    view.replaceChildren(periodBar(r, draw), $('div', { class: 'cc-skel-grid' }, Array.from({ length: 4 }, () => $('div', { class: 'cc-skel' }))));
    let cur, prev;
    const fn = k === 'geo' ? 'admin_geo' : k === 'sources' ? 'admin_sources' : 'admin_analytics';
    try { [cur, prev] = await load(r, fn); }
    catch (e) { if (e.status === 401 || e.status === 403) throw e; view.lastChild.replaceWith($('p', { class: 'cc-error', text: 'Could not load the numbers: ' + e.message })); return; }
    if (cur.since && r.pt <= d0(Date.parse(cur.since))) r = { ...r, cmp: null };   // the period before is entirely before counting began
    const empty = k === 'geo' ? !cur.visitors : k === 'sources' ? !cur.sessions : !cur.totals.pageviews && !cur.funnel.checkout;
    const body = empty ? [emptyState(cur)]
      : k === 'geo' ? (await import('./geo.js')).geoView(cur, prev, r)
      : k === 'sources' ? (await import('./geo.js')).sourcesView(cur, prev, r)
      : k === 'traffic' ? traffic(cur, prev, r) : k === 'journey' ? behaviour(cur) : devices(cur);
    view.lastChild.replaceWith($('div', { class: 'cc-an-body' }, body,
      $('p', { class: 'cc-foot', text: 'Counted privately, without cookies. Bots, your own admin browser and demo invitations are left out. Approximate by nature — browsers that block tracking are not counted.' })));
  };
  await draw();
}

export { panel, chg, fmtDay, fmtIso, d0, OFF, DAY };
