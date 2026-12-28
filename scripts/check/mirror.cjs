// Every outfit in the dress guide and the couple meeting, on a small and a large phone: <id>-mirror-<w>.jpg.  node scripts/check/mirror.cjs <id>
const { chromium } = require('playwright-core'), fs = require('fs'), { execFileSync } = require('child_process'), OUT = process.env.OUT || '/tmp/shots', wait = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  fs.mkdirSync(OUT, { recursive: true }); const b = await chromium.launch({ channel: 'chrome' }), id = process.argv[2], notes = [];
  await Promise.all([[340, 600], [360, 800], [430, 932], [1366, 768]].map(async ([w, hh]) => {
    const p = await b.newPage({ viewport: { width: w, height: hh }, isMobile: w < 700, hasTouch: w < 700 }), f = []; p.on('pageerror', e => notes.push(w + ' error ' + e.message));
    await p.goto(`http://localhost:8790/preview/${id}?open`, { waitUntil: "load" }); await p.waitForSelector(".sec-cover", { state: "attached" }); await wait(2500);
    const shot = async o => { f.push(`${OUT}/m${w}-${f.length}.png`); await p.screenshot({ path: f.at(-1), ...o }); };
    for (const q of [.5, .95]) { await p.evaluate(q => { const e = document.querySelector('.wk-meet'), r = e.getBoundingClientRect(); scrollTo(0, r.top + scrollY + (r.height - innerHeight) * q); }, q); await wait(1300); await shot({}); notes.push(`${w} couple ${q}: ` + await p.evaluate(() => [...document.querySelectorAll('.wk-meet .wk-art')].filter(e => +getComputedStyle(e.parentElement).opacity > .5).map(e => { const r = e.getBoundingClientRect(); return `${Math.round(r.left)}..${Math.round(r.right)}`; }).join('  '))); }
    const n = await p.locator('.wk-dress .wk-chip').count(); await p.evaluate(() => document.querySelector('.wk-dr-stage').scrollIntoView({ block: 'center' })); await wait(1200);
    for (let j = 0; j < 3; j++) for (let i = 0; i < n; i++) { await p.evaluate(([i, j]) => { document.querySelectorAll('.wk-dress .wk-chip')[i].click(); document.querySelectorAll('.wk-dress .wk-seg')[j].click(); }, [i, j]); await wait(1000); await shot({});
      const g = await p.evaluate(() => { const s = document.querySelector('.wk-dr-stage').getBoundingClientRect(), a = document.querySelector('.wk-dr-look .wk-art').getBoundingClientRect(); return [(a.top - s.top) / s.height, (a.left - s.left) / s.width, (a.right - s.left) / s.width]; }); if (g[0] < .225 || g[1] < 0 || g[2] > 1) notes.push(`${w} ${j}/${i} outfit out of the mirror ${g.map(x => x.toFixed(2))}`); }
    execFileSync('python3', ['-c', `import sys
from PIL import Image
f=[Image.open(x).convert('RGB') for x in sys.argv[1:]]; h=430; f=[x.resize((round(x.width*h/x.height),h)) for x in f]; n=7; W=f[0].width+6; o=Image.new('RGB',(n*W,((len(f)+n-1)//n)*(h+6)),'#ddd')
for i,x in enumerate(f): o.paste(x,((i%n)*W,(i//n)*(h+6)))
o.save('${OUT}/${id}-mirror-${w}.jpg',quality=88)`, ...f]); f.forEach(x => fs.unlinkSync(x)); }));
  fs.writeFileSync(OUT + '/mirror.txt', notes.join('\n') + '\n'); await b.close();
})();
