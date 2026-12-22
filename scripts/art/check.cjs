// Tests a kit design in a real browser and makes one picture sheet to look at.
//   node scripts/art/check.cjs <id …>          (starts from http://localhost:8790, see serve.cjs; BASE=… for another site)
// Checks: opens by touch, by keyboard and with reduced motion; no name before opening; page errors; missing files; sideways
// scroll at 360/390/1440; contrast and other accessibility rules (axe); empty or placeholder text. Sheet: $OUT/<id>.png
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const BASE = process.env.BASE || 'http://localhost:8790', OUT = process.env.OUT || '/tmp/sheets'; fs.mkdirSync(OUT, { recursive: true });
const AXE = [process.env.AXE, '/tmp/axe/node_modules/axe-core/axe.min.js', path.join(__dirname, '../../node_modules/axe-core/axe.min.js')].find(f => f && fs.existsSync(f));
if (!AXE) console.log('WARNING: axe not found, contrast is NOT checked (set AXE=…/axe.min.js)');
const wait = ms => new Promise(r => setTimeout(r, ms));
async function act(p) {
  const a = await p.getAttribute('.sc', 'data-act'); const vp = p.viewportSize(), cx = vp.width / 2, cy = vp.height / 2;
  if (a === 'each') { for (let i = 0; i < 30 && !(await p.$('.sc.s-go')); i++) { const b = await p.evaluate(() => { const e = [...document.querySelectorAll('.sc [data-tap]:not(.on)')][0]; if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }); if (b) await p.mouse.click(...b); await wait(b ? 160 : 250); } }
  else if (a === 'hold') { await p.mouse.move(cx, cy); await p.mouse.down(); for (let i = 0; i < 40 && !(await p.$('.sc.s-go')); i++) await wait(100); await p.mouse.up(); }
  else if (a === 'pull') { const g = await p.evaluate(() => import(`/engine/templates/${document.body.dataset.theme}/config.js`).then(m => ({ axis: 'y', by: 200, dir: 1, ...m.default.opening.pull }))); const d = g.by * g.dir * 1.1; let x = g.axis === 'x' ? (d > 0 ? 30 : vp.width - 30) : cx, y = g.axis === 'y' ? (d > 0 ? cy - d / 2 : cy - d / 2) : cy; await p.mouse.move(x, y); await p.mouse.down(); for (let i = 1; i <= 12; i++) { await p.mouse.move(x + (g.axis === 'x' ? d * i / 12 : 0), y + (g.axis === 'y' ? d * i / 12 : 0)); await wait(20); } await p.mouse.up(); }
  else await p.mouse.click(cx, cy);
}
(async () => {
  const b = await chromium.launch(); let bad = 0; const ids = process.argv.slice(2);
  const one = async id => {
    const E = [], url = `${BASE}/preview/${id}`, shot = n => `${OUT}/${id}-${n}.png`;
    const page = async (w, h, o = {}) => { const c = await b.newContext({ viewport: { width: w, height: h }, ...o }), p = await c.newPage(); p.on('pageerror', e => E.push('error: ' + e.message)); p.on('response', r => { if (r.status() >= 400 && r.url().startsWith(BASE) && !/partials|favicon|\/api\//.test(r.url())) E.push(`missing: ${r.url()}`); }); return p; };
    const names = p => p.evaluate(() => import(`/engine/templates/${document.body.dataset.theme}/config.js`).then(m => m.default.demo.cover.partnerA));
    await Promise.all([(async () => {   // 1 · phone, by touch
    const p = await page(390, 844, { hasTouch: true }); await p.goto(url); await p.waitForSelector('.sc-pic svg', { timeout: 15000 }).catch(() => E.push('opening picture did not appear')); await wait(900); await p.screenshot({ path: shot(1) });
    const nm = await names(p); if ((await p.textContent('.sc')).includes(nm)) E.push('name visible before opening');
    const small = await p.evaluate(() => [...document.querySelectorAll('.sc [data-tap]')].map(e => e.getBoundingClientRect()).filter(r => r.width < 40 || r.height < 40 || r.left < 0 || r.right > innerWidth || r.bottom > innerHeight).length); if (small) E.push(`${small} touch targets too small or off screen (need 40px)`);
    await act(p); if (!(await p.waitForSelector('.sc.s-go', { timeout: 6000, state: 'attached' }).catch(() => 0))) E.push('does not open by touch');
    await wait(700); await p.screenshot({ path: shot(2) }); await p.waitForSelector('.sc.s-name', { timeout: 9000, state: 'attached' }).catch(() => E.push('name never appears')); await wait(1100); await p.screenshot({ path: shot(3) });
    const fit = await p.evaluate(() => { const n = document.querySelector('.sc-say')?.getBoundingClientRect(); return n && (n.left < -1 || n.right > innerWidth + 1 || n.top < 0 || n.bottom > innerHeight); }); if (fit) E.push('name does not fit the opening');
    await p.waitForSelector('.sc', { state: 'detached', timeout: 12000 }).catch(() => E.push('opening never leaves')); await wait(1500); await p.screenshot({ path: shot(4) });
    await p.evaluate(async () => { document.documentElement.classList.remove('js-reveal'); for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0, 0); }); await wait(300);
    if (AXE) { await p.addScriptTag({ content: fs.readFileSync(AXE, 'utf8') }).catch(() => {}); const v = await p.evaluate(() => globalThis.axe?.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'], resultTypes: ['violations'] }).then(r => r.violations.map(v => `${v.id}: ${v.nodes.slice(0, 4).map(n => n.target.join(' ') + (n.any[0]?.data?.contrastRatio ? ` ${n.any[0].data.fgColor} on ${n.any[0].data.bgColor} = ${n.any[0].data.contrastRatio}` : '')).join(' | ')}`))).catch(() => []); (v || []).forEach(x => E.push('axe ' + x)); }
    const txt = await p.innerText('#app'); if (/lorem|undefined|\[object/i.test(txt) || /\bNaN\b|\bTODO\b/.test(txt)) E.push('placeholder text'); if (/—/.test(txt)) E.push('em dash in the text');
    const broken = await p.evaluate(() => [...document.querySelectorAll('#app img')].filter(i => i.complete && !i.naturalWidth).map(i => i.src)); broken.forEach(x => E.push('broken picture ' + x));
    await p.screenshot({ path: shot(5), fullPage: true }); await p.context().close();
    })(), (async () => {   // 2 · small phone: sideways scroll, long names
    let p = await page(360, 640); await p.goto(url + '?open&a=Venkatanarasimharajuvari'); await p.waitForSelector('.inv'); await wait(700); if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)) E.push('sideways scroll at 360'); await p.context().close();
    p = await page(360, 640); await p.goto(url); await p.waitForSelector('.sc-pic svg').catch(() => {}); await wait(500); await p.screenshot({ path: shot(6) }); await p.keyboard.press('Enter'); for (let i = 0; i < 30 && !(await p.$('.sc.s-go')); i++) { await wait(150); await p.keyboard.press('Enter'); } if (!(await p.$('.sc.s-go'))) E.push('does not open by keyboard'); await p.context().close();
    })(), (async () => {   // 3 · reduced motion
    const p = await page(390, 844, { reducedMotion: 'reduce' }); await p.goto(url); await p.waitForSelector('.sc-pic svg').catch(() => {}); for (let i = 0; i < 30 && !(await p.$('.sc.s-go')); i++) { await p.keyboard.press('Enter'); await wait(60); } await wait(300); await p.screenshot({ path: shot(7) }); await p.waitForSelector('.sc', { state: 'detached', timeout: 6000 }).catch(() => E.push('reduced motion: does not leave')); await p.context().close();
    })(), (async () => {   // 4 · laptop
    const p = await page(1440, 900); await p.goto(url); await p.waitForSelector('.sc-pic svg').catch(() => {}); await wait(700); await p.screenshot({ path: shot(8) }); await p.goto(url + '?open'); await p.waitForSelector('.inv'); await wait(1600); await p.screenshot({ path: shot(9) }); if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)) E.push('sideways scroll at 1440'); await p.context().close();
    })()]);
    const kb = fs.readdirSync(path.join(__dirname, '../../public/engine/templates', id, 'assets')).reduce((s, f) => s + fs.statSync(path.join(__dirname, '../../public/engine/templates', id, 'assets', f)).size, 0) / 1024; if (kb > 420) E.push(`artwork ${kb.toFixed(0)} KB (keep under 420)`);
    execFileSync('python3', ['-c', `
from PIL import Image
o='${OUT}/${id}'; W=Image.new('RGB',(1900,1500),'#ddd'); x=0
for n in (1,2,3,4,6,7):
  i=Image.open(f'{o}-{n}.png').convert('RGB'); i.thumbnail((310,680)); W.paste(i,(x,0)); x+=i.width+8
f=Image.open(f'{o}-5.png').convert('RGB'); s=f.height; f=f.resize((270,round(s*270/390))); y=580; k=0
while y<f.height and k<4: W.paste(f.crop((0,y,270,min(f.height,y+800))),(k*278,690)); y+=800; k+=1
for j,n in enumerate((8,9)):
  i=Image.open(f'{o}-{n}.png').convert('RGB'); i.thumbnail((640,400)); W.paste(i,(1240,690+j*408))
W.save(o+'.png')
import os
[os.remove(f'{o}-{n}.png') for n in range(1,10)]`]);
    try {   // what the server would refuse
      const { validateContent } = await import('../../public/engine/schema.js'), t = (await import('../../public/engine/templates/' + id + '/config.js')).default;
      for (const e of validateContent(t.schema, t.demoContent || t.demo).errors.slice(0, 5)) E.push('server refuses ' + e.path + ': ' + e.message);
    } catch (e) { E.push('config cannot be read: ' + e.message); }
    const U = [...new Set(E)]; bad += U.length ? 1 : 0; console.log(`${U.length ? 'FIX ' : 'PASS'} ${id}${U.map(x => '\n     · ' + x.slice(0, 420)).join('')}`);
  };
  let i = 0; await Promise.all(Array.from({ length: Math.min(+(process.env.J || 2), ids.length) }, async () => { while (i < ids.length) await one(ids[i++]); })); await b.close(); process.exitCode = bad ? 1 : 0;
})();
