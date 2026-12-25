#!/usr/bin/env python3
"""Living covers: composes a design's cover from numbered parts of its own pictures and cuts out the parts that move.
  python3 scripts/art/live.py scripts/art/round2/<batch>.txt [id …]
Writes assets/cover.svg (the whole picture), stage.svg (what stands still) and live.svg (the moving parts, shown by engine/live.js);
for the laptop picture wide.svg, stage-wide.svg, live-wide.svg. Direction file, one block per design:
  # halloween-001            starts a design            > wide     from here on: the laptop picture
  @ s 10 150 .95             parts come from s(cene), c(over), w(ide), o(riginal cover before round 2) moved by 10,150 and scaled .95
  4-14,20                    parts that stand still, in drawing order
  7 ~sway d=5 a=3 o=50%/0    a part that moves: motion name, seconds, amount, pivot (see engine/live.css); in=drop|rise|grow|fade: how it arrives
  31 |clip 0,200,400,300     only this window of a part (its own units, before moving)
  6{12-20}                   only these children of a part
  fade 500 60 #fff           a veil of the page's colour, thick at the top
  <path …/>                  drawn by hand
The numbers come from scripts/art/parts.py, which also draws them on the picture. Needs lxml, node and sharp (SHARP=/path/to/node_modules)."""
import sys, re, os, json, subprocess, math
from lxml import etree as E
from parts import parts, boxes, masks, grow, T, q, S, lab
DIR = {}
HERE = os.path.dirname(os.path.abspath(__file__))
def load(id, w):
    f = f'{T}{id}/assets/{w}.svg'
    r = E.parse(f, E.XMLParser(huge_tree=True)).getroot(); return r, dict((lab(p), k) for p, k in parts(r)), {e.get('id'): e for e in r.iter() if e.get('id')}
def sel(s, have):
    out = []
    for t in s.split(','):
        t = t.strip()
        if '-' in t:
            a, b = t.split('-'); pre = a.rsplit('.', 1)[0] + '.' if '.' in a else ''; a, b = int(a.split('.')[-1]), int(b.split('.')[-1])
            for i in range(a, b + 1):
                n = f'{pre}{i}'; out += [n] if n in have else sorted((k for k in have if k.startswith(n + '.')), key=lambda k: [int(x) for x in k.split('.')])
        elif t: out += [t] if t in have else sorted((k for k in have if k.startswith(t + '.')), key=lambda k: [int(x) for x in k.split('.')]) or [None]
    assert None not in out, (s, 'no such part'); return out
