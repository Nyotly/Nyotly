"""Wedding functions (wedding-functions-001): an Udaipur lake palace at dusk; five jharokhas open on haldi, mehendi, sangeet, pheras and reception."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/wedding-functions-001/assets/')
M0, M1, M2, M3 = '#FFFAF4', '#F1E2DD', '#D3BCC6', '#9C86A6'   # marble: sunlit, plain, shade, deep shade (dusk violet)
KIND = {'haldi': ('#FFE27A', '#F2A516', '#C97A08'), 'mehendi': ('#B9D98A', '#4E8F3A', '#2B5E28'), 'sangeet': ('#C98BEA', '#7A35A8', '#451A68'), 'pheras': ('#FF9A6B', '#C4243A', '#7C0F22'), 'reception': ('#8FC6F2', '#2C5FA8', '#142F63')}
def inside(a, k, w, h):   # what each window opens on; drawn in the opening standing on (0,0)
    c = KIND[k]; o = rect(-w/2 - 2, -h - 4, w + 4, h + 6, a.rad(('#FFF6D8', 0), (c[0], .35), (c[1], .75), (c[2], 1), cy=.55, r=.72))
    mg = lambda r=4, cc=('#FFD04A', '#F08A14', '#C9560C'): a.sym(ring(8, r * .62, circ(0, 0, r * .42, cc[1])) + ring(6, r * .3, circ(0, 0, r * .36, cc[0])))
    if k == 'haldi':
        o += ''.join(at(x, -h + 2, ''.join(at(0, i * 6.4, mg(3.6, ('#FFE98A', '#FFB81F', '#D97A08') if j % 2 else ('#FFD04A', '#F08A14', '#C9560C'))) for i in range(n))) for j, (x, n) in enumerate(((-24, 8), (-16, 6), (-8, 4), (0, 3), (8, 4), (16, 6), (24, 8))))
        b = a.lin('#8A5A12', '#FCE28A', '#B8791F', '#7A4C0E', a=0); o += rect(-w/2, -7, w, 9, '#B96A06') + path('M-21 -24C-20 -8 -10 -5 0 -5C10 -5 20 -8 21 -24Z', b) + ell(0, -24, 22, 4.6, '#7A4C0E') + path('M-19 -24Q-10 -36 0 -34Q12 -38 19 -24Q0 -20 -19 -24Z', a.lin('#FFE45C', '#EFA50E')) + at(6, -30, path('M0 0L16 -17', 'none', stroke='#6B3F14', sw=2.4, cap='round')) + ''.join(at(x, -4, mg(4.4)) for x in (-25, 25))
    elif k == 'mehendi':
        hn = '#7A3512'; o += rect(-w/2, -6, w, 8, '#234F22') + circ(1, -33, 23.5, '#1D4420', o=.35) + circ(0, -35, 23, '#FFF3DC') + circ(0, -35, 20.5, 'none', stroke=hn, sw=.8) + at(0, -35, ring(12, 15.4, path('M0 3.6C-3 1 -2.6 -3 0 -5C2.6 -3 3 1 0 3.6Z', 'none', stroke=hn, sw=.8)) + circ(0, 0, 11.6, 'none', stroke=hn, sw=.8) + ring(8, 3, path('M0 0C-3.6 -2.4 -3 -6.4 0 -8C3 -6.4 3.6 -2.4 0 0Z', hn, o=.85)) + circ(0, 0, 2, '#FFF3DC', stroke=hn, sw=.8) + ring(24, 18, circ(0, 0, .8, hn)))
        o += at(11, -26, path('M0 0L15 -21Q20 -22 23 -15L3 1Z', a.lin('#FFE9A0', '#D9A136', '#8A5711', a=0), stroke='#6B4410', sw=.5) + path('M15 -21Q20 -22 23 -15L26 -20L20 -26Z', '#2F7034')) + ''.join(at(x, -4, leaf(17, 4.4, '#8FC76A', '#2F7034'), r=r) for x, r in ((-26, -20), (-22, 14), (-17, 44), (26, 20), (21, -12), (16, -44)))
        o += ''.join(at(x, -h + 2, line(f'M0 0V{l}', '#E9F5D0', .7) + ''.join(at(0, i * 7 + 3, a.sym(leaf(8, 2.6, '#DDF0B4', '#8FC76A')), r=(-1) ** i * 130) for i in range(int(l / 7)))) for x, l in ((-22, 24), (-11, 12), (11, 12), (22, 24)))
    elif k == 'sangeet':
        o += ''.join(path(f'M{x} {-h}L{x*.2-9} 0H{x*.2+9}Z', a.lin(('#FFF3C4', 0, .6), ('#FFF3C4', 1, 0))) for x in (-22, 0, 22)) + rect(-w/2, -8, w, 10, '#35124F') + ell(0, -8, 27, 4, '#E9A6FF', o=.55) + at(0, -25, dhol(a, 40), r=-8)
        o += ''.join(line(f'M{x} {y}v-11l8 -2v10', '#FFF3C4', 1.4) + ell(x - 2, y, 2.6, 2, '#FFF3C4') + ell(x + 6, y - 2.6, 2.6, 2, '#FFF3C4') for x, y in ((-22, -50), (13, -56))) + ''.join(circ(x, -h + 11 + abs(x) * .32, 2.2, '#FFF6CE') + circ(x, -h + 11 + abs(x) * .32, 4.8, '#FFE08A', o=.35) for x in range(-24, 25, 8))
    elif k == 'pheras':
        o += rect(-w/2, -8, w, 10, '#6B0F1E') + ''.join(at(x, 0, rect(-2.6, -h, 5.2, h, a.lin('#E8B04A', '#FFF0B0', '#B8791F', a=0)) + ''.join(at(0, -8 - i * 9, mg(4.4, ('#FFF3D8', '#FFD9A0', '#E0A34A') if i % 2 else ('#FFD04A', '#F08A14', '#C9560C'))) for i in range(int(h / 9)))) for x in (-w/2 + 7, w/2 - 7))
        o += ''.join(at(x, -h + 13 - abs(x) * .16, mg(4)) + at(x, -h + 17 - abs(x) * .16, a.sym(leaf(-10, 2.6, '#8FC76A', '#2F7034'))) for x in range(-20, 21, 8)) + at(0, -20, glow(a, 32, '#FFE08A', .9)) + at(-6, -19, flame(22), r=-8) + at(6, -19, flame(24), r=8) + at(0, -18, flame(36))
        o += path('M-17 -20H17L13 -13H-13Z', '#D9803F') + path('M-14 -13H14L11 -7H-11Z', '#B5602A') + rect(-14, -7, 28, 5, '#8A3D16') + line('M-13 -21L9 -16M13 -21L-9 -16', '#5B2508', 2.4)
    else:
        G = '#FFE9B0'; o += rect(-w/2, -7, w, 9, '#0E2449') + line(f'M0 {-h}V{-h+16}', G, 1.4) + at(0, -h + 34, glow(a, 30, '#FFF3C4', .85)) + ''.join(path(f'M{-r} {y}Q0 {y+q} {r} {y}', 'none', stroke=G, sw=1.5) + ''.join(at(-r + 2 * r * i / n, y + q * 2 * (i / n) * (1 - i / n), line('M0 0V-4', '#fff', 1.6) + circ(0, -6, 1.7, '#FFF6CE') + path('M0 1L-1.6 4L0 8L1.6 4Z', '#DDF0FF')) for i in range(n + 1)) for r, y, q, n in ((20, -h + 27, 14, 6), (11, -h + 20, 8, 4))) + path(f'M0 {-h+40}l-2.4 4 2.4 7 2.4 -7Z', '#DDF0FF')
        o += ''.join(at(x, -6, path('M-3 0L-1.6 -13H1.6L3 0Z', G) + ''.join(at(dx, -15 + dy, a.sym(ring(5, 1.6, circ(0, 0, 2.1, '#fff')) + circ(0, 0, 1.2, '#F7C6D4'))) for dx, dy in ((0, -5), (-5, -1), (5, -1), (-3, -8), (4, -7), (0, 1)))) for x in (-18, 18)) + at(0, -6, ell(0, 0, 9, 2.4, '#0A1A38') + rect(-7, -5, 14, 5, '#fff', 1) + rect(-5, -10, 10, 5, '#F3E6EE', 1) + rect(-3, -14, 6, 4, '#fff', 1) + circ(0, -15.4, 1.8, '#F0A9C0'))
    return o
def jharokha(a, k, s=1, tap=0, opened=False, w=58, h=82):   # projecting balcony window; (0,0) is the middle of the sill
    mar = a.lin(M0, M1, M2, a=0); c = KIND[k]; cp = a.clip(path(cusped(w, h, 5), '#000')); tp = -h - 9
    o = path(f'M{-w/2-13} 26L{-w/2-3} 44H{w/2+3}L{w/2+13} 26Z', M2) + ''.join(path(f'M{x-5} 26Q{x} 34 {x-1.5} 46H{x+1.5}Q{x} 34 {x+5} 26Z', M1, stroke=M3, sw=.5) for x in (-26, -9, 9, 26))          # brackets
    o += rect(-w/2 - 13, tp + 2, w + 26, h + 10, a.lin(M2, M1, M0, M1, M2, a=0)) + at(0, 0, g('in', inside(a, k, w, h), cp=cp))
    leafs = ''
    for q in (-1, 1):   # painted shutters, two leaves
        body = rect(-w/2 - 1, -h - 6, w/2 + 1, h + 7, a.lin(c[1], c[2], a=20)) + ''.join(rect(-w/2 + 4, y, w/2 - 8, hh, 'none', 2, stroke='#FFE9B8', sw=1, so=.75) for y, hh in ((-24, 20), (-52, 24), (-76, 20))) + ''.join(at(-w/4, y, ring(4, 0, petal(6, 2.4, '#FFE9B8', o=.85), 45)) for y in (-14, -40, -65)) + line(f'M-.6 {-h}V0', '#2B1230', .9, o=.6) + circ(-4.5, -33, 1.7, '#FFE9B8')
        leafs += at(0, 0, g('sh ' + ('sl' if q < 0 else 'sr'), at(0, 0, body, sx=1 if q < 0 else -1)))
    if not opened: o += g('shc', leafs, cp=cp)
    else: o += g('', *(at(0, 0, rect(-w/2, -h, 5, h, c[2]) + line(f'M{-w/2+5} {-h}V0', '#FFE9B8', .8), sx=q) for q in (1, -1)), cp=cp)
    o += path(cusped(w, h, 5), 'none', stroke='#C99A4A', sw=1.6) + ''.join(at(x, 1, rect(-3.4, -h * .74, 6.8, h * .74, mar) + rect(-5, -h * .77, 10, 4, M0, 1) + rect(-5, -5, 10, 6, M0, 1) + ell(0, -h * .4, 4.4, 2, M0)) for x in (-w/2 - 6, w/2 + 6))
    # curved Bengal eave with finial
    o += path(f'M{-w/2-20} {tp+6}Q0 {tp-24} {w/2+20} {tp+6}L{w/2+15} {tp+12}Q0 {tp-12} {-w/2-15} {tp+12}Z', M3, o=.55, t='translate(0 3)') + path(f'M{-w/2-20} {tp+6}C{-w*.4} {tp-26} {w*.4} {tp-26} {w/2+20} {tp+6}Q0 {tp-14} {-w/2-20} {tp+6}Z', a.lin(M0, M1, M2)) + path(f'M{-w/2-20} {tp+6}Q0 {tp-14} {w/2+20} {tp+6}', 'none', stroke='#C99A4A', sw=1.4) + at(0, tp - 17, line('M0 0V-9', '#C99A4A', 1.4) + circ(0, -3, 2.4, '#E8B94F'))
    # carved balustrade
    o += rect(-w/2 - 15, 0, w + 30, 4.5, M0, 1.5) + rect(-w/2 - 13, 4, w + 26, 19, a.lin(M1, M2)) + rect(-w/2 - 10, 6, w + 20, 14.5, a.tile(9, 9, path('M4.5 .5L8.5 4.5L4.5 8.5L.5 4.5Z', M3, o=.75) + circ(4.5, 4.5, 1.2, M0))) + rect(-w/2 - 15, 22, w + 30, 5, M0, 1.5) + path(f'M{-w/2-13} 5Q0 13 {w/2+13} 5', 'none', stroke=c[1], sw=2.6, dash='.1 4.4', cap='round')
    o = at(0, 0, o, s=s); return o if opened else g(f'win w{tap}', o, circ(0, -36, 34, '#fff', fo=0), tap=True)
def chhatri(a, w, lit=True):   # domed kiosk standing on (0,0)
    m = a.lin(M0, M1, M2, a=0); h = w * .62; o = rect(-w * .56, -w * .07, w * 1.12, w * .08, M1) + rect(-w * .44, -h, w * .88, h * .94, a.lin('#8C6A9A', '#C78FA0')) + (g('cl', rect(-w * .44, -h, w * .88, h * .94, a.rad(('#FFF1B8', 0), ('#FFC15C', 1)))) if lit else '')
    o += ''.join(rect(x * w - w * .035, -h, w * .07, h * .95, m) for x in (-.42, -.15, .15, .42)) + ''.join(path(f'M{x*w-w*.135} {-h*.7}Q{x*w} {-h*1.12} {x*w+w*.135} {-h*.7}V{-h}H{x*w-w*.135}Z', M1) for x in (-.285, 0, .285))
    o += path(f'M{-w*.66} {-h*.96}L{-w*.5} {-h*1.16}H{w*.5}L{w*.66} {-h*.96}Z', m) + line(f'M{-w*.66} {-h*.95}H{w*.66}', M3, 1, o=.6) + path(f'M{-w*.47} {-h*1.15}C{-w*.56} {-h*1.7} {-w*.2} {-h*1.95} 0 {-h*2.2}C{w*.2} {-h*1.95} {w*.56} {-h*1.7} {w*.47} {-h*1.15}Z', a.rad((M0, 0), (M1, .5), (M2, 1), cx=.32, cy=.35, r=.8))
    o += ''.join(path(f'M{x*w*.4} {-h*1.16}Q{x*w*.5} {-h*1.7} 0 {-h*2.18}', 'none', stroke=M3, sw=.7, so=.45) for x in (-.8, -.3, .3, .8)) + rect(-w * .5, -h * 1.19, w, h * .07, '#E8C98A') + line(f'M0 {-h*2.18}V{-h*2.5}', '#C99A4A', 1.6) + circ(0, -h * 2.27, w * .035, '#E8B94F') + circ(0, -h * 2.4, w * .022, '#E8B94F')
    return o
def kangura(x0, x1, y, n): w = (x1 - x0) / n; return ''.join(path(f'M{x0+i*w:.1f} {y}V{y-5}Q{x0+(i+.12)*w:.1f} {y-9} {x0+(i+.5)*w:.1f} {y-13}Q{x0+(i+.88)*w:.1f} {y-9} {x0+(i+1)*w:.1f} {y-5}V{y}Z', M0, stroke=M2, sw=.7) for i in range(n))
def smallarch(a, w, h): return path(cusped(w + 5, h + 3, 5), M0, stroke=M2, sw=.7) + path(cusped(w, h, 5), a.lin('#7B5C8E', '#A87594')) + g('cl', path(cusped(w, h, 5), a.lin('#FFD27A', '#FFF1B8')))
def palace(a, base, opened=False):
    body = a.lin(M2, (M1, .14), (M0, .4), (M1, .72), (M2, 1), a=0); o = ''; t1, t2 = base - 156, base - 312
    # rear wings and roof kiosks
    o += rect(2, t1 - 40, 396, 200, a.lin(M2, M3)) + kangura(2, 398, t1 - 40, 26) + ''.join(at(x, t1 - 53, chhatri(a, 34)) for x in (24, 376)) + ''.join(at(x, t1 + 4, smallarch(a, 15, 32)) for x in (15, 385))
    o += at(200, t2 - 4, rect(-46, -24, 92, 26, body) + kangura(-46, 46, -24, 8) + at(0, -34, chhatri(a, 62))) + ''.join(at(x, t2 - 12, chhatri(a, 44)) for x in (84, 316))
    # upper storey
    o += rect(46, t2, 308, 160, body) + kangura(44, 356, t2, 24) + rect(42, t2 - 1, 316, 6, M0, 2) + rect(46, t2 + 5, 308, 5, a.lin((M3, 0, .5), (M3, 1, 0)))
    o += path(f'M46 {t2+16}H354', 'none', stroke='#C99A4A', sw=1.2, dash='2 4') + ''.join(rect(x - 3, t2 + 10, 6, 146, a.lin(M0, M2, a=0)) for x in (56, 154, 246, 344))
    # lower storey
    o += rect(18, t1, 364, 160, body) + rect(12, t1 - 4, 376, 7, M0, 2) + rect(18, t1 + 3, 364, 7, a.lin((M3, 0, .6), (M3, 1, 0))) + ''.join(rect(x - 4, t1 + 6, 8, 150, a.lin(M0, M2, a=0)) for x in (27, 157, 243, 373)) + path(f'M18 {t1+14}H382', 'none', stroke='#C99A4A', sw=1.2, dash='2 4')
    # water gate with toran
    o += at(200, base - 2, path(cusped(68, 124, 7), M0, stroke=M2, sw=1) + path(cusped(56, 114, 7), a.lin('#4A2F63', '#8A5A86')) + g('cl', path(cusped(56, 114, 7), a.lin('#FFB84A', '#FFF0B8'))) + at(0, 0, path('M-26 0V-70Q-22 -40 -8 0ZM26 0V-70Q22 -40 8 0Z', '#C4243A')) + ''.join(at(x, -90 + abs(x) * -.0 + (26 - abs(x)) * .28, marigold(a, 4.6)) + at(x, -82 + (26 - abs(x)) * .28, marigold(a, 3.4)) for x in range(-26, 27, 7)))
    J = lambda k, x, y, s, n: at(x, y, jharokha(a, k, s, n, opened))
    o += J('haldi', 105, t1 - 38, .92, 1) + J('mehendi', 200, t1 - 38, .92, 2) + J('sangeet', 295, t1 - 38, .92, 3) + J('pheras', 92, base - 34, 1.1, 4) + J('reception', 308, base - 34, 1.1, 5)
    return o + ''.join(rect(8 - i * 5, base + i * 5 - 1, 384 + i * 10, 6, (M0, M1, M2)[i]) for i in range(3)) + ''.join(at(x, base + 1, diya(a, 11, cls='dl')) for x in (28, 52, 150, 172, 226, 248, 346, 370))
def sky(a, H, hz): return rect(0, 0, 400, H, a.lin(('#2F2F66', 0), ('#5A4A8A', .3 * hz / 640), ('#A86A9A', .62 * hz / 640), ('#F2A28A', .86 * hz / 640), ('#FFD9A8', hz / 820 if H > 600 else .95)))
def hillsv(y): return path(f'M-10 {y}L30 {y-52}L74 {y-34}L128 {y-86}L176 {y-46}L236 {y-98}L292 {y-50}L338 {y-80}L410 {y-36}V{y+200}H-10Z', '#8A6AA0', o=.75) + path(f'M-10 {y}L52 {y-26}L110 {y-8}L190 {y-40}L262 {y-12}L330 {y-36}L410 {y-6}V{y+200}H-10Z', '#6E5590', o=.8)
def water(a, y, H, dark=False):
    r = a.rng; o = rect(0, y, 400, H - y, a.lin(('#C98AA0', 0), ('#6A5A9C', .3), ('#2F3268', 1))) + ''.join(path(f'M{x} {y}Q{x+8} {y+50} {x-2} {y+92}H{x+w}Q{x+w-6} {y+44} {x+w} {y}Z', M0, o=.14) for x, w in ((46, 308), (18, 364)))
    for i, (x, k, w) in enumerate(((105, 'haldi', 44), (200, 'mehendi', 40), (295, 'sangeet', 44), (92, 'pheras', 62), (308, 'reception', 62))): o += g(f'rl l{i+1}', at(x + (-14 if i == 0 else 14 if i == 2 else 0), y + 2, path(f'M{-w/2} 0Q{-w*.36} 60 {-w*.6} 126H{w*.6}Q{w*.36} 60 {w/2} 0Z', a.lin((KIND[k][0], 0, .85), (KIND[k][1], .5, .45), (KIND[k][1], 1, 0)))))
    d = ''.join(f'M{r.uniform(-10, 390):.0f} {y + 6 + (H-y-10) * r.random() ** 1.2:.1f}q{r.uniform(5, 16):.0f} -2 {r.uniform(14, 40):.0f} 0' for _ in range(90)); return o + g('rip', path(d, 'none', stroke='#FFE3D0', sw=1, so=.42, cap='round'))
def lampf(a, s=1): return at(0, 0, ell(0, 3, 15, 3, '#1A1840', o=.4) + ring(8, 0, a.sym(path('M0 0C-4 -4 -3.4 -11 0 -14C3.4 -11 4 -4 0 0Z', a.lin('#FFC9DA', '#E8638F')))) .replace('<g transform="rotate', '<g transform="scale(1 .42) rotate') + at(0, -1, glow(a, 24, '#FFD27A', .8) + flame(13)), s=s)
def boat(a):   # a decorated wooden boat with a canopy and marigold strings; its waterline is y=0
    wd = a.lin('#A8582A', '#5E2A14'); o = ell(0, 3, 74, 5, '#1A1840', o=.45) + path('M-78 -20C-62 -14 -50 2 -34 4H38C54 2 66 -12 82 -26C60 -20 -50 -16 -78 -20Z', wd) + path('M-76 -19C-50 -13 56 -16 80 -25', 'none', stroke='#F2B632', sw=2.2) + path('M-60 -10C-40 -5 44 -7 62 -14', 'none', stroke='#FFE9B8', sw=1.4, dash='.1 5', cap='round')
    o += ''.join(rect(x - 1.4, -54, 2.8, 40, '#E8B94F') for x in (-34, -12, 12, 34)) + path('M-46 -52Q0 -86 46 -52L42 -46Q0 -56 -42 -46Z', a.lin('#E23A55', '#8E1230')) + path(''.join(f'M{-44+i*11} {-47-(3.6-abs(i-3.5))*1.6:.1f}q5.5 7 11 0' for i in range(8)), '#F2B632') + line('M0 -69V-82', '#E8B94F', 1.6) + path('M0 -82L14 -78L0 -73Z', '#F2B632')
    return o + ''.join(at(x, -44 + i * 6, marigold(a, 3.4)) for x in (-34, 34) for i in range(5)) + path('M-30 -16H30V-26Q0 -32 -30 -26Z', '#C4243A') + rect(-30, -28, 60, 4, '#F2B632', 2) + at(-62, -24, diya(a, 14)) + at(62, -26, diya(a, 14))
def scene():
    a = Art(400, 820); hz = 648
    a.add(sky(a, 820, hz), stars(a, 46, h=230, c='#FFF3E6'), at(306, 420, sun(a, 24, ('#FFF3D0', '#FFC98A'))), at(70, 268, cloud(110, '#F7B7A8', .2)), at(340, 236, cloud(120, '#E9A6B4', .18)), hillsv(600), rect(0, 560, 400, 90, a.lin(('#FFD9B8', 0, 0), ('#FFD9B8', 1, .45))))
    a.add(water(a, hz, 820), g('gl', at(200, 480, glow(a, 270, '#FFD98A', .55))), palace(a, 640))
    a.add(g('boat', at(300, 742, boat(a))), *(g(f'fl n{i}', at(x, y, lampf(a, s))) for i, (x, y, s) in enumerate(((40, 700, .8), (118, 722, .95), (188, 696, .7), (70, 772, 1.25), (166, 790, 1.3), (356, 704, .7), (372, 792, 1.2), (262, 800, 1.1))))); a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 540, 4); b = 474; hz = 482
    a.add(rect(0, 0, 400, 540, a.lin(('#3A3672', 0), ('#7E5A96', .3), ('#E8937F', .72), ('#FFD9A8', .88))), stars(a, 30, h=110, c='#FFF3E6'), hillsv(440)); a.add(at(200, 320, glow(a, 270, '#FFD98A', .5)))
    w = water(a, hz, 620).replace('class="rl ', 'opacity=".9" class="'); a.add(w, palace(a, b, True)); a.add(at(302, 527, boat(a), s=.72), *(at(x, y, lampf(a, s)) for x, y, s in ((52, 511, .7), (118, 526, .85), (188, 508, .6), (372, 504, .5)))); a.save(OUT + 'cover.svg')
def divider():
    a = Art(220, 44); a.add(line('M6 38H78M142 38H214', '#B08A4A', 1.2), *(at(x, 38, chhatri(a, w, False)) for x, w in ((80, 12), (110, 23), (140, 12)))); t = a.svg().replace(M0, '#E9DDF0').replace(M1, '#CDBBDD').replace(M2, '#9F8AB8'); open(OUT + 'divider.svg', 'w').write(t)
scene(); cover(); divider()
