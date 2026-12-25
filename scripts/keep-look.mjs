// Before a design is rebuilt goes live: keep the look it had, for invitations made before that moment.
//   node scripts/keep-look.mjs <commit that holds the former look> <moment the new one goes live, ISO> <id …>
// Writes templates/<id>/was/config.js and was/theme.css and puts `since` in the design's config. loadTemplate (templates/setup.js) picks the look.
import { execFileSync } from 'node:child_process'; import { readFileSync, writeFileSync, mkdirSync, readdirSync } from 'node:fs';
const [ref, since, ...ids] = process.argv.slice(2), git = (...a) => execFileSync('git', a, { encoding: 'utf8', maxBuffer: 1e8 });
if (!ids.length || !(Date.parse(since) > 0)) throw new Error('usage: keep-look.mjs <commit> <ISO time> <id …>');
for (const id of ids) { const d = `public/engine/templates/${id}`;
  // both looks share the art folder, so art the former look uses must not change: give new art a new file name
  const changed = git('diff', '--name-status', ref, '--', `${d}/assets`).split('\n').filter(l => /^[MD]/.test(l)); if (changed.length) throw new Error(`${id}: the former look still uses this art, keep it as it was:\n${changed.join('\n')}`);
  mkdirSync(`${d}/was`, { recursive: true });
  const up = s => s.replace(/(from\s+['"])(\.\.?\/)/g, (_, a, b) => `${a}${b === './' ? '../' : '../../'}`);
  writeFileSync(`${d}/was/config.js`, `// The look this design had until ${since}. Invitations made before then open with it (templates/setup.js). Do not edit.\n` + up(git('show', `${ref}:${d}/config.js`)));
  writeFileSync(`${d}/was/theme.css`, git('show', `${ref}:${d}/theme.css`));
  const f = `${d}/config.js`, c = readFileSync(f, 'utf8'), had = /since: '[^']*'/; writeFileSync(f, had.test(c) ? c.replace(had, `since: '${since}'`) : c.replace(/own: true,/, `own: true, since: '${since}',`));
  if (!had.test(readFileSync(f, 'utf8'))) throw new Error(`${id}: no "own: true," to put the date after`); console.log(`${id}: kept`); }
