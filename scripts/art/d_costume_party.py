"""Costume party · "Moonlit Masks": a harlequin in a plumed hat hides behind a mask on a stick, in a Goan garden with paper star lanterns."""
import os
from kit import *
D = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/costume-party-001/assets/')
N, PL, MG, OR, AP, IV, GO = '#23082F', '#5C1A63', '#B52C6E', '#FF8A3A', '#FFC98A', '#FFF0DC', '#F5B94A'
B = 'M0-30C-28-54-84-66-118-40C-130-8-108 36-66 42C-34 46-18 22 0 16C18 22 34 46 66 42C108 36 130-8 118-40C84-66 28-54 0-30Z'
E1, E2 = 'M-84-4C-72-26-36-26-22-2C-36 18-70 18-84-4Z', 'M84-4C72-26 36-26 22-2C36 18 70 18 84-4Z'
def plume(a, l, w, c, c2):   # an ostrich plume from (0,0) up, tip curled
    o = path(f'M0 0C{-w*.9} {-l*.3} {-w} {-l*.75} {-w*.2} {-l}C{w*.5} {-l*1.04} {w*1.2} {-l*.9} {w} {-l*.74}C{w*.9} {-l*.4} {w*.5} {-l*.2} 0 0Z', a.lin(c, c2, a=270))
    o += ''.join(line(f'M{w*.06*i*.2:.1f} {-l*(.16+i*.1):.1f}Q{s*w*.4:.1f} {-l*(.24+i*.1):.1f} {s*w*(.72 if i<6 else .5):.1f} {-l*(.25+i*.1):.1f}', c, 1.1, o=.55) for i in range(7) for s in (-1, 1))
    return a.sym(o + line(f'M0 0Q{w*.1} {-l*.5} {w*.2} {-l*.9}', IV, 1.4, o=.8))
def lines(): return ''.join(line(f'M{s*96}-34C{s*120}-14 {s*104} 22 {s*78} 30', IV, 1.6, o=.7) + line(f'M{s*12}-22C{s*30}-40 {s*56}-44 {s*74}-40M{s*20} 16C{s*36} 28 {s*56} 32 {s*66} 28', IV, 1.6, o=.7) + circ(s * 98, 4, 3.4, IV) + circ(s * 80, -40, 2.6, IV) for s in (-1, 1))
def trim(c=GO, w=4): return path(B, stroke=c, sw=w, join='round') + path(E1 + E2, stroke=c, sw=w * .8)
def mask(a, kind):   # half mask, 236 wide, with real eye holes
    h = lambda f, **k: path(B + E1 + E2, f, rule='evenodd', **k); f = lambda *c: a.lin(*c, a=25)
    if kind == 'harlequin':
        cs = (MG, OR, IV, '#8E2AA0', OR, IV, MG); o = ''.join(at(i * 5, -32, plume(a, 124 - abs(i) * 11, 22, cs[i + 3], (AP, '#FFB46B', '#fff', '#D05AC0', '#FFB46B', '#fff', AP)[i + 3]), r=i * 21) for i in (-3, 3, -2, 2, -1, 1, 0))
        o += h(f('#FF9C4A', '#F0641E')) + f'<g clip-path="{a.clip(rect(-140, -80, 140, 140, "#000"))}">' + h(f('#D43D86', '#7E1C63')) + '</g>' + lines() + trim() + at(0, -34, circ(0, 0, 15, GO) + path('M0-11L9 0 0 13-9 0Z', a.lin('#FFF', '#FF6B6B')) + ring(8, 15, circ(0, 0, 2.6, IV)))
        return o + path('M-60 40C-58 50-52 50-50 41M50 41C52 50 58 50 60 40', stroke=GO, sw=2) + ''.join(at(x, 52, path('M0-8Q7 2 0 9Q-7 2 0-8Z', IV)) for x in (-55, 55))
    if kind == 'fox': return ''.join(f'<g transform="scale({s} 1)">' + path('M36-46L104-112L116-34Z', a.lin('#FF9C4A', '#D9481E')) + path('M62-54L98-94L104-46Z', '#5A1436') + '</g>' for s in (-1, 1)) + h(f('#FF9C4A', '#E2541E')) + ''.join(f'<g transform="scale({s} 1)">' + path('M118-20C112 24 90 40 66 42C40 45 24 28 10 18C40 24 88 20 118-20Z', IV) + '</g>' for s in (-1, 1)) + trim('#7A1F2E', 3) + path('M-12 12Q0 2 12 12Q8 28 0 30Q-8 28-12 12Z', N)
    if kind == 'sun': return at(0, -10, ''.join(at(*pt(66 if i % 2 else 72, -180 + i * 180 / 12), path('M-13 0Q0-28 0-66 0-28 13 0Z' if i % 2 == 0 else 'M-10 0Q4-20-6-48 14-24 10 0Z', (GO, OR)[i % 2]), r=-90 + i * 15) for i in range(13)), s=1) + h(f('#FFE08A', '#F2A52E')) + lines() + trim('#C9661A', 3.4) + at(0, -30, circ(0, 0, 10, OR))
    if kind == 'bird': return ''.join(at(i * 9, -34, path('M0 0C-9-40-14-70 0-104C14-70 9-40 0 0Z', '#0F7F86') + circ(0, -82, 13, '#17A7A0') + circ(0, -80, 8.500, GO) + circ(0, -78, 5, '#3B1D78'), s=1 - abs(i) * .05, r=i * 19) for i in (-3, 3, -2, 2, -1, 1, 0)) + h(f('#1FB5A8', '#0B5C78')) + lines() + trim() + path('M-9 8L0 46L9 8Q0 0-9 8Z', GO)
    return ''.join(f'<g transform="scale({s} 1)">' + path('M60-40C90-120 170-130 160-70C156-30 120-10 108 0Z', a.lin('#FF8FB4', '#B52C6E')) + path('M80-44C100-92 146-100 140-68C136-46 116-30 106-22Z', AP) + circ(124, -66, 8, MG) + path('M70 36C90 80 140 70 128 34C122 16 112 10 104 8Z', '#D9477F') + '</g>' for s in (-1, 1)) + line('M-6-32C-14-60-30-72-40-74M6-32C14-60 30-72 40-74', GO, 3) + h(f('#FFB9CE', '#D9477F')) + lines() + trim('#7E1C63', 3)
