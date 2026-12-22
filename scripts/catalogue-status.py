"""Counts the master list against the designs that exist. Run: python3 scripts/catalogue-status.py [--csv]
A design counts for a subcategory only when its config names that occasion slug (catalogue.for) or the list maps it (=)."""
import re, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
T = {p.parent.name: p.read_text() for p in (R / 'public/engine/templates').glob('*/config.js')}
made = {}
for i, s in T.items():
    m = re.search(r"\bfor: \[([^\]]*)\]", s)
    for o in re.findall(r"'([^']+)'", m[1] if m else ''): made.setdefault(o, i)
cat, rows = None, []
for l in (R / 'catalogue/master.txt').read_text().splitlines():
    l = l.strip()
    if not l or l[0] == '#': continue
    m = re.match(r'\[(.+?)\] (.+)', l)
    if m: cat = m[1]; continue
    n, s, x = [y.strip() for y in l.split('|')]
    if x.startswith('='): st, d = 'existing', x[1:].strip()
    elif x.startswith('>'): st, d = 'shared', x[1:].strip()
    else: st, d = ('made', made[s]) if s in made else ('needed', '')
    if st == 'existing' and d not in T: st = 'MISSING FILE'
    rows.append((cat, n, s, st, d))
if '--csv' in sys.argv:
    for r in rows: print(','.join(f'"{c}"' for c in r))
else:
    K = ['existing', 'shared', 'made', 'needed']
    print(f"{'category':24}{'listed':>7}" + ''.join(f'{k:>9}' for k in K))
    for c in dict.fromkeys(r[0] for r in rows) | {}: print(f"{c:24}{sum(r[0]==c for r in rows):7}" + ''.join(f'{sum(r[0]==c and r[3]==k for r in rows):9}' for k in K))
    print(f"{'TOTAL':24}{len(rows):7}" + ''.join(f'{sum(r[3]==k for r in rows):9}' for k in K))
if '--md' in sys.argv:   # docs/CATALOGUE_TRACKER.md, the running count per category and per listing
    P = R / 'catalogue/published.txt'; live = set(P.read_text().split()) if P.exists() else set()
    W = lambda r: 'Live' if r[3] in ('existing', 'shared') or r[4] in live else 'Built, in checks' if r[3] == 'made' else 'To do'
    cats = list(dict.fromkeys(r[0] for r in rows)); out = ['# Catalogue tracker', '', 'Made by `python3 scripts/catalogue-status.py --md`. "Live" means published on nyotly.com with a working preview; a listing is never marked live for a database row alone.', '',
        '| Category | Listings | Had a design before | New designs needed | Built | Live now | Still to do |', '|---|---|---|---|---|---|---|']
    def line(n, rs): b = sum(r[3] == 'made' for r in rs); had = sum(r[3] in ('existing', 'shared') for r in rs); return f"| {n} | {len(rs)} | {had} | {len(rs) - had} | {b} | {sum(W(r) == 'Live' for r in rs)} | {sum(r[3] == 'needed' for r in rs)} |"
    out += [line(c, [r for r in rows if r[0] == c]) for c in cats] + [line('**Total**', rows)]
    for c in cats:
        out += ['', f'## {c}', '', '| Listing | Address | Design | Status |', '|---|---|---|---|'] + [f'| {r[1]} | /occasions/{c}/{r[2]} | {r[4] or "-"} | {W(r)} |' for r in rows if r[0] == c]
    (R / 'docs/CATALOGUE_TRACKER.md').write_text('\n'.join(out) + '\n')
