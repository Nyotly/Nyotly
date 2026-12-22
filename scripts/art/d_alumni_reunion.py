"""Alumni reunion (alumni-reunion-001): a corridor of mint lockers; the framed class photo is still a negative, and develops at a touch."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/alumni-reunion-001/assets/')
BR, DK = '#3A2116', '#22120B'
def inv(c):   # a colour as it looks on an orange film negative
    r, g_, b = (int(c[i:i+2], 16) for i in (1, 3, 5)); y = 255 - (.3*r + .59*g_ + .11*b)
    t = y / 255; return '#%02X%02X%02X' % (int(44+t*205), int(20+t*140), int(10+t*78))
def pupil(a, C, i, seated=False):   # head and shoulders in a school uniform, seen from the front; no names, no likeness
    skin = ('#C68B5E', '#A86C42', '#D8A376', '#8A5433', '#B97B4E')[i % 5]; kind = (0, 1, 2, 0, 3, 1, 0, 4, 2, 0, 1)[i % 11]; hair = '#2A1C18'; sh = '#F4F1E6'
    o = path('M-19 46V27Q-19 16-8 13.5L0 18L8 13.5Q19 16 19 27V46Z', C(sh)) + path('M-6.5 13L0 20L6.5 13L9 19L0 25L-9 19Z', C('#FFFFFF')) + path('M-2.6 21H2.6L4 40L0 45L-4 40Z', C('#1F6B5E')) + line('M-3 29L3 26M-3.4 36L3.4 33', C('#F2D27A'), 1.6)
    if kind in (1, 3): o += ''.join(line(f'M{s*10} -2Q{s*14} 10 {s*11} 24', C(hair), 5) + path(f'M{s*11} 24l-5 -3v7zM{s*11} 24l5 -3v7z', C('#D8432F')) for s in (-1, 1))
    o += rect(-4.5, 7, 9, 9, C(skin)) + ell(0, -1, 10.5, 12.5, C(skin)) + ell(-10.5, 0, 2, 3, C(skin)) + ell(10.5, 0, 2, 3, C(skin))
    if kind in (0, 4): o += path('M-11.5 -1C-14 -18 -5 -19 1 -17.5C12 -18 13 -8 11.5 -1C10 -8 6 -10 2 -9.5C-4 -8 -9 -9 -11.5 -1Z', C(hair))
    elif kind in (1, 3): o += path('M-11.5 0C-14 -17 -6 -17 0 -17C6 -17 14 -17 11.5 0C10 -7 5 -10 0 -13C-5 -10 -10 -7 -11.5 0Z', C(hair))
    else: o += path('M-12 -3C-16 -20 -6 -24 0 -24C6 -24 16 -20 12 -3C8 -10 4 -13 0 -14.5C-4 -13 -8 -10 -12 -3Z', C('#23437A')) + line('M-11 -12Q-4 -20 4 -23M-12 -7Q-4 -16 11 -15', C('#5677AE'), 1.1) if i % 11 == 8 else path('M-11.5 -1C-13 -19 11 -20 11.5 -2C8 -9 3 -6 -3 -11C-6 -8 -9 -7 -11.5 -1Z', C(hair))
    e = C('#2A1C18'); o += circ(-4, 0, 1.15, e) + circ(4, 0, 1.15, e) + line('M-3.6 5.4Q0 8.4 3.6 5.4', e, 1.1)
    if kind == 4: o += ''.join(circ(s*4, 0, 3.4, 'none', stroke=e, sw=1) for s in (-1, 1)) + line('M-.6 0H.6', e, 1)
    return o
def photo(a, C, rows=False):   # 300 x 214 class photograph; rows=True gives the three rows as separate parts
    sky = rect(0, 0, 300, 214, C('#CFE3DC')) + rect(0, 0, 300, 118, C('#E9D9B4')) + ''.join(rect(14+i*58, 8, 40, 46, C('#8FB3A8'), 2) + line(f'M{34+i*58} 8v46M{14+i*58} 31h40', C('#F7EFD8'), 2) for i in range(5)) + rect(0, 112, 300, 5, C('#B99D6B')) + rect(0, 117, 300, 97, C('#B7A587'))
    bench = lambda y: rect(8, y, 284, 6, C('#6B452A')) ; R3 = lambda n, y, k: ''.join(at(150+(i-(n-1)/2)*36.5, y, pupil(a, C, i*3+k)) for i in range(n))
    r1, r2 = R3(7, 74, 0), R3(8, 112, 4)
    r3 = ''.join(at(150+(i-3)*37, 156, pupil(a, C, i*2+5)) for i in range(7)) + bench(198) + rect(8, 204, 284, 10, C('#8E7B5E'))
    slate = at(150, 188, rect(-45, -15, 90, 32, C('#8A5A34'), 3) + rect(-41, -11, 82, 24, C('#24352F'), 1.5) + f'<text x="0" y="5.5" font-family="Zilla Slab,Georgia,serif" font-weight="700" font-size="13" letter-spacing=".4" text-anchor="middle" fill="{C("#FFFFFF")}">OUR BATCH</text>')
    return [sky, r1, r2, r3 + slate]
def sprockets(w, y, c, n): return ''.join(rect(w/n*(i+.5)-4.5, y, 9, 11, c, 2.5) for i in range(n))
def door(a, w=74, h=250, n=0):   # a steel locker door
    f = a.lin('#BFEBDD', '#9BDAC7', '#7CC5B0', a=0); o = rect(0, 0, w, h, f, 3) + rect(4, 4, w-8, h-8, 'none', 2, stroke='#5FA994', sw=1.4) + line(f'M2 3V{h-3}', '#E4FBF3', 2)
    o += ''.join(rect(16, 18+i*9, w-32, 4, '#4E9682', 2) + rect(16, 21.4+i*9, w-32, 1.4, '#D9F7EE', .7) for i in range(4)) + ''.join(rect(16, h-46+i*9, w-32, 4, '#4E9682', 2) for i in range(3))
    return o + rect(w/2-13, 86, 26, 14, '#F4ECD8', 1.5) + f'<text x="{w/2}" y="97" font-family="Zilla Slab,Georgia,serif" font-weight="700" font-size="11" text-anchor="middle" fill="{BR}">{n}</text>' + rect(w-19, h*.5, 9, 26, '#3F7F6E', 3) + rect(w-17, h*.5+3, 5, 12, '#D7E6E0', 2)
def bat(a, l=150): return rect(-4, -l, 8, l*.34, a.lin('#2F6F60', '#1E4A40', a=0), 4) + ''.join(line(f'M-4 {-l+8+i*8}l8 3', '#A7D8C8', 1) for i in range(5)) + path(f'M-5 {-l*.68}L-12 {-l*.56}V-6Q0 5 12 -6V{-l*.56}L5 {-l*.68}Z', a.lin('#E8C489', '#C99654', '#A9743A', a=0)) + line(f'M0 {-l*.6}V-3', '#B07F45', 1.4)
def cassette(a, w=74, c='#E56B3E'):
    h = w*.63; return rect(-w/2, -h, w, h, '#2B2622', 4) + rect(-w*.42, -h*.9, w*.84, h*.62, '#F4ECD8', 2) + rect(-w*.42, -h*.62, w*.84, h*.16, c) + rect(-w*.42, -h*.46, w*.84, h*.08, '#F2C14E') + rect(-w*.26, -h*.62, w*.52, h*.3, '#2B2622', h*.15) + ''.join(circ(s*w*.15, -h*.47, h*.11, '#fff') + circ(s*w*.15, -h*.47, h*.05, '#2B2622') for s in (-1, 1)) + path(f'M{-w*.28} 0L{-w*.23} {-h*.18}H{w*.23}L{w*.28} 0Z', '#453C36') + line(f'M{-w*.36} {-h*.78}H{w*.3}', '#7A685A', 1.4)
def tiffin(a, w=50): m = a.lin('#8F9AA0', '#F3F7F8', '#B4BEC3', '#7F8A90', a=0); return ''.join(rect(-w/2, -w*.38*(i+1), w, w*.36, m, 4) + line(f'M{-w/2} {-w*.38*i-w*.06}H{w/2}', '#77838A', 1) for i in range(3)) + ell(0, -w*1.14, w*.46, w*.1, m) + line(f'M{-w*.56} {-w*.2}V{-w*1.1}Q0 {-w*1.75} {w*.56} {-w*1.1}V{-w*.2}', '#77838A', 3)
def ball(a, r=15): return circ(0, 0, r, a.rad('#E0563F', '#8E1F17', cx=.35, cy=.3, r=.8)) + line(f'M{-r*.2} {-r*.97}Q{r*.35} 0 {-r*.2} {r*.97}M{r*.1} {-r*.97}Q{r*.62} 0 {r*.1} {r*.97}', '#F7E1C8', 1.2, dash='2 1.8')
def inside(a, w=74, h=250, art=''): return rect(0, 0, w, h, a.lin('#1F3B34', '#2F564B', a=0), 3) + rect(4, h*.42, w-8, 5, '#6FB5A2') + rect(4, 4, w-8, 10, '#000', o=.25) + art
def scene(a):
    a.add(rect(0, 0, 400, 640, a.lin('#F3E3C6', '#E9D2AA')), rect(0, 0, 400, 640, a.rad(('#FFFFFF', 0, .55), ('#FFFFFF', 1, 0), cx=.2, cy=.1, r=.8)))
    # corridor floor: two-colour terrazzo squares running away from us
    ys = (640, 660, 688, 728, 790); q = lambda x, y: 200 + x * (50 + (y - 640) * .4)
    a.add(rect(0, 640, 400, 180, '#E4D0AC'), *(path(f'M{q(x, y0):.1f} {y0}L{q(x+1, y0):.1f} {y0}L{q(x+1, y1):.1f} {y1}L{q(x, y1):.1f} {y1}Z', '#8A5838') for k, (y0, y1) in enumerate(zip(ys, ys[1:] + (870,))) for x in range(-5, 5) if (x + k) % 2))
    a.add(rect(0, 640, 400, 180, a.lin(('#2B160C', 0, .5), ('#2B160C', .3, .08), ('#2B160C', 1, .35))))
    # lockers
    X = [-26, 50, 126, 202, 278, 354]; keep = {1: at(38, 246, bat(a, 132)) + at(54, 100, ball(a, 13)), 4: at(37, 246, tiffin(a, 46)) + at(37, 103, cassette(a, 52)), 2: at(38, 104, cassette(a, 54, '#2F8FA8')) + at(37, 246, rect(-24, -14, 48, 14, '#C7472F', 2) + rect(-21, -28, 44, 14, '#2F6F9E', 2) + rect(-25, -41, 46, 13, '#E8B04A', 2)), 3: at(38, 246, path('M-24 0V-40Q-24 -62 0 -62Q24 -62 24 -40V0Z', '#2F5E9E') + rect(-17, -30, 34, 24, '#24497C', 4) + line('M-10 -62Q0 -76 10 -62', '#1C3A63', 4)) + at(37, 103, rect(-20, -34, 40, 34, '#F4ECD8', 1) + rect(-16, -30, 32, 21, '#8FB3A8'))}
    a.add(rect(0, 372, 400, 272, '#3F7F6E'), rect(0, 366, 400, 12, a.lin('#D3F3E8', '#7CC5B0')))
    for i, x in enumerate(X):
        a.add(at(x, 384, inside(a, art=keep.get(i, ''))))
        a.add(g(f'ar-d d{i}', at(x, 384, door(a, n=97+i))))
    a.add(rect(0, 634, 400, 12, '#2F6152'))
    # the photo in its wooden frame, and its light
    a.add(rect(38, 352, 336, 12, '#3A2116', o=.18), g('ar-lamp', path('M150 150L10 420H390L250 150Z', a.lin(('#FFF6D8', 0, .75), ('#FFF6D8', 1, 0)))))
    fx, fy = 50, 222
    a.add(rect(fx-21, fy-20, 342, 256, '#3A2116', 4, o=.25), rect(fx-26, fy-28, 352, 256, a.lin('#8A5230', '#5B3019', a=60), 4), rect(fx-20, fy-22, 340, 244, 'none', 2, stroke='#B87B4C', sw=1.6), rect(fx-12, fy-14, 324, 230, DK, 1))
    P = lambda c: c; neg, pos = photo(a, inv), photo(a, P); cp = a.clip(rect(0, 0, 300, 202, '#000', 2))
    a.add(at(fx, fy, f'<g clip-path="{cp}">{"".join(neg)}</g>'))
    a.add(at(fx, fy, f'<g clip-path="{cp}">' + ''.join(g(f'ar-p p{i}', x) for i, x in enumerate(pos)) + '</g>'))
    a.add(at(fx-12, fy-12, sprockets(324, 0, '#F0B27A', 17)), at(fx-12, fy+203, sprockets(324, 0, '#F0B27A', 17)))
    a.add(rect(178, 184, 44, 12, '#C98B4A', 2), rect(196, 172, 8, 14, '#8A5A2C'), path('M160 172H240L228 160H172Z', a.lin('#E9B774', '#9C6430')))
    # wooden bench
    b = a.lin('#B06E3D', '#8A4F28'); a.add(ell(200, 762, 170, 10, '#1a0d08', o=.35), *(rect(x, 700, 14, 60, '#5B3019', 2) for x in (52, 334)), rect(28, 686, 344, 16, b, 3), rect(28, 686, 344, 4, '#D59A63', 2), rect(60, 728, 280, 8, '#6B3A1D'))
    a.add(at(98, 687, rect(-32, -12, 64, 12, '#1F6B5E', 2) + rect(-28, -23, 58, 11, '#C7472F', 2) + rect(-28, -20, 58, 3, '#F4ECD8')), at(296, 687, path('M-30 0V-26H-14L-9 -34H9L14 -26H30V0Z', '#2B2622') + rect(-30, -20, 60, 9, '#6B5A50') + circ(0, -13, 13, '#C9D1D4') + circ(0, -13, 9.5, '#1E2B33') + circ(-3, -16, 3, '#9BC7D6') + rect(18, -23, 8, 5, '#F2C14E', 1)))
def cover(a):   # one locker, wide open: what it kept for twenty-five years
    a.add(rect(0, 0, 400, 480, a.lin('#1A332C', '#2F5B4E', a=20)), rect(0, 0, 26, 480, a.lin('#7CC5B0', '#D3F3E8', '#7CC5B0', a=0)), rect(374, 0, 26, 480, a.lin('#7CC5B0', '#D3F3E8', '#7CC5B0', a=0)), rect(26, 0, 348, 26, '#000', o=.22), rect(26, 0, 18, 480, '#000', o=.2))
    a.add(rect(26, 290, 348, 13, a.lin('#CFF2E6', '#7CC5B0')), rect(26, 303, 348, 16, '#000', o=.28))
    cp = a.clip(rect(0, 0, 300, 202, '#000')); a.add(at(66, 56, rect(-6, -2, 286, 206, '#000', 2, o=.35) + rect(-12, -10, 286, 206, '#FBF5E6', 2) + at(0, 0, f'<g clip-path="{cp}">{"".join(photo(a, lambda c: c))}</g>', s=.873), r=-3), at(190, 44, rect(-34, -9, 68, 19, '#F2C14E', o=.85), r=-5))
    strip = rect(-23, 0, 46, 176, '#3A1C0E', 2) + ''.join(rect(-20.5, 5+i*11.4, 4.6, 6, '#F0B27A', 1.4) + rect(15.9, 5+i*11.4, 4.6, 6, '#F0B27A', 1.4) for i in range(15)) + ''.join(rect(-14, 5+i*42.5, 28, 38, '#C9763C', 1.5) for i in range(4))
    strip += at(0, 24, path('M-13 18Q-8 4 0 4Q8 4 13 18Z', '#FFD7A2') + circ(0, -4, 7, '#5B2A12')) + at(0, 66, circ(-5, 2, 5, 'none', stroke='#FFD7A2', sw=2) + circ(6, 2, 5, 'none', stroke='#FFD7A2', sw=2) + line('M-5 2L0-5H6M0-5L6 2', '#FFD7A2', 1.6)) + at(0, 109, rect(-2, -12, 5, 24, '#FFD7A2', 1) + circ(8, 8, 3, '#5B2A12')) + at(0, 151, path('M-12 13V-2L0-11L12-2V13Z', '#FFD7A2') + rect(-3, 3, 6, 10, '#5B2A12'))
    a.add(at(348, 36, strip, r=7))
    a.add(at(92, 291, tiffin(a, 58)), at(196, 291, cassette(a, 84)), at(286, 268, ball(a, 23)))
    a.add(at(74, 480, bat(a, 172), r=0), at(178, 480, rect(-56, -30, 124, 30, '#C7472F', 3) + rect(-56, -24, 122, 4, '#F4ECD8') + rect(-60, -58, 116, 28, '#1F6B5E', 3) + rect(-60, -37, 114, 4, '#F4ECD8') + rect(-50, -84, 112, 26, '#E8B04A', 3) + rect(-50, -66, 110, 4, '#FFF8E6')), at(306, 480, path('M-46 0V-74Q-46 -112 0 -112Q46 -112 46 -74V0Z', a.lin('#3E74BC', '#274F86', a=0)) + rect(-32, -56, 64, 46, '#274F86', 7) + line('M-32 -42H32', '#8FB4E4', 2) + line('M-18 -112Q0 -138 18 -112', '#1C3A63', 6) + circ(-8, -82, 9, '#F2C14E') + path('M8 -90l12 4l-5 12z', '#E56B3E')))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(260, 40); a.add(rect(0, 0, 260, 40, '#3A1C0E', 3), sprockets(260, 3, '#F6E7CC', 16).replace('height="11"', 'height="6"'), sprockets(260, 31, '#F6E7CC', 16).replace('height="11"', 'height="6"'), *(rect(8+i*62, 12, 58, 16, c, 1.5) for i, c in enumerate(('#C9763C', '#E0A366', '#9BDAC7', '#E9D9B4')))); a.save(OUT + 'divider.svg')
