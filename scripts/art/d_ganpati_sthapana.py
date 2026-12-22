"""Ganpati Sthapana (ganpati-sthapana-001): Bappa arrives in a palkhi at a wada doorway, covered; the guest lifts the cloth."""
import os, re, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/ganpati-sthapana-001/assets/')
def murti(a, h):   # the kit's Ganpati turned for worship at home: trunk to his own left (vamamukhi), modak in the left hand, abhaya with the right,
    # sacred thread still over the left shoulder, ankush right and pasha left, now held in two visible rear hands, and his feet on the seat
    ink = '#7A2E12'; f = a.lin('#F6D36B', '#B8791F'); s = ganesh(a, h); k = f'stroke="{ink}" stroke-width="1" stroke-linejoin="round"'
    old = [re.search(p, s).group(0) for p in (r'<path d="M-34-70V-88M[^>]*/><ellipse cx="35"[^>]*/>', r'M12-46Q6-26-16-24', r'<path d="M-20-22Q0-14 20-22"')]
    arm = ''.join(f'<path d="M{x*29} -66Q{x*39} -72 {x*37} -81L{x*31} -81Q{x*31} -74 {x*24} -68Z" fill="{f}" {k}/>' for x in (-1, 1))
    fist = ''.join(f'<path d="M{x*30} -80Q{x*29} -86.5 {x*34} -86.5Q{x*39.5} -86.5 {x*38.5} -80Q{x*34} -77.5 {x*30} -80Z" fill="{f}" {k}/><path d="M{x*31.5} -83.6H{x*37.5}M{x*31.5} -81.4H{x*37.5}" stroke="{ink}" stroke-width=".6"/>' for x in (-1, 1))
    held = line('M34-74V-98M34-98q7 0 7 6', ink, 1.8) + ell(-34, -92, 4.5, 6.5, 'none', stroke=ink, sw=1.8)
    feet = ''.join(f'<path d="M{x*3} -4.5Q{x*4} -9 {x*11} -9.5Q{x*20} -9.5 {x*22} -6Q{x*18} -2.5 {x*10} -2.5Q{x*4} -2 {x*3} -4.5Z" fill="{f}" {k}/><path d="M{x*5} -7.2l{x*1.6} 1.8M{x*7.4} -8.4l{x*1.4} 1.8" stroke="{ink}" stroke-width=".6"/>' for x in (-1, 1))
    s = s.replace(old[0], arm + held + fist, 1).replace(old[1], 'M-12-46Q-6-26 16-24', 1).replace(old[2], feet + old[2], 1)
    return f'<g transform="scale(-1 1)">{s}</g>'
BR = ('#8A5A12', '#FBE08A', '#C98B22', '#7A4C0E')
def scallop(x1, x2, y, n, d, f, **k): w = (x2 - x1) / n; return path(f'M{x1} {y}' + ''.join(f'q{w/2:.1f} {d*2} {w:.1f} 0' for _ in range(n)) + 'Z', f, **k)
def door(a, top, foot, x1=56, x2=344):      # a wada doorway: carved vermilion frame, two open leaves with brass bosses, lamplit chowk inside
    fr = a.lin('#A92410', '#E8492B', '#B92C14', a=0); o = rect(x1 + 22, top + 34, x2 - x1 - 44, foot - top - 34, a.rad(('#FFF3C2', 0), ('#FFC95C', .5), ('#C8661C', 1), cy=.45, r=.75))
    cx = (x1 + x2) / 2
    for s in (-1, 1):                        # inner pillars with brackets, seen through the door
        o += at(cx + s * 58, foot, rect(-6, -(foot - top - 60), 12, foot - top - 60, '#8E4A18', o=.55) + path(f'M-6 {-(foot-top-84)}q-22 -4 -26 -26H32q-4 22 -26 26Z', '#8E4A18', o=.55))
    o += rect(x1 + 22, top + 50, x2 - x1 - 44, 9, '#8E4A18', o=.55)
    for s, x in ((1, x1 + 22), (-1, x2 - 22)):   # leaves, opened inwards
        w = 40 * s; o += path(f'M{x} {top+34}L{x+w} {top+52}V{foot-10}L{x} {foot}Z', a.lin('#6B2A10', '#9A4519', a=0 if s > 0 else 180)) + line(f'M{x+w} {top+52}V{foot-10}', '#4A1A08', 2)
        for i in range(8):
            for j in (.28, .7): o += circ(x + w * j, top + 74 + i * (foot - top - 100) / 7, 3.6, a.rad('#FFE9A0', '#A8701A', cx=.35, cy=.3))
    o += path(f'M{x1} {top}H{x2}V{foot}H{x2-22}V{top+34}H{x1+22}V{foot}H{x1}Z', fr) + line(f'M{x1+5} {foot}V{top+5}H{x2-5}V{foot}', '#FFC83A', 2) + line(f'M{x1+17} {foot}V{top+29}H{x2-17}V{foot}', '#7A1608', 1.6)
    for y in range(int(top + 48), int(foot - 14), 24):
        for x in (x1 + 11, x2 - 11): o += at(x, y, a.sym(ring(4, 0, petal(7, 3, '#FFD35A')) + circ(0, 0, 1.6, '#7A1608')))
    for i in range(-5, 6):
        if abs(i) > 0: o += at(cx + i * 22, top + 17, a.sym(ring(8, 0, petal(8, 2.8, '#FFD35A')) + circ(0, 0, 2, '#7A1608')))
    for s in (-1, 1): o += at(cx + s * (cx - x1 + 2), top + 34, path('M0 0h20q0 -10 -6 -16q8 -2 8 -12v-10h-22z', fr, stroke='#7A1608', sw=1), sx=s)
    return o + at(cx, top + 17, circ(0, 0, 15, a.rad('#FFE9A0', '#C98B22')) + at(0, 0, swastik(6.5)))
