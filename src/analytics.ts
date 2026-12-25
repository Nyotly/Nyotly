// NYOTLY — first-party, privacy-conscious analytics collector (POST /api/e) and nightly clean-up.
// • No cookies, no raw IP stored. The browser's random visitor id is hashed again here with a server secret.
// • Location = Cloudflare's network estimate (country / state / city) — approximate by nature.
// • Only the event names below are accepted; payment events can never come from a browser.
// • Bots are dropped; admin browsers and non-production hosts are marked internal (left out of reports).

interface Env { SUPABASE_URL: string; SUPABASE_SECRET_KEY: string; RATE_SALT: string }

const BROWSER_EVENTS = new Set(['page_view', 'page_leave', 'search', 'design_preview', 'favourite', 'create_click', 'design_select',
  'personalise_start', 'builder_preview', 'checkout_start', 'web_vitals', 'article_scroll', 'article_cta', 'partner_click']);
const BOT_RE = /bot|crawl|spider|slurp|preview|facebookexternalhit|whatsapp\/|headless|lighthouse|pagespeed|gtmetrix|python|curl|wget|httpclient|axios|node-fetch|go-http|java\/|monitor|uptime/i;
const ID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
const SES_RE = /^[0-9a-f]{16,32}$/;
const SLUGISH = /^[a-z0-9-]{1,80}$/;
// listed explicitly so a missing key in any row means NULL rather than a rejected batch
const COLS = 'at,event_id,event,visitor,session,path,design,occasion,ref_host,channel,utm_source,utm_medium,utm_campaign,utm_content,utm_term,country,region,region_code,city,device,browser,os,screen,is_new,landing,engaged_ms,data,internal';

const str = (v: unknown, max: number) => typeof v === 'string' && v.trim() ? v.trim().slice(0, max) : null;
async function sha(s: string) { const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)); return [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join(''); }

function device(ua: string): { device: string; browser: string; os: string } {
  const tablet = /ipad|tablet|(android(?!.*mobile))|kindle|silk/i.test(ua);
  const mobile = !tablet && /mobi|iphone|ipod|android.*mobile|opera mini/i.test(ua);
  const browser = /edg\//i.test(ua) ? 'Edge' : /samsungbrowser/i.test(ua) ? 'Samsung Internet' : /opr\/|opera/i.test(ua) ? 'Opera' : /firefox|fxios/i.test(ua) ? 'Firefox'
    : /crios|chrome/i.test(ua) ? 'Chrome' : /safari/i.test(ua) ? 'Safari' : 'Other';
  const os = /iphone|ipad|ipod/i.test(ua) ? 'iOS' : /android/i.test(ua) ? 'Android' : /windows/i.test(ua) ? 'Windows' : /cros/i.test(ua) ? 'ChromeOS' : /mac os x/i.test(ua) ? 'macOS' : /linux/i.test(ua) ? 'Linux' : 'Other';
  return { device: tablet ? 'tablet' : mobile ? 'mobile' : 'desktop', browser, os };
}

/** Where did this visit come from? (stored on the landing page view; Phase 3 reports it) */
function channel(ref: string | null, utm: Record<string, string | null>, paidClick: boolean): string {
  const src = (utm.utm_source || '').toLowerCase(), med = (utm.utm_medium || '').toLowerCase();
  if (paidClick || /cpc|ppc|paid|ads?$|display|sponsored/.test(med)) return 'paid';
  const h = (ref || src).toLowerCase();
  if (/(^|\.)(chatgpt\.com|openai\.com|perplexity\.ai|gemini\.google\.com|copilot\.microsoft\.com|claude\.ai|meta\.ai|deepseek\.com|grok\.com)$/.test(h) || /^(chatgpt|openai|perplexity|gemini|copilot|claude)/.test(src)) return 'ai';
  if (/instagram|^ig$/.test(h)) return 'instagram';
  if (/facebook|^fb$|fb\.com|messenger/.test(h)) return 'facebook';
  if (/whatsapp|wa\.me/.test(h)) return 'whatsapp';
  if (/youtube|youtu\.be/.test(h)) return 'youtube';
  if (/pinterest|twitter|x\.com|t\.co$|linkedin|threads|snapchat|reddit|telegram|quora|sharechat|moj/.test(h)) return 'social';
  if (/google\./.test(h) || h === 'google') return 'google';
  if (/bing\.|duckduckgo|yahoo\.|ecosia|yandex|baidu|search\./.test(h) || /bing|duckduckgo|yahoo/.test(src)) return 'search';
  if (src || med || utm.utm_campaign) return 'campaign';
  if (ref) return 'referral';
  return 'direct';
}

