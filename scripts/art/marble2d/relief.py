# Marble Lotus: carvings as height. A shape is drawn flat, its distance to the edge makes it swell like carved stone, and layers are laid over one another.
# Packed for the shader: red and green = slope, blue = height. python relief.py <name|all> <outdir>
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
PI=math.pi
class Slab:
    def __init__(s,w,h,ss=2): s.w,s.h,s.ss=w,h,ss; s.H=np.zeros((h*ss,w*ss),np.float32)
    def mask(s,draw):
        im=Image.new('L',(s.w*s.ss,s.h*s.ss),0); draw(ImageDraw.Draw(im),s.ss); return np.asarray(im)>127
    def add(s,draw,h=1.,r=10.,base=0.,over=True,p=.5):
        'raise a shape: h height, r how far the swelling runs in, base a step at its edge'
        m=s.mask(draw); d=edt(m)/s.ss; q=np.clip(d/r,0,1); b=(1-(1-q)**2)**p*h+base*(d>0)
        s.H=np.where(m,(s.H if over else 0)+b,s.H).astype(np.float32)
    def cut(s,draw,h=1.,r=8.): m=s.mask(draw); d=edt(m)/s.ss; q=np.clip(d/r,0,1); s.H=(s.H-(1-(1-q)**2)*h*m).astype(np.float32)
    def out(s,path,k=1.,soft=1.1,png=False):
        H=gf(s.H,soft*s.ss); r=np.random.default_rng(4); n=gf(r.standard_normal(H.shape),1.6*s.ss)*.10*s.ss+gf(r.standard_normal(H.shape),14*s.ss)*.9*s.ss; H=H+n*.9
        gy,gx=np.gradient(H,1/s.ss); gx*=k; gy*=k; l=np.sqrt(gx**2+gy**2+1); lo,hi=np.percentile(H,.2),np.percentile(H,99.9)
        a=np.stack([-gx/l*.5+.5,-gy/l*.5+.5,np.clip((H-lo)/(hi-lo+1e-6),0,1)],-1); im=Image.fromarray((a*255+.5).astype('uint8')).resize((s.w,s.h),Image.LANCZOS); im.save(path,quality=88,method=6); return a
def petal(cx,cy,a,r0,r1,w,tip=.62,n=28,notch=0):
    'a lotus petal outline from r0 to r1 pointing along a'
    P=[]
    for i in range(n+1): t=i/n; y=w*math.sin(PI*t**tip)**.9*(1-.10*t); P.append((r0+(r1-r0)*t,y))
    P=P+[(x,-y) for x,y in P[::-1]]; c,s=math.cos(a),math.sin(a); return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in P]
def poly(P,k): return [(x*k,y*k) for x,y in P]
def ring(S,cx,cy,r0,r1,h,r=6): S.add(lambda d,k:(d.ellipse([(cx-r1)*k,(cy-r1)*k,(cx+r1)*k,(cy+r1)*k],fill=255),d.ellipse([(cx-r0)*k,(cy-r0)*k,(cx+r0)*k,(cy+r0)*k],fill=0)),h,r)
def beads(S,cx,cy,r,n,b,h): S.add(lambda d,k:[d.ellipse([(cx+r*math.cos(2*PI*i/n)-b)*k,(cy+r*math.sin(2*PI*i/n)-b)*k,(cx+r*math.cos(2*PI*i/n)+b)*k,(cy+r*math.sin(2*PI*i/n)+b)*k],fill=255) for i in range(n)],h,b)
def petals(S,cx,cy,n,r0,r1,w,h,r,off=0,vein=True,tip=.62):
    for par in(0,1): 
        S.add(lambda d,k:[d.polygon(poly(petal(cx,cy,2*PI*(i+off)/n,r0,r1,w,tip),k),fill=255) for i in range(par,n,2)],h*(1 if par else .82),r,h*.18,over=False)
    if vein: S.cut(lambda d,k:[d.polygon(poly(petal(cx,cy,2*PI*(i+off)/n,r0+(r1-r0)*.18,r1-(r1-r0)*.26,w*.52,tip),k),fill=255) for i in range(n)],h*.45,w*.5)
