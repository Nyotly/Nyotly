"""Retirement party (retirement-party-001): a necktie hangs on the cord of an office blind. Pull it: the blind gathers up, the clock loses
its hands and becomes the sun, the office fades and the beach that was outside all along is simply there."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/retirement-party-001/assets/')
INK, TEAL, CORAL, CREAM = '#22313C', '#1F7F78', '#E8705A', '#FFF6E4'
def tie(a, l=190, c=('#B23A48', '#7E2230')):   # hangs from 0,0 (top of the knot)
    w = l*.105; d = f'M{-w*.42} {l*.12}L{-w} {l*.86}L0 {l}L{w} {l*.86}L{w*.42} {l*.12}Z'; cp = a.clip(path(d))
    o = path(d, a.lin(c[1], c[0], c[0], c[1], a=0)) + f'<g clip-path="{cp}">' + ''.join(line(f'M{-w*1.4} {l*(.2+i*.105)}L{w*1.4} {l*(.08+i*.105)}', '#F2C9A0' if i % 2 else '#E98C7C', 3.2 if i % 2 else 1.6, o=.85) for i in range(10)) + path(f'M0 {l*.1}V{l}L{w} {l*.86}L{w*.42} {l*.1}Z', '#3B0D16', o=.18) + '</g>'
    return o + path(f'M{-w*.62} 0H{w*.62}L{w*.42} {l*.13}H{-w*.42}Z', a.lin(c[0], c[1], a=20)) + line(f'M{-w*.3} {l*.03}L{-w*.12} {l*.11}', '#F2C9A0', 1.4, o=.6)
def clock_face(r=54): return ''.join(at(*pt(r*.8, i*30), rect(-r*(.09 if i % 3 == 0 else .05), -r*.03, r*(.18 if i % 3 == 0 else .1), r*(.07 if i % 3 == 0 else .045), INK, 1), r=i*30) for i in range(12))
def hand(l, w): return path(f'M{-w} {l*.16}L{-w*.8} {-l*.9}L0 {-l}L{w*.8} {-l*.9}L{w} {l*.16}Z', INK)
def deckchair(a, s=1, stripes=(CREAM, CORAL, CREAM, TEAL, CREAM, CORAL, CREAM)):   # three-quarter view, stands on 0,0, looks to the left
    dx, dy = 52, -17; wd, wl = '#8A5A34', '#C98F58'
    rail = lambda x, y, c: line(f'M{62+x} {-138+y}L{-62+x} {y}', c, 6.5) + line(f'M{-72+x} {-66+y}L{54+x} {y}', c, 6.5) + line(f'M{40+x} {-113+y}L{30+x} {-12+y}', c, 4)
    o = at(10, 2, shadow(92, 13, .22, '#5A4326')) + rail(dx, dy, wd) + line(f'M62 -138L{62+dx} {-138+dy}M-72 -66L{-72+dx} {-66+dy}M-62 0L{-62+dx} {dy}M54 0L{54+dx} {dy}', wd, 6)
    c = lambda t: f'{62+dx*t:.1f} {-138+dy*t:.1f}C{34+dx*t:.1f} {-60+dy*t:.1f} {2+dx*t:.1f} {-26+dy*t:.1f} {-72+dx*t:.1f} {-66+dy*t:.1f}'
    r = lambda t: f'{-72+dx*t:.1f} {-66+dy*t:.1f}C{2+dx*t:.1f} {-26+dy*t:.1f} {34+dx*t:.1f} {-60+dy*t:.1f} {62+dx*t:.1f} {-138+dy*t:.1f}'
    n = len(stripes); o += ''.join(path(f'M{c(i/n)}L{r((i+1)/n)}Z', f) for i, f in enumerate(stripes)) + path(f'M{c(0)}L{r(1)}Z', a.lin(('#22313C', 0, 0), ('#22313C', .62, .26), ('#22313C', 1, .04), a=120))
    return at(0, 0, o + rail(0, 0, wl) + line('M61 -138L-61 -1M-71 -66L53 -1', '#E9BD85', 1.6, o=.8), s=s)
def parasol(a, r=92, c=(TEAL, CREAM)):   # canopy centred on 0,0; pole runs down
    o = rect(-2.6, -r*.5, 5.2, r*2.1, a.lin('#C9A27A', '#8A5A34', a=0)); n = 7; xs = [-r + 2*r*i/n for i in range(n+1)]
    for i in range(n): o += path(f'M0 {-r*.62}Q{xs[i]*.86} {-r*.5} {xs[i]} 0Q{(xs[i]+xs[i+1])/2} {-r*.1} {xs[i+1]} 0Q{xs[i+1]*.86} {-r*.5} 0 {-r*.62}Z', c[i % 2])
    return o + path(f'M0 {-r*.62}Q{r*.86} {-r*.5} {r} 0L{r*.3} {-r*.04}Q{r*.4} {-r*.4} 0 {-r*.62}Z', INK, o=.12) + circ(0, -r*.65, 4, CORAL)
def shoe(a): return path('M-22 0C-24 -12 -18 -19 -10 -20C-7 -16 0 -15 4 -19C10 -12 24 -12 28 -5V0Z', a.lin('#4A3A34', '#1F1715')) + rect(-23, -1, 52, 4, '#120D0C', 2) + line('M-2 -15L4 -10M2 -17L9 -11', '#D8C7B4', 1.4) + ell(-9, -20, 7, 2.4, '#0E0A09')
def tumbler(h=30): w = h*.34; return path(f'M{-w} {-h}L{-w*.78} 0H{w*.78}L{w} {-h}Z', '#fff', o=.55) + path(f'M{-w*.94} {-h*.74}L{-w*.76} {-h*.05}H{w*.76}L{w*.94} {-h*.74}Z', '#C98A4B') + ell(0, -h*.74, w*.94, h*.08, '#E8BE8A') + ell(0, -h, w, h*.08, 'none', stroke='#fff', sw=1.2)
def specs(c=INK): return circ(-9, 0, 7, '#fff', fo=.35, stroke=c, sw=2) + circ(9, 0, 7, '#fff', fo=.35, stroke=c, sw=2) + line('M-2 -1q2 -2 4 0M-16 -1l-5 -4M16 -1l5 -4', c, 2)
def book(c, d, w=64, h=11): return rect(-w/2, -h, w, h, c, 2) + rect(-w/2+3, -h+3, w-3, h-6, '#FBF1DC', 1) + rect(-w/2, -h, 7, h, d, 2)
def boat(s=1): return at(0, 0, path('M-26 0Q0 6 30 -4L24 9H-20Z', '#9A4B32') + line('M0 1V-44', '#6B4423', 2) + path('M2 -43Q26 -22 22 -5L2 -3Z', CREAM) + path('M-2 -36L-18 -4L-2 -3Z', '#F3C98B'), s=s)
def gull(s=1): return at(0, 0, line('M-12 -3Q-6 -9 0 0Q6 -9 12 -3', '#4C6A70', 2), s=s)
def sea(a, W, y, y2, foam=True):
    o = rect(0, y, W, y2-y+30, a.lin('#A9DDCF', '#5FBBAE', '#2F9A92')); r = a.rng
    o += ''.join(line(f'M{r.uniform(-10, W):.0f} {y+6+(y2-y)*(i/26)**1.3:.0f}h{r.uniform(8, 20)+i*1.6:.0f}', '#fff', 1.1+i*.04, o=round(r.uniform(.25, .7), 2)) for i in range(26))
    k = max(3, round(W/130)); wv = lambda dy, A: f'M-20 {y2+dy}' + ''.join(f'q{(W+40)/k/2:.1f} {A if i % 2 else -A*.6} {(W+40)/k:.1f} 0' for i in range(k)) + f'V{y2+60}H-20Z'
    return o + path(wv(-7, 16), '#fff', o=.5) + path(wv(0, 16), '#fff') + path(wv(7, 15), '#E3CFA6') + path(wv(13, 14), a.lin('#EED9B0', '#F6E6C6', a=90))
def headland(x, y, w, h, c, c2): return path(f'M{x} {y}C{x+w*.18} {y-h*.3} {x+w*.24} {y-h} {x+w*.45} {y-h*.9}S{x+w*.7} {y-h*.3} {x+w} {y}Z', c) + path(f'M{x+w*.34} {y}C{x+w*.4} {y-h*.4} {x+w*.42} {y-h*.8} {x+w*.45} {y-h*.9}S{x+w*.7} {y-h*.3} {x+w} {y}Z', c2, o=.5)
def ridge(W, y, hs, c):   # soft hills from point heights
    n = len(hs)-1; p = [(W*i/n, y-h) for i, h in enumerate(hs)]; d = f'M0 {y}L0 {p[0][1]}'
    for (x1, y1), (x2, y2) in zip(p, p[1:]): d += f'C{(x1+x2)/2:.0f} {y1} {(x1+x2)/2:.0f} {y2} {x2:.0f} {y2}'
    return path(d + f'V{y+2}H0Z', c)
def lounge(a, s=1):   # chair, parasol, crate table, shoes; stands on 0,0
    o = at(74, -148, parasol(a, 100), r=9) + deckchair(a, 1.02) + at(96, -147, tie(a, 78))
    crate = shadow(34, 5, .2, '#5A4326') + rect(-28, -34, 56, 34, '#B98350', 2) + ''.join(rect(-28, -34+i*12, 56, 9, '#D9A66C', 1) for i in range(3)) + rect(-28, -34, 5, 34, '#8A5A34') + rect(23, -34, 5, 34, '#8A5A34')
    o += at(-124, 4, crate + at(-6, -34, book('#E8705A', '#B94A38', 40, 9)) + at(-6, -43, book('#2B7A78', '#195450', 36, 8)) + at(18, -34, tumbler(27)) + at(-6, -54, specs(), s=.72))
    return at(0, 0, o, s=s)
def tuft(): return ell(0, 4, 44, 9, '#EBD3A4') + ''.join(line(f'M{x} 2Q{x*1.2} {-h*.6} {x*1.9} {-h}', c, 2.4) for x, h, c in ((-20, 14, '#4E9A78'), (-13, 22, '#1F6B58'), (-6, 26, '#4E9A78'), (3, 28, '#1F6B58'), (10, 22, '#4E9A78'), (18, 16, '#1F6B58')))
def prints(pts): return ''.join(at(x, y, ell(0, 0, 4, 8, '#C9AE7E', o=.75) + ell(0, -10, 3.4, 2, '#C9AE7E', o=.6), r=r, s=s) for x, y, r, s in pts)
def beach(a, W, H, hz, sh, sky):
    a.add(rect(0, 0, W, H, a.lin(*sky)))
def scene(a):
    beach(a, 400, 820, 478, 598, (('#A6DDD3', 0), ('#CDEBDD', .3), ('#FFE8C4', .58)))
    for x, y, w in ((78, 288, 84), (330, 250, 96)): a.add(at(x, y, g('rtcl', cloud(w, '#FFFDF5', .85))))
    a.add(g('rtsun', at(200, 252, glow(a, 170, '#FFE08A', .8) + circ(0, 0, 54, a.rad('#FFF6D0', '#FFD064')))))
    a.add(ridge(400, 480, (60, 44, 72, 40, 58, 92, 70), '#9CCBC0'), ridge(400, 480, (88, 62, 20, 4, 14, 44, 66), '#5E9E8F'), ridge(400, 480, (52, 34, 6, 0, 0, 16, 40), '#37786C'))
    a.add(sea(a, 400, 478, 598), rect(0, 620, 400, 200, a.lin('#F6E6C6', '#E9CF9E')), at(118, 512, g('rtboat', boat(.8))))
    a.add(*(at(x, y, gull(s)) for x, y, s in ((92, 392, .9), (122, 378, .7), (300, 402, .75))))
    a.add(at(14, 676, palm(a, 330, ('#4E9A78', '#1F6B58'))), at(22, 676, tuft()), prints(((150, 768, 20, 1.1), (172, 752, 24, 1), (166, 734, 20, .9), (188, 722, 26, .85))))
    a.add(at(226, 706, lounge(a, 1.02)), at(52, 758, at(0, 2, shadow(34, 5, .2, '#5A4326')) + at(20, -5, shoe(a), s=.92) + shoe(a)))
    a.add(at(362, 760, path('M-16 0L-11 -5L-13 -13L-4 -10L0 -18L4 -10L13 -13L11 -5L16 0L7 3L0 10L-7 3Z', '#EFA27E') + circ(0, -4, 2, '#C9603E')))
    # ── the office ──
    x0, x1, y0, y1 = 62, 338, 336, 566; hole = f'M{x0} {y0}V{y1}H{x1}V{y0}Z'
    wall = path(f'M-60 -60H460V880H-60Z{hole}', a.lin('#5A6B79', '#43525F', '#33404B'), rule='evenodd')
    panel = ''.join(rect(x, -60, 1.4, 940, '#22313C', o=.22) for x in (22, 378)) + path(f'M-60 -60H460V{y0-90}Q200 {y0-150} -60 {y0-40}Z', '#fff', o=.04)
    fr = path(f'M{x0-13} {y0-13}H{x1+13}V{y1+8}H{x0-13}Z{hole}', a.lin('#D7DEE2', '#A9B5BD'), rule='evenodd') + rect(x0, y0, 5, y1-y0, INK, o=.28) + rect(198, y0, 5, y1-y0, '#BCC7CE') + rect(x0-24, y1+4, x1-x0+48, 13, a.lin('#EEF2F3', '#B4C0C7'), 2) + rect(x0-20, y1+17, x1-x0+40, 7, INK, o=.25)
    n = 19; ph = 11.8; slat = a.sym(rect(x0+3, 0, x1-x0-6, ph+.8, a.lin('#F3EFE4', '#CFCBBD')) + rect(x0+3, ph-1.2, x1-x0-6, 1.6, '#77818A', o=.7))
    bl = ''.join(f'<g class="rtsl" style="--i:{i}"><g transform="translate(0 {y0+8+i*ph:.1f})">{slat}</g></g>' for i in range(n))
    rail = f'<g class="rtsl" style="--i:{n}">{rect(x0+3, y0+8+n*ph, x1-x0-6, 8, "#8C979F", 2)}</g>'
    cords = ''.join(line(f'M{x} {y0}V{y0+12}', '#8C979F', 1.5) for x in (100, 300))
    tieg = g('rttie', line(f'M276 {y0-2}V{y0+48}', '#F3EFE4', 2.4), at(276, y0+50, path('M-15 14L-22 190L-4 206L14 188L10 14Z', INK, o=.22) + tie(a, 196)), at(276, y0+48, circ(0, 0, 5, '#F2C14E', stroke='#8A5A12', sw=1)))
    a.add(g('rtoff', wall, panel, fr), g('rtblind', bl, rail, cords), g('rthead', rect(x0-4, y0-6, x1-x0+8, 15, a.lin('#EEF2F3', '#A2AEB6'), 3)))
    c = lambda *x: at(200, 252, ''.join(x))
    a.add(g('rtclock', c(circ(4, 7, 60, INK, o=.3), circ(0, 0, 60, a.lin('#2C3A45', '#16202A')), circ(0, 0, 54, a.rad('#FFFDF4', '#EDE6D2')), clock_face())), g('rtmin', c(hand(42, 2.6)), svg_origin=True), g('rthr', c(at(0, 0, hand(29, 3.6), r=176)), svg_origin=True), g('rtpin', c(circ(0, 0, 4.4, CORAL))))
    a.add(tieg)
    wood = a.lin('#A9713F', '#7C4C28'); d = rect(-20, 640, 440, 200, a.lin('#6E4224', '#4A2A16')) + rect(-20, 622, 440, 20, wood, 2) + rect(-20, 622, 440, 4, '#D9A66C', o=.8) + rect(-20, 642, 440, 9, '#1D0F08', o=.35)
    for x, w in ((14, 116), (142, 116), (270, 116)): d += rect(x, 662, w, 96, a.lin('#8A5530', '#6A3E20'), 3) + rect(x+3, 665, w-6, 90, 'none', 2, stroke='#B27A48', sw=1, so=.6) + rect(x+w/2-15, 698, 30, 6, '#D7BE8A', 3)
    files = ''.join(at(dx, -i*12, rect(-46, -12, 92, 12, cc, 1) + rect(-44, -9, 90, 5, '#FBF1DC') + line('M10 -12V0', '#C9382F', 3)) for i, (cc, dx) in enumerate((('#C7A36A', 0), ('#8FA3A8', 5), ('#D9B57C', -4), ('#B98350', 3)))) + path('M6 -48q8 -14 18 -6q-8 8 -18 6q-12 -10 -20 0q8 8 20 0', 'none', stroke='#C9382F', sw=2.4)
    pens = at(0, 0, at(-9, -62, pencil(a, 50), r=172) + at(8, -58, pencil(a, 50, ('#3E8FB0', '#2A6680')), r=188) + at(0, -66, pencil(a, 50, ('#C94F42', '#96352B')), r=180) + rect(-13, -30, 26, 30, a.lin('#2C3A45', '#53636F', '#22313C', a=0), 3))
    phone = rect(-34, -20, 68, 20, a.lin('#C94F42', '#96352B'), 5) + path('M-28 -20L-20 -36H20L28 -20Z', '#B5443A') + circ(0, -25, 9, '#FBF1DC') + at(0, -25, ring(8, 6, circ(0, 0, 1.3, INK))) + path('M-40 -38Q0 -56 40 -38L38 -28H24L20 -37Q0 -44 -20 -37L-24 -28H-38Z', a.lin('#D9604F', '#9C382D'))
    stamp = rect(-14, -8, 28, 8, '#22313C', 2) + path('M-10 -8Q-3 -14 -4 -22Q-9 -34 0 -36Q9 -34 4 -22Q3 -14 10 -8Z', a.lin('#D9A66C', '#8A5A34', a=0))
    d += at(74, 622, shadow(54, 5, .35) + files) + at(156, 622, pens) + at(322, 622, shadow(42, 5, .35) + phone) + at(222, 622, stamp)
    a.add(g('rtdesk', d))
def cover(a, W=400, H=820, wide=False):
    k = W/400; hz, sh = (592, 662) if not wide else (640, 745)
    a.add(rect(0, 0, W, H, a.lin(('#BFE7DC', 0), ('#DDF1E2', .4), ('#FFEFD3', .68))))
    a.add(at(W*(.74 if not wide else .8), hz-(24 if not wide else 60), glow(a, 200, '#FFD98A', .8) + circ(0, 0, 44 if not wide else 72, a.rad('#FFF8DC', '#FFD778'))))
    a.add(ridge(W, hz+2, (44, 30, 58, 30, 26, 50, 60), '#B5DACE'), ridge(W, hz+2, (70, 44, 16, 2, 0, 0, 10), '#7DB5A6'), sea(a, W, hz, sh), rect(0, sh+22, W, H-sh-22, a.lin('#F6E6C6', '#EBD3A4')))
    if wide:
        a.add(at(840, 690, boat(1.4)), at(1330, 845, palm(a, 640, ('#4E9A78', '#1F6B58'))), at(1345, 845, tuft(), s=1.8), at(1010, 850, lounge(a, 1.75)), at(700, 850, at(0, 2, shadow(40, 5, .2, '#5A4326')) + at(24, -6, shoe(a)) + shoe(a), s=1.4), *(at(x, y, gull(s)) for x, y, s in ((760, 380, 1.4), (820, 350, 1), (1080, 250, 1.2))), at(900, 170, cloud(190, '#FFFDF5', .8)))
    else:
        a.add(at(66, 620, boat(.7)), at(248, 782, lounge(a, .88)), at(46, 800, at(0, 2, shadow(34, 5, .2, '#5A4326')) + at(18, -5, shoe(a), s=.92) + shoe(a), s=.9), *(at(x, y, cloud(w, '#FFFDF5', .7)) for x, y, w in ((60, 60, 90), (350, 100, 80))))
if __name__ == '__main__':
    a = Art(); scene(a); a.save(OUT + 'scene.svg')
    a = Art(); cover(a); a.save(OUT + 'cover.svg')
    a = Art(1440, 900); cover(a, 1440, 900, True); a.save(OUT + 'wide.svg')
    a = Art(240, 40); a.add(line('M8 26q12 -9 24 0t24 0t24 0M160 26q12 -9 24 0t24 0t24 0', '#1F7F78', 2), at(114, 36, deckchair(a), s=.24)); a.save(OUT + 'divider.svg')