def star_lamp(a, r=30, c=('#FF9C4A', '#D9481E'), lit=False):   # Goan paper star lantern, hung from (0,-r*2)
    sd = '#4A1650'; o = line(f'M0 {-r*3}V{-r}', '#15041D', 1.4)
    pt5 = lambda R1, i: pt(R1, -90 + i * 36); facet = lambda c1, c2: ''.join(path('M0 0L%.1f %.1fL%.1f %.1fZ' % (*pt5(r if i % 2 == 0 else r * .46, i), *pt5(r if (i + 1) % 2 == 0 else r * .46, i + 1)), c1 if i % 2 else c2) for i in range(10))
    tas = line(f'M0 {r*.5}V{r*1.5}M{-r*.62} {r*.84}V{r*1.4}M{r*.62} {r*.84}V{r*1.4}', c[0], 2.2, o=.8)
    on = facet(c[0], a.rad('#FFF3C4', c[0], c[1], r=.9)) + ''.join(circ(*pt(r * .3, i * 72 - 90), r * .07, IV) for i in range(5)); return o + tas + (glow(a, r * 2.2, c[0], .7) + on if lit else facet(sd, '#6B2468') + g('cpLit', glow(a, r * 2.2, c[0], .7), on))
def moon(a, r): return glow(a, r * 1.9, AP, .5) + circ(0, 0, r, a.rad('#FFF6E4', '#FFDFAE', '#FFBE78', cx=.4, cy=.35, r=.75)) + ''.join(circ(x * r, y * r, q * r, '#F2A45E', o=.28) for x, y, q in ((-.5, -.3, .16), (.45, -.5, .1), (.6, .2, .19), (-.3, .55, .13), (-.7, .15, .07), (.15, -.72, .07)))
def hedge(x, y, w, h, c, n=9, seed=2): r = random.Random(seed); return path(f'M{x} {y+h}V{y}' + ''.join(f'q{w/n/2} {-r.uniform(12,26):.0f} {w/n} {0}' for i in range(n)) + f'V{y+h}Z', c)
def branch(a, m=1):   # overhanging leafy branch from a top corner
    r = random.Random(5); o = line('M-10 60C40 70 90 96 128 150', '#15041D', 5) + line('M50 78C70 120 72 150 60 190', '#15041D', 3)
    for i in range(30): t = r.random(); x, y = (-10 + 140 * t, 60 + 90 * t * t) if i % 3 else (50 + 14 * t, 80 + 110 * t); o += at(x + r.uniform(-8, 8), y + r.uniform(-8, 8), path('M0 0C10-14 30-12 38 0C28 10 10 10 0 0Z', ('#1B0626', '#2E0E3B', '#43154B')[i % 3]), r=r.uniform(10, 150))
    return at(0, 0, o, sx=m)
