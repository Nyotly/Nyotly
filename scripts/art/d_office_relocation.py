"""Office relocation (office-relocation-001): the whole office on one trolley, pulled from the old building to the new one."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/office-relocation-001/assets/')
O, O2, INK = '#F2641C', '#C9480B', '#2C3138'
def carton(a, w, h, c=('#E0A96B', '#C58645'), tape='#F4DDB4', mark=''):   # stands on (0,0)
    o = rect(-w / 2, -h, w, h, a.lin(c[0], c[1], a=70), 2) + path(f'M{w/2-w*.16} {-h}H{w/2-2}Q{w/2} {-h} {w/2} {-h+2}V-2Q{w/2} 0 {w/2-2} 0H{w/2-w*.16}Z', '#7A4A1C', o=.16) + rect(-w * .09, -h, w * .18, h * .36, tape) + line(f'M{-w/2} {-h+.8}H{w/2}', '#F6CF9A', 1.4)
    if mark == 'up': o += line(f'M{-w*.32} {-h*.16}V{-h*.38}M{-w*.38} {-h*.31}L{-w*.32} {-h*.39}L{-w*.26} {-h*.31}M{-w*.2} {-h*.16}V{-h*.38}M{-w*.26} {-h*.31}L{-w*.2} {-h*.39}L{-w*.14} {-h*.31}M{-w*.4} {-h*.11}H{-w*.12}', '#7A4A1C', 1.6)
    if mark == 'glass': o += at(w * .24, -h * .16, path('M-5 -15H5Q5 -6 1 -5V-1H4V0H-4V-1H-1V-5Q-5 -6 -5 -15Z', '#7A4A1C'))
    if mark == 'label': o += rect(-w * .4, -h * .4, w * .36, h * .24, '#fff', 1) + line(f'M{-w*.36} {-h*.32}H{-w*.1}M{-w*.36} {-h*.25}H{-w*.18}', O, 1.6)
    return o
def monstera(a, h=96):   # office plant in a grey pot, stands on (0,0)
    def lf(s, r, x, y): return line(f'M0 {-h*.3}Q{x*.4} {y*.7} {x} {y}', '#2F6B4A', 2) + at(x, y, path('M0 6C-20 2 -22 -20 -8 -28L-9 -20L-3 -27Q0 -31 0 -32Q1 -31 4 -27L10 -20L9 -28C22 -20 20 2 0 6Z', a.lin('#5AA57A', '#27694A')) + line('M0 4V-26M0 -4L-12 -12M0 -4L12 -12M0 -12L-9 -20M0 -12L9 -20', '#BFE3C8', .9, o=.8), s=s, r=r)
    return lf(.8, -58, -30, -h * .52) + lf(.8, 60, 30, -h * .55) + lf(.95, -24, -17, -h * .76) + lf(.95, 26, 17, -h * .8) + lf(1, 0, 0, -h * .62) + path(f'M-18 {-h*.32}H18L13 0H-13Z', a.lin('#F4F1EC', '#BFC3C9', a=0)) + rect(-20, -h * .36, 40, 6, '#FFFFFF', 2)
def lamp(a): return ell(0, -2, 14, 3.4, INK) + line('M0 -4L-9 -34L10 -58', INK, 3) + circ(-9, -34, 3, O) + at(10, -58, path('M-6 -4L8 -8L22 12L0 18Z', O) + ell(11, 15, 11.5, 3, '#FFE2A8', t='rotate(-16 11 15)'), r=8)
def wheel(a, r=14): return circ(0, 0, r, INK) + circ(0, 0, r * .62, '#C9CED6') + ring(5, 0, line(f'M0 0V{-r*.6}', '#6B737E', 2)) + circ(0, 0, r * .18, INK)
def chair(a): return path('M-20 -92Q0 -99 20 -92L17 -52Q0 -47 -17 -52Z', a.lin('#5B6470', '#363C45')) + rect(-24, -50, 48, 11, '#454C57', 5) + rect(-3, -40, 6, 24, '#9AA2AD') + line('M0 -16L-20 -7M0 -16L20 -7M0 -16V-6', '#6B737E', 4) + ''.join(circ(x, -4, 4, INK) for x in (-20, 0, 20)) + line('M-27 -62V-50M27 -62V-50', '#2C3138', 4)
def trolley(a):   # flat platform trolley; wheels touch y 0
    m = a.lin('#FF8A45', O2)
    o = ell(0, 3, 132, 9, '#20242A', o=.3)
    o += at(-72, -38, carton(a, 74, 58, mark='up')) + at(4, -38, carton(a, 70, 68, ('#D89B5A', '#B87637'), mark='label')) + at(-80, -96, carton(a, 54, 40, ('#EBBB82', '#CF9250'), mark='glass')) + g('sway1', at(-24, -106, carton(a, 44, 32, ('#D89B5A', '#B87637')))) + g('plant', at(67, -38, monstera(a, 118))) + g('sway2', at(-84, -136, lamp(a), s=.92))
    o += rect(-116, -38, 226, 11, m, 4) + line('M-112 -36H106', '#FFC29A', 1.6) + path('M108 -32C130 -38 134 -110 146 -150', 'none', stroke=O2, sw=7, cap='round') + path('M108 -32C130 -38 134 -110 146 -150', 'none', stroke='#FF8A45', sw=3, cap='round') + rect(130, -159, 36, 9, INK, 4.5)
    return o + ''.join(at(x, -15, rect(-7, -14, 14, 12, '#6B737E', 2) + g('whl', wheel(a, 14))) for x in (-82, 76))
def tower(a, w, h, wall, edge, win, cols, rows, lit=None, cls='', door=INK):   # office block standing on (0,0)
    gx = (w - 20) / cols; gy = (h - 84) / rows; o = rect(-w / 2, -h, w, h, wall) + rect(-w / 2 - 4, -h - 7, w + 8, 10, edge, 1); l = ''
    for j in range(rows):
        for i in range(cols):
            x, y = -w / 2 + 10 + i * gx + 3, -h + 14 + j * gy; o += rect(x, y, gx - 6, gy - 9, win) + path(f'M{x} {y+gy-9}L{x+gx-6} {y}V{y+(gy-9)*.4}L{x+(gx-6)*.5} {y+gy-9}Z', '#fff', o=.13)
            if lit and (i * 3 + j * 5) % 7 != 1: l += rect(x, y, gx - 6, gy - 9, lit)
    return o + (g(cls, l) if lit else '')
def oldblock(a):
    o = tower(a, 210, 276, a.lin('#A9AFB8', '#8A919C', a=0), '#747C88', '#5F6875', 4, 4) + rect(-105, -66, 210, 66, '#7C8490') + rect(-34, -58, 68, 58, '#4B535F') + line('M0 -58V0', '#7C8490', 2) + rect(-92, -52, 44, 34, '#5F6875') + rect(48, -52, 44, 34, '#5F6875')
    return o + rect(-52, -80, 104, 16, '#6B737E', 2) + ''.join(circ(x, -72, 2, '#A9AFB8') for x in (-46, 46)) + at(70, -8, line('M0 0V-16M-13 -16H13V-34H-13Z', '#4B535F', 2) + rect(-13, -34, 26, 18, '#F4F1EC', 1) + line('M-7 -25H5M1 -29L6 -25L1 -21', O, 2.2)) + at(-20, -283, rect(-26, -20, 34, 20, '#8A919C') + circ(-9, -10, 7, '#6B737E') + line('M26 0V-34M20 -26H32', '#6B737E', 2))
def newblock(a, H=278):
    o = tower(a, 236, H, a.lin('#FF8A45', O, a=0), '#FFFFFF', '#7FA3B8', 4, round((H - 84) / 53), '#FFE2A0', 'nlit') + rect(-118, -76, 236, 76, a.lin('#FFF6EC', '#F1DCC8')) + rect(-104, -62, 56, 48, '#9CC0D0', 1) + rect(48, -62, 56, 48, '#9CC0D0', 1) + g('nlit', rect(-104, -62, 56, 48, '#FFE2A0', 1), rect(48, -62, 56, 48, '#FFE2A0', 1)) + at(-76, -14, line('M-20 0H20M-12 0V-14M12 0V-14M-16 -14H16', '#A6632B', 2.4)) + at(76, -14, line('M-20 0H20M-12 0V-14M12 0V-14M-16 -14H16', '#A6632B', 2.4))
    o += rect(-34, -66, 68, 66, '#FFD58A') + path('M-34 0L-16 -10H16L34 0Z', '#E9B25C') + g('dl', rect(-34, -66, 34, 66, '#567A8C') + rect(-30, -62, 26, 58, '#8FB6C7') + rect(-7, -38, 3, 14, '#fff')) + g('dr', rect(0, -66, 34, 66, '#567A8C') + rect(4, -62, 26, 58, '#8FB6C7') + rect(4, -38, 3, 14, '#fff'))
    return o + path('M-58 -76H58L66 -62H-66Z', INK) + ''.join(rect(-60 + i * 24, -76, 12, 14, '#fff', o=.16) for i in range(5)) + ''.join(at(x, 0, path('M-13 -20H13L10 0H-10Z', INK) + circ(0, -32, 15, '#3F8A62') + circ(-5, -37, 8, '#6DB58A')) for x in (-50, 50)) + g('flags', bunting(a, 236, 0, 13, 13, ('#fff', '#2C3138', '#FFC24A')), t='translate(-118 -92)') + at(20, -H - 7, ''.join(at(x, 0, circ(0, -9, q, c)) for x, q, c in ((-10, 13, '#3F8A62'), (12, 16, '#4F9C72'), (34, 12, '#3F8A62'))) + rect(-26, -8, 78, 8, '#fff', 1))
def lampost(): return line('M0 0V-150Q0 -168 20 -168', '#5F6875', 4) + rect(16, -172, 24, 7, '#5F6875', 3)
def street(a):   # houses and trees between the two buildings
    sh = lambda x, w, h, c: rect(x, 610 - h, w, h, c) + ''.join(rect(x + 9 + i * 17, 610 - h + 12 + j * 24, 9, 13, '#F4F1EC', o=.5) for i in range(int((w - 10) / 17)) for j in range(int((h - 20) / 24)))
    return sh(236, 58, 150, '#C3C8CF') + sh(294, 74, 206, '#B5BBC4') + sh(368, 52, 128, '#CDD1D7') + ''.join(at(x, 610, tree(a, h, c, '#6B5A4A')) for x, h, c in ((262, 104, ('#8FB89C', '#5E8F72')), (352, 128, ('#7FAB8E', '#4F8265')), (404, 94, ('#8FB89C', '#5E8F72'))))
def mapstrip(a):   # folded city map with the way between the two addresses; x 40 to 360, y 214 to 304
    o = rect(38, 218, 328, 92, '#20242A', 6, o=.16) + rect(36, 212, 328, 92, '#FBF8F2', 6) + ''.join(rect(x, y, w, h, c, 2) for x, y, w, h, c in ((44, 220, 52, 30, '#E4E6EA'), (102, 220, 40, 30, '#E4E6EA'), (148, 220, 60, 22, '#D5E7DA'), (214, 220, 50, 30, '#E4E6EA'), (270, 220, 38, 22, '#E4E6EA'), (314, 220, 42, 30, '#E4E6EA'), (44, 258, 38, 38, '#D5E7DA'), (88, 258, 54, 38, '#E4E6EA'), (148, 250, 48, 46, '#E4E6EA'), (202, 258, 62, 16, '#E4E6EA'), (202, 280, 62, 16, '#E4E6EA'), (270, 250, 38, 46, '#E4E6EA'), (314, 258, 42, 38, '#E4E6EA')))
    o += path('M36 306Q100 268 150 312', 'none', stroke='#BFDDEA', sw=0) + ''.join(rect(x, 212, 82, 92, '#2C3138', o=.035) for x in (118, 282)) + line('M64 254H336', '#C3C8CF', 4, dash='2 8')
    o += f'<g clip-path="{a.clip(rect(60, 240, 280, 28, "#fff"))}">' + g('route', rect(-216, 251, 280, 6, O, 3), svg_origin=True) + '</g>'
    return o + circ(64, 254, 7, '#fff', stroke='#6B737E', sw=4) + at(336, 254, path('M0 4C-13 -12 -15 -18 -15 -24A15 15 0 0 1 15 -24C15 -18 13 -12 0 4Z', O) + path('M-7 -20V-28L0 -34L7 -28V-20Z', '#fff')) + g('van', circ(64, 254, 9, O, stroke='#fff', sw=3), svg_origin=True)
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#F7F3EC', '#F3E7D8', '#F6D9BE')), at(334, 372, circ(0, 0, 40, '#FFE0B0')), g('farc', skyline(a, 640, 612, '#DDD9D3', '#F3EBDD', hmax=200)))
    a.add(g('world', at(116, 610, oldblock(a)), street(a), at(566, 610, newblock(a)), at(228, 616, lampost()), at(436, 616, lampost())))
    a.add(rect(0, 608, 400, 212, a.lin('#D3D5D9', '#BFC3C9')), rect(0, 608, 400, 5, '#F4F1EC'), g('tiles', line(''.join(f'M{x} 613L{x-46} 712' for x in range(20, 860, 62)), '#A9AFB8', 1.6)), rect(0, 712, 400, 9, '#EDEBE7'), rect(0, 721, 400, 99, '#4B535F'), g('dash', ''.join(rect(x, 780, 44, 5, '#F4F1EC', 2, o=.7) for x in range(10, 860, 84))))
    a.add(mapstrip(a), g('trolley', at(152, 692, trolley(a), s=.92)))
def cover(a):   # arrived: the first evening at the new door
    a.add(rect(0, 0, 400, 480, a.lin('#FFE3C4', '#F9C79B')), g('x', skyline(a, 400, 380, '#F3BE92', '#FFE9CF', hmax=210)), at(236, 392, newblock(a, 352).replace('class="dl"', 'class="dl" transform="translate(-26 0)"').replace('class="dr"', 'class="dr" transform="translate(26 0)"')))
    a.add(rect(0, 390, 400, 90, a.lin('#E6E3DE', '#F7F4EF')), rect(0, 390, 400, 4, '#fff'), at(44, 392, lampost()), at(134, 452, trolley(a), s=.9), at(352, 440, chair(a), s=.92), at(300, 456, carton(a, 52, 40, mark='label')))
a = Art(); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(line('M24 26H206', '#8A919C', 3, dash='1 8'), circ(16, 26, 5, 'none', stroke='#6B737E', sw=3), at(222, 30, path('M0 4C-9 -9 -11 -13 -11 -17A11 11 0 0 1 11 -17C11 -13 9 -9 0 4Z', O) + circ(0, -17, 4, '#fff')), at(110, 30, carton(a, 26, 20))); a.save(OUT + 'divider.svg')
