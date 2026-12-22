"""Theatre performance (theatre-performance-001): stalls view of a bottle green house curtain; footlights rise, the two masks lift."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/theatre-performance-001/assets/')
GD, GM, GL, CR, CD, IV, IS, BR = '#06211A', '#0F4334', '#1F6B53', '#B3213A', '#6B0F20', '#F7EFDD', '#CDBB98', '#C9A45C'
def mask(a, sad=False):   # about 120 x 150 round (0,0)
    f, e, hi = (a.lin('#D8475C', CR, '#7C1226', a=60), '#4A0915', '#F08A97') if sad else (a.lin('#FFFBEF', '#F1E5CB', '#C4AE86', a=60), '#8A7450', '#FFFFFF')
    dk = '#140806' if sad else '#1B120A'; o = ''
    out = 'M-57-58Q-30-76 0-67Q30-76 57-58C66-8 52 46 0 80C-52 46-66-8-57-58Z'
    o += path(out, f, stroke=e, sw=1.2) + path('M57-58C66-8 52 46 0 80C36 40 44-10 40-67Q50-64 57-58Z', e, o=.28) + line('M-54-54Q-30-70 0-62Q30-70 53-54', hi, 2, o=.75)
    if sad:
        o += path('M-45-10Q-36-32-10-31Q-13-9-30-6Q-39-5-45-10Z', dk) + path('M45-10Q36-32 10-31Q13-9 30-6Q39-5 45-10Z', dk)
        o += line('M-50-22Q-34-46-9-47M50-22Q34-46 9-47', e, 5) + line('M-50-24Q-34-48-9-49M50-24Q34-48 9-49', hi, 1.4, o=.7)
        o += path('M-31 55Q-32 23 0 20Q32 23 31 55Q0 33-31 55Z', dk) + line('M-34 52Q-34 19 0 16Q34 19 34 52', hi, 1.6, o=.6) + line('M-44 6Q-40 18-30 24M44 6Q40 18 30 24', e, 2, o=.7)
        o += path('M-34 0q-7 12 0 16q7-4 0-16Z', '#F7DDE0', o=.85)
    else:
        o += path('M-47-14Q-29-42-9-14Q-28-27-47-14Z', dk) + path('M47-14Q29-42 9-14Q28-27 47-14Z', dk)
        o += line('M-50-30Q-32-55-10-41M50-30Q32-55 10-41', e, 4, o=.7) + line('M-50-32Q-32-57-10-43M50-32Q32-57 10-43', hi, 1.6)
        o += path('M-41 13Q0 31 41 13Q35 61 0 62Q-35 61-41 13Z', dk) + path('M-37 17Q0 34 37 17L35 24Q0 39-35 24Z', '#FFFDF5') + line('M-46 9Q-44 14-41 13Q0 31 41 13Q44 14 46 9', e, 2, o=.8) + path('M-20 52Q0 42 20 52Q10 60 0 60Q-10 60-20 52Z', CR)
        o += circ(-39, 3, 8, CR, o=.22) + circ(39, 3, 8, CR, o=.22)
    o += path('M-6-24Q-9-4-12 5Q0 13 12 5Q9-4 6-24', e, o=.22) + line('M-5-24Q-8-4-12 5Q0 12 12 5', e, 1.4, o=.7) + line('M1-26V0', hi, 2.2, o=.6)
    return o
def ribbons(c, s=1): return line(f'M{-56*s}-40q{-26*s} 6 {-24*s} 34t{-12*s} 40M{-56*s}-40q{-14*s} 20 {-6*s} 44t{-6*s} 34', c, 4)
def drape(a, x0, x1, y0, y1, n, cs=(GD, GM, GL, GM, GD), pull=0):   # a hanging curtain; pull > 0 gathers it to x0's side at the hem
    f, w = a.lin(*cs, a=0), (x1 - x0) / n; r = a.rng; o = ''
    for i in range(n):
        x = x0 + i * w; k = 1 - pull; b = x0 + i * w * k; wb = w * k; j = r.uniform(-3, 3)
        o += path(f'M{x-.4:.1f} {y0}H{x+w+.4:.1f}C{x+w+j:.1f} {(y0+y1)/2:.0f} {b+wb:.1f} {y1-90} {b+wb+.4:.1f} {y1}Q{b+wb/2:.1f} {y1+7} {b-.4:.1f} {y1}C{b:.1f} {y1-90} {x+j:.1f} {(y0+y1)/2:.0f} {x-.4:.1f} {y0}Z', f)
    return o
def swag(a, w, d, cs=(CR, CD)):   # hangs from (0,0) to (w,0)
    o = path(f'M0 0Q{w/2} {d*2} {w} 0Z', a.lin(cs[0], cs[1], a=90))
    for i in range(1, 5): o += line(f'M{w*.03*i} 0Q{w/2} {d*2*(1-i*.19)} {w*(1-.03*i)} 0', '#3E0610', 2, o=.55) + line(f'M{w*.03*i+2} 0Q{w/2} {d*2*(1-i*.19)-5} {w*(1-.03*i)-2} 0', '#E86A7C', 1, o=.45)
    n = 26; pts = [((1-t)**2*0 + 2*t*(1-t)*w/2 + t*t*w, 2*t*(1-t)*d*2) for t in (i / n for i in range(n + 1))]
    return o + ''.join(line(f'M{x:.1f} {y:.1f}v7', BR, 2) for x, y in pts) + line(f'M0 0Q{w/2} {d*2} {w} 0', '#E9CF94', 1.8)
def tassel(a, h=46): m = a.lin('#8A6A2C', '#EBD193', '#8A6A2C', a=0); return line(f'M0 0V{h*.4}', BR, 2) + circ(0, h * .42, h * .1, m) + path(f'M{-h*.09} {h*.5}L{-h*.17} {h}H{h*.17}L{h*.09} {h*.5}Z', m) + ''.join(line(f'M{x*h*.05} {h*.54}L{x*h*.1} {h*.98}', '#6E5220', .7) for x in (-1, 0, 1))
def pillar(a, h):   # plaster side of the proscenium, 46 wide, from the top-left corner
    return rect(0, 0, 46, h, a.lin('#B7A47E', IV, '#A8946B', a=0)) + rect(9, 120, 22, h - 170, a.lin('#0B3226', GM, a=0), 2) + rect(9, 120, 22, h - 170, 'none', 2, stroke=BR, sw=1.4) + ''.join(at(20, y, circ(0, 0, 4, BR) + ring(6, 5, petal(9, 3.4, '#E4CB93'))) for y in range(150, int(h) - 60, 70)) + rect(40, 0, 6, h, '#6E5C38', o=.4)
def seat(a): return path('M-30 90V22Q-30 0-14-4Q0-8 14-4Q30 0 30 22V90Z', a.lin('#C22C45', '#7E1325', '#35060F')) + path('M-23 90V26Q-23 8-10 4Q0 1 10 4Q23 8 23 26V90Z', 'none', stroke='#E77787', sw=1, o=.5) + line('M-26 14Q-22 0-12-2Q0-6 12-2', '#F2A0AB', 1.8, o=.7) + ''.join(circ(x, y, 1.6, '#4A0915') for x, y in ((-10, 24), (10, 24), (0, 38), (-10, 52), (10, 52)))
def hood(a):   # the prompter's box: a shell hood, seen from the stalls
    s = path('M-50 0V-14Q-48-58 0-62Q48-58 50-14V0Z', a.lin('#0A2F24', GM, GL, a=0), stroke=BR, sw=2)
    s += ''.join(line(f'M{x*9} 0Q{x*11.5} {-46+abs(x)*3} 0-60', BR, 1.6, o=.8) for x in range(-4, 5)) + rect(-56, -8, 112, 10, a.lin('#E4CB93', '#9A7838'), 3) + circ(0, -62, 5, '#E4CB93'); return ell(0, 4, 64, 6, '#000', o=.4) + s
def foot(a):   # one footlight: a brass shell reflector with its lamp behind
    return path('M-13 0Q-16-20 0-23Q16-20 13 0Z', a.lin('#8A6A2C', '#F3DDA6', '#8A6A2C', a=0), stroke='#5E4618', sw=.8) + ''.join(line(f'M{x*2.6} 0Q{x*3.6}-14 0-22', '#7A5C22', .8) for x in (-3, -1.5, 0, 1.5, 3)) + rect(-14, -2, 28, 4, '#5E4618', 1)
def scene(a):
    a.add(rect(0, 0, 400, 820, GD), drape(a, 30, 370, 40, 606, 9), rect(0, 40, 400, 570, a.lin(('#04150F', 0, .75), ('#04150F', .3, .1), ('#04150F', 1, .35))))
    a.add(rect(40, 588, 320, 10, a.lin('#E4CB93', '#8A6A2C')), ''.join(line(f'M{x} 598v8', BR, 2) for x in range(42, 360, 6)))
    a.add(path('M20 604H380L400 662H0Z', a.lin('#5A3820', '#9A6A40')), ''.join(line(f'M{200+x*36} 604L{200+x*42} 662', '#3A2112', 1, o=.7) for x in range(-5, 6)))
    for x, m in ((0, 1), (400, -1)): a.add(at(x, 0, pillar(a, 668), sx=m))
    for x in (20, 380): a.add(at(x, 330, line('M0 14Q0-2 0-10', BR, 4) + ell(0, 16, 8, 5, BR) + path('M-9-10L-6-32H6L9-10Z', '#FFF3D2')))
    a.add(rect(0, 0, 400, 34, a.lin('#F7EFDD', '#B7A47E')), rect(0, 30, 400, 5, BR), *(at(x, 17, ring(6, 0, petal(10, 3.6, GM)) + circ(0, 0, 2.6, CR)) for x in range(20, 400, 40)))
    a.add(*(at(-10 + i * 105, 35, swag(a, 105, 27)) for i in range(4)), *(at(-10 + i * 105, 33, tassel(a, 54)) for i in range(5)))
    a.add(g('tp-dark', rect(0, 0, 400, 820, a.rad(('#020B08', 0, .1), ('#020B08', .55, .5), ('#020B08', 1, .86), cx=.5, cy=.56, r=.62))))
    a.add(g('tp-house', *(at(x, 306, glow(a, 120, '#FFE2A0', .6)) for x in (20, 380))))
    a.add(rect(0, 660, 400, 60, a.lin('#0C3528', '#061C15')), rect(0, 658, 400, 7, a.lin('#E4CB93', '#8A6A2C')), *(at(x, 692, rect(-26, -14, 52, 28, 'none', 3, stroke=BR, sw=1, o=.6) + ell(0, 0, 9, 5, BR, o=.7)) for x in range(32, 400, 67)))
    a.add(g('tp-beam', path('M40 654L70 250H330L360 654Z', a.lin(('#FFE9B0', 0, 0), ('#FFE9B0', .7, .28), ('#FFF3CF', 1, .7))), ell(200, 640, 190, 34, a.rad(('#FFF0C4', 0, .75), ('#FFF0C4', 1, 0)))))
    for i, (x, sad) in enumerate(((112, False), (288, True))):
        a.add(g(f'tp-sh s{i}', at(x, 626, shadow(46, 7, .5))), g(f'tp-mask m{i}', at(x, 556, ribbons(CR if not sad else IV, 1 if not sad else -1) + mask(a, sad) + g('tp-lit', path('M-57-58Q-30-76 0-67Q30-76 57-58C66-8 52 46 0 80C-52 46-66-8-57-58Z', a.lin(('#FFF3C4', 0, 0), ('#FFF3C4', .55, 0), ('#FFF6D8', 1, .75)))))))
    a.add(at(200, 658, hood(a), s=1.02))
    lamp = lambda x, i: g(f'tp-foot', at(x, 660, g('tp-on', at(0, -20, glow(a, 46, '#FFF0B8', 1)) + circ(0, -21, 6, '#FFFFFF')) + foot(a)))
    a.add(g('tp-feet', *(lamp(x, i) for i, x in enumerate((38, 76, 114, 286, 324, 362)))), rect(0, 660, 400, 7, a.lin('#E4CB93', '#8A6A2C')), rect(0, 667, 400, 24, '#0C3528'))
    a.add(rect(0, 690, 400, 130, a.lin(('#020B08', 0, 0), ('#020B08', .5, .8))), *(at(x, 722, seat(a), s=.86) for x in range(-4, 420, 58)), *(at(x, 762, seat(a), s=1.12) for x in range(16, 420, 74)), g('tp-dark', rect(0, 700, 400, 120, a.lin(('#020B08', 0, .3), ('#020B08', 1, .7)))))
def cover(a):   # the curtain is open: a painted set, one chair in the light, the masks on it
    B = '#F8F1E2'
    a.add(rect(0, 0, 400, 480, a.lin('#0B3A2D', '#2C7A60', '#A9C6A4')), at(268, 128, glow(a, 120, '#FFF6DA', .7) + circ(0, 0, 40, '#FFF6DA') + line('M0-40V-140', '#D9C79B', 1.4)), line('M120 0V66M330 0V96', '#D9C79B', 1))
    a.add(path('M0 300Q70 220 150 268T300 236T400 262V400H0Z', '#1C5A46'), path('M0 330Q90 270 190 316T400 296V400H0Z', '#134535'))
    for x, h, c in ((96, 190, '#0C3326'), (322, 170, '#0C3326')): a.add(at(x, 380, rect(-5, -h * .5, 10, h * .5, '#4A2C18') + path(f'M0 {-h}C{-h*.34} {-h*.92} {-h*.36} {-h*.46} 0 {-h*.4}C{h*.36} {-h*.46} {h*.34} {-h*.92} 0 {-h}Z', c, stroke='#6FA585', sw=1.4) + line(f'M0 {-h*.42}V{-h*.86}M0 {-h*.56}l{-h*.12} {-h*.1}M0 {-h*.66}l{h*.12} {-h*.1}', '#6FA585', 1.4)))
    win = lambda x, y: rect(x, y, 30, 42, '#FFE9AE', 2, stroke='#7C1226', sw=3) + line(f'M{x+15} {y}v42M{x} {y+20}h30', '#7C1226', 2)
    a.add(at(152, 380, path('M0 0V-196H96V0Z', a.lin('#F3E7CB', '#CDBB98', a=0)) + path('M-10-192L48-236L106-192Z', CR, stroke=CD, sw=2) + win(12, -168) + win(54, -168) + rect(30, -78, 36, 78, a.lin(GL, GM), 2, stroke=GD, sw=2) + circ(58, -38, 2.4, BR) + rect(4, -108, 88, 6, CD) + ''.join(line(f'M{x} -126V-106', CD, 2) for x in range(8, 92, 9)) + line('M4-126H92', CD, 3)))
    a.add(rect(0, 378, 400, 102, a.lin('#8D5F3A', '#C79B6B', B)), ''.join(line(f'M{200+x*30} 378L{200+x*62} 480', '#6B4326', 1, o=.35) for x in range(-6, 7)))
    a.add(path('M196-10L96 432H300L204-10Z', a.lin(('#FFF6D8', 0, .1), ('#FFF6D8', 1, .5))), ell(198, 428, 106, 20, '#FFF6D8', o=.8))
    ch = '#3B2012'; a.add(at(198, 432, ell(0, 2, 60, 7, '#3B2012', o=.4) + line('M-34-4V-60M34-4V-60M-26-6V-58M26-6V-58', ch, 5) + line('M-32-24H32', ch, 3) + rect(-42, -66, 84, 10, a.lin('#7A4A2A', ch), 4)))
    a.add(at(172, 330, ribbons(CR) + mask(a), s=.76, r=-9), at(234, 338, ribbons(IV, -1) + mask(a, True), s=.72, r=11))
    a.add(drape(a, -10, 104, -4, 408, 5, pull=.42), at(400, 0, drape(a, -10, 104, -4, 408, 5, pull=.42), sx=-1))
    a.add(*(at(-10 + i * 105, -2, swag(a, 105, 27)) for i in range(4)), *(at(-10 + i * 105, -4, tassel(a, 54)) for i in range(5)))
    a.add(*(at(x, 466, glow(a, 26, '#FFE9A8', .9) + foot(a)) for x in (40, 104, 168, 232, 296, 360)))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 44); a.add(line('M6 22H84M156 22H234', '#0F4334', 1.4), line('M6 26H84M156 26H234', '#0F4334', .6), at(106, 21, mask(a), s=.25, r=-8), at(134, 21, mask(a, True), s=.25, r=8)); a.save(OUT + 'divider.svg')
