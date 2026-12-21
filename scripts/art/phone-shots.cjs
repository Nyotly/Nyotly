// Capture the real phone screen of each published invitation design for the homepage Collection row.
// usage: B=https://nyotly.com node scripts/art/phone-shots.cjs [template-id ...]
// Output: public/img/designs/<id>-phone-400.webp and -800.webp (390×844 phone screen, opening skipped via ?open)
const { chromium } = require('playwright'); const sharp = (() => { try { return require('sharp'); } catch { return null; } })();
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const B = process.env.B || 'http://127.0.0.1:8787', OUT = path.join(__dirname, '../../public/img/designs');
(async () => {
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(path.join(__dirname, '../../public/engine/templates')).filter(d => !d.startsWith('.'));
  const b = await chromium.launch();
  for (const id of ids) {
    const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, reducedMotion: 'reduce' });
    const r = await p.goto(`${B}/preview/${id}?open`, { waitUntil: 'load', timeout: 60000 }); if (!r || r.status() !== 200) { console.log('skip', id, r && r.status()); await p.close(); continue; }
    await p.waitForTimeout(5000);
    await p.evaluate(() => document.querySelectorAll('.music-ctl,.demo-badge').forEach(e => e.style.visibility = 'hidden'));
    const png = path.join(OUT, `${id}-phone.png`); await p.screenshot({ path: png }); await p.close();
    execFileSync('python3', ['-c', `from PIL import Image\nim=Image.open('${png}').convert('RGB')\nfor w in (400,800): im.resize((w,round(w*844/390)),Image.LANCZOS).save('${OUT}/${id}-phone-%d.webp'%w,quality=80,method=6)`]);
    fs.unlinkSync(png); console.log('written', id);
  }
  await b.close();
})();