def tassel(a, l=26, c='#F2A71B'): return a.sym(line(f'M0 0V{l*.35}', '#A8701A', 1.4) + circ(0, l * .38, 3.4, '#C3142E') + path(f'M-3 {l*.45}L-5 {l}H5L3 {l*.45}Z', c) + line(f'M-2 {l*.55}V{l}M2 {l*.55}V{l}', '#C9560C', .8))
def palkhi(a, bappa, cloth=''):               # open palanquin standing on (0,0); the bowed carrying pole runs over the top
    m = a.lin(*BR); mh = a.lin(*BR, a=0); o = shadow(150, 12, .4)
    o += path('M-112 -66V-226Q-60 -262 0 -266Q60 -262 112 -226V-66Z', a.rad(('#FFF6D2', 0), ('#FFD770', .6), ('#EFA02E', 1), cy=.5, r=.75)) + rect(-112, -226, 224, 160, a.tile(22, 22, at(11, 11, ring(4, 1, petal(5, 2, '#D9771E', o=.3)))))
    o += path('M-112 -96Q0 -120 112 -96V-60H-112Z', a.lin('#D8436E', '#8E1B3E')) + scallop(-112, 112, -98, 14, 3, '#FFD35A')     # bolster
    o += g('bappa', at(0, -60, murti(a, 164))) + cloth
    for s in (-1, 1): o += rect(s * 112 - 5, -232, 10, 178, mh, 3) + ''.join(ell(s * 112, y, 9, 4.5, mh) for y in (-226, -190, -146, -102, -64))
    o += path('M-132 -224Q-118 -262 -60 -276Q0 -292 60 -276Q118 -262 132 -224Q60 -252 0 -254Q-60 -252 -132 -224Z', a.lin('#17A398', '#0A5F62')) + line('M-132 -224Q-60 -252 0 -254Q60 -252 132 -224', '#FFD35A', 4) + line('M-122 -236Q-60 -262 0 -266Q60 -262 122 -236', '#FFE9A0', 1.4, dash='2 5')
    for i in range(-6, 7): t = i / 6; o += at(t * 124, -227 - 27 * (1 - t * t), tassel(a, 20))
    o += line('M-196 -262Q0 -318 196 -262', '#5B2508', 14) + line('M-196 -264Q0 -320 196 -264', '#B4602A', 8) + line('M-150 -276Q0 -320 150 -276', '#E9A06A', 1.6, o=.8)
    for s in (-1, 1): o += at(s * 190, -263, circ(0, 0, 11, a.rad('#FFF1B0', '#A8701A', cx=.35, cy=.3)) + circ(s * 9, 1, 5, mh)) + at(s * 150, -262, tassel(a, 40, '#C3142E')) + at(s * 62, -283, rect(-5, -10, 10, 24, m, 3))
    o += at(0, -292, path('M-13 6Q-15 -8 0 -12Q15 -8 13 6Z', m) + ell(0, -15, 5, 4, m) + path('M-4 -17Q0 -26 0 -32Q0 -26 4 -17Z', m))
    o += rect(-126, -62, 252, 38, a.lin('#13877F', '#08494D'), 5) + rect(-126, -64, 252, 6, m, 3) + rect(-126, -28, 252, 6, m, 3)
    for i in range(-4, 5): o += at(i * 27, -43, a.sym(ring(8, 0, petal(11, 3.8, '#FFD35A')) + circ(0, 0, 3, '#C3142E')))
    for s in (-1, 1): o += path(f'M{s*118} -24h{-s*16}q{s*2} 12 {-s*2} 24h{s*14}q{s*6} -10 {s*4} -24Z', mh)
    o += garland(a, -112, -56, 0, -56, 15, 11, lambda i: marigold(a, 5.4)) + garland(a, 0, -56, 112, -56, 15, 11, lambda i: marigold(a, 5.4)) + ''.join(at(x, -55, marigold(a, 8.5, ('#FFF6DC', '#F4DDA6', '#D8B25E'))) for x in (-112, 0, 112))
    return o
