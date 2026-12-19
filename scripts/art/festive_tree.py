# NYOTLY original artwork generator: the Enchanted Christmas tree (public/engine/templates/enchanted-christmas-001/assets/tree.svg).
# Tiered evergreen with drooping branch tips, needle strokes, gold garlands (pathLength=1 so they can be drawn on),
# ornaments (class .orn, --i = order bottom→top) and a star (.star). Deterministic (seeded).
import random, math
random.seed(25)
W,H=400,640
out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
'<!-- NYOTLY original: an evergreen tree with gold garlands, ornaments and a star (no text) -->',
'<defs><radialGradient id="og" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#FFF6DC"/><stop offset=".45" stop-color="#E2C27A"/><stop offset="1" stop-color="#8A6A2A"/></radialGradient>',
'<radialGradient id="ob" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#F2B9B0"/><stop offset=".45" stop-color="#8E1F2C"/><stop offset="1" stop-color="#4A0E16"/></radialGradient>',
'<radialGradient id="oi" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#F1EADB"/><stop offset="1" stop-color="#B9AE95"/></radialGradient>',
'<linearGradient id="gd" x1="0" x2="1"><stop offset="0" stop-color="#9C7A34"/><stop offset=".5" stop-color="#F3DC9B"/><stop offset="1" stop-color="#9C7A34"/></linearGradient>',
'<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF1C4" stop-opacity=".95"/><stop offset=".4" stop-color="#F3D27E" stop-opacity=".35"/><stop offset="1" stop-color="#F3D27E" stop-opacity="0"/></radialGradient>',
'<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1E14" stop-opacity=".55"/><stop offset=".45" stop-color="#0B1E14" stop-opacity="0"/><stop offset="1" stop-color="#7FB08F" stop-opacity=".12"/></linearGradient>',
'<filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter></defs>']
cx=200; top=96; base=548
tiers=7
greens=['#163325','#1B3B2B','#204432','#244B38','#28523D','#2C5942','#305F47']
# trunk and stand
out.append('<path d="M188 540h24l4 46h-32z" fill="#4B3122"/>')
out.append('<path d="M150 586h100l-8 22h-84z" fill="url(#gd)"/><path d="M142 606h116v8H142z" fill="#8A6A2A"/>')
layers=[]
for t in range(tiers):
    k=t/(tiers-1)
    y0=top+ (base-top)*(t*0.118)   # tier apex
    y1=top+ (base-top)*(0.24+0.76*k) # tier bottom
    half=34+ 136*k
    # scalloped bottom edge: drooping tips
    n=4+t
    pts=[f'M{cx} {y0:.1f}']
    # right edge down
    pts.append(f'Q{cx+half*0.55:.1f} {(y0+y1)/2+8:.1f} {cx+half:.1f} {y1:.1f}')
    # scallops back to left
    for i in range(n):
        xa=cx+half-(2*half)*(i/n); xb=cx+half-(2*half)*((i+1)/n)
        mid=(xa+xb)/2
        out_y=y1+6+random.uniform(-2,3)
        pts.append(f'Q{mid:.1f} {out_y+10:.1f} {xb:.1f} {y1+random.uniform(-3,2):.1f}')
    pts.append(f'Q{cx-half*0.55:.1f} {(y0+y1)/2+8:.1f} {cx} {y0:.1f}Z')
    layers.append((t,y0,y1,half,' '.join(pts)))
