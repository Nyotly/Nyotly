"""Nikah (nikah-001): a white marble arch with stone inlay (parchin kari). A curtain of roses and jasmine parts on a Mughal garden and two pens sign the nikahnama. No figures."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/nikah-001/assets/')
EM, EM2, RO, RO2, GO = '#1F6B52', '#0F4536', '#C9536E', '#8F2C48', '#B08A3E'
def irose(a, r): return a.sym(ring(8, 0, petal(r, r*.42, a.lin('#E88FA0', RO, a=270), stroke=RO2, sw=.5)) + ring(6, 0, petal(r*.6, r*.3, '#F6C3C9', stroke=RO, sw=.4), 20) + circ(0, 0, r*.17, GO))
def tulip(a, r): return a.sym(petal(r, r*.36, '#D9687F', stroke=RO2, sw=.5) + at(-r*.1, 0, petal(r*.95, r*.26, RO), r=-20) + at(r*.1, 0, petal(r*.95, r*.26, RO), r=20) + circ(0, 0, r*.14, EM))
def buta(a, h):   # the flowering plant carved on Mughal dados, symmetrical, standing on (0,0)
    o = line(f'M0 0V{-h*.8}', EM, 2)
    for s in (-1, 1):
        for y, x, k in ((.12, .3, .34), (.34, .34, .62), (.52, .2, .82)):
            o += line(f'M0 {-h*y}C{s*h*x*.5} {-h*y} {s*h*x*.9} {-h*(y+.02)} {s*h*x} {-h*k}', EM, 1.5) + at(s*h*x, -h*k, irose(a, h*.09) if k != .34 else tulip(a, h*.12), r=s*14)
        for y, r in ((.04, 70), (.2, 58), (.3, 66), (.44, 50), (.62, 44)): o += at(0, -h*y, a.sym(leaf(h*.2, h*.04, '#3E9474', EM)), r=s*r)
    return o + at(0, -h*.84, irose(a, h*.13)) + path(f'M{-h*.18} 0Q0 {-h*.07} {h*.18} 0Z', EM2)
def vine(a, pts, r=9):   # a running inlay: points with roses and leaves between
    d = 'M%.1f %.1f' % pts[0]; o = ''
    for i in range(1, len(pts)):
        (x0, y0), (x1, y1) = pts[i-1], pts[i]; mx, my = (x0+x1)/2, (y0+y1)/2; nx, ny = -(y1-y0), x1-x0; k = .28*(1 if i % 2 else -1); d += f'Q{mx+nx*k:.1f} {my+ny*k:.1f} {x1:.1f} {y1:.1f}'
        an = math.degrees(math.atan2(y1-y0, x1-x0)) + 90
        o += at(mx+nx*k*.5, my+ny*k*.5, a.sym(leaf(r*1.5, r*.36, '#3E9474', EM)), r=an+(50 if i % 2 else -50)) + at(mx+nx*k*.5, my+ny*k*.5, a.sym(leaf(r*1.5, r*.36, '#3E9474', EM)), r=an+(-60 if i % 2 else 60))
    return line(d, EM, 1.3) + o + ''.join(at(x, y, irose(a, r)) for x, y in pts[::2]) + ''.join(at(x, y, circ(0, 0, r*.3, RO) + circ(0, 0, r*.13, '#fff')) for x, y in pts[1::2])
def cypress(a, h): return a.sym(rect(-h*.02, -h*.08, h*.04, h*.08, '#5B4630') + path(f'M0 {-h}C{h*.07} {-h*.75} {h*.13} {-h*.4} {h*.1} {-h*.12}Q0 {-h*.02} {-h*.1} {-h*.12}C{-h*.13} {-h*.4} {-h*.07} {-h*.75} 0 {-h}Z', a.lin('#5E9A80', '#23604C', '#17483A', a=0)) + ''.join(line(f'M{h*x} {-h*y}q{h*.02} {-h*.08} {h*.005} {-h*.16}', '#8CC0A4', .8, o=.5) for x, y in ((-.05, .15), (-.03, .4), (-.06, .3), (-.01, .62), (.02, .2))))
def bush(a, w): 
    r = random.Random(4); o = ell(0, -w*.2, w*.5, w*.26, '#2C6E55') + ell(-w*.2, -w*.28, w*.26, w*.2, '#3B8468') + ell(w*.2, -w*.3, w*.24, w*.2, '#357B60')
    return a.sym(o + ''.join(at(r.uniform(-w*.42, w*.42), -w*r.uniform(.08, .44), circ(0, 0, w*.05, c) + circ(-w*.012, -w*.012, w*.024, '#FBE3E4')) for c in ['#E88FA0', '#F4C4C8', '#D3607A', '#F9E3DE']*6))
def pavilion(a, w):   # a white baradari with three arches and chhatris, on (0,0)
    m = a.lin('#FFFFFF', '#EADFDC', a=0); h = w*.4; o = rect(-w*.54, -w*.04, w*1.08, w*.04, '#E4D6D2') + rect(-w/2, -h, w, h-w*.04, m)
    for x in (-.33, 0, .33): o += at(x*w, -w*.04, path(cusped(w*.24, h*.72, 7), a.lin('#B98E95', '#E9C9C4')))
    o += rect(-w*.54, -h-w*.025, w*1.08, w*.03, '#F7EFEC') + line(f'M{-w*.5} {-h*.92}H{w*.5}', EM, .8)
    def dome(r): return path(f'M{-r} 0C{-r*1.2} {-r*.7} {-r*.4} {-r*1.1} 0 {-r*1.6}C{r*.4} {-r*1.1} {r*1.2} {-r*.7} {r} 0Z', m) + line(f'M0 {-r*1.58}V{-r*2}', GO, 1.2)
    for x in (-.42, .42): o += at(x*w, -h-w*.025, rect(-w*.06, -w*.075, w*.12, w*.02, '#fff') + ''.join(rect(q*w, -w*.07, w*.012, w*.07, '#fff') for q in (-.05, -.006, .038)) + at(0, -w*.07, dome(w*.055)))
    return o + rect(-w*.13, -h-w*.055, w*.26, w*.035, '#fff') + at(0, -h-w*.055, dome(w*.13))
def garden(a, W, hy, by, cx, k=1):   # the charbagh: horizon hy, foreground edge by
    o = path(f'M{cx-W} {hy-10}' + ''.join(f'q{22*k} {-(16+(i*13)%17)*k} {44*k} 0' for i in range(int(2*W/(44*k))+1)) + f'V{hy+6}H{cx-W}Z', '#A9C9B8', o=.75)
    o += rect(cx-W, hy, 2*W, by-hy, a.lin('#BFD8BE', '#7DB08F', '#4E8F72'))
    pers = lambda x0, x1, c, y0=hy+2: path(f'M{cx+x0*.16*k:.1f} {y0}L{cx+x0*k:.1f} {by}H{cx+x1*k:.1f}L{cx+x1*.16*k:.1f} {y0}Z', c)
    o += pers(-118, 118, a.lin('#F3E4DE', '#FBF4F0')) + pers(-70, 70, a.lin('#F8DCD6', '#9CC8C6', '#5FA3A6')) + pers(-78, -70, '#D9C6C0') + pers(70, 78, '#D9C6C0')
    for i in range(5): t = (i+.6)/5; y = hy+4+(by-hy)*t**1.5; w = k*(9+50*t**1.4); o += line(f'M{cx-w*.7} {y}Q{cx} {y+3*t+1} {cx+w*.6} {y}', '#fff', .8+t, o=.55)
    o += at(cx, hy+4, pavilion(a, 118*k)) + at(cx, hy+5, f'<g transform="scale(1 -.5)" opacity=".28">{pavilion(a, 40*k)}</g>')
    for i, t in enumerate((.05, .22, .5)):
        y = hy+6+(by-hy)*t; d = (48+150*t)*k
        for s in (-1, 1): o += at(cx+s*(d+26*k*(1+t)), y+4, bush(a, 34*k), s=1+1.6*t) + at(cx+s*d, y, cypress(a, 100*k), s=.62+1.1*t)
    return o
def flower(a, i): return a.sym(rose(a, 8.4, ('#F6B3BD', '#DF6E86', '#A63A57'))) if i % 6 == 0 else a.sym(rose(a, 6.6, ('#FFF7F2', '#F6D9D6', '#D79AA2'))) if i % 6 == 3 else jasmine(a, 6)
def strand(a, l, off): return line(f'M0 0V{l}', '#7FAE92', 1) + ''.join(at(0, 5+j*11.4, flower(a, j+off)) for j in range(int(l/11.4))) + at(0, l+3, a.sym(petal(-15, 5, '#D3607A') + circ(0, 0, 3, GO)))
def folio(a, w=176):   # the nikahnama: an illuminated page with two signing lines; no words
    h = w*.8; r = random.Random(3); o = rect(-w/2-3, -h+5, w+6, h, '#0c2a20', 4, o=.22) + rect(-w/2, -h, w, h, a.lin('#FFFEFA', '#F6EEE2', a=20), 3)
    o += rect(-w/2+5, -h+5, w-10, h-10, 'none', 2, stroke=EM, sw=5) + rect(-w/2+9, -h+9, w-18, h-18, 'none', 1, stroke=GO, sw=1.1) + rect(-w/2+2, -h+2, w-4, h-4, 'none', 2, stroke=GO, sw=.8)
    n = 11
    for i in range(n): o += ''.join(at(-w/2+5+(w-10)*i/(n-1), y, a.sym(circ(0, 0, 2.2, '#F6C3C9') + circ(0, 0, .8, RO2))) for y in (-h+5, -5))
    for i in range(1, 8): o += ''.join(at(x, -h+5+(h-10)*i/8, a.sym(circ(0, 0, 2.2, '#F6C3C9') + circ(0, 0, .8, RO2))) for x in (-w/2+5, w/2-5))
    o += at(0, -h+13, path(f'M{-w*.3} 0H{w*.3}Q{w*.24} 19 0 25Q{-w*.24} 19 {-w*.3} 0Z', EM2) + path(f'M{-w*.27} 0H{w*.27}Q{w*.21} 15 0 21Q{-w*.21} 15 {-w*.27} 0Z', 'none', stroke=GO, sw=.8) + at(0, 9, irose(a, 7)) + ''.join(at(s*17, 7, a.sym(leaf(11, 3, '#5FB08F', EM)), r=s*82) for s in (-1, 1)))
    for j in range(5): o += line(f'M{-w*.36} {-h*.62+j*8}H{w*(.36 if j < 4 else r.uniform(-.05, .1))}', '#9AA79E', 1.1, o=.55, dash='7 2 13 3 4 2')
    return o + ''.join(line(f'M{s*w*.21-w*.15} {-h*.16}H{s*w*.21+w*.15}', EM, .9) for s in (-1, 1))
def sig(a, w, seed, cls):   # a pen flourish in small pieces, inked one after the other
    r = random.Random(seed); x = -w/2; o = ''; n = 9
    for i in range(n): dx = w/n; up = r.uniform(5, 11)*(1.5 if i in (0, 5) else 1); o += f'<path class="ink" style="--i:{i}" d="M{x:.1f} 0C{x+dx*.1:.1f} {-up:.1f} {x+dx*1.3:.1f} {-up:.1f} {x+dx*.7:.1f} {-1.5:.1f}Q{x+dx*.8:.1f} 1.5 {x+dx:.1f} 0" fill="none" stroke="#143F33" stroke-width="1.5" stroke-linecap="round"/>'; x += dx
    return g(cls, o)
def pen(a, l=92, c=(EM2, '#3E9474')):   # nib at (0,0), leaning right
    b = a.lin(c[0], c[1], c[0], a=0); return at(0, 0, path('M0 0L-3.2 -12Q0 -15 3.2 -12Z', a.lin('#F2DA9C', GO)) + line('M0 -1V-8', '#5c4316', .6) + rect(-4, -17, 8, 5, GO, 1) + rect(-4.4, -l*.62, 8.8, l*.62-16, b, 2) + rect(-5, -l*.66, 10, 4, GO, 1) + path(f'M-4.6 {-l*.66}L-3.6 {-l}Q0 {-l-4} 3.6 {-l}L4.6 {-l*.66}Z', b) + line(f'M-1.6 {-l*.6}V-20', '#fff', 1, o=.4), r=28)
def gulabpash(a, h=112):   # rose-water sprinkler, on (0,0)
    m = a.lin('#8E9C98', '#FFFFFF', '#C3CFCB', '#7E8F8A', a=0); return shadow(h*.2, 5, .3) + path(f'M{-h*.13} 0H{h*.13}L{h*.05} {-h*.08}C{h*.26} {-h*.12} {h*.26} {-h*.4} {h*.05} {-h*.46}L{h*.022} {-h*.9}H{-h*.022}L{-h*.05} {-h*.46}C{-h*.26} {-h*.4} {-h*.26} {-h*.12} {-h*.05} {-h*.08}Z', m) + ell(0, -h*.46, h*.075, h*.016, GO) + ell(0, -h*.08, h*.07, h*.014, GO) + ell(0, -h*.7, h*.05, h*.012, GO) + circ(0, -h*.94, h*.05, m) + circ(0, -h*1, h*.014, GO) + at(0, -h*.26, irose(a, h*.09)) + ''.join(at(s*h*.09, -h*.26, a.sym(leaf(h*.1, h*.025, '#3E9474', EM)), r=s*90) for s in (-1, 1))
def bowl(a, w=84):
    r = random.Random(8); m = a.lin('#8E9C98', '#FFFFFF', '#C3CFCB', '#7E8F8A', a=0)
    o = shadow(w*.42, 5, .3) + ''.join(at(r.uniform(-w*.36, w*.36), -w*.42-r.uniform(0, w*.16)*(1), a.sym(rose(a, w*.12, c)), r=r.uniform(0, 300)) for c in [('#F6B3BD', '#DF6E86', '#A63A57'), ('#FFF7F2', '#F6D9D6', '#D79AA2'), ('#E8899B', '#C9536E', '#8F2C48')]*4)
    return o + path(f'M{-w*.48} {-w*.42}C{-w*.42} {-w*.1} {-w*.16} {-w*.06} {-w*.13} {-w*.03}L{-w*.2} 0H{w*.2}L{w*.13} {-w*.03}C{w*.16} {-w*.06} {w*.42} {-w*.1} {w*.48} {-w*.42}Q0 {-w*.32} {-w*.48} {-w*.42}Z', m) + line(f'M{-w*.44} {-w*.32}Q0 {-w*.2} {w*.44} {-w*.32}', GO, 1.2)
def table(a, W, y, H): return rect(0, y, W, H-y, a.lin('#FDFBF8', '#E6DDD6')) + rect(0, y, W, 5, '#fff') + rect(0, y+5, W, 3, '#CFC2BA')
def wall(a, W, H, arch, cx, cy):   # marble with an arch-shaped opening
    m = a.lin('#FBF9F6', '#F1ECE7', '#E7DFD9', a=35); o = f'<path fill-rule="evenodd" d="M0 0H{W}V{H}H0Z{arch}" fill="{m}"/>'
    return o
def shift(d, x, y):   # cusped() data moved to (x, y): only absolute M, V, A and Z occur
    o = []
    for c, v in re.findall(r'([MVAZ])([^MVAZ]*)', d):
        n = [float(t) for t in re.split(r'[ ,]+', v.strip()) if t]
        o.append(c + (f'{n[0]+x:.1f} {n[1]+y:.1f}' if c == 'M' else f'{n[0]+y:.1f}' if c == 'V' else f'{n[0]} {n[1]} 0 0 1 {n[5]+x:.1f} {n[6]+y:.1f}' if c == 'A' else ''))
    return ''.join(o)
SKY = ('#FBE9E1', '#F9DAD4', '#F6E4D2')
def scene(a):
    W, H = 400, 820; cy, aw, ah = 640, 300, 416
    a.add(rect(0, 200, W, 460, a.lin(*SKY)), g('sunG', at(200, 440, glow(a, 170, '#FFF3D6', .95))), g('gard', garden(a, 240, 476, 660, 200, 1.02)))
    arch = shift(cusped(aw, ah, 9), 200, cy); cp = a.clip(path(arch)); L = ''
    n = 18
    for i in range(n):
        x = 60 + i*280/(n-1); s = 0 if i < n/2 else 1; j = i if not s else n-1-i; tx = 58+j*4.4 if not s else 342-j*4.4
        L += g(f'st', at(x, 214, strand(a, 372+(i*37) % 26, i)), st=f'--dx:{tx-x:.0f}px;--rr:{(j-4)*(.5 if s else -.5):.1f}deg;--j:{j}')
    a.add(f'<g clip-path="{cp}">{L}</g>', wall(a, W, H, arch, 200, cy))
    a.add(path(arch, 'none', stroke='#C9BBB2', sw=5), path(arch, 'none', stroke='#fff', sw=2.4), rect(30, 206, 340, 440, 'none', stroke=EM, sw=2.4), rect(24, 200, 352, 452, 'none', stroke=GO, sw=.9))
    for s in (1, -1):   # spandrels and side bands
        a.add(at(200, 0, vine(a, [(-159, 330), (-154, 296), (-146, 262), (-122, 238), (-92, 222), (-58, 217)], 9.5), sx=s), at(200, 0, vine(a, [(-187.5, 690-i*30) for i in range(17)], 5), sx=s))
    a.add(g('blooms', *(at(200+s*x, y, g('bl', irose(a, r) , st=f'--i:{i}')) for i, (x, y, r) in enumerate(((144, 224, 15), (118, 220, 10), (150, 252, 10))) for s in (-1, 1))))
    a.add(table(a, W, 640, H), at(56, 676, gulabpash(a, 126)), at(346, 678, bowl(a, 80)))
    a.add(''.join(at(x, 812, buta(a, 104)) for x in (64, 336)), rect(0, 690, W, 1.4, GO), at(200, 700, shadow(104, 8, .22)), at(200, 700, folio(a, 184)))
    for s, c in ((-1, 'a'), (1, 'b')): a.add(at(200+s*38.6, 676, sig(a, 48, 5 if s < 0 else 9, 'sig sg'+c)), g('pen pn'+c, at(200+s*38.6-24, 676, pen(a, 92, (EM2, '#3E9474') if s < 0 else (RO2, '#D9687F')))))
def cover(a, W=400, H=820):
    big = W > 500; cx = W/2; hy = H*(.76 if big else .72); k = 1.9 if big else 1.12
    a.add(rect(0, 0, W, H, a.lin('#FBF3EE', '#FAE3DD', '#F8DFD2')), at(cx, hy-20, glow(a, 330 if big else 190, '#FFF6E0', .95)), garden(a, W*.6, hy, H+2, cx, k))
    if big:
        for s in (-1, 1):
            for i, x in enumerate((236, 330, 424, 518, 612, 706)): a.add(at(cx+s*x, hy+8, cypress(a, 100), s=1.05), at(cx+s*(x+46), hy+16, bush(a, 34), s=2.1))
            a.add(path(f'M{cx+s*200} {hy+46}H{cx+s*720}V{hy+70}H{cx+s*250}Z', '#F6E9E4'), path(f'M{cx+s*250} {hy+70}H{cx+s*720}V{hy+76}H{cx+s*262}Z', '#D3C0BA'))
            for x, k2 in ((560, 1.3), (680, 1.5)): a.add(at(cx+s*x, hy+205, bush(a, 34), s=5.4*k2/1.3), at(cx+s*(x-10), hy+190, cypress(a, 100), s=2.3*k2/1.3))
    r = 13
    for s in (1, -1):
        a.add(at(cx, 0, ''.join(at(-cx+4+i*13, -20-(i % 3)*6, strand(a, (H*.62 if big else 470)-i*(34 if big else 60)+(i*31) % 24, i), r=-.6*i) for i in range(r//2 if not big else 13)) , sx=s))
    n = int(W/12)
    a.add(''.join(at(6+i*W/n, 4+(i*7) % 5, flower(a, [0, 1, 3, 2][i % 4]), s=1.25) for i in range(n+1)))
a = Art(400, 820); scene(a); a.save(OUT+'scene.svg')
a = Art(400, 820); cover(a); a.save(OUT+'cover.svg')
a = Art(1440, 900); cover(a, 1440, 900); a.save(OUT+'wide.svg')
a = Art(240, 40); a.add(vine(a, [(14, 20), (44, 20), (74, 20)], 5), vine(a, [(226, 20), (196, 20), (166, 20)], 5), at(120, 20, ring(4, 0, a.sym(leaf(17, 5, '#3E9474', EM)), 45)), at(120, 20, irose(a, 13))); a.save(OUT+'divider.svg')
