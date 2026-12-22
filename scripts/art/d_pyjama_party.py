"""Pyjama party · "Pillow Fight": a tower of patterned pillows in a striped bedroom. The top pillow bursts into feathers and the cat behind it is caught."""
import os
from kit import *
D = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/pyjama-party-001/assets/')
INK, LA, LB, CR, BU, PK, MI, VI = '#3B2578', '#D9CCF8', '#B8A2EE', '#FFF8E7', '#FFD66B', '#FFA9C4', '#A6E0CF', '#6B4CC2'
def pat(a, k):
    if k == 'stripe': return a.tile(26, 26, rect(0, 0, 26, 26, CR) + rect(0, 0, 13, 26, '#B8A2EE'))
    if k == 'dots': return a.tile(28, 28, rect(0, 0, 28, 28, PK) + circ(7, 7, 4.6, CR) + circ(21, 21, 4.6, CR))
    if k == 'star': return a.tile(46, 40, rect(0, 0, 46, 40, '#5A43B4') + at(12, 11, star5(7, BU)) + at(35, 30, star5(5, CR)) + circ(33, 9, 1.6, CR) + circ(10, 31, 1.6, CR))
    if k == 'check': return a.tile(28, 28, rect(0, 0, 28, 28, CR) + rect(0, 0, 14, 28, '#7CCDB8', o=.5) + rect(0, 0, 28, 14, '#7CCDB8', o=.5))
    if k == 'cloud': return a.tile(58, 38, rect(0, 0, 58, 38, '#8FB4F2') + path('M8 22a6 6 0 0 1 5-9a8 8 0 0 1 15 0a6 6 0 0 1 4 9Z', '#fff') + path('M38 38a5 5 0 0 1 4-7a7 7 0 0 1 12 0a5 5 0 0 1 3 7Z', '#fff'))
    return a.tile(36, 36, rect(0, 0, 36, 36, BU) + path('M22 9a8 8 0 1 0 5 13a9 9 0 0 1-5-13Z', '#E88A2C'))
def pshape(w, h): x, y = w / 2, h / 2; return f'M{-x} {-y}Q{-x*.5:.1f} {-y*1.34:.1f} 0 {-y*1.24:.1f}Q{x*.5:.1f} {-y*1.34:.1f} {x} {-y}Q{x*.95:.1f} {-y*.5:.1f} {x*1.02:.1f} 0Q{x*.95:.1f} {y*.5:.1f} {x} {y}Q{x*.5:.1f} {y*1.34:.1f} 0 {y*1.24:.1f}Q{-x*.5:.1f} {y*1.34:.1f} {-x} {y}Q{-x*.95:.1f} {y*.5:.1f} {-x*1.02:.1f} 0Q{-x*.95:.1f} {-y*.5:.1f} {-x} {-y}Z'
def pillow(a, w, h, k, pipe=VI):
    d = pshape(w, h); x, y = w / 2, h / 2
    return path(d, pat(a, k)) + path(d, a.lin(('#fff', 0, .5), ('#fff', .3, .08), (INK, .62, .05), (INK, 1, .5))) + path(d, stroke=pipe, sw=3.4, join='round') + line(f'M{-x*.9:.0f} {-y*.72:.0f}Q{-x*.75:.0f} {-y*.5:.0f} {-x*.7:.0f} {-y*.2:.0f}M{x*.9:.0f} {-y*.72:.0f}Q{x*.75:.0f} {-y*.5:.0f} {x*.7:.0f} {-y*.2:.0f}M{-x*.9:.0f} {y*.72:.0f}Q{-x*.78:.0f} {y*.5:.0f} {-x*.74:.0f} {y*.3:.0f}M{x*.9:.0f} {y*.72:.0f}Q{x*.78:.0f} {y*.5:.0f} {x*.74:.0f} {y*.3:.0f}', INK, 2.2, o=.35)