REF = re.compile(r'(url\(#|href="#)([\w-]+)')
def build(id, lines, kind):
    names = {'c': 'cover', 's': 'scene', 'w': 'wide', 'o': 'cover-r1', 'W': 'wide-r1'}; src = {}; cur, tf = 'c', ''; items = []
    a = f'{T}{id}/assets/'
    for w in ('cover', 'wide'):
        if os.path.exists(a + w + '.svg') and not os.path.exists(f'/tmp/r1/{id}-{w}.svg'):
            os.makedirs('/tmp/r1', exist_ok=True); open(f'/tmp/r1/{id}-{w}.svg', 'w').write(subprocess.run(['git', '-C', HERE, 'show', f'45b3564:public/engine/templates/{id}/assets/{w}.svg'], capture_output=True, text=True, check=True).stdout)
    def get(k):
        if k not in src:
            r = E.parse(f'/tmp/r1/{id}-{names[k]}.svg' if k in 'cw' else a + names[k] + '.svg', E.XMLParser(huge_tree=True)).getroot(); src[k] = (r, dict((lab(p), e) for p, e in parts(r)), {e.get('id'): e for e in r.iter() if e.get('id')})
        return src[k]
    vb = get('w' if kind == 'wide' else 'c')[0].get('viewBox'); par = get('w' if kind == 'wide' else 'c')[0].get('preserveAspectRatio'); W, H = [float(x) for x in vb.split()][2:]
    for l in lines:
        if l.startswith('@'):
            p = l[1:].split(); cur = p[0]; x, y, s = (p[1:] + ['0', '0', '1'][len(p) - 1:])[:3] if len(p) < 4 else p[1:4]; rest = ' '.join(p[4:]); tf = '' if (x, y, s) == ('0', '0', '1') and not rest else f'translate({x} {y})' + (f' scale({s})' if s != '1' else '') + (f' {rest}' if rest else ''); continue
        body, _, mo = l.partition('~'); body, _, clip = body.strip().partition('|clip '); clip = clip.strip(); body = body.strip(); m = None
        if mo: m = dict(re.findall(r'(\w+)=(\S+)', mo)); m['m'] = mo.split()[0]
        if body.startswith('fade '): _, y, h, c, fx, fw = (body.split() + ['0', f'{W:g}'])[:6]; body = f'<linearGradient id="f{len(items)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient><rect x="{fx}" y="{y}" width="{fw}" height="{h}" fill="url(#f{len(items)})"/>'
        if body.startswith('<'): x = body; pre = 'x'; ids = {}
        else:
            r, have, ids = get(cur); pre = cur; k = re.fullmatch(r'([\w.]+)\{(\d+)-(\d+)\}', body)   # 6{0-20}: children 0 to 20 of part 6
            if k: e = have[k[1]]; at = ''.join(f' {a}="{v}"' for a, v in e.attrib.items() if a != 'id'); x = f'<g{at}>' + ''.join(E.tostring(c, with_tail=False).decode() for c in list(e)[int(k[2]):int(k[3]) + 1]) + '</g>'
            else: x = ''.join(E.tostring(have[n], with_tail=False).decode() for n in sel(body, have))
        x = re.sub(r' xmlns(:\w+)?="[^"]*"', '', x)
        if clip: c = clip.split(','); x = f'<svg x="{c[0]}" y="{c[1]}" width="{c[2]}" height="{c[3]}" viewBox="{" ".join(c)}">{x}</svg>'
        if tf and pre != 'x': x = f'<g transform="{tf}">{x}</g>'
        items.append([pre, x, m])
    def closure(txts):
        got = {}
        def need(pre, t):
            for _, k in REF.findall(t):
                if (pre, k) in got or pre == 'x': continue
                s = re.sub(r' xmlns(:\w+)?="[^"]*"', '', E.tostring(src[pre][2][k], with_tail=False).decode()); got[pre, k] = s; need(pre, s)
        for pre, t in txts: need(pre, t)
        return got
    def out(name, its, tag, wrap=None):
        g = closure([(p, x) for p, x, _ in its]); r = lambda p, t: re.sub(r'\bid="', f'id="{tag}{p}', REF.sub(lambda m: f'{m[1]}{tag}{p}{m[2]}', t))
        order = [f'<svg xmlns="{S}" viewBox="{vb}"' + (f' preserveAspectRatio="{par}"' if par else '') + '>', '<defs>' + ''.join(r(p, s) for (p, _), s in g.items()) + '</defs>']
        order += [wrap(i, r(p, x)) if wrap else r(p, x) for i, (p, x, _) in enumerate(its)]; t = ''.join(order) + '</svg>'; E.fromstring(t.encode()); open(a + name + '.svg', 'w').write(t); return len(t)
    sfx = '-wide' if kind == 'wide' else ''
    sizes = [out('wide' if sfx else 'cover', items, 'c')]
    if not any(i[2] for i in items):
        for f in ('stage', 'live'):
            if os.path.exists(a + f + sfx + '.svg'): os.remove(a + f + sfx + '.svg')
        return sizes
    # where each moving part is; standing parts drawn over a moving one must be lifted above it too
    svg = lambda p, x: f'<svg xmlns="{S}" viewBox="{vb}"><defs>{"".join(s for s in closure([(p, x)]).values())}</defs>{x}</svg>'
    J = [(str(i), svg(p, x)) for i, (p, x, _) in enumerate(items)]; B, M = boxes(J, vb), masks(J)
    # a wheel turns about its own middle, also when the edge of the picture cuts it
    V = [float(v) for v in vb.split()]; big = f'{V[0] - V[2]:g} {V[1] - V[3]:g} {3 * V[2]:g} {3 * V[3]:g}'
    wheels = boxes([(k, s.replace(f'viewBox="{vb}"', f'viewBox="{big}"', 1)) for k, s in J if (items[int(k)][2] or {}).get('m') == 'spin' and 'o' not in items[int(k)][2]], big, 2460)
    for k, w in wheels.items():
        b = B.get(k)
        if b and w: items[int(k)][2]['o'] = f'{((w[0] + w[2]) / 2 - b[0] + 2) / (b[2] - b[0] + 4) * 100:.1f}%/{((w[1] + w[3]) / 2 - b[1] + 2) / (b[3] - b[1] + 4) * 100:.1f}%'
    base, live, over = [], [], None   # over: every pixel already covered by a lifted part
    for i, it in enumerate(items):
        b, m = B.get(str(i)), M[str(i)]
        if not b: print('  ! nothing visible:', it[1][:80]); continue
        if it[2] is None and (over is None or not (over & m).any()): base.append(it); continue
        if it[2] is None and live and live[-1][0][2] is None and live[-1][0][0] == it[0]: l, c = live[-1]; live[-1] = ([it[0], l[1] + it[1], None], [min(b[0], c[0]), min(b[1], c[1]), max(b[2], c[2]), max(b[3], c[3])])
        else: live.append((it, b))
        g = grow(m, 1 if it[2] is None else 3); over = g if over is None else over | g
    def wrap(i, x):
        (p, _, m), b = live[i]; m = m or {}; u = 2; bx = [round(b[0] - u, 1), round(b[1] - u, 1), round(b[2] - b[0] + 2 * u, 1), round(b[3] - b[1] + 2 * u, 1)]
        st = ';'.join(filter(None, [f"--d:{m['d']}s" if 'd' in m else '', f"--a:{m['a']}" if 'a' in m else '', f"--w:{m['w']}s" if 'w' in m else '', f"--o:{m['o'].replace('/', ' ')}" if 'o' in m else '', f"--x:{m['x']}" if 'x' in m else '', f"--y:{m['y']}" if 'y' in m else '']))
        return f'<g data-b="{" ".join(map(str, bx))}"' + (f' data-m="{m["m"]}"' if m else '') + (f' data-in="{m["in"]}"' if 'in' in m else '') + (f' data-s="{st}"' if st else '') + f'>{x}</g>'
    sizes += [out('stage' + sfx, base, 's'), out('live' + sfx, [l[0] for l in live], 'L', wrap)]; print(' ', id, kind, 'parts', len(live), 'moving', sum(1 for l in live if l[0][2]), 'bytes', sizes); return sizes
def main():
    want = sys.argv[2:]; blocks = {}; cur = None
    for l in open(sys.argv[1]):
        l = l.split('  //')[0].strip()
        if not l: continue
        if l.startswith('# '): id = l[2:].split()[0]; DIR[id if re.search(r'-\d{3}$', id) else id + '-001'] = l; id = id if re.search(r'-\d{3}$', id) else id + '-001'; cur = blocks.setdefault((id, 'phone'), []); continue
        if l.startswith('> wide'): cur = blocks.setdefault((id, 'wide'), []); continue
        if l.startswith('>'): cur = []; continue
        cur.append(l)
    for (id, k), ls in blocks.items():
        if ls and (not want or id[:-4] in want or id in want): build(id, ls, k)
if __name__ == '__main__': main()
