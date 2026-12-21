"""Saamaan (saamaan-housewarming-001): original artwork for a modern housewarming invitation built on the first moving
box opened in a new home. A sunny empty room, a stack of kraft boxes, a monstera by the wall and a cat in a box.
Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/saamaan-housewarming-001/assets/.

Every layer of the opening is drawn at full stage size (400 x 600) so the code can stack them and move them by the
same hinge lines. Box B (the one that opens) has its front at x 110..250, y 300..400 and its top face between y 282
and 300 (the back edge 20 right of the front, 18 up); its flaps hinge on that top face. Box C (the cat's) has its
front at x 296..376, y 470..540. The fairy lights hang across the wall from x 8 to 226 near y 60..96."""
import os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'saamaan-housewarming-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''):
    return svg(400, 600, body, defs)
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))
def poly(pts, fill, extra=''):
    return f"<path d='M{' L'.join(f'{f(x)} {f(y)}' for x, y in pts)}Z' fill='{fill}' {extra}/>"

KRAFT, KRAFT_TOP, KRAFT_SIDE, KRAFT_IN, KRAFT_DARK = '#C8955A', '#DDB37C', '#A87642', '#E6C493', '#6E4A2A'
INK, TAPE = '#3A2A20', '#EBD7AE'

def marker_up(x, y, s=1.0):   # the "this side up" mark: two arrows over a bar, in marker
    o = ''
    for dx in (0, 14 * s):
        o += f"<path d='M{f(x + dx)} {f(y + 22 * s)} V{f(y + 4 * s)} M{f(x + dx - 5 * s)} {f(y + 9 * s)} L{f(x + dx)} {f(y + 3 * s)} L{f(x + dx + 5 * s)} {f(y + 9 * s)}' stroke='{INK}' stroke-width='{f(2.2 * s)}' fill='none' stroke-linecap='round' stroke-linejoin='round' opacity='.8'/>"
    return o + f"<path d='M{f(x - 6 * s)} {f(y + 26 * s)} H{f(x + 20 * s)}' stroke='{INK}' stroke-width='{f(2.2 * s)}' stroke-linecap='round' opacity='.8'/>"

def marker_glass(x, y, s=1.0):   # the "fragile" wine glass, in marker
    return (f"<path d='M{f(x - 8 * s)} {f(y)} H{f(x + 8 * s)} Q{f(x + 8 * s)} {f(y + 14 * s)} {f(x)} {f(y + 16 * s)} Q{f(x - 8 * s)} {f(y + 14 * s)} {f(x - 8 * s)} {f(y)}Z "
            f"M{f(x)} {f(y + 16 * s)} V{f(y + 27 * s)} M{f(x - 6 * s)} {f(y + 28 * s)} H{f(x + 6 * s)}' stroke='#B8402E' stroke-width='{f(2 * s)}' fill='none' stroke-linecap='round' stroke-linejoin='round' opacity='.85'/>")

def marker_heart(x, y, s=1.0):
    return f"<path d='M{f(x)} {f(y + 12 * s)} C{f(x - 14 * s)} {f(y + 2 * s)} {f(x - 8 * s)} {f(y - 8 * s)} {f(x)} {f(y - 1 * s)} C{f(x + 8 * s)} {f(y - 8 * s)} {f(x + 14 * s)} {f(y + 2 * s)} {f(x)} {f(y + 12 * s)}Z' stroke='#B8402E' stroke-width='{f(2 * s)}' fill='none' stroke-linejoin='round' opacity='.85'/>"

def leaf(cx, cy, w, h, rot, col, vein):   # a monstera leaf: a heart shape with two notches and a midrib
    return (f"<g transform='translate({f(cx)} {f(cy)}) rotate({f(rot)})'>"
            f"<path d='M0 {f(h * .5)} C{f(-w * .6)} {f(h * .3)} {f(-w * .62)} {f(-h * .45)} {f(-w * .08)} {f(-h * .5)} L0 {f(-h * .38)} L{f(w * .08)} {f(-h * .5)} C{f(w * .62)} {f(-h * .45)} {f(w * .6)} {f(h * .3)} 0 {f(h * .5)}Z' fill='{col}'/>"
            f"<path d='M{f(-w * .54)} {f(-h * .04)} L{f(-w * .24)} {f(-h * .02)} M{f(w * .54)} {f(h * .06)} L{f(w * .26)} {f(h * .05)}' stroke='#F5EBDD' stroke-width='{f(w * .045)}' stroke-linecap='round'/>"
            f"<path d='M0 {f(h * .48)} V{f(-h * .36)}' stroke='{vein}' stroke-width='{f(w * .035)}'/></g>")

