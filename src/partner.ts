// NYOTLY × Mithila Jodi — 20% off the Mithila Wedding design for Mithila Jodi members.
// The "code" is the mobile number the member's Mithila Jodi profile was created with. NYOTLY never sees the member list:
// the Worker asks mithilajodi.com one signed question ("does this number have a profile?") and gets back only yes or no.
// • The request is signed with an Ed25519 key derived from the Worker's own secret, so there is no shared secret to manage;
//   Mithila Jodi holds only the public half (GET /api/partner/mithilajodi/key). Changing the Worker secret changes the key,
//   and the offer then simply stops applying until Mithila Jodi has the new public key — full price keeps working.
// • The number travels in request bodies only: never in URLs, logs or analytics. NYOTLY stores a keyed hash.
// • One discounted invitation per member.
import { mobileHash, normMobile, type PEnv } from './platform';

export const MJ = { live: true, templateId: 'mithila-wedding-001', percent: 20 };
const CHECK_URL = 'https://mithilajodi.com/api/partner/nyotly/member-check';
export const REFUSED = 'We could not apply the member discount for this number. Please enter the mobile number your Mithila Jodi profile was created with. The discount can be used once per member.';

type Verdict = { ok: true; hash: string } | { ok: false; status: number; message: string };
export type Limiter = (scope: string, id: string, limit: number, windowSec: number) => Promise<boolean>;

const b64u = (b: Uint8Array) => btoa(String.fromCharCode(...b)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const utf8 = (s: string) => new TextEncoder().encode(s);

async function signingKey(env: PEnv): Promise<CryptoKey> {
  const mac = await crypto.subtle.importKey('raw', utf8(env.CUSTOMER_SECRET || env.RATE_SALT), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const seed = new Uint8Array(await crypto.subtle.sign('HMAC', mac, utf8('partner:mithilajodi:ed25519:v1')));
  const prefix = [0x30, 0x2e, 0x02, 0x01, 0x00, 0x30, 0x05, 0x06, 0x03, 0x2b, 0x65, 0x70, 0x04, 0x22, 0x04, 0x20];   // PKCS#8 header for a 32-byte Ed25519 seed
  return crypto.subtle.importKey('pkcs8', new Uint8Array([...prefix, ...seed]), { name: 'Ed25519' }, true, ['sign']) as Promise<CryptoKey>;
}
/** The public half only (JWK "x"): safe to publish. */
export async function publicKey(env: PEnv): Promise<string> {
  return ((await crypto.subtle.exportKey('jwk', await signingKey(env))) as JsonWebKey).x!;
}

/** The discounted price in rupees for this design, or null when the offer does not cover it. */
export const offerPrice = (templateId: string, price: number): number | null =>
  MJ.live && templateId === MJ.templateId && Number.isInteger(price) && price > 1 ? Math.max(1, Math.round(price * (100 - MJ.percent) / 100)) : null;

async function askMithilaJodi(env: PEnv, mobile: string): Promise<boolean | null> {
  try {
    const body = JSON.stringify({ mobile }), ts = String(Date.now());
    const sig = b64u(new Uint8Array(await crypto.subtle.sign({ name: 'Ed25519' }, await signingKey(env), utf8(`nyotly-member-check:v1:${ts}:${body}`))));
    const r = await fetch(CHECK_URL, { method: 'POST', redirect: 'manual', signal: AbortSignal.timeout(8000), headers: { 'Content-Type': 'application/json', 'X-Nyotly-Timestamp': ts, 'X-Nyotly-Signature': sig }, body });
    if (!r.ok) { console.error('member check failed', r.status); return null; }
    const j = await r.json() as any;
    return typeof j?.member === 'boolean' ? j.member : null;
  } catch (e) { console.error('member check unreachable', (e as Error)?.name); return null; }
}

/** Checks a member number for this invitation. `usedBefore` says whether that member already bought with the discount. */
export async function checkMember(env: PEnv, raw: unknown, who: { ip: string; invitation: string }, limit: Limiter, usedBefore: (hash: string) => Promise<boolean | null>): Promise<Verdict> {
  const mobile = normMobile(typeof raw === 'string' ? raw.slice(0, 30) : '');
  if (!mobile || !/^\+91[6-9]\d{9}$/.test(mobile)) return { ok: false, status: 422, message: 'Please enter the 10-digit mobile number of your Mithila Jodi profile.' };
  const hash = await mobileHash(env, mobile);
  // tight limits: this must never become a way to look up who has a profile
  if (!(await limit('mj-ip', who.ip, 8, 3600)) || !(await limit('mj-inv', who.invitation, 10, 86400)) || !(await limit('mj-mob', hash, 10, 86400)) || !(await limit('mj-all', 'global', 500, 86400)))
    return { ok: false, status: 429, message: 'Too many tries. Please wait an hour and try again, or continue at the full price.' };
  const down: Verdict = { ok: false, status: 503, message: 'We could not check your membership just now. Please try again in a few minutes.' };
  const member = await askMithilaJodi(env, mobile);
  if (member === null) return down;
  if (!member) return { ok: false, status: 422, message: REFUSED };
  const used = await usedBefore(hash);
  if (used === null) return down;
  return used ? { ok: false, status: 422, message: REFUSED } : { ok: true, hash };
}
