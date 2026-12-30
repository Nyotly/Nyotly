// Before a design is rebuilt goes live: keep the look it had, for invitations made before that moment.
//   node scripts/keep-look.mjs <commit that holds the former look> <moment the new one goes live, ISO> <id …>
// Writes templates/<id>/was/config.js and was/theme.css and puts `since` in the design's config. loadTemplate (templates/setup.js) picks the look.
import { execFileSync } from 'node:child_process'; import { readFileSync, writeFileSync, mkdirSync, readdirSync } from 'node:fs';
const [ref, since, ...ids] = process.argv.slice(2), git = (...a) => execFileSync('git', a, { encoding: 'utf8', maxBuffer: 1e8 });
if (!ids.length || !(Date.parse(since) > 0)) throw new Error('usage: keep-look.mjs <commit> <ISO time> <id …>');
for (const id of ids) { const d = `public/engine/templates/${id}`, former = f => { try { return git('show', `${ref}:${d}/${f}`); } catch { return null; } };
  // both looks share the art folder, so art the former look uses must not change: give new art a new file name
  const changed = git('diff', '--name-status', ref, '--', `${d}/assets`).split('\n').filter(l => /^[MD]/.test(l) && !(/\/p-[^/]*\.svg$/.test(l) && !former('own.js')));   // loose pieces (p-*.svg) are only used by a page of its own if (changed.length) throw new Error(`${id}: the former look still uses this art, keep it as it was:\n${changed.join('\n')}`);
  // rebuilt before: its first look moves to was0/, with the date it ended, and today's look (which may have a page of its own) becomes was/
  const was = former, first = was('own.js') && was('was/config.js') ? /since: '([^']*)'/.exec(was('config.js'))?.[1] : null;
  // rebuilt twice before: was0/ stays as it is and the look in between moves to was1/, with the date it ended (`mid`)
  const oldest = first && was('was0/config.js') && was('was/own.js') ? /first: '([^']*)'/.exec(was('config.js'))?.[1] : null;
  if (oldest && was('was1/config.js')) throw new Error(`${id}: already keeps three former looks`);
  if (oldest) { for (const f of ['config.js', 'theme.css']) writeFileSync(`${d}/was0/${f}`, was(`was0/${f}`)); mkdirSync(`${d}/was1`, { recursive: true }); for (const f of ['config.js', 'theme.css', 'own.js']) writeFileSync(`${d}/was1/${f}`, was(`was/${f}`)); }
  else if (first) { mkdirSync(`${d}/was0`, { recursive: true }); writeFileSync(`${d}/was0/config.js`, was('was/config.js')); writeFileSync(`${d}/was0/theme.css`, was('was/theme.css')); }
  mkdirSync(`${d}/was`, { recursive: true });
  const up = s => s.replace(/(from\s+['"])(\.\.?\/)/g, (_, a, b) => `${a}${b === './' ? '../' : '../../'}`);
  writeFileSync(`${d}/was/config.js`, `// The look this design had until ${since}. Invitations made before then open with it (templates/setup.js). Do not edit.\n` + up(git('show', `${ref}:${d}/config.js`)));
  writeFileSync(`${d}/was/theme.css`, git('show', `${ref}:${d}/theme.css`)); if (first || was('own.js') && !/since: '/.test(was('config.js'))) writeFileSync(`${d}/was/own.js`, up(was('own.js')));   // also a design born with a page of its own
  const f = `${d}/config.js`, c = readFileSync(f, 'utf8'), had = /since: '[^']*'/; writeFileSync(f, had.test(c) ? c.replace(had, `since: '${since}'`) : c.replace(/own: true,/, `own: true, since: '${since}',`));
  if (first) writeFileSync(f, readFileSync(f, 'utf8').replace(/ first: '[^']*',/, '').replace(/ mid: '[^']*',/, '').replace(had, `$&, first: '${oldest || first}'${oldest ? `, mid: '${first}'` : ''}`));
  if (!had.test(readFileSync(f, 'utf8'))) throw new Error(`${id}: no "own: true," to put the date after`); console.log(`${id}: kept`); }
