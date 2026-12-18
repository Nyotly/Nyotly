// NYOTLY — guest-facing parts of the platform: personal links (/i/<slug>/<token>), RSVP v2 (yes / no / maybe,
// party size within the guest's allowance, per-function answers, meals, host questions, change history),
// invitation analytics beacons, wishes, guest photos and the memories feed.
// Guests never need an account. A personal link only reveals that guest's own name, greeting and reply.
import { type H, type PEnv, type Inv, openKey, publicSettings, MEALS, fnNamesOf, respOf } from './platform';

type Json = Record<string, unknown>;
const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
const clean = (v: unknown, n = 200) => typeof v === 'string' ? v.replace(/[\u0000-\u0009\u000B-\u001F\u007F]/g, ' ').replace(/[<>]/g, '').trim().slice(0, n) : '';

/** Link-preview fetchers and crawlers: their requests are logged as previews, never as visits. */
export const BOT_RE = /bot|crawl|spider|slurp|facebookexternalhit|facebot|whatsapp|telegram|slack|discord|skype|linkedin|twitter|embedly|preview|pinterest|vkshare|redditbot|applebot|google-?(inspection|read-aloud|structured)|headless|lighthouse|python|curl|wget|okhttp|go-http|java\/|axios|node-fetch|scrapy|httpclient|monitor|uptime/i;
export const isBot = (req: Request) => { const ua = req.headers.get('User-Agent') || ''; return !ua || BOT_RE.test(ua); };

export interface GuestRow { id: string; invitation_id: string; name: string; greeting: string | null; allowed: number; functions: string[] | null; checkin_code: string; link_status: string; family: string | null }
/** Resolve a personal link token for this invitation. Revoked links resolve to null. */
export async function guestFromToken(env: PEnv, h: H, inv: Inv, token: string): Promise<GuestRow | null> {
  const key = await openKey(env, 'guest', token, 10);
  if (!key) return null;
  const g = (await h.rows<GuestRow>(env, `guests?link_key=eq.${key}&invitation_id=eq.${inv.id}&link_status=eq.active&select=id,invitation_id,name,greeting,allowed,functions,checkin_code,link_status,family&limit=1`))[0];
  return g || null;
}
/** What the guest's own page may show about them. */
export async function guestPayload(env: PEnv, h: H, g: GuestRow, settings: any, content: any) {
  const r = (await h.rows<any>(env, `rsvps?guest_id=eq.${g.id}&select=attending,response,guest_count,meals,function_responses,answers,details,message,updated_at&limit=1`))[0];
  const ps = publicSettings(settings);
  const fns = fnNamesOf(content);
  const response = r ? respOf(r) : null;
  return { name: g.name, greeting: g.greeting, family: g.family, allowed: g.allowed, functions: g.functions ? g.functions.filter(f => fns.includes(f)) : fns,
    reply: r ? { response, count: r.guest_count, meals: r.meals, functions: r.function_responses, answers: r.answers, details: r.details, message: r.message, at: r.updated_at } : null,
    pass: response === 'yes' && ps.rsvp.showPass ? g.checkin_code : null };
}

/** Log the page request in the background (personal and general links). */
export function logRequest(env: PEnv, h: H, ctx: ExecutionContext | undefined, req: Request, inv: Inv, guestId: string | null) {
  if (inv.is_demo || req.method !== 'GET') return;
  ctx?.waitUntil(h.sb(env, '/rest/v1/invitation_events', { method: 'POST', body: JSON.stringify({ invitation_id: inv.id, guest_id: guestId, kind: 'request', is_bot: isBot(req) }) }, 'return=minimal').catch(() => {}));
}