def cloth(a):                                 # the red cloth that hides Bappa until the guest lifts it
    o = path('M-12 -240Q0 -248 12 -240C20 -230 26 -220 40 -216C62 -218 80 -214 84 -198C90 -176 86 -150 90 -120Q96 -90 97 -62Q82 -52 68 -60Q50 -50 34 -59Q16 -49 0 -59Q-16 -49 -34 -59Q-50 -50 -68 -60Q-82 -52 -97 -62Q-96 -90 -90 -120C-86 -150 -90 -176 -84 -198C-80 -214 -62 -218 -40 -216C-26 -220 -20 -230 -12 -240Z', a.lin('#8E0A22', '#E0203C', '#F0475A', '#C3142E', '#7E0A1E', a=0))
    for d, w, op in (('M-6 -232C-22 -200 -38 -130 -50 -58', 5, .3), ('M4 -234C8 -190 4 -120 -2 -58', 5, .26), ('M12 -230C32 -190 44 -130 52 -60', 6, .3), ('M-52 -208C-66 -170 -72 -110 -78 -58', 4, .3), ('M52 -208C68 -170 76 -110 80 -60', 5, .32)): o += line(d, '#5A0616', w, o=op)
    for d in ('M-2 -234C-10 -190 -18 -130 -26 -60', 'M24 -216C38 -190 58 -130 66 -62', 'M-34 -210C-50 -180 -56 -120 -64 -62'): o += line(d, '#FF9AA0', 2.4, o=.55)
    r = a.rng; b = a.sym(circ(0, 0, 2.6, '#FFD35A') + ring(6, 4.4, circ(0, 0, .9, '#FFE9A0')))
    for y, xs in ((-222, (-6, 12)), (-196, (-66, -38, -10, 20, 46, 70)), (-166, (-56, -26, 4, 34, 60)), (-136, (-64, -40, -12, 18, 48)), (-106, (-68, -30, 2, 34, 68)), (-82, (-50, -14, 20, 52))): o += ''.join(at(x, y, b) for x in xs)
    hem = 'M-97 -62Q-82 -52 -68 -60Q-50 -50 -34 -59Q-16 -49 0 -59Q16 -49 34 -59Q50 -50 68 -60Q82 -52 97 -62'
    return o + line(hem, '#A8701A', 12, t='translate(0 -4)') + line(hem, '#FFD35A', 8, t='translate(0 -4)') + line(hem, '#C98B22', 1.4, dash='1 5', t='translate(0 -4)')
def tasha(a, w=84):                           # shallow copper kettle drum of the dhol-tasha pathak, with two cane sticks
    c = a.lin('#7A3414', '#F2A06A', '#B4602A', '#6B2A10', a=0); return shadow(w * .5, 7, .4) + path(f'M{-w*.5} {-w*.46}C{-w*.46} {-w*.1} {-w*.2} 0 0 0C{w*.2} 0 {w*.46} {-w*.1} {w*.5} {-w*.46}Z', c) + ''.join(line(f'M{-w*.5+w*i/7} {-w*.4}L{-w*.28+w*.56*(i+.5)/7} {-w*.1}L{-w*.5+w*(i+1)/7} {-w*.4}', '#FFF1D0', 1.2) for i in range(7)) + ell(0, -w * .46, w * .5, w * .13, '#6B2A10') + ell(0, -w * .47, w * .46, w * .11, '#FBF2DF') + ell(-w * .1, -w * .49, w * .2, w * .04, '#fff') + line(f'M{-w*.42} {-w*.72}L{w*.12} {-w*.5}M{w*.5} {-w*.78}L{w*.02} {-w*.47}', '#D9A25A', 3)
def rings(cls): return g(cls, circ(0, 0, 52, 'none', stroke='#FFD35A', sw=3))
def thali(a):                                 # aarti taat: niranjan, haldi-kunku, akshata, durva
    return shadow(64, 12, .4) + ell(0, 0, 62, 17, a.lin(*BR, a=0)) + ell(0, -3, 55, 13, '#D9A23A') + ell(0, -4, 50, 11, '#F4D37A') + ''.join(at(x, -6, ell(0, 0, 11, 5, '#A8701A') + ell(0, -1.6, 9, 3.6, c)) for x, c in ((-32, '#C3142E'), (-10, '#F2B21A'))) + at(32, -5, hibiscus(a, 10)) + at(14, -5, ell(0, 0, 9, 3.6, '#A8701A') + path('M-8 -1Q0 10 8 -1Z', '#C98B22') + g('flame', at(0, -2, glow(a, 26) + flame(19))))
