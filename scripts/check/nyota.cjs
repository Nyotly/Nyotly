// Nyota Wedding: every part, on a phone and a laptop, for both cards and one family's. OUT=/tmp/shots node scripts/check/nyota.cjs
const { chromium } = require('playwright-core'), fs = require('fs'), { execFileSync } = require('child_process');
const BASE = process.env.BASE || 'http://localhost:8790', OUT = process.env.OUT || '/tmp/shots', wait = ms => new Promise(r => setTimeout(r, ms)), rep = []; fs.mkdirSync(OUT, { recursive: true });
const sheet = (name, files, h, cols) => { if (!files.length) return; execFileSync('python3', ['-c', `
import sys
from PIL import Image
o,h,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[Image.open(f).convert('RGB') for f in sys.argv[4:]]; I=[i.resize((round(i.width*h/i.height),h),Image.LANCZOS) for i in I]
R=[I[k:k+c] for k in range(0,len(I),c)]; S=Image.new('RGB',(max(sum(i.width+8 for i in r) for r in R),len(R)*(h+8)),'#ddd')
for y,r in enumerate(R):
  x=0
  for i in r: S.paste(i,(x,y*(h+8))); x+=i.width+8
S.save(o,quality=84)`, `${OUT}/${name}.jpg`, String(h), String(cols), ...files]); files.forEach(f => fs.rmSync(f, { force: true })); };
(async () => {
  const b = await chromium.launch({ channel: 'chrome' }); let n = 0;
  const open = async (w, h, q, o = {}) => { const c = await b.newContext({ viewport: { width: w, height: h }, hasTouch: w < 900, isMobile: w < 700, ...o }), p = await c.newPage(); p.on('pageerror', e => rep.push('script error: ' + e.message.slice(0, 200))); p.on('response', r => r.status() > 399 && rep.push(r.status() + ' ' + r.url()));
    await p.goto(`${BASE}/preview/nyota-wedding-001?open${q}`); await p.waitForSelector('.rw-app', { timeout: 15000 }); await p.evaluate(() => document.fonts.ready); await wait(2600); return p; };
  const shot = async (p, el) => { const f = `${OUT}/_${n++}.png`; await p.screenshot({ path: f }); return f; };
  const to = async (p, sel, frac = .1) => { const y = await p.evaluate(([s, k]) => { const e = document.querySelector(s); return e ? e.getBoundingClientRect().top + scrollY - innerHeight * k : null; }, [sel, frac]); if (y == null) { rep.push('missing ' + sel); return; } for (let k = 8; k >= 0; k--) { await p.evaluate(v => scrollTo({ top: v, behavior: 'instant' }), y - k * 70); await wait(30); } await wait(900); };
  const wide = async p => { const w = await p.evaluate(() => [document.documentElement.scrollWidth, innerWidth]); if (w[0] > w[1] + 1) rep.push(`page is wider than the screen: ${w}`); };
  for (const [name, w, h, q] of [['phone', 390, 844, ''], ['laptop', 1366, 768, ''], ['groom', 390, 844, '&from=groom'], ['small', 360, 640, '&from=bride']]) {
    const p = await open(w, h, q), F = [], wideCols = w > 900 ? 4 : 9, part = name === 'phone' || name === 'laptop'; await wide(p); F.push(await shot(p));
    await to(p, '.rw-person'); if (part) F.push(await shot(p)); await to(p, '.rw-little', .2); F.push(await shot(p));
    await p.click('.rw-lt-bowl'); await wait(350); F.push(await shot(p)); await p.click('.rw-lt-bowl'); await wait(1500); await p.click('.rw-lt-all'); await wait(1100); F.push(await shot(p)); await to(p, '.rw-story-tog', .3); await wait(1800); F.push(await shot(p));
    if (part) { await to(p, '.rw-roadw', .1); F.push(await shot(p)); await to(p, '.rw-stop:last-child', .45); F.push(await shot(p)); }
    rep.push(name + ' directions: ' + (await p.$$eval('.rw-stop-g', a => a.map(x => decodeURIComponent(x.href.split('destination=')[1])))).join(' | '));
    sheet(`${name}-home`, F, w > 900 ? 520 : 760, wideCols);
    await p.evaluate(() => { location.hash = '#rw-events'; }); await wait(1300); const G = [await shot(p)], ids = await p.$$eval('.rw-ut', l => l.map(x => x.id)); await wide(p);
    for (const id of ids) { await to(p, '#' + id, .1); G.push(await shot(p)); const tall = await p.$eval('#' + id, e => e.offsetHeight); if (w < 900 && part) { await to(p, `#${id} .rw-ut-b`, .12); G.push(await shot(p)); }
      const kids = await p.$$eval(`#${id} .rw-ut-b, #${id} .rw-ut-n, #${id} .rw-ut-do, #${id} .rw-btn`, l => l.filter(e => { const r = e.getBoundingClientRect(); return r.left < -1 || r.right > innerWidth + 1; }).map(e => e.className)); if (kids.length) rep.push(`${name} ${id}: off the side: ${kids}`); rep.push(`${name} ${id} ${tall}px`); }
    if (part) { for (const [s, k] of [['.rw-ut-haldi .rw-ut-do', 1], ['.rw-ut-music .rw-ut-do', 1], ['.rw-ut-dhol .rw-ut-do', 1], ['.rw-ut-garland .rw-ut-do', 7]]) { await to(p, s, .86); for (let i = 0; i < k; i++) { await p.click(s); await wait(i === 2 ? 900 : 260); if (i === 2) G.push(await shot(p)); } await wait(500); G.push(await shot(p)); }
      await p.click('.rw-side:nth-child(2)'); await wait(500); rep.push('one side shows ' + await p.$$eval('.rw-ut:not([hidden])', l => l.length)); await p.evaluate(() => scrollTo(0, 0)); await wait(500); G.push(await shot(p)); }
    sheet(`${name}-events`, G, w > 900 ? 520 : 760, wideCols); await p.context().close(); }
  { const p = await open(390, 844, '', { reducedMotion: 'reduce' }); await p.evaluate(() => { location.hash = '#rw-events'; }); await wait(900); const f = []; for (const i of [1, 3, 5, 6]) { await to(p, '#rw-event-' + i, .1); f.push(await shot(p)); } await p.evaluate(() => { location.hash = '#rw-story'; }); await wait(700); await to(p, '.rw-little', .1); f.push(await shot(p)); sheet('calm', f, 760, 9); }
  await b.close(); fs.writeFileSync(`${OUT}/show-0.json`, JSON.stringify(rep, null, 1)); console.log(rep.join('\n'));
})().catch(e => { console.error(e); fs.writeFileSync(`${OUT}/show-0.json`, JSON.stringify([...rep, String(e)], null, 1)); process.exit(1); });