def fea(a, l=44, c='#fff'):   # one down feather
    return a.sym(path(f'M0 0C{-l*.34} {-l*.2} {-l*.36} {-l*.74} {l*.08} {-l}C{l*.4} {-l*.72} {l*.32} {-l*.22} 0 0Z', a.lin(c, '#E4DAFB', a=60), stroke='#B8A2EE', sw=.9) + line(f'M{-l*.02} {l*.2}Q0 {-l*.4} {l*.07} {-l*.86}', '#B8A2EE', 1.3) + line(f'M{-l*.24} {-l*.36}L{-l*.12} {-l*.36}M{l*.27} {-l*.5}L{l*.13} {-l*.46}M{-l*.22} {-l*.6}L{-l*.08} {-l*.56}', '#B8A2EE', 1))
def cat(a, up=True):   # a small grey-violet cat with a sleep mask, sits on (0,0), 150 high
    f = a.lin('#8C7AC9', '#5F4BA0', a=20); dk = '#4A378A'
    o = path('M52-10C96-6 104 30 96 78C94 92 82 92 82 78C86 44 78 18 50 14Z', f) + path('M96 62C95 92 82 94 82 78L83 62Z', CR) if up else ''
    o += path('M-50 2C-58-50-36-84 0-86C36-84 58-50 50 2Q0 12-50 2Z', f) + path('M-24 4C-30-36-18-60 0-62C18-60 30-36 24 4Z', CR) + ''.join(ell(x, 2, 15, 9, CR) + line(f'M{x-4} 0v6M{x+4} 0v6', '#C9BCE8', 1.6) for x in (-20, 20))
    for s in (-1, 1): o += f'<g transform="scale({s} 1)">' + path('M14-150L50-172L56-118Z', f) + path('M28-148L46-160L48-130Z', PK) + '</g>'
    o += path('M-58-112C-58-150-32-160 0-160C32-160 58-150 58-112C58-82 34-72 0-72C-34-72-58-82-58-112Z', f) + path('M-34-84C-34-102-16-104 0-96C16-104 34-102 34-84C26-74-26-74-34-84Z', CR)
    eye = lambda x: circ(x, -110, 14, '#fff') + circ(x, -109, 10.5, '#2A1857') + circ(x + 3.6, -113, 3.8, '#fff') + circ(x - 3, -104, 1.8, '#fff')
    o += (g('ppOpen', eye(-26), eye(26)) + ell(0, -84, 5, 6.5, '#8E2F5C') if up else line('M-38-106Q-27-96-16-106M16-106Q27-96 38-106', '#2A1857', 4) + line('M-7-90Q-3.5-85 0-90Q3.5-85 7-90', '#8E2F5C', 2.6))
    o += path('M-6-97H6L0-90Z', '#E0567F') + line('M-40-90L-68-94M-40-84L-66-80M40-90L68-94M40-84L66-80', CR, 1.8)
    return o + path('M-50-140Q0-160 50-140L48-124Q24-114 0-128Q-24-114-48-124Z', a.lin(PK, '#F0799F')) + path('M-34-134Q-24-126-14-133M14-133Q24-126 34-134', stroke='#8E2F5C', sw=2.4, cap='round') + path('M-50-140Q0-160 50-140', stroke='#FFD3E0', sw=2.4)
def popcorn(a):
    o = shadow(50, 8, .25, INK); r = random.Random(4)
    for i in range(20): x, y = r.uniform(-38, 38), r.uniform(-20, 4); o += at(x, -54 + y + abs(x) * .3, circ(-5, 0, 7, '#FFF3C4') + circ(5, -2, 7.5, '#FFFBEA') + circ(0, 5, 7, '#FFE59A') + circ(1, 0, 2.4, '#E8A93C'))
    return o + path('M-50-44H50L36 0H-36Z', a.tile(16, 60, rect(0, 0, 16, 60, CR) + rect(0, 0, 8, 60, '#FF7FA6'))) + path('M-50-44H50L36 0H-36Z', a.lin(('#fff', 0, .3), (INK, 1, .28), a=0)) + rect(-54, -50, 108, 9, '#FFC2D6', 4.5)