def leafs(S,P,h,r): S.add(lambda d,k:[d.polygon(poly(p,k),fill=255) for p in P],h,r)
def scroll(S,x0,x1,cy,amp,n,h=7,w=5,curl=1):
    'a vine: a wave with a curl and a flower in every hollow'
    L=(x1-x0)/n; pts=[(x0+(x1-x0)*i/900,cy+amp*math.sin(PI*(i/900)*n)) for i in range(-20,921)]
    S.add(lambda d,k:d.line(poly(pts,k),fill=255,width=int(w*2*k),joint='curve'),h,w)
    for i in range(n):
        sg=1 if i%2==0 else -1; cx=x0+L*(i+.5); yy=cy-sg*amp*.10
        sp=[(cx+(amp*1.02-amp*.80*t)*math.cos(-sg*(PI*.0+t*PI*2.2)+(0 if sg>0 else 0)),yy+(amp*1.02-amp*.80*t)*math.sin(-sg*(t*PI*2.2))) for t in np.linspace(0,1,120)]
        S.add(lambda d,k:d.line(poly(sp,k),fill=255,width=int(w*1.5*k),joint='curve'),h*.9,w*.8)
        for a in range(6): S.add(lambda d,k,a=a:d.polygon(poly(petal(cx,yy,a*PI/3+.3,amp*.05,amp*.40,amp*.13),k),fill=255),h*1.1,amp*.10,over=False)
        S.add(lambda d,k:d.ellipse([(cx-amp*.10)*k,(yy-amp*.10)*k,(cx+amp*.10)*k,(yy+amp*.10)*k],fill=255),h*.9,amp*.10)
        for q,(t,b) in enumerate(((.18,.8),(.36,1.9),(.55,2.8))): j=int(t*119); X,Y=sp[j]; S.add(lambda d,k,X=X,Y=Y,b=b:d.polygon(poly(petal(X,Y,-sg*(t*PI*2.2)+sg*(.4),0,amp*.36,amp*.10),k),fill=255),h*.9,amp*.08)
def ceiling(o,N=1200):
    S=Slab(N,N); c=N/2; u=N/1200
    ring(S,c,c,0,598*u,10,20); ring(S,c,c,560*u,592*u,8,8); beads(S,c,c,576*u,96,8*u,10)
    petals(S,c,c,48,470*u,556*u,30*u,16*u,14*u); ring(S,c,c,452*u,470*u,16*u,8*u)
    n=16                                                      # a circle of lotus roundels joined by leaves
    ring(S,c,c,330*u,452*u,2,4)
    for i in range(n):
        a=2*PI*i/n; x,y=c+391*u*math.cos(a),c+391*u*math.sin(a); ring(S,x,y,46*u,54*u,14*u,5*u); petals(S,x,y,10,9*u,43*u,12*u,14*u,9*u,off=.5); beads(S,x,y,0,1,10*u,16*u)
        b=a+PI/n; X,Y=c+391*u*math.cos(b),c+391*u*math.sin(b)
        for sg in(-1,1): leafs(S,[petal(X,Y,b+(PI/2 if sg>0 else -PI/2)*0+(0 if sg>0 else PI),0,52*u,15*u)],13*u,11*u)
        for q in(-1,1): leafs(S,[petal(X,Y,b+q*PI/2+.0,2*u,20*u,7*u)],10*u,6*u)
    ring(S,c,c,316*u,332*u,18*u,8*u); beads(S,c,c,304*u,72,6.5*u,9*u)
    petals(S,c,c,32,206*u,296*u,30*u,24*u,18*u); petals(S,c,c,24,136*u,222*u,30*u,32*u,20*u,off=.5); petals(S,c,c,16,74*u,156*u,29*u,40*u,22*u); petals(S,c,c,10,24*u,96*u,27*u,48*u,20*u,off=.5)
    ring(S,c,c,0,40*u,60*u,34*u); beads(S,c,c,25*u,12,4.6*u,8*u); beads(S,c,c,11*u,6,4.4*u,8*u); beads(S,c,c,0,1,5*u,8*u); S.out(o,1.05)
def frieze(o):
    S=Slab(1200,240); S.add(lambda d,k:(d.rectangle([-50,14*k,1300*k,30*k],fill=255),d.rectangle([-50,210*k,1300*k,226*k],fill=255)),8,7); S.add(lambda d,k:[d.ellipse([(x*20-6)*k,(y-6)*k,(x*20+6)*k,(y+6)*k],fill=255) for x in range(61) for y in(44,196)],8,6); scroll(S,0,1200,120,56,8,11,6); S.out(o,1.05)
