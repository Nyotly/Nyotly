// Writes public/engine/wedding-kit/art.js: the few library pieces the kit and the designs built on it really show, so guests never load the whole
// catalogue. Finds ids written in the kit, in own.js files, and the families of ids they build. Run after adding a piece:  node scripts/art/kit-art.mjs
import { readFileSync, writeFileSync, existsSync, readdirSync } from 'node:fs';
const P = 'public', M = JSON.parse(readFileSync(`${P}/assets/nyotly-wedding/asset-manifest.json`)).assets, T = `${P}/engine/templates`, by = new Map(M.map(a => [a.id, a]));
const files = [`${P}/engine/wedding-kit/kit.js`, ...readdirSync(T).map(d => `${T}/${d}/own.js`).filter(existsSync).filter(f => readFileSync(f, 'utf8').includes('wedding-kit'))];
const used = new Set(files.flatMap(f => [...readFileSync(f, 'utf8').matchAll(/['"]([a-z0-9]+(?:-[a-z0-9]+)+)['"]/g)].map(m => m[1])).filter(id => by.has(id)));
for (const a of M) if (/^outfit-(women|men)-/.test(a.id) || /^(bride|groom)-(father|mother|grandfather|grandmother|brother|sister|family-parents)$/.test(a.id)) used.add(a.id);
const rows = [...used].sort().map(id => { const a = by.get(id), big = `/assets/nyotly-wedding/large/${id}.webp`, C = `/engine/wedding-kit/clean/${id}`; if (existsSync(`${P}${C}-2x.webp`)) return `  '${id}': ['${C}.webp', ${a.width}, ${a.height}, '${C}-2x.webp']`; /* a copy with leftover background removed; the original stays as it is */ return `  '${id}': ['${a.webPath}', ${a.width}, ${a.height}${existsSync(P + big) ? `, '${big}'` : ''}]`; });
writeFileSync(`${P}/engine/wedding-kit/art.js`, `// Written by scripts/art/kit-art.mjs. Do not edit by hand. id: [web file, width, height, file at twice the size if there is one]\nexport const ART = {\n${rows.join(',\n')}\n};\n`);
console.log(rows.length, 'pieces');
