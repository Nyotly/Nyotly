// Command Centre · Geography and Acquisition (Phase 3). Counts only; location is the network's estimate.
import { $, num, toast } from './core.js';
import { lineChart, barList } from './charts.js';
import { panel, chg, fmtDay, OFF } from './analytics.js';

/* India as a tile map: one equal tile per state / union territory, placed roughly where it lies.
   Equal tiles keep small states tappable on a phone and avoid drawing borders. [code, name, col, row] */
const TILES = [
  ['JK', 'Jammu & Kashmir', 2, 0], ['LA', 'Ladakh', 3, 0],
  ['PB', 'Punjab', 2, 1], ['HP', 'Himachal Pradesh', 3, 1],
  ['CH', 'Chandigarh', 1, 2], ['HR', 'Haryana', 2, 2], ['UT', 'Uttarakhand', 3, 2],
  ['RJ', 'Rajasthan', 1, 3], ['DL', 'Delhi', 2, 3], ['UP', 'Uttar Pradesh', 3, 3], ['BR', 'Bihar', 4, 3], ['SK', 'Sikkim', 5, 3], ['AR', 'Arunachal Pradesh', 7, 3],
  ['GJ', 'Gujarat', 0, 4], ['MP', 'Madhya Pradesh', 1, 4], ['CT', 'Chhattisgarh', 2, 4], ['JH', 'Jharkhand', 3, 4], ['WB', 'West Bengal', 4, 4], ['ML', 'Meghalaya', 5, 4], ['AS', 'Assam', 6, 4], ['NL', 'Nagaland', 7, 4],
  ['DH', 'Dadra & Nagar Haveli and Daman & Diu', 0, 5], ['MH', 'Maharashtra', 1, 5], ['TG', 'Telangana', 2, 5], ['OR', 'Odisha', 3, 5], ['TR', 'Tripura', 5, 5], ['MZ', 'Mizoram', 6, 5], ['MN', 'Manipur', 7, 5],
  ['GA', 'Goa', 0, 6], ['KA', 'Karnataka', 1, 6], ['AP', 'Andhra Pradesh', 2, 6],
  ['LD', 'Lakshadweep', 0, 7], ['KL', 'Kerala', 1, 7], ['TN', 'Tamil Nadu', 2, 7], ['PY', 'Puducherry', 3, 7], ['AN', 'Andaman & Nicobar', 4, 7],
];
const ALIAS = { CG: 'CT', OD: 'OR', TS: 'TG', UK: 'UT', DD: 'DH', DN: 'DH' };
const NAMEKEY = Object.fromEntries(TILES.map(([c, n]) => [n.toLowerCase().replace(/[^a-z]/g, ''), c]));
Object.assign(NAMEKEY, { nationalcapitalterritoryofdelhi: 'DL', delhinct: 'DL', orissa: 'OR', uttaranchal: 'UT', pondicherry: 'PY', jammuandkashmir: 'JK',
  andamanandnicobarislands: 'AN', dadraandnagarhavelianddamananddiu: 'DH', dadraandnagarhaveli: 'DH', damananddiu: 'DH' });
const keyOf = s => { const c = String(s.code || '').toUpperCase(); if (TILES.some(t => t[0] === c)) return c; if (ALIAS[c]) return ALIAS[c];
  return NAMEKEY[String(s.region || s.code || '').toLowerCase().replace(/&/g, 'and').replace(/[^a-z]/g, '')] || null; };
const NAME = Object.fromEntries(TILES.map(([c, n]) => [c, n]));
const country = c => { try { return new Intl.DisplayNames(['en'], { type: 'region' }).of(c); } catch { return c; } };
const pct = (a, b) => b ? `${Math.round(a / b * 100)}%` : '0%';
const kv = (k, v) => $('div', {}, $('dt', { text: k }), $('dd', {}, v));
const MIN_RATE = 30;                                                   // show a state's conversion only from 30 visitors