def slipper(a, c=('#FFD3E0', '#FF9DBD')):   # bunny slipper, three-quarter
    return shadow(34, 6, .22, INK) + path('M-32-4C-40-30-14-40 6-38C34-36 42-16 34-4Q0 6-32-4Z', a.lin(*c)) + ''.join(at(x, -34, path('M0 0C-12-14-10-46 0-48C10-46 12-14 0 0Z', c[0]) + path('M0-6C-5-16-5-36 0-38C5-36 5-16 0-6Z', c[1]), r=d) for x, d in ((8, -14), (22, 12))) + circ(16, -20, 2.6, INK) + circ(28, -20, 2.6, INK) + path('M20-14h5l-2.500 3Z', '#D9486F') + ell(-14, -30, 16, 8, INK, o=.35)
def moonwin(a, w=150, h=190):   # arched window with the moon
    d = f'M{-w/2} {h/2}V{-h/2+w*.32}Q{-w/2} {-h/2-w*.18} 0 {-h/2-w*.18}Q{w/2} {-h/2-w*.18} {w/2} {-h/2+w*.32}V{h/2}Z'; r = random.Random(9)
    o = path(d, '#fff', stroke='#fff', sw=16, join='round') + path(d, a.lin('#2B1C6B', '#5A43B4', '#A98BE8')) + ''.join(circ(r.uniform(-w*.42, w*.42), r.uniform(-h*.42, h*.3), r.choice((1, 1.5, 2.2)), CR) for _ in range(22))
    o += at(8, -26, glow(a, 74, BU, .6) + circ(0, 0, 36, a.rad('#FFFBE6', '#FFE59A', '#FFD05C', cx=.4, cy=.35, r=.7)) + line('M-16-4Q-10 3-4-4M8-4Q14 3 20-4', '#C98A2A', 2.6) + line('M-3 10Q3 16 9 10', '#C98A2A', 2.6) + circ(-19, 6, 5, '#FFB3A0', o=.7) + circ(24, 6, 5, '#FFB3A0', o=.7))
    return o + path(f'M{-w/2} {h/2-20}Q{-w*.2} {h/2-46} 0 {h/2-26}T{w/2} {h/2-30}V{h/2}H{-w/2}Z', '#2B1C6B', o=.75) + line(f'M0 {-h/2-w*.1}V{h/2}M{-w/2} {h*.12}H{w/2}', '#fff', 5) + rect(-w / 2 - 16, h / 2, w + 32, 13, '#fff', 4) + rect(-w / 2 - 16, h / 2 + 11, w + 32, 5, LB, 2)
def wall(a, w, h, s=50): return rect(0, 0, w, h, a.tile(s, s, rect(0, 0, s, s, '#E4DAFB') + rect(0, 0, s / 2, s, '#FBF4EA') + rect(s / 2 - 1, 0, 2, s, '#D3C4F5')))
def clock(a, r=34): return circ(3, 5, r + 5, INK, o=.15) + circ(0, 0, r + 5, BU) + circ(0, 0, r, CR) + ''.join(circ(*pt(r * .8, i * 30), 2.2 if i % 3 == 0 else 1.2, VI) for i in range(12)) + line(f'M0 0L{pt(r*.5, 195)[0]:.1f} {pt(r*.5, 195)[1]:.1f}M0 0V{r*.68}', INK, 4) + circ(0, 0, 3.6, '#FF7FA6')
def fairy(a, x1, y1, x2, y2, sag, n, cls='ppL'):
    c = (BU, PK, MI, '#8FB4F2'); q = lambda t: ((1-t)**2*x1 + 2*t*(1-t)*(x1+x2)/2 + t*t*x2, (1-t)**2*y1 + 2*t*(1-t)*((y1+y2)/2+sag*2) + t*t*y2)
    return line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', VI, 1.8) + ''.join(at(*q((i + .5) / n), g(cls, glow(a, 20, c[i % 4], .9)) + star5(9, c[i % 4])) for i in range(n))
