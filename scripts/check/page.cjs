// Opens a stand-alone preview page as a phone does: <out>/page.jpg frames + errors.  node scripts/check/page.cjs <path>
const { chromium } = require('playwright-core'), fs = require('fs'), { execFileSync } = require('child_process'), OUT = '/tmp/shots', wait = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  fs.mkdirSync(OUT, { recursive: true }); const b = await chromium.launch({ channel: 'chrome' }), notes = [], f = [];
  const p = await b.newPage({ viewport: { width: 390, height: 700 }, hasTouch: true, isMobile: true });
  p.on('pageerror', e => notes.push('error ' + e.message)); p.on('requestfailed', r => notes.push('failed ' + r.url())); p.on('response', r => { if (r.status() >= 400) notes.push(r.status() + ' ' + r.url()); });
  await p.addInitScript(() => document.addEventListener('securitypolicyviolation', e => console.log('csp ' + e.blockedURI))); p.on('console', m => { if (/csp|rror/.test(m.text())) notes.push(m.text()); });
  await p.goto('http://localhost:8790' + process.argv[2], { waitUntil: 'load' }); const s = async () => { f.push(`${OUT}/pg${f.length}.png`); await p.screenshot({ path: f.at(-1) }); };
  await wait(2500); await s(); await p.mouse.move(195, 400); await p.mouse.down(); for (let i = 0; i < 24; i++) { await p.mouse.move(195 - i * 6, 400); await wait(22); } for (let i = 0; i < 34; i++) { await p.mouse.move(57 + i * 9, 410); await wait(22); } await p.mouse.up();
  await wait(1200); await s(); await wait(3500); await s(); await wait(6500); await s();
  notes.push('height ' + await p.evaluate(() => document.documentElement.scrollHeight), 'sideways ' + await p.evaluate(() => document.documentElement.scrollWidth - innerWidth));
  const H = await p.evaluate(() => document.documentElement.scrollHeight); for (let y = 600; y < H; y += 640) { await p.evaluate(y => scrollTo(0, y), y); await wait(900); await s(); }
  await p.click('#again'); await wait(1500); await s(); notes.push('opening again: ' + await p.evaluate(() => !!document.querySelector('.env')));
  fs.writeFileSync(OUT + '/page.txt', notes.join('\n')); await b.close();
  execFileSync('python3', ['-c', `import sys
from PIL import Image
f=[Image.open(x).convert('RGB').resize((260,467)) for x in sys.argv[1:]]; n=10; o=Image.new('RGB',(n*266,((len(f)+n-1)//n)*473),'#ddd')
for i,x in enumerate(f): o.paste(x,((i%n)*266,(i//n)*473))
o.save('${OUT}/page.jpg',quality=88)`, ...f]); f.forEach(x => fs.unlinkSync(x));
})();
