// Command Centre · Revenue and Customers — real orders only (verified Razorpay payments). Test payments are shown apart
// and never counted as revenue. Customer mobile numbers are never stored in full: only the last 4 digits appear here.
import { $, rest, rpc, num, rupee, when, toast, session } from './core.js';

const IST = d => new Date(Date.parse(d) + 5.5 * 3600e3).toISOString();
const monthOf = d => IST(d).slice(0, 7);
const monthName = m => new Date(`${m}-15T00:00:00Z`).toLocaleDateString('en-IN', { month: 'short', year: 'numeric' });

async function load() {
  const [orders, invs, tpls] = await Promise.all([
    rest('orders?select=ref,invitation_id,template_id,amount_paise,mode,status,paid_at,created_at,mobile_last4,mobile_source,failure_reason,partner,list_amount_paise&order=created_at.desc&limit=5000'),
    rest('invitations?select=id,slug,payment_status,status&is_demo=eq.false&limit=5000'),
    rest('templates?select=id,name&limit=500'),
  ]);
  const inv = new Map(invs.map(i => [i.id, i])), tpl = new Map(tpls.map(t => [t.id, t.name]));
  return { orders, inv, tpl };
}
const stat = (label, value, foot) => $('article', { class: 'cc-stat' }, $('div', { class: 'cc-stat-top' }, $('span', { class: 'cc-stat-l', text: label })), $('b', { class: 'cc-stat-n', text: value }), foot ? $('p', { class: 'cc-stat-f', text: foot }) : null);

export async function renderBusiness(k, view) {
  view.replaceChildren($('p', { class: 'cc-hint', text: 'Loading…' }));
  const d = await load();
  if (k === 'orders') return ordersView(view, d);
  if (k === 'revenue') return revenue(view, d);
  return customers(view, d);
}

function revenue(view, { orders, tpl }) {
  const live = orders.filter(o => o.mode === 'live'), paid = live.filter(o => o.status === 'paid');
  const total = paid.reduce((a, o) => a + o.amount_paise, 0) / 100;
  const since = days => paid.filter(o => Date.now() - Date.parse(o.paid_at) < days * 864e5).reduce((a, o) => a + o.amount_paise, 0) / 100;
  const failed = live.filter(o => o.status === 'failed').length, started = live.filter(o => o.status === 'created').length;
  const byMonth = {}, byDesign = {};
  for (const o of paid) { const m = monthOf(o.paid_at); byMonth[m] = (byMonth[m] || 0) + o.amount_paise / 100; const n = tpl.get(o.template_id) || o.template_id; (byDesign[n] ||= { n: 0, sum: 0 }); byDesign[n].n++; byDesign[n].sum += o.amount_paise / 100; }
  const months = Object.entries(byMonth).sort((a, b) => a[0].localeCompare(b[0])).slice(-12), max = Math.max(1, ...months.map(m => m[1]));
  const tests = orders.filter(o => o.mode === 'test').length;
  view.replaceChildren(
    $('p', { class: 'cc-lede', text: 'Only payments verified with Razorpay are counted. Practice (test) payments are excluded.' }),
    $('div', { class: 'cc-stats' }, stat('Revenue, all time', rupee(total), `${num(paid.length)} paid orders`), stat('Last 30 days', rupee(since(30)), `Last 7 days: ${rupee(since(7))}`),
      stat('Average order', rupee(paid.length ? Math.round(total / paid.length) : 0)), stat('Not completed', num(started + failed), `${num(failed)} failed · ${num(started)} started, not paid`)),
    $('section', { class: 'cc-sec' }, $('h3', { class: 'cc-sec-h', text: 'Revenue by month' }),
      months.length ? $('ul', { class: 'cc-barlist' }, months.map(([m, v], i) => $('li', { style: `--w:${(v / max * 100).toFixed(1)}%;--d:${i * 40}ms` }, $('span', { class: 'cc-bl-l', text: monthName(m) }), $('span', { class: 'cc-bl-v', text: rupee(v) })))) : $('p', { class: 'cc-hint', text: 'No paid orders yet.' })),
    $('section', { class: 'cc-sec' }, $('h3', { class: 'cc-sec-h', text: 'By design' }),
      Object.keys(byDesign).length ? $('div', { class: 'cc-tablewrap' }, $('table', { class: 'cc-table' }, $('thead', {}, $('tr', {}, $('th', { text: 'Design' }), $('th', { text: 'Orders' }), $('th', { text: 'Revenue' }))),
        $('tbody', {}, Object.entries(byDesign).sort((a, b) => b[1].sum - a[1].sum).map(([n, v]) => $('tr', {}, $('td', { text: n }), $('td', { text: num(v.n) }), $('td', { text: rupee(v.sum) })))))) : $('p', { class: 'cc-hint', text: 'Nothing yet.' })),
    tests ? $('p', { class: 'cc-hint', text: `${num(tests)} test-mode orders exist and are not counted.` }) : null);
}

