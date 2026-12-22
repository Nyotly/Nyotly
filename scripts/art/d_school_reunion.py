"""School reunion (school-reunion-001): a steel tiffin carrier on the last bench. Each tier the guest opens floats up and lets a school memory out:
idli and podi, marbles and a top, a paper plane from the maths notebook, ribbons and chalk. Then the bell rings."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/school-reunion-001/assets/')
NAVY, BLUE, SKY, GREY, WHITE, MAR, CH = '#16305C', '#2F5FA8', '#CFE0F2', '#6C7A8C', '#FFFFFF', '#C8344A', '#F5C945'
def steel(a, h=False): return a.lin(('#6F7B88', 0), ('#C9D2DA', .1), ('#FFFFFF', .24), ('#D3DBE2', .4), ('#93A0AD', .62), ('#E9EEF2', .8), ('#7D8996', 1), a=0)
def tier(a, w=196, h=44):   # an open steel box, front rim on y=0 (top edge), body going down; empty mouth drawn first
    b = steel(a); r = w/2
    back = ell(0, 0, r, 15, '#8995A2') + ell(0, 1.5, r-5, 12, a.lin('#4E5A68', '#A9B4BF'))
    front = path(f'M{-r} 0A{r} 15 0 0 0 {r} 0V{h}A{r} 15 0 0 1 {-r} {h}Z', b) + path(f'M{-r} 0A{r} 15 0 0 0 {r} 0', 'none', stroke='#FFFFFF', sw=3) + path(f'M{-r} 3.4A{r} 15 0 0 0 {r} 3.4', 'none', stroke='#5E6A77', sw=1, so=.6) + path(f'M{-r} {h-9}A{r} 15 0 0 0 {r} {h-9}', 'none', stroke='#5E6A77', sw=1.4, so=.45) + path(f'M{-r} {h-6}A{r} 15 0 0 0 {r} {h-6}', 'none', stroke='#fff', sw=1.4, so=.8)
    return back, front
def lid(a, w=196):
    b = steel(a); r = w/2; return path(f'M{-r-3} 0A{r+3} 15.6 0 0 0 {r+3} 0V-12A{r+3} 15.6 0 0 0 {-r-3} -12Z', b) + ell(0, -12, r+3, 15.6, a.lin('#F7FAFC', '#A9B6C2', a=20)) + ell(0, -13, r-14, 11, 'none', stroke='#8896A4', sw=1.2) + ell(0, -14, r*.42, 6, a.lin('#fff', '#B9C4CE')) + path(f'M-28 -18Q-28 -44 0 -44T28 -18', 'none', stroke='#8896A4', sw=8, cap='round') + path(f'M-28 -18Q-28 -44 0 -44T28 -18', 'none', stroke='#E9EEF2', sw=4, cap='round')
def idli(a): return ell(0, 0, 27, 12, '#E3DED2') + path('M-27 0Q-25 -19 0 -19T27 0Q0 11 -27 0Z', a.lin('#FFFFFF', '#EAE6DB')) + ell(-8, -11, 7, 2.6, '#fff', o=.9)
def marble(a, r, c, d): return circ(0, 0, r, a.rad('#fff', c, d, cx=.34, cy=.3, r=.85)) + path(f'M{-r*.6} {r*.3}Q0 {-r*.7} {r*.7} {-r*.1}Q0 {r*.1} {-r*.6} {r*.3}Z', '#fff', o=.6) + circ(-r*.35, -r*.4, r*.16, '#fff')
def top(a): return path('M-24 -26Q-26 -44 0 -46Q26 -44 24 -26Q16 -8 2 0H-2Q-16 -8 -24 -26Z', a.lin('#C8344A', '#F06A5A', '#8E1C30', a=0)) + path('M-24.6 -30H24.6L23 -23H-23Z', CH) + path('M-17 -14H17L11 -8H-11Z', '#1F8A70') + rect(-1.6, -2, 3.2, 10, '#6C7A8C') + rect(-5, -54, 10, 10, '#8E1C30', 3)
def pplane(a, grid=True):
    p = a.tile(8, 8, rect(0, 0, 8, 8, '#fff') + line('M8 0H0V8', '#9DBDE0', .8)); return path('M-46 8L52 -30L-14 18Z', p) + path('M-14 18L52 -30L-6 36Z', '#B9CDE4') + path('M-14 18L52 -30L6 26Z', '#E4EEF8') + line('M-46 8L52 -30L6 26L-14 18Z', '#7C9BC0', 1)
def boat(a): return path('M-30 0L-20 16H20L30 0L0 0Z', '#fff', stroke='#7C9BC0', sw=1) + path('M-16 0L0 -24L16 0Z', '#E4EEF8', stroke='#7C9BC0', sw=1) + line('M0 -24V0', '#7C9BC0', 1)
def ribbon(c='#C8344A', d='#8E1C30'): return path('M0 0C-10 -26 -44 -28 -40 -6C-38 10 -12 8 0 0ZM0 0C10 -26 44 -28 40 -6C38 10 12 8 0 0Z', c) + path('M0 0C-12 -10 -30 -14 -31 -6C-30 2 -12 4 0 0ZM0 0C12 -10 30 -14 31 -6C30 2 12 4 0 0Z', d, o=.6) + path('M-4 2L-20 34L-9 30L-3 38L4 4ZM4 2L18 32L8 30L2 36L-3 4Z', c) + rect(-6, -6, 12, 11, d, 4)
def chalk(c): return rect(-4, -40, 8, 40, c, 2) + ell(0, -40, 4, 1.6, '#fff')
def gong(a): return line('M0 -60L-26 -20M0 -60L26 -20', '#5A4632', 2.4) + circ(0, 14, 50, a.rad('#FFE9A0', '#E0A93A', '#94611A', cx=.36, cy=.3, r=.8)) + circ(0, 14, 40, 'none', stroke='#8A5A18', sw=1.6, so=.6) + circ(0, 14, 46.6, 'none', stroke='#FFF3C8', sw=1.4, so=.8) + circ(-26, -20, 3, '#5A4632') + circ(26, -20, 3, '#5A4632')
def mallet(): return rect(-3, 0, 6, 62, '#8E5630', 3) + rect(-15, -14, 30, 20, '#6B3B20', 5)
def bag(a): return path('M-44 0Q-50 -78 -30 -92H30Q50 -78 44 0Z', a.lin(BLUE, NAVY)) + path('M-14 -92Q-14 -110 0 -110T14 -92', 'none', stroke=NAVY, sw=6) + path('M-34 0V-40Q-34 -48 -26 -48H26Q34 -48 34 -40V0Z', '#3C70BE') + line('M-34 -34H34', CH, 3) + rect(-6, -40, 12, 14, '#D3DBE2', 2) + line('M-36 -72Q0 -60 36 -72', '#3C70BE', 3)
def notebook(c='#A9713F', l=MAR): return rect(-34, -9, 68, 9, c, 1.5) + rect(-31, -7.4, 65, 5.4, '#fff') + rect(-34, -9, 7, 9, l, 1)
def wall(a, y=640):
    a.add(rect(0, 0, 400, y, a.lin('#E8F0F8', '#D2E0EE')), rect(0, y-196, 400, 196, a.lin('#5F87BE', '#41699F')), rect(0, y-200, 400, 7, '#F7FAFD'), rect(0, y-193, 400, 3, '#2C4C7C', o=.4))
def scene(a):
    wall(a); a.add(rect(0, 640, 400, 180, '#2C4C7C'))
    # window with morning light, the bell on its hook
    a.add(at(20, 236, rect(-8, -8, 104, 176, '#fff') + rect(0, 0, 88, 160, a.lin('#BFE0F7', '#EAF6E6')) + circ(20, 130, 34, '#7DB86C') + circ(62, 140, 38, '#5E9F58') + rect(0, 0, 88, 160, 'none', stroke='#9FB4CC', sw=2) + line('M44 0V160M0 54H88M0 108H88', '#9FB4CC', 4) + rect(-14, 166, 116, 10, '#C3D2E2', 2)))
    a.add(path('M108 236L330 640H120L20 400Z', '#fff', o=.12), rect(296, 226, 84, 9, '#6B4A30', 3), at(340, 292, g('sch-gong', gong(a)), s=.82), at(290, 262, g('sch-mal', mallet()), s=.8))
    # bench
    a.add(rect(0, 690, 400, 22, a.lin('#D9A066', '#B97B42')), rect(0, 712, 400, 108, a.lin('#94602F', '#6B4320')), ''.join(line(f'M0 {y}Q200 {y+4} 400 {y-2}', '#6B4320', 1, o=.45) for y in (696, 703)), rect(0, 712, 400, 6, '#3A2210', o=.35), line('M46 744l10 12l16 -20M330 742h26M343 742v18', '#4A2C14', 2, o=.5))
    a.add(at(42, 700, bag(a), s=.86), at(358, 703, notebook() + at(-3, -9, notebook('#8A5C34', BLUE)) + at(2, -18, notebook('#B98450', '#1F8A70')), s=.86), at(330, 710, pencil(a, 60), r=82))
    a.add(at(200, 702, shadow(118, 11, .3, '#2A1608')))
    B = 650; T = 44   # rim of the lowest tier; each tier sits 44 higher
    mem = [at(-46, 2, idli(a)) + at(4, -6, idli(a)) + at(50, 3, idli(a)) + at(-20, -16, idli(a)) + at(34, -15, idli(a)) + ''.join(circ(-60+i*8.2, -14 - abs((i % 5)-2)*3, 1.7, '#C8561E') for i in range(16)),
           at(-56, -6, marble(a, 14, '#5FC7E8', '#1C5FA0')) + at(-28, -2, marble(a, 12, '#8ADF9A', '#1F8A50')) + at(-38, -22, marble(a, 11, '#FFC45A', '#C8561E')) + at(18, 4, top(a), r=14) + at(52, -4, marble(a, 14, '#F59AB0', '#B3234A')) + at(74, 0, marble(a, 9, '#C6B4F2', '#5A3FA8')),
           at(-34, -10, boat(a), r=-6) + at(34, -14, pplane(a), s=.92, r=-4),
           at(-20, -8, ribbon()) + at(50, 4, chalk('#fff'), r=14) + at(60, 4, chalk('#F9A9B8'), r=26) + at(40, 4, chalk('#A9D8F2'), r=4) + at(-66, 2, chalk(CH), r=-22)]
    inner = at(200, B - 3*T, '') 
    inner = g('sch-lift sch-lidl', g('sch-lid', at(200, B-3*T-1, lid(a))))
    for i in (3, 2, 1, 0):
        bk, fr = tier(a); y = B - i*T
        inner = g(f'sch-t sch-t{i+1}', at(200, y, bk), g('sch-mem', at(200, y, mem[i], s=.86)), at(200, y, fr), inner, tap=True); inner = g('sch-lift', inner) if i else inner
    a.add(inner)
    clip = lambda k: at(200 + k*104, 0, rect(-5, 474, 10, 226, '#8896A4', 4) + rect(-3, 474, 4, 226, '#E9EEF2', 2) + ''.join(rect(-8, 648-44*i-4, 16, 8, '#6C7A8C', 2) for i in range(4)))
    a.add(g('sch-frame', clip(-1), clip(1), path('M96 480V460Q96 434 122 434H278Q304 434 304 460V480', 'none', stroke='#6C7A8C', sw=10) + path('M96 480V460Q96 434 122 434H278Q304 434 304 460V480', 'none', stroke='#E9EEF2', sw=4), rect(150, 425, 100, 17, NAVY, 8)))
    a.add(g('sch-fly sch-f1', at(80, 300, pplane(a), s=.7)), g('sch-fly sch-f2', at(300, 470, pplane(a), s=.5)))
def cover(a):   # the assembly ground from the corridor: the bell, the flag-less pole of planes, the tiffin open
    a.add(rect(0, 0, 400, 480, a.lin('#9CC7EE', '#DCEBF7', ('#EEF4FA', .8))))
    a.add(at(68, 74, cloud(110)), at(330, 120, cloud(80)))
    # the school: two floors, arches, a clock
    s = rect(-170, -150, 340, 150, '#F7E7C6') + rect(-176, -158, 352, 11, '#B4513C', 2) + rect(-176, -80, 352, 7, '#B4513C') + rect(-44, -206, 88, 206, '#FFF1D4') + path('M-54 -206L0 -244L54 -206Z', '#B4513C') + circ(0, -180, 17, '#fff', stroke=NAVY, sw=3) + line('M0 -180V-191M0 -180L8 -175', NAVY, 2.4)
    for i in (-3.35, -2.25, 1.15, 2.25, ): s += ''.join(at((i+.55)*46, y, path(pointed(30, 56), NAVY if 0 else '#4A6FA5') + line('M-15 -22H15M-5 0V-22M5 0V-22', '#F7E7C6', 2)) for y in (-88, -4))
    s += at(0, 0, path(pointed(48, 88), '#7A3B2A') + line('M0 0V-84', '#4E2216', 2)) + ''.join(at(x, -108, path(pointed(22, 40), '#4A6FA5')) for x in (-18, 18))
    a.add(at(200, 336, s), at(20, 340, tree(a, 130)), at(384, 344, tree(a, 150)), rect(0, 334, 400, 150, a.lin('#E8C48E', '#D9AE74')), rect(0, 334, 400, 5, '#A87C48', o=.4))
    a.add(*(at(x, y, circ(0, 0, 60, '#fff', fo=0) + pplane(a), s=k, r=q) for x, y, k, q in ((92, 190, .62, 8), (300, 66, .8, -6), (356, 214, .42, 10), (190, 44, .38, 0))))
    # near: the open tiffin and the bell post
    a.add(rect(0, 424, 400, 60, a.lin('#D9A066', '#94602F')), rect(0, 424, 400, 4, '#F2C48E'))
    bk, fr = tier(a, 150, 44); a.add(at(118, 426, shadow(90, 8)), at(118, 380, bk + at(-30, 0, idli(a), s=.85) + at(16, -4, idli(a), s=.85) + at(-6, -16, idli(a), s=.85) + at(48, 0, idli(a), s=.7) + fr), at(230, 424, shadow(60, 6)), at(212, 424, top(a), r=16), at(248, 412, marble(a, 13, '#5FC7E8', '#1C5FA0')), at(276, 415, marble(a, 10, '#F59AB0', '#B3234A')), at(344, 424, notebook('#A9713F', MAR) + at(-3, -9, notebook('#8A5C34', BLUE)) + at(2, -18, notebook('#B98450', '#1F8A70')) + at(-2, -40, ribbon(), s=.6)))
    a.add(rect(0, 440, 400, 40, a.lin((WHITE, 0, 0), ('#F3F7FC', .9, 1))))
a = Art(400, 820, 3); scene(a); a.save(OUT+'scene.svg'); a = Art(400, 480, 3); cover(a); a.save(OUT+'cover.svg')
a = Art(240, 44); a.add(line('M6 30H86M154 30H234', '#8FA9CB', 2, dash='7 7'), at(120, 25, pplane(a), s=.62)); a.save(OUT+'divider.svg')