// ───────── RSVP v2 ─────────
export async function submitRsvp(env: PEnv, h: H, req: Request, inv: Inv & { settings?: any }, content: Json, ctx?: ExecutionContext): Promise<Response> {
  if ((Number(req.headers.get('Content-Length')) || 0) > 8192) return h.err(413, 'Response is too long.');
  if (!(await h.rateLimit(env, 'rsvp-ip', `${h.clientIp(req)}|${inv.id}`, 12, 600))) return h.err(429, 'Too many responses from this device. Please try again later.');
  if (!(await h.rateLimit(env, 'rsvp-inv', inv.id, 600, 3600))) return h.err(429, 'This invitation is receiving a lot of responses. Please try again shortly.');
  const rs = (content.rsvp || {}) as Json;
  const ps = publicSettings(inv.settings);
  if (rs.show === false) return h.err(403, 'RSVP is not enabled for this invitation.');
  if (ps.memories.archived) return h.err(403, 'RSVP has closed for this invitation.');
  if (typeof rs.deadline === 'string' && rs.deadline && Date.now() > Date.parse(`${rs.deadline}T23:59:59+05:30`)) return h.err(403, 'RSVP has closed for this invitation.');
  let b: any; try { b = await req.json(); } catch { return h.err(400, 'Invalid response.'); }

  // personal link?
  let guest: GuestRow | null = null;
  if (b?.g) { guest = await guestFromToken(env, h, inv, String(b.g)); if (!guest) return h.err(403, 'This personal invitation link is no longer active. Please ask the host for a new one.'); }

  const name = guest ? guest.name : clean(b?.name, 80);
  const message = typeof b?.message === 'string' ? b.message.replace(/[\u0000-\u0009\u000B-\u001F\u007F]/g, '').trim() : '';
  if (!name) return h.err(422, 'Please enter your name (up to 80 characters).');
  if (message.length > 500) return h.err(422, 'Your message is too long (500 characters max).');
  const response = b?.response === 'yes' || b?.response === 'no' || (b?.response === 'maybe' && ps.rsvp.allowMaybe) ? b.response : typeof b?.attending === 'boolean' ? (b.attending ? 'yes' : 'no') : null;
  if (!response) return h.err(422, 'Please choose whether you can attend.');
  if (!guest && (typeof b?.clientKey !== 'string' || !UUID_RE.test(b.clientKey))) return h.err(400, 'Invalid response.');

  const max = guest ? guest.allowed : rs.allowGuestCount ? Math.min(20, Number(rs.maxGuests) || 5) : 1;
  const count = response === 'no' ? 0 : Number(b.guests ?? 1);
  if (response !== 'no' && (!Number.isInteger(count) || count < 1 || count > max)) return h.err(422, max === 1 ? 'This invitation is for one person.' : `Number of guests must be between 1 and ${max}.`, { code: 'over_allowance', max });

  // per-function answers (only functions this guest is invited to)
  const allFns = fnNamesOf(content), mine = guest?.functions ? guest.functions.filter(f => allFns.includes(f)) : allFns;
  let fnResp: Json | null = null;
  if (ps.rsvp.perFunction && response !== 'no' && b.functions && typeof b.functions === 'object' && !Array.isArray(b.functions)) {
    fnResp = {};
    for (const f of mine) {
      const a = b.functions[f]; if (!a) continue;
      const r = a.r === 'yes' || a.r === 'no' || (a.r === 'maybe' && ps.rsvp.allowMaybe) ? a.r : null; if (!r) continue;
      const n = r === 'no' ? 0 : Math.min(count, Math.max(1, Number(a.n) || count));
      fnResp[f] = { r, n };
    }
    if (!Object.keys(fnResp).length) fnResp = null;
  }
  // meals: counts per option, together at most the party size
  let meals: Record<string, number> | null = null;
  if (ps.rsvp.askMeal && response === 'yes' && b.meals && typeof b.meals === 'object') {
    meals = {}; let total = 0;
    for (const k of ps.rsvp.mealOptions) { const n = Number(b.meals[k]); if (Number.isInteger(n) && n > 0) { meals[k] = n; total += n; } }
    if (total > count) return h.err(422, `Meal choices add up to ${total}, but you are ${count}.`);
    if (!total) meals = null;
  }
  // host questions
  let answers: Json | null = null;
  if (ps.rsvp.questions.length && b.answers && typeof b.answers === 'object') {
    answers = {};
    for (const q of ps.rsvp.questions as any[]) {
      const v = b.answers[q.id];
      if (q.type === 'yesno' && (v === 'yes' || v === 'no')) answers[q.id] = v;
      else if (q.type === 'choice' && q.options.includes(v)) answers[q.id] = v;
      else if (q.type === 'text' && clean(v, 300)) answers[q.id] = clean(v, 300);
      else if (q.required && response !== 'no') return h.err(422, `Please answer: ${q.label}`);
    }
    if (!Object.keys(answers).length) answers = null;
  } else if (response !== 'no' && (ps.rsvp.questions as any[]).some(q => q.required)) return h.err(422, 'Please answer the host’s questions.');
  // older optional questions in the design's RSVP section
  const details: Json = {};
  const dIn = response !== 'no' && b.details && typeof b.details === 'object' && !Array.isArray(b.details) ? b.details : null;
  if (dIn) {
    if (rs.askEvents && Array.isArray(dIn.functions)) details.functions = dIn.functions.filter((x: unknown) => typeof x === 'string' && mine.includes(x as string)).slice(0, 12);
    if (rs.askDiet && clean(dIn.diet)) details.diet = clean(dIn.diet);
    if (rs.askAccessibility && clean(dIn.accessibility)) details.accessibility = clean(dIn.accessibility);
    if (rs.askStay && dIn.stay === true) details.stay = true;
    if (rs.askTransport && dIn.transport === true) details.transport = true;
  }
  const row = { invitation_id: inv.id, guest_name: name, attending: response === 'yes', response, guest_count: count, message: message || null,
    details: Object.keys(details).length ? details : null, meals, answers, function_responses: fnResp };

  let r: Response;
  if (guest) {
    // one reply per personal link; changing it keeps the old one in rsvp_history (database trigger)
    const prev = (await h.rows<any>(env, `rsvps?guest_id=eq.${guest.id}&select=id&limit=1`))[0];
    r = prev ? await h.sb(env, `/rest/v1/rsvps?id=eq.${prev.id}`, { method: 'PATCH', body: JSON.stringify(row) }, 'return=minimal')
             : await h.sb(env, '/rest/v1/rsvps', { method: 'POST', body: JSON.stringify({ ...row, guest_id: guest.id, client_key: crypto.randomUUID() }) }, 'return=minimal');
    if (!prev && r.status === 409) r = await h.sb(env, `/rest/v1/rsvps?guest_id=eq.${guest.id}`, { method: 'PATCH', body: JSON.stringify(row) }, 'return=minimal');   // double tap
  } else {
    // general link: the same browser (clientKey) can change its reply; a new browser is a new reply
    const prev = (await h.rows<any>(env, `rsvps?invitation_id=eq.${inv.id}&client_key=eq.${b.clientKey}&guest_id=is.null&select=id&limit=1`))[0];
    r = prev ? await h.sb(env, `/rest/v1/rsvps?id=eq.${prev.id}`, { method: 'PATCH', body: JSON.stringify(row) }, 'return=minimal')
             : await h.sb(env, '/rest/v1/rsvps?on_conflict=invitation_id,client_key', { method: 'POST', body: JSON.stringify({ ...row, client_key: b.clientKey }) }, 'resolution=ignore-duplicates,return=minimal');
  }
  if (!r.ok) return h.err(500, 'We could not save your response. Please try again.');
  if (!inv.is_demo) ctx?.waitUntil(h.sb(env, '/rest/v1/invitation_events', { method: 'POST', body: JSON.stringify({ invitation_id: inv.id, guest_id: guest?.id || null, kind: 'rsvp_submit', detail: response }) }, 'return=minimal').catch(() => {}));
  return h.json({ ok: true, response, count, pass: guest && response === 'yes' && ps.rsvp.showPass ? guest.checkin_code : null });
}