/** merge rows that point to the same state (codes and names differ between networks) */
function byState(rows) {
  const m = {};
  for (const s of rows || []) { const k = keyOf(s); if (!k) continue; const a = m[k] ||= { code: k, visitors: 0, sessions: 0, previews: 0, personalise: 0, checkouts: 0 };
    for (const f of ['visitors', 'sessions', 'previews', 'personalise', 'checkouts']) a[f] += s[f] || 0; }
  return m;
}

function stat(label, value, sub) {
  return $('article', { class: 'cc-stat' }, $('div', { class: 'cc-stat-top' }, $('span', { class: 'cc-stat-l', text: label })), $('b', { class: 'cc-stat-n', text: value }), sub ? $('p', { class: 'cc-stat-f' }, sub) : null);
}

export function geoView(cur, prev, r) {
  const S = byState(cur.states), P = byState(prev.states);
  const max = Math.max(1, ...Object.values(S).map(s => s.visitors));
  const ranked = Object.values(S).sort((a, b) => b.visitors - a.visitors);
  const detail = $('div', { class: 'cc-geo-detail', 'aria-live': 'polite' });
  const show = code => {
    map.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.c === code)));
    const s = S[code], p = P[code];
    if (!s) return detail.replaceChildren($('h4', { text: NAME[code] }), $('p', { class: 'cc-hint', text: 'No visits from here in this period.' }));
    detail.replaceChildren($('h4', { text: NAME[code] }),
      $('dl', { class: 'cc-dl' },
        kv('Visitors', [$('b', { text: num(s.visitors) }), ' ', chg(s.visitors, p?.visitors || 0, r.cmp)]),
        kv('Share of visitors in India', pct(s.visitors, cur.india)),
        kv('Visits', num(s.sessions)),
        kv('Opened a design', num(s.previews)),
        kv('Started personalising', num(s.personalise)),
        kv('Reached checkout', s.visitors >= MIN_RATE ? `${num(s.checkouts)} · ${pct(s.checkouts, s.visitors)} of visitors` : `${num(s.checkouts)} · rate shown from ${MIN_RATE} visitors`)));
  };
  const map = $('div', { class: 'cc-tilemap', role: 'group', 'aria-label': 'Visitors by state' }, TILES.map(([c, n, x, y]) => {
    const v = S[c]?.visitors || 0, step = v ? Math.max(1, Math.ceil(v / max * 5)) : 0;
    return $('button', { type: 'button', class: `cc-tile s${step}`, 'data-c': c, style: `grid-column:${x + 1};grid-row:${y + 1}`, 'aria-pressed': 'false',
      'aria-label': `${n}: ${num(v)} visitor${v === 1 ? '' : 's'}`, title: n, onclick: () => show(c) }, $('b', { text: c }), $('small', { text: v ? num(v) : '' }));
  }));
  if (ranked[0]) queueMicrotask(() => show(ranked[0].code)); else detail.append($('p', { class: 'cc-hint', text: 'Tap a state to see its numbers.' }));

  const outside = cur.visitors - cur.india - cur.unknown;
  const days = (cur.days || []).map(d => fmtDay(Date.parse(d + 'T00:00:00Z') - OFF));
  const tones = ['gold', 'teal', 'rose'];
  return [
    $('div', { class: 'cc-stats cc-stats-an' },
      stat('Visitors in India', num(cur.india), `${pct(cur.india, cur.visitors)} of all visitors`),
      stat('States reached', num(ranked.length), `of ${TILES.length} states and union territories`),
      stat('Outside India', num(Math.max(0, outside)), `${pct(Math.max(0, outside), cur.visitors)} of all visitors`),
      stat('Location unknown', num(cur.unknown), 'The network gave no location')),
    $('div', { class: 'cc-geo' },
      panel('India', 'Darker = more visitors. Tap a state.', map,
        $('div', { class: 'cc-geo-legend', 'aria-hidden': 'true' }, $('span', { text: 'Fewer' }), [1, 2, 3, 4, 5].map(i => $('i', { class: `s${i}` })), $('span', { text: 'More' }))),
      panel('Selected state', null, detail)),
    $('div', { class: 'cc-an-2' },
      panel('Top states', null, barList(ranked.slice(0, 10), { label: s => NAME[s.code], value: s => s.visitors, sub: s => chgText(s.visitors, P[s.code]?.visitors, r.cmp) })),
      panel('Top cities', 'The nearest city the network can tell — often the internet provider’s city.',
        barList(cur.cities, { label: c => c.country === 'IN' ? `${c.city}${c.region ? ', ' + c.region : ''}` : `${c.city}, ${country(c.country)}`, value: c => c.visitors })),
      cur.trend?.length && days.length > 1 ? panel('Top states over time', 'Visitors per day.',
        lineChart({ labels: days, half: true, summary: 'Visitors per day in the top states', series: cur.trend.map((t, i) => ({ name: NAME[keyOf(t)] || t.region || t.code, values: t.daily, tone: tones[i] })) })) : null,
      panel('Countries', null, barList(cur.countries, { label: c => country(c.country), value: c => c.visitors }))),
  ];
}
const chgText = (now, prev, cmp) => { if (cmp == null) return ''; if (!prev) return now ? 'new this period' : ''; const p = Math.round((now - prev) / prev * 100); return `${p >= 0 ? '↑' : '↓'} ${Math.abs(p)}%`; };

