"""Father's Day (fathers-day-001): his denim shirt pocket; pen, glasses and scooter key go in, and a child's drawing comes out."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/fathers-day-001/assets/')
ST = '#F0A24A'   # orange topstitch
def stitch(d, c=ST, w=1.9): return path(d, 'none', stroke='#16293F', sw=w, dash='7 4.5', o=.45, t='translate(.8 1.4)') + path(d, 'none', stroke=c, sw=w, dash='7 4.5', cap='round')
def denim(a): return a.tile(7, 7, line('M-1 8L8 -1M-1 1L1 -1M6 8L8 6', '#8FB0CE', 1.1, o=.34) + line('M2 8L8 2', '#1D3654', .8, o=.3))
def pen(a, l=120):   # upright, nib down, clip near the top, centre (0,0)
    m = a.lin('#2A2A33', '#6D7282', '#1A1A22', a=0); b = a.lin('#8E5C1E', '#FFE2A0', '#B07A2C', a=0); h = l / 2
    return path(f'M-5 {h-18}L0 {h}L5 {h-18}Z', b) + rect(-6.5, -h + 8, 13, l - 26, m, 3) + rect(-6.5, -2, 13, 5, b) + rect(-6.5, -h, 13, 12, m, 5) + rect(-7, -h + 10, 14, 3.4, b) + path(f'M2 {-h+11}H10V{-h+48}Q7.5 {-h+53} 5.5 {-h+48}V{-h+17}H2Z', b) + line(f'M-3 {-h+18}V{h-24}', '#fff', 1.2, o=.45)
def specs(a, s=1):   # folded glasses, front view
    f = '#4B2A18'; hi = '#B37A4A'; o = line('M-46 -8L-40 16H42L46 -8', '#6B3E22', 4)
    for x in (-1, 1): o += path(f'M{x*8} -14Q{x*28} -22 {x*47} -13Q{x*52} 8 {x*38} 17Q{x*24} 23 {x*13} 13Q{x*6} 2 {x*8} -14Z', a.lin(('#DDEFF6', 0, .85), ('#8FB4C8', 1, .6)), stroke=f, sw=5, join='round') + line(f'M{x*28-9} 6L{x*28+3} -11', '#fff', 3, o=.75)
    return at(0, 0, o + line('M-9 -8Q0 -16 9 -8', f, 5) + line('M-44 -15Q-28 -21 -12 -16M44 -15Q28 -21 12 -16', hi, 1.4), s=s)
def fob(a):   # leather tag on a ring
    return at(0, 0, path('M-13 6Q0 -4 13 6L15 44Q0 56 -15 44Z', a.lin('#C98548', '#8E4F22')) + stitch('M-9 10Q0 2 9 10L11 41Q0 50 -11 41Z', '#F6DDB4', 1.2) + circ(0, 12, 3.4, '#3A1E0C'))
def skey(a):   # a scooter key, hanging down from (0,0)
    return path('M-14 4Q-16 -8 0 -9Q16 -8 14 4L10 22Q0 28 -10 22Z', a.lin('#33363F', '#15161B')) + circ(0, -1, 4, '#D9DEE6') + rect(-4, 22, 8, 40, a.lin('#8C95A3', '#F1F4F8', '#8C95A3', a=0), 1.5) + path('M4 30l4 3-4 3 4 4-4 4 3 4-3 4Z', '#C3CAD5') + line('M0 26V56', '#7B8492', 1.2) + line('M-9 2Q-8 -4 -2 -5', '#fff', 1.4, o=.5)
def ringk(): return circ(0, 0, 13, 'none', stroke='#8C95A3', sw=3.4) + path('M-11 -5A12 12 0 0 1 4 -11', stroke='#fff', sw=1.4, cap='round')
def kidart(a, w=112, h=128):   # crayon drawing on a folded page: father, child and scooter; lower edge at (0,0)
    k = '#2C3E63'; o = path(f'M{-w/2} 0V{-h}H{w/2-16}L{w/2} {-h+16}V0Z', '#FFFDF6') + path(f'M{w/2-16} {-h}V{-h+16}H{w/2}Z', '#E3D5BB') + ''.join(line(f'M{-w/2+4} {-h+20+i*14}H{w/2-4}', '#CFE0EC', .8) for i in range(8))
    o += at(-34, -h + 24, circ(0, 0, 9, '#F6B73C') + ring(8, 12, line('M0 0V-5', '#F6B73C', 2)))
    o += at(4, -h + 92, line('M-30 0a9 9 0 1 0 .1 0M26 0a9 9 0 1 0 .1 0', k, 3) + line('M-30 -4L-22 -34L-28 -36M-22 -34L-17 -8H6Q8 -22 22 -20Q34 -16 32 -2', '#D8452F', 4.6)
        + line('M12 -22L8 -46M8 -42L-20 -34M10 -24L-2 -8M24 -22L26 -38M26 -34L12 -32', '#2F6FB0', 4) + circ(7, -55, 9, '#FFFDF6', stroke=k, sw=2.4) + circ(27, -45, 7, '#FFFDF6', stroke=k, sw=2.4) + path('M-2.6 -57A9.6 9.6 0 0 1 16.6 -57Z', '#2F6FB0') + path('M19.4 -46.6A7.6 7.6 0 0 1 34.6 -46.6Z', '#D8452F') + line('M2 -52q3 3 6 1M22 -42.6q2.5 2.4 5 .6', k, 1.6))
    return o + line(f'M-46 {-h+113}q10 -4 22 0t22 0t22 0t22 -1', '#5B9A4E', 3) + path('M0 7C-11 -1 -6 -8 0 -3C6 -8 11 -1 0 7Z', '#D8452F', t=f'translate(32 {-h+30})')
def button(a, x, y): return at(x, y, circ(1, 2, 10.5, '#16293F', o=.45) + circ(0, 0, 10, a.rad('#FFF3DC', '#CBA678', cx=.35, cy=.3)) + circ(0, 0, 7, 'none', stroke='#A8814F', sw=1) + ''.join(circ(i, j, 1.4, '#5B3A1C') for i in (-2.6, 2.6) for j in (-2.6, 2.6)) + line('M-2.6 -2.6L2.6 2.6M2.6 -2.6L-2.6 2.6', ST, 1.2))
def wood(a, y, h, c=('#DDB07A', '#B98046')):
    r = a.rng; return rect(0, y, 400, h, a.lin(*c)) + ''.join(line(f'M-5 {y+4+i*h/9:.0f}q100 {r.uniform(-8,8):.0f} 200 0t210 {r.uniform(-6,6):.0f}', '#8E5A2A', 1.1, o=.35) for i in range(9)) + rect(0, y + h * .52, 400, 2.4, '#8E5A2A', o=.5)
def scene():
    a = Art(400, 820, 4); tw = denim(a); B = 614
    a.add(wood(a, 560, 260), rect(0, B - 6, 400, 34, a.lin(('#3A1E0C', 0, .5), ('#3A1E0C', 1, 0))))
    sh = f'M-10 -10H410V{B-18}Q400 {B} 380 {B-1}Q290 {B+7} 190 {B}Q90 {B-5} 20 {B+3}Q-4 {B+2} -10 {B-16}Z'
    a.add(path(sh, a.lin('#5D86AE', '#44698F', '#355576', a=60)), path(sh, tw))
    a.add(path('M-10 250L60 -10H190L20 620H-10Z', '#CFE2F2', o=.13), path('M400 180Q352 380 392 600L410 610V170Z', '#16293F', o=.2), line('M352 420Q372 520 358 606', '#1D3654', 5, o=.2), line('M118 604Q108 520 114 440', '#1D3654', 5, o=.18))
    # yoke seam and button placket
    a.add(path('M96 236Q250 222 410 244V252Q250 230 96 244Z', '#1D3654', o=.4), stitch('M98 230Q250 216 402 238'), stitch('M98 223Q250 209 402 231'))
    a.add(rect(36, -10, 60, B + 8, '#5D86AE', o=.45), line(f'M96 -10V{B-2}', '#1D3654', 2.4, o=.55), line(f'M36 -10V{B}', '#1D3654', 1.4, o=.4), stitch(f'M42 -10V{B-3}'), stitch(f'M90 -10V{B-3}'), *(button(a, 66, y) for y in (268, 408, 548)))
    # the pocket: dark mouth, the drawing and the things, then its front
    X, Y, R, Q = 134, 352, 336, 560; cx = (X + R) / 2
    pk = f'M{X} {Y}H{R}L{R-3} {Q}L{cx} {Q+30}L{X+3} {Q}Z'
    a.add(path(f'M{X+3} {Y+3}Q{cx} {Y-11} {R-3} {Y+3}V{Y+20}H{X+3}Z', '#122338'))
    a.add(g('note', at(cx + 2, Y + 22, kidart(a), r=-3)))
    a.add(g('pit p0', at(X + 26, Y + 28, pen(a), r=-3)), g('pit p1', at(cx - 2, Y - 6, specs(a, .98), r=-4)), g('pit p2', at(R - 28, Y - 10, ringk(), r=8)))
    a.add(path(pk, '#16293F', o=.35, t='translate(4 7)'), path(pk, a.lin('#6A93BA', '#4A7098', a=70)), path(pk, tw), line(f'M{X+1} {Y+1}H{R-1}', '#A9C7E0', 2, o=.8))
    a.add(path(f'M{X+16} {Y+34}Q{cx} {Y+46} {R-16} {Y+34}L{R-22} {Q-60}Q{cx} {Q-20} {X+22} {Q-60}Z', '#CFE2F2', o=.12))
    a.add(stitch(f'M{X+7} {Y+20}H{R-7}'), stitch(f'M{X+7} {Y+27}H{R-7}'), stitch(f'M{X+6} {Y+4}L{X+9} {Q-4}L{cx} {Q+23}L{R-9} {Q-4}L{R-6} {Y+4}'), stitch(f'M{X+13} {Y+30}L{X+16} {Q-8}L{cx} {Q+15}L{R-16} {Q-8}L{R-13} {Y+30}'))
    for x in (X + 7, R - 7): a.add(circ(x, Y + 8, 4.4, a.rad('#FFD9A0', '#A8611E', cx=.35, cy=.3)), circ(x, Y + 8, 1.6, '#6B3710'))
    a.add(at(cx, Q - 76, g('hrt', path('M0 24C-36 -4 -19 -28 0 -10C19 -28 36 -4 0 24Z', '#D8452F', o=.9) + stitch('M0 18C-28 -4 -15 -22 0 -5C15 -22 28 -4 0 18Z', '#FFE2B8', 1.6))))
    a.add(g('pfob', at(R - 27, Y + 2, fob(a), r=6)))
    # on the desk: three things to pick up
    y = 662
    a.add(g('it f0', circ(76, y, 50, '#fff', fo=0), at(80, y + 7, rect(-54, -4, 112, 12, '#3A1E0C', 6, o=.28)), at(76, y, pen(a), r=78), tap=True))
    a.add(g('it f1', circ(200, y, 52, '#fff', fo=0), at(204, y + 22, ell(0, 0, 52, 8, '#3A1E0C', o=.3)), at(200, y, specs(a, 1.05)), tap=True))
    a.add(g('it f2', circ(322, y, 50, '#fff', fo=0), at(324, y + 8, ell(0, 14, 44, 14, '#3A1E0C', o=.22)), at(318, y - 14, at(0, 8, skey(a), r=62) + at(4, 8, fob(a), r=-52) + ringk()), tap=True))
    a.save(OUT + 'scene.svg')
def wheel(a, r=30): return circ(0, 0, r, '#26262C') + circ(0, 0, r * .64, a.rad('#F4F1EA', '#A9AEB6')) + ring(6, 0, rect(-2, -r * .56, 4, r * .4, '#7B8492', 2)) + circ(0, 0, r * .18, '#4A4E57') + circ(0, 0, r - 3, 'none', stroke='#fff', sw=2.2, o=.85)
def helmet(a, s, c): return at(0, 0, path('M-30 0Q-34 -44 0 -46Q34 -44 32 0Q30 6 20 6H-20Q-30 6 -30 0Z', a.lin(c[0], c[1], a=40)) + path('M-31 -6Q-32 -26 -20 -28L8 -27Q14 -14 6 -4Z', '#26333F') + line('M-25 -20Q-14 -25 -2 -23', '#fff', 2.6, o=.6) + line('M4 -45Q22 -36 24 4', '#fff', 5, o=.75), s=s)
def scooter(a, c=('#4F8FA0', '#2C6474')):   # generic city scooter facing left; wheels on y = 0
    m = a.lin(*c); hi = '#A9D6DC'
    o = line('M52 -10L30 0M52 -10L64 2', '#4A4E57', 5) + at(94, -30, wheel(a)) + at(-112, -30, wheel(a)) + line('M-112 -30L-84 -150', '#8C95A3', 7)
    o += path('M-150 -34Q-146 -74 -108 -74Q-76 -72 -70 -40Q-92 -60 -112 -58Q-134 -58 -150 -34Z', m) + path('M34 -48C28 -104 58 -128 118 -116C158 -106 170 -72 154 -42Q134 -70 94 -70Q62 -68 56 -34H16L20 -48Z', m)
    o += path('M-66 -28H30L40 -46H-42C-58 -70 -70 -120 -74 -152L-92 -150C-92 -110 -84 -64 -72 -34Z', m) + line('M-83 -146C-82 -110 -74 -68 -62 -44', hi, 3, o=.7) + rect(-50, -49, 74, 5, '#26262C', 2) + line('M46 -92Q74 -112 122 -102', hi, 3.4, o=.8) + ell(106, -84, 26, 9, '#1D4D5B', o=.5) + ''.join(line(f'M{92+i*9} -90V-79', hi, 2, o=.7) for i in range(4))
    o += path('M30 -116Q30 -130 54 -130H140Q158 -128 156 -114Q90 -104 30 -116Z', a.lin('#8E5A32', '#5B3418')) + stitch('M36 -120Q92 -110 152 -118', '#F0C48A', 1.3) + rect(154, -94, 10, 14, '#D8452F', 4)
    o += line('M-84 -158L-54 -168', '#26262C', 8) + line('M-80 -162L-92 -186', '#8C95A3', 3) + ell(-94, -193, 13, 9, '#26333F') + path('M-108 -146Q-112 -172 -84 -174Q-64 -172 -66 -150Q-84 -142 -108 -146Z', m) + ell(-106, -158, 7, 13, '#FFF1C4', stroke='#C3CAD5', sw=3) + line('M-54 -168L-58 -158', '#8C95A3', 2.6)
    return o
def cover():
    a = Art(400, 480, 6); BG = '#F6E7CF'
    a.add(rect(0, 0, 400, 480, a.lin(('#F2CE97', 0), ('#F6DDB4', .6), (BG, .9))))
    brick = lambda x, y: line(f'M{x} {y}h18M{x+22} {y}h12M{x+6} {y+7}h20', '#D9A768', 2, o=.6); a.add(*(brick(x, y) for x, y in ((24, 60), (196, 38), (208, 236), (18, 214), (350, 58), (180, 120))))
    # a blue door, a hook with his shirt, a climbing plant
    a.add(rect(244, 62, 126, 338, '#8E5A2A', 3), rect(252, 70, 110, 330, a.lin('#4A7098', '#2F5072')), *(rect(262 + i * 47, yy, 42, hh, 'none', 3, stroke='#24405E', sw=2.4) for i in (0, 1) for yy, hh in ((84, 118), (216, 150))), circ(306, 214, 5, '#E9B45C'), rect(236, 396, 142, 12, '#C98F55', 2))
    a.add(circ(130, 74, 5, '#8E5A2A'), path('M104 92Q130 78 156 92L190 118L176 150L160 140V262H100V140L84 150L70 118Z', a.lin('#6A93BA', '#44698F')), path('M104 92Q130 78 156 92L190 118L176 150L160 140V262H100V140L84 150L70 118Z', denim(a)), path('M108 90L130 112L152 90L144 82Q130 76 116 82Z', '#35587C'), stitch('M130 114V260', ST, 1.4), stitch('M104 256H156', ST, 1.4), path('M136 146H156V170L146 176L136 170Z', '#5D86AE', stroke=ST, sw=1.2), *(circ(126, y, 2, '#FFF3DC') for y in (126, 160, 194, 228)))
    r = a.rng
    for i in range(34): x, y = 388 - abs(r.gauss(0, 26)), r.uniform(-6, 250); a.add(at(x, y, leaf(20, 6, '#7FA05A', '#4C7038'), r=r.uniform(0, 360)))
    for i in range(26): x, y = 392 - abs(r.gauss(0, 30)), r.uniform(-4, 240); a.add(at(x, y, a.sym(ring(3, 0, petal(9, 5, '#E4574B')) + circ(0, 0, 1.6, '#FFF3DC')), r=r.uniform(0, 90)))
    a.add(path('M0 404H400V436Q200 424 0 436Z', '#E2BE8C'), rect(0, 402, 400, 3, '#B98046', o=.6), rect(0, 404, 400, 76, a.lin(('#DDB47E', 0), (BG, .8))))
    a.add(at(206, 432, ell(0, 0, 172, 11, '#7A4A20', o=.35)), at(200, 430, scooter(a)), at(236, 302, helmet(a, .82, ('#F6A93C', '#D9742A'))), at(312, 310, helmet(a, .6, ('#E4574B', '#B2342A'))))
    a.add(at(182, 381, path('M-24 0V-34Q-22 -48 0 -48Q22 -48 24 -34V0Z', a.lin('#E4574B', '#B2342A')) + path('M-16 -2V-20H16V-2Z', '#F6A93C') + line('M-8 -48Q0 -60 8 -48', '#8E241C', 4) + line('M-16 -14H16', '#8E5A2A', 1.6)))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(stitch('M8 20H96'), stitch('M144 20H232'), path('M104 6H136V26L120 35L104 26Z', a.lin('#6A93BA', '#44698F')), stitch('M107 10H133M107 13V25L120 31.5L133 25V13', ST, 1.2)); a.save(OUT + 'divider.svg')
