// NYOTLY — one invitation's management workspace (/api/my/inv/<slug>/…). The caller has already resolved the
// session and confirmed it may open this invitation; every handler below still checks the role's permission.
import { coverNames, sideLinks } from '../public/engine/library/host.js';
import { messageParts } from '../public/engine/library/message.js';
import { getFile } from './store';
import { type H, type PEnv, type Session, type Role, type Inv, can, audit, signKey, randomKey, respOf, rsvpSummary, functionCounts, fnNamesOf, cleanSettings, guestMessage, withGuestMessage, publicSettings, studioSettings, maskMobile, ROLE_LABEL, MEALS, normMobile } from './platform';

type Json = Record<string, unknown>;
type Acc = { inv: Inv & { settings: any; updated_at: string }; role: Role };
const UUID_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
const CROCK = '0123456789ABCDEFGHJKMNPQRSTVWXYZ';
const t = (v: unknown, n: number) => typeof v === 'string' ? v.replace(/[\u0000-\u0008\u000B-\u001F\u007F<>]/g, '').trim().slice(0, n) : '';
const nowIso = () => new Date().toISOString();
const GUEST_COLS = 'id,name,family,category,phone,email,allowed,functions,greeting,notes,vip,table_label,link_key,checkin_code,link_status,visits,first_open_at,last_visit_at,created_at,updated_at';

export async function guestUrl(env: PEnv, origin: string, slug: string, linkKey: string) { return `${origin}/i/${slug}/${await signKey(env, 'guest', linkKey)}`; }
export async function collabUrl(env: PEnv, origin: string, key: string) { return `${origin}/my-invitations#join=${await signKey(env, 'collab', key)}`; }

/** Validate one guest from the dashboard or a CSV row. Returns the row to store, or an error message. */
function cleanGuest(g: any, fnNames: string[], partial = false): { row?: Json; error?: string } {
  const row: Json = {};
  if (!partial || 'name' in g) { const n = t(g.name, 80); if (!n) return { error: 'Each guest needs a name.' }; row.name = n; }
  if ('family' in g) row.family = t(g.family, 80) || null;
  if ('category' in g) row.category = t(g.category, 40) || null;
  if ('phone' in g) {
    const raw = t(g.phone, 30);
    if (raw) { const p = normMobile(raw) || (/^\+?[0-9]{8,15}$/.test(raw.replace(/[\s-]/g, '')) ? raw.replace(/[\s-]/g, '') : null); if (!p) return { error: `“${raw}” is not a phone number.` }; row.phone = p; } else row.phone = null;
  }
  if ('email' in g) { const e = t(g.email, 120); if (e && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(e)) return { error: `“${e}” is not an email address.` }; row.email = e || null; }
  if ('allowed' in g) { const n = Number(g.allowed); if (!Number.isInteger(n) || n < 1 || n > 20) return { error: 'People per invitation must be between 1 and 20.' }; row.allowed = n; }
  if ('functions' in g) {
    if (g.functions == null || (Array.isArray(g.functions) && !g.functions.length)) row.functions = null;
    else if (Array.isArray(g.functions)) { const f = g.functions.map((x: unknown) => t(x, 80)).filter((x: string) => fnNames.includes(x)); row.functions = f.length && f.length < fnNames.length ? [...new Set(f)] : null; }
  }
  if ('greeting' in g) row.greeting = t(g.greeting, 160) || null;
  if ('notes' in g) row.notes = t(g.notes, 500) || null;
  if ('vip' in g) row.vip = !!g.vip;
  if ('table' in g) row.table_label = t(g.table, 40) || null;
  return { row };
}
const nameKey = (name: string, phone: unknown) => `${name.toLowerCase().replace(/\s+/g, ' ').trim()}|${phone || ''}`.slice(0, 120);

async function shapeGuest(env: PEnv, origin: string, slug: string, g: any, rs: any | undefined, role: Role, checks: any[] = []) {
  const contacts = can(role, 'contacts');
  return {
    id: g.id, name: g.name, family: g.family, category: g.category, allowed: g.allowed, functions: g.functions, greeting: g.greeting, message: g.message || null, vip: g.vip, table: g.table_label,
    phone: contacts ? g.phone : (g.phone ? 'hidden' : null), email: contacts ? g.email : null, notes: contacts ? g.notes : null,
    linkStatus: g.link_status, url: g.link_status === 'active' && can(role, 'guests_read') && role !== 'viewer' ? await guestUrl(env, origin, slug, g.link_key) : null,
    pass: role !== 'viewer' ? g.checkin_code : null,
    visits: g.visits, firstOpen: g.first_open_at, lastVisit: g.last_visit_at, created: g.created_at,
    rsvp: rs ? { id: rs.id, response: respOf(rs), count: rs.guest_count, meals: rs.meals, functions: rs.function_responses, answers: rs.answers, details: contacts ? rs.details : (rs.details ? { functions: rs.details.functions } : null), message: rs.message, at: rs.updated_at || rs.created_at, revision: rs.revision } : null,
    checkins: checks.filter(c => c.guest_id === g.id).map(c => ({ id: c.id, fn: c.function_name, arrived: c.arrived, at: c.created_at })),
  };
}

