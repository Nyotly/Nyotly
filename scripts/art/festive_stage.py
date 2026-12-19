"""Original art for the home page occasion stage: Christmas and New Year's Eve.
Writes small tiling SVGs to public/img/occasions/stage/. Drawn from scratch for NYOTLY."""
import math, random, os
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'img', 'occasions', 'stage')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')

def svg(w, h, body):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{body}</svg>"

# ── Christmas: a pine garland swag with berries and one hanging bauble per swag (repeats across) ──
def christmas_garland():
    random.seed(7); W, H = 140, 50; b = []
    pt = lambda t: ((1-t)**2*0 + 2*(1-t)*t*70 + t*t*W, (1-t)**2*3 + 2*(1-t)*t*30 + t*t*3)
    # needles: short strokes fanning off the swag, two greens
    for i in range(170):
        t = i / 169; x, y = pt(t); a = random.uniform(0, math.tau); L = random.uniform(5, 9)
        c = random.choice(['#2F6B3E', '#3E7F4A', '#24553A', '#4A8C55'])
        b.append(f"<path d='M{f(x)} {f(y)}l{f(L*math.cos(a))} {f(L*math.sin(a)*.7)}' stroke='{c}' stroke-width='1.6' stroke-linecap='round'/>")
    # berries in threes
    for t in (.12, .36, .64, .88):
        x, y = pt(t)
        for dx, dy in ((-2.6, 1.6), (2.4, 1.9), (0, -1.4)):
            b.append(f"<circle cx='{f(x+dx)}' cy='{f(y+dy+2)}' r='2.3' fill='#B3263A'/><circle cx='{f(x+dx-.7)}' cy='{f(y+dy+1.3)}' r='.7' fill='#F6C9C9'/>")
    # bauble on a gold thread from the low point
    x, y = pt(.5); by = y + 13
    b.append(f"<path d='M{f(x)} {f(y+2)}V{f(by-8)}' stroke='#D9B46A' stroke-width='.9'/>")
    b.append(f"<rect x='{f(x-2.6)}' y='{f(by-9.5)}' width='5.2' height='3.2' rx='.8' fill='#D9B46A'/>")
    b.append(f"<circle cx='{f(x)}' cy='{f(by)}' r='6.4' fill='#C9A04E'/><circle cx='{f(x)}' cy='{f(by)}' r='6.4' fill='none' stroke='#8C6A26' stroke-width='.6'/>")
    b.append(f"<path d='M{f(x-6)} {f(by)}q6 3 12 0' fill='none' stroke='#F3E2B4' stroke-width='1' opacity='.8'/>")
    b.append(f"<circle cx='{f(x-2.6)}' cy='{f(by-2.8)}' r='1.8' fill='#FFF3D2' opacity='.8'/>")
    return svg(W, H, ''.join(b))

def snow():
    random.seed(11); W = H = 140; b = []
    for _ in range(26):
        x, y, r = random.uniform(2, W-2), random.uniform(2, H-2), random.choice([1, 1, 1.3, 1.6, 2.2])
        b.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{r}' fill='#FFFFFF' opacity='{random.choice([.5, .7, .9])}'/>")
    for _ in range(2):   # a few six-armed flakes
        x, y, r = random.uniform(10, W-10), random.uniform(10, H-10), random.uniform(3.5, 5)
        arms = ''.join(f"<path d='M{f(x)} {f(y)}l{f(r*math.cos(k*math.pi/3))} {f(r*math.sin(k*math.pi/3))}'/>" for k in range(6))
        b.append(f"<g stroke='#FFFFFF' stroke-width='.9' stroke-linecap='round' opacity='.5'>{arms}</g>")
    return svg(W, H, ''.join(b))

# ── New Year's Eve: gold stars and foil discs hanging on threads of different lengths ──
def nye_hang():
    W, H = 120, 52; b = [f"<path d='M0 2.5H{W}' stroke='#D9B46A' stroke-width='1.2'/>"]
    def star(cx, cy, r, fill):
        p = ' '.join(f"{f(cx+(r if k%2==0 else r*.42)*math.sin(k*math.pi/5))},{f(cy-(r if k%2==0 else r*.42)*math.cos(k*math.pi/5))}" for k in range(10))
        return f"<polygon points='{p}' fill='{fill}'/>"
    items = [(14, 30, 'star', 6.5, '#E8C877'), (38, 17, 'disc', 4, '#F1E3C2'), (60, 40, 'star', 7.5, '#D9B46A'),
             (84, 22, 'disc', 4.4, '#E8C877'), (104, 33, 'star', 5.5, '#F1E3C2')]
    for x, L, kind, r, c in items:
        b.append(f"<path d='M{x} 2.5V{L-r}' stroke='#D9B46A' stroke-width='.7' opacity='.8'/>")
        if kind == 'star':
            b.append(star(x, L, r, c)); b.append(star(x, L, r*.45, '#FFF6DC'))
        else:
            b.append(f"<circle cx='{x}' cy='{L}' r='{r}' fill='{c}'/><ellipse cx='{f(x-r*.3)}' cy='{f(L-r*.35)}' rx='{f(r*.45)}' ry='{f(r*.25)}' fill='#FFFDF4' opacity='.8'/>")
    return svg(W, H, ''.join(b))

def nye_sparkle():
    random.seed(23); W = H = 150; b = []
    def spark(x, y, r, c, o):
        return (f"<path d='M{f(x)} {f(y-r)}C{f(x+r*.14)} {f(y-r*.14)} {f(x+r*.14)} {f(y-r*.14)} {f(x+r)} {f(y)}C{f(x+r*.14)} {f(y+r*.14)} {f(x+r*.14)} {f(y+r*.14)} {f(x)} {f(y+r)}"
                f"C{f(x-r*.14)} {f(y+r*.14)} {f(x-r*.14)} {f(y+r*.14)} {f(x-r)} {f(y)}C{f(x-r*.14)} {f(y-r*.14)} {f(x-r*.14)} {f(y-r*.14)} {f(x)} {f(y-r)}z' fill='{c}' opacity='{o}'/>")
    for _ in range(7): b.append(spark(random.uniform(8, W-8), random.uniform(8, H-8), random.uniform(3, 6.5), random.choice(['#F3DFA8', '#FFF6DC']), random.choice([.6, .85])))
    for _ in range(12):   # bubbles
        x, y, r = random.uniform(4, W-4), random.uniform(4, H-4), random.uniform(1, 2.4)
        b.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='none' stroke='#F3DFA8' stroke-width='.7' opacity='.6'/>")
    for _ in range(8):    # confetti slivers
        x, y = random.uniform(4, W-4), random.uniform(4, H-4)
        b.append(f"<rect x='{f(x)}' y='{f(y)}' width='1.8' height='6' rx='.6' fill='{random.choice(['#E8C877', '#F2B8C6', '#D8DCE6'])}' transform='rotate({random.randint(0,179)} {f(x)} {f(y)})' opacity='.75'/>")
    return svg(W, H, ''.join(b))

for name, s in [('christmas-garland', christmas_garland()), ('christmas-snow', snow()), ('nye-hang', nye_hang()), ('nye-sparkle', nye_sparkle())]:
    open(os.path.join(OUT, name + '.svg'), 'w').write(s)
    print(name, len(s))
