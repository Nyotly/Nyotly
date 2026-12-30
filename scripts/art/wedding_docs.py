"""Refreshes the counts and tables in docs/WEDDING_ASSET_LIBRARY.md from the catalogue. Run after wedding_library.py."""
import json, re
from pathlib import Path
R = Path(__file__).resolve().parents[2]; M = json.load(open(R/'public/assets/nyotly-wedding/asset-manifest.json')); A = M['assets']; S = M['referenceSheets']
own = [a for a in A if a['folder']]; f = R/'docs/WEDDING_ASSET_LIBRARY.md'; t = f.read_text()
t = re.sub(r"\d+ pieces are catalogued: \d+ cut from the owner's \d+ sheets", f"{len(A)} pieces are catalogued: {len(own)} cut from the owner's {len(S)} sheets", t)
def rows_after(t, head, rows):
    i = t.index('\n', t.index('|---', t.index(head))) + 1; j = i
    while t.startswith('|', j): j = t.index('\n', j) + 1
    return t[:i] + ''.join(r + '\n' for r in rows) + t[j:]
folders = sorted(p.name for p in (R/'public/assets/nyotly-wedding').iterdir() if p.is_dir())
cnt = lambda c, mine: sum(a['category'] == c[3:] and bool(a['folder']) == mine for a in A)
old = dict(re.findall(r'^\| `(\d\d-[a-z-]+)` \| (\d+) \|', t, re.M))
t = rows_after(t, '| Folder | New pieces', [f'| `{c}` | {cnt(c, True) or (old.get(c, 0) if c.startswith("28") else 0)} | {cnt(c, False)} |' for c in folders])
t = rows_after(t, '| File | Contents', [f"| `{Path(s['file']).name}` | {s['name']} | {s['width']}×{s['height']} | {'yes' if s['realTransparency'] else 'no'} | {len(s['pieces'])} | {s['quality']} |" for s in S])
f.write_text(t); print(len(own), len(A), len(S), sorted([(c, cnt(c, True) + cnt(c, False)) for c in folders], key=lambda x: x[1])[:6])