def room():   # the empty room: wall, window with curtain and neem outside, floor, the monstera, box A, box C's inside
    d = ("<linearGradient id='wl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FBF4EA'/><stop offset='1' stop-color='#F1E2CE'/></linearGradient>"
         "<linearGradient id='sk' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#BFE2F3'/><stop offset='1' stop-color='#EEF7F2'/></linearGradient>"
         "<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#D7A56C'/><stop offset='1' stop-color='#C38C52'/></linearGradient>"
         "<linearGradient id='sun' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFF6D8' stop-opacity='.55'/><stop offset='1' stop-color='#FFF6D8' stop-opacity='0'/></linearGradient>"
         "<linearGradient id='ct' x1='0' x2='1'><stop offset='0' stop-color='#E2A83A'/><stop offset='.5' stop-color='#F0BE55'/><stop offset='1' stop-color='#D49B2E'/></linearGradient>"
         "<linearGradient id='pot' x1='0' x2='1'><stop offset='0' stop-color='#C9653A'/><stop offset='.5' stop-color='#DC7B4C'/><stop offset='1' stop-color='#B4562F'/></linearGradient>")
    o = ["<rect width='400' height='600' fill='url(#wl)'/>"]
    # window with a neem branch and a cloud outside, a white frame and a sill
    o.append("<rect x='236' y='74' width='124' height='174' rx='4' fill='#FFFFFF'/><rect x='244' y='82' width='108' height='158' fill='url(#sk)'/>")
    o.append("<path d='M262 120 q10 -12 24 -6 q8 -10 20 -2 q14 0 12 12 q-34 4 -56 -4z' fill='#FFFFFF' opacity='.9'/>")
    rnd = random.Random(5)
    o.append("<path d='M352 92 Q318 110 290 104' stroke='#6B5236' stroke-width='3' fill='none'/>")
    for i in range(11):
        t = i / 10; x = 350 - 60 * t; y = 93 + 14 * t - 8 * t * t
        for sgn in (-1, 1):
            o.append(f"<ellipse cx='{f(x)}' cy='{f(y + sgn * 7)}' rx='8' ry='3.2' fill='{rnd.choice(['#5E9C55', '#77B266', '#4E8A48'])}' transform='rotate({f(sgn * 35 + rnd.uniform(-8, 8))} {f(x)} {f(y + sgn * 7)})'/>")
    o.append("<rect x='296' y='82' width='4' height='158' fill='#FFFFFF'/><rect x='244' y='158' width='108' height='4' fill='#FFFFFF'/>")
    o.append("<rect x='228' y='246' width='140' height='10' rx='2' fill='#FFFFFF'/><rect x='228' y='255' width='140' height='3' fill='#E3D3BD'/>")
    # curtain rod and a mustard curtain gathered to the left
    o.append("<rect x='218' y='62' width='158' height='4' rx='2' fill='#8A6440'/><circle cx='218' cy='64' r='4' fill='#8A6440'/><circle cx='376' cy='64' r='4' fill='#8A6440'/>")
    o.append("<path d='M222 66 H254 Q248 140 256 214 Q252 250 246 270 H226 Q220 220 224 170 Q216 120 222 66Z' fill='url(#ct)'/>"
             "<path d='M232 70 Q228 150 234 262 M244 70 Q240 150 242 264' stroke='#C88E26' stroke-width='1.4' fill='none' opacity='.7'/>")
    # a framed picture still leaning, not yet hung: small frame on the floor is too busy; a light switch instead
    o.append("<rect x='30' y='286' width='18' height='26' rx='3' fill='#FFFFFF' stroke='#E3D3BD'/><rect x='36' y='294' width='6' height='10' rx='1.5' fill='#E9DCC8'/>")
    # skirting and the floor with planks
    o.append("<rect x='0' y='462' width='400' height='10' fill='#FFF7EC'/><rect x='0' y='471' width='400' height='2' fill='#E2CDB0'/>")
    o.append("<rect x='0' y='473' width='400' height='127' fill='url(#fl)'/>")
    for y in (494, 520, 552, 590):
        o.append(f"<path d='M0 {y} H400' stroke='#B37E47' stroke-width='1.2' opacity='.6'/>")
    for y0, y1, xs in ((473, 494, (70, 210, 330)), (494, 520, (20, 140, 270, 380)), (520, 552, (95, 230, 350)), (552, 590, (40, 180, 300))):
        for x in xs:
            o.append(f"<path d='M{x} {y0} V{y1}' stroke='#B37E47' stroke-width='1' opacity='.5'/>")
    # sunlight from the window across the floor
    o.append("<path d='M236 473 L364 473 L400 560 L400 600 L196 600Z' fill='url(#sun)'/>")
    # the monstera in a terracotta pot, by the wall on the left
    for cx, cy, w, h, rot, col in [(44, 392, 56, 50, -38, '#3F8A55'), (78, 360, 60, 54, 14, '#4E9B60'), (30, 342, 52, 46, -18, '#5BA86A'), (62, 412, 50, 44, 36, '#367C4B'), (54, 322, 44, 40, -4, '#4E9B60')]:
        o.append(f"<path d='M50 470 Q{f((cx + 50) / 2)} {f((cy + 470) / 2)} {f(cx)} {f(cy + h * .4)}' stroke='#3C7146' stroke-width='3' fill='none'/>")
        o.append(leaf(cx, cy, w, h, rot, col, '#2E6A3E'))
    o.append("<ellipse cx='50' cy='540' rx='40' ry='6' fill='#8A5A30' opacity='.25'/>")
    o.append("<path d='M18 466 H82 L74 538 H26Z' fill='url(#pot)'/><rect x='14' y='460' width='72' height='10' rx='3' fill='#D87447'/>")
    # box A, the big one at the bottom of the stack (front x 60..280, y 410..540)
    o.append("<ellipse cx='176' cy='542' rx='136' ry='9' fill='#7A4E26' opacity='.25'/>")
    o.append(poly([(60, 410), (280, 410), (304, 388), (84, 388)], KRAFT_TOP))
    o.append(poly([(280, 410), (304, 388), (304, 518), (280, 540)], KRAFT_SIDE))
    o.append(poly([(60, 410), (280, 410), (280, 540), (60, 540)], KRAFT))
    o.append("<path d='M60 410 H280' stroke='#E7C590' stroke-width='1.4'/><path d='M84 399 H292' stroke='#B98450' stroke-width='1' opacity='.7'/>")
    o.append(f"<rect x='158' y='410' width='24' height='40' fill='{TAPE}' opacity='.9'/><path d='M158 450 l4 -3 l4 3 l4 -3 l4 3 l4 -3 l4 3' fill='{TAPE}'/>")
    o.append(marker_up(82, 470, 1.1) + marker_glass(246, 468, 1.1))
    o.append("<path d='M60 520 H280' stroke='#B98450' stroke-width='1' opacity='.5'/>")
    # box C's inside and its standing flaps (its front is a separate layer so the cat can hide behind it)
    o.append("<ellipse cx='340' cy='542' rx='50' ry='6' fill='#7A4E26' opacity='.28'/>")
    o.append(poly([(310, 458), (390, 458), (398, 428), (318, 430)], KRAFT_IN))                      # back flap
    o.append(poly([(296, 470), (310, 458), (290, 440), (276, 452)], '#D9B07A'))                      # left flap
    o.append(poly([(376, 470), (390, 458), (404, 446), (392, 460)], '#D9B07A'))                      # right flap
    o.append(poly([(296, 470), (376, 470), (390, 458), (310, 458)], KRAFT_DARK))                      # the dark inside
    return stage(''.join(o), d)

