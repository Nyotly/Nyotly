// A stand-in database for checks: just enough of Supabase's REST interface, kept in memory. Nothing here can reach the real one.
import { createServer } from 'node:http'; import { randomUUID } from 'node:crypto';
export function fakeDb(db, port = 8791) {
  const calls = [];
  const match = (r, k, v) => { if (k.includes('.')) return true; const x = r[k] ?? null; if (v.startsWith('not.')) return !match(r, k, v.slice(4));
    if (v.startsWith('eq.')) return String(x) === v.slice(3); if (v.startsWith('neq.')) return String(x) !== v.slice(4); if (v.startsWith('in.(')) return v.slice(4, -1).split(',').includes(String(x));
    if (v === 'is.null') return x == null; if (v.startsWith('gt.')) return String(x) > v.slice(3); if (v.startsWith('lt.')) return String(x) < v.slice(3); return true; };
  const pick = (t, q) => { let l = db[t] ||= []; for (const [k, v] of q) if (!['select', 'order', 'limit', 'offset', 'on_conflict', 'or', 'and'].includes(k)) l = l.filter(r => match(r, k, v)); return l; };
  const rpc = { hit_rate_limit: () => true,
    save_invitation_draft: a => { const i = db.invitations.find(x => x.id === a.p_invitation_id); if ((i.draft_rev || 0) !== a.p_base_rev) throw 'draft_conflict'; i.draft = a.p_content; i.draft_saved_at = new Date().toISOString(); return i.draft_rev = (i.draft_rev || 0) + 1; },
    clear_invitation_draft: a => { const i = db.invitations.find(x => x.id === a.p_invitation_id); i.draft = null; return i.draft_rev = (i.draft_rev || 0) + 1; },
    publish_invitation_version: a => { const i = db.invitations.find(x => x.id === a.p_invitation_id); if (i.published_version !== a.p_base_version) throw 'version_conflict'; i.published_version++; db.invitation_versions.push({ id: randomUUID(), invitation_id: i.id, version: i.published_version, content: a.p_content }); return i.published_version; } };
  const srv = createServer((q, s) => { let b = ''; q.on('data', d => b += d); q.on('end', () => {
    const u = new URL(q.url, 'http://x'), t = u.pathname.split('/').pop(), out = (d, c = 200) => { s.writeHead(c, { 'Content-Type': 'application/json' }); s.end(JSON.stringify(d ?? null)); };
    calls.push(`${q.method} ${u.pathname}`);
    if (u.pathname.startsWith('/rest/v1/rpc/')) { try { return out(rpc[t] ? rpc[t](JSON.parse(b || '{}')) : null); } catch (e) { return out({ message: String(e) }, 400); } }
    if (!u.pathname.startsWith('/rest/v1/')) return out({}, 404);
    if (q.method === 'GET') { const l = pick(t, u.searchParams), o = +(u.searchParams.get('offset') || 0); return out(l.slice(o, o + +(u.searchParams.get('limit') || 1000))); }
    if (q.method === 'POST') { const l = [JSON.parse(b)].flat().map(r => ({ id: randomUUID(), created_at: new Date().toISOString(), updated_at: new Date().toISOString(), revoked_at: null, link_status: 'active', visits: 0, ...(/^(memory_photos|wishes)$/.test(t) ? { status: 'pending' } : {}), ...r })); (db[t] ||= []).push(...l); return out(l, 201); }
    if (q.method === 'PATCH') { const l = pick(t, u.searchParams); l.forEach(r => Object.assign(r, JSON.parse(b))); return out(l); }
    out([]);
  }); });
  return new Promise(r => srv.listen(port, '127.0.0.1', () => r({ calls, close: () => srv.close() })));
}
