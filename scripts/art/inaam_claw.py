"""Inaam (inaam-birthday-001): original artwork for a children's birthday invitation built on a toy claw machine that
wins the birthday prize. A generic arcade claw cabinet, drawn from scratch for NYOTLY (no real brand or game).
Writes SVGs to public/engine/templates/inaam-birthday-001/assets/.

Shared geometry (the opening's stage is 400 x 600): the glass window is x 40..360, y 96..404 (320 x 308). Inside it
the prize pile fills the bottom from y 300, the chute is the clear box at x 282..352, y 318..404, the claw hangs from
the top rail with its head 60 x 64 at x 170..230, y 104..168, and the golden capsule (44 x 44) waits in the pile at
x 178..222, y 300..344. Below the glass: the control deck (y 410..458) and the prize door (x 140..260, y 486..560)."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'inaam-birthday-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))
CANDY = ['#FF5D8F', '#3CC8B4', '#FFC93C', '#6B4CE6', '#FF8A3D', '#4FA8F0']

def back():   # the inside of the cabinet behind the prizes (320 x 308): a mirrored wall with stars and a soft light
    d = ("<linearGradient id='bk' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3A2A7A'/><stop offset='1' stop-color='#1E1648'/></linearGradient>"
         "<radialGradient id='lt' cx='.5' cy='.05' r='.7'><stop offset='0' stop-color='#FFF4D6' stop-opacity='.55'/><stop offset='1' stop-color='#FFF4D6' stop-opacity='0'/></radialGradient>")
    rnd = random.Random(3)
    o = ["<rect width='320' height='308' fill='url(#bk)'/>", "<rect width='320' height='308' fill='url(#lt)'/>"]
    for _ in range(26):
        x, y, r = rnd.uniform(8, 312), rnd.uniform(20, 220), rnd.uniform(2, 4.5)
        o.append(f"<path d='M{f(x)} {f(y - r)} L{f(x + r*.3)} {f(y - r*.3)} L{f(x + r)} {f(y)} L{f(x + r*.3)} {f(y + r*.3)} L{f(x)} {f(y + r)} L{f(x - r*.3)} {f(y + r*.3)} L{f(x - r)} {f(y)} L{f(x - r*.3)} {f(y - r*.3)}Z' fill='#FFE48A' opacity='{f(rnd.uniform(.25, .7))}'/>")
    o.append("<rect x='0' y='0' width='320' height='10' fill='#2A1E5C'/><rect x='10' y='4' width='300' height='3' rx='1.5' fill='#8E84C8'/>")   # the top rail
    return svg(320, 308, ''.join(o), d)

def pile():   # the prizes heaped at the bottom of the glass (320 x 104, placed at y 300) and the clear chute on the right
    rnd = random.Random(9)
    o = []
    # the chute: a clear box with a candy-striped lip (x 242..312 inside this drawing)
    o.append("<rect x='242' y='18' width='70' height='86' fill='#BFE8FF' opacity='.18'/><rect x='242' y='18' width='70' height='86' fill='none' stroke='#E8F6FF' stroke-opacity='.6' stroke-width='2'/>")
    o.append(''.join(f"<rect x='{242 + i*10}' y='12' width='10' height='8' fill='{'#FF5D8F' if i % 2 else '#FFF4E6'}'/>" for i in range(7)))
    items = []
    for _ in range(46):   # capsules and plush balls, more at the back, the front row larger
        x = rnd.uniform(-6, 236); y = rnd.uniform(4, 96); r = 9 + (y/96)*9 + rnd.uniform(-1.5, 2)
        items.append((y, x, r, rnd.choice(CANDY), rnd.random()))
    for y, x, r, c, k in sorted(items):
        if 178 - 28 < x < 222 + 20 and y < 40: continue   # leave room for the golden capsule on top of the heap
        if k < .55:   # a two-tone capsule
            o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='#F4F1FF'/><path d='M{f(x - r)} {f(y)} A{f(r)} {f(r)} 0 0 1 {f(x + r)} {f(y)}Z' fill='{c}'/>"
                     f"<path d='M{f(x - r)} {f(y)} H{f(x + r)}' stroke='#2A1E4A' stroke-opacity='.25' stroke-width='1'/><ellipse cx='{f(x - r*.35)}' cy='{f(y - r*.45)}' rx='{f(r*.25)}' ry='{f(r*.15)}' fill='#FFF' opacity='.6'/>")
        else:   # a little plush face
            o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='{c}'/><circle cx='{f(x - r*.32)}' cy='{f(y - r*.1)}' r='{f(r*.12)}' fill='#2A1E4A'/><circle cx='{f(x + r*.32)}' cy='{f(y - r*.1)}' r='{f(r*.12)}' fill='#2A1E4A'/>"
                     f"<path d='M{f(x - r*.25)} {f(y + r*.25)} q{f(r*.25)} {f(r*.2)} {f(r*.5)} 0' stroke='#2A1E4A' stroke-width='1.2' fill='none'/><circle cx='{f(x - r*.7)}' cy='{f(y - r*.7)}' r='{f(r*.3)}' fill='{c}'/><circle cx='{f(x + r*.7)}' cy='{f(y - r*.7)}' r='{f(r*.3)}' fill='{c}'/>")
    return svg(320, 104, ''.join(o))

def front():   # the cabinet (400 x 600) with a hole where the glass is: marquee, light bulbs, control deck, prize door
    d = ("<linearGradient id='cb' x1='0' x2='1'><stop offset='0' stop-color='#E0406E'/><stop offset='.5' stop-color='#FF5D8F'/><stop offset='1' stop-color='#C9325C'/></linearGradient>"
         "<linearGradient id='mq' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFD95A'/><stop offset='1' stop-color='#F2A81C'/></linearGradient>"
         "<linearGradient id='dk' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3CC8B4'/><stop offset='1' stop-color='#249A8A'/></linearGradient>")
    o = []
    # the body with the window cut out (even-odd)
    o.append("<path fill-rule='evenodd' d='M14 70 Q14 40 44 40 H356 Q386 40 386 70 V588 Q386 600 374 600 H26 Q14 600 14 588Z M40 96 V404 H360 V96Z' fill='url(#cb)'/>")
    o.append("<path fill-rule='evenodd' d='M30 86 H370 V414 H30Z M40 96 V404 H360 V96Z' fill='#FFF4E6'/>")   # the cream frame round the glass
    # marquee with bulbs
    o.append("<rect x='60' y='6' width='280' height='52' rx='26' fill='url(#mq)' stroke='#FFF4E6' stroke-width='4'/>")
    o.append(''.join(f"<circle cx='{f(78 + i*20.4)}' cy='{14 if i % 2 else 50}' r='3.4' fill='#FFF9E0'/>" for i in range(13)))
    o.append("<path d='M120 32 L128 22 L136 32 L144 22 L152 32' stroke='#E0406E' stroke-width='3' fill='none' stroke-linejoin='round'/><path d='M248 32 L256 22 L264 32 L272 22 L280 32' stroke='#E0406E' stroke-width='3' fill='none' stroke-linejoin='round'/>")
    o.append("<circle cx='200' cy='32' r='14' fill='#FF5D8F'/><path d='M193 30 l7 -9 l7 9 l-4 0 l0 8 l-6 0 l0 -8z' fill='#FFF4E6'/>")   # a gift-arrow badge, no words
    # side bulbs
    o.append(''.join(f"<circle cx='{x}' cy='{f(110 + i*30)}' r='3.6' fill='#FFE48A'/>" for x in (22, 378) for i in range(10)))
    # control deck: joystick and the big button
    o.append("<path d='M30 414 H370 L380 458 H20Z' fill='url(#dk)'/><path d='M30 414 H370' stroke='#FFF4E6' stroke-width='2'/>")
    o.append("<ellipse cx='120' cy='440' rx='22' ry='7' fill='#1E6F64'/><rect x='117' y='416' width='6' height='24' rx='3' fill='#2A1E4A'/><circle cx='120' cy='414' r='10' fill='#FF5D8F'/><circle cx='117' cy='411' r='3' fill='#FFC2D4'/>")
    o.append("<ellipse cx='282' cy='442' rx='26' ry='8' fill='#1E6F64'/><ellipse cx='282' cy='436' rx='22' ry='9' fill='#FFC93C'/><ellipse cx='278' cy='433' rx='8' ry='3' fill='#FFF0B0'/>")
    # coin slot and the prize door
    o.append("<rect x='300' y='484' width='40' height='54' rx='6' fill='#C9325C'/><rect x='316' y='494' width='8' height='22' rx='2' fill='#2A1E4A'/><circle cx='320' cy='526' r='4' fill='#FFC93C'/>")
    o.append("<rect x='136' y='482' width='128' height='82' rx='12' fill='#2A1E4A'/><rect x='144' y='490' width='112' height='66' rx='8' fill='#120C2E'/>"
             "<path d='M144 498 Q200 488 256 498' stroke='#6B4CE6' stroke-width='3' fill='none'/><rect x='182' y='540' width='36' height='6' rx='3' fill='#FFC93C'/>")
    o.append("<rect x='14' y='586' width='372' height='14' fill='#9E2448'/>")
    return svg(400, 600, ''.join(o), d)

def glass():   # the sheen on the glass (320 x 308): two soft diagonal streaks
    d = "<linearGradient id='sh' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#FFF' stop-opacity='.28'/><stop offset='1' stop-color='#FFF' stop-opacity='0'/></linearGradient>"
    return svg(320, 308, "<path d='M20 0 H90 L10 308 H-60Z' fill='url(#sh)'/><path d='M120 0 H140 L60 308 H40Z' fill='#FFF' opacity='.1'/>", d)

def claw_head():   # the claw's motor housing and hub (60 x 40); the prongs are drawn separately so they can open and close
    d = "<linearGradient id='mt' x1='0' x2='1'><stop offset='0' stop-color='#8E93A8'/><stop offset='.45' stop-color='#F0F2F8'/><stop offset='1' stop-color='#7A8098'/></linearGradient>"
    return svg(60, 40, "<rect x='14' y='0' width='32' height='20' rx='5' fill='url(#mt)'/><rect x='18' y='5' width='24' height='4' rx='2' fill='#FF5D8F'/>"
               "<path d='M10 20 H50 L44 34 H16Z' fill='url(#mt)'/><circle cx='30' cy='30' r='5' fill='#6B6F84'/>", d)

def prong():   # one prong (16 x 40), hinged at its top centre (8, 2)
    d = "<linearGradient id='pg' x1='0' x2='1'><stop offset='0' stop-color='#8E93A8'/><stop offset='.5' stop-color='#E8EBF4'/><stop offset='1' stop-color='#7A8098'/></linearGradient>"
    return svg(16, 40, "<path d='M5 2 H11 L11 26 Q11 36 3 38 L1 35 Q6 32 6 26Z' fill='url(#pg)'/><circle cx='8' cy='3' r='3' fill='#6B6F84'/>", d)

def cable():   # the cable from the rail (6 x 420)
    return svg(6, 420, "<rect x='2' width='2' height='420' fill='#C8CCD8'/><rect x='2.6' width='.8' height='420' fill='#FFF' opacity='.6'/>")

def capsule():   # the golden prize capsule (44 x 44): two halves and a star, drawn as halves so it can open
    d = ("<linearGradient id='gd' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#FFF1A8'/><stop offset='.45' stop-color='#FFC93C'/><stop offset='1' stop-color='#D98A0A'/></linearGradient>")
    return svg(44, 44, "<circle cx='22' cy='22' r='20' fill='#FFF4E6'/><path d='M2 22 A20 20 0 0 1 42 22Z' fill='url(#gd)'/><path d='M2 22 H42' stroke='#B4700A' stroke-width='1.4'/>"
               "<path d='M22 8 l2.6 5.4 l5.8 .8 l-4.2 4 l1 5.8 l-5.2 -2.8 l-5.2 2.8 l1 -5.8 l-4.2 -4 l5.8 -.8z' fill='#FFF7D6' opacity='.95'/><ellipse cx='14' cy='12' rx='4' ry='2.4' fill='#FFF' opacity='.6'/>", d)

def cap_top():   # the capsule's top half alone (44 x 24), for the moment it pops open
    d = "<linearGradient id='gd' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#FFF1A8'/><stop offset='.45' stop-color='#FFC93C'/><stop offset='1' stop-color='#D98A0A'/></linearGradient>"
    return svg(44, 24, "<path d='M2 22 A20 20 0 0 1 42 22Z' fill='url(#gd)'/><path d='M2 22 H42' stroke='#B4700A' stroke-width='1.4'/><path d='M22 8 l2.6 5.4 l5.8 .8 l-4.2 4 l1 5.8 l-5.2 -2.8 l-5.2 2.8 l1 -5.8 l-4.2 -4 l5.8 -.8z' fill='#FFF7D6'/>", d)

def band():   # page divider: a row of capsules in candy colours with the golden one in the middle (240 x 30)
    o = []
    for i in range(11):
        x = 12 + i*21.6; c = '#FFC93C' if i == 5 else CANDY[i % len(CANDY)]; r = 9 if i == 5 else 7
        o.append(f"<circle cx='{f(x)}' cy='15' r='{r}' fill='#F4F1FF'/><path d='M{f(x - r)} 15 A{r} {r} 0 0 1 {f(x + r)} 15Z' fill='{c}'/>")
    return svg(240, 30, ''.join(o))

def machine():   # the whole machine small (200 x 300) for the cover, the RSVP seal and the closing
    parts = [('back', back(), 20, 48, 160, 154), ('pile', pile(), 20, 150, 160, 52), ('front', front(), 0, 0, 200, 300)]
    body = ''; defs = ''
    for name, s, x, y, w, h in parts:
        inner = s[s.index('</defs>') + 7:-6]; dd = s[s.index('<defs>') + 6:s.index('</defs>')]
        vb = s[s.index("viewBox='") + 9:s.index("'", s.index("viewBox='") + 9)]
        body += f"<svg x='{x}' y='{y}' width='{w}' height='{h}' viewBox='{vb}'>{inner}</svg>"; defs += dd
    cap = capsule(); body += f"<svg x='89' y='120' width='22' height='22' viewBox='0 0 44 44'>{cap[cap.index('</defs>') + 7:-6]}</svg>"
    defs += cap[cap.index('<defs>') + 6:cap.index('</defs>')]
    # the claw holding the prize: cable, head and two prongs closed round the capsule, then the glass sheen
    body += "<rect x='99' y='48' width='2' height='52' fill='#C8CCD8'/>"
    for name, s, x, y, w, h, tr in [('pl', prong(), 89, 114, 8, 20, 'rotate(14 93 115)'), ('pr', prong(), 103, 114, 8, 20, 'translate(214 0) scale(-1 1) rotate(14 111 115)'),
                                    ('ch', claw_head(), 85, 98, 30, 20, '')]:
        inner = s[s.index('</defs>') + 7:-6].replace("url(#pg)", "url(#pg2)").replace("url(#mt)", "url(#mt2)")
        body += f"<g transform='{tr}'><svg x='{x}' y='{y}' width='{w}' height='{h}' viewBox='0 0 {w * 2} {h * 2}'>{inner}</svg></g>"
    defs += ("<linearGradient id='mt2' x1='0' x2='1'><stop offset='0' stop-color='#8E93A8'/><stop offset='.45' stop-color='#F0F2F8'/><stop offset='1' stop-color='#7A8098'/></linearGradient>"
             "<linearGradient id='pg2' x1='0' x2='1'><stop offset='0' stop-color='#8E93A8'/><stop offset='.5' stop-color='#E8EBF4'/><stop offset='1' stop-color='#7A8098'/></linearGradient>"
             "<linearGradient id='sh2' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#FFF' stop-opacity='.26'/><stop offset='1' stop-color='#FFF' stop-opacity='0'/></linearGradient>")
    body += "<svg x='20' y='48' width='160' height='154' viewBox='0 0 160 154'><path d='M10 0 H45 L5 154 H-30Z' fill='url(#sh2)'/></svg>"
    return svg(200, 300, body, defs)

save('back.svg', back()); save('pile.svg', pile()); save('front.svg', front()); save('glass.svg', glass())
save('claw.svg', claw_head()); save('prong.svg', prong()); save('cable.svg', cable()); save('capsule.svg', capsule()); save('cap-top.svg', cap_top())
save('band.svg', band()); save('machine.svg', machine())
