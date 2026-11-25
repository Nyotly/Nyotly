#!/usr/bin/env node
// Create an invitation and print its two links (guest + private owner link).
// Used for demos and manual fulfilment until online payments are switched on.
//
//   SUPABASE_URL=… SUPABASE_SECRET_KEY=… node scripts/create-invitation.mjs \
//     --template royal-burgundy-wedding-001 --slug aarav-weds-meera [--demo] [--site https://nyotly.com]
//
// The owner token is shown ONCE. Only its SHA-256 hash is stored.
import { createHash, randomBytes } from 'node:crypto';
import { getTemplate } from '../public/engine/templates/registry.js';
import { validateContent } from '../public/engine/schema.js';

const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, all) => {
  if (v.startsWith('--')) a.push([v.slice(2), all[i + 1] && !all[i + 1].startsWith('--') ? all[i + 1] : true]); return a; }, []));
const { SUPABASE_URL: URL_, SUPABASE_SECRET_KEY: KEY } = process.env;
if (!URL_ || !KEY) { console.error('Set SUPABASE_URL and SUPABASE_SECRET_KEY in the environment.'); process.exit(1); }
const config = getTemplate(args.template || '');
if (!config) { console.error('Unknown --template'); process.exit(1); }
const slug = String(args.slug || '').toLowerCase();
if (!/^[a-z0-9](?:[a-z0-9-]{1,58}[a-z0-9])$/.test(slug)) { console.error('Invalid --slug (3–60 chars: a-z, 0-9, hyphens)'); process.exit(1); }
const site = String(args.site || 'https://nyotly.com').replace(/\/$/, '');

const db = async (path, init = {}) => {
  const r = await fetch(`${URL_}/rest/v1/${path}`, { ...init, headers: { apikey: KEY, Authorization: `Bearer ${KEY}`, 'Content-Type': 'application/json', Prefer: 'return=representation', ...(init.headers || {}) } });
  const body = await r.json().catch(() => null);
  if (!r.ok) throw new Error(`${path}: ${r.status} ${body?.message || ''}`);
  return body;
};

// Never create a paid invitation for a design that is not purchasable (draft/inactive template or inactive product).
if (!args.demo) {
  const ok = await db('rpc/template_is_purchasable', { method: 'POST', body: JSON.stringify({ p_template_id: config.id }) });
  if (ok !== true) { console.error(`Template ${config.id} is not purchasable (check template status and product status in admin).`); process.exit(1); }
}

const { value, errors } = validateContent(config.schema, config.demo);
if (errors.length) { console.error('Template demo content is invalid:', errors); process.exit(1); }

const [inv] = await db('invitations', { method: 'POST', body: JSON.stringify({ template_id: config.id, slug, is_demo: !!args.demo, payment_status: args.demo ? 'complimentary' : 'paid' }) });
await db('rpc/publish_invitation_version', { method: 'POST', body: JSON.stringify({ p_invitation_id: inv.id, p_content: value, p_base_version: 0 }) });
const token = randomBytes(32).toString('base64url');
await db('owner_tokens', { method: 'POST', body: JSON.stringify({ invitation_id: inv.id, token_hash: createHash('sha256').update(token).digest('hex') }) });

console.log(`Guest link (public):   ${site}/i/${slug}`);
console.log(`Owner link (PRIVATE):  ${site}/manage#t=${token}`);
