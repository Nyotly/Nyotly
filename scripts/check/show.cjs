// Films a design that directs its own opening and page: <id>-o.jpg the opening being done by hand, moment by moment; <id>-s.jpg the page from
// top to bottom on a phone; <id>-w.jpg small phone, tablet, laptop, less motion, Enter key. Notes: errors, smoothness, words cut off.
//   OUT=/tmp/shots node scripts/check/show.cjs <id …>     (needs scripts/art/serve.cjs on :8790)
const { chromium } = require('playwright-core'), fs = require('fs'), { execFileSync } = require('child_process');
const BASE = process.env.BASE || 'http://localhost:8790', OUT = process.env.OUT || '/tmp/shots'; fs.mkdirSync(OUT, { recursive: true });
const [K, N] = (process.env.SHARD || '0/1').split('/').map(Number), ids = process.argv.slice(2).filter((_, i) => i % N === K), rep = {}, wait = ms => new Promise(r => setTimeout(r, ms));
const line = (a, b, n) => Array.from({ length: n }, (_, i) => [a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n]);
const circle = (cx, cy, r, turns, n) => Array.from({ length: n }, (_, i) => { const a = -1.57 + turns * 6.283 * (i + 1) / n; return [cx + Math.cos(a) * r, cy + Math.sin(a) * r]; });
// the act, as a finger does it: [start, points, ms between points]
const ROADTO = [[67,784],[77,771],[93,761],[114,753],[139,747],[166,742],[195,737],[224,732],[252,726],[278,718],[300,709],[317,697],[329,681],[334,662],[331,643],[321,629],[304,619],[283,612],[258,607],[231,604],[202,602],[174,600],[146,597],[120,593],[98,587],[80,578],[68,565],[62,548],[64,531],[74,518],[89,510],[109,504],[133,501],[159,499],[186,498],[214,497],[241,495],[266,492],[287,486],[304,478],[315,465],[320,448],[318,428],[312,414],[302,403],[290,397],[275,392],[259,388],[244,385],[229,380],[216,373],[205,364],[198,349],[195,330]];
const ACT = { '25th-birthday-001': [[90, 660], [...line([90, 660], [330, 640], 9), ...line([330, 640], [100, 655], 9), ...line([100, 655], [350, 640], 9)], 14],
  'make-a-wish-birthday-001': [[14, 440], line([14, 440], [380, 440], 26), 14],
  'dehleez-housewarming-001': [[155, 620], [...line([155, 620], [70, 560], 12), { lift: [235, 620] }, ...line([235, 620], [320, 560], 12)], 18],
  'pushpanjali-puja-001': [[70, 620], [...line([70, 620], [330, 622], 26), ...line([330, 622], [70, 674], 26), ...line([70, 674], [330, 724], 26)], 18],
  'kangan-baby-001': [[40, 390], [...line([40, 390], [350, 390], 40)], 18],
  'media-launch-001': [[195, 565], circle(195, 640, 75, 4.6, 190), 14],
  'royal-mirror-garden-wedding-001': [[195, 422], [[195, 422]], 16],
  'mandap-wedding-001': [[195, 480], [...line([195, 480], [40, 430], 22), ...line([40, 430], [350, 470], 34)], 22],
  'game-night-001': [[195, 660], line([195, 660], [230, 430], 8), 16],
  'first-birthday-001': [[195, 640], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].flatMap(i => line([i % 2 ? 120 : 270, 640], [i % 2 ? 270 : 120, 640], 7)), 20],
  'book-launch-001': [[195, 580], Array.from({ length: 11 }, (_, i) => ({ lift: [60 + (i * 97) % 270, 560 + (i % 3) * 48] })), 60],
  'karwa-chauth-001': [[230, 320], [...line([230, 320], [90, 380], 20), ...Array(90).fill([90, 380])], 26],
  'alumni-reunion-001': [[110, 470], [...line([110, 470], [280, 620], 20), ...line([280, 620], [110, 640], 20), ...line([110, 640], [290, 500], 20)], 16],
  'parent-orientation-001': [[64, 790], ROADTO, 26],
  'conference-001': [[195, 250], line([195, 250], [195, 520], 34), 18],
  'khilona-baby-001': [[250, 600], line([250, 600], [375, 560], 26), 20],
  'eid-al-fitr-001': [[200, 600], [...line([200, 600], [180, 500], 14), ...line([180, 500], [385, 420], 24), ...line([385, 420], [379, 410], 36)], 24],
  'pool-party-001': [[230, 420], line([230, 420], [230, 620], 24), 18],
  'diwali-001': [[195, 390], line([195, 390], [55, 742], 26), 18],
  'holi-001': [[70, 330], [...line([70, 330], [330, 340], 20), ...line([330, 340], [60, 430], 20), ...line([60, 430], [330, 500], 20), ...line([330, 500], [70, 560], 20)], 24],
  'reception-001': [[195, 720], line([195, 720], [195, 470], 60), 24],
  '30th-birthday-001': [[350, 250], [0, 1, 2].flatMap(() => [...line([350, 250], [345, 400], 14), ...line([345, 400], [350, 250], 10), ...Array(12).fill([350, 250])]), 18],
  'nikah-001': [[60, 260], [320, 300, 340, 380, 420, 460, 500, 540, 580].flatMap((y, i) => line(i % 2 ? [350, y] : [40, y], i % 2 ? [40, y + 30] : [350, y + 30], 14)), 16],
  'renovated-home-celebration-001': [[40, 470], line([40, 470], [385, 470], 60), 24], 'diya-aarti-puja-001': [[195, 330], circle(195, 450, 118, 3.4, 150), 18],
  'moon-cradle-baby-001': [[195, 470], [0, 1, 2, 3, 4, 5].flatMap(i => line([195 + (i % 2 ? -95 : 95) * (i ? 1 : 0), 470], [195 + (i % 2 ? 95 : -95), 470], 22)), 18] };