def cat():   # a ginger cat that pops its head out of box C (head centre at 336, 505 before it rises 42)
    cx, cy = 336, 505
    o = [f"<path d='M{cx - 20} {cy - 8} L{cx - 17} {cy - 33} L{cx - 4} {cy - 19}Z' fill='#E39A50'/><path d='M{cx + 20} {cy - 8} L{cx + 17} {cy - 33} L{cx + 4} {cy - 19}Z' fill='#E39A50'/>",
         f"<path d='M{cx - 15} {cy - 12} L{cx - 15} {cy - 26} L{cx - 7} {cy - 18}Z' fill='#F7B9A8'/><path d='M{cx + 15} {cy - 12} L{cx + 15} {cy - 26} L{cx + 7} {cy - 18}Z' fill='#F7B9A8'/>",
         f"<ellipse cx='{cx}' cy='{cy}' rx='23' ry='20' fill='#EBA45A'/>",
         f"<path d='M{cx - 6} {cy - 19} q6 6 12 0 M{cx - 3} {cy - 20} v7 M{cx + 3} {cy - 20} v7' stroke='#C97A34' stroke-width='2' fill='none' stroke-linecap='round'/>",
         f"<path d='M{cx - 23} {cy + 2} q6 -2 9 1 M{cx + 23} {cy + 2} q-6 -2 -9 1' stroke='#C97A34' stroke-width='2' fill='none' stroke-linecap='round'/>",
         f"<ellipse cx='{cx}' cy='{cy + 9}' rx='11' ry='8' fill='#FFF4E6'/>",
         f"<ellipse cx='{cx - 8}' cy='{cy - 2}' rx='3.2' ry='4' fill='#2B2018'/><ellipse cx='{cx + 8}' cy='{cy - 2}' rx='3.2' ry='4' fill='#2B2018'/>",
         f"<circle cx='{cx - 7}' cy='{cy - 3.5}' r='1.2' fill='#FFF'/><circle cx='{cx + 9}' cy='{cy - 3.5}' r='1.2' fill='#FFF'/>",
         f"<path d='M{cx - 2.6} {cy + 4} h5.2 l-2.6 3z' fill='#E7788A'/><path d='M{cx} {cy + 7} q-3 4 -6 2 M{cx} {cy + 7} q3 4 6 2' stroke='#7A4E3A' stroke-width='1.2' fill='none' stroke-linecap='round'/>",
         f"<path d='M{cx - 12} {cy + 6} h-14 M{cx - 12} {cy + 9} l-13 3 M{cx + 12} {cy + 6} h14 M{cx + 12} {cy + 9} l13 3' stroke='#FFF' stroke-width='.9' opacity='.8'/>"]
    return stage(''.join(o))

