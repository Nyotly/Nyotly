#!/usr/bin/env python3
"""Small moving pictures for the parts of the page, cut from each design's own art.
  python3 scripts/art/sections.py [id …]       (directions: scripts/art/round3/sections.txt)
Writes assets/parts.svg (one group per piece) and the design's `parts` line in config.js; shown by engine/parts.js.
Needs lxml, node and sharp (SHARP=/path/to/node_modules)."""
import sys, re, os, subprocess
from concurrent.futures import ThreadPoolExecutor
from lxml import etree as E
from parts import parts, boxes, T, S, lab
from live import REF, HERE
KEY = {'i': 'invite', 'e': 'events', 'v': 'venue', 'n': 'info'}
AT = {'S': 'stand', 'H': 'seal', 'T': 'top', 'B': 'big', 'L': 'left', 'R': 'right'}
# letter: motion, seconds, amount, pivot
MO = {'s': ('sway', 5, 5, ''), 'r': ('rock', 5, 2.5, ''), 'b': ('breathe', 4.5, .045, '50% 100%'), 'f': ('float', 5.5, 6, ''), 'e': ('breathe', 4, .06, ''), 'h': ('hop', 4.5, 9, ''), 'w': ('wave', 5, 10, '50% 90%'), 'p': ('spin', 26, 360, ''),
      'm': ('swim', 7, 8, ''), 'l': ('flame', 1.7, 0, ''), 'd': ('drum', 1.1, 2.5, ''), 't': ('turn', 5.5, 5, ''), 'g': ('glow', 4, .3, ''), 'k': ('flap', 4, 7, ''), '-': None}
nons = lambda t: re.sub(r' xmlns(:\w+)?="[^"]*"', '', t)
def source(id, k):
    f = f'{T}{id}/assets/' + ('scene.svg' if k == 's' else 'cover.svg')
    if k == 'c':   # the cover's numbers are those of the picture before round 2 took it apart
        p = f'/tmp/r1/{id}-cover.svg'
        if not os.path.exists(p): os.makedirs('/tmp/r1', exist_ok=True); open(p, 'w').write(subprocess.run(['git', '-C', HERE, 'show', f'45b3564:public/engine/templates/{id}/assets/cover.svg'], capture_output=True, text=True, check=True).stdout)
        f = p
    r = E.parse(f, E.XMLParser(huge_tree=True)).getroot(); return r.get('viewBox'), {lab(p): e for p, e in parts(r)}, {e.get('id'): e for e in r.iter() if e.get('id')}
def build(line):
    id, *todo = line.split(); id += '-001'; src = {}; jobs = []; out = []; look = {}
    get = lambda k: src.setdefault(k, None) or src.__setitem__(k, source(id, k)) or src[k]
    def closure(k, t, got):
        for _, n in REF.findall(t):
            if (k, n) not in got: got[k, n] = s = nons(E.tostring(get(k)[2][n], with_tail=False).decode()); closure(k, s, got)
        return got
    for t in todo:
        m = re.fullmatch(r'([ievn]):(\S+)([TBLRSH])([a-z-])', t); look[KEY[m[1]]] = AT[m[3]]
        for i, p in enumerate(m[2].split('+')):
            k, n = p[0], p[1:]; x = nons(E.tostring(get(k)[1][n], with_tail=False).decode()); jobs.append((f'{len(out)}', k, x)); out.append((KEY[m[1]], MO[m[4]], i, k, x))
    B = {}
    for k in src:   # measured on a page three times as large, so that a piece the edge used to cut is measured whole
        V = [float(v) for v in src[k][0].split()]; big = f'{V[0] - V[2]:g} {V[1] - V[3]:g} {3 * V[2]:g} {3 * V[3]:g}'
        B |= boxes([(n, f'<svg xmlns="{S}" viewBox="{big}"><defs>{"".join(closure(k, x, {}).values())}</defs>{x}</svg>') for n, q, x in jobs if q == k], big, 2460)
    got = {}; [closure(k, x, got) for _, _, _, k, x in out]
    name = lambda k, t: re.sub(r'\bid="', f'id="p{k}', REF.sub(lambda m: f'{m[1]}p{k}{m[2]}', t))
    g = ''
    for n, (sec, mo, i, k, x) in enumerate(out):
        b = B[str(n)]; w, h = b[2] - b[0] + 2, b[3] - b[1] + 2; st = f'--ar:{w / h:.3f}'
        if mo: st += f';--d:{mo[1] * (1 + .13 * i):.3g}s;--a:{-mo[2] if i % 2 and mo[0] in ("sway", "rock", "turn", "wave") else mo[2]}' + (f';--o:{mo[3]}' if mo[3] else '')
        g += f'<g data-sec="{sec}" data-b="{b[0] - 1:.1f} {b[1] - 1:.1f} {w:.1f} {h:.1f}"' + (f' data-m="{mo[0]}"' if mo else '') + f' data-s="{st}">{name(k, x)}</g>'
    t = f'<svg xmlns="{S}" viewBox="{get(out[0][3])[0]}"><defs>' + ''.join(name(k, s) for (k, _), s in got.items()) + f'</defs>{g}</svg>'; E.fromstring(t.encode())
    open(f'{T}{id}/assets/parts.svg', 'w').write(t)
    c = open(f'{T}{id}/config.js').read(); c = re.sub(r'\n  parts: \{[^\n]*', '', c); new = '\n  parts: { ' + ', '.join(f"{a}: '{b}'" for a, b in look.items()) + ' },'
    m = re.search(r'\n  live: ', c) or re.search(r'\n  opening: ', c); assert m, id
    open(f'{T}{id}/config.js', 'w').write(c[:m.start()] + new + c[m.start():]); return id, len(out), len(t)
def main():
    want = sys.argv[1:]; L = [l.strip() for l in open(HERE + '/round3/sections.txt') if l.strip() and l[0] != '#']; L = [l for l in L if not want or l.split()[0] in want]
    def safe(l):
        try: return build(l)
        except BaseException as e: return l.split()[0], 'FAILED', repr(e)[:200]
    R = list(ThreadPoolExecutor(4).map(safe, L)); [print(*r) for r in R if r[1] == 'FAILED' or r[2] > 60000]; ok = [r for r in R if r[1] != 'FAILED']
    print(len(ok), 'designs,', sum(r[1] for r in ok), 'pieces, middle size', sorted(r[2] for r in ok)[len(ok) // 2])
if __name__ == '__main__': main()
