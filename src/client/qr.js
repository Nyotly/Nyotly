// QR codes for guest entry passes (qrcode-generator, MIT). Encodes a neutral URL: /p/<code> — no names, no personal data.
import qrcode from 'qrcode-generator';
export function qrSvg(text, { size = 180, label = 'Entry pass QR code' } = {}) {
  const q = qrcode(0, 'M'); q.addData(text); q.make();
  const n = q.getModuleCount(), m = 4, total = n + m * 2;
  let d = '';
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (q.isDark(r, c)) d += `M${c + m} ${r + m}h1v1h-1z`;
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('viewBox', `0 0 ${total} ${total}`); svg.setAttribute('width', String(size)); svg.setAttribute('height', String(size));
  svg.setAttribute('role', 'img'); svg.setAttribute('aria-label', label); svg.setAttribute('shape-rendering', 'crispEdges');
  svg.innerHTML = `<rect width="${total}" height="${total}" fill="#fff"/><path d="${d}" fill="#1a1013"/>`;
  return svg;
}
