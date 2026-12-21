"""Khidki (khidki-housewarming-001): original artwork for a housewarming invitation set in a city apartment tower at
dusk. The lights come on floor by floor and the family's own window lights up last, with a toran and a diya.
Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/khidki-housewarming-001/assets/.

Shared geometry (the opening's stage is 400 x 600): the tower stands at x 80..320, y 80..560. Inside the tower's own
box (240 x 480) the ten floors run from y 50 to 450, 40 each; window (column c, row r) is at x 21+54c, y 56+40r,
36 x 22. On the stage that is x 101+54c, y 136+40r. The family's window is column 2, row 5."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'khidki-housewarming-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))
MINE = (2, 5)

def sky():   # blue hour: deep indigo above, a rose and saffron band low down, a crescent moon, a few stars
    rnd = random.Random(7)
    d = ("<linearGradient id='s' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0D1433'/><stop offset='.38' stop-color='#223070'/>"
         "<stop offset='.62' stop-color='#4F4A8C'/><stop offset='.8' stop-color='#B5698A'/><stop offset='.93' stop-color='#EE9A62'/><stop offset='1' stop-color='#F6B66E'/></linearGradient>"
         "<radialGradient id='mg' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFF6DA' stop-opacity='.45'/><stop offset='1' stop-color='#FFF6DA' stop-opacity='0'/></radialGradient>")
    stars = ''.join(f"<circle cx='{f(rnd.uniform(6, 394))}' cy='{f(rnd.uniform(6, 230) ** 1.0)}' r='{f(rnd.choice([.6, .8, 1, 1.3]))}' fill='#FFF8E6' opacity='{f(rnd.uniform(.35, .9))}'/>" for _ in range(46))
    moon = ("<circle cx='336' cy='74' r='40' fill='url(#mg)'/><path d='M336 56 a18 18 0 1 0 14 30 a14 14 0 1 1 -14 -30z' fill='#FFF3D2'/>")
    return svg(400, 600, f"<rect width='400' height='600' fill='url(#s)'/>{stars}{moon}", d)

def city():   # far skyline across the stage's lower half (400 x 300, placed at y 300): flat blocks with a few lit dots
    rnd = random.Random(3)
    far, near = [], []
    x = -10
    while x < 410:
        w = rnd.randint(22, 46); h = rnd.randint(40, 120); far.append((x, 300 - h - 40, w, h + 40)); x += w + rnd.randint(-4, 3)
    x = -20
    while x < 420:
        w = rnd.randint(34, 70); h = rnd.randint(70, 190); near.append((x, 300 - h, w, h)); x += w + rnd.randint(4, 18)
    def blocks(lst, fill, lit_p, col):
        out = []
        for (bx, by, bw, bh) in lst:
            out.append(f"<rect x='{bx}' y='{by}' width='{bw}' height='{bh}' fill='{fill}'/>")
            if rnd.random() < .3: out.append(f"<rect x='{bx + bw*.3:.1f}' y='{by - 8}' width='{bw*.2:.1f}' height='8' fill='{fill}'/>")
            for yy in range(by + 8, by + bh - 6, 11):
                for xx in range(bx + 5, bx + bw - 5, 9):
                    if rnd.random() < lit_p: out.append(f"<rect x='{xx}' y='{yy}' width='4' height='5' fill='{col}' opacity='{f(rnd.uniform(.45, .95))}'/>")
        return ''.join(out)
    d = "<linearGradient id='hz' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F6B66E' stop-opacity='0'/><stop offset='1' stop-color='#F6B66E' stop-opacity='.35'/></linearGradient>"
    return svg(400, 300, blocks(far, '#5A4D86', .08, '#FFD89A') + f"<rect y='180' width='400' height='120' fill='url(#hz)'/>" + blocks(near, '#2C2A5C', .16, '#FFC970'), d)

def tower():   # the family's building, 240 x 480
    rnd = random.Random(11)
    d = ("<linearGradient id='fc' x1='0' x2='1'><stop offset='0' stop-color='#4A4470'/><stop offset='.08' stop-color='#6E6690'/><stop offset='.5' stop-color='#7C7398'/>"
         "<stop offset='.92' stop-color='#5E5780'/><stop offset='1' stop-color='#3C3760'/></linearGradient>"
         "<linearGradient id='gl' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#2A3366'/><stop offset='.55' stop-color='#1A2048'/><stop offset='1' stop-color='#252C5C'/></linearGradient>"
         "<linearGradient id='sl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#B8AEC8'/><stop offset='1' stop-color='#7E7498'/></linearGradient>"
         "<linearGradient id='rf' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F3B27A' stop-opacity='.55'/><stop offset='1' stop-color='#F3B27A' stop-opacity='0'/></linearGradient>")
    o = []
    # roof: water tank on legs, lift room, antenna, parapet
    o.append("<rect x='30' y='8' width='46' height='22' rx='3' fill='#3C3760'/><rect x='34' y='30' width='4' height='14' fill='#3C3760'/><rect x='68' y='30' width='4' height='14' fill='#3C3760'/>")
    o.append("<rect x='150' y='16' width='56' height='30' fill='#544C7A'/><rect x='158' y='24' width='12' height='8' fill='#1A2048'/>")
    o.append("<path d='M120 46 V6 M114 14 H126 M116 22 H124' stroke='#3C3760' stroke-width='2'/><circle cx='120' cy='5' r='2' fill='#FF6B5A'/>")
    o.append("<rect x='0' y='38' width='240' height='14' fill='url(#sl)'/><rect x='0' y='38' width='240' height='3' fill='#D6CCE0'/>")
    # body
    o.append("<rect x='0' y='50' width='240' height='400' fill='url(#fc)'/>")
    o.append("<rect x='0' y='50' width='240' height='120' fill='url(#rf)' opacity='.5'/>")   # last of the sunset on the upper floors
    o.append("<rect x='0' y='50' width='12' height='400' fill='#3C3760' opacity='.55'/><rect x='228' y='50' width='12' height='400' fill='#2E2A50' opacity='.7'/>")
    for r in range(10):
        y = 50 + 40*r
        o.append(f"<rect x='0' y='{y + 34}' width='240' height='6' fill='url(#sl)'/><rect x='0' y='{y + 34}' width='240' height='1.4' fill='#E2D8EC' opacity='.8'/>")   # slab
        for c in range(4):
            wx, wy = 21 + 54*c, 56 + 40*r
            o.append(f"<rect x='{wx - 3}' y='{wy - 3}' width='42' height='28' fill='#3A3560'/>")   # reveal
            o.append(f"<rect x='{wx}' y='{wy}' width='36' height='22' fill='url(#gl)'/>")
            o.append(f"<path d='M{wx + 18} {wy} V{wy + 22} M{wx} {wy + 7} H{wx + 36}' stroke='#3A3560' stroke-width='1.4'/>")   # frame
            o.append(f"<path d='M{wx + 3} {wy + 19} L{wx + 14} {wy + 9}' stroke='#8A93D0' stroke-width='1' opacity='.35'/>")   # a glint
            # balcony rail across the window cell
            rx0 = 15 + 54*c
            o.append(f"<rect x='{rx0}' y='{y + 26}' width='48' height='1.6' fill='#CFC5DA' opacity='.85'/>")
            o.append(''.join(f"<rect x='{f(rx0 + 2 + k*4.4)}' y='{y + 27}' width='.9' height='7' fill='#CFC5DA' opacity='.6'/>" for k in range(11)))
            extra = rnd.random()
            if (c, r) == MINE: continue
            if extra < .18:   # a potted plant
                o.append(f"<path d='M{rx0 + 6} {y + 34} h8 l-1 -5 h-6z' fill='#A3563A'/><circle cx='{rx0 + 10}' cy='{y + 25}' r='5' fill='#3F6B43'/><circle cx='{rx0 + 7}' cy='{y + 27}' r='3.5' fill='#4E7F4F'/>")
            elif extra < .32:   # an AC unit beside the window
                o.append(f"<rect x='{rx0 + 34}' y='{y + 18}' width='12' height='8' fill='#D9D2E2'/><path d='M{rx0 + 36} {y + 21} h8 M{rx0 + 36} {y + 23} h8' stroke='#8E85A6' stroke-width='.8'/>")
            elif extra < .4:   # clothes drying
                o.append(f"<path d='M{rx0 + 4} {y + 25} q10 3 20 0' stroke='#CFC5DA' stroke-width='.6' fill='none'/><rect x='{rx0 + 7}' y='{y + 25}' width='5' height='6' fill='#E8A33D'/><rect x='{rx0 + 15}' y='{y + 26}' width='4' height='5' fill='#6FA0C8'/>")
    # lobby
    o.append("<rect x='0' y='450' width='240' height='30' fill='#3C3760'/><rect x='90' y='456' width='60' height='24' fill='#F4C27C' opacity='.85'/>"
             "<path d='M120 456 V480' stroke='#3C3760' stroke-width='2'/><rect x='84' y='450' width='72' height='5' fill='#D6CCE0'/>"
             "<rect x='22' y='460' width='40' height='10' rx='2' fill='#2A2650'/><rect x='178' y='460' width='40' height='10' rx='2' fill='#2A2650'/>")
    return svg(240, 480, ''.join(o), d)

def trees():   # foreground (400 x 130 at the stage's foot): a gulmohar and a neem in silhouette, a street lamp, a wall
    rnd = random.Random(5)
    o = []
    def canopy(cx, cy, rx, ry, col, n, flowers=0):
        for _ in range(n):
            a = rnd.uniform(0, 2*math.pi); rr = rnd.uniform(.2, 1)
            o.append(f"<ellipse cx='{f(cx + math.cos(a)*rx*rr)}' cy='{f(cy + math.sin(a)*ry*rr)}' rx='{f(rnd.uniform(12, 22))}' ry='{f(rnd.uniform(8, 14))}' fill='{col}'/>")
        for _ in range(flowers):
            a = rnd.uniform(0, 2*math.pi); rr = rnd.uniform(.1, 1.05)
            o.append(f"<circle cx='{f(cx + math.cos(a)*rx*rr)}' cy='{f(cy + math.sin(a)*ry*rr)}' r='{f(rnd.uniform(1.2, 2.4))}' fill='#E4573A' opacity='.9'/>")
    o.append("<path d='M44 130 C46 100 42 80 52 60 M52 80 C40 70 30 66 22 60 M50 72 C62 62 74 58 84 56' stroke='#1A1838' stroke-width='6' fill='none' stroke-linecap='round'/>")
    canopy(54, 46, 70, 28, '#1F2A3E', 40, 46)
    o.append("<path d='M352 130 C350 104 356 86 346 66 M348 90 C360 80 370 76 380 72' stroke='#1A1838' stroke-width='6' fill='none' stroke-linecap='round'/>")
    canopy(356, 50, 62, 32, '#1E2C34', 44)
    # street lamp
    o.append("<path d='M300 130 V54 q0 -10 -12 -10 h-10' stroke='#1A1838' stroke-width='3' fill='none'/><path d='M272 42 h14 l-3 6 h-8z' fill='#1A1838'/>"
             "<ellipse cx='279' cy='50' rx='16' ry='5' fill='#FFD28A' opacity='.35'/><circle cx='279' cy='48.5' r='2.4' fill='#FFE7B8'/>")
    o.append("<rect x='0' y='108' width='400' height='22' fill='#17152F'/><rect x='0' y='106' width='400' height='3' fill='#2C2A5C'/>")
    return svg(400, 130, ''.join(o))

def toran():   # a small marigold and mango-leaf toran for the family's window (60 x 18)
    o = ["<path d='M2 3 Q30 7 58 3' stroke='#7A3B1A' stroke-width='1.2' fill='none'/>"]
    for i in range(9):
        x = 4 + i*6.5; y = 3 + 4*math.sin(math.pi*i/8)
        if i % 2:
            o.append(f"<path d='M{f(x)} {f(y)} q-3 6 0 12 q3 -6 0 -12z' fill='#3F7A35'/>")
        else:
            o.append(f"<circle cx='{f(x)}' cy='{f(y + 3)}' r='3.2' fill='#F29B1E'/><circle cx='{f(x)}' cy='{f(y + 3)}' r='1.6' fill='#E5631C'/>")
    return svg(60, 18, ''.join(o))

def diya():   # a clay diya with its flame (24 x 22)
    d = ("<radialGradient id='fl' cx='.5' cy='.7' r='.6'><stop offset='0' stop-color='#FFF6C8'/><stop offset='.5' stop-color='#FFC046'/><stop offset='1' stop-color='#FF7A1A'/></radialGradient>"
         "<radialGradient id='gw' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFC046' stop-opacity='.55'/><stop offset='1' stop-color='#FFC046' stop-opacity='0'/></radialGradient>")
    return svg(24, 22, "<circle cx='12' cy='8' r='9' fill='url(#gw)'/><path d='M12 1 C15 5 15 9 12 11 C9 9 9 5 12 1z' fill='url(#fl)'/>"
               "<path d='M2 13 Q12 22 22 13 Q12 16 2 13z' fill='#A8482A'/><path d='M2 13 Q12 16 22 13' stroke='#D0743F' stroke-width='1' fill='none'/>", d)

def home():   # the family's lit window up close (36 x 22): warm room, a hanging lamp, curtains drawn back, a kalash on the sill
    d = ("<radialGradient id='rm' cx='.5' cy='.35' r='.8'><stop offset='0' stop-color='#FFE7B0'/><stop offset='.6' stop-color='#F7B865'/><stop offset='1' stop-color='#D9843E'/></radialGradient>")
    return svg(36, 22, "<rect width='36' height='22' fill='url(#rm)'/>"
               "<path d='M18 0 V5' stroke='#7A3B1A' stroke-width='.5'/><path d='M14.5 5 h7 l-1.5 3 h-4z' fill='#B35A2A'/><ellipse cx='18' cy='9' rx='5' ry='2' fill='#FFF3D0' opacity='.7'/>"
               "<path d='M0 0 h7 q-2 10 1 22 h-8z' fill='#C2405A'/><path d='M36 0 h-7 q2 10 -1 22 h8z' fill='#C2405A'/>"
               "<path d='M2 0 q-1 10 2 22 M33 0 q1 10 -2 22' stroke='#8E2A40' stroke-width='.5' fill='none'/>"
               "<rect x='11' y='15' width='14' height='5' fill='#8A5A3A' opacity='.55'/><path d='M16 15 q2 -4 4 0z' fill='#C98B2E'/><path d='M17 12 q1 -2 2 0' stroke='#3F7A35' stroke-width='1' fill='none'/>"
               "<path d='M18 0 V22 M0 7 H36' stroke='#5A3020' stroke-width='1.2' opacity='.8'/>", d)

def band():   # the page divider: a strip of skyline with lit windows and one window with a toran (240 x 34)
    rnd = random.Random(21)
    o = []; x = 0
    while x < 240:
        w = rnd.randint(16, 30); h = rnd.randint(14, 30)
        o.append(f"<rect x='{x}' y='{34 - h}' width='{w}' height='{h}' fill='#2C2A5C'/>")
        for yy in range(34 - h + 4, 31, 6):
            for xx in range(x + 3, x + w - 3, 5):
                if rnd.random() < .35: o.append(f"<rect x='{xx}' y='{yy}' width='2.4' height='3' fill='#F2A93B'/>")
        x += w + 2
    o.append("<rect x='110' y='0' width='20' height='34' fill='#C2405A'/><rect x='114' y='8' width='12' height='9' fill='#FFD27A'/>"
             "<path d='M112 6 q8 3 16 0' stroke='#F29B1E' stroke-width='2' fill='none'/>")
    return svg(240, 34, ''.join(o))

def window_icon():   # the RSVP seal and the closing: one lit window with toran and diya on a round of dusk (160 x 160)
    d = ("<radialGradient id='dk' cx='.5' cy='.4' r='.65'><stop offset='0' stop-color='#3B3F84'/><stop offset='1' stop-color='#141A42'/></radialGradient>"
         "<radialGradient id='rm2' cx='.5' cy='.35' r='.8'><stop offset='0' stop-color='#FFE7B0'/><stop offset='.6' stop-color='#F7B865'/><stop offset='1' stop-color='#D9843E'/></radialGradient>"
         "<radialGradient id='gw2' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFC46A' stop-opacity='.5'/><stop offset='1' stop-color='#FFC46A' stop-opacity='0'/></radialGradient>")
    o = ["<circle cx='80' cy='80' r='78' fill='url(#dk)'/><circle cx='80' cy='80' r='74' fill='none' stroke='#F2A93B' stroke-width='1.5' opacity='.6'/>",
         "<circle cx='80' cy='78' r='52' fill='url(#gw2)'/>",
         "<rect x='46' y='52' width='68' height='50' fill='#3A3560'/><rect x='50' y='56' width='60' height='42' fill='url(#rm2)'/>",
         "<path d='M50 56 h12 q-4 20 2 42 h-14z' fill='#C2405A'/><path d='M110 56 h-12 q4 20 -2 42 h14z' fill='#C2405A'/>",
         "<path d='M80 56 V66' stroke='#7A3B1A' stroke-width='.8'/><path d='M74 66 h12 l-2.5 5 h-7z' fill='#B35A2A'/>",
         "<path d='M80 56 V98 M50 70 H110' stroke='#5A3020' stroke-width='2' opacity='.8'/>",
         "<rect x='40' y='100' width='80' height='4' fill='#CFC5DA'/>"]
    for i in range(11):
        x = 48 + i*6.4; y = 54 + 5*math.sin(math.pi*i/10)
        o.append(f"<path d='M{f(x)} {f(y)} q-3 6 0 11 q3 -5 0 -11z' fill='#3F7A35'/>" if i % 2 else f"<circle cx='{f(x)}' cy='{f(y + 2)}' r='3.4' fill='#F29B1E'/>")
    o.append("<path d='M80 107 C83 111 83 114 80 116 C77 114 77 111 80 107z' fill='#FFC046'/><path d='M70 117 Q80 125 90 117 Q80 120 70 117z' fill='#A8482A'/>")
    return svg(160, 160, ''.join(o), d)

save('sky.svg', sky()); save('city.svg', city()); save('tower.svg', tower()); save('trees.svg', trees())
save('toran.svg', toran()); save('diya.svg', diya()); save('home.svg', home()); save('band.svg', band()); save('window.svg', window_icon())