def eave(a):                                  # Mangalore-tiled eave
    t = a.sym(path('M-10 0H10V26Q10 38 0 38Q-10 38 -10 26Z', a.lin('#8E2F16', '#D9623A', '#9A3A1C', a=0)) + line('M-9 27Q0 38 9 27', '#F0906A', 1.2, o=.7)); return rect(0, 0, 400, 12, '#5B1C0C') + ''.join(at(x * 20 + 10, -14, t) for x in range(20)) + ''.join(at(x * 20, 0, t) for x in range(21)) + rect(0, 38, 400, 9, '#083F43', o=.28)
def scene(a, cover=False):
    H = 480 if cover else 820; foot = 440 if cover else 644; top = 26 if cover else 268
    a.add(rect(0, 0, 400, H, a.lin('#27B3A6', '#189489', '#0E7674', a=80) if cover else a.lin('#12807A', '#148379', '#1A9C90', '#0E7674', a=80)))
    r = a.rng; a.add(*(ell(r.uniform(0, 400), r.uniform(0, foot), r.uniform(20, 70), r.uniform(8, 24), r.choice(('#3CC4B6', '#0F7F7B')), o=.07) for _ in range(26)))   # limewash
    a.add(rect(0, foot - 74, 400, 74, '#0A5F62'), rect(0, foot - 78, 400, 5, '#FFC83A'), rect(0, foot - 71, 400, 2, '#FFC83A', o=.6))
    a.add(door(a, top, foot, *((30, 370) if cover else (56, 344))))
    a.add(rect(0, foot, 400, H - foot, a.lin('#6E5F66', '#3B3038')), *(line(f'M0 {y}H400', '#2A2028', 1.4, o=.5) for y in range(foot + 34, H, 42)), *(line(f'M{200+(x-200)*1} {foot}L{200+(x-200)*1.7} {H}', '#2A2028', 1.4, o=.4) for x in range(-40, 460, 56)))
    a.add(rect(*((22, foot - 8, 356, 18) if cover else (44, foot - 8, 312, 18)), a.lin('#F0603C', '#A92410'), 2), *(circ(x, foot + 1, 2.2, '#fff') for x in range(36 if cover else 56, 366 if cover else 348, 9)))   # umbartha, the threshold
    for s, x in ((1, 22), (-1, 378)):
        a.add(at(x, foot + 10, banana_plant(a, 330 if not cover else 360), sx=s))
    if cover:
        a.add(at(200, 446, glow(a, 200, '#FFE08A', .6), s=1), at(200, 434, palkhi(a, True), s=1.16))
        for x in (56, 344): a.add(at(x, 452, lamp_samai(a, 176)))
        a.add(at(0, 0, toran(a, 400, 0, 11, 13)))
        for i in range(24): a.add(at(r.uniform(10, 390), r.uniform(60, 380), petal(9, 4, r.choice(('#FFC83A', '#F0475A', '#FFE9A0'))), r=r.randint(0, 360)))
        return
    a.add(g('lit', at(200, 480, glow(a, 230, '#FFE79A', .85))))
    a.add(at(200, 716, f'<g transform="scale(1 .26)">{mandala(a, 186, ("#F4EFE4", "#D8436E", "#17A398", "#FFD35A"))}</g>'))
    a.add(at(200, 642, palkhi(a, True) + g('cloth', cloth(a))))
    for x in (30, 370): a.add(at(x, 676, lamp_samai(a, 150)))
    for x in (78, 324): a.add(at(x, 690, rings('beat') + rings('beat b2')))
    a.add(g('drum', at(76, 694, shadow(46, 9, .4) + at(0, -22, dhol(a, 92)))), g('drum d2', at(326, 708, tasha(a))), at(200, 690, thali(a)))
    a.add(eave(a), at(0, 40, garland(a, 0, 0, 400, 0, 9, 40, lambda i: marigold(a, 5.6) if i % 2 else at(0, 0, a.sym(leaf(-17, 5))))))
for n, c in (('scene', False), ('cover', True)): a = Art(400, 480 if c else 820); scene(a, c); a.save(OUT + n + '.svg')
a = Art(240, 46); a.add(line('M8 12Q120 40 232 12', '#A92410', 4), line('M8 11Q120 39 232 11', '#E9A06A', 1.2), *(circ(x, 12, 5, '#E0A52E') for x in (8, 232)), *(at(x, 12 + 14 * (1 - ((x - 120) / 112) ** 2), tassel(a, 17, c)) for x, c in ((40, '#17A398'), (66, '#F2A71B'), (92, '#17A398'), (148, '#17A398'), (174, '#F2A71B'), (200, '#17A398'))), at(120, 27, marigold(a, 9))); a.save(OUT + 'divider.svg')