export async function collect(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
  const ok = new Response(null, { status: 204, headers: { 'Cache-Control': 'no-store' } });
  if (req.method !== 'POST') return new Response('Method not allowed', { status: 405 });
  const url = new URL(req.url);
  const origin = req.headers.get('Origin');
  if (origin && origin !== url.origin) return new Response(null, { status: 403 });
  const ua = req.headers.get('User-Agent') || '';
  if (!ua || BOT_RE.test(ua)) return ok;                                                     // quietly ignore bots
  const raw = await req.text();
  if (raw.length > 16000) return new Response(null, { status: 413 });
  let body: any; try { body = JSON.parse(raw); } catch { return new Response(null, { status: 400 }); }
  const list: any[] = Array.isArray(body?.events) ? body.events.slice(0, 25) : [];
  const vid = typeof body?.v === 'string' && ID_RE.test(body.v) ? body.v : null;
  const ses = typeof body?.s === 'string' && SES_RE.test(body.s) ? body.s : null;
  if (!vid || !ses || !list.length) return new Response(null, { status: 400 });

  // light flood control: 240 events per minute per network (fails open — analytics must never break the site)
  const ip = req.headers.get('CF-Connecting-IP') || 'unknown';
  const key = `ev:${(await sha(env.RATE_SALT + '|' + ip)).slice(0, 32)}`;
  const lim = await fetch(`${env.SUPABASE_URL}/rest/v1/rpc/hit_rate_limit`, { method: 'POST', headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ p_key: key, p_limit: 240, p_window_seconds: 60 }) }).then(r => r.ok ? r.json() : true).catch(() => true);
  if (lim === false) return new Response(null, { status: 429 });

  const cf = (req as any).cf || {};
  const visitor = (await sha(env.RATE_SALT + '|v|' + vid)).slice(0, 32);
  const dev = device(ua);
  const internal = url.hostname !== 'nyotly.com' || body?.i === true;
  const refHost = (() => { try { const h = new URL(String(body?.r || '')).hostname.replace(/^www\./, ''); return h && h !== 'nyotly.com' ? h.slice(0, 120) : null; } catch { return null; } })();
  const rows = [];
  for (const e of list) {
    if (!e || !BROWSER_EVENTS.has(e.e) || typeof e.id !== 'string' || !ID_RE.test(e.id)) continue;
    const path = typeof e.p === 'string' && e.p.startsWith('/') ? e.p.split(/[?#]/)[0].slice(0, 200) : null;
    const utm = { utm_source: str(e.us, 100), utm_medium: str(e.um, 100), utm_campaign: str(e.uc, 100), utm_content: str(e.ut, 100), utm_term: str(e.uk, 100) };
    const landing = e.e === 'page_view' && e.l === true;
    const data: Record<string, unknown> = {};
    if (e.e === 'search') { const q = str(e.q, 60); if (q) data.q = q; if (Number.isInteger(e.n)) data.n = Math.max(0, Math.min(999, e.n)); }
    if (e.e === 'favourite') data.on = e.on === true;
    if (e.e === 'create_click') { const w = str(e.w, 60); if (w) data.w = w; }
    if (e.e === 'checkout_start' && Number.isFinite(e.price)) data.price = Math.max(0, Math.min(100000, Math.round(e.price)));
    if (e.e === 'article_scroll' || e.e === 'article_cta') { if (typeof e.a === 'string' && SLUGISH.test(e.a)) data.a = e.a; }
    if (e.e === 'article_scroll' && [25, 50, 75, 100].includes(e.dp)) data.dp = e.dp;
    if (e.e === 'article_cta' && typeof e.to === 'string' && /^\/[a-z0-9/-]{0,59}$/.test(e.to)) data.to = e.to;
    if (e.e === 'partner_click') { if (e.pt === 'jhayra' || e.pt === 'mithilajodi') data.pt = e.pt; if (typeof e.pl === 'string' && SLUGISH.test(e.pl)) data.pl = e.pl; }
    if (e.e === 'web_vitals') for (const k of ['lcp', 'cls', 'inp']) if (Number.isFinite(e[k]) && e[k] >= 0 && e[k] < 60000) data[k] = Math.round(e[k] * (k === 'cls' ? 1000 : 1)) / (k === 'cls' ? 1000 : 1);
    rows.push({
      at: new Date(Math.min(Date.now(), Number.isFinite(e.t) && e.t > Date.now() - 86400000 ? e.t : Date.now())).toISOString(),
      event_id: e.id, event: e.e, visitor, session: ses, path,
      design: typeof e.d === 'string' && SLUGISH.test(e.d) ? e.d : null,
      occasion: typeof e.o === 'string' && SLUGISH.test(e.o) ? e.o : null,
      ref_host: landing ? refHost : null, channel: landing ? channel(refHost, utm, e.pc === true) : null,
      utm_source: landing ? utm.utm_source : null, utm_medium: landing ? utm.utm_medium : null, utm_campaign: landing ? utm.utm_campaign : null,
      utm_content: landing ? utm.utm_content : null, utm_term: landing ? utm.utm_term : null,          // every row carries the same keys (bulk insert needs that)
      country: typeof cf.country === 'string' ? cf.country.slice(0, 2) : null,
      region: typeof cf.region === 'string' ? cf.region.slice(0, 60) : null,
      region_code: typeof cf.regionCode === 'string' ? cf.regionCode.slice(0, 10) : null,
      city: typeof cf.city === 'string' ? cf.city.slice(0, 80) : null,
      ...dev,
      screen: typeof e.sw === 'number' ? (e.sw < 400 ? 'Small phone' : e.sw < 768 ? 'Phone' : e.sw < 1100 ? 'Tablet' : e.sw < 1600 ? 'Laptop' : 'Large screen') : null,
      is_new: e.e === 'page_view' ? e.nv === true : null, landing: e.e === 'page_view' ? landing : null,
      engaged_ms: e.e === 'page_leave' && Number.isFinite(e.ms) ? Math.max(0, Math.min(3600000, Math.round(e.ms))) : null,
      data, internal,
    });
  }
  if (!rows.length) return ok;
  ctx.waitUntil(insert(env, rows));
  return ok;
}

async function insert(env: Env, rows: unknown[]) {
  await fetch(`${env.SUPABASE_URL}/rest/v1/analytics_events?on_conflict=event_id&columns=${COLS}`, { method: 'POST',
    headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}`, 'Content-Type': 'application/json', Prefer: 'resolution=ignore-duplicates,return=minimal' },
    body: JSON.stringify(rows) }).catch(() => {});
}

/** Server-side events (never from a browser): RSVP received now; verified payments in Phase 4. */
export async function serverEvent(env: Env, event: 'rsvp_submit' | 'payment_success' | 'payment_failed', fields: { design?: string | null; data?: Record<string, unknown> }) {
  const id = crypto.randomUUID();
  const anon = (await sha(env.RATE_SALT + '|srv|' + id)).slice(0, 32);
  await insert(env, [{ at: new Date().toISOString(), event_id: id, event, visitor: anon, session: anon.slice(0, 16), design: fields.design || null, data: fields.data || {}, internal: false }]);
}

/** Nightly: keep daily totals, delete raw events older than 90 days. */
export async function prune(env: Env) {
  await fetch(`${env.SUPABASE_URL}/rest/v1/rpc/analytics_prune`, { method: 'POST', headers: { apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}`, 'Content-Type': 'application/json' }, body: '{}' }).catch(() => {});
}