const sheet = (out, files, h, cols) => { execFileSync('python3', ['-c', `
import sys
from PIL import Image
o,h,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[Image.open(f).convert('RGB') for f in sys.argv[4:]]; I=[i.resize((round(i.width*h/i.height),h),Image.LANCZOS) for i in I]
R=[I[k:k+c] for k in range(0,len(I),c)]; S=Image.new('RGB',(max(sum(i.width+8 for i in r) for r in R),len(R)*(h+8)),'#ddd')
for y,r in enumerate(R):
  x=0
  for i in r: S.paste(i,(x,y*(h+8))); x+=i.width+8
S.save(o,quality=80)`, out, String(h), String(cols), ...files]); files.forEach(f => fs.rmSync(f, { force: true })); };
(async () => {
  const b = await chromium.launch({ channel: 'chrome' });
  const run = async id => { const E = rep[id] = [], F = n => `${OUT}/_${id}-${n}`, url = `${BASE}/preview/${id}`;
    const open = async (w, h, o = {}) => { const c = await b.newContext({ viewport: { width: w, height: h }, hasTouch: w < 900, isMobile: w < 700, ...o }), p = await c.newPage(); p.on('pageerror', e => E.push('script error: ' + e.message.slice(0, 200))); p.on('console', m => m.type() === 'error' && E.push('console: ' + m.text().slice(0, 140))); p.on('response', r => r.status() > 399 && E.push(r.status() + ' ' + r.url().replace(BASE, ''))); return p; };
    try {
      let p = await open(390, 844); await p.goto(url); await p.waitForSelector('.env', { timeout: 9000 }); await p.evaluate(() => document.fonts.ready); await wait(1400);
      const cdp = await p.context().newCDPSession(p), fr = []; cdp.on('Page.screencastFrame', e => { fr.push([Date.now(), e.data]); cdp.send('Page.screencastFrameAck', { sessionId: e.sessionId }).catch(() => {}); }); await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 80, everyNthFrame: 1 }); await wait(300);
      const [s, pts, gap] = ACT[id] || [[195, 500], line([195, 500], [195, 250], 20), 16]; const T0 = Date.now(); await p.mouse.move(...s); await p.mouse.down(); for (const q of pts) { if (q.lift) { await p.mouse.up(); await wait(700); await p.mouse.move(...q.lift); await p.mouse.down(); continue; } await p.mouse.move(...q); await wait(gap); } await p.mouse.up(); const T1 = Date.now();
      const left = await p.waitForFunction(() => document.querySelector('.env.is-leaving') || !document.querySelector('.env'), null, { timeout: 15000 }).then(() => Date.now(), () => 0); if (!left) E.push('the act did not open the invitation'); await wait(2600); await cdp.send('Page.stopScreencast');
      const at = t => (fr.filter(q => q[0] <= t).pop() || fr[0])[1], end = left || Date.now(), L = [T0 - 50, T0 + (T1 - T0) * .3, T0 + (T1 - T0) * .75, T1 + 250, T1 + (end - T1) * .35, T1 + (end - T1) * .7, end - 60, end + 350, end + 750, end + 1150, end + 2400];
      const of = L.map((t, i) => { const f = F(`o${i}.jpg`); fs.writeFileSync(f, Buffer.from(at(t), 'base64')); return f; }); E.push(`opening ${((end - T0) / 1000).toFixed(1)} s`); sheet(`${OUT}/${id}-o.jpg`, of, 620, 11);
      // the page: stop at every part, twice where it moves
      await p.evaluate(() => document.querySelector('.env')?.remove()); await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}.demo-badge{display:none!important}' }); const H = await p.evaluate(() => document.documentElement.scrollHeight), sf = []; const stops = Math.max(17, Math.min(44, Math.ceil(H / 640)));
      for (let i = 0; i < stops; i++) { const y = (H - 844) * i / (stops - 1); for (let k = 1; k <= 6; k++) { await p.evaluate(v => scrollTo(0, v), Math.max(0, y - (6 - k) * 60)); await wait(28); } await wait(i ? 650 : 1500); const f = F(`s${i}.png`); await p.screenshot({ path: f }); sf.push(f); }
      sheet(`${OUT}/${id}-s.jpg`, sf, 700, 9);
      await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 }); const ft = await p.evaluate(() => new Promise(r => { const t = []; let l = performance.now(), y = 0; const g = x => { t.push(x - l); l = x; scrollTo(0, y += 26); t.length < 150 ? requestAnimationFrame(g) : r(t.sort((a, b) => a - b)); }; scrollTo(0, 0); requestAnimationFrame(g); })); E.push(`scrolling on a slow phone: frame ${Math.round(ft[75])} ms, slowest tenth ${Math.round(ft[135])} ms`); await p.context().close();
      const wf = []; const snap = async (w, h, n, o, go) => { p = await open(w, h, o); await p.goto(url + (go ? '' : '?open')); await p.waitForSelector('.sec-cover', { state: 'attached' }); await p.evaluate(() => document.fonts.ready); await wait(1600); if (go) await go(p); if (await p.evaluate(w => document.documentElement.scrollWidth > w + 1, w)) { const who = await p.evaluate(() => [...document.querySelectorAll('.inv *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1).slice(0, 4).map(e => e.className?.baseVal ?? e.className)); E.push(w + ': page wider than the screen ' + who); } const f = F(n + '.png'); await p.screenshot({ path: f }); wf.push(f); await p.context().close(); };
      const down = f => async p => { await p.evaluate(f => { document.documentElement.style.scrollBehavior = 'auto'; scrollTo(0, (document.documentElement.scrollHeight - innerHeight) * f); }, f); await wait(1200); };
      await snap(360, 640, 'w0', {}, async () => {}); await snap(360, 640, 'w1', {}); await snap(1440, 900, 'w2', {}, async () => {}); await snap(1440, 900, 'w3', {});
      for (const [n, f] of [['w4', .3], ['w5', .62]]) { p = await open(1440, 900); await p.goto(url + '?open'); await wait(1500); await down(f)(p); const x = F(n + '.png'); await p.screenshot({ path: x }); wf.push(x); await p.context().close(); }
      await snap(768, 1024, 'w6', {}); await snap(390, 844, 'w7', { reducedMotion: 'reduce' }, async p => { await p.locator('.ow-go').press('Enter').catch(() => {}); await wait(900); });
      p = await open(390, 844); await p.goto(url); await wait(1500); await p.keyboard.press('Enter'); if (!await p.waitForFunction(() => !document.querySelector('.env'), null, { timeout: 14000 }).catch(() => 0)) E.push('Enter does not open it'); await p.context().close(); p = await open(390, 844); await p.goto(url); await wait(1500); await p.keyboard.press('Escape'); await wait(900); if (await p.$('.env')) E.push('Escape does not close it'); await p.context().close();
      // a guest says yes; then touches the last part three times
      p = await open(390, 844); await p.goto(url + '?open'); await wait(1200); await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}' }); const seal = p.locator('.rsvp-seal').first(); await seal.scrollIntoViewIfNeeded(); await wait(1500); await seal.tap(); await p.waitForSelector('.rsvp-form', { state: 'visible' }); await p.locator('.rsvp-form input[name=name]').fill('Rahul').catch(() => {}); await p.locator('.rsvp-form .opt').first().tap(); await wait(1500); let g = F('w8.png'); await p.screenshot({ path: g }); wf.push(g); await p.locator('.rsvp-form button[type=submit]').tap(); await wait(2600); if (await p.$('.rsvp-thanks')) { const t = await p.evaluate(() => Math.round(document.querySelector('.rsvp-thanks').getBoundingClientRect().top)); if (t < 0 || t > 760) E.push('the thank-you is out of sight after a reply: ' + t); }; g = F('w9.png'); await p.screenshot({ path: g }); wf.push(g);
      await p.evaluate(() => { const c = document.querySelector('.sec-closing'); scrollTo(0, scrollY + c.getBoundingClientRect().top - 40); }); await wait(1800); for (const [x, y] of [[70, 300], [330, 420], [195, 190], [60, 560]]) { await p.touchscreen.tap(x, y); await wait(160); } await wait(200); g = F('wa.png'); await p.screenshot({ path: g }); wf.push(g); await p.context().close();
      sheet(`${OUT}/${id}-w.jpg`, wf, 560, 8);
    } catch (e) { E.push('stopped: ' + e.message.split('\n')[0]); } };
  // the wedding kit: every part a guest can touch is touched, and what changed is read back
  const kit = async id => { const E = rep[id], F = n => `${OUT}/_${id}-k${n}.png`, c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p = await c.newPage(), out = []; p.on('pageerror', e => E.push('script error: ' + e.message.slice(0, 200)));
    await p.goto(`${BASE}/preview/${id}?open`); await wait(1500); if (!await p.$('.wk')) return c.close(); await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}.demo-badge{display:none!important}' }); let n = 0;
    const step = async (what, sel, act, read, same) => { try { const l = p.locator(sel).first(); if (!await l.count()) { E.push(`${what}: not on the page`); return; } await p.evaluate(s => { const r = document.querySelector(s).getBoundingClientRect(); scrollBy(0, r.top + r.height / 2 - innerHeight / 2); }, sel); await wait(900); const A = await p.evaluate(read); await act(l); await wait(1300); const B = await p.evaluate(read); if ((A === B) !== !!same) E.push(`${what}: nothing changed (${String(A).slice(0, 60)})`); else E.push(`${what} ok`); const f = F(String(n++).padStart(2, '0')); await p.screenshot({ path: f }); out.push(f); } catch (e) { E.push(`${what}: ${e.message.split('\n')[0].slice(0, 160)}`); } };
    const txt = s => `document.querySelector('${s}')?.textContent`, drag = (dx, dy = 0) => async l => { const r = await l.boundingBox(), x = r.x + r.width * (dx < 0 ? .8 : .2), y = r.y + r.height * .3; const hit = await p.evaluate(([a, b]) => { const e = document.elementFromPoint(a, b); return `${e?.tagName}.${e?.className} in ${e?.closest('section')?.className}`; }, [x, y]); if (dy) E.push(`starts on ${hit} at ${Math.round(x)},${Math.round(y)}`); await p.mouse.move(x, y); await p.mouse.down(); for (let i = 1; i <= 12; i++) { await p.mouse.move(x + dx * i / 12, y + dy * i / 12); await wait(16); } await p.mouse.up(); }, tap = l => l.tap({ force: true });
    await step('turning card', '.wk-card', tap, "document.querySelector('.wk-card').className + document.querySelector('.wk-card').getAttribute('aria-pressed')"); await step('book by button', '.wk-book', async () => p.locator('.wk-book button[aria-label*="ext"]').first().tap(), "document.querySelector('.wk-book').textContent.match(/\\d+ of \\d+/)[0]"); await step('book by swipe', '.wk-book', drag(-260), "document.querySelector('.wk-book').textContent.match(/\\d+ of \\d+/)[0]");
    await step('wheel by tap', '.wk-wheel', async () => p.locator('.wk-wh-item').nth(1).tap({ force: true }), txt('.wk-stage h3')); await step('wheel by turning', '.wk-wheel', drag(150, 170), txt('.wk-stage h3')); await step('function details', '.wk-stage', async () => {}, '1', true); await step('timeline', '.wk-timeline', async () => p.locator('.wk-timeline button').first().tap(), txt('.wk-stage h3'));
    await step('dress guide', '.wk-dress', async () => { await p.locator('.wk-seg').nth(1).tap(); await p.locator('.wk-dress .wk-chip').nth(2).tap(); }, txt('.wk-dr-say')); await step('clock', '.wk-clock', async () => {}, txt('.wk-ck-grid')); await step('journey stop', '.wk-journey', async () => p.locator('.wk-jr-stop').first().tap(), txt('.wk-jr-sheet')); E.push('journey links ' + await p.evaluate(() => [...document.querySelectorAll('.wk-jr-sheet a')].map(a => a.href.slice(0, 70)).join(' ')));
    await step('photo wall', '.wk-wall', async () => p.locator('.wk-pol').first().tap(), "!!document.querySelector('.wk-lb[open]')"); await p.locator('.wk-lb button[aria-label="Next photo"]').tap().catch(() => E.push('next photo missing')); await p.keyboard.press('Escape'); await wait(300); await step('navigation', '.sec-couple', async () => p.locator('.wk-nav-a').last().tap(), 'Math.round(scrollY/400)');
    sheet(`${OUT}/${id}-k.jpg`, out, 700, 7); await c.close(); };
  let i = 0; await Promise.all([0, 1].map(async () => { while (i < ids.length) { const id = ids[i++]; await run(id); await kit(id).catch(e => rep[id].push('kit: ' + e.message.slice(0, 160))); } })); await b.close(); fs.writeFileSync(`${OUT}/show-${K}.json`, JSON.stringify(rep, null, 1)); for (const k in rep) console.log(k, rep[k].join(' · '));
})();
