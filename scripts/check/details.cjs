// Every extra detail filled in, on a phone: <id>-d.jpg, plus notes (words cut off, too little contrast, wider than the screen).
//   SHARD=0/3 OUT=/tmp/shots node scripts/check/details.cjs <id …>     (needs scripts/art/serve.cjs on :8790)
const { chromium } = require('playwright-core'), fs = require('fs'), { execFileSync } = require('child_process');
const BASE = process.env.BASE || 'http://localhost:8790', OUT = process.env.OUT || '/tmp/shots'; fs.mkdirSync(OUT, { recursive: true });
const [K, N] = (process.env.SHARD || '0/1').split('/').map(Number), ids = process.argv.slice(2).filter((_, i) => i % N === K), rep = {}, wait = ms => new Promise(r => setTimeout(r, ms));
const D = { star: { line: 'Laughs first, asks later', text: 'Loves trains, mangoes and anyone with a dog.', facts: [{ k: 'Favourite colour', v: 'Yellow, always yellow' }, { k: 'Best friend', v: 'Nani' }, { k: 'First word', v: 'Aur' }, { k: 'Dances to', v: 'Anything loud' }] },
  journey: { intro: 'A few stops on the way here.', items: [{ when: '1998', title: 'The first rented flat', text: 'Two chairs, one fan and a borrowed stove.' }, { when: '2009', title: 'The move to Pune', text: 'Eleven boxes and a money plant.' }, { when: '2026', title: 'Home at last' }] },
  muhurat: { tithi: 'फाल्गुन शुक्ल पंचमी', nakshatra: 'Rohini', from: '07:12', to: '09:48', priest: 'Pt. Ramesh Shastri', text: 'Please be seated before the sankalp.', bring: [{ name: 'Flowers', note: 'Loose marigold is best' }, { name: 'One coconut' }, { name: 'A clean handkerchief' }] },
  people: { items: [{ name: 'Meera Kulkarni', role: 'Chief guest' }, { name: 'Dr. Arvind Subramaniam', role: 'Speaker' }, { name: 'Farah', role: 'Singer' }] },
  dress: { text: 'Bright and easy to dance in.', colours: [{ name: 'Marigold', hue: 'orange' }, { name: 'Peacock', hue: 'teal' }, { name: 'Rose', hue: 'pink' }, { name: 'Ivory', hue: 'ivory' }], avoid: 'Black and white' },
  menu: { items: [{ name: 'Starters', kind: 'veg', dishes: 'Dahi ke kebab\nHara bhara tikki\nMini kachori' }, { name: 'Main course', kind: 'jain', dishes: 'Paneer lababdar\nDal makhani' }, { name: 'Sweets', dishes: 'Kulfi\nGajar halwa' }] },
  activities: { items: [{ name: 'Lemon and spoon', when: '4:30 PM', who: 'Ages 4 to 8', text: 'Two rounds, one winner, prizes for all.' }, { name: 'Antakshari', when: '6 PM', who: 'Everyone' }] },
  gifts: { none: true, text: 'Your blessings are enough. If you wish, plant a tree in our name.', items: [{ name: 'Plant a tree', url: 'https://example.org/tree' }] }, live: { text: 'For everyone who cannot travel.', url: 'https://youtu.be/abc', date: '2027-11-02', time: '10:30' },
  tickets: { text: 'Collect your pass at the gate.', items: [{ name: 'Family pass', price: '₹200', note: 'Up to four people' }, { name: 'Students', price: 'Free' }], url: 'https://example.org/book', button: 'Register' }, social: { tag: '#OurBigDay2027', text: 'Post your photos with our tag.', items: [{ name: 'Instagram', url: 'https://instagram.com/x' }] } };