HARL = lambda a, s=34, c1='#8E2470', c2=OR: a.tile(s, s * 1.7, rect(0, 0, s, s * 1.7, c1) + path(f'M{s/2} 0L{s} {s*.85}L{s/2} {s*1.7}L0 {s*.85}Z', c2) + circ(0, 0, 2.6, IV) + circ(s, 0, 2.6, IV) + circ(0, s * 1.7, 2.6, IV) + circ(s, s * 1.7, 2.6, IV))
def ruff(a, n, r1, r2, k=.42): return ''.join(path('M0 0L%.1f %.1fQ%.1f %.1f %.1f %.1fZ' % (*[v * (k if j else 1) for j, v in enumerate(pt(r1, i * 360 / n))], *[v * (k if j else 1) for j, v in enumerate(pt(r2, (i + .5) * 360 / n))], *[v * (k if j else 1) for j, v in enumerate(pt(r1, (i + 1) * 360 / n))]), a.lin(IV, AP) if i % 2 else '#F0BE92') for i in range(n))
def figure(a, eyes):   # the guest behind the mask: shadow face, moonlit edge
    fc = a.lin('#D98F62', '#B5664E', '#7E3A4E', a=15)
    o = path('M-20 830C-10 640 70 566 150 548H250C330 566 410 640 420 830Z', HARL(a)) + path('M-20 830C-10 640 70 566 150 548L170 560C130 610 110 700 112 830Z', a.lin((N, 0, .8), (N, 1, .15), a=0)) + path('M420 830C410 640 330 566 250 548L236 560C280 620 296 700 292 830Z', a.lin((N, 0, 0), (N, 1, .6), a=0))
    o += ''.join(at(200, y, circ(0, 0, 13, IV) + ring(12, 13, circ(0, 0, 4, IV)) + circ(0, 0, 8, OR) + circ(-2.5, -2.5, 2.5, IV, o=.8)) for y in (640, 700, 760))
    o += path('M136 356C104 400 116 470 138 500C132 460 140 410 152 372ZM264 356C296 400 284 470 262 500C268 460 260 410 248 372Z', '#2A0B38') + rect(174, 470, 52, 70, '#7E3A4E') + at(200, 548, ruff(a, 26, 104, 118)) + at(200, 532, ruff(a, 20, 74, 86) + ell(0, -4, 34, 11, '#7A2B4A', o=.55))
    o += path('M134 372C128 450 150 506 200 520C250 506 272 450 266 372C250 340 150 340 134 372Z', fc) + path('M134 372C128 450 150 506 200 520C166 496 148 440 148 366Z', '#FFD2A0', o=.55) + path('M202 422Q190 450 204 455', stroke='#7E3A4E', sw=2.6, so=.8, cap='round') + ell(158, 458, 13, 9, '#FF7A6B', o=.4) + ell(242, 458, 13, 9, '#FF7A6B', o=.35) + at(244, 444, star5(7, GO)) + circ(256, 452, 1.8, GO) + circ(236, 456, 1.8, GO)
    o += g('cpSmile', path('M172 474Q201 482 230 472Q204 508 172 474Z', '#8E1F3F') + path('M178 476.5Q202 483 224 475Q204 492 178 476.5Z', '#fff')) if eyes == 'g' else ''
    for m in (-1, 1): o += at(200 + m * 33, 410, g('cpGlow', glow(a, 36, '#FFD27A', .7)) + g('cpEye' + (' e2' if m > 0 else ''), path('M-24 5C-14-15 12-17 25-6C14 11-10 15-24 5Z', '#FFF8E2') + circ(1, -3, 10, a.rad('#FFF3B0', '#FFC24A', '#E8801E', r=.55)) + circ(1, -3, 4.4, N) + circ(4, -7, 2.4, '#fff')) + path('M-26 1C-14-19 12-21 27-9', stroke=N, sw=4, cap='round') + path('M-22-27Q2-42 28-25', stroke=N, sw=5, cap='round'), sx=m)
    o += at(262, 330, plume(a, 128, 30, '#D05A2A', AP), r=-84) + at(256, 336, plume(a, 112, 26, MG, '#FF9CC0'), r=-68) + at(262, 336, plume(a, 86, 22, OR, '#FFE0A8'), r=-44)
    return o + path('M96 366C84 338 120 322 150 330C170 284 236 282 256 330C284 320 318 340 304 368C268 346 134 346 96 366Z', a.lin('#5C1A63', '#23082F')) + path('M96 366C134 346 268 346 304 368C268 354 134 354 96 366Z', GO) + path('M152 330C190 320 220 320 254 330L256 340C220 331 184 331 150 340Z', OR) + at(262, 334, circ(0, 0, 12, GO) + path('M0-9L7 0 0 10-7 0Z', '#FF6B6B'))
