// Seasonal collection pages (/christmas, /new-years-eve): live price and visibility from the catalogue,
// fairy lights for Christmas, a real countdown to midnight (IST) for New Year's Eve.
import { getDesign } from '/engine/catalogue.js';

const rupee = n => `₹${Number(n).toLocaleString('en-IN')}`;
const cards = [...document.querySelectorAll('.fl-card[data-id]')];
for (const c of cards) {
  const d = getDesign(c.dataset.id);
  if (!d || d.status !== 'available') { c.remove(); continue; }      // only designs that are published and on sale
  const p = c.querySelector('.fl-price b'); if (p && d.price) p.textContent = rupee(d.price);
}
const grid = document.querySelector('.fl-grid');
if (grid && !grid.children.length) { grid.hidden = true; document.querySelector('.fl-none')?.removeAttribute('hidden'); }

/* Christmas: draw the string of lights to the real width */
const lights = document.querySelector('.fl-lights');
if (lights) {
  const draw = () => {
    const W = lights.clientWidth || 390, n = Math.max(8, Math.round(W / 46)), cols = ['#C24848', '#E2C27A', '#3F7A5A', '#F4EFE4'];
    let s = `<svg viewBox="0 0 ${W} 56" preserveAspectRatio="none" aria-hidden="true"><path d="M0 10 ${Array.from({ length: n }, (_, i) => { const x0 = i * W / n, x1 = (i + 1) * W / n; return `Q${(x0 + x1) / 2} 34 ${x1} 10`; }).join(' ')}" fill="none" stroke="#1E3B2C" stroke-width="1.4" opacity=".55"/>`;
    for (let i = 0; i < n; i++) { const x = (i + .5) * W / n; s += `<circle style="--k:${i}" cx="${x.toFixed(1)}" cy="27" r="5" fill="${cols[i % 4]}"/>`; }
    lights.innerHTML = s + '</svg>';
  };
  draw(); let t; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(draw, 150); });
}

/* New Year's Eve: count down to 1 January 2027, 00:00 India time */
const box = document.querySelector('.fl-count');
if (box) {
  const target = Date.parse('2027-01-01T00:00:00+05:30'), cells = [...box.querySelectorAll('b')], still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tick = () => {
    let s = Math.max(0, Math.floor((target - Date.now()) / 1000));
    const v = [Math.floor(s / 86400), Math.floor(s % 86400 / 3600), Math.floor(s % 3600 / 60), s % 60].map(x => String(x).padStart(2, '0'));
    cells.forEach((b, i) => { if (b.textContent !== v[i]) { b.textContent = v[i]; if (!still) { b.classList.remove('tick'); void b.offsetWidth; b.classList.add('tick'); } } });
    if (s === 0) { box.closest('.fl-clockbox').querySelector('p').textContent = 'Happy New Year'; return; }
    setTimeout(tick, 1000 - Date.now() % 1000);
  };
  tick();
}
