"""Book launch (book-launch-001): an old typewriter in an ivory study; the guest types s-t-o-r-y, and the finished book rises from the roller."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/book-launch-001/assets/')
SER = "Georgia,'Times New Roman',serif"; TYP = "'Special Elite','Courier New',Courier,monospace"
def T(x, y, s, size, f, fam=TYP, **k): return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" text-anchor="middle" fill="{f}"{"".join(f" {a}=%s" % chr(34) + str(v) + chr(34) for a, v in k.items())}>{s}</text>'
def emblem(c, w=1.6):   # an open book with light above it: suits any title
    return path('M0 0C-14 -12 -32 -13 -48 -7V-36C-32 -42 -14 -41 0 -29C14 -41 32 -42 48 -36V-7C32 -13 14 -12 0 0Z', stroke=c, sw=w * 1.2) + line('M0 -29V0M-39 -29Q-22 -33 -9 -24M-39 -20Q-22 -24 -9 -15M39 -29Q22 -33 9 -24M39 -20Q22 -24 9 -15M-48 0Q-20 -4 0 9Q20 -4 48 0', c, w * .8) + line('M0 -48V-72M-16 -52L-25 -72M16 -52L25 -72', c, w)
def bookcover(a, w=222, h=296):   # front of a cloth-bound book, top-left (0,0)
    return rect(8, 7, w, h, '#0A2B2D', 5, o=.35) + rect(4, 4, w, h - 2, '#F4EBD6', 3, stroke='#C9B78F', sw=.8) + ''.join(line(f'M{w+1+i*1.1} 8V{h-2}', '#C9B78F', .6) for i in range(3)) + rect(0, 0, w, h - 2, a.lin('#0E5A5C', '#0B4749', '#0A3A3E', a=60), 4) + rect(0, 0, 17, h - 2, a.lin('#083033', '#14686A', '#0A3A3E', a=0), 3) + rect(27, 12, w - 39, h - 26, 'none', 2, stroke='#E9D9AE', sw=1.4) + rect(31, 16, w - 47, h - 34, 'none', 1, stroke='#E9D9AE', sw=.6)
def key(a, ch, r=22, big=True):
    return ell(0, r * .32, r * 1.02, r * .98, '#0A1719', o=.6) + circ(0, 0, r, a.lin('#F4F1E6', '#8A8F8C', '#D9D6C9', a=70)) + circ(0, 0, r * .82, a.rad('#FFFDF4', '#E8DDC2', cx=.4, cy=.32, r=.8)) + (T(0, round(r * .36, 1), ch, round(r * 1.05), '#16262B') if ch else '') + path(f'M{-r*.6} {-r*.35}A{r*.72} {r*.72} 0 0 1 {r*.3} {-r*.64}', stroke='#fff', sw=r * .09, cap='round', o=.8)
def chrome(a, ang=90): return a.lin('#5E6B6E', '#F1F5F4', '#93A1A3', '#DDE4E3', '#4A5659', a=ang)
def machine_top(a):   # carriage: roller, knobs, paper bail (centre x 0, roller axis at y 0)
    return rect(-168, -15, 336, 30, a.lin('#3A484C', '#0F1D21', '#26353A'), 8) + ''.join(rect(s * 168 - (0 if s > 0 else 20), -12, 20, 24, chrome(a), 4) + rect(s * 190 - (0 if s > 0 else 9), -16, 9, 32, a.lin('#33444A', '#0F1D21'), 4) for s in (-1, 1)) + path('M-176 -10L-196 -42Q-200 -50 -192 -52L-184 -52Q-178 -50 -176 -44L-162 -12Z', chrome(a, 0))
def body(a):   # the machine under the roller; (0,0) = roller axis; keys start about y 118
    ink = a.lin('#1D7B7A', '#125C5F', '#0B4246'); dk = '#083033'
    o = path('M-150 8C-160 60 -178 90 -186 168Q-188 226 -170 236H170Q188 226 186 168C178 90 160 60 150 8Z', '#062426', o=.5, t='translate(0 10)')
    o += path('M-150 8C-158 54 -178 92 -184 166Q-186 222 -168 230H168Q186 222 184 166C178 92 158 54 150 8Z', ink)
    o += path('M-134 20C-140 48 -148 66 -152 84H152C148 66 140 48 134 20Z', a.lin('#1A8784', '#0F5558')) + path('M-134 20C-140 48 -148 66 -152 84', stroke='#7FD0C6', sw=1.6, so=.7) + path('M-72 18Q0 -4 72 18L60 60Q0 42 -60 60Z', '#0A1719')
    o += ''.join(line(f'M{x*1.0:.1f} {56-(1-abs(x)/60)*7:.1f}L{x*.35:.1f} 20', '#93A1A3', 1.5, o=.9) for x in range(-54, 55, 9)) + rect(-14, 8, 28, 12, chrome(a), 2)
    o += ''.join(at(s * 106, 44, circ(0, 0, 27, a.lin('#33444A', '#0F1D21')) + circ(0, 0, 21, 'none', stroke='#7FD0C6', sw=1, so=.5) + circ(0, 0, 8, chrome(a)) + ''.join(circ(*pt(14, i * 60), 2.6, '#062426') for i in range(6))) for s in (-1, 1))
    o += rect(-60, 66, 120, 13, '#F4EBD6', 2, stroke='#C9B78F', sw=.8) + line('M-46 72.5H46', '#125C5F', 1.4) + star5(3.4, '#125C5F').replace('<path', '<path transform="translate(0 72.5)"', 1).replace('fill="#125C5F"', 'fill="#F4EBD6" stroke="#125C5F"', 1)
    return o + path('M-160 94Q0 82 160 94L176 200Q0 214 -176 200Z', dk) + path('M-160 94Q0 82 160 94L161 100Q0 88 -161 100Z', '#7FD0C6', o=.35)
def paperlines(n, y0, w, c='#2B3A40'):
    import random; r = random.Random(4); o = ''
    for i in range(n):
        x = -w / 2
        while x < w / 2 - 8: l = min(r.uniform(6, 24), w / 2 - x); o += f'M{x:.0f} {y0+i*13}h{l:.0f}'; x += l + 5
    return line(o, c, 2.2, o=.55)
def wall(a, w, h, y):
    pap = a.tile(44, 44, line('M22 10V34M10 22H34', '#D9C9A2', .7, o=.5) + circ(22, 22, 2, '#D9C9A2', o=.6)); return rect(0, 0, w, h, a.lin('#FBF6E9', '#F6EDD8', '#EFE1C4')) + rect(0, 0, w, y, pap)
def spine(w, h, c, d): return rect(0, -h, w, h, c, 2) + rect(0, -h, w * .22, h, '#fff', 2, o=.14) + rect(w * .74, -h, w * .26, h, '#000', 2, o=.2) + rect(0, -h + 9, w, 3, d) + rect(0, -h + 15, w, 1.4, d) + rect(0, -15, w, 3, d) + rect(w * .32, -h * .66, w * .36, h * .3, d, 1, o=.75)
def lamp(a, s=1):   # banker's lamp standing on (0,0)
    br = a.lin('#7A5A1C', '#F2D98A', '#A8801F', a=0); return ell(0, 0, 34, 7, br) + rect(-3, -104, 6, 102, br) + path('M-58 -98C-54 -132 54 -132 58 -98Z', a.lin('#1E8F86', '#0B4F50')) + path('M-50 -104C-42 -124 -10 -127 0 -127', stroke='#A9E6DA', sw=2, so=.7, cap='round') + rect(-58, -100, 116, 4, br, 2)
def cup(a): return ell(0, 3, 30, 6, '#5b3a1c', o=.25) + ell(0, 0, 28, 6, '#F4EBD6', stroke='#C9B78F', sw=1) + path('M-17 -26H17C17 -10 11 -2 0 -2S-17 -10 -17 -26Z', a.lin('#FFFDF4', '#E2D3AE', a=0)) + ell(0, -26, 17, 4, '#7A4322') + line('M16 -22q12 0 7 9q-4 6 -11 5', '#E2D3AE', 3.4)
def inkpot(a): return ell(0, 1, 24, 5, '#5b3a1c', o=.25) + path('M-20 0V-24Q-20 -32 -11 -33V-39H11V-33Q20 -32 20 -24V0Z', a.lin('#2A4C66', '#10202E', a=0)) + rect(-13, -46, 26, 9, '#16262B', 2) + rect(-14, -23, 28, 14, '#F4EBD6', 1) + line('M-15 -26V-5', '#8FB9D6', 2, o=.6)
def quill(l=130): return path(f'M0 0C{l*.02} {-l*.3} {l*.02} {-l*.3} {-l*.06} {-l*.36}C{-l*.12} {-l*.7} {l*.06} {-l*.94} {l*.24} {-l}C{l*.26} {-l*.7} {l*.18} {-l*.42} {l*.05} {-l*.3}Z', '#FFFDF4', stroke='#C9B78F', sw=1) + line(f'M0 0C{l*.02} {-l*.4} {l*.1} {-l*.74} {l*.24} {-l}', '#A99A72', 1.4)
def scene():
    a = Art(); X, Y = 200, 482; a.add(wall(a, 400, 820, 630), rect(0, 418, 400, 14, a.lin('#9A6A3C', '#6E4421')), rect(0, 432, 400, 6, '#5A3418', o=.35))
    x = 6
    for w, h, c, d in ((22, 92, '#125C5F', '#E9D9AE'), (17, 78, '#C96F4A', '#FBEFD4'), (26, 100, '#16262B', '#C9B78F'), (18, 84, '#E2B65C', '#5A3418'), (21, 72, '#7D9A8B', '#FBF6E9')): a.add(at(x, 418, spine(w, h, c, d))); x += w + 1
    x = 296
    for w, h, c, d in ((19, 76, '#7D9A8B', '#FBF6E9'), (24, 96, '#C96F4A', '#FBEFD4'), (18, 86, '#125C5F', '#E9D9AE'), (25, 102, '#2A4C66', '#E9D9AE')): a.add(at(x, 418, spine(w, h, c, d))); x += w + 1
    a.add(rect(0, 610, 400, 210, a.lin('#A8743F', '#7A4A24', '#5A3418')), rect(0, 610, 400, 5, '#D9A66B'), *(line(f'M0 {y}Q140 {y+q} 400 {y-q}', '#4A2A12', 1.2, o=.35) for y, q in ((640, 5), (664, -4), (738, 6), (768, -5), (796, 4))))
    a.add(ell(200, 742, 196, 18, '#2a1408', o=.4)); a.add(at(X, Y, machine_top(a)))
    # the sheet being typed (it moves up and away at the end)
    a.add(g('bl-sheet', at(X, 0, rect(-92, 292, 184, 196, a.lin('#FFFFFF', '#FBF3DF'), 1, stroke='#D9C9A2', sw=1) + paperlines(5, 316, 148)), *(g(f'bl-t t{i}', T(X - 56 + i * 28, 436, c, 40, '#16262B')) for i, c in enumerate('story')), line(f'M{X-72} 448H{X+72}', '#C96F4A', 1.6)))
    a.add(g('bl-book', at(89, 180, bookcover(a) + at(111, 246, emblem('#E9D9AE'), s=.72)), svg_origin=True))
    a.add(at(X, Y, body(a)), at(X, Y, rect(-150, -3, 300, 6, chrome(a), 3) + ''.join(rect(x - 6, -9, 12, 18, '#16262B', 4) for x in (-84, 84))))
    for r_, (n, y, sz) in enumerate(((9, 602, 11), (9, 700, 11))):
        a.add(*(at(X - (n - 1) * 17 + i * 34, y + abs(i - (n - 1) / 2) * .8, key(a, '', sz)) for i in range(n)))
    for i, c in enumerate('story'): a.add(g(f'bl-k k{i}', at(76 + i * 62, 652, circ(0, 0, 30, '#fff', fo=0) + key(a, c.upper(), 26)), tap=True))
    a.add(at(34, 640, g('bl-steam', line('M-6 -40q-7 -9 0 -18t0 -18M6 -40q7 -9 0 -18t0 -16', '#fff', 3, o=.75))) if 0 else '')
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); a.add(wall(a, 400, 480, 380), at(330, 384, lamp(a), s=1.55), path('M240 232L150 480H470L420 232Z', a.lin(('#FFE9A8', 0, .55), ('#FFE9A8', 1, 0))), rect(0, 372, 400, 110, a.lin('#A8743F', '#7A4A24')), rect(0, 372, 400, 5, '#D9A66B'), line('M0 402Q140 408 400 398M0 432Q180 424 400 436', '#4A2A12', 1.2, o=.35))
    pile = [(168, 24, '#C96F4A'), (182, 26, '#125C5F'), (158, 22, '#E2B65C')]; y = 402
    a.add(ell(112, 404, 110, 9, '#2a1408', o=.35))
    for w, h, c in pile: y -= h; a.add(rect(112 - w / 2, y, w, h, c, 3), rect(112 - w / 2 + 6, y + 4, w - 6, h - 8, '#F4EBD6'), line(f'M{112-w/2+8} {y+h/2}H{112+w/2-2}', '#C9B78F', 1), rect(112 - w / 2, y, 16, h, c, 3))
    a.add(at(88, y, cup(a), s=1.15), g('x', at(88, y - 36, line('M-6 0q-7 -9 0 -18t0 -18M7 -2q7 -9 0 -18t0 -16', '#B9A982', 2.4, o=.7))))
    a.add(ell(238, 408, 112, 10, '#2a1408', o=.4), at(152, 128, bookcover(a, 178, 280) + at(98, 168, emblem('#E9D9AE', 1.4), s=1.15), r=0), path('M296 124V214L304 204L312 214V124Z', '#C96F4A'))
    a.add(at(352, 414, inkpot(a), s=1.05), at(354, 372, quill(150), r=12)); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 44); a.add(*(at(48 + i * 36, 21, key(a, c, 15)) for i, c in enumerate('STORY'))); a.save(OUT + 'divider.svg')
