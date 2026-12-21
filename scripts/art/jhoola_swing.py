"""Jhoola (jhoola-baby-001): original artwork for a Godh Bharai (baby shower) invitation built on the flower swing that
the mother-to-be is seated on. Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/jhoola-baby-001/assets/.

Shared geometry (the opening's stage is 400 x 600): the ropes hang from the top edge at x 110 and x 290 down to the
seat; the plank runs x 96..304 at y 404..428, the cushion x 122..278 at y 372..406 (its name panel centred at
(200, 392)); the rattle hangs from the plank's centre to y 500. The garlands follow the ropes from y 0 to y 404."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'jhoola-baby-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs='', vb=None):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='{vb or f'0 0 {w} {h}'}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

MARI = "<radialGradient id='mg' cx='.45' cy='.4' r='.6'><stop offset='0' stop-color='#FFD45A'/><stop offset='.6' stop-color='#F39A1C'/><stop offset='1' stop-color='#D9670F'/></radialGradient>"
ROSE = "<radialGradient id='rg' cx='.45' cy='.4' r='.6'><stop offset='0' stop-color='#FF9AB0'/><stop offset='.7' stop-color='#E0567A'/><stop offset='1' stop-color='#B23358'/></radialGradient>"
def marigold(x, y, r):
    pet = ''.join(f"<circle cx='{f(x + math.cos(a)*r*.55)}' cy='{f(y + math.sin(a)*r*.55)}' r='{f(r*.5)}' fill='url(#mg)'/>" for a in [i*math.pi/4 for i in range(8)])
    return pet + f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r*.55)}' fill='#F7A825'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(r*.22)}' fill='#C9560C'/>"
def jasmine(x, y, r):
    return (''.join(f"<ellipse cx='{f(x + math.cos(a)*r*.5)}' cy='{f(y + math.sin(a)*r*.5)}' rx='{f(r*.42)}' ry='{f(r*.26)}' transform='rotate({f(math.degrees(a))} {f(x + math.cos(a)*r*.5)} {f(y + math.sin(a)*r*.5)})' fill='#FFFDF4' stroke='#E8DDC4' stroke-width='.5'/>" for a in [i*2*math.pi/5 - math.pi/2 for i in range(5)])
            + f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r*.16)}' fill='#F2D27A'/>")
def rose(x, y, r):
    return f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='url(#rg)'/><path d='M{f(x - r*.5)} {f(y)} a{f(r*.5)} {f(r*.45)} 0 1 1 {f(r*.9)} {f(r*.1)} M{f(x - r*.2)} {f(y - r*.1)} a{f(r*.25)} {f(r*.22)} 0 1 1 {f(r*.45)} 0' stroke='#9E2A4C' stroke-width='{f(r*.12)}' fill='none' opacity='.6'/>"
def leaf(x, y, s, ang):
    return f"<path d='M0 0 C{f(s*.4)} {f(-s*.35)} {f(s*.85)} {f(-s*.2)} {s} 0 C{f(s*.85)} {f(s*.2)} {f(s*.4)} {f(s*.35)} 0 0z' fill='#4E8A3E' transform='translate({f(x)} {f(y)}) rotate({ang})'/>"

def wall():   # the courtyard: a rose wall, a cream arched niche with a scalloped edge, a kota-stone floor with a rangoli
    d = ("<linearGradient id='w' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F1B9A8'/><stop offset='1' stop-color='#E59B8E'/></linearGradient>"
         "<linearGradient id='n' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFF4E6'/><stop offset='1' stop-color='#F8E3CC'/></linearGradient>"
         "<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#C9B79A'/><stop offset='1' stop-color='#A8957A'/></linearGradient>"
         "<radialGradient id='sh' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#5A2E24' stop-opacity='.28'/><stop offset='1' stop-color='#5A2E24' stop-opacity='0'/></radialGradient>")
    o = ["<rect width='400' height='600' fill='url(#w)'/>"]
    arch = "M44 534 V170 C44 82 120 34 200 34 C280 34 356 82 356 170 V534 Z"
    o.append(f"<path d='{arch}' fill='url(#n)'/>")
    # scalloped inner edge (cusped arch) traced by small arcs
    pts = []
    for i in range(29):
        t = i/28; a = math.pi*(1 - t)
        pts.append((200 + 150*math.cos(a), 176 - 128*math.sin(a)))
    sc = ''.join(f"<circle cx='{f(x)}' cy='{f(y)}' r='6.5' fill='none' stroke='#D98A6E' stroke-width='1.4'/>" for x, y in pts)
    o.append(sc)
    o.append("<path d='M50 176 V530 M350 176 V530' stroke='#D98A6E' stroke-width='1.4'/>")
    # mandana dots around the niche
    for i in range(46):
        t = i/45; a = math.pi*(1 - t)
        x, y = 200 + 170*math.cos(a), 170 - 146*math.sin(a)
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='2.2' fill='#FFF4E6' opacity='.85'/>")
    for y in range(190, 530, 16):
        o.append(f"<circle cx='30' cy='{y}' r='2.2' fill='#FFF4E6' opacity='.85'/><circle cx='370' cy='{y}' r='2.2' fill='#FFF4E6' opacity='.85'/>")
    # floor
    o.append("<rect y='530' width='400' height='70' fill='url(#fl)'/><rect y='530' width='400' height='3' fill='#8E7B62'/>")
    o.append(''.join(f"<path d='M{x} 533 L{x - 30} 600' stroke='#8E7B62' stroke-width='.8' opacity='.5'/>" for x in range(40, 440, 80)))
    o.append("<ellipse cx='200' cy='560' rx='120' ry='16' fill='url(#sh)'/>")
    # rangoli under the swing
    rg = ["<ellipse cx='200' cy='566' rx='70' ry='14' fill='none' stroke='#FFF4E6' stroke-width='2'/><ellipse cx='200' cy='566' rx='54' ry='10' fill='#E0567A' opacity='.55'/>",
          "<ellipse cx='200' cy='566' rx='36' ry='7' fill='#F39A1C' opacity='.75'/><ellipse cx='200' cy='566' rx='16' ry='3.4' fill='#FFF4E6'/>"]
    for i in range(16):
        a = 2*math.pi*i/16
        rg.append(f"<circle cx='{f(200 + 62*math.cos(a))}' cy='{f(566 + 12*math.sin(a))}' r='2' fill='#FFF4E6'/>")
    o.extend(rg)
    # two little diyas on the floor
    for x in (78, 322):
        o.append(f"<ellipse cx='{x}' cy='548' rx='14' ry='4' fill='#A8482A'/><path d='M{x - 14} 548 Q{x} 560 {x + 14} 548z' fill='#8E3A22'/>"
                 f"<path d='M{x} 534 C{x + 3} 539 {x + 3} 543 {x} 545 C{x - 3} 543 {x - 3} 539 {x} 534z' fill='#FFC046'/><circle cx='{x}' cy='540' r='10' fill='#FFC046' opacity='.18'/>")
    return svg(400, 600, ''.join(o), d)

def swing(with_flowers=False):   # ropes, plank, cushion, bells and rattle on the 400 x 600 stage
    d = ("<linearGradient id='wd' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#B9773E'/><stop offset='.5' stop-color='#8E5226'/><stop offset='1' stop-color='#6A3A18'/></linearGradient>"
         "<linearGradient id='cu' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F38AA6'/><stop offset='.6' stop-color='#D9567C'/><stop offset='1' stop-color='#B23E62'/></linearGradient>"
         "<linearGradient id='go' x1='0' x2='1'><stop offset='0' stop-color='#C98A2E'/><stop offset='.5' stop-color='#FFE08A'/><stop offset='1' stop-color='#C98A2E'/></linearGradient>"
         "<pattern id='tw' width='6' height='8' patternUnits='userSpaceOnUse'><rect width='6' height='8' fill='#D8B27A'/><path d='M0 8 L6 0' stroke='#9E7440' stroke-width='1.6'/></pattern>" + MARI + ROSE)
    o = []
    for x in (110, 290):   # twisted cord ropes
        o.append(f"<rect x='{x - 3}' y='0' width='6' height='412' fill='url(#tw)'/><rect x='{x - 3}' y='0' width='6' height='412' fill='none' stroke='#7E5A2E' stroke-width='.6'/>")
        o.append(f"<path d='M{x - 7} 398 Q{x} 414 {x + 7} 398' stroke='#7E5A2E' stroke-width='3' fill='none'/>")
    # plank with carved ends
    o.append("<path d='M96 404 H304 Q312 404 312 412 V420 Q312 428 304 428 H96 Q88 428 88 420 V412 Q88 404 96 404z' fill='url(#wd)'/>")
    o.append("<path d='M100 410 H300' stroke='#D69A5A' stroke-width='1.4' opacity='.7'/><path d='M100 422 H300' stroke='#4E2A10' stroke-width='1' opacity='.5'/>")
    o.append(''.join(f"<circle cx='{x}' cy='416' r='3' fill='#E3B565'/>" for x in (120, 160, 200, 240, 280)))
    # brass bells at the plank's ends
    for x in (92, 308):
        o.append(f"<path d='M{x} 428 V440' stroke='#7E5A2E' stroke-width='1'/><path d='M{x - 6} 452 Q{x - 6} 440 {x} 440 Q{x + 6} 440 {x + 6} 452z' fill='url(#go)'/><circle cx='{x}' cy='454' r='2' fill='#8A5A14'/>")
    # cushion: pink silk, gota border, name panel left plain (the name is set in the page)
    o.append("<rect x='122' y='372' width='156' height='34' rx='12' fill='url(#cu)'/>")
    o.append("<rect x='126' y='376' width='148' height='26' rx='9' fill='none' stroke='url(#go)' stroke-width='2.2'/>")
    o.append("<rect x='146' y='381' width='108' height='16' rx='4' fill='#FFF1E6' opacity='.92'/>")
    o.append(''.join(f"<circle cx='{x}' cy='389' r='1.6' fill='#FFE08A'/>" for x in (134, 140, 260, 266)))
    o.append("<path d='M122 382 l-8 -4 l2 8z M278 382 l8 -4 l-2 8z' fill='#FFE08A'/>")   # tassels
    # rattle: string and a painted wooden jhunjhuna
    o.append("<path d='M200 428 V458' stroke='#B23358' stroke-width='1.4'/><circle cx='200' cy='466' r='9' fill='#F39A1C'/><path d='M192 466 H208' stroke='#B23358' stroke-width='2.4'/>"
             "<rect x='198' y='474' width='4' height='14' fill='#8E5226'/><circle cx='200' cy='494' r='7' fill='#3E8A6E'/><path d='M194 494 H206' stroke='#FFE08A' stroke-width='2'/>")
    if with_flowers:
        o.append(garlands_on_stage())
    return svg(400, 600, ''.join(o), d)

def garland_strip(h=404, seed=1):   # one vertical string of flowers (24 wide), to sit over a rope
    rnd = random.Random(seed)
    o = ["<path d='M12 0 V{h}' stroke='#4E8A3E' stroke-width='1'/>".format(h=h)]
    y = 10; i = 0
    while y < h - 4:
        k = i % 5
        if k in (0, 3): o.append(marigold(12, y, 8.4))
        elif k == 1: o.append(jasmine(12, y, 7))
        elif k == 2: o.append(rose(12, y, 6.4)); o.append(leaf(16, y + 2, 10, rnd.choice([20, 35])))
        else: o.append(jasmine(12, y, 7)); o.append(leaf(8, y + 2, 10, rnd.choice([150, 165])))
        y += 13.5; i += 1
    return ''.join(o)
def garland():
    return svg(24, 404, garland_strip(), MARI + ROSE)

def swag():   # a scalloped marigold swag across the top of the ropes (400 x 70)
    o = []
    for (x0, x1) in ((0, 110), (110, 290), (290, 400)):
        n = 9 if x1 - x0 > 150 else 6
        depth = 46 if x1 - x0 > 150 else 30
        for i in range(n + 1):
            t = i/n; x = x0 + (x1 - x0)*t; y = 8 + depth*math.sin(math.pi*t)
            o.append(marigold(x, y, 8) if i % 2 == 0 else jasmine(x, y, 6.6))
    for x in (110, 290):
        o.append(rose(x, 10, 9) + leaf(x + 6, 14, 14, 30) + leaf(x - 6, 14, 14, 150))
    return svg(400, 70, ''.join(o), MARI + ROSE)

def garlands_on_stage():
    s = garland_strip()
    return (f"<g transform='translate(98 0)'>{s}</g><g transform='translate(278 0)'>{s}</g>"
            + swag()[swag().index('</defs>') + 7:-6])

def whole():   # the dressed swing on its own (240 x 330) for the cover, the RSVP seal and the closing
    sw = swing(True)
    body = sw[sw.index('</defs>') + 7:-6]
    defs = sw[sw.index('<defs>') + 6:sw.index('</defs>')]
    return svg(240, 330, f"<g transform='translate(120 4) scale(.6) translate(-200 0)'>{body}</g>", defs)

def band():   # page divider: a short marigold-and-jasmine string with a tiny swing in the middle (240 x 30)
    o = []
    for i in range(19):
        x = 6 + i*12.6
        if 100 < x < 140: continue
        o.append(marigold(x, 15, 5.4) if i % 2 == 0 else jasmine(x, 15, 4.6))
    o.append("<path d='M108 0 V20 M132 0 V20' stroke='#9E7440' stroke-width='1.4'/><rect x='104' y='20' width='32' height='5' rx='2' fill='#8E5226'/><rect x='109' y='15' width='22' height='5' rx='2' fill='#D9567C'/>")
    return svg(240, 30, ''.join(o), MARI)

save('wall.svg', wall()); save('swing.svg', swing()); save('garland.svg', garland()); save('swag.svg', swag())
save('swing-whole.svg', whole()); save('band.svg', band())
