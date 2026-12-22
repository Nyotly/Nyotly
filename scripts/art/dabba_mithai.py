"""Dabba (dabba-birthday-001): original artwork for a birthday told as a box of mithai, seen from above on a peacock-green
block-printed tablecloth. Closed: a rani-pink sweet-shop box with gold borders, corner paisleys and a cream label, tied
with red-and-white string and a bow. Open: a gold foil tray of motichoor laddoos in paper cups, pistachio barfi, kaju
katli with silver leaf, pedas and jalebis round a small card in the middle (the name goes on it in code).
Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/dabba-birthday-001/assets/.

Every stage layer is 400 x 600 and drawn in its final place. Box x 40..360, y 90..530; lid x 34..366, y 84..536; the lid
label is x 120..280, y 170..290; the card in the tray is x 110..290, y 252..368. The two sweets that are taken out are
their own layers (pivots printed below for the CSS)."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'dabba-birthday-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

PINK, PINK_D, PINK_L, GOLD, GOLD_D, CREAM, PEA, PEA_D, SAFF = '#D6246E', '#9E1450', '#F25C97', '#E9B949', '#B8862B', '#FFF6E4', '#0F4C4A', '#0A3533', '#F39A1E'
LAD, LAD_D, LAD_L = '#F28A1A', '#D86A0C', '#FFB347'
PIST, PIST_D = '#9CC26A', '#6E9A40'

GOLD_DEFS = ("<linearGradient id='foil' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#F7DE8E'/><stop offset='.45' stop-color='#E2B54E'/>"
             "<stop offset='.7' stop-color='#F4D27A'/><stop offset='1' stop-color='#C9962F'/></linearGradient>"
             "<linearGradient id='varq' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#FFFFFF'/><stop offset='.5' stop-color='#D9DCE0'/><stop offset='1' stop-color='#F4F5F7'/></linearGradient>"
             "<radialGradient id='lad' cx='.38' cy='.34' r='.7'><stop offset='0' stop-color='#FFC060'/><stop offset='.55' stop-color='#F28A1A'/><stop offset='1' stop-color='#C85E08'/></radialGradient>")

def cloth():
    d = ("<radialGradient id='tc' cx='.5' cy='.45' r='.8'><stop offset='0' stop-color='#17625F'/><stop offset='1' stop-color='#0A3533'/></radialGradient>")
    buti = lambda x, y: f"<g opacity='.22' transform='translate({x} {y})'>" + ''.join(f"<ellipse cx='0' cy='-5' rx='2.6' ry='5' fill='{SAFF}' transform='rotate({a})'/>" for a in (0, 90, 180, 270)) + f"<circle r='1.8' fill='{CREAM}'/></g>"
    d += f"<pattern id='bt' width='44' height='88' patternUnits='userSpaceOnUse' x='-12' y='-26'>{buti(22, 22)}{buti(0, 66)}{buti(44, 66)}</pattern>"
    o = ["<rect width='400' height='600' fill='url(#tc)'/><rect width='400' height='600' fill='url(#bt)'/>"]
    o.append(f"<rect x='8' y='8' width='384' height='584' fill='none' stroke='{SAFF}' stroke-width='1.2' stroke-dasharray='2 5' opacity='.45'/>")
    return ''.join(o), d

def cup(x, y, r, c='#FFF3D6', e='#E3C98E'):   # a crinkled paper cup seen from above
    pts = []
    for i in range(36):
        a = i / 36 * 2 * math.pi; rr = r if i % 2 else r * .9
        pts.append(f"{f(x + rr * math.cos(a))},{f(y + rr * math.sin(a))}")
    return f"<polygon points='{' '.join(pts)}' fill='{c}' stroke='{e}' stroke-width='.8'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .72)}' fill='none' stroke='{e}' stroke-width='.7'/>"

def laddoo(x, y, r, seed):
    rnd = random.Random(seed)
    o = [f"<circle cx='{f(x + 2)}' cy='{f(y + 3)}' r='{f(r)}' fill='#7A3A06' opacity='.25'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='url(#lad)'/>"]
    for _ in range(30):   # the tiny boondi pearls
        a = rnd.uniform(0, 2 * math.pi); rr = r * math.sqrt(rnd.uniform(0, .86))
        px, py = x + rr * math.cos(a), y + rr * math.sin(a)
        o.append(f"<circle cx='{f(px)}' cy='{f(py)}' r='{f(rnd.uniform(1.3, 2.1))}' fill='{rnd.choice([LAD_L, LAD_D, '#FFD08A'])}' opacity='.8'/>")
    for _ in range(3):    # pistachio and melon seeds
        a = rnd.uniform(0, 2 * math.pi); rr = r * rnd.uniform(.1, .55)
        px, py = x + rr * math.cos(a), y + rr * math.sin(a)
        o.append(f"<ellipse cx='{f(px)}' cy='{f(py)}' rx='3' ry='1.3' fill='{PIST}' transform='rotate({rnd.randint(0, 180)} {f(px)} {f(py)})'/>")
    o.append(f"<ellipse cx='{f(x - r * .35)}' cy='{f(y - r * .4)}' rx='{f(r * .3)}' ry='{f(r * .18)}' fill='#FFE9C0' opacity='.55' transform='rotate(-35 {f(x - r * .35)} {f(y - r * .4)})'/>")
    return ''.join(o)

def katli(x, y, s, seed):   # a kaju katli diamond with silver leaf
    rnd = random.Random(seed)
    o = [f"<path d='M{f(x)} {f(y - s + 2)} L{f(x + s + 2)} {f(y + 2)} L{f(x)} {f(y + s + 2)} L{f(x - s + 2)} {f(y + 2)}Z' fill='#8A7A5C' opacity='.3'/>",
         f"<path d='M{f(x)} {f(y - s)} L{f(x + s)} {f(y)} L{f(x)} {f(y + s)} L{f(x - s)} {f(y)}Z' fill='#F1E2C2'/>",
         f"<path d='M{f(x)} {f(y - s + 3)} L{f(x + s - 3)} {f(y)} L{f(x)} {f(y + s - 3)} L{f(x - s + 3)} {f(y)}Z' fill='url(#varq)'/>"]
    for _ in range(5):   # creases in the silver leaf
        a = rnd.uniform(-s * .5, s * .5); b = rnd.uniform(-s * .4, s * .4)
        o.append(f"<path d='M{f(x + a - 4)} {f(y + b)} l{f(rnd.uniform(5, 9))} {f(rnd.uniform(-3, 3))}' stroke='#B8BCC2' stroke-width='.6'/>")
    return ''.join(o)

def barfi(x, y, s, seed):   # a pistachio barfi square with silver leaf and a pistachio sliver
    rnd = random.Random(seed)
    return (f"<rect x='{f(x - s / 2 + 2)}' y='{f(y - s / 2 + 3)}' width='{s}' height='{s}' rx='3' fill='#3E5A20' opacity='.3'/>"
            f"<rect x='{f(x - s / 2)}' y='{f(y - s / 2)}' width='{s}' height='{s}' rx='3' fill='{PIST}'/>"
            f"<rect x='{f(x - s / 2 + 3)}' y='{f(y - s / 2 + 3)}' width='{s - 6}' height='{s - 6}' rx='2' fill='#C5DC9E'/>"
            f"<rect x='{f(x - s / 2 + 6)}' y='{f(y - s / 2 + 6)}' width='{s - 12}' height='{s - 12}' rx='1.5' fill='url(#varq)' opacity='.85'/>"
            f"<ellipse cx='{f(x + rnd.uniform(-3, 3))}' cy='{f(y)}' rx='5' ry='2' fill='{PIST_D}' transform='rotate({rnd.randint(20, 160)} {f(x)} {f(y)})'/>")

def peda(x, y, r):
    return (f"<circle cx='{f(x + 2)}' cy='{f(y + 3)}' r='{f(r)}' fill='#5A3410' opacity='.28'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='#D9A866'/>"
            f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .78)}' fill='#C99252'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .42)}' fill='#E7BE84'/>"
            f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .16)}' fill='{SAFF}'/>" +
            ''.join(f"<path d='M{f(x + r * .6 * math.cos(a))} {f(y + r * .6 * math.sin(a))} l{f(r * .2 * math.cos(a))} {f(r * .2 * math.sin(a))}' stroke='#A8743A' stroke-width='1.2' stroke-linecap='round'/>" for a in [i * math.pi / 6 for i in range(12)]))

def jalebi(x, y, r):
    pts = []
    for i in range(60):
        t = i / 59; a = t * 4.2 * math.pi; rr = r * (.15 + .85 * t)
        pts.append(f"{f(x + rr * math.cos(a))},{f(y + rr * math.sin(a))}")
    p = ' '.join(pts)
    return (f"<polyline points='{p}' fill='none' stroke='#8A3E05' stroke-width='7' stroke-linecap='round' stroke-linejoin='round' opacity='.3' transform='translate(2 3)'/>"
            f"<polyline points='{p}' fill='none' stroke='#E86A0E' stroke-width='6.5' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<polyline points='{p}' fill='none' stroke='#FFB04A' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' opacity='.8'/>")

LAD_ROWS = [(x, y) for y in (148, 214) for x in (85, 142.5, 200, 257.5, 315)]
TAKEN_LAD = (200, 148)
KAT_ROW = [(x, 408) for x in (85, 142.5, 200, 257.5, 315)]
TAKEN_KAT = (257.5, 408)

def tray(empty_center=False):
    cb, cd = cloth()
    o = [cb]
    o.append("<rect x='46' y='98' width='320' height='440' rx='8' fill='#04201F' opacity='.5'/>")   # the box's shadow
    o.append(f"<rect x='40' y='90' width='320' height='440' rx='8' fill='{PINK}'/><rect x='40' y='90' width='320' height='440' rx='8' fill='none' stroke='{PINK_D}' stroke-width='2'/>")
    o.append(f"<rect x='48' y='98' width='304' height='424' rx='5' fill='{PINK_D}'/>")   # the inside of the walls
    o.append("<rect x='54' y='104' width='292' height='412' rx='4' fill='url(#foil)'/>")
    for k in range(0, 412, 6): o.append(f"<path d='M54 {104 + k} h292' stroke='#FFFFFF' stroke-width='.5' opacity='.12'/>")
    o.append("<rect x='54' y='104' width='292' height='412' rx='4' fill='none' stroke='#A97A22' stroke-width='1.5'/>")
    # dividers in the foil
    for y in (246, 374): o.append(f"<path d='M58 {y} h284' stroke='#B8862B' stroke-width='1.4'/><path d='M58 {y + 1.5} h284' stroke='#FFF0B8' stroke-width='.8'/>")
    # laddoos in paper cups (the middle one of the top row is taken later; its empty cup stays)
    for i, (x, y) in enumerate(LAD_ROWS):
        o.append(cup(x, y, 28))
        if (x, y) != TAKEN_LAD or empty_center: o.append(laddoo(x, y, 21, i))
    # barfi beside the card
    for i, (x, y) in enumerate([(81, 283), (81, 337), (319, 283), (319, 337)]): o.append(barfi(x, y, 40, 20 + i))
    # kaju katli (one is taken later) and a row of pedas and jalebis
    for i, (x, y) in enumerate(KAT_ROW):
        if (x, y) != TAKEN_KAT or empty_center: o.append(katli(x, y, 25, 40 + i))
        else: o.append(''.join(f"<circle cx='{f(x + dx)}' cy='{f(y + dy)}' r='1.1' fill='#F1E2C2'/>" for dx, dy in [(-6, 3), (4, -5), (8, 6), (-2, -9), (1, 10)]))
    for i, x in enumerate((85, 142.5, 200, 257.5, 315)):
        o.append(cup(x, 474, 27, '#FFF0D8', '#E0C38A'))
        o.append(peda(x, 474, 19) if i % 2 == 0 else jalebi(x, 474, 18))
    # the card in the middle (x 110..290, y 252..368)
    o.append("<rect x='113' y='256' width='180' height='116' rx='6' fill='#6E4A10' opacity='.3'/>")
    o.append(f"<rect x='110' y='252' width='180' height='116' rx='6' fill='{CREAM}'/><rect x='116' y='258' width='168' height='104' rx='4' fill='none' stroke='{GOLD}' stroke-width='1.4'/>")
    for (x, y) in [(122, 264), (278, 264), (122, 356), (278, 356)]: o.append(f"<circle cx='{x}' cy='{y}' r='2' fill='{PINK}'/>")
    if empty_center:   # for the emblem: a small lotus on the card in place of the name
        o.append(lotus(200, 316, 1.3))
    return stage(''.join(o), cd + GOLD_DEFS)

def lotus(x, y, s, cs=None):
    o = []
    for a, c in zip((-50, 50, -25, 25, 0), cs or (PINK_L, PINK_L, PINK, PINK, PINK)):
        o.append(f"<ellipse cx='{f(x)}' cy='{f(y - 10 * s)}' rx='{f(5 * s)}' ry='{f(12 * s)}' fill='{c}' transform='rotate({a} {f(x)} {f(y)})'/>")
    o.append(f"<path d='M{f(x - 16 * s)} {f(y + 2 * s)} q{f(16 * s)} {f(8 * s)} {f(32 * s)} 0' stroke='{GOLD_D}' stroke-width='{f(1.6 * s)}' fill='none' stroke-linecap='round'/>")
    return ''.join(o)

def paisley(x, y, s, rot):
    return (f"<g transform='translate({f(x)} {f(y)}) rotate({rot}) scale({s})'>"
            f"<path d='M0 0 C14 -2 18 -16 8 -22 C-2 -27 -14 -16 -10 -4 C-8 2 -4 4 0 0Z' fill='none' stroke='{GOLD}' stroke-width='1.6'/>"
            f"<circle cx='3' cy='-12' r='3.2' fill='{GOLD}'/><path d='M-4 -4 q2 -6 8 -6' stroke='{GOLD}' stroke-width='1' fill='none'/></g>")

def lid():
    d = (f"<linearGradient id='lp' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{PINK_L}'/><stop offset='.5' stop-color='{PINK}'/><stop offset='1' stop-color='#B81A5C'/></linearGradient>"
         f"<pattern id='ld' width='14' height='14' patternUnits='userSpaceOnUse'><circle cx='7' cy='7' r='1' fill='{GOLD}' opacity='.45'/></pattern>")
    o = ["<rect x='42' y='94' width='332' height='452' rx='9' fill='#04201F' opacity='.5'/>",
         "<rect x='34' y='84' width='332' height='452' rx='9' fill='url(#lp)'/><rect x='34' y='84' width='332' height='452' rx='9' fill='url(#ld)'/>",
         f"<rect x='34' y='84' width='332' height='452' rx='9' fill='none' stroke='{PINK_D}' stroke-width='2'/>",
         f"<rect x='46' y='96' width='308' height='428' rx='5' fill='none' stroke='{GOLD}' stroke-width='3'/>",
         f"<rect x='53' y='103' width='294' height='414' rx='3' fill='none' stroke='{GOLD}' stroke-width='1'/>"]
    for i in range(29):   # gold scallops along the inner border, top and bottom
        x = 60 + i * 10
        o.append(f"<path d='M{x} 103 q5 7 10 0' stroke='{GOLD}' stroke-width='1' fill='none'/><path d='M{x} 517 q5 -7 10 0' stroke='{GOLD}' stroke-width='1' fill='none'/>")
    for (x, y, r) in [(76, 128, 135), (324, 128, 225), (76, 492, 45), (324, 492, 315)]: o.append(paisley(x, y, 1.4, r))
    # the cream label (x 120..280, y 170..290), lettered in code
    o.append(f"<ellipse cx='200' cy='230' rx='86' ry='66' fill='{GOLD}'/><ellipse cx='200' cy='230' rx='80' ry='60' fill='{CREAM}'/>"
             f"<ellipse cx='200' cy='230' rx='74' ry='54' fill='none' stroke='{PINK}' stroke-width='1' stroke-dasharray='2 3'/>")
    o.append(lotus(200, 352, 1.5, ('#F6D27A', '#F6D27A', GOLD, GOLD, '#FFF1C4')))
    for k in range(-2, 3):
        if k: o.append(f"<circle cx='{200 + k * 18}' cy='378' r='2' fill='{GOLD}'/>")
    return stage(''.join(o), d)

def string():   # red-and-white string round the box with a bow at (285, 400)
    def cord(d, w=3.4):
        return (f"<path d='{d}' fill='none' stroke='#5A0A14' stroke-width='{w + 1.6}' stroke-linecap='round' opacity='.35' transform='translate(1.5 2)'/>"
                f"<path d='{d}' fill='none' stroke='#C8102E' stroke-width='{w}' stroke-linecap='round'/>"
                f"<path d='{d}' fill='none' stroke='#FFFFFF' stroke-width='{w}' stroke-linecap='butt' stroke-dasharray='2.5 5' opacity='.95'/>")
    o = [cord('M285 80 V540'), cord('M30 400 H370'),
         cord('M285 400 C258 372 236 384 246 400 C252 412 272 408 285 400'), cord('M285 400 C312 372 334 384 324 400 C318 412 298 408 285 400'),
         cord('M285 400 C276 420 266 436 254 452'), cord('M285 400 C296 422 310 434 322 446'),
         "<circle cx='285' cy='400' r='5.5' fill='#C8102E'/><circle cx='285' cy='400' r='5.5' fill='none' stroke='#FFFFFF' stroke-width='1.2' stroke-dasharray='2 2'/>"]
    return stage(''.join(o))

def taken_laddoo():
    x, y = TAKEN_LAD
    return stage(laddoo(x, y, 21, 2), GOLD_DEFS)

def taken_katli():
    x, y = TAKEN_KAT
    return stage(katli(x, y, 25, 43), GOLD_DEFS)

def band():   # page divider: a laddoo, a katli and a barfi, twice (240 x 34)
    o = []
    for i, k in enumerate(['l', 'k', 'b', 'l', 'k', 'b']):
        x = 24 + i * 38.4
        o.append(laddoo(x, 17, 11, 70 + i) if k == 'l' else katli(x, 17, 13, 80 + i) if k == 'k' else barfi(x, 17, 20, 90 + i))
    return svg(240, 34, ''.join(o), GOLD_DEFS)

def emblem():   # the open box with its sweets and a lotus on the card (cover and closing), 240 x 300
    t = tray(True)
    defs = t[t.index('<defs>') + 6:t.index('</defs>')]
    body = t[t.index('</defs>') + 7:-6]
    body = body[body.index("<rect x='46' y='98'"):]          # leave out the tablecloth
    return svg(240, 300, f"<svg x='-4' y='-38' width='248' height='372' viewBox='0 0 400 600'>{body}</svg>", defs)

save('tray.svg', tray()); save('lid.svg', lid()); save('string.svg', string())
save('taken-laddoo.svg', taken_laddoo()); save('taken-katli.svg', taken_katli())
save('band.svg', band()); save('emblem.svg', emblem())
print('pivot laddoo', round(TAKEN_LAD[0] / 4, 2), '%', round(TAKEN_LAD[1] / 6, 2), '%')
print('pivot katli', round(TAKEN_KAT[0] / 4, 2), '%', round(TAKEN_KAT[1] / 6, 2), '%')