for (const k in D) D[k].show = true;
(async () => {
  const b = await chromium.launch({ channel: 'chrome' });
  const run = async id => { const E = rep[id] = [], c = await b.newContext({ viewport: { width: 360, height: 760 }, hasTouch: true, isMobile: true }), p = await c.newPage(), got = [];
    p.on('pageerror', e => E.push('script error: ' + e.message.slice(0, 160)));
    await p.route(`**/engine/templates/${id}/config.js*`, r => r.request().url().includes('orig') ? r.continue() : r.fulfill({ contentType: 'text/javascript', body: `import * as m from './config.js?orig'; const c = m.default || m.config; c.demo = { ...c.demo, ...${JSON.stringify(D)} }; delete c.demo.page; export default c; export const config = c;` }));
    try {
      await p.goto(`${BASE}/preview/${id}?open`); await p.waitForSelector('.dt', { timeout: 12000, state: 'attached' }); await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}.music-ctl,.demo-badge{display:none!important}' }); await p.evaluate(() => document.fonts.ready); await wait(500);
      const secs = await p.$$eval('.dt', s => s.map(e => e.dataset.section || [...e.classList].find(x => x.startsWith('sec-')).slice(4)));
      if (secs.length !== 11) E.push(`${secs.length} of 11 details shown: ${secs}`);
      for (const s of secs) { const el = p.locator(`.sec-${s}.dt`).first(); await el.scrollIntoViewIfNeeded({ timeout: 4000 }); await el.evaluate(e => scrollTo(0, scrollY + e.getBoundingClientRect().top - 8)); await wait(1300);
        if (s === 'dress') { await el.locator('.dt-sw button').nth(1).tap(); await wait(700); } if (s === 'muhurat') await el.locator('label').first().tap(); if (s === 'star') { await el.locator('.dt-fact').first().tap(); await wait(400); }
        const n = await el.evaluate(e => { const o = [], lum = c => { const [r, g, b] = c.map(v => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; }, num = s => { const v = (s.match(/[\d.]+/g) || []).map(Number); return s.startsWith('color(') ? v.map((x, i) => i < 3 ? x * 255 : x) : v; };
          if (document.documentElement.scrollWidth > innerWidth + 1) o.push('page wider than the screen');
          for (const t of e.querySelectorAll('p,h2,h3,b,li,span,small,strong,summary,legend,em')) { if (![...t.childNodes].some(x => x.nodeType === 3 && x.data.trim()) || !t.checkVisibility() || t.closest('.dt-years') && t.closest('.dt-years').scrollLeft < 0 || t.closest('.sr-only')) continue; const cs = getComputedStyle(t), q = t.getBoundingClientRect();
            if (parseFloat(cs.fontSize) < 12.5) o.push(`small letters ${cs.fontSize}: ${t.textContent.trim().slice(0, 18)}`); if (!t.closest('.dt-years') && (q.left < 0 || q.right > innerWidth)) o.push(`leaves the screen: ${t.textContent.trim().slice(0, 18)}`);
            let bg = null, x = t; while (x) { const v = num(getComputedStyle(x).backgroundColor); if (getComputedStyle(x).backgroundImage !== 'none' && x !== t && !x.matches('.dt-gift')) { bg = null; break; } if (v.length === 3 || v[3] === 1) { bg = v; break; } x = x.parentElement; }
            const f = num(cs.color); if (bg && f.length >= 3) { const A = lum(f.slice(0, 3)), B = lum(bg.slice(0, 3)), r = (Math.max(A, B) + .05) / (Math.min(A, B) + .05); if (r < 3.6) o.push(`faint ${r.toFixed(1)}: ${t.textContent.trim().slice(0, 18)}`); } } return [...new Set(o)]; });
        n.forEach(x => E.push(`${s}: ${x}`)); const f = `${OUT}/_${id}-${s}.png`; await p.screenshot({ path: f }); got.push(f); }
    } catch (e) { E.push('stopped: ' + e.message.split('\n')[0]); }
    await c.close(); if (got.length) execFileSync('python3', ['-c', `
import sys
from PIL import Image
I=[Image.open(f).convert('RGB') for f in sys.argv[2:]]; W=Image.new('RGB',(6*366,1532),'#ddd')
for i,x in enumerate(I[:12]): W.paste(x,(i%6*366,i//6*770))
W.save(sys.argv[1],quality=74)`, `${OUT}/${id}-d.jpg`, ...got]); got.forEach(f => fs.rmSync(f)); };
  let i = 0; await Promise.all([0, 1, 2].map(async () => { while (i < ids.length) await run(ids[i++]); })); await b.close(); fs.writeFileSync(`${OUT}/details-${K}.json`, JSON.stringify(rep, null, 1));
})();
