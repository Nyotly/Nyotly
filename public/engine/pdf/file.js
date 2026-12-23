// NYOTLY PDF — writes a PDF file in the browser: one picture per page, with links that can be tapped. Nothing is uploaded.
const enc = new TextEncoder(), hex = s => { let r = 'FEFF'; for (let i = 0; i < s.length; i++) r += s.charCodeAt(i).toString(16).padStart(4, '0').toUpperCase(); return `<${r}>`; };
/** pages: [{ jpg: Uint8Array, w, h (pixels), links: [{ x, y, w, h, url }] in units, W, H (units) }]; pt: page width in points. */
export function makePdf(pages, { title = 'Invitation', pt = 324, date = new Date() } = {}) {
  const parts = [], at = []; let size = 0, n = 0; const put = b => { const x = typeof b === 'string' ? enc.encode(b) : b; parts.push(x); size += x.length; }, obj = (id, ...body) => { at[id] = size; put(`${id} 0 obj\n`); body.forEach(put); put('\nendobj\n'); }, num = v => +v.toFixed(2);
  put('%PDF-1.4\n'); put(new Uint8Array([37, 226, 227, 207, 211, 10]));
  const ids = pages.map(p => ({ page: 4 + (n += 1) - 1, img: 4 + (n += 1) - 1, body: 4 + (n += 1) - 1, links: p.links.map(() => 4 + (n += 1) - 1) }));
  obj(1, '<< /Type /Catalog /Pages 2 0 R /PageLayout /SinglePage /ViewerPreferences << /DisplayDocTitle true >> >>');
  obj(2, `<< /Type /Pages /Count ${pages.length} /Kids [${ids.map(i => `${i.page} 0 R`).join(' ')}] >>`);
  obj(3, `<< /Title ${hex(title)} /Creator ${hex('NYOTLY · nyotly.com')} /Producer ${hex('NYOTLY')} /CreationDate (D:${date.toISOString().replace(/[-:T]/g, '').slice(0, 14)}Z) >>`);
  pages.forEach((p, i) => {
    const d = ids[i], k = pt / p.W, H = num(p.H * k), body = `q ${pt} 0 0 ${H} 0 0 cm /I Do Q`;
    obj(d.page, `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${pt} ${H}] /Resources << /XObject << /I ${d.img} 0 R >> >> /Contents ${d.body} 0 R /Annots [${d.links.map(x => `${x} 0 R`).join(' ')}] >>`);
    obj(d.img, `<< /Type /XObject /Subtype /Image /Width ${p.w} /Height ${p.h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${p.jpg.length} >>\nstream\n`, p.jpg, '\nendstream');
    obj(d.body, `<< /Length ${body.length} >>\nstream\n${body}\nendstream`);
    p.links.forEach((l, j) => obj(d.links[j], `<< /Type /Annot /Subtype /Link /Border [0 0 0] /Rect [${num(l.x * k)} ${num(H - (l.y + l.h) * k)} ${num((l.x + l.w) * k)} ${num(H - l.y * k)}] /A << /S /URI /URI (${l.url.replace(/[^\x21-\x7e]|[()\\]/gu, c => /[()]/.test(c) ? '%' + c.charCodeAt(0).toString(16) : encodeURIComponent(c))}) >> >>`));
  });
  const x = size, all = 4 + n; put(`xref\n0 ${all}\n0000000000 65535 f \n`); for (let i = 1; i < all; i++) put(`${String(at[i]).padStart(10, '0')} 00000 n \n`);
  put(`trailer\n<< /Size ${all} /Root 1 0 R /Info 3 0 R >>\nstartxref\n${x}\n%%EOF\n`); return new Blob(parts, { type: 'application/pdf' });
}
