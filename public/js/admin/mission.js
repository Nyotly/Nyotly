// Command Centre · Mission summary — every headline number in one place, from /api/admin/summary (real records only).
import { $, num, session, when } from './core.js';
import { barList } from './charts.js';

const COUNTRY = new Intl.DisplayNames(['en-IN'], { type: 'region' });
const countryName = c => { try { return c && c !== 'Unknown' ? `${COUNTRY.of(c)}` : 'Unknown'; } catch { return c; } };
const rupees = p => `₹${Math.round((p || 0) / 100).toLocaleString('en-IN')}`;
const tile = (label, value, foot, tone = '') => $('article', { class: `ms-tile ${tone}` }, $('span', { class: 'ms-l', text: label }), $('b', { class: 'ms-n', text: value }), foot ? $('small', { class: 'ms-f', text: foot }) : null);
const panel = (title, ...kids) => $('section', { class: 'ms-panel' }, $('h3', { class: 'ms-h', text: title }), ...kids);
// Google's published "good" limits for real-visitor speed
const grade = (v, good, poor) => v == null ? ['No data yet', ''] : v <= good ? ['Good', 'is-good'] : v <= poor ? ['Needs work', 'is-warn'] : ['Poor', 'is-bad'];

export async function missionSection(go) {
  const box = $('section', { class: 'ms', 'aria-labelledby': 'ms-h' }, $('div', { class: 'cc-sec-row' }, $('h3', { class: 'cc-sec-h', id: 'ms-h', text: 'Mission summary' })),
    $('div', { class: 'cc-skel-grid' }, Array.from({ length: 4 }, () => $('div', { class: 'cc-skel' }))));
  let d;
  try {
    const r = await fetch('/api/admin/summary', { headers: { Authorization: `Bearer ${session.access_token}` } });
    if (!r.ok) throw new Error((await r.json().catch(() => ({}))).error || `Could not load (${r.status})`);
    d = await r.json();
  } catch (e) { box.lastChild.replaceWith($('p', { class: 'cc-hint', text: 'The summary could not be loaded just now: ' + e.message })); return box; }

  const since = d.counting_since ? `Since ${new Date(d.counting_since).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' })}` : 'Counting has just started';
  const window = d.older_daily?.days ? `Last ${d.window_days} days in detail` : since;
  const perf = d.performance, lcp = grade(perf.lcp_ms, 2500, 4000), inp = grade(perf.inp_ms, 200, 500), cls = grade(perf.cls, 0.1, 0.25);
  const site = [lcp, inp, cls].every(g => g[1] === 'is-good') ? 'Fast' : [lcp, inp, cls].some(g => g[1] === 'is-bad') ? 'Slow' : perf.samples ? 'Okay' : '—';

  box.lastChild.replaceWith($('div', { class: 'ms-body' },
    $('div', { class: 'ms-tiles' },
      tile('Total visitors', num(d.visitors), window),
      tile('Total visits', num(d.visits), d.older_daily?.days ? `+ ${num(d.older_daily.visits)} earlier visits` : 'One visit = one sitting'),
      tile('Total revenue', rupees(d.revenue.total_paise), `Website ${rupees(d.revenue.website_paise)} · Video ${rupees(d.revenue.video_paise)}`, 'is-gold'),
      tile('Live invitations', num(d.website.live), 'Paid and open for guests'),
      tile('Website invitations', num(d.website.total), `${num(d.website.live)} live · ${num(d.website.drafts)} drafts`),
      tile('Video invitations sold', num(d.video.paid), `${rupees(d.revenue.video_paise)} earned`),
      tile('PDFs created', num(d.pdf_created), 'Counting since this update'),
      tile('Website speed', site, perf.samples ? 'Real visitors, last 28 days' : 'Waiting for visitor data', site === 'Fast' ? 'is-good' : site === 'Slow' ? 'is-bad' : '')),
    $('div', { class: 'ms-grid' },
      panel('Visitors by country', barList(d.countries, { label: c => countryName(c.name), value: c => c.visitors, empty: 'No visits recorded yet.' })),
      panel('India · visitors by state', barList(d.india_states, { label: s => s.name, value: s => s.visitors, empty: 'No visits from India recorded yet.' })),
      panel('Where visitors come from', barList(d.sources, { label: s => s.name, value: s => s.visits, empty: 'No visits recorded yet.' }),
        $('p', { class: 'cc-hint', text: 'Counted per visit. WhatsApp and some apps hide where a click came from, so those show as Direct.' })),
      panel('Devices', barList(d.devices, { label: x => x.name, value: x => x.visitors, empty: 'No visits recorded yet.' })),
      panel('Website performance',
        $('ul', { class: 'ms-vitals' },
          $('li', { class: lcp[1] }, $('span', { text: 'Loading speed' }), $('b', { text: perf.lcp_ms == null ? '—' : `${(perf.lcp_ms / 1000).toFixed(1)} s` }), $('small', { text: lcp[0] })),
          $('li', { class: inp[1] }, $('span', { text: 'Response to taps' }), $('b', { text: perf.inp_ms == null ? '—' : `${Math.round(perf.inp_ms)} ms` }), $('small', { text: inp[0] })),
          $('li', { class: cls[1] }, $('span', { text: 'Layout stability' }), $('b', { text: perf.cls == null ? '—' : perf.cls.toFixed(2) }), $('small', { text: cls[0] }))),
        $('p', { class: 'cc-hint', text: 'Measured on real visitors’ phones and computers (3 in 4 visits were at least this good).' })),
      panel('Prices',
        $('p', { class: 'cc-hint', text: 'Change what customers pay for any design, or every design at once. Checkout uses the new price straight away.' }),
        $('button', { class: 'cc-btn cc-btn-gold', type: 'button', onclick: () => go('designs', 'prices') }, 'Update prices'))),
    panel(`Live invitations (${num(d.website.live)})`,
      d.website.live_list.length ? $('ul', { class: 'ms-links' }, d.website.live_list.map(i => $('li', {},
        $('a', { href: `/i/${i.slug}`, target: '_blank', rel: 'noopener', text: `nyotly.com/i/${i.slug}` }), $('small', { text: `${i.design} · ${when(i.since)}` }))))
        : $('p', { class: 'cc-hint', text: 'No live invitations yet.' }))));
  return box;
}