// ───────── analytics beacon: POST /api/i/<slug>/ev ─────────
const KINDS = new Set(['visit', 'section', 'rsvp_open', 'map', 'calendar', 'gallery', 'countdown', 'audio', 'video', 'share']);
export async function beacon(env: PEnv, h: H, req: Request, inv: Inv): Promise<Response> {
  if (inv.is_demo) return new Response(null, { status: 204 });
  if ((Number(req.headers.get('Content-Length')) || 0) > 1024) return h.err(413, 'Too large');
  if (!(await h.rateLimit(env, 'iev', `${h.clientIp(req)}|${inv.id}`, 120, 600))) return new Response(null, { status: 204 });
  let b: any; try { b = JSON.parse(await req.text()); } catch { return h.err(400, 'Bad'); }
  const kind = String(b?.k || ''); if (!KINDS.has(kind)) return h.err(400, 'Bad');
  const raw = String(b?.v || ''); if (!/^[0-9a-f]{32}$/.test(raw)) return h.err(400, 'Bad');
  const visitor = (await h.sha256Hex(`${env.RATE_SALT}|iv|${inv.id}|${raw}`)).slice(0, 16);   // the browser's random id never reaches the database
  const guest = b?.g ? await guestFromToken(env, h, inv, String(b.g)) : null;
  const bot = isBot(req);
  if (kind === 'visit') {
    // one visit per browser per 30 minutes; repeat visits after that are counted as repeats
    const since = new Date(Date.now() - 30 * 60e3).toISOString();
    const recent = await h.rows<any>(env, `invitation_events?invitation_id=eq.${inv.id}&visitor=eq.${visitor}&kind=eq.visit&created_at=gte.${since}&select=id&limit=1`);
    if (recent.length) return new Response(null, { status: 204 });
    if (guest && !bot) await h.rpc(env, 'note_guest_visit', { p_guest: guest.id });
  }
  const detail = clean(b?.d, 60) || null;
  await h.sb(env, '/rest/v1/invitation_events', { method: 'POST', body: JSON.stringify({ invitation_id: inv.id, guest_id: guest?.id || null, visitor, kind, detail, is_bot: bot }) }, 'return=minimal');
  return new Response(null, { status: 204 });
}

