// Look at an SVG or page: node scripts/art/view.cjs <file|url> <out.png> [w] [h]
const { chromium } = require('playwright'); const fs = require('fs'); const [, , f, out, w = 400, h = 700] = process.argv;
(async () => { const b = await chromium.launch(), p = await b.newPage({ viewport: { width: +w, height: +h } });
  if (/^http/.test(f)) await p.goto(f); else await p.setContent(`<body style="margin:0">${fs.readFileSync(f, 'utf8').replace('<svg ', `<svg style="display:block;width:${w}px;height:${h}px" `)}`);
  await p.waitForTimeout(300); await p.screenshot({ path: out }); await b.close(); })();