def boxc_front():   # box C's front and side, and its front flap hanging out
    o = [poly([(376, 470), (390, 458), (390, 528), (376, 540)], KRAFT_SIDE), poly([(296, 470), (376, 470), (376, 540), (296, 540)], KRAFT),
         poly([(296, 470), (376, 470), (380, 488), (292, 488)], '#D4A066'), "<path d='M296 470 H376' stroke='#9C6C3C' stroke-width='1.4'/>",
         marker_heart(336, 510, .95)]
    return stage(''.join(o))

def boxb_back():   # the inside of box B, seen once the lid opens
    d = "<linearGradient id='in' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#5A3A20'/><stop offset='1' stop-color='#7E5632'/></linearGradient>"
    return stage(poly([(110, 300), (250, 300), (270, 282), (130, 282)], 'url(#in)'), d)

def boxb_flaps():   # box B's back and side flaps standing open (the code grows them up from the top face)
    o = [poly([(130, 282), (270, 282), (280, 248), (140, 250)], KRAFT_IN), "<path d='M130 282 H270' stroke='#B98450' stroke-width='1.2'/>",
         poly([(110, 300), (130, 282), (102, 258), (82, 276)], '#D9B07A'), poly([(250, 300), (270, 282), (300, 266), (280, 284)], '#D9B07A'),
         "<path d='M110 300 L130 282 M250 300 L270 282' stroke='#B98450' stroke-width='1.2'/>"]
    return stage(''.join(o))

def boxb_front():   # box B's front and side, sitting on box A
    o = ["<path d='M108 402 H276 L300 386 H130Z' fill='#7A4E26' opacity='.2'/>",
         poly([(250, 300), (270, 282), (270, 382), (250, 400)], KRAFT_SIDE), poly([(110, 300), (250, 300), (250, 400), (110, 400)], KRAFT),
         "<path d='M110 300 H250' stroke='#E7C590' stroke-width='1.4'/>",
         marker_up(126, 340, .9), marker_heart(222, 352, 1.05),
         f"<path d='M156 370 h44' stroke='{INK}' stroke-width='2' stroke-linecap='round' opacity='.55'/><path d='M156 380 h28' stroke='{INK}' stroke-width='2' stroke-linecap='round' opacity='.55'/>"]
    return stage(''.join(o))

def boxb_flap():   # box B's front flap, folded down over the front once it opens (grown down from the rim)
    return stage(poly([(110, 300), (250, 300), (256, 336), (104, 336)], '#D4A066') + "<path d='M110 300 H250' stroke='#9C6C3C' stroke-width='1.6'/><path d='M104 336 H256' stroke='#B98450' stroke-width='1'/>")

def boxb_lid():   # box B closed: its top face with the seam where the flaps meet
    return stage(poly([(110, 300), (250, 300), (270, 282), (130, 282)], KRAFT_TOP) + "<path d='M120 291 H260' stroke='#A87642' stroke-width='1.2'/><path d='M110 300 H250' stroke='#E7C590' stroke-width='1.4'/>")

