// Photographs designs in a real browser at phone, tablet and laptop sizes and checks each page (used by .github/workflows/design-check.yml).
//   node scripts/art/shots.cjs <id …|all>   BASE=http://localhost:8790  OUT=/tmp/shots  J=4
// Writes <id>-a.jpg (opening before and after, first screens at 360, 390, 430), <id>-b.jpg (the whole phone page in columns),
// <id>-c.jpg (tablet and laptop) and report-<shard>.json. Checks: opens by touch, sideways scroll at five widths, page errors, missing files,
// broken pictures, contrast (axe), text over the edge, the reply form, and reduced motion.
const { chromium } = require('playwright-core'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const BASE = process.env.BASE || 'http://localhost:8790', OUT = process.env.OUT || '/tmp/shots', J = +(process.env.J || 4); fs.mkdirSync(OUT, { recursive: true });
const TPL = path.join(__dirname, '../../public/engine/templates'), wait = ms => new Promise(r => setTimeout(r, ms)), AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
let ids = process.argv.slice(2); if (ids[0] === 'all') ids = fs.readdirSync(TPL).filter(d => fs.existsSync(`${TPL}/${d}/config.js`));
const [K, N] = (process.env.SHARD || '0/1').split('/').map(Number); ids = ids.filter((_, i) => i % N === K); // SHARD=0/5: this machine's share
(async () => {
  const b = await chromium.launch({ channel: 'chrome' }), report = {};
  const one = async id => {
    const E = [], url = `${BASE}/preview/${id}`, tmp = n => `${OUT}/_${id}-${n}.png`;
    const page = async (w, h, o = {}) => { const c = await b.newContext({ viewport: { width: w, height: h }, hasTouch: w < 900, isMobile: w < 700, ...o }), p = await c.newPage(); p.on('pageerror', e => E.push('error: ' + e.message)); p.on('response', r => { if (r.status() >= 400 && r.url().startsWith(BASE) && !/partials|favicon|\/api\//.test(r.url())) E.push(`missing: ${r.url().replace(BASE, '')}`); }); return p; };
    const overflow = async (p, w) => { const o = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (o > 1) E.push(`sideways scroll at ${w}: ${o}px`);
      const t = await p.evaluate(() => [...document.querySelectorAll('.inv :is(h1,h2,h3,p,b,a,button) ')].filter(e => { const r = e.getBoundingClientRect(); return r.width > 1 && e.textContent.trim() && (r.left < -1 || r.right > innerWidth + 1); }).slice(0, 3).map(e => e.className || e.tagName)); if (t.length) E.push(`text over the edge at ${w}: ${t.join(', ')}`); };
    const showAll = p => p.evaluate(async () => { document.documentElement.classList.remove('js-reveal'); for (let y = 0; y < document.body.scrollHeight; y += 600) { scrollTo(0, y); await new Promise(r => setTimeout(r, 30)); } scrollTo(0, 0); });
    try {
      let p = await page(390, 844); await p.goto(url); await p.waitForSelector('.env', { timeout: 12000 }).catch(() => E.push('opening did not appear')); await wait(1500); await p.screenshot({ path: tmp(1) });
      for (let i = 0; i < 24 && await p.$('.env') && !(await p.$('.env[class*="s-"]') && !(await p.$('.env [data-tap]:not(.on)'))); i++) { const t = await p.evaluate(() => { const e = document.querySelector('.env [data-tap]:not(.on)'); if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }); if (t) await p.touchscreen.tap(...t); else { await p.mouse.move(195, 430); await p.mouse.down(); await wait(i % 2 ? 1700 : 60); await p.mouse.up(); await p.keyboard.press('Enter'); } await wait(200); }
      await wait(3400); await p.screenshot({ path: tmp(2) }); if (!(await p.waitForSelector('.env', { state: 'detached', timeout: 14000 }).then(() => 1, () => 0))) E.push('opening does not leave by itself in the test'); await p.context().close();
      // Skip opens quietly, and the player on the page can still start the music
      p = await page(390, 844); await p.addInitScript(() => { window.__plays = 0; const f = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { window.__plays++; return f.call(this); }; }); await p.goto(url);
      const sk = p.locator('.env button', { hasText: 'Skip' }).first(); if (await sk.waitFor({ timeout: 12000 }).then(() => 1, () => 0)) { await sk.click(); await p.waitForSelector('.env', { state: 'detached', timeout: 6000 }).catch(() => E.push('Skip does not close the opening')); await wait(500);
        if (await p.evaluate(() => window.__plays)) E.push('Skip starts the music'); const pl = await p.$('.music-ctl [aria-label="Play music"]'); if (pl) { await pl.click(); await wait(400); if (!(await p.evaluate(() => window.__plays))) E.push('the player does not start the music after Skip'); } else E.push('no play button after Skip'); }
      await p.context().close();
      for (const [n, w, h] of [[3, 360, 640], [4, 390, 844], [5, 430, 932], [7, 768, 1024], [8, 1440, 900]]) {
        p = await page(w, h, { reducedMotion: 'reduce' }); await p.goto(url + '?open'); await p.waitForSelector('.inv', { timeout: 12000 }); await p.evaluate(() => document.fonts.ready); await wait(900); await overflow(p, w); await p.screenshot({ path: tmp(n) });
        if (w === 390) { await showAll(p); await p.evaluate(() => document.querySelectorAll('.music-ctl,.demo-badge,iframe').forEach(e => e.style.visibility = 'hidden')); await wait(300); await p.screenshot({ path: tmp(6), fullPage: true });
          // words whose colour is close to the picture behind them (axe can't judge words over gradients and art)
          const words = await p.evaluate(() => { const T = [], w = document.createTreeWalker(document.querySelector('#app'), NodeFilter.SHOW_TEXT); while (w.nextNode()) { const n = w.currentNode, e = n.parentElement; if (!n.data.trim() || !e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) continue; const c = getComputedStyle(e), r = document.createRange(); r.selectNodeContents(n); const b = r.getClientRects()[0]; if (!b || b.width < 4 || b.height < 6) continue; T.push([n.data.trim().slice(0, 24), c.webkitTextFillColor, b.x + scrollX, b.y + scrollY, b.width, b.height]); } return T; });
          fs.writeFileSync(`${OUT}/_${id}.json`, JSON.stringify(words));
          const low = execFileSync('python3', ['-c', `
import json,re
from PIL import Image
f=Image.open('${tmp(6)}').convert('RGB'); L=lambda c:sum(k*((v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4) for k,v in zip((.2126,.7152,.0722),c))
for t,c,x,y,w,h in json.load(open('${OUT}/_${id}.json')):
  m=[float(v) for v in re.findall(r'[\\d.]+',c)]
  if len(m)<3 or (len(m)>3 and m[3]<.5) or not c.startswith('rgb'): continue
  if x>f.width-4 or x+w<4 or y>f.height-4 or y+h<4: continue
  k=f.crop((int(max(0,x)),int(y),int(min(f.width,x+w)),int(y+h)))
  if k.width<4 or k.height<4: continue
  px=sorted(k.getdata(),key=L); g=[max(L(q),L(m[:3]))+.05 for q in (px[len(px)//2],)]; o=[min(L(q),L(m[:3]))+.05 for q in (px[len(px)//2],)]
  r=g[0]/o[0]
  if r<2.5: print(f'{t} = {r:.1f}')`]).toString().trim(); fs.rmSync(`${OUT}/_${id}.json`); if (low) E.push('hard to read: ' + low.split('\n').slice(0, 8).join(' | '));
          const broken = await p.evaluate(() => [...document.querySelectorAll('#app img')].filter(i => i.complete && !i.naturalWidth).map(i => i.src)); broken.forEach(x => E.push('broken picture ' + x));
          await p.addScriptTag({ content: AXE }); const v = await p.evaluate(() => axe.run(document, { runOnly: ['color-contrast', 'button-name', 'link-name', 'image-alt'], resultTypes: ['violations'] }).then(r => r.violations.map(v => `${v.id}: ${v.nodes.slice(0, 5).map(n => n.target.join(' ') + (n.any[0]?.data?.contrastRatio ? ` ${n.any[0].data.fgColor}/${n.any[0].data.bgColor}=${n.any[0].data.contrastRatio}` : '')).join(' | ')}`))); v.forEach(x => E.push('axe ' + x));
          const seal = await p.$('.rsvp-seal'); if (seal) { await seal.click(); if (!(await p.waitForSelector('.rsvp-form', { timeout: 4000 }).catch(() => 0))) E.push('reply form does not open'); } else E.push('no reply seal'); }
        if (w === 1440) { await showAll(p); await p.evaluate(() => document.querySelectorAll('.music-ctl,.demo-badge,iframe').forEach(e => e.style.visibility = 'hidden')); await p.screenshot({ path: tmp(9), fullPage: true }); }
        await p.context().close();
      }
    } catch (e) { E.push('test stopped: ' + e.message.split('\n')[0]); }
    try { execFileSync('python3', ['-c', `
import os
from PIL import Image
o='${OUT}/_${id}-'; op=lambda n: Image.open(f'{o}{n}.png').convert('RGB') if os.path.exists(f'{o}{n}.png') else Image.new('RGB',(390,844))
def row(ns,h,out,q=80):
  I=[op(n) for n in ns]; I=[i.resize((round(i.width*h/i.height),h),Image.LANCZOS) for i in I]; W=Image.new('RGB',(sum(i.width+8 for i in I),h),'#ddd'); x=0
  for i in I: W.paste(i,(x,0)); x+=i.width+8
  W.save(f'${OUT}/${id}-'+out+'.jpg',quality=q)
row((1,2,3,4,5),760,'a')
def cols(n,w,ch,k,out):
  f=op(n); f=f.resize((w,round(f.height*w/f.width)),Image.LANCZOS); c=min(k,-(-f.height//ch)); W=Image.new('RGB',(c*(w+8),ch),'#ddd')
  for j in range(c): W.paste(f.crop((0,j*ch,w,min(f.height,(j+1)*ch))),(j*(w+8),0))
  W.save(f'${OUT}/${id}-'+out+'.jpg',quality=78)
cols(6,300,1000,8,'b'); cols(9,560,1000,4,'d'); row((7,8),700,'c')
for n in range(1,10):
  if os.path.exists(f'{o}{n}.png'): os.remove(f'{o}{n}.png')`]); } catch (e) { E.push('sheet failed: ' + e.message.slice(0, 200)); }
    report[id] = [...new Set(E)]; fs.writeFileSync(`${OUT}/report-${K}.json`, JSON.stringify(report, null, 1)); console.log(`${report[id].length ? 'FIX ' : 'PASS'} ${id}${report[id].map(x => '\n     · ' + x.slice(0, 400)).join('')}`);
  };
  let i = 0; await Promise.all(Array.from({ length: Math.min(J, ids.length) }, async () => { while (i < ids.length) await one(ids[i++]); })); await b.close();
  console.log(`${ids.length} designs, ${Object.values(report).filter(r => r.length).length} with notes`);
})();