SKIRT = lambda a, y, w: rect(0, y - 20, w, 22, '#fff') + rect(0, y - 1, w, 4, LB) + rect(0, y + 3, w, 500, a.lin('#C4B0F2', '#9A80DE'))
if __name__ == '__main__':
    a = Art(); a.add(wall(a, 400, 660), rect(0, 0, 400, 660, a.lin(('#fff', 0, .35), (LB, 1, .3))), SKIRT(a, 640, 400), at(296, 350, moonwin(a, 134, 168)), at(78, 318, clock(a)))
    a.add(fairy(a, -10, 236, 410, 214, 11, 11), at(200, 738, ell(0, 0, 186, 46, '#8267CC') + ell(0, -4, 182, 43, CR) + ell(0, -4, 164, 37, PK) + ell(0, -4, 140, 30, CR) + ell(0, -4, 122, 25, BU)))
    st = [(262, 62, 'check', -2, 4, '#3FA58C'), (244, 58, 'dots', 3, -8, '#E8608C'), (256, 60, 'cloud', -3, 8, '#4E7BD0'), (232, 56, 'moon', 2, -4, '#E88A2C'), (240, 56, 'star', -2, 5, BU)]
    y = 712; tw = at(200, 740, shadow(140, 14, .35, INK)); L = []
    for i, (w, h, k, r, dx, p) in enumerate(st): L.append(g(f'ppS s{i}', at(200 + dx, y, pillow(a, w, h, k, p), r=r))); y -= 52
    a.add(tw, *L, g('ppCat', at(204, y + 30, cat(a))), at(66, 742, popcorn(a), s=.92), at(318, 748, slipper(a), s=.86), at(350, 774, slipper(a), s=.9))
    a.add(g('ppTop', at(200, y - 38, pillow(a, 250, 148, 'stripe') + line('M-20-88l10 7l10-7l10 7l10-7', '#fff', 0)), tap=False))
    a.add(g('ppPuff', at(200, y - 38, ''.join(circ(*pt(56 + (i % 2) * 14, i * 30), 34, '#fff', o=.92) for i in range(12)) + circ(0, 0, 60, '#fff'))))
    F = [(60, 260, 30, 50), (120, 420, -50, 40), (340, 480, 70, 48), (40, 560, 100, 44), (366, 268, -20, 36), (300, 610, 30, 46), (92, 640, -80, 40), (150, 270, 10, 32), (258, 262, 60, 34), (30, 400, -10, 30), (372, 620, 120, 36), (220, 704, 80, 42), (330, 250, 150, 26), (128, 760, 60, 46), (262, 776, -70, 40), (18, 690, 20, 34)]
    a.add(*(g('ppF', at(x, yy, fea(a, l), r=r), st=f'--x:{200-x}px;--y:{y-38-yy}px;--d:{i%6}') for i, (x, yy, r, l) in enumerate(F))); a.save(D + 'scene.svg')
    # ── cover: after the fight, everybody asleep under the window
    a = Art(400, 480); a.add(wall(a, 400, 420), rect(0, 0, 400, 420, a.lin(('#fff', 0, .2), (LB, 1, .3))), SKIRT(a, 356, 400), at(200, 172, moonwin(a, 190, 210), s=1), fairy(a, -10, 26, 410, 20, 18, 12, 'x'))
    a.add(at(74, 366, pillow(a, 170, 100, 'dots', '#E8608C'), r=-14), at(336, 362, pillow(a, 176, 104, 'check', '#3FA58C'), r=12), at(118, 422, pillow(a, 200, 92, 'cloud', '#4E7BD0'), r=5), at(300, 426, pillow(a, 206, 92, 'star', BU), r=-5), at(206, 392, pillow(a, 210, 100, 'stripe'), r=1), at(206, 372, cat(a, False), s=.92))
    a.add(at(44, 474, popcorn(a), s=.8), *(at(x, y, fea(a, l), r=r) for x, y, r, l in ((40, 120, 30, 44), (90, 70, -50, 34), (356, 130, 60, 46), (330, 236, -30, 34), (58, 252, 100, 40), (372, 300, 20, 34), (140, 300, 70, 30), (24, 190, -10, 28), (310, 66, 120, 30)))); a.save(D + 'cover.svg')
    a = Art(240, 40); a.add(at(120, 21, pillow(a, 58, 26, 'stripe')), at(64, 32, fea(a, 28), r=60), at(30, 14, fea(a, 22), r=110), at(176, 14, fea(a, 28), r=-250), at(206, 34, fea(a, 22), r=-60)); a.save(D + 'divider.svg')
