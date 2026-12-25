// Sees the movement, not only the finished picture: for each design a strip of moments, saved as <id>-m.jpg
//   the opening waiting, finished, three moments of it handing over to the page · the cover twice, 1.2 s apart · the cover on a small phone
//   the picture above the reply waiting, then .5 s, 1.6 s and 4 s after a guest says yes · the cover on a laptop and a tablet
//   SHARD=0/4 OUT=/tmp/shots node scripts/check/motion.cjs <id …>     (needs scripts/art/serve.cjs on :8790)
const { chromium } = require('playwright-core'), fs = require('fs'), { execFileSync } = require('child_process');
const BASE = process.env.BASE || 'http://localhost:8790', OUT = process.env.OUT || '/tmp/shots'; fs.mkdirSync(OUT, { recursive: true });
const [K, N] = (process.env.SHARD || '0/1').split('/').map(Number), ids = process.argv.slice(2).filter((_, i) => i % N === K), rep = {};
(async () => {
  const b = await chromium.launch({ channel: 'chrome' });
  const run = async id => { const E = rep[id] = [], f = n => `${OUT}/_${id}-${n}.png`, wait = ms => new Promise(r => setTimeout(r, ms)), url = `${BASE}/preview/${id}`; const got = [];
    const page = async (w, h, o = {}) => { const c = await b.newContext({ viewport: { width: w, height: h }, hasTouch: w < 900, isMobile: w < 700, ...o }), p = await c.newPage(); p.on('pageerror', e => E.push('script error: ' + e.message.slice(0, 160))); p.on('response', r => r.status() > 399 && E.push(r.status() + ' ' + r.url().replace(BASE, ''))); return p; };
    const shot = async (p, n, o) => { await p.screenshot({ path: f(n), ...o }); got.push(n); };
    try {
      let p = await page(390, 844); await p.goto(url); const scene = await p.waitForSelector('.env.sc', { timeout: 8000 }).catch(() => 0); await wait(1300); await shot(p, 'a0');
      const cdp = await p.context().newCDPSession(p);
      if (scene) {   // designs with an opening of their own are seen from the open page on
      await p.evaluate(() => document.addEventListener('nyotly:leaving', () => window.__left = performance.now()));
      for (let i = 0; i < 24 && !(await p.$('.env.s-go')); i++) { const t = await p.evaluate(() => { const e = document.querySelector('.env [data-tap]:not(.on)'); if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }); if (t) await p.touchscreen.tap(...t); else { await p.mouse.move(195, 460); await p.mouse.down(); for (let k = 1; k < 9; k++) await p.mouse.move(195, 460 - k * 34); await wait(1700); await p.mouse.up(); await p.locator('.sc-tap').first().press('Enter').catch(() => {}); } await wait(320); }
      let last = null, fr = []; cdp.on('Page.screencastFrame', e => { fr.push([Date.now(), e.data]); cdp.send('Page.screencastFrameAck', { sessionId: e.sessionId }).catch(() => {}); }); await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 80, everyNthFrame: 2 });
      await p.waitForFunction(() => window.__left, null, { timeout: 20000 }); const T = Date.now(); await wait(1900); await cdp.send('Page.stopScreencast');
      const at = (n, ms) => { const x = fr.filter(q => q[0] <= T + ms).pop() || fr[0]; if (x) { fs.writeFileSync(f(n), Buffer.from(x[1], 'base64')); got.push(n); } };
      at('a1', -100); at('a2', 350); at('a3', 700); at('a4', 1100); } else { await p.goto(url + '?open'); await p.waitForSelector('.lv', { timeout: 9000 }).catch(() => {}); await wait(2500); }
      await shot(p, 'b0'); await wait(1200); await shot(p, 'b1');
      const n = await p.evaluate(() => [document.querySelectorAll('.lv').length, [...document.querySelectorAll('.lv>[data-m]')].filter(s => s.getAnimations().length).length, [...document.querySelectorAll('.lv>[data-m]')].length]); E.push(`parts ${n[0]}, moving ${n[1]} of ${n[2]}`);
      // smoothness: how long frames take on a phone with a quarter of this machine's speed
      await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 }); const ft = await p.evaluate(() => new Promise(r => { const t = []; let l = performance.now(); const g = x => { t.push(x - l); l = x; t.length < 90 ? requestAnimationFrame(g) : r(t.sort((a, b) => a - b)); }; requestAnimationFrame(g); })); E.push(`frame ${Math.round(ft[45])} ms, slowest tenth ${Math.round(ft[81])} ms`); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 });
      const act = await p.$('.sec-rsvp .act-rsvp'); if (act) { await act.scrollIntoViewIfNeeded(); await wait(900); await p.evaluate(() => { const a = document.querySelector('.act-rsvp'); scrollTo(0, scrollY + a.getBoundingClientRect().top - 60); }); await wait(700); await shot(p, 'c0'); }
      await p.locator('.rsvp-seal').first().click(); await p.waitForSelector('.sec-rsvp .rsvp-form', { timeout: 5000 }); await wait(700); await shot(p, 'c1');
      await p.locator('.sec-rsvp .rsvp-form input:not([type=radio]):not([type=checkbox])').first().fill('Rahul').catch(() => {}); await p.locator('.sec-rsvp .rsvp-form input[type=radio]').first().check({ force: true }).catch(() => {}); await p.locator('.sec-rsvp .rsvp-form button[type=submit]').click(); await wait(600); await shot(p, 'c2'); await wait(1100); await shot(p, 'c3'); await wait(2600); await shot(p, 'c4'); await p.context().close();
      for (const [n, w, h] of [['d0', 360, 640], ['d1', 1440, 900], ['d2', 768, 1024]]) { p = await page(w, h, { reducedMotion: 'reduce' }); await p.goto(url + '?open'); await p.waitForSelector('.lv', { timeout: 9000 }).catch(() => E.push(w + ': no moving parts')); await p.evaluate(() => document.fonts.ready); await wait(900); if (await p.evaluate(w => document.documentElement.scrollWidth > w + 1, w)) E.push(w + ': page wider than the screen'); await shot(p, n); await p.context().close(); }
    } catch (e) { E.push('stopped: ' + e.message.split('\n')[0]); }
    execFileSync('python3', ['-c', `
import sys
from PIL import Image
o='${OUT}/_${id}-'; R=[[n for n in sys.argv[1:] if n[0] in g] for g in ('ab','cd')]; H=640; rows=[]
for r in R:
  I=[Image.open(o+n+'.png').convert('RGB') for n in r]; I=[i.resize((round(i.width*H/i.height),H),Image.LANCZOS) for i in I]; W=Image.new('RGB',(sum(i.width+8 for i in I) or 8,H),'#ddd'); x=0
  for i in I: W.paste(i,(x,0)); x+=i.width+8
  rows.append(W)
S=Image.new('RGB',(max(r.width for r in rows),H*2+8),'#ddd'); S.paste(rows[0],(0,0)); S.paste(rows[1],(0,H+8)); S.save('${OUT}/${id}-m.jpg',quality=80)`, ...got]); got.forEach(n => fs.rmSync(f(n), { force: true })); };
  let i = 0; await Promise.all([0, 1].map(async () => { while (i < ids.length) await run(ids[i++]); })); await b.close(); fs.writeFileSync(`${OUT}/motion-${K}.json`, JSON.stringify(rep, null, 1)); for (const k in rep) console.log(k, rep[k].join(' · '));
})();
