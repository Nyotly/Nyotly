"""Ram Navami (ram-navami-001): noon on the Sarayu; the sun climbs to the top of the sky and lays a tilak of light in Ram Lalla's cradle."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/ram-navami-001/assets/')
GD = ('#8A5410', '#FFE79A', '#E0A02E', '#9A5F12')
def gold(a, ang=0): return a.lin(*GD, a=ang)
def surya(a, r=34):   # the sun of the Suryavansh: straight and waving rays by turns
    o = glow(a, r * 3.2, '#FFE27A', .8)
    st, wv = a.sym(path(f'M{-r*.15} 0L0 {-r*.66}L{r*.15} 0Z', '#FFB01E')), a.sym(path(f'M{-r*.13} 0C{-r*.22} {-r*.22} {r*.08} {-r*.3} 0 {-r*.58}C{r*.26} {-r*.34} {r*.02} {-r*.22} {r*.13} 0Z', '#FF8A1E'))
    return o + ring(12, r * 1.1, st) + ring(12, r * 1.1, wv, 15) + circ(0, 0, r * 1.06, '#F2951C') + circ(0, 0, r, a.rad('#FFFBE0', '#FFE27A', '#FFC12E', cx=.4, cy=.36, r=.75))
def town(a, W, y, s=1):   # Ayodhya on its ghats
    c, d, e = '#FBE6C8', '#EDBE92', '#C98A62'; f = a.lin(c, d, a=0); o = ''
    for i in range(5): o += rect(0, y - 4 + i * 5 * s, W, 5.2 * s, ('#F7DDB8', '#E3B78E')[i % 2])
    def house(x, w, h, dome): return rect(x, y - h, w, h, f) + rect(x - 2, y - h, w + 4, 3 * s, e) + ''.join(at(x + (k + .5) * w / max(1, int(w / 13)), y - h * .42, path(pointed(6 * s, 13 * s), '#9A5A3E')) for k in range(max(1, int(w / 13)))) + (path(f'M{x+w*.2} {y-h}C{x+w*.12} {y-h-w*.36} {x+w*.42} {y-h-w*.42} {x+w*.5} {y-h-w*.66}C{x+w*.58} {y-h-w*.42} {x+w*.88} {y-h-w*.36} {x+w*.8} {y-h}Z', '#F29A5A') if dome else '')
    for x, w, h, dm in ((-6, 40, 44, 0), (62, 36, 40, 1), (128, 44, 56, 0), (226, 44, 52, 0), (300, 38, 42, 1), (366, 42, 46, 0)): o += house(x, w, h * s, dm)
    for x, h in ((48, 108), (112, 84), (290, 84), (352, 112)): o += at(x, y, shikhara(a, h * s, ('#FFDDB0', '#D98F5A'), '#E8501E'))
    return o + at(200, y, shikhara(a, 112 * s, ('#FFE9C4', '#DE9A5E'), '#E8501E'))
def river(a, W, y0, y1): r = a.rng; return rect(0, y0, W, y1 - y0, a.lin('#8FD0D6', '#3E9DB8', '#2C7FA3')) + ''.join(line(f'M{x:.0f} {y:.0f}q{w*.25:.0f} -3 {w*.5:.0f} 0t{w*.5:.0f} 0', '#E8FBF6', 1.3, o=.7) for x, y, w in [(r.uniform(-10, W), r.uniform(y0 + 6, y1 - 4), r.uniform(20, 46)) for _ in range(20)])
def boat(a, w=54): return path(f'M{-w*.5} {-w*.1}Q0 {w*.12} {w*.5} {-w*.1}Q{w*.36} {w*.2} 0 {w*.2}Q{-w*.36} {w*.2} {-w*.5} {-w*.1}Z', '#7A3414') + path(f'M{-w*.2} {-w*.02}V{-w*.2}Q0 {-w*.36} {w*.2} {-w*.2}V{-w*.02}Z', '#F29A3C') + line(f'M{w*.3} 0V{-w*.42}', '#5B2A12', 1.4) + path(f'M{w*.3} {-w*.42}l{w*.2} {w*.05}l{-w*.2} {w*.07}Z', '#E8501E')
def bowrail(a, w=290):   # the rail of the cradle is Shri Ram's bow
    h = w * .2; d = f'M{-w*.5} {h*.7}C{-w*.49} {h*.3} {-w*.43} {h*.52} {-w*.37} {h*.28}C{-w*.27} {-h*.1} {-w*.13} {-h*.34} 0 {-h*.02}C{w*.13} {-h*.34} {w*.27} {-h*.1} {w*.37} {h*.28}C{w*.43} {h*.52} {w*.49} {h*.3} {w*.5} {h*.7}'
    return line(f'M{-w*.49} {h*.62}H{w*.49}', '#7A4414', 1.8) + line(d, '#6B3A0C', w * .043) + line(d, gold(a), w * .033) + rect(-w * .05, -h * .2, w * .1, h * .36, '#C3272B', 4) + ''.join(rect(-w * .05 + i * w * .02, -h * .2, w * .007, h * .36, '#FFE08A') for i in (1, 2, 3)) + ''.join(circ(s * w * .5, h * .7, w * .018, gold(a)) + circ(s * w * .26, h * .02, w * .013, '#C3272B') for s in (-1, 1))
def mukut(a, w=54):   # Ram Lalla's small crown, stands on (0,0)
    m = gold(a); o = path(f'M{-w*.5} 0C{-w*.56} {-w*.24} {-w*.46} {-w*.36} {-w*.4} {-w*.5}C{-w*.3} {-w*.34} {-w*.26} {-w*.5} {-w*.22} {-w*.72}C{-w*.1} {-w*.6} {-w*.08} {-w*.84} 0 {-w*1.12}C{w*.08} {-w*.84} {w*.1} {-w*.6} {w*.22} {-w*.72}C{w*.26} {-w*.5} {w*.3} {-w*.34} {w*.4} {-w*.5}C{w*.46} {-w*.36} {w*.56} {-w*.24} {w*.5} 0Q0 {w*.14} {-w*.5} 0Z', m, stroke='#7A4A0C', sw=1)
    o += path(f'M{-w*.5} {-w*.02}Q0 {w*.12} {w*.5} {-w*.02}V{-w*.16}Q0 {-w*.02} {-w*.5} {-w*.16}Z', '#C3272B') + ''.join(circ(x * w, -w * .055 - .3 * w * x * x * .2 + w * .02, w * .032, '#FFF6DC') for x in (-.42, -.28, -.14, 0, .14, .28, .42))
    return o + ''.join(circ(x * w, y * w, w * .04, c) for x, y, c in ((-.4, -.5, '#2F8A5A'), (.4, -.5, '#2F8A5A'), (-.22, -.72, '#C3272B'), (.22, -.72, '#C3272B'), (0, -1.12, '#C3272B'))) + at(0, -w * .4, petal(w * .3, w * .1, '#C3272B') + petal(w * .2, w * .06, '#FFE08A'))
def cradle(a, w=230):   # basket with silk; the ropes meet the rail at (±w*.42, -w*.78); basket bottom about y = w*.2
    m = gold(a); o = ''
    for s in (-1, 1): o += line(f'M{s*w*.4} {-w*.78}L{s*w*.46} {-w*.1}', '#8A5410', 2) + ''.join(at(s * w * (.4 + .06 * t), -w * .78 + w * .68 * t, marigold(a, w * .034, (('#FFC83A', '#F08A14', '#C9560C'), ('#FFFDF0', '#F6EBC4', '#DCC788'))[i % 3 == 2])) for i, t in enumerate([k / 10 for k in range(11)]))
    o += path(f'M{-w*.47} {-w*.12}Q0 {-w*.3} {w*.47} {-w*.12}Z', a.lin('#FFF3B0', '#F2B21E')) + ell(0, -w * .13, w * .27, w * .075, a.lin('#FFFDF4', '#F3DFA8'), stroke='#E8A81E', sw=1.2) + ''.join(ell(s * w * .29, -w * .125, w * .035, w * .055, '#C3272B') for s in (-1, 1)) + at(0, -w * .14, mukut(a, w * .27))
    o += path(f'M{-w*.52} {-w*.15}Q0 {-w*.02} {w*.52} {-w*.15}C{w*.5} {w*.08} {w*.32} {w*.2} 0 {w*.2}C{-w*.32} {w*.2} {-w*.5} {w*.08} {-w*.52} {-w*.15}Z', m, stroke='#7A4A0C', sw=1) + path(f'M{-w*.52} {-w*.15}Q0 {-w*.02} {w*.52} {-w*.15}L{w*.505} {-w*.1}Q0 {w*.03} {-w*.505} {-w*.1}Z', '#C3272B')
    o += ''.join(at(x * w, w * (.075 - .14 * x * x), a.sym(ring(8, 0, petal(w * .045, w * .016, '#FFF6DC')) + circ(0, 0, w * .012, '#C3272B'))) for x in (-.33, -.22, -.11, 0, .11, .22, .33)) + line(f'M{-w*.4} {w*.045}Q0 {w*.27} {w*.4} {w*.045}', '#FFF1B8', 1.4, o=.7)
    sk = f'M{-w*.44} {-w*.12}Q{-w*.3} {-w*.03} {-w*.17} {-w*.075}'; o += path(f'M{w*.12} {-w*.075}Q{w*.28} {-w*.05} {w*.42} {-w*.12}C{w*.4} {w*.02} {w*.36} {w*.1} {w*.3} {w*.16}Q{w*.25} {w*.1} {w*.2} {w*.14}Q{w*.16} {w*.04} {w*.12} {-w*.075}Z', a.lin('#FFE45A', '#F2A81E')) + line(f'M{w*.305} {w*.15}Q{w*.25} {w*.095} {w*.2} {w*.13}', '#C3272B', 2.2) + ''.join(circ(w * x, w * y, w * .008, '#C3272B') for x, y in ((.2, 0), (.27, .03), (.33, -.03), (.25, -.04), (.31, .07)))
    return o
def posts(a, w, h):   # carved posts of the cradle stand, floor at (0,0)
    f = a.lin('#8E2A12', '#F07A3A', '#C04A1A', '#7A200C', a=0); o = ''
    for s in (-1, 1): o += at(s * w / 2, 0, rect(-26, -14, 52, 14, f, 4) + rect(-19, -26, 38, 12, f, 4) + rect(-8, -h, 16, h - 26, f) + ''.join(ell(0, -h * k, 13, 6, f) for k in (.2, .24, .5, .54, .8, .84, .97)) + ''.join(ell(0, -h * k, 13, 1.2, '#FFE08A') for k in (.22, .52, .82)))
    return o
def panjiri(a, w=60): m = a.lin('#9AA3B8', '#F6F8FF', '#A9B2C6', a=0); return shadow(w * .5) + path(f'M{-w*.5} {-w*.3}Q{-w*.42} 0 0 0Q{w*.42} 0 {w*.5} {-w*.3}Z', m) + ell(0, -w * .3, w * .5, w * .1, '#7E879C') + path(f'M{-w*.44} {-w*.3}Q{-w*.2} {-w*.58} 0 {-w*.58}Q{w*.22} {-w*.58} {w*.44} {-w*.3}Q0 {-w*.2} {-w*.44} {-w*.3}Z', a.lin('#E8B870', '#B8783A')) + ''.join(ell(w * x, w * y, w * .035, w * .022, c) for x, y, c in ((-.2, -.36, '#FFF1D0'), (0, -.46, '#7A3A1C'), (.16, -.38, '#FFF1D0'), (-.06, -.33, '#7A3A1C'), (.26, -.32, '#FFF1D0'))) + at(0, -w * .54, a.sym(leaf(w * .2, w * .06)), r=-40) + at(0, -w * .54, a.sym(leaf(w * .2, w * .06)), r=36)
def floor(a, W, y, H):
    a.add(rect(0, y, W, H - y, a.lin('#FFF6E0', '#F6D9A6')), ''.join(line(f'M{200+(x-200)*.8:.0f} {y}L{200+(x-200)*2.4:.0f} {H}', '#D9A868', 1, o=.6) for x in range(-60, 480, 44)), ''.join(line(f'M0 {yy}H{W}', '#D9A868', 1, o=.6) for yy in (y + 16, y + 42, y + 82)), rect(0, y - 6, W, 8, '#E88A3A'), rect(0, y - 6, W, 2, '#FFE08A'))
def scene(a):
    W = 400; a.add(rect(0, 0, W, 460, a.lin(('#7CC4E4', 0), ('#B6E0EA', .42), ('#FFF0BC', .9))))
    a.add(g('sx', g('sy', at(200, 263, g('rot', surya(a, 33))))))
    for i, (x, y, w) in enumerate(((60, 296, 92), (346, 262, 84), (322, 322, 58))): a.add(at(x, y, cloud(w, '#FFFDF6', .85)))
    a.add(''.join(line(f'M{x} {y}q4 -5 8 0q4 -5 8 0', '#5A7A8A', 1.5) for x, y in ((96, 252), (116, 262), (284, 296))))
    a.add(town(a, W, 428), river(a, W, 450, 640), at(62, 520, boat(a, 56)), at(352, 494, boat(a, 40), sx=-1)); floor(a, W, 600, 820)
    a.add(at(200, 706, f'<g transform="scale(1 .26)">{mandala(a, 168, ("#F2A81E", "#FFF6DC", "#E8501E", "#2C7FA3"))}</g>'))
    a.add(at(200, 260, g('ray', path('M-12 30L-78 372Q0 392 78 372L12 30Z', a.lin(('#FFFBE0', 0, 0), ('#FFF6C4', .1, .95), ('#FFE79A', .6, .72), ('#FFE27A', 1, .7))))))
    a.add(at(200, 712, posts(a, 306, 262)), at(200, 452, bowrail(a, 326)))
    for x, h in ((-104, 36), (-58, 30), (58, 30), (104, 36)): a.add(at(200 + x, 484, line('M0 0V8', '#8A5410', 1.6) + at(0, 8, g('gh', bell(a, h)))))
    a.add(at(200, 640, g('jh', cradle(a, 216))))
    a.add(at(200, 584, g('tilak', glow(a, 46, '#FFF3A8', 1), ring(8, 7, a.sym(path('M-1.5 0L0 -25L1.5 0Z', '#FFFBE0'))), circ(0, 0, 4, '#fff'))))
    for x in (54, 346): a.add(at(x, 758, diya(a, 42)))
    a.add(at(122, 762, panjiri(a, 62)), at(278, 762, conch(a, 56)), *(at(x, y, marigold(a, r)) for x, y, r in ((176, 758, 9), (194, 766, 7), (222, 760, 8), (84, 772, 7), (318, 774, 7))))
def cover(a):   # inside the pavilion, a moment after noon
    W, H = 400, 480; a.add(rect(0, 0, W, H, a.lin('#FFD84A', '#FFE88A', '#FFF3C2')), rect(0, 0, W, H, a.tile(44, 44, at(22, 22, ring(6, 3, petal(8, 3, '#F2A81E', o=.35))) + circ(0, 0, 1.6, '#E8801E', o=.4))))
    cl = a.clip(path(cusped(296, 372, 9), '#fff', t='translate(200 400)')); a.add(at(200, 404, path(cusped(330, 398, 9), a.lin('#C04A1A', '#F28A4A', '#A83A12', a=20), stroke='#FFF1B8', sw=2)))
    a.add(f'<g clip-path="{cl}">' + rect(40, 0, 320, 420, a.lin(('#7CC4E4', 0), ('#C6E8EA', .5), ('#FFF0BC', .8))) + at(200, 82, surya(a, 30)) + at(98, 140, cloud(70, '#FFFDF6', .85)) + at(312, 120, cloud(62, '#FFFDF6', .85)) + town(a, 400, 312, .8) + river(a, 400, 328, 420) + '</g>')
    a.add(path('M188 112L112 372Q200 396 288 372L212 112Z', a.lin(('#FFFBE0', 0, 0), ('#FFFBE0', .1, .85), ('#FFE27A', .6, .42), ('#FFD23A', 1, .2)))); floor(a, W, 392, H)
    a.add(at(200, 356, cradle(a, 236)), at(200, 312, glow(a, 80, '#FFF3A8', .75)), at(200, 170, bowrail(a, 258)))
    for x, h in ((-70, 30), (-34, 26), (34, 26), (70, 30)): a.add(at(200 + x, 200, bell(a, h)))
    a.add(at(64, 446, panjiri(a, 60)), at(344, 448, kalash(a, 74)), at(122, 452, diya(a, 38)), *(at(x, y, marigold(a, r)) for x, y, r in ((200, 446, 10), (222, 452, 8), (178, 453, 8), (286, 452, 8))))
    a.add(toran(a, 400, 2, 11, 12))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 52); a.add(at(120, 26, surya(a, 11)), *(at(120 + s * 66, 26, at(0, 0, line('M-34 0Q0 -14 36 0', gold(a), 3) + line('M-34 0H36', '#7A4414', 1) + circ(36, 0, 2.4, '#C3272B') + circ(-34, 0, 2.4, '#C3272B')), sx=s) for s in (-1, 1))); a.save(OUT + 'divider.svg')