export async function workspace(env: PEnv, h: H, req: Request, s: Session, acc: Acc, parts: string[], ctx?: ExecutionContext): Promise<Response> {
  const { inv, role } = acc;
  const origin = new URL(req.url).origin, m = req.method, [what, id, sub] = parts;
  const need = (p: string) => can(role, p) ? null : h.err(403, `Your role (${ROLE_LABEL[role]}) cannot do this.`);
  const body = async (max = 64_000): Promise<any> => { if ((Number(req.headers.get('Content-Length')) || 0) > max) return null; return req.json().catch(() => null); };
  const content: any = await h.loadContent(env, inv) || {};
  const cfg = h.getTemplate(inv.template_id);
  const noPhotos = content.studio?.doc && !content.studio.doc.gp ? { photosInStudio: true } : {};   // guest photos are added in the Studio
  const fnNames = fnNamesOf(content);
  const log = (action: string, detail?: Json) => audit(env, h, inv.id, s.actor, action, detail);

  // ── overview: everything the first screen needs, from real records only ──
  if (!what && m === 'GET') {
    const [guests, rsvps, events, checks, wishesP, photosP, reminders] = await Promise.all([
      h.all<any>(env, `guests?invitation_id=eq.${inv.id}&select=id,first_open_at,last_visit_at,visits,link_status,allowed,name,phone`),
      h.all<any>(env, `rsvps?invitation_id=eq.${inv.id}&select=id,guest_id,guest_name,attending,response,guest_count,meals,function_responses,details,answers,created_at,updated_at`),
      h.all<any>(env, `invitation_events?invitation_id=eq.${inv.id}&kind=eq.visit&is_bot=eq.false&select=visitor,guest_id,created_at&order=created_at.desc`, 5000),
      h.all<any>(env, `checkins?invitation_id=eq.${inv.id}&select=arrived,function_name`),
      h.rows<any>(env, `wishes?invitation_id=eq.${inv.id}&status=eq.pending&select=id`),
      h.rows<any>(env, `memory_photos?invitation_id=eq.${inv.id}&status=eq.pending&select=id`),
      h.rows<any>(env, `reminders?invitation_id=eq.${inv.id}&done_at=is.null&select=id,kind,due_at,audience,note&order=due_at.asc&limit=20`),
    ]);
    const sum = rsvpSummary(rsvps);
    const byGuest = new Map(rsvps.filter(r => r.guest_id).map(r => [r.guest_id, r]));
    const invitedPeople = guests.reduce((a, g) => a + g.allowed, 0);
    const opened = guests.filter(g => g.first_open_at).length;
    const openedNoReply = guests.filter(g => g.first_open_at && !byGuest.has(g.id)).length;
    const notOpened = guests.filter(g => !g.first_open_at && g.link_status === 'active').length;
    const uniqueVisitors = new Set(events.map(e => e.visitor || e.guest_id).filter(Boolean)).size;
    return h.json({
      slug: inv.slug, role, roleLabel: ROLE_LABEL[role], perms: ['view', 'edit', 'guests_read', 'guests_write', 'contacts', 'export', 'messages', 'settings', 'eventday', 'moderate', 'analytics', 'collaborators', 'payments'].filter(p => can(role, p)),
      names: coverNames(content), design: cfg?.name, templateId: inv.template_id, occasion: cfg?.occasion,
      date: content.cover?.date || null, time: content.cover?.time || null, venue: content.venue?.name || content.cover?.city || null,
      status: inv.status !== 'active' ? inv.status : inv.payment_status === 'unpaid' ? 'practice' : 'live', guestUrl: `${origin}/i/${inv.slug}`, sideLinks: sideLinks(content, `${origin}/i/${inv.slug}`), functions: fnNames, share: messageParts(content),   // the words of the WhatsApp message: the same details guests see on the page
      deadline: content.rsvp?.deadline || null, rsvpOn: content.rsvp?.show !== false,
      counts: { guests: guests.length, invitedPeople, opened, notOpened, openedNoReply, pendingReplies: guests.length - guests.filter(g => byGuest.has(g.id)).length,
        visits: events.length, uniqueVisitors, repeatVisits: Math.max(0, events.length - uniqueVisitors), checkedIn: checks.reduce((a, c) => a + c.arrived, 0), wishesPending: wishesP.length, photosPending: photosP.length },
      rsvp: sum, functionCounts: functionCounts(rsvps, fnNames), lastVisit: events[0]?.created_at || null,
      reminders, insights: insights({ guests, rsvps, sum, byGuest, deadline: content.rsvp?.deadline, date: content.cover?.date, fnNames, settings: inv.settings }),
      settings: can(role, 'settings') ? { ...publicSettings(studioSettings(inv.settings, content)), ...noPhotos, rsvpNotify: !!inv.settings?.rsvp?.notify, tables: inv.settings?.tables || [] } : null,
    });
  }

  // ── receipts (owner only) ──
  if (what === 'receipts' && m === 'GET') {
    const deny = need('payments'); if (deny) return deny;
    const o = await h.rows<any>(env, `orders?invitation_id=eq.${inv.id}&status=eq.paid&mobile_hash=eq.${s.mobile_hash}&select=ref,provider_payment_id,amount_paise,currency,mode,status,paid_at,created_at,mobile_last4,template_id&order=paid_at.desc`);
    return h.json({ receipts: o.map(x => receiptOf(x, cfg, content, inv)) });
  }

  // ── guests ──
  // one guest's own invitation message lives in the settings (no new column); returns an error response, or null when saved
  const FULL_MSG = 'There is no room for more personal messages. Shorten or remove one, or use the family message in the RSVP step, which every guest sees.';
  const msgOf = (v: unknown) => typeof v === 'string' ? v.replace(/\r/g, '').replace(/[\u0000-\u0009\u000B-\u001F\u007F<>]/g, ' ').trim().slice(0, 400) : '';
  const saveMsg = async (guestId: string, text: string): Promise<Response | null> => {
    const cur = (await h.rows<any>(env, `invitations?id=eq.${inv.id}&select=settings&limit=1`))[0]?.settings ?? inv.settings;   // the latest copy, so nobody's change is lost
    if ((guestMessage(cur, guestId) || '') === text) return null;
    const next = withGuestMessage(cur, guestId, text); if (!next) return h.err(422, FULL_MSG);
    const r = await h.sb(env, `/rest/v1/invitations?id=eq.${inv.id}`, { method: 'PATCH', body: JSON.stringify({ settings: next }) }, 'return=minimal');
    return r.ok ? null : h.err(500, 'The personal message could not be saved. Please try again.');
  };
  if (what === 'guests') {
    if (m === 'GET' && !id) {
      const deny = need('guests_read'); if (deny) return deny;
      const [guests, rsvps, checks] = await Promise.all([
        h.all<any>(env, `guests?invitation_id=eq.${inv.id}&select=${GUEST_COLS}&order=created_at.asc`, 3000),
        h.all<any>(env, `rsvps?invitation_id=eq.${inv.id}&guest_id=not.is.null&select=id,guest_id,attending,response,guest_count,meals,function_responses,answers,details,message,created_at,updated_at,revision`),
        h.all<any>(env, `checkins?invitation_id=eq.${inv.id}&select=id,guest_id,function_name,arrived,created_at`),
      ]);
      const byGuest = new Map(rsvps.map(r => [r.guest_id, r]));
      return h.json({ guests: await Promise.all(guests.map(g => shapeGuest(env, origin, inv.slug, { ...g, message: guestMessage(inv.settings, g.id) }, byGuest.get(g.id), role, checks))), functions: fnNames, tables: inv.settings?.tables || [] });
    }
    if (m === 'POST' && !id) {   // one guest or many (manual list / CSV import)
      const deny = need('guests_write'); if (deny) return deny;
      const b = await body(400_000); if (!b) return h.err(400, 'Invalid data.');
      const input: any[] = Array.isArray(b.guests) ? b.guests : [b];
      if (!input.length || input.length > 1000) return h.err(422, 'Add between 1 and 1,000 guests at a time.');
      const existing = await h.all<any>(env, `guests?invitation_id=eq.${inv.id}&select=name_key`);
      if (existing.length + input.length > 3000) return h.err(422, 'An invitation can have up to 3,000 guests.');
      const seen = new Set(existing.map(x => x.name_key)), toAdd: Json[] = [], skipped: { name: string; reason: string }[] = [];
      for (const g of input) {
        const c = cleanGuest({ allowed: 1, ...g }, fnNames);
        if (c.error) { skipped.push({ name: t(g?.name, 80) || '(no name)', reason: c.error }); continue; }
        const key = nameKey(c.row!.name as string, c.row!.phone);
        if (seen.has(key)) { skipped.push({ name: c.row!.name as string, reason: 'Already on the list' }); continue; }
        seen.add(key);
        toAdd.push({ family: null, category: null, phone: null, email: null, allowed: 1, functions: null, greeting: null, notes: null, vip: false, table_label: null, id: crypto.randomUUID(),   // same keys on every row (batch insert)
          ...c.row, invitation_id: inv.id, name_key: key, link_key: randomKey(10), checkin_code: randomKey(8, CROCK) });
      }
      let added = 0;
      for (let i = 0; i < toAdd.length; i += 200) {
        const r = await h.sb(env, '/rest/v1/guests', { method: 'POST', body: JSON.stringify(toAdd.slice(i, i + 200)) }, 'return=minimal');
        if (!r.ok) return h.err(500, `Saved ${added} guests, then something went wrong. Please try the rest again.`, { added, skipped });
        added += Math.min(200, toAdd.length - i);
      }
      if (added) await log('guests_added', { count: added });
      if (added === 1 && input.length === 1 && msgOf(b.message)) { const bad = await saveMsg(toAdd[0].id as string, msgOf(b.message)); if (bad) return h.json({ ok: true, added, skipped, warning: ((await bad.json()) as any).error }, 201); }
      return h.json({ ok: true, added, skipped }, 201);
    }
    if (id && UUID_RE.test(id)) {
      const g = (await h.rows<any>(env, `guests?id=eq.${id}&invitation_id=eq.${inv.id}&select=${GUEST_COLS}&limit=1`))[0];
      if (!g) return h.err(404, 'Guest not found.');
      if (m === 'PATCH' && !sub) {
        const deny = need('guests_write'); if (deny) return deny;
        const b = await body(); if (!b) return h.err(400, 'Invalid data.');
        const c = cleanGuest(b, fnNames, true); if (c.error) return h.err(422, c.error);
        if ('message' in b) { const bad = await saveMsg(id, msgOf(b.message)); if (bad) return bad; }
        const row: Json = { ...c.row, updated_at: nowIso() };
        if ('name' in row || 'phone' in row) row.name_key = nameKey((row.name as string) || g.name, 'phone' in row ? row.phone : g.phone);
        const r = await h.sb(env, `/rest/v1/guests?id=eq.${id}&invitation_id=eq.${inv.id}`, { method: 'PATCH', body: JSON.stringify(row) }, 'return=minimal');
        if (r.status === 409) return h.err(409, 'Another guest already has this name and phone number.');
        if (!r.ok) return h.err(500, 'Could not save. Please try again.');
        return h.json({ ok: true });
      }
      if (m === 'DELETE' && !sub) {
        const deny = need('guests_write'); if (deny) return deny;
        await h.sb(env, `/rest/v1/guests?id=eq.${id}&invitation_id=eq.${inv.id}`, { method: 'DELETE' }, 'return=minimal');
        if (guestMessage(inv.settings, id)) await saveMsg(id, '');
        await log('guest_removed', { name: g.name });
        return h.json({ ok: true });
      }
      if (m === 'POST' && sub === 'reply') {   // a reply given by phone or in person, recorded by the host (the trigger keeps the earlier one in rsvp_history)
        const deny = need('guests_write'); if (deny) return deny;
        const b = await body(); const response = b?.response;
        if (!['yes', 'no', 'maybe'].includes(response)) return h.err(422, 'Please choose a reply.');
        const allowed = Math.max(1, Number(g.allowed) || 1), n = Number(b.count);
        if (response !== 'no' && !(Number.isInteger(n) && n >= 1 && n <= allowed)) return h.err(422, `Please enter a number from 1 to ${allowed}.`);
        const prev = (await h.rows<any>(env, `rsvps?guest_id=eq.${g.id}&invitation_id=eq.${inv.id}&select=id,attending,response,guest_count,meals,function_responses&limit=1`))[0];
        const row: Json = { guest_name: g.name, attending: response === 'yes', response, guest_count: response === 'no' ? 0 : n };
        // per-function and meal answers only stay while they still agree with the new reply
        if (prev && (respOf(prev) !== response || prev.guest_count !== row.guest_count)) { row.function_responses = null; row.meals = null; }
        const r = prev ? await h.sb(env, `/rest/v1/rsvps?id=eq.${prev.id}&invitation_id=eq.${inv.id}`, { method: 'PATCH', body: JSON.stringify(row) }, 'return=minimal')
          : await h.sb(env, '/rest/v1/rsvps', { method: 'POST', body: JSON.stringify({ ...row, invitation_id: inv.id, guest_id: g.id, client_key: crypto.randomUUID() }) }, 'return=minimal');
        if (r.status === 409) return h.err(409, `${g.name} has just replied. Please reload to see it.`);
        if (!r.ok) return h.err(500, 'Could not save the reply. Please try again.');
        await log('reply_recorded', { name: g.name, response });
        return h.json({ ok: true });
      }
      if (m === 'POST' && (sub === 'relink' || sub === 'revoke' || sub === 'restore')) {   // new personal link (old one stops working) / switch it off / back on
        const deny = need('guests_write'); if (deny) return deny;
        const patch: Json = sub === 'relink' ? { link_key: randomKey(10), link_status: 'active' } : { link_status: sub === 'revoke' ? 'revoked' : 'active' };
        await h.sb(env, `/rest/v1/guests?id=eq.${id}&invitation_id=eq.${inv.id}`, { method: 'PATCH', body: JSON.stringify({ ...patch, updated_at: nowIso() }) }, 'return=minimal');
        await log(`guest_link_${sub}`, { name: g.name });
        const key = (patch.link_key as string) || g.link_key;
        return h.json({ ok: true, url: patch.link_status === 'revoked' ? null : await guestUrl(env, origin, inv.slug, key) });
      }
    }
    return h.err(404, 'Not found');
  }

  // ── RSVP list and change history ──
  if (what === 'rsvps' && m === 'DELETE' && id && UUID_RE.test(id) && !sub) {
    const deny = need('guests_write'); if (deny) return deny;
    const r = (await h.rows<any>(env, `rsvps?id=eq.${id}&invitation_id=eq.${inv.id}&select=id,guest_name&limit=1`))[0];
    if (!r) return h.err(404, 'This reply is no longer there.');
    const del = await h.sb(env, `/rest/v1/rsvps?id=eq.${id}&invitation_id=eq.${inv.id}`, { method: 'DELETE' }, 'return=minimal');
    if (!del.ok) return h.err(500, 'Could not remove the reply. Please try again.');
    await log('reply_removed', { name: r.guest_name });
    return h.json({ ok: true });
  }
  if (what === 'rsvps' && m === 'GET') {
    const deny = need('guests_read'); if (deny) return deny;
    if (id && UUID_RE.test(id) && sub === 'history') {
      const r = (await h.rows<any>(env, `rsvps?id=eq.${id}&invitation_id=eq.${inv.id}&select=id&limit=1`))[0];
      if (!r) return h.err(404, 'Not found');
      const hist = await h.rows<any>(env, `rsvp_history?rsvp_id=eq.${id}&select=snapshot,created_at&order=created_at.desc&limit=50`);
      if (!can(role, 'contacts')) for (const x of hist) if (x.snapshot?.details) x.snapshot.details = { functions: x.snapshot.details.functions };   // diet and access needs stay with the host
      return h.json({ history: hist });
    }
    const list = await h.all<any>(env, `rsvps?invitation_id=eq.${inv.id}&select=id,guest_id,guest_name,attending,response,guest_count,meals,function_responses,answers,details,message,revision,created_at,updated_at&order=updated_at.desc`, 3000);
    const contacts = can(role, 'contacts');
    return h.json({ summary: rsvpSummary(list), functions: functionCounts(list, fnNames), questions: publicSettings(inv.settings).rsvp.questions, meals: MEALS,
      responses: list.map(r => ({ id: r.id, guestId: r.guest_id, name: r.guest_name, response: respOf(r), count: r.guest_count, meals: r.meals, functions: r.function_responses || (r.details?.functions ? Object.fromEntries(r.details.functions.map((f: string) => [f, { r: 'yes', n: r.guest_count }])) : null),
        answers: r.answers, details: contacts ? r.details : (r.details ? { functions: r.details.functions } : null), message: r.message, revision: r.revision, at: r.updated_at || r.created_at, personal: !!r.guest_id })) });
  }

  // ── analytics (real events only; bots and link previews excluded from visits) ──
  if (what === 'analytics' && m === 'GET') {
    const deny = need('analytics'); if (deny) return deny;
    const days = Math.min(365, Math.max(1, Number(new URL(req.url).searchParams.get('days')) || 30));
    const since = new Date(Date.now() - days * 864e5).toISOString();
    const [ev, guests, rsvps] = await Promise.all([
      h.all<any>(env, `invitation_events?invitation_id=eq.${inv.id}&created_at=gte.${since}&select=kind,detail,visitor,guest_id,is_bot,created_at&order=created_at.asc`, 20000),
      h.all<any>(env, `guests?invitation_id=eq.${inv.id}&select=id,first_open_at`),
      h.all<any>(env, `rsvps?invitation_id=eq.${inv.id}&select=attending,response,guest_count,created_at,updated_at`),
    ]);
    const human = ev.filter(e => !e.is_bot);
    const visits = human.filter(e => e.kind === 'visit');
    const daily: Record<string, { visits: number; rsvps: number }> = {};
    const day = (iso: string) => new Date(Date.parse(iso) + 5.5 * 3600e3).toISOString().slice(0, 10);   // India time
    for (let i = days - 1; i >= 0; i--) daily[day(new Date(Date.now() - i * 864e5).toISOString())] = { visits: 0, rsvps: 0 };
    for (const v of visits) { const d = day(v.created_at); if (daily[d]) daily[d].visits++; }
    for (const r of rsvps) { const d = day(r.created_at); if (daily[d]) daily[d].rsvps++; }
    const uniq = new Set(visits.map(v => v.guest_id || v.visitor).filter(Boolean));
    const interactions: Record<string, number> = {}, sections: Record<string, number> = {};
    for (const e of human) { if (e.kind === 'section') sections[e.detail || '?'] = (sections[e.detail || '?'] || 0) + 1; else if (!['visit', 'request'].includes(e.kind)) interactions[e.kind] = (interactions[e.kind] || 0) + 1; }
    return h.json({ days, daily, requests: ev.filter(e => e.kind === 'request').length, previews: ev.filter(e => e.kind === 'request' && e.is_bot).length,
      visits: visits.length, unique: uniq.size, repeat: Math.max(0, visits.length - uniq.size), personalOpened: guests.filter(g => g.first_open_at).length, guests: guests.length,
      interactions, sections, rsvp: rsvpSummary(rsvps) });
  }

  // ── settings (RSVP options, memories, tables) ──
  if (what === 'settings') {
    const deny = need('settings'); if (deny) return deny;
    if (m === 'GET') return h.json({ ...publicSettings(studioSettings(inv.settings, content)), ...noPhotos, rsvpNotify: !!inv.settings?.rsvp?.notify, tables: inv.settings?.tables || [] });
    if (m === 'PUT') {
      const b = await body(); if (!b) return h.err(400, 'Invalid data.');
      const next = cleanSettings(b, inv.settings);
      if ('photosInStudio' in noPhotos && next.memories) delete next.memories.photosOpen;   // not a choice yet, so it is on once guest photos are added
      const r = await h.sb(env, `/rest/v1/invitations?id=eq.${inv.id}`, { method: 'PATCH', body: JSON.stringify({ settings: next }) }, 'return=minimal');
      if (!r.ok) return h.err(500, 'Could not save. Please try again.');
      await log('settings_changed', { parts: Object.keys(b).filter(k => ['rsvp', 'memories', 'tables'].includes(k)) });
      return h.json({ ok: true, settings: { ...publicSettings(studioSettings(next, content)), ...noPhotos, rsvpNotify: !!next.rsvp?.notify, tables: next.tables || [] } });
    }
  }

  // ── communication log + planned reminders (no automatic sending: there is no messaging provider) ──
  if (what === 'messages') {
    const deny = need('messages'); if (deny) return deny;
    if (m === 'GET') return h.json({ messages: await h.rows<any>(env, `messages?invitation_id=eq.${inv.id}&select=id,guest_id,kind,channel,body,actor,created_at&order=created_at.desc&limit=300`) });
    if (m === 'POST') {
      const b = await body(200_000); if (!b || !Array.isArray(b.items) || !b.items.length || b.items.length > 500) return h.err(400, 'Invalid data.');
      const kind = ['invite', 'reminder', 'deadline', 'update', 'venue', 'schedule', 'thanks', 'custom'].includes(b.kind) ? b.kind : 'custom';
      const channel = b.channel === 'copied' ? 'copied' : 'whatsapp_link';
      const ids = b.items.map((x: any) => x.guestId).filter((x: unknown) => typeof x === 'string' && UUID_RE.test(x as string));
      const mine = new Set(ids.length ? (await h.rows<any>(env, `guests?invitation_id=eq.${inv.id}&id=in.(${ids.join(',')})&select=id`)).map(g => g.id) : []);
      const rowsIn = b.items.map((x: any) => ({ invitation_id: inv.id, guest_id: mine.has(x.guestId) ? x.guestId : null, kind, channel, body: t(x.body, 2000).replace(/\r/g, '') || '-', actor: s.actor.slice(0, 80) }));
      const r = await h.sb(env, '/rest/v1/messages', { method: 'POST', body: JSON.stringify(rowsIn) }, 'return=minimal');
      return r.ok ? h.json({ ok: true, logged: rowsIn.length }) : h.err(500, 'Could not record the messages.');
    }
  }
  if (what === 'reminders') {
    const deny = need('messages'); if (deny) return deny;
    if (m === 'GET') return h.json({ reminders: await h.rows<any>(env, `reminders?invitation_id=eq.${inv.id}&select=id,kind,due_at,audience,note,done_at,created_at&order=due_at.asc&limit=100`) });
    if (m === 'POST') {
      const b = await body(); const due = Date.parse(b?.dueAt);
      if (!Number.isFinite(due)) return h.err(422, 'Choose a date and time for the reminder.');
      const row = { invitation_id: inv.id, kind: ['reminder', 'deadline', 'update', 'thanks', 'custom'].includes(b.kind) ? b.kind : 'reminder', due_at: new Date(due).toISOString(),
        audience: ['all', 'pending', 'opened_no_reply', 'yes', 'maybe', 'not_opened'].includes(b.audience) ? b.audience : 'pending', note: t(b.note, 300) || null };
      const r = await h.sb(env, '/rest/v1/reminders', { method: 'POST', body: JSON.stringify(row) }, 'return=minimal');
      return r.ok ? h.json({ ok: true }, 201) : h.err(500, 'Could not save the reminder.');
    }
    if (id && UUID_RE.test(id) && (m === 'PATCH' || m === 'DELETE')) {
      const r = m === 'DELETE' ? await h.sb(env, `/rest/v1/reminders?id=eq.${id}&invitation_id=eq.${inv.id}`, { method: 'DELETE' }, 'return=minimal')
        : await h.sb(env, `/rest/v1/reminders?id=eq.${id}&invitation_id=eq.${inv.id}`, { method: 'PATCH', body: JSON.stringify({ done_at: nowIso() }) }, 'return=minimal');
      return r.ok ? h.json({ ok: true }) : h.err(500, 'Could not update the reminder.');
    }
  }

  // ── collaborators (owner only) ──
  if (what === 'collaborators') {
    const deny = need('collaborators'); if (deny) return deny;
    if (m === 'GET') {
      const list = await h.rows<any>(env, `collaborators?invitation_id=eq.${inv.id}&select=id,name,role,status,invite_key,created_at,accepted_at,revoked_at&order=created_at.asc`);
      return h.json({ roles: ROLE_LABEL, collaborators: await Promise.all(list.map(async c => ({ id: c.id, name: c.name, role: c.role, roleLabel: ROLE_LABEL[c.role as Role], status: c.status, created: c.created_at, accepted: c.accepted_at,
        link: c.status === 'revoked' ? null : await collabUrl(env, origin, c.invite_key) }))) });
    }
    if (m === 'POST') {
      const b = await body(); const name = t(b?.name, 60), r = b?.role;
      if (!name || !['admin', 'guest_manager', 'coordinator', 'viewer'].includes(r)) return h.err(422, 'Enter a name and choose what they can do.');
      const count = await h.rows<any>(env, `collaborators?invitation_id=eq.${inv.id}&status=neq.revoked&select=id`);
      if (count.length >= 15) return h.err(422, 'You can have up to 15 collaborators.');
      const key = randomKey(12);
      const ins = await h.sb(env, '/rest/v1/collaborators', { method: 'POST', body: JSON.stringify({ invitation_id: inv.id, name, role: r, invite_key: key }) }, 'return=representation');
      if (!ins.ok) return h.err(500, 'Could not add the collaborator.');
      await log('collaborator_added', { name, role: r });
      return h.json({ ok: true, link: await collabUrl(env, origin, key) }, 201);
    }
    if (m === 'DELETE' && id && UUID_RE.test(id)) {
      await h.sb(env, `/rest/v1/collaborators?id=eq.${id}&invitation_id=eq.${inv.id}`, { method: 'PATCH', body: JSON.stringify({ status: 'revoked', revoked_at: nowIso() }) }, 'return=minimal');
      await h.sb(env, `/rest/v1/customer_sessions?collaborator_id=eq.${id}&revoked_at=is.null`, { method: 'PATCH', body: JSON.stringify({ revoked_at: nowIso() }) }, 'return=minimal');
      await log('collaborator_removed', { id });
      return h.json({ ok: true });
    }
  }

  // ── event day: guest list, QR / code check-in, undo ──
  if (what === 'eventday') {
    const deny = need('eventday'); if (deny) return deny;
    if (m === 'GET') {
      const [guests, rsvps, checks] = await Promise.all([
        h.all<any>(env, `guests?invitation_id=eq.${inv.id}&link_status=eq.active&select=id,name,family,allowed,functions,vip,table_label,checkin_code&order=name.asc`, 3000),
        h.all<any>(env, `rsvps?invitation_id=eq.${inv.id}&guest_id=not.is.null&select=guest_id,attending,response,guest_count,meals,function_responses,details`),
        h.all<any>(env, `checkins?invitation_id=eq.${inv.id}&select=id,guest_id,function_name,arrived,actor,created_at`),
      ]);
      const by = new Map(rsvps.map(r => [r.guest_id, r]));
      return h.json({ functions: fnNames, guests: guests.map(g => { const r = by.get(g.id); return { id: g.id, name: g.name, family: g.family, allowed: g.allowed, functions: g.functions, vip: g.vip, table: g.table_label, code: g.checkin_code,
        response: r ? respOf(r) : null, count: r?.guest_count ?? null, meals: r?.meals || null, fnResponses: r?.function_responses || null,
        checkins: checks.filter(c => c.guest_id === g.id).map(c => ({ id: c.id, fn: c.function_name, arrived: c.arrived, at: c.created_at, by: c.actor })) }; }) });
    }
    if (m === 'POST' && id === 'checkin') {
      const b = await body(); if (!b) return h.err(400, 'Invalid data.');
      const fn = t(b.fn, 80); if (fn && !fnNames.includes(fn)) return h.err(422, 'Unknown function.');
      let filter = '';
      const code = String(b.code || '').toUpperCase().replace(/[^0-9A-Z]/g, '').replace(/O/g, '0').replace(/[IL]/g, '1');
      if (/^[0-9A-HJKMNP-TV-Z]{8}$/.test(code)) filter = `checkin_code=eq.${code}`;
      else if (typeof b.guestId === 'string' && UUID_RE.test(b.guestId)) filter = `id=eq.${b.guestId}`;
      else return h.err(422, 'Scan a pass or choose a guest.');
      const g = (await h.rows<any>(env, `guests?invitation_id=eq.${inv.id}&${filter}&select=id,name,allowed,functions,link_status,vip,table_label&limit=1`))[0];
      if (!g) return h.err(404, 'This pass is not for this invitation.', { code: 'unknown_pass' });
      if (g.link_status !== 'active') return h.err(409, `${g.name}'s invitation was withdrawn.`, { code: 'revoked' });
      if (fn && g.functions && !g.functions.includes(fn)) return h.err(409, `${g.name} is not invited to ${fn}.`, { code: 'not_invited', guest: { name: g.name } });
      const arrived = Math.min(g.allowed, Math.max(1, Number(b.arrived) || 1));
      const prev = (await h.rows<any>(env, `checkins?guest_id=eq.${g.id}&function_name=eq.${encodeURIComponent(fn)}&select=id,arrived,created_at,actor&limit=1`))[0];
      if (prev) return h.json({ ok: false, duplicate: true, guest: { id: g.id, name: g.name, table: g.table_label, vip: g.vip, allowed: g.allowed }, at: prev.created_at, arrived: prev.arrived, by: prev.actor }, 409);
      const r = await h.sb(env, '/rest/v1/checkins', { method: 'POST', body: JSON.stringify({ invitation_id: inv.id, guest_id: g.id, function_name: fn, arrived, actor: s.actor.slice(0, 80) }) }, 'return=representation');
      if (r.status === 409) return h.json({ ok: false, duplicate: true, guest: { id: g.id, name: g.name } }, 409);
      if (!r.ok) return h.err(500, 'Could not check in. Please try again.');
      const row = ((await r.json()) as any[])[0];
      return h.json({ ok: true, id: row.id, guest: { id: g.id, name: g.name, table: g.table_label, vip: g.vip, allowed: g.allowed }, arrived, at: row.created_at }, 201);
    }
    if (m === 'DELETE' && id === 'checkin' && sub && UUID_RE.test(sub)) {
      await h.sb(env, `/rest/v1/checkins?id=eq.${sub}&invitation_id=eq.${inv.id}`, { method: 'DELETE' }, 'return=minimal');
      await log('checkin_undone', { id: sub });
      return h.json({ ok: true });
    }
  }

  // ── memories: moderate wishes and guest photos ──
  if (what === 'wishes' || what === 'photos') {
    const table = what === 'wishes' ? 'wishes' : 'memory_photos';
    if (m === 'GET' && what === 'photos' && id && UUID_RE.test(id)) {
      const deny = need('view'); if (deny) return deny;
      const p = (await h.rows<any>(env, `memory_photos?id=eq.${id}&invitation_id=eq.${inv.id}&select=path,thumb_path,mime&limit=1`))[0];
      if (!p) return h.err(404, 'Not found');
      const thumb = sub === 't' && p.thumb_path;
      const body = await getFile(env, thumb ? p.thumb_path : p.path);
      return body ? new Response(body, { headers: { 'Content-Type': thumb ? 'image/webp' : p.mime, 'Cache-Control': 'private, no-store', 'X-Content-Type-Options': 'nosniff', 'Content-Security-Policy': "default-src 'none'" } }) : h.err(404, 'Not found');
    }
    if (m === 'GET') {
      const deny = need('view'); if (deny) return deny;
      const cols = what === 'wishes' ? 'id,name,message,status,created_at,guest_id' : 'id,uploader,status,created_at,guest_id,bytes';
      return h.json({ items: await h.rows<any>(env, `${table}?invitation_id=eq.${inv.id}&select=${cols}&order=created_at.desc&limit=1000`) });
    }
    if (m === 'PATCH' && id && UUID_RE.test(id)) {
      const deny = need('moderate'); if (deny) return deny;
      const b = await body(); const st = b?.status;
      if (!['approved', 'hidden', 'pending'].includes(st)) return h.err(422, 'Invalid status.');
      await h.sb(env, `/rest/v1/${table}?id=eq.${id}&invitation_id=eq.${inv.id}`, { method: 'PATCH', body: JSON.stringify({ status: st }) }, 'return=minimal');
      await log(`${what}_${st}`, { id });
      return h.json({ ok: true });
    }
  }

  // ── version history ──
  if (what === 'versions') {
    const deny = need('edit'); if (deny) return deny;
    if (m === 'GET') {
      const v = await h.rows<any>(env, `invitation_versions?invitation_id=eq.${inv.id}&select=version,created_at,content&order=version.desc&limit=60`);
      const dr = (await h.rows<any>(env, `invitations?id=eq.${inv.id}&select=draft_rev,draft_saved_at&limit=1`))[0] || {};
      return h.json({ published: inv.published_version, draftSavedAt: dr.draft_saved_at || null, versions: v.map(x => ({ version: x.version, at: x.created_at, names: coverNames(x.content), date: x.content?.cover?.date || null })) });
    }
    if (m === 'POST' && id === 'restore') {   // copies an old version into the private draft; guests see it only after Publish
      const b = await body(); const n = Number(b?.version);
      if (!Number.isInteger(n) || n < 1) return h.err(422, 'Choose a version.');
      const v = (await h.rows<any>(env, `invitation_versions?invitation_id=eq.${inv.id}&version=eq.${n}&select=content&limit=1`))[0];
      if (!v) return h.err(404, 'Version not found.');
      const dr = (await h.rows<any>(env, `invitations?id=eq.${inv.id}&select=draft_rev&limit=1`))[0];
      const r = await h.rpc<number>(env, 'save_invitation_draft', { p_invitation_id: inv.id, p_content: v.content, p_base_rev: dr?.draft_rev ?? 0 });
      if (!r.ok) return h.err(409, 'The draft changed meanwhile. Please try again.');
      await log('version_restored_to_draft', { version: n });
      return h.json({ ok: true, draftRev: r.data });
    }
  }

  // ── activity log ──
  if (what === 'audit' && m === 'GET') {
    const deny = need('settings'); if (deny) return deny;
    return h.json({ items: await h.rows<any>(env, `invitation_audit?invitation_id=eq.${inv.id}&select=actor,action,detail,created_at&order=created_at.desc&limit=200`) });
  }

  return h.err(404, 'Not found');
}