def boxb_tape():   # the packing tape over the seam, with its ends folded down the sides
    return stage(poly([(116, 286), (264, 286), (264, 296), (116, 296)], TAPE, "opacity='.95'") + poly([(110, 296), (118, 288), (118, 304), (110, 312)], TAPE, "opacity='.95'")
                 + poly([(258, 288), (266, 288), (266, 306), (258, 312)], TAPE, "opacity='.95'") + "<path d='M116 289 H264' stroke='#FFF6DF' stroke-width='1.2' opacity='.8'/>")

LIGHT = [(8, 58), (118, 98), (226, 60)]
def bulbs():
    pts = []
    for i in range(13):
        t = i / 12
        x = 8 + 218 * t
        y = 58 + (98 - 58) * (1 - (2 * t - 1) ** 2) + (2 if t > .5 else 0) * t
        pts.append((x, y + 3))
    return pts
def lights_wire():   # the fairy-light string with its bulbs unlit
    o = ["<path d='M8 58 Q118 138 226 60' stroke='#6B5640' stroke-width='1.4' fill='none'/>"]
    for i, (x, y) in enumerate(bulbs()):
        o.append(f"<rect x='{f(x - 1.6)}' y='{f(y - 3)}' width='3.2' height='4' fill='#6B5640'/><ellipse cx='{f(x)}' cy='{f(y + 4)}' rx='3.4' ry='4.6' fill='#EDE0C8'/>")
    return stage(''.join(o))
def lights_glow():   # the same bulbs lit, with a warm glow
    d = "<radialGradient id='gl' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFE29A' stop-opacity='.75'/><stop offset='1' stop-color='#FFE29A' stop-opacity='0'/></radialGradient>"
    cols = ['#FFD45E', '#FF9E7A', '#FFF1A8', '#9FE0C8']
    o = []
    for i, (x, y) in enumerate(bulbs()):
        o.append(f"<circle cx='{f(x)}' cy='{f(y + 4)}' r='13' fill='url(#gl)'/><ellipse cx='{f(x)}' cy='{f(y + 4)}' rx='3.4' ry='4.6' fill='{cols[i % 4]}'/><ellipse cx='{f(x - 1)}' cy='{f(y + 2.6)}' rx='1.1' ry='1.6' fill='#FFF' opacity='.8'/>")
    return stage(''.join(o), d)

def band():   # page divider: a strip of packing tape with a small heart in marker (240 x 30)
    return svg(240, 30, f"<path d='M4 9 l4 -3 l4 3 V21 l-4 3 l-4 -3Z' fill='{TAPE}'/><rect x='8' y='6' width='224' height='18' fill='{TAPE}'/><path d='M228 6 l4 3 l4 -3 l4 3 V21 l-4 3 l-4 -3 l-4 3Z' fill='{TAPE}'/>"
               f"<path d='M10 9 H230' stroke='#FFF6DF' stroke-width='1.4' opacity='.8'/>" + marker_heart(120, 11, .75))

def box_icon():   # a small open box with the cat for the cover and the closing (200 x 180)
    o = [poly([(30, 70), (170, 70), (186, 56), (46, 56)], KRAFT_DARK), poly([(46, 56), (186, 56), (194, 24), (54, 26)], KRAFT_IN),
         poly([(30, 70), (46, 56), (20, 34), (4, 48)], '#D9B07A'), poly([(170, 70), (186, 56), (198, 40), (184, 54)], '#D9B07A')]
    c = cat(); inner = c[c.index('</defs>') + 7:-6]
    o.append(f"<g transform='translate(-232 -456) scale(1)'><svg x='0' y='0' width='400' height='600' viewBox='0 0 400 600'>{inner}</svg></g>".replace("translate(-232 -456) scale(1)", "translate(-236 -440)"))
    o += [poly([(170, 70), (186, 56), (186, 150), (170, 166)], KRAFT_SIDE), poly([(30, 70), (170, 70), (170, 166), (30, 166)], KRAFT),
          poly([(30, 70), (170, 70), (176, 94), (24, 94)], '#D4A066'), "<path d='M30 70 H170' stroke='#9C6C3C' stroke-width='1.6'/>", marker_heart(100, 124, 1.3)]
    return svg(200, 180, ''.join(o))

save('room.svg', room()); save('cat.svg', cat()); save('boxc-front.svg', boxc_front())
save('boxb-back.svg', boxb_back()); save('boxb-flaps.svg', boxb_flaps()); save('boxb-front.svg', boxb_front()); save('boxb-flap.svg', boxb_flap())
save('boxb-lid.svg', boxb_lid()); save('boxb-tape.svg', boxb_tape()); save('lights-wire.svg', lights_wire()); save('lights-glow.svg', lights_glow())
save('band.svg', band()); save('box.svg', box_icon())
