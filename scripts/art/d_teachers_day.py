"""Teachers' Day (teachers-day-001): a green chalkboard. A tap sends the duster across the lesson, then the chalk draws flowers growing out of an open book."""
import os, re, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
T = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/teachers-day-001/'); OUT = T + 'assets/'
W_, Y_, P_, B_, G_, O_ = '#F7F5EC', '#FFE07A', '#FF9DB9', '#9AD8F7', '#9FE3A0', '#FFB778'; BD = ('#2A7558', '#1D5D45')
def ck(d, c=W_, w=3.2): return line(d, c, w, o=.93) + line(d, c, w * 2, o=.13)   # a chalk line with its dust
def rub(a, d, c, bx, gap=5, ang=-40, o=.5):   # flat of the chalk, inside a shape
    x, y, w, h = bx; L = math.hypot(w, h) / 2 + 3; r = a.rng; p = 'M' + 'L'.join(f'{(1 if i%2 else -1)*L:.0f} {-L+i*gap+r.uniform(-1,1):.1f}' for i in range(int(2*L/gap)+1))
    return f'<g clip-path="{a.clip(path(d))}" opacity="{o}">{at(x+w/2, y+h/2, line(p, c, gap*.62), r=ang)}</g>'
def grain(a, c): r = random.Random(4); return a.tile(90, 90, ''.join(line(f'M{r.uniform(0,90):.0f} {r.uniform(0,90):.0f}l{r.uniform(-2,2):.1f} {r.uniform(-2,2):.1f}', c, r.choice((.7, 1, 1.4)), o=.8) for _ in range(330)))
def wood(a, ang=90): return a.lin('#E9B270', '#CE8D49', '#A86A30', a=ang)
# ── flowers: lists of strokes, drawn one after another. Each is centred on (0,0). ──
def pet(l, w): return f'M0 0C{-w} {-l*.3} {-w*.85} {-l*.9} 0 {-l}C{w*.85} {-l*.9} {w} {-l*.3} 0 0Z'
def daisy(a, c, n=8, l=36, w=11, mid=Y_, r0=8):
    one = a.sym(at(0, -r0, rub(a, pet(l, w), c, (-w, -l, 2*w, l), 4.6, 20) + ck(pet(l, w), c, 2.6)))
    return [at(0, 0, one, r=i * 360 / n) for i in range(n)] + [circ(0, 0, r0 + 1, mid, o=.85) + ck(f'M{-r0-1} 0A{r0+1} {r0+1} 0 1 1 {-r0-1} .1', mid, 2.4)]
def gulab(a, c, r=30):   # rose: a spiral inside cupped petals
    s = 'M' + 'L'.join('%.1f %.1f' % pt(1.5 + r * .52 * i / 26, i * 32 - 60) for i in range(27)); o = [ck(s, c, 2.8)]
    for i in range(5): d = f'M{-r*.52} {-r*.42}C{-r*.72} {-r*1.12} {r*.72} {-r*1.12} {r*.52} {-r*.42}'; o.append(at(0, 0, rub(a, d + 'Z', c, (-r*.7, -r, r*1.4, r*.6), 4.4, 10, .45) + ck(d, c, 2.8), r=i * 72 + 20))
    return o
def genda(a, c, r=30):   # marigold: three frilled rings
    def ringd(q, n): return 'M' + '%.1f %.1f' % pt(q, 0) + ''.join('A%.1f %.1f 0 0 1 %.1f %.1f' % (q*3.3/n, q*3.3/n, *pt(q, (i+1)*360/n)) for i in range(n))
    return [ck(ringd(r * .34, 6), c, 2.6), ck(ringd(r * .66, 10), c, 2.6), rub(a, f'M{-r} 0A{r} {r} 0 1 1 {-r} .1Z', c, (-r, -r, 2*r, 2*r), 5) + ck(ringd(r, 14), c, 2.8)]
def tulip(a, c, l=46):
    side = f'M0 0C{-l*.62} {-l*.1} {-l*.52} {-l*.75} {-l*.42} {-l}Q{-l*.12} {-l*.86} 0 {-l*.62}'; m = f'M0 0C{-l*.34} {-l*.3} {-l*.24} {-l*.8} 0 {-l*1.06}C{l*.24} {-l*.8} {l*.34} {-l*.3} 0 0Z'
    return [rub(a, side + 'Z', c, (-l*.6, -l, l*.6, l), 4.6, 60) + ck(side, c, 2.8), at(0, 0, rub(a, side + 'Z', c, (-l*.6, -l, l*.6, l), 4.6, 60) + ck(side, c, 2.8), sx=-1), rub(a, m, c, (-l*.3, -l, l*.6, l), 4.6, 70) + ck(m, c, 2.8)]
