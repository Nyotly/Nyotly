// Shrinks the site's own CSS and JS just before a deploy (GitHub Action only; the repository keeps the readable files).
// Each file stays separate and keeps its name, so nothing else has to change. Run: node scripts/perf/minify.mjs [folder]
import { transform } from 'esbuild'; import { readdir, readFile, writeFile } from 'node:fs/promises'; import { join } from 'node:path';
const root = process.argv[2] || 'public'; let before = 0, after = 0, n = 0;
for (const f of await readdir(root, { recursive: true })) {
  if (!/\.(css|js)$/.test(f) || /(^|\/)js\/dist\//.test(f)) continue;
  const p = join(root, f), src = await readFile(p, 'utf8');
  const { code } = await transform(src, { loader: f.endsWith('.css') ? 'css' : 'js', minify: true, target: f.endsWith('.css') ? undefined : 'es2022', charset: 'utf8', legalComments: 'none' });
  if (code.length < src.length) { await writeFile(p, code); before += src.length; after += code.length; n++; }
}
console.log(`${n} files: ${(before / 1024).toFixed(0)} KB → ${(after / 1024).toFixed(0)} KB`);
