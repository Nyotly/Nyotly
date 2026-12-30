// Details in, finished PDF file out. Used by the PDF maker and by the PDF a guest opens from an invitation's link.
import { kitFor } from './kits.js';
import { pagesOf, paint, W } from './paint.js';
import { makePdf } from './file.js';
/** { file, list (the pages), names, shots (a small picture of each page, when asked for) } */
export async function buildPdf(d, { shots = false } = {}) {
  const list = pagesOf(d), out = [], cv = document.createElement('canvas'), pics = [];
  for (const p of list) { const links = await paint(cv, p, W * 4), b = await new Promise(r => cv.toBlob(r, 'image/jpeg', .9)); if (!b) throw Error('no picture'); if (shots) pics.push(URL.createObjectURL(b)); out.push({ jpg: new Uint8Array(await b.arrayBuffer()), w: cv.width, h: cv.height, W, H: p.H, links }); } cv.width = cv.height = 0;
  const names = [d.a, d.b].map(x => String(x || '').trim()).filter(Boolean).join(' & '), title = `${names} · ${kitFor(d.kit).n}`;
  return { list, names, title, shots: pics, file: new File([makePdf(out, { title })], `${names.replace(/&/g, 'and').replace(/[\\/:*?"<>|.\s]+/g, '-')}-invitation.pdf`, { type: 'application/pdf' }) };
}