def lf(a, l=30): d = f'M0 0C{l*.2} {-l*.5} {l*.8} {-l*.55} {l} {-l*.3}C{l*.75} {l*.05} {l*.3} {l*.15} 0 0Z'; return a.sym(rub(a, d, G_, (0, -l*.5, l, l*.6), 4.4, 30) + ck(d, G_, 2.4) + ck(f'M2 -1L{l*.8} {-l*.26}', G_, 1.4))
def book(a, w=210):   # chalk book; the fold is at (0,0)
    L = f'M0 0C{-w*.14} {-w*.1} {-w*.36} {-w*.09} {-w*.5} {-w*.03}V{-w*.25}C{-w*.36} {-w*.31} {-w*.14} {-w*.32} 0 {-w*.22}Z'
    one = [ck(L, W_, 3.2), ck(f'M0 {w*.045}C{-w*.14} {-w*.055} {-w*.38} {-w*.045} {-w*.53} {w*.012}V{-w*.2}', W_, 2.4), ''.join(ck(f'M{-w*.07} {-w*(.2-.045*i)}C{-w*.18} {-w*(.262-.045*i)} {-w*.34} {-w*(.25-.045*i)} {-w*.43} {-w*(.225-.045*i)}', B_, 1.6) for i in range(4))]
    return one + [at(0, 0, x, sx=-1) for x in one]
