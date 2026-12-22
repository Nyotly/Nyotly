"""Parent teacher meeting (parent-teacher-meeting-001): a ruled notebook page; each sticky note peels off an answer; the chairs move in to the table."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/parent-teacher-meeting-001/assets/')
INK, MARG = '#1D3E9E', '#F07F93'; F = 'font-family="Kalam,Comic Sans MS,cursive" font-weight="700" text-anchor="middle"'
def txt(x, y, s, t, c=INK): return f'<text x="{x}" y="{y}" {F} font-size="{s}" fill="{c}">{t}</text>'
def ink(d, w=2.4, c=INK): return line(d, c, w)
def fill(d, c): return path(d, c, o=.95)
def paper(a, W, H, margin=42, step=28, y0=30): return rect(0, 0, W, H, '#FAFCFF') + path(''.join(f'M0 {y}H{W}' for y in range(y0, H, step)), stroke='#BFD3F2', sw=1.1) + (path(f'M{margin} 0V{H}M{margin+4} 0V{H}', stroke=MARG, sw=1, so=.75) if margin else '')
# ── ink drawings, a loose colour patch behind a pen line ──
def clock_(): return circ(2, 2, 19, '#FFE27A') + circ(0, 0, 19, 'none', stroke=INK, sw=2.6) + ink('M0 -11V0L9 5') + ''.join(circ(*pt(14.5, i * 90), 1.3, INK) for i in range(4)) + ink('M-17 -17l-5 -5M17 -17l5 -5')
def diary_(): return fill('M-14 -17H19V21H-14Z', '#FF9FB2') + ink('M-17 -20H13Q16 -20 16 -17V18H-14Q-18 18 -18 14V-16Q-18 -20 -14 -20M-18 14Q-18 10 -14 10H16') + ink('M-8 -11H8M-8 -5H4', 2) + path('M8 10V24L11.5 20L15 24V10Z', '#FF5C7A', stroke=INK, sw=1.4)
def ask_(): return fill('M-20 -16H24V12H-2L-10 22V12H-20Z', '#9BE3C4') + ink('M-20 -19H18Q22 -19 22 -15V7Q22 11 18 11H-3L-13 20V11H-19Q-23 11 -23 7V-15Q-23 -19 -19 -19') + ink('M-14 -6a4.5 4.5 0 1 1 6 4.4q-1.6 1 -1.6 3', 2.4) + circ(-9.4, 6, 1.6, INK) + ink('M5 -6a4.5 4.5 0 1 1 6 4.4q-1.6 1 -1.6 3', 2.4) + circ(9.6, 6, 1.6, INK)
def together_(): return ''.join(at(x, y, circ(1.5, 1.5, r, c) + circ(0, 0, r, 'none', stroke=INK, sw=2.4) + ink(f'M{-r*.4} {r*.2}q{r*.4} {r*.45} {r*.8} 0', 1.8) + circ(-r * .35, -r * .2, 1.2, INK) + circ(r * .35, -r * .2, 1.2, INK) + h) for x, y, r, c, h in ((-21, -3, 12, '#FFD0A8', ink('M-11 -5Q-2 -20 11 -5', 2.6)), (21, -3, 12, '#F6BE94', ink('M-12 1Q-14 -15 0 -13Q14 -15 12 1M-11 2V12M11 2V12', 2.4)), (0, 8, 9.5, '#FFD9B8', ink('M-5 -8Q-7 -16 -11 -15M5 -8Q7 -16 11 -15', 2.4) + circ(-5, -9, 2, '#FF5C7A') + circ(5, -9, 2, '#FF5C7A')))) 
TIPS = (('#FFE36B', '#F2CB34', 'When?', 'Pick your', '10 minutes', clock_), ('#FFA9C0', '#F284A3', 'Bring what?', 'The school', 'diary, please', diary_), ('#9FE8CB', '#6FCFA9', 'Ask what?', 'Write down', 'two questions', ask_), ('#A9D8FF', '#7FBDF0', 'Who comes?', 'You and', 'your child', together_))
def sticky(a, i, c, d, q, cls=''):   # 142 x 126, centred
    f = a.lin(c, c, d, a=60); return path('M-66 67Q0 60 70 70L66 58H-64Z', '#1B2D60', o=.22) + path('M-71 -63H71V44Q64 58 50 63Q-10 60 -71 65Z', f) + path('M71 44Q62 49 52 47Q54 57 50 63Q64 58 71 44Z', d) + rect(-71, -63, 142, 17, d, o=.35) + txt(0, 8, 25 if len(q) < 10 else 21.5, q, '#22305E') + ink('M-34 20q17 5 34 0t34 0', 2.2, '#22305E')
def chair(c, s=1, h=1):   # side view, faces right; back leg stands on (0,0)
    return at(0, 0, fill('M-1 -96H9V-52H-1Z', c) + fill('M0 -54H48V-44H0Z', c) + ink('M-3 -98V0M-3 -98q5 -5 10 0V-52M-3 -53H44q5 4 0 9H-3M41 -44V0M-3 -20H41M3 -80V-68', 2.8), s=s * h, sx=None if s > 0 else 1)
def mirror(x, y, art): return at(x, y, art, sx=-1)
def table(a, W=150):   # top centre at (0,-72), stands on (0,0)
    o = fill(f'M{-W/2+3} -70H{W/2+4}V-60H{-W/2+3}Z', '#FFC98C') + ink(f'M{-W/2} -72H{W/2}V-63H{-W/2}ZM{-W/2+12} -63L{-W/2+6} 0M{W/2-12} -63L{W/2-6} 0M{-W/2+9} -36H{W/2-9}', 2.8)
    return o + at(W * .39, -72, fill('M-8 -20H10L8 0H-6Z', '#9BE3C4') + ink('M-10 -21H8L6 0H-8ZM-6 -21L-10 -38M-1 -21V-42M4 -21L9 -37', 2.4) + path('M-12 -37L-10 -44L-7 -38ZM-3 -41L-1 -48L1 -41ZM6 -37L10 -43L11 -36Z', INK))
def report(a, tick=''):   # the report book held up over the table, centred
    return at(0, 0, path('M-34 -22Q-16 -32 0 -20Q16 -32 34 -22V22Q16 12 0 24Q-16 12 -34 22Z', '#fff') + ink('M-34 -22Q-16 -32 0 -20Q16 -32 34 -22V22Q16 12 0 24Q-16 12 -34 22ZM0 -20V24', 2.6) + ''.join(ink(f'M-27 {y}q10 -5 20 0', 1.8, '#7E9BDD') for y in (-14, -6, 2, 10)) + tick)
TICKS = ink('M8 -12l4 4l9 -11', 3, '#1F9C63') + ink('M8 1l4 4l9 -11', 3, '#1F9C63') + at(17, 12, star5(6, '#FF9E1B'))
def floor(x1, x2, y): return ink(f'M{x1} {y}Q{(x1+x2)/2} {y+4} {x2} {y}', 2.4) + ''.join(ink(f'M{x} {y+7}l-9 7', 1.6, '#8FA8E3') for x in range(int(x1) + 18, int(x2) - 6, 19))
def plane(): return fill('M-24 2L28 -18L4 18L-2 6Z', '#CFE4FF') + ink('M-26 0L28 -20L4 18L-4 5ZM28 -20L-4 5L-6 18L4 8', 2.4)
def bulbdoodle(): return fill('M-10 -8A12 12 0 0 1 14 -8Q14 0 7 6V12H-3V6Q-10 0 -10 -8Z', '#FFE27A') + ink('M-12 -10A12 12 0 0 1 12 -10Q12 -2 5 4V11H-5V4Q-12 -2 -12 -10M-4 15H4M0 -27V-31M-17 -20l-4 -3M17 -20l4 -3', 2.4)
def scene(a):
    a.add(paper(a, 400, 820), *(circ(21, y, 8, '#D9E4F6') + path(f'M13 {y}A8 8 0 0 1 29 {y}', stroke='#A8BCDF', sw=1.4) for y in (150, 440, 770)))
    for i, (c, d, q, l1, l2, art) in enumerate(TIPS):
        x, y = (124, 291)[i % 2], (287, 428)[i // 2]; a.add(at(x, y, path('M-66 -56Q0 -61 66 -57Q70 0 66 57Q0 61 -66 57Q-70 0 -66 -56Z', '#fff', o=.9) + ink('M-66 -56Q0 -61 66 -57Q70 0 66 57Q0 61 -66 57Q-70 0 -66 -56', 1.8, '#8FA8E3') + at(0, -22, art()) + txt(0, 22, 18.5, l1) + txt(0, 44, 18.5, l2)))
    a.add(g('air', at(352, 545, plane(), s=.7), line('M322 556q-22 14 -40 2t-34 6', '#8FA8E3', 1.8, dash='5 6')), at(84, 552, bulbdoodle(), s=.8))
    a.add(floor(62, 380, 706), at(222, 706, table(a)), g('rep', at(218, 611, report(a, g('tk', TICKS)))))
    a.add(g('chL', at(86, 706, chair('#FF9FB2'))), g('chR', mirror(358, 706, chair('#8CC8FF'))), g('chC', at(196, 706, fill('M-14 -58H20V-34H-14Z', '#FFE27A') + fill('M-18 -34H24V-26H-18Z', '#FFE27A') + ink('M-17 -60Q0 -65 17 -60V-34H-17ZM-21 -34H21V-27H-21ZM-17 -27V0M17 -27V0M-7 -52V-40M0 -53V-40M7 -52V-40', 2.6))))
    for i, (c, d, q, l1, l2, art) in enumerate(TIPS):
        x, y = (124, 291)[i % 2], (287, 428)[i // 2]; a.add(g(f'st st{i}', at(x, y, sticky(a, i, c, d, q), r=(-2, 2.4, 1.6, -1.8)[i]), tap=True))
def meet(a):   # the finished meeting: chairs in, three cups, ticks, bunting of notes; floor centre at (0,0), about 330 wide
    o = floor(-165, 165, 0) + at(0, 0, table(a, 160)) + at(4, -99, report(a, TICKS), s=1.12) + at(-112, 0, chair('#FF9FB2'), s=1.05) + mirror(112, 0, at(0, 0, chair('#8CC8FF'), s=1.05))
    o += at(-14, 0, fill('M-14 -58H20V-34H-14Z', '#FFE27A') + fill('M-18 -34H24V-26H-18Z', '#FFE27A') + ink('M-17 -60Q0 -65 17 -60V-34H-17ZM-21 -34H21V-27H-21ZM-17 -27V0M17 -27V0M-7 -52V-40M0 -53V-40M7 -52V-40', 2.6))
    return o + ''.join(at(x, -72, path('M-7 -13H7L5 0H-5Z', '#fff') + ink('M-7 -13H7L5 0H-5ZM7 -10q6 0 5 4t-6 3M-3 -18q-3 -4 0 -7M3 -18q-3 -4 0 -7', 2)) for x in (-69, -47))
def corner_note(c, d, s, r, x, y, a): return at(x, y, path('M-30 32Q0 28 34 34L30 26H-28Z', '#1B2D60', o=.2) + path('M-32 -30H32V20Q28 28 22 30Q-6 28 -32 31Z', a.lin(c, d, a=60)) + path('M32 20Q27 23 22 21Q23 26 22 30Q28 28 32 20Z', d) + ink('M-20 -14H18M-20 -4H12M-20 6H16', 2.2, '#22305E'), s=s, r=r)
def cover(a):
    a.add(paper(a, 400, 820), at(214, 806, meet(a), s=1.0), corner_note('#FFE36B', '#F2CB34', 1, -7, 28, 646, a), corner_note('#FFA9C0', '#F284A3', .9, 8, 374, 632, a), at(346, 70, plane(), s=.85), line('M314 84q-26 18 -46 4t-40 6', '#8FA8E3', 1.8, dash='5 6'))
def wide(a):
    a.add(paper(a, 1440, 900, 96, 32, 36), *(circ(46, y, 13, '#D9E4F6') for y in (150, 450, 750)), at(420, 790, meet(a), s=1.95), corner_note('#FFE36B', '#F2CB34', 1.9, -6, 210, 220, a), corner_note('#FFA9C0', '#F284A3', 1.9, 5, 370, 180, a), corner_note('#9FE8CB', '#6FCFA9', 1.9, -3, 530, 226, a), corner_note('#A9D8FF', '#7FBDF0', 1.9, 6, 680, 176, a), at(1310, 150, plane(), s=1.7), line('M1250 176q-60 44 -110 12t-96 14', '#8FA8E3', 2.6, dash='8 9'), at(1330, 770, bulbdoodle(), s=1.7))
for n, f, w, h in (('scene', scene, 400, 820), ('cover', cover, 400, 820), ('wide', wide, 1440, 900)): a = Art(w, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(ink('M4 26q14 -12 28 0t28 0t28 0', 2.4), ink('M152 26q14 -12 28 0t28 0t28 0', 2.4), at(120, 20, circ(1.5, 1.5, 15, '#FFE27A') + ink('M0 -15A15 15 0 1 1 -1 -15M-7 0l5 6l10 -12', 2.8))); a.save(OUT + 'divider.svg')
