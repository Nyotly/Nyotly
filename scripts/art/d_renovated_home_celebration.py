"""Renovated home (renovated-home-celebration-001): three drops of tired old wallpaper peel off; behind them the wall has been painted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/renovated-home-celebration-001/assets/')
AUB, PINK, TAN, BUT, CORL, SKY, WOOD = '#4F1740', '#F0568B', '#FF8A3D', '#FFE7B0', '#F2684A', '#3FA7C9', '#C98246'
def damask(a):   # the old paper: brown and moss, a print from grandfather's time
    t = lambda s: path(f'M0 {-30*s}C{15*s} {-18*s} {17*s} {-3*s} 0 {8*s}C{-17*s} {-3*s} {-15*s} {-18*s} 0 {-30*s}Z', '#8B7240') + path(f'M0 {-21*s}C{7*s} {-14*s} {8*s} {-6*s} 0 {2*s}C{-8*s} {-6*s} {-7*s} {-14*s} 0 {-21*s}Z', '#C9B277') + ''.join(path(f'M0 {8*s}C{x*11*s} {2*s} {x*21*s} {7*s} {x*19*s} {17*s}C{x*15*s} {9*s} {x*7*s} {11*s} 0 {15*s}Z', '#6F6B35') for x in (-1, 1)) + line(f'M0 {8*s}V{25*s}', '#6F6B35', 2)
    return a.tile(67, 92, rect(0, 0, 67, 92, '#B7A067') + rect(0, 0, 67, 92, '#A38B52', o=.25) + at(33.5, 36, a.sym(t(1))) + at(0, 82, a.sym(t(1))) + at(67, 82, a.sym(t(1))) + at(0, -10, a.sym(t(1))) + at(67, -10, a.sym(t(1))) + ''.join(line(f'M{x} 0V92', '#8B7240', .8, o=.5) for x in (3, 64)))
TILE = lambda a, s=44: a.tile(s, s, rect(0, 0, s, s, '#FBEFE0') + ''.join(at(x, y, circ(0, 0, s * .3, '#2C8FB0') + circ(0, 0, s * .2, '#FBEFE0')) for x in (0, s) for y in (0, s)) + at(s / 2, s / 2, ring(4, 0, petal(s * .3, s * .12, CORL), 45) + circ(0, 0, s * .06, AUB)) + rect(0, 0, s, s, 'none', stroke='#E6D2BB', sw=1))
def armchair(a, w=132, c=(PINK, '#C2336A')):
    k = w / 132; f = a.lin(*c)
    return at(0, 0, shadow(74, 8, .28, AUB) + line('M-46 -14L-52 0M46 -14L52 0', '#8A5228', 6) + path('M-46 -62V-108Q-46 -134 -20 -134H20Q46 -134 46 -108V-62Z', f) + ''.join(circ(x, -104, 2.4, c[1]) for x in (-20, 0, 20)) + rect(-48, -62, 96, 26, '#FF7FA9', 11) + rect(-48, -40, 96, 28, f, 6) + rect(-66, -84, 28, 72, a.lin(c[0], c[1], a=60), 13) + rect(38, -84, 28, 72, a.lin(c[0], c[1], a=60), 13) + at(4, -74, rect(-19, -17, 38, 34, BUT, 7) + path('M-19 -4H19M-19 5H19', stroke=TAN, sw=3.4), r=12), s=k)
def pendant(a, l=190): return line(f'M0 0V{l}', AUB, 2) + at(0, l, glow(a, 74, '#FFD66E', .75)) + path(f'M-34 {l+22}Q-32 {l-14} 0 {l-16}Q32 {l-14} 34 {l+22}Z', a.lin(TAN, '#E0561F', a=0)) + ell(0, l + 22, 34, 5, '#FFF3C4')
def ladder(a, h=250):   # an A-frame step ladder with drips of the new colours
    y, z = '#F6C243', '#D3981C'; k = h / 250; o = shadow(60, 7, .28, AUB) + line('M22 -238L54 0M-2 -238L32 -6', '#B07F18', 6) + ''.join(line(f'M{2+(238-v)*.14:.0f} {-v}L{24+(238-v)*.13:.0f} {-v}', '#B07F18', 4) for v in (40, 96, 152))
    o += line('M-18 -238L-54 0', y, 8) + line('M16 -238L8 0', y, 8) + ''.join(rect(-20 - (238 - v) * .151, -v, 36 - 0 + (238 - v) * .12, 9, a.lin('#FFDE84', z), 2) for v in (44, 86, 128, 170, 208)) + rect(-28, -248, 58, 12, a.lin('#FFE29A', z), 3)
    return at(0, 0, o + path('M-34 -128V-119Q-31 -108 -28 -119V-128ZM-22 -208v14q3 8 6 0v-14Z', CORL) + path('M-6 -44v12q3 8 6 0v-12Z', SKY), s=k)
def tin(a, c, h=44, open_=True, drip=True):
    w = h * .5; o = shadow(w * 1.15, 5, .28, AUB) + rect(-w, -h, w * 2, h, a.lin('#C9D2DB', '#FFFFFF', '#A9B4C0', a=0), 3) + rect(-w, -h * .72, w * 2, h * .46, c) + circ(0, -h * .49, h * .13, '#fff', o=.85) + ell(0, -h, w, h * .13, '#E8EDF2') + ell(0, -h, w * .86, h * .1, c)
    return o + (path(f'M{-w*.7} {-h*.96}V{-h*.5}Q{-w*.52} {-h*.32} {-w*.34} {-h*.5}V{-h*.74}Q{-w*.2} {-h*.62} {-w*.08} {-h*.74}V{-h*.92}Z', c) if drip else '')
def roller(a, c, l=96): return line(f'M0 0V{-l*.5}Q0 {-l*.58} {l*.14} {-l*.6}H{l*.34}V{-l*.8}H{l*.26}', '#7C8894', 3.4) + rect(-5, -l * .1, 10, l * .42, AUB, 5) + rect(-l * .34, -l * .92, l * .62, l * .23, a.lin('#fff', c, c), 6)
def shelfset(a, x, y, w=120):
    return at(x, y, rect(0, 0, w, 8, WOOD, 2) + rect(0, 8, w, 4, AUB, o=.14) + line(f'M14 8v14M{w-14} 8v14', '#8A5228', 4) + ''.join(rect(8 + i * 12, -h, 10, h, c, 1.5) for i, (h, c) in enumerate(((40, SKY), (46, AUB), (36, TAN), (43, '#3E9B78')))) + at(w - 32, 0, path('M-15 -22H15L10 0H-10Z', '#fff') + ''.join(at(p, -20, leaf(l, 8, '#6CC58C', '#2B8A5C'), r=q) for p, l, q in ((-5, 34, -50), (5, 34, 50), (-3, 42, -20), (4, 40, 24)))))
def newwall(a, W=400, H=620):
    o = rect(0, 0, W, H, a.lin('#FFF0CC', BUT)) + path(f'M52 {H}V382A148 148 0 0 1 348 382V{H}Z', a.lin(CORL, '#E0523A')) + path(f'M86 {H}V386A114 114 0 0 1 314 386V{H}Z', a.lin('#FF9A5C', TAN))
    o += rect(0, H - 14, W, 14, '#FFFDF6') + rect(0, H - 14, W, 2, AUB, o=.15)
    # new frames, and one old photograph frame kept from before
    o += at(156, 342, rect(-37, -46, 74, 92, '#fff', 3) + rect(-37, -46, 74, 92, 'none', 3, stroke=AUB, sw=4) + rect(-25, -34, 50, 68, '#D8F0F4') + circ(9, -14, 9, TAN) + path('M-25 34V10Q-10 -4 4 12T25 8V34Z', SKY)) + at(238, 330, ell(0, 0, 31, 38, '#FFF8E8', stroke='#9A6430', sw=6) + path('M-15 16H15V-4L0 -19L-15 -4Z', CORL) + rect(-4, 3, 8, 13, AUB) + path('M-19 -3L0 -22L19 -3', stroke=AUB, sw=3.4, cap='round', join='round')) 
    return o + shelfset(a, 140, 440, 122)
def scene():
    a = Art(400, 820); FY = 620
    a.add(newwall(a, 400, FY), rect(0, FY, 400, 200, TILE(a)), rect(0, FY, 400, 200, a.lin((AUB, 0, .2), (AUB, .3, .02), (AUB, 1, .1))))
    a.add(g('lampn', at(371, 0, pendant(a, 300), s=.8)))
    a.add(at(206, 730, ell(0, 0, 160, 34, SKY) + ell(0, 0, 142, 28, 'none', stroke='#BFE9F4', sw=4, dash='3 9') + ell(0, 0, 118, 21, '#2C8FB0')), g('chair', at(212, 722, armchair(a, 164))))
    # old paper: three drops, each a window that slides down while its paper stays still
    dm = damask(a)
    for i in range(3):
        x = [-4, 131, 266][i]; w = 138; s = (16, -13, 18)[i]; sh = a.lin('#8F7A44', '#F4E9C6', '#CDBB86', '#A08A50')
        cp = a.clip(path(f'M{x} {-10-s/2}L{x+w} {-10+s/2}V{FY}H{x}Z', '#000'))
        paper = rect(x, -30, w, FY + 30, dm) + rect(x, -30, w, FY + 30, a.lin(('#5B4A1F', 0, .28), ('#fff', .12, .08), ('#5B4A1F', 1, .16), a=0)) + (path('M150 330q10 26 -4 44t8 60', 'none', stroke='#6E5A2A', sw=1.4, o=.7) + ell(206, 210, 44, 22, '#7A6430', o=.22) if i == 1 else '') + rect(x, FY - 26, w, 26, '#6B4A2A') + rect(x, FY - 26, w, 3, '#8F6A40')
        a.add(g(f'drop p{i}', g('dwin', g('dold', paper), cp=cp), g('roll', path(f'M{x-2} {-s/2+4}L{x+w+2} {s/2+4}l0 16L{x-2} {-s/2+22}Z', AUB, o=.22), path(f'M{x-3} {-24-s/2}L{x+w+3} {-24+s/2}Q{x+w+9} {-9+s/2} {x+w+3} {6+s/2}L{x-3} {6-s/2}Q{x-9} {-9-s/2} {x-3} {-24-s/2}Z', sh), ell(x + w + 3, -9 + s / 2, 5, 15, '#C9B277'), ell(x + w + 3, -9 + s / 2, 2.4, 8, '#7A6430'))))
    a.add(g('oldlamp', line('M362 0V150', '#3E3220', 1.6), path('M352 150h20v12h-20Z', '#3E3220'), circ(362, 172, 12, '#D9CDA0'), circ(362, 172, 12, 'none', stroke='#8B7240', sw=1)))
    # dust sheet over the furniture and floor
    ds = a.lin('#FBF8F2', '#D9D2C6'); a.add(g('sheet', path('M104 742Q112 560 170 556Q214 544 262 558Q312 566 322 742Q352 774 420 768V840H-20V764Q70 776 104 742Z', ds), *(line(d, '#B9AFA0', 2.4, o=.6) for d in ('M150 580Q138 660 118 740', 'M190 566Q184 650 196 752', 'M246 566Q256 660 246 756', 'M288 590Q300 670 306 744', 'M20 786Q120 760 206 792T400 784')), *(circ(x, y, r, c, o=.9) for x, y, r, c in ((60, 792, 4, CORL), (74, 782, 2.4, CORL), (298, 790, 3.4, TAN), (340, 800, 4.6, SKY)))))
    a.add(g('lad', at(66, 714, ladder(a, 268))))
    a.add(g('tins', at(352, 704, tin(a, TAN, 48)), at(318, 730, tin(a, CORL, 46)), at(372, 738, tin(a, SKY, 42))))
    a.save(OUT + 'scene.svg')
def cover():   # one corner of the room: a last curl of the old paper beside the finished wall
    a = Art(400, 480); a.add(rect(0, 0, 400, 392, a.lin('#FFF0CC', BUT)), path('M96 392V214A128 128 0 0 1 352 214V392Z', a.lin(CORL, '#E0523A')), path('M126 392V218A98 98 0 0 1 322 218V392Z', a.lin('#FF9A5C', TAN)))
    dm = damask(a); a.add(rect(0, 0, 60, 392, dm), rect(0, 0, 60, 392, a.lin(('#5B4A1F', 0, .3), ('#5B4A1F', 1, .05), a=0)), path('M58 0L52 40L62 96L50 150L60 214L48 262L58 330L52 392H72V0Z', '#FFF0CC'), path('M56 96Q92 104 96 146Q98 186 66 204Q60 152 50 150Z', a.lin('#F4E9C6', '#B7A067', a=0)), path('M66 204Q82 192 84 168Q82 186 58 196Z', AUB, o=.25))
    a.add(at(226, 182, rect(-36, -45, 72, 90, '#fff', 3) + rect(-36, -45, 72, 90, 'none', 3, stroke=AUB, sw=4) + rect(-24, -33, 48, 66, '#D8F0F4') + circ(9, -14, 9, TAN) + path('M-24 33V10Q-10 -4 4 12T24 8V33Z', SKY)), at(326, 0, pendant(a, 88)))
    a.add(rect(0, 380, 400, 12, '#FFFDF6'), rect(0, 392, 400, 88, '#FFE9DC'), ell(214, 430, 176, 26, SKY), ell(214, 430, 156, 21, 'none', stroke='#BFE9F4', sw=4, dash='3 9'), at(224, 428, armchair(a, 178)))
    a.add(at(104, 424, tin(a, CORL, 50)), at(132, 440, tin(a, SKY, 40)), at(64, 430, roller(a, TAN, 104), r=-14), at(350, 424, shadow(28, 5, .28, AUB) + ''.join(at(x, -44, leaf(l, w, '#6CC58C', '#2B8A5C'), r=q) for x, l, w, q in ((-4, 78, 14, -44), (4, 76, 14, 42), (-2, 98, 15, -16), (3, 94, 15, 18))) + path('M-26 -50H26L18 0H-18Z', a.lin('#fff', '#E8D5C8', a=0)) + rect(-26, -36, 52, 7, CORL)))
    a.save(OUT + 'cover.svg')
def divider():   # a stroke of the roller in three colours
    a = Art(240, 40); a.add(*(path(f'M{x} {y}h{w}q5 4 0 9h-{w+4}q-5 -5 4 -9Z', c) for x, y, w, c in ((30, 6, 118, CORL), (22, 16, 140, TAN), (34, 26, 112, SKY))), line('M206 32V26Q206 21 200 21H190', '#7C8894', 3), rect(202, 29, 8, 11, AUB, 3), rect(170, 5, 20, 31, a.lin('#fff', '#F6D9C6', a=0), 5)); a.save(OUT + 'divider.svg')
scene(); cover(); divider()