/** Receipt data from a real, verified order row. */
export function receiptOf(o: any, cfg: any, content: any, inv: Inv) {
  return { orderId: o.ref, paymentId: o.provider_payment_id, amount: o.amount_paise / 100, currency: o.currency, status: o.status, mode: o.mode, paidAt: o.paid_at,
    design: cfg?.name || o.template_id, product: 'Interactive Invitation Website', features: cfg?.catalogue?.features || [],
    names: coverNames(content), eventDate: content?.cover?.date || null, venue: content?.venue?.name || content?.cover?.city || null,
    thumb: `/img/designs/${inv.template_id}-phone-400.webp`, mobile: maskMobile(o.mobile_last4), guestUrl: `/i/${inv.slug}` };
}

/** Deterministic insights: each one names the numbers it is based on. Predictions are labelled as estimates. */
function insights(x: { guests: any[]; rsvps: any[]; sum: ReturnType<typeof rsvpSummary>; byGuest: Map<string, any>; deadline?: string; date?: string; fnNames: string[]; settings: any }) {
  const out: { tone: 'info' | 'good' | 'warn'; title: string; text: string; action?: string; basis: string }[] = [];
  const { guests, sum } = x;
  const days = (d?: string) => d ? Math.ceil((Date.parse(`${d}T23:59:59+05:30`) - Date.now()) / 864e5) : null;
  const personal = guests.filter(g => g.link_status === 'active');
  const replied = personal.filter(g => x.byGuest.has(g.id)).length;
  if (personal.length) {
    const rate = Math.round(replied / personal.length * 100);
    out.push({ tone: rate >= 60 ? 'good' : 'info', title: `${rate}% of invited guests have replied`, text: `${replied} of ${personal.length} personal invitation${personal.length === 1 ? '' : 's'} ${replied === 1 ? 'has' : 'have'} an RSVP.`, basis: 'Guest list and RSVP records' });
    const openedNo = personal.filter(g => g.first_open_at && !x.byGuest.has(g.id));
    if (openedNo.length) out.push({ tone: 'warn', title: `${openedNo.length} ${openedNo.length === 1 ? 'guest opened the invitation but has' : 'guests opened the invitation but have'} not replied`, text: 'A gentle personal reminder usually works best for these guests.', action: 'remind:opened_no_reply', basis: 'Personal link visits without an RSVP' });
    const notOpened = personal.filter(g => !g.first_open_at);
    if (notOpened.length) out.push({ tone: 'info', title: `${notOpened.length} ${notOpened.length === 1 ? 'guest has' : 'guests have'} not opened their invitation yet`, text: 'Check the number you sent it to, or share it again.', action: 'remind:not_opened', basis: 'Personal links never opened in a browser' });
  }
  const dl = days(x.deadline);
  if (dl !== null && dl >= 0 && dl <= 7 && personal.length > replied) out.push({ tone: 'warn', title: `RSVP closes in ${dl === 0 ? 'less than a day' : dl + ' day' + (dl > 1 ? 's' : '')}`, text: `${personal.length - replied} guests still have not replied.`, action: 'remind:pending', basis: 'RSVP deadline and replies' });
  if (sum.yes || sum.maybe) {
    const est = sum.attendees + Math.round(x.rsvps.filter(r => respOf(r) === 'maybe').reduce((a, r) => a + (r.guest_count || 1), 0) * 0.5);
    out.push({ tone: 'info', title: `${sum.attendees} ${sum.attendees === 1 ? 'person' : 'people'} confirmed`, text: sum.maybe ? `Estimate including “maybe” replies at half: about ${est}. This is an estimate, not a confirmed number.` : 'From “yes” replies only.', basis: 'Confirmed party sizes in RSVPs' });
  }
  const mealTotal = Object.values(sum.meals).reduce((a, b) => a + b, 0);
  if (mealTotal && mealTotal < sum.attendees) out.push({ tone: 'info', title: `Meal choice missing for ${sum.attendees - mealTotal} confirmed ${sum.attendees - mealTotal === 1 ? 'person' : 'people'}`, text: 'Your caterer count is incomplete until they choose.', basis: 'Meal selections against confirmed people' });
  const special = x.rsvps.filter(r => respOf(r) === 'yes' && (r.details?.diet || r.details?.accessibility)).length;
  if (special) out.push({ tone: 'info', title: `${special} ${special === 1 ? 'reply mentions' : 'replies mention'} dietary or accessibility needs`, text: 'Review them in RSVP so nothing is missed on the day.', action: 'tab:rsvp', basis: 'RSVP answers' });
  const names = new Map<string, number>(); for (const g of guests) { const k = g.name.toLowerCase().replace(/\s+/g, ' ').trim(); names.set(k, (names.get(k) || 0) + 1); }
  const dup = [...names.values()].filter(n => n > 1).length;
  if (dup) out.push({ tone: 'warn', title: `${dup} possible duplicate guest name${dup > 1 ? 's' : ''}`, text: 'The same name appears more than once (with different numbers). Check the guest list.', action: 'tab:guests', basis: 'Guest names' });
  const ev = days(x.date);
  if (ev !== null && ev < 0 && !x.settings?.memories?.show) out.push({ tone: 'info', title: 'Your celebration has happened', text: 'Add a thank-you message and open the memories page for your guests.', action: 'tab:memories', basis: 'Event date' });
  return out;
}
