"""Book fair (book-fair-001): one book slides off a full shelf, opens on the table, and a paper town stands up from its pages."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/book-fair-001/assets/')
TEAL, DTEAL, BRICK, PAPER, INK, MUST, SKY = '#12807C', '#0A5553', '#C4512D', '#FFFDF6', '#0C3B40', '#F4B73B', '#CFEFEA'
SP = ('#E8694A', '#F4B73B', '#FFFDF6', '#2E9E95', '#0E5E6F', '#F2A48C', '#B23A2A', '#8CCFC2', '#2F4B7C', '#EFD9A7')
E_ = dict(stroke=PAPER, sw=2.6, join='round')
def spine(a, w, h, c, k):   # one book on a shelf, stands on (0,0), left edge at 0
    d = '#0C3B40' if c in ('#FFFDF6', '#F4B73B', '#EFD9A7', '#8CCFC2', '#F2A48C') else '#FFF6DF'
    o = rect(0, -h, w, h, c, 2) + rect(0, -h, w * .22, h, '#fff', 2, o=.2) + rect(w * .84, -h, w * .16, h, '#06282b', 1, o=.2)
    if k == 0: o += rect(0, -h + 12, w, 3, d, o=.8) + rect(0, -h + 18, w, 1.6, d, o=.8) + rect(0, -14, w, 3, d, o=.8) + rect(w * .36, -h * .68, w * .28, h * .36, d, 1.5, o=.75)
    elif k == 1: o += at(w / 2, -h + 20, star5(w * .26, d, .9)) + rect(w * .3, -h * .62, w * .14, h * .42, d, 1, o=.75) + rect(w * .56, -h * .62, w * .14, h * .28, d, 1, o=.75)
    elif k == 2: o += ''.join(rect(0, -h + 14 + i * 11, w, 5, d, o=.55) for i in range(3)) + circ(w / 2, -18, w * .22, d, o=.85)
    else: o += rect(w * .2, -h * .84, w * .6, h * .5, d, w * .2, o=.85) + rect(w * .36, -h * .78, w * .28, h * .38, c, 1) + rect(0, -12, w, 2, d, o=.7)
    return o
def shelf(a, y, h, x0=0, x1=400, skip=None):
    r = a.rng; x = x0; o = ''; last = None
    while x < x1:
        w = r.choice((15, 18, 21, 24, 28)); q = r.uniform(.72, 1) * h; c = r.choice([k for k in SP if k != last]); last = c
        if skip and x + w > skip[0] and x < skip[1]: x = skip[1]; continue
        if r.random() < .08: o += at(x + 3, y, spine(a, w, q * .92, c, r.randrange(4)), r=-7); x += w + 12; continue
        o += at(x, y, spine(a, w, q, c, r.randrange(4))); x += w + .8
    return o + rect(0, y, 400, 14, a.lin('#1F9A94', '#0E6B68')) + rect(0, y + 14, 400, 12, a.lin(('#04292b', 0, .45), ('#04292b', 1, 0)))
def win(x, y, w, h, c='#FFE59A', arch=False): return (path(f'M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}V{y+h}Z', c, stroke=PAPER, sw=1.6) if arch else rect(x, y, w, h, c, 1, stroke=PAPER, sw=1.6)) + line(f'M{x+w/2} {y+1}V{y+h}M{x} {y+h*.55}H{x+w}', PAPER, 1.1)
def house(a, w, h, c, roof, kind='gable', brick=False, cols=2, door=True):
    f = a.tile(14, 8, rect(0, 0, 14, 8, c) + line('M0 0H14M0 4H14M3 0V4M10 4V8', '#fff', .7, o=.4)) if brick else c; o = ''
    if kind == 'gable': o += path(f'M{-w/2-5} {-h}L0 {-h-w*.62}L{w/2+5} {-h}Z', roof, **E_) + circ(0, -h - w * .2, w * .09, '#FFE59A', stroke=PAPER, sw=1.6)
    elif kind == 'step': o += path(f'M{-w/2} {-h}v{-w*.16}h{w*.17}v{-w*.16}h{w*.17}v{-w*.16}h{w*.32}v{w*.16}h{w*.17}v{w*.16}h{w*.17}v{w*.16}Z', f, **E_) + circ(0, -h - w * .2, w * .09, '#FFE59A', stroke=PAPER, sw=1.6)
    elif kind == 'dome': o += path(f'M{-w/2} {-h}A{w/2} {w*.56} 0 0 1 {w/2} {-h}Z', roof, **E_) + line(f'M0 {-h-w*.54}v-13', PAPER, 2.4)
    o += path(f'M{-w/2} 0V{-h}H{w/2}V0Z', f, **E_); ww = w / (cols * 1.8); rows = max(1, int((h - (26 if door else 8)) / (ww * 2)))
    for j in range(rows):
        for i in range(cols): o += win(-w / 2 + w * (i + .5) / cols - ww / 2, -h + 9 + j * ww * 2, ww, ww * 1.35, '#FFE59A' if (i + j) % 3 else '#FFF6D2')
    return o + (path(f'M{-w*.13} 0V{-13}A{w*.13} {w*.13} 0 0 1 {w*.13} {-13}V0Z', INK, stroke=PAPER, sw=1.6) if door else '')
def clock(a, w, h):
    return path(f'M{-w/2-4} {-h}L0 {-h-w*1.25}L{w/2+4} {-h}Z', TEAL, **E_) + line(f'M0 {-h-w*1.2}v-12', PAPER, 2.4) + path(f'M{-w/2} 0V{-h}H{w/2}V0Z', a.tile(14, 8, rect(0, 0, 14, 8, BRICK) + line('M0 0H14M0 4H14M3 0V4M10 4V8', '#fff', .7, o=.4)), **E_) + circ(0, -h + w * .55, w * .34, PAPER, stroke=MUST, sw=3) + line(f'M0 {-h+w*.55}V{-h+w*.33}M0 {-h+w*.55}l{w*.16} {w*.08}', INK, 2.2) + ''.join(win(-6, -h + w * 1.15 + i * 27, 12, 18, arch=True) for i in range(max(0, int((h - w * 1.15 - 8) / 27))))
def lighthouse(a, h):
    return path(f'M-15 0L-10 {-h}H10L15 0Z', PAPER, stroke='#C9DDD6', sw=1) + ''.join(path(f'M{-15+5*t:.1f} {-h*t:.1f}L{-15+5*(t+.16):.1f} {-h*(t+.16):.1f}H{15-5*(t+.16):.1f}L{15-5*t:.1f} {-h*t:.1f}Z', '#E8694A') for t in (.1, .42, .74)) + rect(-14, -h - 5, 28, 6, INK, 2) + rect(-8, -h - 21, 16, 17, '#FFE59A', 1, stroke=INK, sw=2) + path(f'M-12 {-h-20}Q0 {-h-38} 12 {-h-20}Z', '#E8694A', **E_)
def ptree(c, h, k=0): return rect(-2.5, -h * .5, 5, h * .5, '#9A6A43') + (path(f'M0 {-h}L{h*.26} {-h*.3}H{-h*.26}Z', c, **E_) if k else ell(0, -h * .64, h * .27, h * .36, c, stroke=PAPER, sw=2.4)) + line(f'M0 {-h*.8}V{-h*.36}', PAPER, 1.3, o=.7)
def balloon_(a, r): return line(f'M{-r*.5} {r*.8}L{-r*.22} {r*1.5}M{r*.5} {r*.8}L{r*.22} {r*1.5}', INK, 1.3) + path(f'M0 {r*1.12}C{-r*.5} {r*.8} {-r} {r*.5} {-r} {-r*.1}A{r} {r} 0 0 1 {r} {-r*.1}C{r} {r*.5} {r*.5} {r*.8} 0 {r*1.12}Z', '#E8694A', **E_) + path(f'M0 {r*1.12}C{-r*.3} {r*.8} {-r*.5} {r*.4} {-r*.5} {-r*.1}Q{-r*.45} {-r*.8} 0 {-r*1.08}Q{r*.45} {-r*.8} {r*.5} {-r*.1}C{r*.5} {r*.4} {r*.3} {r*.8} 0 {r*1.12}Z', MUST) + path(f'M{-r*.26} {r*1.46}H{r*.26}L{r*.2} {r*1.86}H{-r*.2}Z', '#9A6A43', stroke=PAPER, sw=1.6)
def pcloud(w): return path(f'M{-w*.5} 0A{w*.15} {w*.15} 0 0 1 {-w*.36} {-w*.22}A{w*.2} {w*.2} 0 0 1 {w*.02} {-w*.3}A{w*.17} {w*.17} 0 0 1 {w*.33} {-w*.2}A{w*.12} {w*.12} 0 0 1 {w*.5} 0Z', PAPER, stroke='#BFDDD8', sw=1.2)
def boy_book(a, w=330):   # the open book, seen from the front; centre of the fold at (0,0), front edge at y = 34
    pg = a.lin('#E7DFC9', ('#FFFDF6', .14), '#F7F1E0', a=0); pg2 = a.lin('#F7F1E0', ('#FFFDF6', .86), '#E7DFC9', a=0); h = w / 2
    o = ell(0, 40, h * 1.02, 9, '#5d1f0c', o=.35) + path(f'M{-h-5} 40L{-h+22} -24H{h-22}L{h+5} 40Z', '#A33A1E')
    for i in (8, 5, 2): o += path(f'M0 {28+i}Q{-h*.4} {16+i} {-h} {32+i}L{-h} {28+i}L0 {20+i}ZM0 {28+i}Q{h*.4} {16+i} {h} {32+i}L{h} {28+i}L0 {20+i}Z', '#D8CDB0' if i != 5 else '#F7F1E0')
    o += path(f'M0 32Q{-h*.4} 18 {-h} 32L{-h+24} -26Q{-h*.36} -38 0 -26Z', pg) + path(f'M0 32Q{h*.4} 18 {h} 32L{h-24} -26Q{h*.36} -38 0 -26Z', pg2)
    return o + path('M0 32L0 -26', stroke='#CBBE9C', sw=2) + path(f'M{-h*.7} 24Q{-h*.2} 2 {h*.1} 12T{h*.78} 22', stroke='#9ED9D2', sw=9, cap='round', o=.8) + ''.join(line(f'M{x} {y}q14 -3 28 0', '#CFC4A6', 1.6) for x, y in ((-140, 20), (-134, 12), (96, 14), (100, 6)))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#17908B', '#12807C', '#0E6B68')))
    a.add(rect(26, 40, 348, 178, 'none', 5, stroke='#0A5553', sw=2, o=.5), rect(28, 42, 348, 178, 'none', 5, stroke='#6FD0C6', sw=1.4, o=.5))
    a.add(rect(0, 232, 400, 420, '#0A5553'), rect(0, 226, 400, 10, '#1F9A94'), shelf(a, 356, 106), shelf(a, 500, 112, skip=(184, 217)), rect(0, 514, 400, 140, '#0A4A49'), shelf(a, 640, 104))
    a.add(rect(184, 392, 33, 108, '#06302f'))
    b = at(200, 500, rect(-16, -114, 32, 114, BRICK, 2) + rect(-16, -114, 8, 114, '#fff', 2, o=.2) + rect(11, -114, 5, 114, '#4d1505', o=.25) + rect(-16, -102, 32, 3, '#FFE59A') + rect(-16, -14, 32, 3, '#FFE59A') + path('M-9 -46V-66L0 -76L9 -66V-46Z', '#FFE59A') + rect(-3, -56, 6, 10, BRICK) + path('M5 -114V-132L10 -127L15 -132V-114Z', '#FFE59A'))
    a.add(rect(0, 640, 400, 180, a.lin('#E07A50', '#D0603A', '#B94A28')), rect(0, 640, 400, 6, '#F4A07C'), ''.join(line(f'M0 {y}q100 {k} 200 0t200 0', '#A33A1E', 1.4, o=.35) for y, k in ((668, 5), (752, -6), (790, 4))))
    a.add(g('bf-dim', rect(0, 0, 400, 640, a.lin(('#063F3F', 0, 0), ('#063F3F', .4, .3), ('#063F3F', 1, .5)))))
    a.add(g('bf-pull', g('bf-idle', b)))
    T = lambda i, x, y, art: at(x, y, g('bf-up', art, st=f'--i:{i}'))
    a.add(g('bf-open', at(200, 676, boy_book(a, 336))))
    a.add(g('bf-halo', at(200, 520, glow(a, 210, '#FFE59A', .5))))
    a.add(T(5, 88, 654, lighthouse(a, 196)), T(4, 134, 652, house(a, 46, 132, '#F2A48C', TEAL, 'gable')), T(6, 206, 652, clock(a, 44, 214)), T(4, 268, 652, house(a, 52, 150, '#2E9E95', BRICK, 'step', cols=2)), T(5, 318, 654, house(a, 44, 104, '#F4B73B', BRICK, 'dome')))
    a.add(T(2, 108, 672, house(a, 50, 72, BRICK, '#0E5E6F', 'gable', True)), T(3, 164, 670, house(a, 44, 92, '#8CCFC2', '#E8694A', 'gable')), T(2, 244, 670, house(a, 46, 68, '#EFD9A7', '#2F4B7C', 'gable')), T(3, 296, 672, house(a, 48, 78, '#E8694A', '#0E5E6F', 'step', True)))
    for i, x, y, h, c, k in ((0, 62, 684, 48, '#2E9E95', 0), (1, 80, 690, 36, '#8CCFC2', 1), (0, 200, 694, 44, '#2E9E95', 0), (1, 222, 692, 32, '#F4B73B', 0), (1, 136, 692, 34, '#0E5E6F', 1), (0, 338, 686, 50, '#2E9E95', 1), (1, 320, 692, 34, '#F4B73B', 0), (1, 272, 692, 34, '#0E5E6F', 1)): a.add(T(i, x, y, ptree(c, h, k)))
    for i, x, y, art in ((0, 318, 398, balloon_(a, 30)), (1, 66, 396, pcloud(74)), (2, 262, 318, pcloud(60)), (3, 142, 338, pcloud(44))): a.add(at(x, y, g('bf-sky', art, st=f'--i:{i}')))
def bookhouse(a, w, h, c, dk, cols=2, extra=''):   # a giant book standing as a house: spine and cover, page edge, windows and a door
    o = path(f'M{w/2} 0V{-h}l{w*.16} {-w*.1}V{-w*.03}Z', '#F2E8CF') + ''.join(line(f'M{w/2+w*.16*t:.1f} {-w*.1*t:.1f}V{-h-w*.1*t+2:.1f}', '#CBBE9C', 1) for t in (.3, .6)) + path(f'M{-w/2} {-h}l{w*.16} {-w*.1}h{w}l{-w*.16} {w*.1}Z', PAPER) + rect(-w / 2, -h, w, h, c, 3) + rect(-w / 2, -h, w * .13, h, dk, 3) + rect(-w * .33, -h + 10, w * .76, h - 20, 'none', 3, stroke=PAPER, sw=1.6, o=.75)
    ww = w * .19; rows = int((h - 72) / (ww * 1.9))
    for j in range(rows):
        for i in range(cols): o += win(-w * .33 + w * .76 * (i + .5) / cols - ww / 2, -h + 22 + j * ww * 1.9, ww, ww * 1.3, '#FFE59A' if (i + j) % 2 else '#FFF6D2', arch=j == 0)
    return o + path(f'M{w*.05-13} 0V-28A13 13 0 0 1 {w*.05+13} -28V0Z', dk, stroke=PAPER, sw=2) + circ(w * .05 + 7, -18, 1.8, '#FFE59A') + extra
def cover(a):   # Book Street: the houses are books
    a.add(rect(0, 0, 400, 480, a.lin('#8FDAD3', '#D6F3EC')), circ(318, 92, 34, '#FFE59A'), circ(318, 92, 46, '#FFE59A', o=.3))
    a.add(at(74, 98, pcloud(96)), at(246, 70, pcloud(70)), at(168, 118, balloon_(a, 27)))
    for x, h, w, c in ((-6, 190, 60, '#6FC4BB'), (52, 232, 44, '#7ED0C6'), (128, 176, 54, '#6FC4BB'), (196, 226, 40, '#7ED0C6'), (246, 196, 56, '#6FC4BB'), (322, 240, 46, '#7ED0C6'), (374, 186, 50, '#6FC4BB')): a.add(rect(x, 420 - h, w, h, c, 3), rect(x + 6, 432 - h, w - 12, 4, '#fff', o=.4))
    a.add(at(44, 424, bookhouse(a, 92, 214, '#E8694A', '#B23A2A')), at(142, 424, bookhouse(a, 80, 166, MUST, '#C98612')), at(238, 424, bookhouse(a, 88, 238, TEAL, DTEAL)), at(346, 424, bookhouse(a, 90, 186, '#2F4B7C', '#1D3158')))
    a.add(rect(0, 420, 400, 60, a.lin('#E07A50', '#C4512D')), rect(0, 420, 400, 5, '#F4A07C'), bunting(a, 400, 176, 16, 13, (BRICK, MUST, PAPER, '#2E9E95', '#2F4B7C')))
    # a stall with open books, and two trees
    s = rect(-62, -40, 124, 44, '#9A6A43', 3) + ''.join(rect(-62 + i * 15.5, -40, 1.4, 44, '#6B4423', o=.5) for i in range(1, 8)) + rect(-66, -45, 132, 8, '#C08A5C', 2) + rect(-58, -108, 4, 66, '#6B4423') + rect(54, -108, 4, 66, '#6B4423') + ''.join(path(f'M{-70+i*20} -112h20v16a10 10 0 0 1 -20 0Z', PAPER if i % 2 else BRICK) for i in range(7)) + rect(-70, -118, 140, 8, '#A33A1E', 3)
    s += at(-34, -45, spine(a, 11, 30, '#2E9E95', 0)) + at(-22, -45, spine(a, 10, 26, '#F4B73B', 1)) + at(-11, -45, spine(a, 12, 33, '#2F4B7C', 0)) + at(26, -49, book_open(a, 38, PAPER, BRICK)) + ''.join(rect(-50 + k, -51 - i * 6, 14, 5, c, 1) for i, (k, c) in enumerate(((0, '#E8694A'), (1, '#8CCFC2'), (-1, '#F4B73B'))))
    a.add(at(190, 462, s, s=1.12), at(32, 458, ptree('#2E9E95', 74)), at(368, 460, ptree('#F4B73B', 66)), at(338, 466, ptree('#2E9E95', 48, 1)))
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    a = Art(400, 820, 11); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
    a = Art(200, 48); x = 20
    for w, h, c, k in ((13, 32, '#E8694A', 0), (11, 26, '#F4B73B', 2), (15, 36, '#12807C', 1), (10, 29, '#2F4B7C', 0), (14, 33, '#F2A48C', 3), (12, 24, '#0E5E6F', 2)): a.add(at(x + 38, 42, spine(a, w, h, c, k))); x += w + 1
    a.add(at(x + 41, 42, spine(a, 12, 32, '#C4512D', 0), r=0), rect(20, 42, 160, 3.4, INK, 1.7)); a.save(OUT + 'divider.svg')