def stem(x0, y0, x1, y1, n=7, bend=.25):   # pieces of a curve from the book up to the flower
    cx, cy = x0 + (x1 - x0) * bend, y0 + (y1 - y0) * .62; q = lambda t: ((1-t)**2*x0 + 2*t*(1-t)*cx + t*t*x1, (1-t)**2*y0 + 2*t*(1-t)*cy + t*t*y1)
    return [(ck(f'M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (*q(i/n), *[2*q((i+.5)/n)[m] - .5*q(i/n)[m] - .5*q((i+1)/n)[m] for m in (0, 1)], *q((i+1)/n)), G_, 3.2), q((i+1)/n)) for i in range(n)], q
def bunch(a, bx=200, by=606, s=1):   # -> [(svg, (x, y) of the chalk)] in drawing order
    out = [(at(bx, by, p), (bx + dx, by - 34)) for p, dx in zip(book(a, 218), (-60, -100, -50, 60, 100, 50))]; top = by - 48
    FL = [(74, 414, tulip(a, P_, 48), .7, -14), (134, 300, daisy(a, W_, 8, 33, 11), .5, 0), (202, 372, genda(a, O_, 33), .5, 0), (268, 286, gulab(a, P_, 32), .5, 0), (330, 404, daisy(a, B_, 7, 28, 11), .7, 0)]
    for k, (x, y, fl, b, rot) in enumerate(FL):
        st, q = stem(bx + (x - bx) * .16, top + 4 + abs(x - bx) * .03, x, y, 6, .3); out += st
        for t, sx in (((.42, -1), (.62, 1)) if k % 2 else ((.5, 1),)): out.append((at(*q(t), lf(a, 30), sx=sx, r=-18 * sx), q(t)))
        out += [(at(x, y, p, r=rot), (x + 14 * math.cos(i * 1.6), y + 14 * math.sin(i * 1.6))) for i, p in enumerate(fl)]
    return out
def tx(x, y, t, s=22, c=W_, rot=0, f='Cabin Sketch,Kalam,cursive', an='middle'): return f'<text x="{x}" y="{y}" font-family="{f}" font-weight="700" font-size="{s}" fill="{c}" text-anchor="{an}"' + (f' transform="rotate({rot} {x} {y})"' if rot else '') + f'>{t}</text>'
def lesson(a):   # what was on the board: shapes and sums; column by column so that the duster can wipe it
    L = [[tx(76, 262, '12 × 12', 25), tx(76, 290, '= 144', 25, Y_), ck('M50 392L50 324L128 392Z', B_), ck('M50 380h12v12', B_, 2), tx(38, 364, 'a', 19), tx(86, 412, 'b', 19), tx(100, 352, 'c', 19)],
         [tx(196, 262, 'अ आ इ ई', 27, P_, 0, 'Tiro Devanagari Hindi,Noto Serif Devanagari,serif'), tx(180, 446, 'a² + b² = c²', 23, Y_), ck('M176 470Q204 477 230 468', Y_, 2)],
         [circ(306, 340, 13, Y_, o=.8), ck('M262 340a44 17 0 1 1 88 0a44 17 0 1 1 -88 0', W_, 2), ck('M236 340a70 32 0 1 1 140 0a70 32 0 1 1 -140 0', W_, 2), circ(264, 335, 6, B_), circ(362, 359, 8, O_), tx(312, 262, 'sun, earth', 19, W_)],
         [ck('M52 572V484M46 572H156', W_), ck('M52 566Q86 562 100 528T150 492', P_), ck('M52 572m16 -4v8m22 -8v8m22 -8v8m22 -8v8', W_, 2)], [ck('M196 578V528M196 540q-22 -4 -24 -22q22 0 24 22q2 -26 26 -28q0 26 -26 28', G_, 2.8), ck('M170 580H224', O_, 2.4)],
         [tx(306, 506, '7 + 5 = 12', 24), tx(306, 540, '9 × 3 = 27', 24), tx(306, 574, '40 ÷ 8 = 5', 24, B_)]]
    return [g(f'les l{i}', *x) for i, x in enumerate(L)]
def stick(): return at(0, 0, path('M0 0L5 -9L46 -60L37 -68L-6 -14Z', '#FFFFFF') + path('M0 0L5 -9L46 -60L42 -64L-1 -10Z', '#D7DCD2') + ell(41.5, -64, 6, 5, '#EDEFE8', t='rotate(-50 41.5 -64)'))
def duster(a): return ell(0, 16, 52, 6, '#0F2F24', o=.35) + rect(-48, -4, 96, 19, '#4A4F63', 3) + rect(-48, 8, 96, 7, '#D9DDE6', 2) + rect(-52, -24, 104, 22, wood(a), 6) + rect(-46, -21, 92, 4, '#F6CF97', 2, o=.7)
def stub(c, l=26): return rect(-l/2, -4, l, 8, c, 3) + rect(-l/2, -4, l, 3, '#fff', 2, o=.45)
def board(a, x, y, w, h, fr=22, ledge=True):
    o = rect(x - fr, y - fr, w + 2*fr, h + 2*fr, wood(a, 60)) + rect(x - fr, y - fr, w + 2*fr, 3, '#FFD9A3', o=.7) + rect(x - 4, y - 4, w + 8, h + 8, '#7A481C') + rect(x, y, w, h, a.lin(*BD))
    r = random.Random(9); o += ''.join(line(f'M{x+r.uniform(0,w*.7):.0f} {y+r.uniform(20,h-20):.0f}q{r.uniform(40,90):.0f} {r.uniform(-26,-8):.0f} {r.uniform(100,170):.0f} {r.uniform(-8,8):.0f}', '#fff', r.uniform(16, 34), o=.035) for _ in range(int(w * h / 15000)))
    return o + rect(x, y, w, 12, a.lin(('#0B2C20', 0, .4), ('#0B2C20', 1, 0)))
def specs(): return line('M-38 0C-52 -12 -50 -30 -30 -34M38 0C52 -12 50 -30 30 -34', '#2A2A3A', 2.6) + ''.join(ell(x, 2, 18, 13, '#CFEBFA', stroke='#2A2A3A', sw=3, fo=.6) for x in (-21, 21)) + line('M-4 0Q0 -5 4 0', '#2A2A3A', 3)
def notebooks(a):
    o = ''; 
    for i, (c, w) in enumerate((('#E4574A', 116), ('#F4B52F', 104), ('#3D8FD6', 110), ('#6BBE63', 96))): y = -i * 16; o += rect(-w/2 + (i % 2) * 5, y - 15, w, 15, c, 3) + rect(-w/2 + (i % 2) * 5 + 4, y - 11.5, w - 4, 8, '#FFFDF6') + rect(-w/2 + (i % 2) * 5, y - 15, w, 3.6, '#fff', 2, o=.35)
    return ell(0, 2, 66, 6, '#5A2F10', o=.35) + o
def penpot(a):
    o = at(-19, -92, pencil(a, 74), r=171) + at(3, -100, pencil(a, 78, ('#E4574A', '#A8322A')), r=181) + at(22, -88, pencil(a, 74, ('#3D8FD6', '#1F5F9A')), r=192)
    return ell(0, 1, 30, 5, '#5A2F10', o=.35) + o + path('M-23 -48H23L20 0H-20Z', a.lin('#FFFFFF', '#F4F7FA', '#C5D0DB', a=0)) + path('M-22.3 -36H22.3L21.6 -24H-21.6Z', '#E4574A')
def gong(a): m = a.rad('#FCE28A', '#C98B22', cx=.35, cy=.3, r=.8); return line('M0 -30V-12', '#7A481C', 3) + circ(0, 14, 28, m, stroke='#8A5A12', sw=2) + circ(0, 14, 19, 'none', stroke='#8A5A12', sw=1, so=.6)
def desk(a, y): return rect(0, y, 400, 830 - y, a.lin('#F0B878', '#D48F4C')) + rect(0, y, 400, 4, '#FFE0B0') + ''.join(line(f'M{x} {y+q}q60 -5 {w} 0', '#B06F33', 1.4, o=.4) for x, q, w in ((10, 36, 150), (200, 50, 170), (60, 84, 200), (250, 104, 130), (0, 124, 110)))
def css(b):
    n = len(b); t0, ms = 1300, 2500; k = [(p, x, y) for i, (_, (x, y)) in enumerate(b) for p in [i / (n - 1)]]
    body = ''.join(f'{100*p:.1f}%{{transform:translate({x-296:.0f}px,{y-637:.0f}px) rotate({-40 if i%2 else -50}deg)}}' for i, (p, x, y) in enumerate(k)); d = ms / (n - 1)
    t = open(T + 'theme.css', encoding='utf-8').read(); c = f'/*chalk*/.sc.s-go .ck{{opacity:1;transition:opacity .1s calc({t0}ms + var(--i)*{d:.1f}ms)}}@keyframes tdChalk{{{body}}}.sc.s-go .stick{{animation:tdOut .4s {t0-400}ms ease-in-out forwards,tdChalk {ms}ms {t0}ms linear forwards,tdBack .6s {t0+ms+60}ms ease-in-out forwards}}@keyframes tdOut{{to{{transform:translate({k[0][1]-296:.0f}px,{k[0][2]-637:.0f}px) rotate(-50deg)}}}}@keyframes tdBack{{from{{transform:translate({k[-1][1]-296:.0f}px,{k[-1][2]-637:.0f}px) rotate(-45deg)}}to{{transform:none}}}}/*end*/'
    open(T + 'theme.css', 'w', encoding='utf-8').write(re.sub(r'/\*chalk\*/.*?/\*end\*/', lambda m: c, t, flags=re.S))
def scene(a):
    a.add(rect(0, 0, 400, 820, '#F7EBD2'), board(a, 30, 34, 340, 602, 24), *lesson(a)); b = bunch(a); css(b)
    a.add(*(f'<g class="ck" style="--i:{i}">{s}</g>' for i, (s, _) in enumerate(b)))
    a.add(g('thx', tx(72, 494, 'Thank', 23, Y_, -8), tx(76, 518, 'you', 23, Y_, -8), tx(332, 508, 'धन्यवाद', 23, Y_, 6, 'Tiro Devanagari Hindi,Noto Serif Devanagari,serif')))
    a.add(rect(30, 34, 340, 602, grain(a, '#22654C'), o=.85))
    a.add(rect(0, 636, 400, 9, '#FFD9A3'), rect(0, 645, 400, 15, wood(a)), rect(0, 660, 400, 14, a.lin(('#5A2F10', 0, .35), ('#5A2F10', 1, 0))), at(196, 632, stub(P_)), at(230, 632, stub(Y_, 20)), at(262, 632, stub(B_, 24)))
    a.add(g('dust', at(82, 621, duster(a))), g('stick', at(296, 639, stick(), s=.8, r=52)))
    a.add(desk(a, 704), at(80, 736, notebooks(a)), at(330, 734, penpot(a), s=1.15), at(206, 716, ell(0, 12, 46, 4, '#5A2F10', o=.3) + specs(), s=.9))
def flowers(a, L): return ''.join(at(x, y, ''.join(f), s=s, r=r) for x, y, f, s, r in L)
def st(a, x0, y0, x1, y1, lv=(.5,)): p, q = stem(x0, y0, x1, y1, 6, .2); return ''.join(s for s, _ in p) + ''.join(at(*q(t), lf(a, 34), sx=(-1 if i % 2 else 1)) for i, t in enumerate(lv))
def cover(a, W=400, H=820):
    big = W > 1000; f = 26 if big else 15; k = 1.75 if big else 1; a.add(board(a, f, f, W - 2*f, H - 2*f - 14, f))
    fl = [daisy(a, W_, 8, 33, 11), gulab(a, P_, 32), genda(a, O_, 33), daisy(a, B_, 7, 28, 11), tulip(a, Y_, 46)]
    P = ([(150, 520, 0, 0), (300, 640, 1, 0), (90, 720, 2, 0), (430, 730, 3, 0), (1290, 520, 1, 0), (1140, 640, 0, 0), (1350, 720, 3, 0), (1010, 730, 2, 0), (230, 300, 4, -8), (1220, 310, 4, 8)] if big else
         [(62, 640, 0, 0), (134, 706, 1, 0), (342, 640, 1, 0), (268, 708, 2, 0), (202, 742, 3, 0)])
    for i, (x, y, j, r) in enumerate(P): a.add(st(a, x + (W/2 - x) * .12, H - 34, x, y, (.35, .62) if i % 3 else (.45,)))
    a.add(flowers(a, [(x, y, fl[j], k * (1 if big else .92), r) for x, y, j, r in P]))
    if big: a.add(at(170, 150, ck('M-60 34L-60 -46L40 34Z', B_, 4) + ck('M-60 20h14v14', B_, 3)), at(1270, 150, circ(0, 0, 18, Y_, o=.8) + ck('M-90 0a90 38 0 1 1 180 0a90 38 0 1 1 -180 0', W_, 3) + circ(66, 26, 10, O_)), at(420, 420, ck('M-14 0H14M0 -14V14', Y_, 5)), at(1040, 440, ck('M-12 -12L12 12M12 -12L-12 12', P_, 5)))
    else: a.add(at(62, 88, ck('M-26 18L-26 -26L24 18Z', B_, 2.8) + ck('M-26 9h9v9', B_, 2)), at(334, 84, circ(0, 0, 9, Y_, o=.8) + ck('M-36 0a36 15 0 1 1 72 0a36 15 0 1 1 -72 0', W_, 2) + circ(26, 11, 5, O_)), at(200, 74, ck('M-10 0H10M0 -10V10', Y_, 3.4)), at(46, 380, ck('M-7 -7L7 7M7 -7L-7 7', P_, 3)), at(356, 380, ck('M-8 -4H8M-8 5H8', G_, 3)))
    a.add(rect(f, f, W - 2*f, H - 2*f - 14, grain(a, '#22654C'), o=.85), rect(0, H - f - 14, W, 6, '#FFD9A3'), rect(0, H - f - 8, W, f + 8, wood(a)), at(W * .2, H - f - 18, stub(P_, 30)), at(W * .28, H - f - 18, stub(Y_, 22)), at(W * .76, H - f - 30, duster(a), s=.62 if not big else 1.1))
if __name__ == '__main__':
    for n, f, w, h in (('scene', scene, 400, 820), ('cover', cover, 400, 820), ('wide', lambda a: cover(a, 1440, 900), 1440, 900)):
        a = Art(w, h); f(a); a.save(OUT + n + '.svg')
        if n != 'scene': p = OUT + n + '.svg'; t = open(p).read().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); open(p, 'w').write(t)
    a = Art(240, 44); a.add(line('M14 30Q60 20 96 28M144 28Q180 20 226 30', '#17604A', 3), *(at(x, 22, circ(0, 0, 15, c, o=.9) + ring(8, 5, petal(11, 4, '#fff', o=.9)) + circ(0, 0, 4, '#FFD24A'), s=s) for x, c, s in ((120, '#E0476F', 1.2), (90, '#2C86C4', .8), (150, '#E07A1F', .8)))); a.save(OUT + 'divider.svg')