/* ── Acquisition ── */
const CH = {
  direct: ['Direct', 'Typed the address, a bookmark, or an app that hides the link’s origin (WhatsApp often does)'],
  ai: ['ChatGPT & AI assistants', 'ChatGPT, Perplexity, Gemini, Copilot, Claude and others'],
  google: ['Google', 'Google search (not ads)'], search: ['Other search engines', 'Bing, DuckDuckGo, Yahoo and others'],
  instagram: ['Instagram', ''], facebook: ['Facebook', 'Including Messenger'], whatsapp: ['WhatsApp', 'Only when the link said so — use tagged links'],
  youtube: ['YouTube', ''], social: ['Other social', 'Pinterest, X, LinkedIn, Telegram, ShareChat and others'],
  paid: ['Paid ads', 'Links marked as ads (cpc, paid, sponsored) or from Google/Facebook ad clicks'], campaign: ['Tagged campaigns', 'Links you tagged with a source or campaign name'],
  referral: ['Other websites', 'Links from other sites'], unknown: ['Unknown', 'The first page of the visit was not counted (e.g. it began before counting started)'],
};
export function sourcesView(cur, prev, r) {
  const P = Object.fromEntries((prev.channels || []).map(c => [c.channel, c]));
  const top = cur.channels[0];
  const tagged = cur.campaigns.reduce((a, c) => a + c.sessions, 0);
  return [
    $('div', { class: 'cc-stats cc-stats-3' },
      stat('Visits', num(cur.sessions), chg(cur.sessions, prev.sessions, r.cmp)),
      stat('Biggest source', top ? CH[top.channel]?.[0] || top.channel : '—', top ? `${pct(top.sessions, cur.sessions)} of visits` : ''),
      stat('From tagged links', num(tagged), `${pct(tagged, cur.sessions)} of visits`)),
    panel('Where visits come from', 'Each visit is credited to where its first page came from.',
      barList(cur.channels, { label: c => CH[c.channel]?.[0] || c.channel, value: c => c.sessions,
        sub: c => `${num(c.previews)} opened a design · ${num(c.checkouts)} checkout${c.checkouts === 1 ? '' : 's'}${r.cmp != null ? ' · ' + chgText(c.sessions, P[c.channel]?.sessions, r.cmp) : ''}`.replace(/ · $/, '') }),
      $('details', { class: 'cc-astable' }, $('summary', { text: 'What these mean' }),
        $('dl', { class: 'cc-dl' }, Object.values(CH).filter(([, d]) => d).map(([n, d]) => kv(n, d))))),
    panel('Which sources lead somewhere', `Share of visits from each source that went on to each step. Shown once a source has ${MIN_RATE} visits.`,
      $('div', { class: 'cc-rates' }, cur.channels.map(c => $('article', { class: 'cc-rate' },
        $('h4', {}, CH[c.channel]?.[0] || c.channel, $('small', { text: ` · ${num(c.sessions)} visit${c.sessions === 1 ? '' : 's'}` })),
        c.sessions < MIN_RATE ? $('p', { class: 'cc-hint', text: 'Too few visits to compare yet.' })
          : $('dl', { class: 'cc-dl' }, kv('Opened a design', pct(c.previews, c.sessions)), kv('Started personalising', pct(c.personalise, c.sessions)), kv('Reached checkout', pct(c.checkouts, c.sessions)), kv('Paid', 'Phase 4')))))),
    $('div', { class: 'cc-an-2' },
      panel('Campaigns', 'Visits from links tagged with utm_source / utm_medium / utm_campaign.',
        cur.campaigns.length ? $('div', { class: 'cc-rates' }, cur.campaigns.map(c => $('article', { class: 'cc-rate' },
          $('h4', { text: c.campaign }), $('p', { class: 'cc-hint', text: `${c.source} · ${c.medium}` }),
          $('dl', { class: 'cc-dl' }, kv('Visits', num(c.sessions)), kv('Opened a design', num(c.previews)), kv('Started personalising', num(c.personalise)), kv('Reached checkout', num(c.checkouts)), kv('Orders', 'Arrives with Razorpay · Phase 4')))))
          : $('p', { class: 'cc-hint cc-pad', text: 'No tagged links used yet. Make one below and use it in your Instagram bio, WhatsApp messages or ads.' })),
      panel('Other websites sending visits', null, barList(cur.referrers, { label: x => x.host, value: x => x.sessions, empty: 'No other websites have sent visits in this period.' }))),
    linkBuilder(),
  ];
}

