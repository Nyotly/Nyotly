"""College reunion (college-reunion-001): a mixtape and a pencil. The guest holds to wind the cassette back; it drops into the canteen's tape
recorder, the meters jump and the speakers thump."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/college-reunion-001/assets/')
RUST, ORG, MUS, TEAL, DEEP, CREAM, INK = '#C24A22', '#E88A2E', '#F2BE4A', '#1E8480', '#0F4A4E', '#F8ECD2', '#2A1C14'
def hub(): return circ(0, 0, 19, '#FFFDF4', stroke='#B9A98A', sw=1.4) + ring(6, 13, rect(-2.6, -4, 5.2, 8, '#8A7A60', 1)) + circ(0, 0, 9, '#2A1C14')
def cassette(a, cls=True):   # 290 x 184, centred on 0,0
    G = (lambda n, *x: g(n, *x)) if cls else (lambda n, *x: ''.join(x)); pack = lambda s: circ(0, 0, 54, '#3A2218') + ''.join(circ(0, 0, r, 'none', stroke='#5C3A2A', sw=1) for r in (30, 38, 46, 52)) + path('M-48 -18A52 52 0 0 1 -14 -50L-8 -30A30 30 0 0 0 -28 -12Z', '#fff', o=.12)
    o = rect(-145, -92, 290, 184, a.lin('#FFF9E8', '#E6D3AC', a=60), 13, stroke='#C7AE80', sw=1.5) + rect(-126, -79, 252, 126, '#FFFDF4', 7) + rect(-126, -38, 252, 21, RUST) + rect(-126, -17, 252, 21, ORG) + rect(-126, 4, 252, 21, MUS) + rect(-126, 25, 252, 22, TEAL, 0)
    o += line('M-88 -62H104M-88 -50H104', '#C9B58E', 1.2) + rect(-117, -71, 21, 25, DEEP, 3) + f'<text x="-106.5" y="-51.5" font-family="Righteous,Arial Black,Arial,sans-serif" font-weight="700" font-size="20" text-anchor="middle" fill="#FFFDF4">A</text>'
    win = rect(-84, -26, 168, 56, '#fff', 28); c = a.clip(win); o += rect(-88, -30, 176, 64, '#FFFDF4', 32) + rect(-84, -26, 168, 56, '#6E4A34', 28) + f'<g clip-path="{c}">' + at(-54, 2, G('clg-pl', pack(1) if cls else at(0, 0, pack(1), s=1))) + at(54, 2, G('clg-pr', pack(1) if cls else at(0, 0, pack(1), s=.55))) + path('M-84 -26H20L-30 30H-84Z', '#fff', o=.1) + '</g>'
    o += at(-54, 2, G('clg-h', hub())) + at(54, 2, G('clg-h', hub()))
    o += path('M-92 92L-80 56H80L92 92Z', '#E0CBA0', stroke='#C7AE80', sw=1.2) + ''.join(circ(x, 80, 5, '#8A7A60') for x in (-60, 60)) + ''.join(rect(x-5, 74, 10, 9, '#8A7A60', 2) for x in (-26, 26)) + ''.join(circ(x, y, 4.4, '#C7AE80') + line(f'M{x-2.4} {y-2.4}l4.8 4.8', '#8A7A60', 1.3) for x in (-134, 134) for y in (-81, 81))
    return o
def speaker(a, r=52): return circ(0, 0, r+5, a.lin('#F4F0E4', '#9A9484')) + circ(0, 0, r, '#1C1714') + g('clg-cone', circ(0, 0, r*.86, a.rad('#4A3E36', '#2A211C')) + ''.join(circ(0, 0, r*k, 'none', stroke='#5E5046', sw=1.2) for k in (.76, .64, .52)) + circ(0, 0, r*.36, a.rad('#E8A04A', '#A8481C', cx=.38, cy=.3)))
def player(a):   # 326 wide, stands on 0,0; deck window centred at 0,-108
    b = a.lin('#2A9A95', TEAL, '#125E60'); o = ell(0, 2, 170, 10, '#2A1608', o=.3) + path('M-120 -196V-214Q-120 -228 -106 -228H106Q120 -228 120 -214V-196', 'none', stroke='#B9B2A0', sw=12) + path('M-120 -196V-214Q-120 -228 -106 -228H106Q120 -228 120 -214V-196', 'none', stroke='#F4F0E4', sw=4)
    o += rect(-163, -204, 326, 200, b, 16) + rect(-163, -204, 326, 9, '#fff', 6, o=.25) + rect(-140, -8, 40, 9, INK, 3) + rect(100, -8, 40, 9, INK, 3)
    o += rect(-150, -190, 300, 27, CREAM, 5) + ''.join(line(f'M{-138+i*11.5} -184V{-176 if i % 4 else -170}', INK, 1.3) for i in range(17)) + rect(-92, -188, 3, 23, RUST, 1) + ''.join(rect(66+i*9, -184, 6, 15, '#D9C49A', 1) for i in range(8)) + ''.join(g('clg-vu', rect(66+i*9, -184, 6, 15, (TEAL if i < 4 else ORG if i < 6 else RUST), 1), st=f'--i:{i}') for i in range(8))
    o += at(-111, -98, speaker(a, 44)) + at(111, -98, speaker(a, 44)) + rect(-63, -153, 126, 88, '#F4F0E4', 6) + rect(-59, -149, 118, 80, '#1C1714', 4)
    o += ''.join(rect(-62+i*25.4, -58, 22, 16, c, 3) + rect(-62+i*25.4, -58, 22, 5, '#fff', 3, o=.35) for i, c in enumerate(('#E4DCC4', '#E4DCC4', RUST, '#E4DCC4', '#E4DCC4'))) + line('M-55 -46h8M-30 -46l8 -0M22 -46h8M47 -46h8', INK, 1.5) + line('M-150 -30H150', '#0F4A4E', 2, o=.6) + ''.join(circ(-36+i*24, -18, 6, '#F4F0E4') + line(f'M{-36+i*24} -18v-5', INK, 1.4) for i in range(4))
    return o
def samosa(a, s=1): return at(0, 0, path('M-24 0Q-28 -6 -20 -14L-4 -38Q0 -44 6 -38L26 -12Q32 -4 24 0Q0 7 -24 0Z', a.lin('#F2BC62', '#C97A2A', a=60)) + line('M-20 -6Q0 2 24 -5', '#A85C1C', 1.6, o=.7) + line('M2 -38Q-2 -20 -8 -4', '#A85C1C', 1.4, o=.6) + ''.join(circ(x, y, 1.3, '#8E4A14', o=.6) for x, y in ((6, -20), (12, -12), (-10, -12), (2, -28))), s=s)
def plate(a): return ell(0, 0, 52, 11, '#2A1608', o=.25, t='translate(2 4)') + ell(0, 0, 50, 11, a.lin('#fff', '#CFC8B6')) + ell(0, -1.4, 38, 7, '#E9E3D3') + at(-16, -1, samosa(a, .82)) + at(16, 1, samosa(a, .82)) + ell(1, 4, 8, 3, '#3E7B3A')
def chai(a, h=46):
    w = h*.36; return ell(0, 1, w, 3, '#2A1608', o=.25) + path(f'M{-w} {-h}L{-w*.72} 0H{w*.72}L{w} {-h}Z', '#fff', o=.5) + path(f'M{-w*.95} {-h*.8}L{-w*.7} {-h*.06}H{w*.7}L{w*.95} {-h*.8}Z', a.lin('#D08A4C', '#A85C26')) + ell(0, -h*.8, w*.95, h*.07, '#E9B27C') + ''.join(line(f'M{x*w} {-h*.72}L{x*w*.75} {-h*.1}', '#fff', 1.2, o=.5) for x in (-.62, -.2, .24, .66)) + ell(0, -h, w, h*.07, 'none', stroke='#fff', sw=1.6)
def note(c, k=0): return (ell(-7, 0, 7, 5.4, c, t='rotate(-18 -7 0)') + line('M-.6 -1V-30', c, 3) + (path('M-.6 -30Q16 -26 13 -10Q10 -20 -.6 -20Z', c) if not k else line('M-.6 -30L20 -35V-6', c, 4) + ell(13.6, -5, 7, 5.4, c, t='rotate(-18 13.6 -5)')))
def pen(a): return at(0, 0, pencil(a, 180, ('#F2BE4A', '#C98A1E')), r=212)
def snap(a, bg, art): return rect(-50, -58, 100, 116, '#2A1608', 3, o=.22, t='translate(3 6)') + rect(-50, -58, 100, 116, '#FFFDF4', 3) + rect(-42, -50, 84, 82, bg, 1) + f'<g clip-path="{a.clip(rect(-42, -50, 84, 82, "#fff"))}">{art}</g>'
def cycle(): return ''.join(circ(x, 12, 14, 'none', stroke=INK, sw=2.6) + ring(8, 0, rect(-.5, 0, 1, 13, INK)) .replace('<g transform="translate(0', f'<g transform="translate({x}').replace(' 0) rotate', ' 12) rotate') for x in (-20, 20)) + line('M-20 12L-8 -12H12L0 12H-20M0 12L-9 -16M12 -12L20 12M12 -12L10 -20L19 -22', RUST, 3) + line('M-15 -17H-3', INK, 4) + circ(0, 12, 3.4, INK)
def campus(a): return rect(-42, 18, 84, 20, '#7FA567') + rect(-32, -10, 64, 30, '#F6DDB0') + path('M-14 20V-22Q0 -38 14 -22V20Z', '#FBE9C6') + path('M-7 20V-4Q0 -14 7 -4V20Z', TEAL) + ''.join(path(f'M{x} 12V0Q{x+4} -5 {x+8} 0V12Z', TEAL) for x in (-29, 21)) + at(34, 26, palm(a, 62)) + at(-36, 26, palm(a, 54))
def strum(a): return at(0, 44, path('M0 0C-22 0 -24 -20 -17 -30C-14 -36 -19 -52 0 -52C19 -52 14 -36 17 -30C24 -20 22 0 0 0Z', a.rad('#F2B25E', '#A9542A', cx=.4, cy=.35, r=.8)) + circ(0, -31, 6, INK) + rect(-3, -96, 6, 60, '#3F2113') + rect(-7, -15, 14, 3, INK), r=24)
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#FBF1DB', CREAM, '#F0DCB4')), g('clg-arc', *(circ(200, 706, r, c) for r, c in ((478, RUST), (450, ORG), (422, MUS), (394, TEAL), (366, CREAM)))))
    a.add(rect(0, 668, 400, 160, a.lin('#A9603A', '#6E3820')), rect(0, 668, 400, 5, '#E0A070'), ''.join(line(f'M0 {y}Q180 {y+5} 400 {y}', '#5B2C18', 1, o=.45) for y in (700, 738, 782)))
    a.add(*(g(f'clg-snap p{i}', at(x, y, snap(a, bg, art), r=r_, s=1.05)) for i, (x, y, r_, bg, art) in enumerate(((78, 392, -9, MUS, cycle()), (322, 394, 8, ORG, strum(a)), (200, 366, -1, '#BFE3E6', campus(a))))))
    a.add(g('clg-mach', at(200, 694, player(a))))
    a.add(g('clg-tape', at(200, 344, rect(-140, -84, 290, 184, '#2A1608', 13, o=.2, t='translate(0 8)') + cassette(a))))
    a.add(g('clg-pen', at(146, 346, pen(a))))
    dx, dy = 200, 586; a.add(g('clg-door', rect(dx-59, dy-41, 118, 80, '#BFE6E0', 4, o=.16) + path(f'M{dx-59} {dy-41}H{dx+10}L{dx-30} {dy+39}H{dx-59}Z', '#fff', o=.16)))
    a.add(at(52, 716, plate(a)), at(356, 716, chai(a, 50)), at(322, 722, chai(a, 46)))
    a.add(*(g(f'clg-note n{i}', at(x, y, note(c, i % 2), s=1.15)) for i, (x, y, c) in enumerate(((40, 300, RUST), (372, 306, DEEP), (128, 300, DEEP), (276, 298, RUST)))))
def cover(a):
    a.add(rect(0, 0, 400, 480, a.lin('#176468', DEEP)), *(path(f'M-20 {330-i*30}C120 {250-i*30} 180 {470-i*30} 420 {250-i*30}', 'none', stroke=c, sw=31) for i, c in enumerate((TEAL, MUS, ORG, RUST))))
    t = 'M150 300C120 380 40 330 60 390S180 420 190 370S290 330 300 400S420 420 420 360'; a.add(line(t, '#2A1608', 9, o=.25, t='translate(3 6)'), line(t, '#3A2218', 8), line(t, '#8A6048', 1.6, t='translate(0 -2.4)'))
    a.add(at(206, 206, rect(-140, -84, 290, 184, '#0A2224', 13, o=.35, t='translate(4 10)') + cassette(a, False), r=-9, s=1.12), at(160, 214, pen(a), s=1.05, r=6))
    a.add(at(338, 66, plate(a), s=1.05), at(52, 92, chai(a, 62)), at(340, 356, note(CREAM, 1), s=1.2), at(52, 300, note(MUS), s=1.1))
a = Art(400, 820, 3); scene(a); a.save(OUT+'scene.svg'); a = Art(400, 480, 3); cover(a); a.save(OUT+'cover.svg')
a = Art(240, 40); a.add(rect(0, 18, 240, 4, '#3A2218', 2), *(at(x, 20, circ(0, 0, 18, '#3A2218') + at(0, 0, hub(), s=.68)) for x in (84, 156))); a.save(OUT+'divider.svg')
