// The parts of the page below the cover, with their small moving pictures: for each design one picture <id>-p.jpg on a phone, plus notes.
//   SHARD=0/3 OUT=/tmp/shots node scripts/check/parts.cjs <id …|all>     (needs scripts/art/serve.cjs on :8790)
const { chromium } = require('playwright-core'), fs = require('fs'), { execFileSync } = require('child_process');
const BASE = process.env.BASE || 'http://localhost:8790', OUT = process.env.OUT || '/tmp/shots'; fs.mkdirSync(OUT, { recursive: true });
let all = process.argv.slice(2); if (all[0] === 'all') all = fs.readdirSync('public/engine/templates').filter(d => fs.existsSync(`public/engine/templates/${d}/assets/parts.svg`));
const [K, N] = (process.env.SHARD || '0/1').split('/').map(Number), ids = all.filter((_, i) => i % N === K), rep = {}, wait = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const b = await chromium.launch({ channel: 'chrome' });
  const run = async id => { const E = rep[id] = [], c = await b.newContext({ viewport: { width: 360, height: 740 }, hasTouch: true, isMobile: true }), p = await c.newPage(), got = [];
    p.on('pageerror', e => E.push('script error: ' + e.message.slice(0, 160))); p.on('response', r => r.status() > 399 && E.push(r.status() + ' ' + r.url().replace(BASE, '')));
    try {
      await p.goto(`${BASE}/preview/${id}?open`); await p.waitForSelector('.has-pt', { timeout: 9000 }); await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}.music-ctl,.demo-badge{display:none!important}' }); await p.evaluate(() => document.fonts.ready); await wait(500);
      const secs = await p.$$eval('.has-pt', s => s.map(e => e.dataset.section));
      for (const s of secs) {
        await p.evaluate(s => { const e = document.querySelector(`[data-section="${s}"]`); scrollTo(0, scrollY + e.getBoundingClientRect().top - 10); }, s);
        await p.waitForFunction(s => document.querySelector(`[data-section="${s}"] .pt.is-in .lv`), s, { timeout: 6000 }).catch(() => E.push(s + ': the picture did not arrive')); await wait(1900);
        const n = await p.evaluate(s => { const e = document.querySelector(`[data-section="${s}"]`), o = [], P = [...e.querySelectorAll('.pt .lv')], still = P.filter(x => x.querySelector('[data-m]') && !x.querySelector('[data-m]').getAnimations().length).length; if (still) o.push(still + ' piece(s) not moving');
          const T = [], w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const t = w.currentNode; if (!t.data.trim() || !t.parentElement.checkVisibility()) continue; const r = document.createRange(); r.selectNodeContents(t); T.push(...[...r.getClientRects()].map(q => [t.data.trim().slice(0, 20), q])); }
          for (const x of P) { const a = x.getBoundingClientRect(); if (a.width < 24 || a.height < 24) o.push(`piece only ${Math.round(a.width)}x${Math.round(a.height)}`); if (a.left < -1 || a.right > innerWidth + 1) o.push('piece leaves the screen'); for (const [t, q] of T) if (q.left < a.right - 5 && q.right > a.left + 5 && q.top < a.bottom - 5 && q.bottom > a.top + 5) o.push(`"${t}" touches a piece`); }
          const h = e.querySelector('.has-pt-in .sec-title'); if (h) { const l = Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight)); if (l > 3) o.push(`heading runs to ${l} lines`); } if (document.documentElement.scrollWidth > innerWidth + 1) o.push('page wider than the screen'); return [...new Set(o)]; }, s);
        n.forEach(x => E.push(`${s}: ${x}`)); const f = `${OUT}/_${id}-${s}.png`; await p.screenshot({ path: f, clip: { x: 0, y: 0, width: 360, height: 430 } }); got.push(f);
      }
    } catch (e) { E.push('stopped: ' + e.message.split('\n')[0]); }
    await c.close(); if (got.length) execFileSync('python3', ['-c', `
import sys
from PIL import Image
I=[Image.open(f).convert('RGB') for f in sys.argv[2:]]; W=Image.new('RGB',(4*366,430),'#ddd')
for i,x in enumerate(I): W.paste(x,(i*366,0))
W.save(sys.argv[1],quality=78)`, `${OUT}/${id}-p.jpg`, ...got]); got.forEach(f => fs.rmSync(f)); };
  let i = 0; await Promise.all([0, 1, 2].map(async () => { while (i < ids.length) await run(ids[i++]); })); await b.close(); fs.writeFileSync(`${OUT}/parts-${K}.json`, JSON.stringify(rep, null, 1));
})();
