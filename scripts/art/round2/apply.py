#!/usr/bin/env python3
"""Puts a batch's directions into the designs' configs and themes: python3 scripts/art/round2/apply.py round2/bN.txt
Heading line: # id | leave x,y,zoom | rsvp x,y,width,ratio[,card] | sky .46 | rim .1/.4  (shares of the cover's height that the art keeps: sky for full covers, rim for framed ones)"""
import sys, re, os
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../public/engine/templates/'); cur = None; D = {}
for l in open(sys.argv[1]):
    if l.startswith('# '): p = [x.strip() for x in l[2:].split('|')]; cur = p[0] + '-001'; D[cur] = [dict(x.split(' ', 1) for x in p[1:]), False]
    elif l.startswith('> wide'): D[cur][1] = True
for i, (d, wide) in D.items():
    f = f'{T}{i}/config.js'; t = open(f).read(); t = re.sub(r"^  live: .*\n", '', t, flags=re.M); t = re.sub(r"^(  decor: \{ cover: .*?assets/)cover\.svg", r'\1stage.svg', t, flags=re.M); a = []
    if 'leave' in d: a.append(f"leave: [{', '.join(d['leave'].split(','))}]")
    if 'rsvp' in d: r = d['rsvp'].split(','); a.append(f"rsvp: {{ cam: [{', '.join(r[:3])}], ar: {r[3]}{', card: true' if len(r) > 4 else ''} }}")
    m = re.search(r'^  opening: ', t, re.M); t = t[:m.start()] + f"  live: {chr(39) + 'wide' + chr(39) if wide else 'true'}, acts: {{ {', '.join(a)} }},\n" + t[m.start():]; open(f, 'w').write(t)
    cov = re.search(r"cover: '(\w+)'", t)[1]; f = f'{T}{i}/theme.css'; t = open(f).read(); t = re.sub(r'\n?/\* round 2: the living cover.*?/\* end round 2 \*/\n', '\n', t, flags=re.S); s = f'[data-theme="{i}"] .inv'; r = ''
    if cov == 'full': r = f'{s}{{--sky:{d.get("sky", ".46")}}}@media (max-width:899px){{body{s}[data-lcover=full] .sec-cover .cover-inner{{padding-bottom:14px!important}}}}'
    elif cov == 'frame': a, b = d.get('rim', '.15/.4').split('/'); r = f'{s}{{--rim-t:{a};--rim-b:{b}}}@media (max-width:899px){{body{s}[data-lcover=frame] .sec-cover{{display:grid;grid-template-rows:{float(a) * 100:g}fr {100 - (float(a) + float(b)) * 100:.4g}fr {float(b) * 100:g}fr;justify-content:stretch;align-content:stretch}}body{s}[data-lcover=frame] .sec-cover .cover-inner{{grid-row:2;align-self:center;justify-self:center;width:100%;padding-block:0!important}}}}'   # rows keep their share when long words make the cover taller, just as the picture does
    if r: open(f, 'w').write(t.rstrip('\n') + f'\n/* round 2: the living cover (scripts/art/round2) */\n{r}\n/* end round 2 */\n')
    print(i, cov)
