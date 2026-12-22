// Every website picture of a kit design, made from the design itself:
//   public/img/designs/<id>.webp 800×1000 (card), -400.webp, <id>-phone-{160,400,800}.webp (inside, as guests see it), public/img/og/<id>.jpg (share picture)
// node scripts/art/pictures.cjs <id …>   (needs scripts/art/serve.cjs on :8790)   `catalogue/focus.json` { "<id>": y } moves the card's crop of the 400×820 opening picture (default 170)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const B = process.env.BASE || 'http://localhost:8790', R = path.join(__dirname, '../../public'), D = `${R}/img/designs`, TMP = fs.mkdtempSync('/tmp/pic-');
const F = JSON.parse(fs.readFileSync(path.join(__dirname, '../../catalogue/focus.json'), 'utf8')); const wait = ms => new Promise(r => setTimeout(r, ms));
const uri = (f, t) => `data:${t};base64,${fs.readFileSync(f).toString('base64')}`;
(async () => {
  const { index } = await import(`${R}/engine/templates/index.js`), { labelOf } = await import(`${R}/engine/occasions.js`), by = new Map(index.map(d => [d.id, d]));
  const b = await chromium.launch(), ids = process.argv.slice(2), serif = uri(`${R}/fonts/instrument-serif-latin.woff2`, 'font/woff2'), sans = uri(`${R}/fonts/manrope-latin.woff2`, 'font/woff2'), logo = uri(`${R}/logo-t-480.webp`, 'image/webp');
  const one = async id => {
    const d = by.get(id), c = await b.newContext({ viewport: { width: 400, height: 820 }, deviceScaleFactor: 2, reducedMotion: 'reduce' }), p = await c.newPage();
    const inside = async () => { const c2 = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, reducedMotion: 'reduce' }), q = await c2.newPage(); await q.goto(`${B}/preview/${id}?open`); await q.waitForSelector('.inv'); await q.evaluate(() => document.fonts.ready); await wait(1800);
      await q.addStyleTag({ content: '.music-ctl,.demo-badge{visibility:hidden!important}' }); await q.screenshot({ path: `${TMP}/${id}-p.png` }); await c2.close(); };
    await Promise.all([inside(), (async () => {
      await p.goto(`${B}/preview/${id}`); await p.waitForSelector('.sc-pic svg'); await p.addStyleTag({ content: '.env.sc>.sc-stage{inset:0!important;width:400px!important;height:820px!important;border-radius:0!important}.env.sc,.env.sc>.sc-stage{opacity:1!important;transform:none!important}.sc-say,.sc-prompt,.sc-ctrls,.sc-plaque,.music-ctl,.demo-badge{display:none!important}' });
      for (let i = 0; i < 30 && !(await p.$('.sc.s-go')); i++) { await p.keyboard.press('Enter'); await wait(50); }
      await p.waitForSelector('.sc.s-name', { state: 'attached', timeout: 5000 }).catch(() => {}); await wait(120);
      await p.screenshot({ path: `${TMP}/${id}-c.png`, clip: { x: 0, y: F[id] ?? 170, width: 400, height: 500 } }); })()]);
    execFileSync('python3', ['-c', `from PIL import Image\nc=Image.open('${TMP}/${id}-c.png').convert('RGB'); c.save('${D}/${id}.webp',quality=82,method=6); c.resize((400,500),Image.LANCZOS).save('${D}/${id}-400.webp',quality=78,method=6)\np=Image.open('${TMP}/${id}-p.png').convert('RGB')\nfor w in (160,400,800): p.resize((w,round(w*844/390)),Image.LANCZOS).save('${D}/${id}-phone-%d.webp'%w,quality=78,method=6)`]);
    const o = await c.newPage(); await o.setViewportSize({ width: 1200, height: 630 }); const occ = labelOf(d.occasion), kind = d.titleSuffix || (new RegExp(occ.split(' ')[0], 'i').test(d.name) ? 'Invitation' : `${occ} Invitation`), esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
    await o.setContent(`<style>@font-face{font-family:S;src:url(${serif})}@font-face{font-family:M;src:url(${sans});font-weight:200 800}*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;background:radial-gradient(circle at 20% 15%,#fffdf8,#f7f1e7 60%,#efe2cc);font-family:M;color:#650D25;position:relative}body:before{content:"";position:absolute;inset:22px;border:1.5px solid #cda864;border-radius:18px}
      .t{position:absolute;left:78px;top:0;bottom:0;width:430px;display:flex;flex-direction:column;justify-content:center;gap:20px}.t img{width:270px}h1{font:400 ${d.name.length > 16 ? 68 : 90}px/1 S;color:#4a0a1c}p{font:600 28px/1.35 M;color:#3b3038}small{font:700 20px/1 M;letter-spacing:.16em;text-transform:uppercase;color:#80591c}
      .c{position:absolute;right:86px;top:52px;height:526px;border-radius:14px;box-shadow:0 30px 60px -26px rgba(80,20,40,.55)}.f{position:absolute;right:432px;top:150px;height:428px;border-radius:26px;border:6px solid #fff;box-shadow:0 26px 50px -20px rgba(80,20,40,.6)}</style>
      <div class="t"><img src="${logo}"><h1>${esc(d.name)}</h1><p>${esc(kind.replace(/^./, x => x.toUpperCase()).replace(/ invitation$/, ' Invitation'))}</p><small>nyotly.com</small></div><img class="c" src="${uri(`${D}/${id}.webp`, 'image/webp')}"><img class="f" src="${uri(`${D}/${id}-phone-400.webp`, 'image/webp')}">`);
    await o.evaluate(() => Promise.all([document.fonts.ready, ...[...document.images].map(i => i.decode())])); await o.screenshot({ path: `${TMP}/og.${id}.jpg`, type: 'jpeg', quality: 90, scale: 'css' });
    execFileSync('python3', ['-c', `from PIL import Image\nImage.open('${TMP}/og.${id}.jpg').resize((1200,630)).save('${R}/img/og/${id}.jpg',quality=78,optimize=True,progressive=True)`]); await c.close(); console.log('made', id);
  };
  let i = 0; await Promise.all(Array.from({ length: Math.min(+(process.env.J || 3), ids.length) }, async () => { while (i < ids.length) await one(ids[i++]); })); await b.close(); fs.rmSync(TMP, { recursive: true });
})();