/* tagged-link maker: so Instagram, WhatsApp and ads show up by name */
function linkBuilder() {
  const out = $('output', { class: 'cc-linkout' }), copy = $('button', { type: 'button', class: 'cc-btn cc-btn-gold cc-btn-sm', disabled: true }, 'Copy link');
  const f = $('form', { class: 'cc-linkform', oninput: () => build(), onsubmit: e => e.preventDefault() },
    field('Page', $('select', { name: 'page' }, [['/', 'Home'], ['/invitations', 'All designs'], ['/occasions', 'Occasions'], ['/pricing', 'Pricing']].map(([v, l]) => $('option', { value: v, text: l })))),
    field('Where you will share it', $('select', { name: 'src' }, [['instagram|social', 'Instagram post or bio'], ['instagram|paid_social', 'Instagram ad'], ['facebook|social', 'Facebook post'], ['facebook|paid_social', 'Facebook ad'],
      ['whatsapp|message', 'WhatsApp message or status'], ['google|cpc', 'Google ad'], ['youtube|video', 'YouTube'], ['influencer|social', 'Influencer'], ['email|email', 'Email']].map(([v, l]) => $('option', { value: v, text: l })))),
    field('Campaign name', $('input', { name: 'camp', placeholder: 'e.g. diwali-weddings', maxlength: '60', autocomplete: 'off' })));
  function build() {
    const [s, m] = f.elements.src.value.split('|'), c = f.elements.camp.value.trim().toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
    if (!c) { out.textContent = 'Add a campaign name to make the link.'; copy.disabled = true; return; }
    out.textContent = `https://nyotly.com${f.elements.page.value}?utm_source=${s}&utm_medium=${m}&utm_campaign=${c}`; copy.disabled = false;
  }
  copy.onclick = async () => { try { await navigator.clipboard.writeText(out.textContent); toast('Link copied.'); } catch { toast('Could not copy — select the link and copy it.', true); } };
  build();
  return panel('Make a tagged link', 'Visits from this link will appear here under its campaign name.', f, out, copy);
}
const field = (l, input) => $('label', { class: 'cc-field' }, $('span', { text: l }), input);
