# Rewrites the generated part of docs/BIRTHDAY_ASSET_LIBRARY.md from the catalogue: python3 scripts/art/birthday_docs.py [birthday|housewarming]
import json, pathlib, sys
K = (sys.argv[1:] or ['birthday'])[0]
R = pathlib.Path(__file__).resolve().parents[2]; D = R/f'docs/{K.upper()}_ASSET_LIBRARY.md'; M = json.loads((R/f'public/assets/nyotly-{K}/asset-manifest.json').read_text()); t = D.read_text().split('<!-- generated -->')[0]
o = [f"{len(M['assets'])} pieces from {len(M['referenceSheets'])} sheets" + (f"; {len(M['referencePieces'])} more are kept for reference only" if M['referencePieces'] else '') + '.\n', '## Pieces by category']
for c in M['categories']: o.append(f"\n**{c['key'].replace('-', ' ').capitalize()}** ({c['count']})  \n" + ', '.join(f"`{a['id']}`" for a in M['assets'] if a['category'] == c['key']))
if M['referencePieces']: o += ['\n## Reference only (not public)', '| Piece | Why |', '|---|---|'] + [f"| `{r['id']}` | {r['why']} |" for r in M['referencePieces']]
o += ['\n## The original sheets', '| Sheet | Pieces | Quality |', '|---|---|---|'] + [f"| `{s['file'].split('/')[-1]}` {s['name']} | {len(s['pieces'])} | {s['quality']} |" for s in M['referenceSheets']]
D.write_text(t + '<!-- generated -->\n' + '\n'.join(o) + '\n')
