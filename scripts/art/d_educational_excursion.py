"""Educational excursion (educational-excursion-001): a class-trip passport lies open; a rubber stamp hops over the map and leaves three ink marks."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/educational-excursion-001/assets/')
RED, BLUE, GRN, NAVY = '#C8332B', '#1F4E9E', '#1E7A55', '#15305F'
def i_fort(c):   # all three icons sit around (0,0), about 56 wide
    m = lambda x, w, y: ''.join(rect(x + i * w / 3 + .6, y - 5, w / 3 - 2.2, 6, c, 1) for i in range(3))
    return path('M-30 22V-6H-14V2H14V-6H30V22H9V12A9 9 0 0 0 -9 12V22Z', c) + m(-31, 19, -7) + m(13, 19, -7) + m(-11, 22, 0) + line('M0 -4V-26', c, 2) + path('M1 -26L16 -21L1 -15Z', c) + rect(-24, 4, 4, 8, '#fff', 2) + rect(20, 4, 4, 8, '#fff', 2)
def i_dome(c):
    return path('M-24 8A24 24 0 0 1 24 8Z', c) + rect(-27, 11, 54, 12, c, 2) + path('M4 -14L18 -30L25 -24L13 -8Z', c) + line('M-3 8L8 -13', '#fff', 2.4) + rect(-5, 14, 10, 9, '#fff', 1) + ''.join(at(x, y, star5(r, c)) for x, y, r in ((-22, -22, 5), (-6, -29, 3.4), (32, -10, 4)))
def i_museum(c):
    return path('M-30 -8L0 -26L30 -8Z', c) + rect(-28, -5, 56, 5, c) + ''.join(rect(x, 2, 6, 15, c) for x in (-25, -11.5, 5.5, 19)) + rect(-31, 19, 62, 5, c, 1) + circ(0, -14, 3.4, '#fff')
def mark(kind, c, r=46):   # an ink impression
    if kind == 0: o = circ(0, 0, r, 'none', stroke=c, sw=3.4) + circ(0, 0, r - 7, 'none', stroke=c, sw=1.4) + at(0, -2, i_fort(c)) + ''.join(at(*pt(r - 14, d), star5(3, c)) for d in (60, 90, 120))
    elif kind == 1: o = path('M' + 'L'.join('%.1f %.1f' % pt(r * 1.08, i * 60) for i in range(6)) + 'Z', 'none', stroke=c, sw=3.4, join='round') + path('M' + 'L'.join('%.1f %.1f' % pt(r * .92, i * 60) for i in range(6)) + 'Z', 'none', stroke=c, sw=1.3) + at(0, 4, i_dome(c), s=.94)
    else: o = rect(-r * 1.12, -r * .86, r * 2.24, r * 1.72, 'none', 8, stroke=c, sw=3.4) + rect(-r, -r * .74, r * 2, r * 1.48, 'none', 4, stroke=c, sw=1.3, dash='5 3') + at(0, 1, i_museum(c), s=1.08)
    return o
def waves(c, w=70): return ''.join(line(f'M0 {i*8}q{w/8} -7 {w/4} 0t{w/4} 0t{w/4} 0t{w/4} 0', c, 2) for i in range(4))
def tool(a):   # wooden rubber stamp, its rubber sits on (0,0)
    w = a.lin('#8A4A22', '#D9935A', '#F0B982', '#B26A35', '#7A3F1B', a=0)
    return rect(-37, -9, 74, 9, '#C8332B', 2) + rect(-41, -27, 82, 19, w, 4) + rect(-41, -27, 82, 4, '#fff', 2, o=.3) + path('M-12 -27C-10 -48 -19 -56 -19 -72A19 21 0 0 1 19 -72C19 -56 10 -48 12 -27Z', w) + ell(-6, -78, 6, 8, '#fff', o=.42) + line('M-12 -33H12', '#6B3415', 2, o=.5)
def tree_(a, h, c=('#4FA66B', '#2F7F50')): return a.sym(ell(0, 0, h * .3, h * .07, '#1d4a35', o=.18) + rect(-h * .04, -h * .4, h * .08, h * .4, '#7B5230', 1) + ell(0, -h * .62, h * .28, h * .38, c[0]) + path(f'M0 {-h}A{h*.28} {h*.38} 0 0 1 0 {-h*.24}Z', c[1], o=.7))
def bus(a, w=70):   # side view, wheels on (0,0), facing right
    h = w * .46; b = a.lin('#FFFFFF', '#E3EAF2')
    o = ell(0, 1, w * .52, w * .05, '#12325a', o=.25) + rect(-w * .5, -h - w * .08, w, h, b, w * .08) + path(f'M{-w*.5} {-w*.28}H{w*.5}V{-w*.14}Q{w*.5} {-w*.08} {w*.44} {-w*.08}H{-w*.44}Q{-w*.5} {-w*.08} {-w*.5} {-w*.14}Z', RED)
    o += ''.join(rect(-w * .44 + i * w * .165, -w * .47, w * .14, w * .15, '#2F6E9E', w * .02) + circ(-w * .37 + i * w * .165, -w * .36, w * .042, k) + path(f'M{-w*(.42-.165*i)} {-w*.37}a{w*.05} {w*.05} 0 0 1 {w*.1} 0Z', '#3a2418') for i, k in enumerate(('#C98A5E', '#A96A42', '#D9A06F', '#B67A4E')))
    o += rect(w * .24, -w * .47, w * .2, w * .19, '#BFE3F5', w * .03) + rect(w * .46, -w * .2, w * .05, w * .05, '#FFD54A', 2) + line(f'M{-w*.5} {-w*.28}H{w*.5}', '#fff', w * .015)
    return o + ''.join(circ(x * w, -w * .07, w * .085, '#22303f') + circ(x * w, -w * .07, w * .04, '#D8E0E8') for x in (-.28, .28))
ROUTE = 'M66 672C92 646 120 640 172 628C262 608 340 590 318 548C296 508 180 536 104 498C20 456 40 372 128 356C190 346 206 392 280 396'
def rosette(c, n=18, r=70): return ''.join(ell(0, 0, r, r * .34, 'none', stroke=c, sw=.8, t=f'rotate({i*180/n:.0f})') for i in range(n))
def desk(a, H=820, W=400):   # khaki rucksack canvas
    a.add(rect(0, 0, W, H, a.lin('#CDBB78', '#B7A25A')), rect(0, 0, W, H, a.tile(6, 6, line('M0 0L6 6', '#fff', .7, o=.22) + line('M6 0L0 6', '#6d5d25', .7, o=.18))))
def scene(a):
    desk(a)
    a.add(rect(0, 0, 14, 820, '#8D7A3B', o=.35), line('M7 0V820M393 0V820', '#FFF3C2', 1.6, dash='9 7', o=.9))
    a.add(rect(20, 44, 366, 678, '#3b3210', 16, o=.28), rect(16, 34, 368, 678, a.lin('#1D3F77', '#15305F'), 16))
    pg = a.lin('#FDFEFB', '#EEF4F2'); a.add(rect(24, 42, 352, 254, pg, 9), rect(24, 296, 352, 408, '#DDF0D6', 9))
    # name page: guilloche, machine line
    cp = a.clip(rect(24, 42, 352, 254, '#fff', 9))
    a.add(f'<g clip-path="{cp}">' + at(200, 168, rosette('#8FB8DE', 22, 190), ) .replace('<g ', '<g opacity=".34" ', 1) + rect(24, 42, 352, 8, a.lin(RED, RED), 0) + '</g>')
    a.add(''.join(f'<text x="200" y="{y}" text-anchor="middle" font-family="Courier New,Courier,monospace" font-weight="700" font-size="13.5" textLength="318" fill="#40628F">{t}</text>' for y, t in ((262, 'P&lt;TRIP&lt;&lt;CLASS&lt;EXCURSION&lt;&lt;&lt;&lt;&lt;&lt;'), (279, '1&lt;2&lt;3&lt;&lt;SEE&lt;ASK&lt;SKETCH&lt;&lt;&lt;&lt;&lt;'))))
    # map page
    m = a.clip(rect(24, 300, 352, 404, '#fff', 9)); o = ''
    o += path('M24 300H376V360C330 330 290 352 240 330S120 316 24 350Z', '#C9E6C0') + path('M240 704C250 660 300 640 376 650V704Z', '#C9E6C0')
    o += path('M376 420C340 412 316 436 322 466C328 494 356 496 376 508Z', '#8FD0EA') + path('M24 560C70 548 96 566 150 566C200 566 236 582 230 600C224 622 150 588 100 594C66 598 44 606 24 604Z', '#8FD0EA') + line('M40 580q8 -5 16 0t16 0M150 580q8 -5 16 0t16 0M340 452q7 -5 14 0t14 0', '#fff', 1.8)
    for x, y, r in ((228, 470, 40), (228, 470, 28), (228, 470, 15)): o += ell(x, y, r * 1.5, r * .7, 'none', stroke='#8EBF8A', sw=1.2, dash='4 3')
    o += path('M176 474L206 432L222 452L240 424L276 474Z', '#A9C46F') + path('M206 432L214 444L204 452L196 446ZM240 424L250 440L240 448L230 440Z', '#fff') + path('M240 424L276 474H246Z', '#7FA04B', o=.7)
    o += line(ROUTE, '#fff', 13) + line(ROUTE, '#E7B93A', 9) + line(ROUTE, '#fff', 1.8, dash='8 7')
    for x, y, h in ((40, 452, 30), (52, 462, 26), (356, 578, 30), (340, 586, 24), (362, 390, 28), (196, 318, 24), (214, 322, 28), (250, 676, 26), (52, 540, 26), (140, 420, 26), (154, 426, 22), (36, 330, 26)): o += at(x, y, tree_(a, h))
    o += at(66, 678, circ(0, -6, 20, '#fff') + path('M-13 4V-8L0 -18L13 -8V4Z', RED) + rect(-4, -5, 8, 9, '#fff') + line('M0 -18V-27', NAVY, 1.6) + path('M0 -27L9 -24L0 -21Z', '#E7B93A'))
    # empty places waiting for a stamp
    for i, (x, y) in enumerate(((172, 628), (104, 498), (282, 392))): o += circ(x, y, 42, '#fff', o=.96) + circ(x, y, 42, 'none', stroke='#7D93B5', sw=1.8, dash='5 5') + f'<text x="{x}" y="{y+10}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="28" fill="#A9BAD2">{i+1}</text>'
    a.add(f'<g clip-path="{m}">{o}</g>', rect(24, 290, 352, 12, a.lin(('#0c2347', 0, 0), ('#0c2347', .5, .3), ('#0c2347', 1, 0))), line('M36 296H364', '#9FB4CF', 1.6, dash='7 6'))
    # compass and pencil on the page edge
    a.add(at(344, 676, ell(3, 5, 34, 34, '#1d3a2c', o=.2) + circ(0, 0, 33, '#22457f') + circ(0, 0, 27, '#fff') + ''.join(line('M0 -24V-20', NAVY, 1.8, t=f'rotate({i*45})') for i in range(8)) + g('xs-needle', path('M0 -20L5 0L0 20L-5 0Z', '#C9D3E2') + path('M0 -20L5 0H-5Z', RED)) + circ(0, 0, 3, NAVY)))
    a.add(at(20, 800, pencil(a, 150, (BLUE, '#163a78')), r=76))
    a.add(g('xs-bus', at(100, 660, bus(a, 62))))
    for i, (x, y, c, r) in enumerate(((172, 628, RED, -9), (104, 498, BLUE, 8), (282, 392, GRN, -6))): a.add(at(x, y, g(f'xs-mk xs-m{i}', at(0, 0, (circ(0, 0, 44, '#fff') if i != 2 else rect(-49, -37, 98, 74, '#fff', 7)) + mark(i, c, 45), r=r))))
    a.add(g('xs-sh', ell(172, 640, 40, 9, '#1b2c22', o=.28)), g('xs-tool', at(172, 606, g('xs-bob', tool(a)), s=1.24)))
def cover(a):   # the journal came alive: the road, the coach, the fort on its hill, stamps in the sky
    a.add(rect(0, 0, 400, 480, a.lin('#BFE4F7', ('#E6F5FB', .55), '#F5F9F2')))
    a.add(at(76, 108, mark(1, BLUE, 40), r=-12).replace('<g ', '<g opacity=".85" ', 1), at(326, 96, mark(2, GRN, 38), r=9).replace('<g ', '<g opacity=".85" ', 1), at(210, 62, waves(RED, 74), r=-6))
    a.add(path('M0 330Q90 262 170 300T400 270V480H0Z', '#A7D59C'), path('M110 350L166 233Q256 224 346 233L410 350Z', a.lin('#D9B46A', '#B98D43')), path('M110 350L166 233L196 270L176 300L194 350Z', '#EBCB87'))
    w = a.lin('#E98B5F', '#C95F3E'); L = '#F6B48C'
    o = rect(-74, -56, 148, 56, w) + ''.join(rect(-74 + i * 13.5, -63, 9, 9, w, 2) for i in range(11))
    for x in (-82, 82): o += rect(x - 17, -88, 34, 88, w) + rect(x - 17, -88, 10, 88, L, o=.6) + ''.join(rect(x - 20 + i * 14, -98, 11, 12, w, 2) for i in range(3)) + rect(x - 20, -88, 40, 5, L) + rect(x - 4, -66, 8, 16, '#7E2F22', 4)
    o += rect(-24, -78, 48, 78, w) + path('M-24 -78Q0 -108 24 -78Z', L) + line('M0 -92V-122', NAVY, 2) + path('M0 -122L24 -114L0 -106Z', RED) + path('M-14 0V-30Q-14 -48 0 -54Q14 -48 14 -30V0Z', '#7E2F22') + ''.join(rect(x, -40, 7, 14, '#7E2F22', 3.5) for x in (-56, -40, 33, 49))
    a.add(at(256, 236, o, s=.9))
    a.add(path('M0 372Q130 312 250 346T400 330V480H0Z', '#7CC08A'))
    # museum, left
    a.add(at(74, 352, rect(-46, -6, 92, 8, '#E2E8EE') + rect(-40, -44, 80, 40, '#fff') + ''.join(rect(x, -42, 8, 38, '#C9D6E4', 2) for x in (-36, -18, 10, 28)) + rect(-44, -52, 88, 9, '#DCE5EE') + path('M-46 -52L0 -78L46 -52Z', '#fff') + path('M-30 -55L0 -71L30 -55Z', BLUE) + rect(-5, -30, 11, 26, NAVY, 2)))
    for x, y, h in ((18, 362, 60), (134, 352, 46), (152, 356, 38), (386, 352, 66), (362, 350, 48)): a.add(at(x, y, tree_(a, h)))
    a.add(path('M-10 440C90 380 250 432 410 372V418C260 476 110 424 -10 480Z', '#5F6E80'), line('M-10 460C100 400 255 452 410 396', '#fff', 2.6, dash='16 12'))
    a.add(at(206, 432, bus(a, 128), r=1))
    a.add(rect(0, 400, 400, 80, a.lin(('#F5F9F2', 0, 0), ('#F5F9F2', .9, 1))))
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
    a = Art(240, 44); a.add(line('M8 30C40 6 70 44 104 26S170 8 200 26', '#1F4E9E', 2.4, dash='7 6'), at(222, 22, mark(0, RED, 46), s=.38, r=-8), circ(8, 30, 5, '#1E7A55')); a.save(OUT + 'divider.svg')
