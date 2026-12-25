// Command Centre · "Mission summary": one call, every headline number, all from real records.
// Visitors come from NYOTLY's own cookie-free counter (raw events are kept 90 days, then only daily totals).
// Admin only (checked by the caller). Live payments only; test payments are never counted as revenue.
type Rows = <T = any>(path: string, max?: number) => Promise<T[]>;

const AI_HOST = /(^|\.)(chatgpt\.com|chat\.openai\.com|openai\.com|perplexity\.ai|gemini\.google\.com|bard\.google\.com|copilot\.microsoft\.com|claude\.ai|meta\.ai|deepseek\.com|grok\.com)$/;
const SOURCE: Record<string, string> = { google: 'Google', search: 'Other search engines', instagram: 'Instagram', facebook: 'Facebook', whatsapp: 'WhatsApp', youtube: 'YouTube',
  social: 'Other social apps', paid: 'Paid ads', campaign: 'Campaign links', referral: 'Other websites', direct: 'Direct (typed or saved link)', ai: 'ChatGPT & AI assistants' };
export const sourceOf = (channel: string | null, refHost: string | null) => refHost && AI_HOST.test(refHost) ? 'ChatGPT & AI assistants' : SOURCE[channel || 'direct'] || 'Other';
const DEVICE: Record<string, string> = { mobile: 'Mobile', tablet: 'Tablet', desktop: 'Computer' };

const top = (m: Map<string, Set<string>>, n = 50) => [...m].map(([k, s]) => ({ name: k, visitors: s.size })).sort((a, b) => b.visitors - a.visitors).slice(0, n);
const add = (m: Map<string, Set<string>>, k: string, v: string) => { let s = m.get(k); if (!s) m.set(k, s = new Set()); s.add(v); };
const p75 = (a: number[]) => { if (!a.length) return null; const s = [...a].sort((x, y) => x - y); return s[Math.min(s.length - 1, Math.floor(s.length * 0.75))]; };

export async function adminSummary(rows: Rows, one: Rows) {
  const since = new Date(Date.now() - 90 * 864e5).toISOString();
  const [ev, daily, invs, orders, videos] = await Promise.all([
    rows<any>(`analytics_events?select=visitor,session,event,country,region,channel,ref_host,device,landing,data,at&internal=eq.false&event=in.(page_view,create_click,web_vitals)&at=gte.${since}&order=at.asc`, 200000),
    one<any>('analytics_daily?select=day,visitors,sessions&order=day.asc&limit=1000').catch(() => []),
    rows<any>('invitations?select=id,slug,template_id,payment_status,status,created_at&is_demo=eq.false&order=created_at.desc', 20000),
    rows<any>('orders?select=amount_paise,status,mode,paid_at&status=eq.paid&mode=eq.live', 50000),
    rows<any>('video_orders?select=amount_paise,status,mode,paid_at,design&status=eq.paid&mode=eq.live', 50000).catch(() => []),
  ]);
  const visitors = new Set<string>(), visits = new Set<string>(), countries = new Map(), states = new Map(), sources = new Map(), devices = new Map();
  let pdf = 0; const lcp: number[] = [], inp: number[] = [], cls: number[] = [], vitalsFrom = Date.now() - 28 * 864e5;
  for (const e of ev) {
    if (e.event === 'page_view') {
      visitors.add(e.visitor); visits.add(e.session);
      add(countries, e.country || 'Unknown', e.visitor);
      if (e.country === 'IN') add(states, e.region || 'Unknown', e.visitor);
      if (e.device) add(devices, DEVICE[e.device] || e.device, e.visitor);
      if (e.landing) add(sources, sourceOf(e.channel, e.ref_host), e.session);
    } else if (e.event === 'create_click' && /^pdf-created$/.test(e.data?.w || '')) pdf++;
    else if (e.event === 'web_vitals' && Date.parse(e.at) >= vitalsFrom) {
      if (Number.isFinite(e.data?.lcp)) lcp.push(e.data.lcp); if (Number.isFinite(e.data?.inp)) inp.push(e.data.inp); if (Number.isFinite(e.data?.cls)) cls.push(e.data.cls);
    }
  }
  const live = invs.filter(i => i.status === 'active' && i.payment_status !== 'unpaid');
  const sum = (a: any[]) => a.reduce((n, o) => n + (o.amount_paise || 0), 0);
  const older = daily.filter((d: any) => d.day < since.slice(0, 10));
  return {
    counting_since: ev[0]?.at || null, window_days: 90,
    visitors: visitors.size, visits: visits.size,
    older_daily: { days: older.length, visits: older.reduce((n: number, d: any) => n + (d.sessions || 0), 0) },
    countries: top(countries), india_states: top(states, 40), sources: top(sources, 20).map(s => ({ name: s.name, visits: s.visitors })), devices: top(devices),
    pdf_created: pdf,
    website: { total: invs.length, live: live.length, drafts: invs.filter(i => i.payment_status === 'unpaid').length,
      live_list: live.slice(0, 500).map(i => ({ slug: i.slug, design: i.template_id, since: i.created_at })) },
    video: { paid: videos.length },
    revenue: { total_paise: sum(orders) + sum(videos), website_paise: sum(orders), video_paise: sum(videos), website_orders: orders.length, video_orders: videos.length },
    performance: { samples: lcp.length + inp.length + cls.length, lcp_ms: p75(lcp), inp_ms: p75(inp), cls: p75(cls) },
  };
}