// ───────── wishes and guest photos (hidden until the host approves) ─────────
export async function postWish(env: PEnv, h: H, req: Request, inv: Inv & { settings?: any }): Promise<Response> {
  const ps = publicSettings(inv.settings);
  if (!ps.memories.wishesOpen) return h.err(403, 'Wishes are not open for this invitation.');
  if ((Number(req.headers.get('Content-Length')) || 0) > 4096) return h.err(413, 'Too long.');
  if (!(await h.rateLimit(env, 'wish-ip', `${h.clientIp(req)}|${inv.id}`, 6, 3600))) return h.err(429, 'Too many wishes from this device. Please try later.');
  let b: any; try { b = await req.json(); } catch { return h.err(400, 'Invalid.'); }
  const guest = b?.g ? await guestFromToken(env, h, inv, String(b.g)) : null;
  const name = guest?.name || clean(b?.name, 80), message = clean(b?.message, 500);
  if (!name) return h.err(422, 'Please enter your name.');
  if (!message) return h.err(422, 'Please write your wish.');
  if (typeof b?.clientKey !== 'string' || !UUID_RE.test(b.clientKey)) return h.err(400, 'Invalid.');
  const r = await h.sb(env, '/rest/v1/wishes?on_conflict=invitation_id,client_key', { method: 'POST', body: JSON.stringify({ invitation_id: inv.id, guest_id: guest?.id || null, name, message, client_key: b.clientKey }) }, 'resolution=ignore-duplicates,return=minimal');
  return r.ok ? h.json({ ok: true, pending: true }) : h.err(500, 'Could not send your wish. Please try again.');
}

