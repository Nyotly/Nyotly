"""Brand launch (brand-launch-001): four cut shapes leave the workbench and snap into one mark on the drawing wall."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/brand-launch-001/assets/')
RED, BLUE, YEL, INK, PAPER = '#E0301E', '#1646C8', '#FFC21A', '#16161A', '#F6F5F0'; DK = {RED: '#A31D10', BLUE: '#0C2C86', YEL: '#C98F00', INK: '#000000'}
SEMI, DISC = 'M60 -120A120 120 0 0 0 60 120Z', 'M-60 0A60 60 0 1 1 60 0A60 60 0 1 1 -60 0Z'
SQ, ARC = 'M-60 -60H60V60H-60Z', 'M-60 -60A120 120 0 0 1 60 60H24A84 84 0 0 0 -60 -24Z'
MARK = ((SEMI, BLUE, -60, 0), (DISC, RED, 60, -60), (SQ, YEL, 60, 60), (ARC, INK, 60, 60))
def block(d, c, deep=7):   # a piece cut from board: soft shadow, thick edge, flat face
    return path(d, '#16161A', o=.14, t=f'translate({deep+7} {deep+9})') + ''.join(path(d, DK[c], t=f'translate({i} {i})') for i in range(deep, 0, -1)) + path(d, c)
def compass(): return path('M-4 0L-36 96L-32 97L3 6Z', '#8D9098') + path('M4 0L24 90L20 92L-3 6Z', '#B9BCC4') + path('M19.5 90L25.5 88L30 97Z', RED) + rect(-3, -17, 6, 14, INK, 2) + circ(0, 0, 8, '#E3E5EA', stroke=INK, sw=1.6) + circ(0, 0, 2.6, INK)
def setsquare(w): return path(f'M0 0H{w}L0 {-w*.58}ZM{w*.13} {-w*.1}V{-w*.36}L{w*.58} {-w*.1}Z', BLUE, rule='evenodd', o=.32) + line(f'M0 0H{w}L0 {-w*.58}Z', BLUE, 1.4) + line(''.join(f'M{i*w/18} 0v{-6 if i%2 else -9}' for i in range(1, 17)), BLUE, 1)
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, PAPER), rect(0, 0, 400, 584, a.tile(20, 20, line('M20 0H0V20', '#16161A', .5, o=.09))))
    a.add(g('plane pa', path('M0 584V330A254 254 0 0 1 60 584Z', YEL)), g('plane pc', *(rect(352 + i * 13, 246, 6.5, 338, INK) for i in range(4))))
    L = lambda d, **k: line(d, '#5A6CA8', 1, **k)
    a.add(g('plan', L('M60 272H340M60 392H340M60 512H340M80 246V538M200 246V538M320 246V538', o=.7), L('M80 272L320 512M320 272L80 512', o=.3), *(at(200 + x, 392 + y, path(d, 'none', stroke='#3D4F8F', sw=1.5, dash='5 5')) for d, _, x, y in MARK), circ(260, 332, 2.4, RED), circ(200, 392, 2.4, RED), L('M80 548v10M200 548v10M320 548v10M80 553H320'), L('M344 272h10M344 512h10M349 272V512')))
    a.add(g('compass', at(290, 236, compass())))
    a.add(rect(0, 584, 400, 236, a.lin('#E6D9BF', '#CDBB98')), rect(0, 584, 400, 6, '#F6ECD8'), *(line(f'M0 {y}Q{140+y%50} {y+7} 400 {y-3}', '#B59F78', .8, o=.4) for y in range(606, 820, 19)))
    a.add(g('tools', at(232, 806, setsquare(150)), at(30, 716, at(0, 0, pencil(a, 128, (RED, '#A31D10')), r=74)), at(20, 780, rect(0, 0, 176, 20, '#FBF8EF', 2) + line(''.join(f'M{4+i*7} 0v{9 if i%5==0 else 5}' for i in range(25)), INK, .8))))
    for i, (d, c, x, y) in enumerate(MARK): a.add(g(f'piece p{i}', at(200 + x, 392 + y, circ(0, 0, 58, '#fff', fo=0) + block(d, c)), tap=True))
    a.add(g('floor', rect(0, 584, 400, 236, INK), path('M0 820V584H118A118 118 0 0 1 0 702Z', BLUE), circ(200, 702, 118, YEL), path('M400 584V820H282V702A118 118 0 0 1 400 584Z', RED), path('M0 820A118 118 0 0 1 118 702V820Z', PAPER), path('M200 584A118 118 0 0 1 200 820Z', INK)))
    a.save(OUT + 'scene.svg')
def quilt(a, s, cols, rows, skip, seed):   # a building made of the same few shapes
    r = random.Random(seed); o = ''; last = None; q = lambda c: path(f'M0 0H{s}A{s} {s} 0 0 1 0 {s}Z', c)
    for y in range(rows):
        for x in range(cols):
            if skip(x, y): continue
            bg = r.choice([c for c in (RED, BLUE, YEL, INK, PAPER, PAPER) if c != last]); fg = r.choice([c for c in (RED, BLUE, YEL, INK, PAPER) if c != bg]); last = bg; h = s / 2; k = r.randrange(6)
            m = (q(fg), circ(h, h, s * .36, fg), path(f'M0 0H{s}L0 {s}Z', fg), ''.join(rect(i * s / 6, 0, s / 12, s, fg) for i in range(0, 6)), q(fg) + path(f'M0 0H{s*.5}A{s*.5} {s*.5} 0 0 1 0 {s*.5}Z', bg), path(f'M0 {h}A{h} {h} 0 0 1 {s} {h}Z', fg) + path(f'M0 {s}A{h} {h} 0 0 1 {s} {s}Z', fg))[k]
            o += at(x * s, y * s, rect(0, 0, s + .4, s + .4, bg) + at(h, h, at(-h, -h, m), r=r.choice((0, 90, 180, 270))))
    return o
def cover():
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, PAPER), quilt(a, 80, 5, 6, lambda x, y: 0 < x < 4 and 1 <= y <= 4, 20), at(200, 240, rect(-120, -160, 240, 320, PAPER) + ''.join(at(x * .84, y * .84, path(d, c), s=.84) for d, c, x, y in MARK)))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(132, 30); a.add(path('M27 1A14 14 0 0 0 27 29Z', BLUE), circ(52, 15, 14, RED), rect(74, 1, 28, 28, YEL), at(118, 15, path(ARC, INK), s=.23)); a.save(OUT + 'divider.svg')