async function customers(view, { orders, inv, tpl }) {
  let summary = null; try { summary = await rpc('admin_platform_summary'); } catch {}
  const paid = orders.filter(o => o.status === 'paid');
  const q = $('input', { type: 'search', class: 'cc-field-in', placeholder: 'Search Order ID, invitation address or last 4 digits', 'aria-label': 'Search orders', style: 'width:100%;min-height:44px;padding:8px 12px;border-radius:10px;border:1px solid rgba(0,0,0,.15)' });
  const body = $('tbody', {});
  const draw = () => {
    const s = q.value.trim().toLowerCase().replace(/\s/g, '');
    const list = paid.filter(o => !s || [o.ref, inv.get(o.invitation_id)?.slug, o.mobile_last4].some(x => String(x || '').toLowerCase().replace(/-/g, '').includes(s.replace(/-/g, ''))));
    body.replaceChildren(...list.slice(0, 200).map(o => { const i = inv.get(o.invitation_id); return $('tr', {},
      $('td', {}, $('b', { text: o.ref }), $('div', { class: 'cc-hint', text: when(o.paid_at) })),
      $('td', {}, i ? $('a', { href: `/i/${i.slug}`, target: '_blank', rel: 'noopener', text: i.slug }) : '—', $('div', { class: 'cc-hint', text: tpl.get(o.template_id) || o.template_id })),
      $('td', { text: `${rupee(o.amount_paise / 100)}${o.mode === 'test' ? ' (test)' : ''}` }),
      $('td', { text: o.mobile_last4 ? `••••${o.mobile_last4}${o.mobile_source === 'support' ? ' (support)' : ''}` : 'Not on record' })); }));
  };
  q.addEventListener('input', draw);
  const ref = $('input', { id: 'cs-ref', autocomplete: 'off', placeholder: 'NY-XXXX-XXXX-XXXX', required: true }), mob = $('input', { id: 'cs-mob', type: 'tel', autocomplete: 'off', placeholder: 'Customer mobile', required: true });
  const st = $('p', { class: 'cc-hint', role: 'status' });
  const form = $('form', { class: 'cc-panel cc-form', onsubmit: async e => {
    e.preventDefault(); st.textContent = '';
    if (!confirm(`Link this mobile number to ${ref.value.trim()}? The customer will then sign in with it.`)) return;
    try {
      const r = await fetch('/api/admin/order-mobile', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${session.access_token}` }, body: JSON.stringify({ orderId: ref.value, mobile: mob.value }) });
      const j = await r.json().catch(() => ({})); if (!r.ok) throw new Error(j.error || 'Could not save.');
      toast(`Linked ••••${j.last4} to ${j.ref}`); mob.value = ''; const o = paid.find(x => x.ref === j.ref); if (o) { o.mobile_last4 = j.last4; o.mobile_source = 'support'; draw(); }
    } catch (err) { st.textContent = err.message; }
  } }, $('h3', { text: 'Help a customer sign in' }),
    $('p', { class: 'cc-hint', text: 'If a customer’s order has no mobile number (or a wrong one), check who they are first — e.g. they write from the email on the payment — then link their number here. The change is recorded in the activity log.' }),
    $('div', { class: 'cc-field' }, $('label', { for: 'cs-ref', text: 'Order ID' }), ref), $('div', { class: 'cc-field' }, $('label', { for: 'cs-mob', text: 'Mobile number' }), mob),
    $('button', { class: 'cc-btn cc-btn-gold', type: 'submit' }, 'Link mobile number'), st);
  const s = summary || {};
  view.replaceChildren(
    $('p', { class: 'cc-lede', text: 'Customers sign in at /my-invitations with their mobile number and Order ID. Guest details stay with the customer — only totals are shown here.' }),
    summary ? $('div', { class: 'cc-stats' }, stat('Paid orders', num(paid.length), `${num(s.orders_without_mobile)} without a mobile number`), stat('Guests added', num(s.guests), `${num(s.personal_links_opened)} personal links opened`),
      stat('RSVPs', num(s.rsvps), `${num(s.checkins)} event-day check-ins`), stat('Signed in now', num(s.active_sessions), `${num(s.collaborators)} family helpers`)) : null,
    $('div', { class: 'cc-cards2' }, form,
      $('article', { class: 'cc-panel' }, $('h3', { text: 'Waiting for customers' }), $('p', { class: 'cc-hint', text: summary ? `${num(s.wishes_pending)} wishes and ${num(s.photos_pending)} guest photos are waiting for their hosts to approve. Hosts moderate these themselves.` : 'Totals unavailable.' }))),
    $('section', { class: 'cc-sec' }, $('h3', { class: 'cc-sec-h', text: 'Paid orders' }), q,
      $('div', { class: 'cc-tablewrap', style: 'margin-top:10px' }, $('table', { class: 'cc-table' }, $('thead', {}, $('tr', {}, $('th', { text: 'Order' }), $('th', { text: 'Invitation' }), $('th', { text: 'Amount' }), $('th', { text: 'Mobile' }))), body))));
  draw();
}

/* Orders: every order with its Order ID — paid, started-not-paid, failed and test — newest first. */
const STATUS = { paid: 'Paid', created: 'Started, not paid', failed: 'Failed', refunded: 'Refunded' };
const TONE = { paid: '#1F7A4C', created: '#9A6A12', failed: '#B3261E', refunded: '#555', test: '#5B5BD6' };
function ordersView(view, { orders, inv, tpl }) {
  const tabs = [['all', 'All'], ['paid', 'Paid'], ['created', 'Not paid'], ['failed', 'Failed'], ['test', 'Test']];
  const count = f => orders.filter(o => match(o, f)).length;
  const match = (o, f) => f === 'all' ? true : f === 'test' ? o.mode === 'test' : o.mode !== 'test' && o.status === f;
  let filter = 'all';
  const q = $('input', { type: 'search', class: 'cc-field-in', placeholder: 'Search Order ID, design, invitation address or last 4 digits', 'aria-label': 'Search orders', style: 'width:100%;min-height:44px;padding:8px 12px;border-radius:10px;border:1px solid rgba(0,0,0,.15)' });
  const chips = $('div', { class: 'cc-chips', role: 'group', 'aria-label': 'Filter orders', style: 'display:flex;flex-wrap:wrap;gap:8px;margin:12px 0' });
  const body = $('ul', { style: 'list-style:none;margin:0;padding:0;display:grid;gap:10px' }), foot = $('p', { class: 'cc-hint', role: 'status' });
  const copy = async ref => { try { await navigator.clipboard.writeText(ref); toast(`Copied ${ref}`); } catch { toast('Could not copy — select the Order ID and copy it'); } };
  const drawChips = () => chips.replaceChildren(...tabs.map(([f, l]) => $('button', { type: 'button', class: 'cc-btn', 'aria-pressed': String(filter === f),
    style: `min-height:40px;padding:0 14px;border-radius:999px;${filter === f ? 'background:#5C1824;color:#fff' : 'background:#fff;box-shadow:inset 0 0 0 1px rgba(0,0,0,.15)'}`,
    onclick: () => { filter = f; drawChips(); draw(); } }, `${l} (${num(count(f))})`)));
  const draw = () => {
    const s = q.value.trim().toLowerCase().replace(/[\s-]/g, '');
    const list = orders.filter(o => match(o, filter) && (!s || [o.ref, inv.get(o.invitation_id)?.slug, o.mobile_last4, tpl.get(o.template_id), o.template_id]
      .some(x => String(x || '').toLowerCase().replace(/[\s-]/g, '').includes(s))));
    body.replaceChildren(...list.slice(0, 500).map(o => { const i = inv.get(o.invitation_id), col = TONE[o.mode === 'test' ? 'test' : o.status] || '#555';
      return $('li', { style: 'padding:14px 16px;border-radius:14px;background:#fff;box-shadow:0 0 0 1px rgba(0,0,0,.08);display:grid;gap:6px' },
        $('div', { style: 'display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap' },
          o.ref ? $('b', { text: o.ref, style: 'font-family:ui-monospace,Menlo,monospace;font-size:1rem;letter-spacing:.02em;user-select:all;white-space:nowrap' }) : $('b', { text: '—' }),
          o.ref ? $('button', { type: 'button', class: 'cc-btn', style: 'min-height:36px;padding:0 14px;border-radius:999px;background:#F6F1E8', 'aria-label': `Copy Order ID ${o.ref}`, onclick: () => copy(o.ref) }, 'Copy') : null),
        $('div', { style: 'display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;font-size:.92rem' },
          $('span', { text: (STATUS[o.status] || o.status) + (o.mode === 'test' ? ' · test' : ''), style: `padding:2px 10px;border-radius:999px;font-weight:600;color:${col};background:color-mix(in srgb,${col} 12%,#fff)` }),
          $('span', { text: rupee(o.amount_paise / 100), style: 'font-weight:600' }),
          o.partner === 'mithilajodi' ? $('span', { text: `Mithila Jodi member${o.list_amount_paise ? ` · full price ${rupee(o.list_amount_paise / 100)}` : ''}`, style: 'padding:2px 10px;border-radius:999px;font-weight:600;color:#7A1F2B;background:#F8EDE0' }) : null,
          $('span', { text: tpl.get(o.template_id) || o.template_id || '—' }),
          $('span', { text: o.mobile_last4 ? `Mobile ••••${o.mobile_last4}` : 'No mobile' , class: 'cc-hint' })),
        $('div', { class: 'cc-hint', text: `Created ${when(o.created_at)}${o.paid_at ? ` · Paid ${when(o.paid_at)}` : ''}` }),
        o.failure_reason ? $('div', { class: 'cc-hint', text: `Reason: ${o.failure_reason}` }) : null,
        i ? $('a', { class: 'cc-hint', href: `/i/${i.slug}`, target: '_blank', rel: 'noopener', text: `Invitation: /i/${i.slug}` }) : null); }));
    foot.textContent = list.length ? (list.length > 500 ? `Showing the newest 500 of ${num(list.length)} orders — search to narrow down.` : `${num(list.length)} order${list.length === 1 ? '' : 's'}`) : 'No orders match.';
  };
  q.addEventListener('input', draw);
  view.replaceChildren(
    $('p', { class: 'cc-lede', text: 'Every order with its Order ID, newest first — including orders that were started but not paid, failed payments and test payments. Only the last 4 digits of mobile numbers are shown.' }),
    $('section', { class: 'cc-sec' }, q, chips,
      orders.length ? body : $('p', { class: 'cc-hint', text: 'No orders yet.' }),
      foot));
  drawChips(); draw();
}
