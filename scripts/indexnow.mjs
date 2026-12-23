// Tells Bing and the other IndexNow engines which public pages are new or changed. Run it after a release that changes page content.
//   node scripts/indexnow.mjs                    every page in the live sitemap (after a site-wide change)
//   node scripts/indexnow.mjs /guides /pricing   only these pages
// The key is public by design: engines check it at https://nyotly.com/<key>.txt. Only addresses are sent, nothing else.
import { readdirSync, readFileSync } from 'node:fs';
const host = 'nyotly.com', key = readdirSync('public').find(f => /^[0-9a-f]{32}\.txt$/.test(f))?.slice(0, 32);
if (!key || readFileSync(`public/${key}.txt`, 'utf8').trim() !== key) throw new Error('IndexNow key file is missing in public/');
const paths = process.argv.slice(2), live = [...(await (await fetch(`https://${host}/sitemap.xml`)).text()).matchAll(/<loc>([^<]+)/g)].map(m => m[1]);
const urlList = paths.length ? paths.map(p => `https://${host}${p}`) : live, unknown = urlList.filter(u => !live.includes(u));
if (unknown.length) throw new Error(`Not in the sitemap: ${unknown.join(', ')}`);
const r = await fetch('https://api.indexnow.org/indexnow', { method: 'POST', headers: { 'Content-Type': 'application/json; charset=utf-8' }, body: JSON.stringify({ host, key, keyLocation: `https://${host}/${key}.txt`, urlList }) });
console.log(urlList.length, 'addresses sent:', r.status, r.status === 200 || r.status === 202 ? 'accepted' : await r.text());
