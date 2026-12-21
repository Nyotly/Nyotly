// Invitations are removed 6 months after their event (Terms). The database function public.expire_invitations decides
// what has expired and deletes the records in one transaction; this job first removes the uploaded files from storage.
// Runs from the nightly cron. Logs only counts — never names, numbers or links.
import type { Env } from './worker';

const BUCKET = 'invitation-media';
const H = (env: Env) => ({ apikey: env.SUPABASE_SECRET_KEY, Authorization: `Bearer ${env.SUPABASE_SECRET_KEY}`, 'Content-Type': 'application/json' });

export async function expireInvitations(env: Env): Promise<{ removed: number; files: number }> {
  const call = (apply: boolean) => fetch(`${env.SUPABASE_URL}/rest/v1/rpc/expire_invitations`, { method: 'POST', headers: H(env), body: JSON.stringify({ p_apply: apply, p_limit: 20 }) });
  // Files first: if storage is down, nothing is removed and tomorrow's run tries again (no photo is ever left behind).
  const r = await call(false);
  if (!r.ok) { console.log('expiry: database step failed', r.status); return { removed: 0, files: 0 }; }
  const rows = (await r.json()) as { invitation_id: string; paths: string[] | null }[];
  if (!rows.length) return { removed: 0, files: 0 };
  const paths = rows.flatMap(x => x.paths || []);
  let files = 0;
  for (let i = 0; i < paths.length; i += 100) {
    const batch = paths.slice(i, i + 100);
    const d = await fetch(`${env.SUPABASE_URL}/storage/v1/object/${BUCKET}`, { method: 'DELETE', headers: H(env), body: JSON.stringify({ prefixes: batch }) });
    if (!d.ok) { console.log('expiry: storage step failed', d.status); return { removed: 0, files }; }
    files += batch.length;
  }
  const done = await call(true);
  if (!done.ok) { console.log('expiry: database step failed', done.status); return { removed: 0, files }; }
  if (rows.length) console.log(`expiry: removed ${rows.length} invitation(s), ${files} file(s)`);
  return { removed: rows.length, files };
}
