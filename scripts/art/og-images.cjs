// 1200×630 share pictures for every design: node scripts/art/og-images.cjs [id …]   (needs Playwright; writes public/img/og/<id>.jpg)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../public'), OUT = path.join(ROOT, 'img/og');
const ids = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(path.join(ROOT, 'engine/templates')).filter(d => fs.existsSync(path.join(ROOT, 'engine/templates', d, 'config.js')));
const LABEL = { wedding: 'Wedding', birthday: 'Birthday', housewarming: 'Housewarming', puja: 'Puja', 'baby-shower': 'Baby Celebration', baby: 'Baby Celebration', christmas: 'Christmas', 'new-years-eve': 'New Year’s Eve' };
const uri = (f, t) => `data:${t};base64,${fs.readFileSync(path.join(ROOT, f)).toString('base64')}`;
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 1200, height: 630 } });
  const serif = uri('fonts/instrument-serif-latin.woff2', 'font/woff2'), sans = uri('fonts/manrope-latin.woff2', 'font/woff2'), logo = uri('logo-t-480.webp', 'image/webp');
  let i = 0; await Promise.all([0, 1, 2, 3].map(async () => { const p = await c.newPage(); while (i < ids.length) { const id = ids[i++];
    const src = fs.readFileSync(path.join(ROOT, 'engine/templates', id, 'config.js'), 'utf8'), g = re => (re.exec(src) || [])[1];
    const name = (g(/^\s*name:\s*'((?:[^'\\]|\\.)*)'/m) || g(/^\s*name:\s*"([^"]*)"/m) || id).replace(/\\'/g, '’'), occ = LABEL[g(/^\s*occasion:\s*'([^']+)'/m)] || '', cover = g(/cover:\s*'(\/[^']+)'/);
    const cov = `${cover}.webp`, ph = `img/designs/${id}-phone-400.webp`; if (!cover || !fs.existsSync(path.join(ROOT, cov)) || !fs.existsSync(path.join(ROOT, ph))) { console.log('skip', id); continue; }
    const kind = new RegExp(occ.split(' ')[0], 'i').test(name) ? 'Invitation' : `${occ} Invitation`;
    await p.setContent(`<style>@font-face{font-family:S;src:url(${serif})}@font-face{font-family:M;src:url(${sans});font-weight:200 800}*{box-sizing:border-box;margin:0}
      body{width:1200px;height:630px;overflow:hidden;background:radial-gradient(circle at 20% 15%,#fffdf8,#f7f1e7 60%,#efe2cc);font-family:M;color:#650D25;position:relative}
      body:before{content:"";position:absolute;inset:22px;border:1.5px solid #cda864;border-radius:18px}
      .t{position:absolute;left:78px;top:0;bottom:0;width:450px;display:flex;flex-direction:column;justify-content:center;gap:20px}.t img{width:270px}
      h1{font:400 ${name.length > 18 ? 72 : 92}px/1 S;color:#4a0a1c}p{font:600 28px/1.35 M;color:#3b3038}small{font:700 20px/1 M;letter-spacing:.16em;text-transform:uppercase;color:#80591c}
      .c{position:absolute;right:86px;top:52px;height:526px;border-radius:14px;box-shadow:0 30px 60px -26px rgba(80,20,40,.55)}.f{position:absolute;right:432px;top:150px;height:428px;border-radius:26px;border:6px solid #fff;box-shadow:0 26px 50px -20px rgba(80,20,40,.6);transform:rotate(-4deg)}</style>
      <div class="t"><img src="${logo}"><h1>${name}</h1><p>${kind}</p><small>nyotly.com</small></div><img class="c" src="${uri(cov, 'image/webp')}"><img class="f" src="${uri(ph, 'image/webp')}">`);
    await p.evaluate(() => Promise.all([document.fonts.ready, ...[...document.images].map(i => i.decode())]));
    await p.screenshot({ path: path.join(OUT, `${id}.jpg`), type: 'jpeg', quality: 82 }); } }));
  await b.close(); console.log(fs.readdirSync(OUT).length, 'pictures');
})();