def niche(o):
    'a lamp niche: a cusped arch between two pillars, under a stepped roof'
    W,H=600,900; S=Slab(W,H); c=300
    S.add(lambda d,k:d.rectangle([40*k,40*k,560*k,880*k],fill=255),10,8)
    for i in range(6): S.add(lambda d,k,i=i:d.rectangle([(70+i*30)*k,(210-i*26)*k,(530-i*30)*k,(232-i*26)*k],fill=255),9,8,5)
    S.add(lambda d,k:d.polygon(poly([(c-26,80),(c+26,80),(c+18,50),(c,22),(c-18,50)],k),fill=255),16,14); petals(S,c,150,8,6,34,11,16,9)
    def arch(g):
        P=[(c-150+g,820)]; n=160
        for j in range(n+1): a=PI-PI*j/n; q=1-.10*(1-abs(math.cos((a-PI/2)*4.5)))**.8*1.5; r=(150-g)*q; P.append((c+r*math.cos(a),430-r*1.12*math.sin(a)))
        return P+[(c+150-g,820)]
    S.add(lambda d,k:d.polygon(poly(arch(-26),k),fill=255),14,8); m=S.mask(lambda d,k:d.polygon(poly(arch(0),k),fill=255)); d=edt(m)/S.ss; S.H=np.where(m,-26*np.clip(d/26,0,1)**.7,S.H).astype(np.float32)
    for sg in(-1,1):
        x=c+sg*205
        for y0,y1,w in((300,812,20),(286,304,32),(262,288,40),(470,484,27),(496,506,27),(640,654,27),(800,826,34),(824,856,42)): S.add(lambda d,k,y0=y0,y1=y1,w=w:d.rounded_rectangle([(x-w)*k,y0*k,(x+w)*k,y1*k],radius=6*k,fill=255),20,w,4)
        for y in(390,560,725): petals(S,x,y,8,3,22,7,9,6); 
        S.cut(lambda d,k:[d.rectangle([(x+q*9-1.6)*k,(y0)*k,(x+q*9+1.6)*k,(y1)*k],fill=255) for q in(-1,0,1) for y0,y1 in((312,362),(420,464),(512,532),(588,634),(660,697),(753,794))],6,3)
    S.add(lambda d,k:d.rectangle([110*k,826*k,490*k,872*k],fill=255),14,10,4); S.out(o,1.)
def tree(o):
    'the wish tree: a trunk, curling boughs, leaves and twelve open flowers'
    W,H=900,1100; S=Slab(W,H); r=np.random.default_rng(11); B=[]; L=[]; F=[]
    def bough(x,y,a,l,w,dep,sg):
        P=[(x,y)]; n=int(l/6)
        for i in range(n): a+=sg*(.010+.050*(i/n)**2.2)*(1.3 if dep>1 else .8); x+=6*math.cos(a); y+=6*math.sin(a); P.append((x,y))
        B.append((P,w)); 
        for i in range(8,n,6 if dep else 9):
            for s_ in(-1,1): X,Y=P[i]; b=math.atan2(P[i][1]-P[i-1][1],P[i][0]-P[i-1][0])+s_*.85; L.append(petal(X,Y,b,w*.3,30+r.random()*14,9))
        F.append((x,y))
        if dep<2:
            for f in((.34,1),(.62,-1)) if dep==0 else ((.5,1),): j=int(n*f[0]); X,Y=P[j]; b=math.atan2(P[j][1]-P[j-1][1],P[j][0]-P[j-1][0]); bough(X,Y,b-sg*f[1]*.75,l*.60,w*.62,dep+1,-sg*f[1])
    tr=[(450+10*math.sin(t*5),1080-t*530) for t in np.linspace(0,1,80)]
    for sg in(-1,1): bough(450,820,-PI/2+sg*1.15,330,11,0,sg*-1); bough(452,690,-PI/2+sg*.85,360,11,0,sg*-1); bough(456,560,-PI/2+sg*.36,380,11,0,sg*-1)
    leafs(S,L,9,7)
    S.add(lambda d,k:[d.line(poly(P,k),fill=255,width=int(w*1.7*k),joint='curve') for P,w in B],14,9,over=False)
    S.add(lambda d,k:d.polygon(poly([(x-9-11*(1-i/79)-26*(1-i/79)**3,y) for i,(x,y) in enumerate(tr)]+[(x+9+11*(1-i/79)+26*(1-i/79)**3,y) for i,(x,y) in list(enumerate(tr))[::-1]],k),fill=255),26,24,over=False)
    for x,y in F:
        if 30<x<870 and 30<y<1060: petals(S,x,y,10,5,32,9,18,9); beads(S,x,y,0,1,8,20)
    S.add(lambda d,k:[d.arc([(x-60)*k,(1050-0)*k,(x+60)*k,(1130)*k],180,360,fill=255,width=int(9*k)) for x in range(30,900,60)],9,5); S.out(o,1.05)
