// A tiny preview server for designs (no database): PORT=8790 node scripts/art/serve.cjs  → /preview/<id>
const http = require('http'), fs = require('fs'), path = require('path'); const ROOT = path.join(__dirname, '../../public');
const T = { '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.html': 'text/html', '.json': 'application/json', '.mp3': 'audio/mpeg', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.png': 'image/png' };
http.createServer((q, r) => { let p = decodeURIComponent(q.url.split('?')[0]); if (/^\/(preview|i)\//.test(p)) p = '/invite.html'; const f = path.join(ROOT, p);
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': T[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(process.env.PORT || 8790);