function sniff(b: Uint8Array): string | null {
  if (b.length > 3 && b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return 'image/jpeg';
  if (b.length > 8 && b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47) return 'image/png';
  if (b.length > 12 && b[0] === 0x52 && b[1] === 0x49 && b[2] === 0x46 && b[3] === 0x46 && b[8] === 0x57 && b[9] === 0x45 && b[10] === 0x42 && b[11] === 0x50) return 'image/webp';
  return null;
}
/** Only guests with a personal link can upload, only while the host has photo sharing open. */
export async function postPhoto(env: PEnv, h: H, req: Request, inv: Inv & { settings?: any }): Promise<Response> {
  const ps = publicSettings(inv.settings);
  if (!ps.memories.photosOpen) return h.err(403, 'Photo sharing is not open for this invitation.');
  if ((Number(req.headers.get('Content-Length')) || 0) > 8 * 1024 * 1024 + 2 * 1024 * 1024 + 20_000) return h.err(413, 'Photo is too large (8 MB max).');
  let form: FormData; try { form = await req.formData(); } catch { return h.err(400, 'Invalid upload.'); }
  const guest = await guestFromToken(env, h, inv, String(form.get('g') || ''));
  if (!guest) return h.err(403, 'Please use your personal invitation link to share photos.');
  if (!(await h.rateLimit(env, 'mem-up', guest.id, 20, 86400))) return h.err(429, 'You have shared many photos today. Thank you! Please try again tomorrow.');
  const count = await h.rows<any>(env, `memory_photos?invitation_id=eq.${inv.id}&select=id`);
  if (count.length >= 500) return h.err(422, 'This memories album is full.');
  const file = form.get('file'), thumbF = form.get('thumb');
  if (!(file instanceof File) || file.size > 8 * 1024 * 1024) return h.err(413, 'Photo is too large (8 MB max).');
  const bytes = new Uint8Array(await file.arrayBuffer()), mime = sniff(bytes);
  if (!mime) return h.err(415, 'Please share a JPG, PNG or WebP photo.');
  let thumb: Uint8Array | null = null;
  if (thumbF instanceof File && thumbF.size <= 2 * 1024 * 1024) { thumb = new Uint8Array(await thumbF.arrayBuffer()); if (sniff(thumb) !== 'image/webp') thumb = null; }
  const id = crypto.randomUUID(), ext = ({ 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp' } as Record<string, string>)[mime];
  const path = `memories/${inv.id}/${id}.${ext}`, thumbPath = thumb ? `memories/${inv.id}/${id}-800.webp` : null;
  const up = await h.sb(env, `/storage/v1/object/invitation-media/${path}`, { method: 'POST', body: bytes, headers: { 'Content-Type': mime, 'x-upsert': 'false' } });
  if (!up.ok) return h.err(500, 'Upload failed. Please try again.');
  if (thumb && thumbPath) await h.sb(env, `/storage/v1/object/invitation-media/${thumbPath}`, { method: 'POST', body: thumb, headers: { 'Content-Type': 'image/webp', 'x-upsert': 'false' } });
  const ins = await h.sb(env, '/rest/v1/memory_photos', { method: 'POST', body: JSON.stringify({ id, invitation_id: inv.id, guest_id: guest.id, uploader: guest.name, path, thumb_path: thumbPath, mime, bytes: bytes.length }) }, 'return=minimal');
  return ins.ok ? h.json({ ok: true, pending: true }, 201) : h.err(500, 'Upload failed. Please try again.');
}

/** Approved memories, shown on the invitation once the host opens the memories page. */
export async function memories(env: PEnv, h: H, inv: Inv & { settings?: any }): Promise<Response> {
  const ps = publicSettings(inv.settings).memories;
  if (!ps.show) return h.json({ show: false });
  const [w, p] = await Promise.all([
    h.rows<any>(env, `wishes?invitation_id=eq.${inv.id}&status=eq.approved&select=name,message,created_at&order=created_at.asc&limit=500`),
    h.rows<any>(env, `memory_photos?invitation_id=eq.${inv.id}&status=eq.approved&select=id,uploader&order=created_at.asc&limit=500`),
  ]);
  return h.json({ show: true, thankYou: ps.thankYou, announcement: ps.announcement, videoUrl: ps.videoUrl, wishes: w, photos: p.map(x => ({ id: x.id, by: x.uploader })) }, 200, { 'Cache-Control': 'public, max-age=60' });
}
/** GET /mem/<id>[?s=t] — an approved memory photo of a live invitation. */
export async function memoryPhoto(env: PEnv, h: H, req: Request, id: string, isLive: (i: any) => boolean): Promise<Response> {
  if (!UUID_RE.test(id)) return h.err(404, 'Not found');
  const p = (await h.rows<any>(env, `memory_photos?id=eq.${id}&status=eq.approved&select=path,thumb_path,mime,invitation_id&limit=1`))[0];
  if (!p) return h.err(404, 'Not found');
  const inv = (await h.rows<any>(env, `invitations?id=eq.${p.invitation_id}&status=eq.active&select=payment_status,settings&limit=1`))[0];
  if (!inv || !isLive(inv) || !publicSettings(inv.settings).memories.show) return h.err(404, 'Not found');
  const thumb = new URL(req.url).searchParams.get('s') === 't' && p.thumb_path;
  const r = await h.sb(env, `/storage/v1/object/authenticated/invitation-media/${thumb ? p.thumb_path : p.path}`);
  if (!r.ok) return h.err(404, 'Not found');
  return new Response(r.body, { headers: { 'Content-Type': thumb ? 'image/webp' : p.mime, 'Cache-Control': 'public, max-age=3600', 'X-Content-Type-Options': 'nosniff', 'Content-Security-Policy': "default-src 'none'", 'Cross-Origin-Resource-Policy': 'same-origin' } });
}
export { MEALS };