def seals(o):
    'four small carvings side by side: lotus bud, kalash, mirror, pair of fish'
    S=Slab(1600,400); c=200
    for i in range(4): ring(S,200+400*i,200,176,190,12,7); beads(S,200+400*i,200,164,44,4.5,8)
    for a,l,w,h in((-PI/2,130,34,30),(-PI/2-.45,122,30,22),(-PI/2+.45,122,30,22),(-PI/2-.95,112,26,16),(-PI/2+.95,112,26,16)): pass
    for a,l,w,h in((-PI/2-1.25,120,26,14),(-PI/2+1.25,120,26,14),(-PI/2-.85,126,30,20),(-PI/2+.85,126,30,20),(-PI/2-.42,132,32,27),(-PI/2+.42,132,32,27),(-PI/2,140,36,36)): leafs(S,[petal(200,262,a,0,l,w,.72)],h,18)
    S.add(lambda d,k:d.rounded_rectangle([150*k,262*k,250*k,280*k],radius=8*k,fill=255),20,9,3); S.add(lambda d,k:d.polygon(poly(petal(200,276,PI/2,0,50,22),k),fill=255),16,12)
    x=600; S.add(lambda d,k:d.ellipse([(x-74)*k,176*k,(x+74)*k,312*k],fill=255),44,60); S.add(lambda d,k:(d.rectangle([(x-34)*k,152*k,(x+34)*k,190*k],fill=255),d.rounded_rectangle([(x-52)*k,142*k,(x+52)*k,160*k],radius=8*k,fill=255),d.rounded_rectangle([(x-44)*k,304*k,(x+44)*k,320*k],radius=6*k,fill=255)),30,12,over=False)
    for a in(-2.45,-2.0,-1.57,-1.14,-.69): leafs(S,[petal(x,146,a,0,84,17,.7)],20,12)
    S.add(lambda d,k:d.ellipse([(x-24)*k,84*k,(x+24)*k,140*k],fill=255),34,24,over=False); petals(S,x,244,8,5,34,11,14,8)
    x=1000; ring(S,x,176,58,78,24,10); ring(S,x,176,0,56,8,30); petals(S,x,176,16,74,104,12,14,8); S.add(lambda d,k:(d.rounded_rectangle([(x-9)*k,250*k,(x+9)*k,336*k],radius=8*k,fill=255),d.ellipse([(x-15)*k,286*k,(x+15)*k,312*k],fill=255)),24,9)
    x=1400
    for sg in(-1,1):
        P=[(x+sg*(34+24*math.sin(PI*t)*1.),110+170*t) for t in np.linspace(0,1,60)]; w=lambda t:31*max(0,math.sin(PI*t**.8))**.62+.5
        L=[(px-w(i/59)*.9,py) for i,(px,py) in enumerate(P)]; Q=[(px+w(i/59)*.9,py) for i,(px,py) in enumerate(P)]; S.add(lambda d,k:d.polygon(poly(L+Q[::-1],k),fill=255),30,24,over=False)
        X,Y=P[-1]; leafs(S,[petal(X,Y-6,PI/2+q,0,48,14) for q in(-.5,.5)],16,9); S.cut(lambda d,k:[d.arc([(P[j][0]-20)*k,(P[j][1]-14)*k,(P[j][0]+20)*k,(P[j][1]+12)*k],20,160,fill=255,width=int(3*k)) for j in range(20,54,7)],8,2); S.add(lambda d,k:d.ellipse([(P[8][0]-5+sg*4)*k,(P[8][1]-5)*k,(P[8][0]+5+sg*4)*k,(P[8][1]+5)*k],fill=255),10,5)
    S.out(o,1.05)
def stone(o):
    'plain dressed marble, for the slabs that names are cut into; it repeats'
    S=Slab(512,512,1); S.out(o,1.)
ALL=dict(ceiling=ceiling,frieze=frieze,niche=niche,tree=tree,seals=seals)
if __name__=='__main__':
    n,out=sys.argv[1:3]
    for k in(ALL if n=='all' else n.split(',')): ALL[k](f'{out}/{k}.webp'); print(k)