for t,y0,y1,half,d in reversed(layers):
    out.append(f'<path d="{d}" fill="{greens[t]}" stroke="#0F2419" stroke-width="1" stroke-opacity=".5"/>')
    out.append(f'<path d="{d}" fill="url(#shade)"/>')
    # needle texture: short strokes fanning outward/down
    g=[]
    for _ in range(int(40+half*0.9)):
        yy=random.uniform(y0+(y1-y0)*0.25,y1)
        frac=(yy-y0)/(y1-y0)
        span=half*frac*0.95
        xx=cx+random.uniform(-span,span)
        ang=math.atan2(yy-y0, xx-cx+0.001)
        L=random.uniform(5,11)
        dx=L*(0.5 if xx>cx else -0.5); dy=L*0.8
        col=random.choice(['#3E7356','#4A8263','#2F6248','#5C9474'])
        g.append(f'<path d="M{xx:.1f} {yy:.1f}l{dx:.1f} {dy:.1f}" stroke="{col}" stroke-width="1.2" stroke-linecap="round" opacity="{random.uniform(.35,.8):.2f}"/>')
    out.extend(g)
    # snow dusting on the tips
    for _ in range(int(3+half/30)):
        xx=cx+random.uniform(-half*0.9,half*0.9); yy=y1+random.uniform(-4,4)
        out.append(f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="{random.uniform(3,7):.1f}" ry="1.6" fill="#F7F4EC" opacity=".85"/>')
# garlands: gentle swags across the tree, drawn with pathLength=1
garl=[]
for i,(yA,yB) in enumerate([(170,205),(240,285),(320,370),(400,452),(470,520)]):
    t=(yA-top)/(base-top); half=34+136*min(1,max(0,(yA-top)/(base-top)))*0.92
    xa=cx-half*0.88; xb=cx+half*0.95
    if i%2: xa,xb=xb,xa; yA,yB=yA,yB
    d=f'M{xa:.1f} {yA}Q{cx:.1f} {(yA+yB)/2+26:.1f} {xb:.1f} {yB}'
    garl.append(f'<path class="garland" pathLength="1" style="--i:{4-i}" d="{d}" fill="none" stroke="url(#gd)" stroke-width="2.2" stroke-linecap="round"/>')
    # tiny lights along the garland
    for j in range(1,8):
        s=j/8
        x=(1-s)**2*xa+2*(1-s)*s*cx+s**2*xb; y=(1-s)**2*yA+2*(1-s)*s*((yA+yB)/2+26)+s**2*yB
        garl.append(f'<circle class="lt" style="--i:{4-i}" cx="{x:.1f}" cy="{y:.1f}" r="1.8" fill="#FFF3CF"/>')
out.extend(garl)
# ornaments
orns=[]
for _ in range(400):
    if len(orns)>=24: break
    yy=random.uniform(150,525); frac=(yy-top)/(base-top); span=(34+136*frac)*0.72
    xx=cx+random.uniform(-span,span); r=random.uniform(6,10)
    if any((xx-a)**2+(yy-b)**2<(r+c+10)**2 for a,b,c,_ in orns): continue
    orns.append((xx,yy,r,random.choice(['og','og','ob','oi'])))
orns.sort(key=lambda o:-o[1])
for i,(x,y,r,g) in enumerate(orns):
    out.append(f'<g class="orn" style="--i:{i}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r*2.2:.1f}" fill="url(#glow)" class="halo"/><path d="M{x:.1f} {y-r-5:.1f}v4" stroke="#C9A45A" stroke-width="1"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#{g})"/><rect x="{x-2.2:.1f}" y="{y-r-2.4:.1f}" width="4.4" height="3" rx=".8" fill="#C9A45A"/></g>')
# star
def star(cx,cy,R,r):
    p=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=R if i%2==0 else r
        p.append(f'{cx+rr*math.cos(a):.1f} {cy+rr*math.sin(a):.1f}')
    return 'M'+'L'.join(p)+'Z'
out.append(f'<g class="star"><circle cx="{cx}" cy="78" r="44" fill="url(#glow)" class="halo"/><path d="{star(cx,78,22,9)}" fill="url(#gd)" stroke="#8A6A2A" stroke-width="1"/><path d="{star(cx,78,10,4)}" fill="#FFF6DC" opacity=".8"/></g>')
out.append('</svg>')
open('public/engine/templates/enchanted-christmas-001/assets/tree.svg','w').write('\n'.join(out))
print('ok',len(orns))