def night(a, w=400, h=820): return rect(0, 0, w, h, a.lin((N, 0), ('#3A0F4A', .3), ('#7A2360', .6), ('#C9503E', .85)))
if __name__ == '__main__':
    # ── scene
    a = Art(); a.add(night(a), stars(a, 60, 400, 380, IV, 'x'), at(200, 408, moon(a, 168)), hedge(-10, 566, 420, 270, '#4A1650', 12, 3), hedge(-20, 604, 440, 230, '#2E0E3B', 9, 8), at(0, 130, branch(a)), at(400, 118, branch(a, -1)))
    for i, (x, y, r, c) in enumerate(((48, 350, 27, 0), (352, 330, 30, 1), (24, 500, 20, 1), (380, 490, 21, 0))): a.add(g(f'cpStar l{i}', at(x, y, star_lamp(a, r, (('#FF9C4A', '#D9481E'), ('#FF8FB4', '#B52C6E'))[c]))))
    a.add(figure(a, 'g'), g('cpMask', at(200, 404, line('M106 10L122 460', '#6E2A12', 13) + line('M104 10L120 460', GO, 8) + line('M103 10L119 460', IV, 2, o=.7) + path('M110 70C140 90 150 130 138 176C160 150 176 160 180 190M110 70C84 96 90 140 72 170', stroke=MG, sw=8, cap='round') + path('M110 70C140 90 150 130 138 176', stroke='#FF9CC0', sw=2, cap='round') + circ(110, 70, 9, OR) + mask(a, 'harlequin'), s=1.14), svg_origin=True)); a.save(D + 'scene.svg')
    # ── cover: a frame of masks
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, N), rect(0, 0, 400, 200, a.lin(('#5C1A63', 0, .9), (N, 1, 0))), rect(0, 560, 400, 260, a.lin((N, 0, 0), ('#5C1A63', .5, .7), ('#B8463E', 1))), stars(a, 60, 400, 640, IV, 'x'), at(200, -10, moon(a, 76)), at(0, -40, branch(a), s=.8), at(400, -46, branch(a, -1), s=.8))
    a.add(at(22, 150, star_lamp(a, 19, lit=True)), at(380, 140, star_lamp(a, 21, ('#FF8FB4', '#B52C6E'), True)), at(14, 440, star_lamp(a, 16, ('#FF8FB4', '#B52C6E'), True)), at(388, 460, star_lamp(a, 15, lit=True)))
    M = ((70, 700, .44, -16, 'butterfly'), (330, 696, .44, 14, 'bird'), (206, 716, .42, 3, 'fox'), (110, 784, .52, 10, 'sun'), (292, 784, .55, -8, 'harlequin'))
    a.add(*(at(x, y, line('M100 10L128 330', GO, 9) + mask(a, k), s=s, r=r) for x, y, s, r, k in M)); a.save(D + 'cover.svg'); t = open(D + 'cover.svg').read(); open(D + 'cover.svg', 'w').write(t.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
    a = Art(1440, 900); a.add(rect(0, 0, 1440, 900, N), rect(0, 0, 1440, 320, a.lin(('#5C1A63', 0, .9), (N, 1, 0))), rect(0, 560, 1440, 340, a.lin((N, 0, 0), ('#5C1A63', .5, .7), ('#B8463E', 1))), stars(a, 130, 1440, 700, IV, 'x'), at(720, -36, moon(a, 120)), at(0, -20, branch(a), s=1.9), at(1440, -30, branch(a, -1), s=1.9))
    a.add(*(at(x, y, star_lamp(a, r, (('#FF9C4A', '#D9481E'), ('#FF8FB4', '#B52C6E'))[c], True)) for x, y, r, c in ((120, 330, 46, 0), (300, 240, 32, 1), (1310, 300, 50, 1), (1120, 220, 32, 0), (1010, 150, 18, 1), (420, 160, 18, 0))))
    a.add(*(at(x, y, line('M100 10L128 330', GO, 9) + mask(a, k), s=s, r=r) for x, y, s, r, k in ((110, 620, .9, -14, 'butterfly'), (330, 720, .85, 8, 'bird'), (130, 820, 1, 6, 'sun'), (1330, 610, .9, 12, 'fox'), (1100, 730, .85, -8, 'sun'), (1310, 810, 1, -5, 'harlequin'), (470, 850, .7, -6, 'fox'), (960, 860, .7, 6, 'butterfly')))); a.save(D + 'wide.svg')
    a = Art(240, 44); a.add(path('M4 22C40 2 60 40 92 22M236 22C200 2 180 40 148 22', stroke=OR, sw=3, cap='round'), circ(4, 22, 4, GO), circ(236, 22, 4, GO), at(120, 24, mask(a, 'butterfly'), s=.25)); a.save(D + 'divider.svg')
