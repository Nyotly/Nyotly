# Hill Station: a travel poster in four inks, each printed on its own. python riso.py → separations for the cover, five bands of hillside, a train, stamps
import numpy as np, os, sys; from PIL import Image, ImageDraw; from scipy.ndimage import gaussian_filter as G, zoom
T='/home/claude/nyotly/public/engine/templates/save-the-date-001/assets/'; os.makedirs(T,exist_ok=True)
INK={'apricot':(244,164,92),'brick':(206,66,38),'teal':(38,128,126),'pine':(12,58,64)}; PAPER=(252,240,214)
class Print:
    def __init__(z,W,H,seed=1): z.W,z.H=W*2,H*2; z.r=np.random.default_rng(seed); z.p={k:np.zeros((z.H,z.W),np.float32) for k in INK}; n=z.r.random((z.H,z.W)).astype(np.float32); z.n=np.argsort(np.argsort(G(n,.75).ravel()[:1])) if False else (lambda q:(q-q.min())/(q.max()-q.min()))(G(n,.7)-G(n,2.4)); z.n=np.clip((z.n-.5)*2.6+.5,0,1); z.yy,z.xx=np.mgrid[:z.H,:z.W].astype(np.float32); z.yy/=z.H; z.xx/=z.W
    def tone(z,d): return (d>z.n).astype(np.float32)   # shade made of grains
    def put(z,ink,m,d=1.,over=()):   # print a shape in one ink; `over` names inks knocked out under it
        v=m*(z.tone(d) if not np.isscalar(d) else (z.tone(np.full_like(m,d)) if d<1 else 1)); z.p[ink]=np.maximum(z.p[ink],v)
        for o in over: z.p[o]*=1-m
    def poly(z,L):   # list of polygons in 0..1 → mask
        i=Image.new('L',(z.W,z.H),0); d=ImageDraw.Draw(i)
        for q in L: d.polygon([(x*z.W,y*z.H) for x,y in q],fill=255)
        return np.asarray(i,np.float32)/255
    def ridge(z,y,a,s,rough=.5,peaks=0):   # height of a hill line across the sheet
        r=np.random.default_rng(s); x=np.linspace(0,1,z.W); h=np.zeros(z.W)
        for k in range(1,9): h+=np.sin(x*2*np.pi*(k*.62+r.random()*.4)+r.random()*6.3)/k**(1.65-rough)
        if peaks: h+=peaks*sum(np.maximum(0,1-np.abs(x-c)/w)*q for c,w,q in [(r.random(),.10+.16*r.random(),.5+r.random()) for _ in range(6)])
        h=(h-h.mean())/np.abs(h).max(); return y-a*h
    def below(z,h): return (z.yy>h[None,:]).astype(np.float32)
    def pines(z,h,n,size,s,x0=0,x1=1,asp=None):
        r=np.random.default_rng(s); L=[]; a=z.H/z.W
        for x in np.sort(r.uniform(x0,x1,n)):
            y=np.interp(x,np.linspace(0,1,z.W),h)+size*.06; H=size*r.uniform(.62,1.25); w=H*a*r.uniform(.17,.23); t=r.integers(5,8); P=[(x,y-H)]; Rr=[]
            for i in range(t): q=(i+1)/t; yy=y-H*(1-q*.90); ww=w*(q**.85)*r.uniform(.86,1.1); Rr.append((x+ww,yy+H*.018)); Rr.append((x+ww*.50,yy-H*.030))
            P+=Rr; P.append((x+w*.10,y-H*.06)); P.append((x+w*.10,y)); P.append((x-w*.10,y)); P.append((x-w*.10,y-H*.06)); P+=[(2*x-p,q) for p,q in Rr[::-1]]; L.append(P)
        return L
    def disc(z,cx,cy,r): return ((((z.xx-cx)*z.W)**2+((z.yy-cy)*z.H)**2)<(r*z.W)**2).astype(np.float32)
    def viaduct(z,yt,yb,x0,x1,n,tiers=1):   # arches, one row on another
        a=z.H/z.W; L=[]; holes=[]; w=(x1-x0)/n; hh=(yb-yt)/tiers; L.append([(x0,yt),(x1,yt),(x1,yb),(x0,yb)])
        for t in range(tiers):
            for i in range(n):
                cx=x0+w*(i+.5); rw=w*.36; top=yt+hh*t+hh*.17; sp=top+rw/a; holes.append([(cx-rw,yt+hh*(t+1) if t==tiers-1 else yt+hh*(t+.97)),(cx-rw,sp)]+[(cx-rw*np.cos(q),sp-rw/a*np.sin(q)) for q in np.linspace(0,np.pi,24)]+[(cx+rw,sp),(cx+rw,yt+hh*(t+1) if t==tiers-1 else yt+hh*(t+.97))])
        return np.clip(z.poly(L)-z.poly(holes),0,1),z.poly(holes)
    def house(z,x,y,w,roof='brick'):
        a=z.W/z.H; h=w*a*.62; wall=[(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y),(x-w/2,y)]; r=[(x-w*.62,y-h*.92),(x-w*.30,y-h*1.95),(x+w*.30,y-h*1.95),(x+w*.62,y-h*.92)]; win=[[(x+w*q-w*.055,y-h*.70),(x+w*q+w*.055,y-h*.70),(x+w*q+w*.055,y-h*.28),(x+w*q-w*.055,y-h*.28)] for q in(-.32,-.11,.11,.32)]; return wall,r,win
    def town(z,L):
        W=z.poly([q[0] for q in L]); Rf=z.poly([q[1] for q in L]); N=z.poly([w for q in L for w in q[2]]); 
        for k in INK: z.p[k]*=(1-W)*(1-Rf)
        z.put('apricot',W,.26); z.put('brick',Rf,.95); z.put('pine',Rf*(z.xx*0+1),.10); z.put('pine',N,.92)
    def out(z,inks=INK,bg=PAPER,shift=1):   # the sheet, every ink multiplied on the one before, a hair out of register
        o=np.ones((z.H,z.W,3),np.float32)*np.array(bg,np.float32)/255; off={'apricot':(0,0),'brick':(2,-1),'teal':(-1,2),'pine':(1,1)}
        for k in inks: m=np.roll(z.p[k],tuple(q*shift for q in off[k]),(0,1))[...,None]*(.93+.07*z.n[...,None]); c=np.array(INK[k],np.float32)/255; o=o*(1-m)+o*c*m if k!='pine' else o*(1-m)+(o*.18+.82)*c*m
        return Image.fromarray((np.clip(o,0,1)*255).astype('u1')).resize((z.W//2,z.H//2),1)
    def sep(z,k):   # one ink on nothing, for printing in front of the guest
        a=Image.fromarray((np.clip(z.p[k]*(.93+.07*z.n),0,1)*255).astype('u1')).resize((z.W//2,z.H//2),1); i=Image.new('RGBA',a.size,(*INK[k],255)); i.putalpha(a); return i
def sv(i,n,q=76): i.save(T+n+'.webp',quality=q,method=6); print(n,i.size,os.path.getsize(T+n+'.webp')//1024)
def cover(W,H,wide):
    z=Print(W,H,3); cx,cy,r=(.5,.300,.335) if not wide else (.5,.36,.175); sun=z.disc(cx,cy,r)
    z.put('apricot',np.ones((z.H,z.W),np.float32),np.clip(.02+.62*z.yy/.62,0,.66)*(1-.0*sun)); [z.put('apricot',z.disc(cx,cy,r*q),d) for q,d in((1.75,.36),(1.38,.58))]
    z.p['apricot']*=1-sun; z.put('apricot',sun,1.); z.put('brick',sun,np.clip(.62+.55*(z.yy-cy)/(r*z.W/z.H),.45,1.))
    h=z.ridge(.560,.060,11,.62,1.2); m=z.below(h); z.p['brick']*=1-m; z.p['apricot']*=1-m*.9; g=np.clip((z.yy-h[None,:])/.16,0,1); z.put('teal',m,.50-.34*g); snow=m*(z.yy<(h+.030+.012*np.sin(np.linspace(0,90,z.W))+.010*np.sin(np.linspace(0,231,z.W)))[None,:]); z.p['teal']*=1-snow; z.put('teal',snow,.10)
    h=z.ridge(.640,.045,23,.5,.5); m=z.below(h); g=np.clip((z.yy-h[None,:])/.15,0,1); z.p['teal']*=1-m; z.put('teal',m,.90-.52*g); z.put('teal',z.poly(z.pines(h,70 if not wide else 120,.030,5)),1.)
    h=z.ridge(.715,.030,31,.5); m=z.below(h); g=np.clip((z.yy-h[None,:])/.14,0,1); P=z.poly(z.pines(h,60 if not wide else 105,.052,7)); z.p['teal']*=1-m; z.put('teal',np.maximum(m,P),1.); z.put('pine',np.maximum(m,P),np.clip(.50-.42*g,0,1))
    L=[z.house(x,y,w) for x,y,w in(((.17,.735,.10),(.28,.722,.085),(.80,.728,.095),(.90,.742,.11)) if not wide else ((.10,.735,.05),(.155,.722,.042),(.84,.728,.046),(.90,.74,.055)))]; z.town(L)
    yt,yb=(.782,.965) if not wide else (.80,1.0); V,O=z.viaduct(yt,yb,-.02,1.02,7 if not wide else 15,2 if not wide else 1); band=z.poly([[(0,yt),(1,yt),(1,1),(0,1)]]); 
    for k in INK: z.p[k]*=1-band
    z.put('teal',band,.92); z.put('pine',band,np.clip(.25+1.2*(z.yy-yt)/(1-yt),0,.8)); 
    for k in INK: z.p[k]*=1-V
    z.put('apricot',V,np.clip(.35+2.2*(z.yy-yt),0,1)); z.put('brick',V,np.clip(.02+2.0*(z.yy-yt),0,.55)); rail=z.poly([[(0,yt-.006),(1,yt-.006),(1,yt+.004),(0,yt+.004)]]+[[(q/60,yt-.010),(q/60+.005,yt-.010),(q/60+.005,yt+.002),(q/60,yt+.002)] for q in range(61)]); z.put('pine',rail,1.)
    h=z.ridge(.985 if not wide else .99,.018,47,.5); z.put('pine',np.maximum(z.below(h),z.poly(z.pines(h,10,.19,9,-.03,.27)+z.pines(h,11,.19,12,.74,1.03)+z.pines(h,13,.085,15,.25,.77))),1.); return z
def band(n,W,H,wide):   # five pieces of hillside for the train to cross; the track lies at 74% of the height
    z=Print(W,H,60+n); Y=.74; one=np.ones((z.H,z.W),np.float32); k=2.1 if wide else 1
    if n==0:   # the plains: wheat, a level line, the small station
        z.put('apricot',one,np.clip(.66*z.yy,0,.6)); h=z.ridge(.46,.05,5,.6,.9); z.put('teal',z.below(h),np.clip(.42-.5*(z.yy-.4),0,1)); h=z.ridge(.60,.02,6); m=z.below(h); z.p['teal']*=1-m; z.put('apricot',m,1.); z.put('brick',m,np.clip(.1+.8*(z.yy-.6),0,1)); z.town([z.house(.22/k+.1,.715,.24/k),z.house(.80,.715,.15/k)]); z.put('pine',z.poly(z.pines(h,int(16*k),.10,3,.42,1)),1.)
    if n==1:   # loops in the pines
        z.put('apricot',one,.22+.2*z.yy); h=z.ridge(.30,.09,15,.6,1.); z.put('teal',z.below(h),np.clip(.40-.4*(z.yy-.3),.05,1)); h=z.ridge(.45,.05,16); m=np.maximum(z.below(h),z.poly(z.pines(h,int(40*k),.11,4))); z.p['teal']*=1-m; z.put('teal',m,np.clip(1.05-1.1*(z.yy-.42),.4,1)); h=z.ridge(.62,.03,18); m=np.maximum(z.below(h),z.poly(z.pines(h,int(34*k),.21,8))); z.put('teal',m,1.); z.put('pine',m,np.clip(.62-.9*(z.yy-.5),.1,1))
    if n==2:   # the long viaduct
        z.put('apricot',one,np.clip(.7-.7*z.yy,.06,1)); z.put('brick',z.disc(.72,.26,.11/k),1.); h=z.ridge(.34,.08,25,.6,1.3); m=z.below(h); z.p['brick']*=1-m; z.p['apricot']*=1-m; z.put('teal',m,np.clip(.52-.6*(z.yy-.3),.06,1)); V,O=z.viaduct(Y,1.02,-.02,1.02,int(6*k),1)
        for q in INK: z.p[q]*=1-np.maximum(V,O)
        z.put('teal',O,.9); z.put('pine',O,np.clip(.3+2*(z.yy-Y),0,.9)); z.put('apricot',V,np.clip(.3+2*(z.yy-Y),0,1)); z.put('brick',V,np.clip(1.6*(z.yy-Y),0,.6))
    if n==3:   # rock and a tunnel with its number
        z.put('apricot',one,.30); h=z.ridge(.22,.10,35,.6,1.5); m=z.below(h); z.put('teal',m,np.clip(.9-.8*(z.yy-.2),.3,1)); h=z.ridge(.40,.07,36,.9); m=z.below(h); z.p['teal']*=1-m; z.put('brick',m,np.clip(.35+.9*(z.yy-.4),0,.95)); z.put('apricot',m,1.); z.put('pine',m,np.clip(1.1*(z.yy-.45),0,.5)); z.put('pine',z.poly(z.pines(h,int(18*k),.13,8)),1.)
    if n==4:   # the town under snow
        z.put('teal',one,np.clip(.34-.3*z.yy,.02,1)); h=z.ridge(.30,.09,45,.6,1.3); m=z.below(h); z.p['teal']*=1-m; z.put('teal',m,np.clip(.05+.5*(z.yy-.3),0,.4)); h=z.ridge(.50,.03,46); m=np.maximum(z.below(h),z.poly(z.pines(h,int(26*k),.14,9))); z.p['teal']*=1-m; z.put('teal',m,.8); z.put('pine',m,.35); N=int(6*k); L=[z.house((i+.5)/N,.712-.085*((i*37)%5)/5,(.125+.045*((i*13)%4)/4)/k) for i in range(N)]; z.town(L); caps=z.poly([[r[1],(r[1][0]*.52+r[0][0]*.48,r[1][1]*.52+r[0][1]*.48),(r[1][0]*.2+r[2][0]*.8,r[1][1]+(r[0][1]-r[1][1])*.30),(r[2][0]*.45+r[3][0]*.55,r[2][1]*.45+r[3][1]*.55),r[2]] for _,r,_ in L])
        for q in INK: z.p[q]*=1-caps
        z.put('teal',caps,.05); fl=z.r.random((170,3)); z.put('teal',np.zeros_like(one),0.); [z.p.__setitem__(q,z.p[q]*(1-z.poly([[(x+.004*np.cos(t)/k*(1+c),y+.0065*np.sin(t)*(1+c)) for t in np.linspace(0,6.28,9)] for x,y,c in fl]))) for q in INK]
    if n!=2:
        g=z.below(z.ridge(Y+.012,.004,71+n)); 
        for q in INK: z.p[q]*=1-g
        if n==4: z.put('teal',g,np.clip(.03+.9*(z.yy-Y),0,.35))
        elif n in(0,3): z.put('apricot',g,1.); z.put('brick',g,np.clip(.2+2.4*(z.yy-Y),0,.9)); z.put('pine',g,np.clip(1.4*(z.yy-Y-.1),0,.6))
        else: z.put('teal',g,1.); z.put('pine',g,np.clip(.4+2*(z.yy-Y),0,.95))
    if n!=2: z.put('pine',z.poly([p for q in range(int(3*k)) for x in [(q+.62)/int(3*k)] for p in ([(x-.0028/k,Y-.36),(x+.0028/k,Y-.36),(x+.0028/k,Y),(x-.0028/k,Y)],[(x-.030/k,Y-.335),(x+.030/k,Y-.335),(x+.030/k,Y-.323),(x-.030/k,Y-.323)],[(x-.022/k,Y-.295),(x+.022/k,Y-.295),(x+.022/k,Y-.284),(x-.022/k,Y-.284)])]),1.)
    if n in(1,3): z.put('pine',z.poly(z.pines(np.full(z.W,1.03),int(13*k),.24,33+n)),1.)
    a=z.W/z.H; ties=int(46*k); z.put('pine',z.poly([[(0,Y-.004),(1,Y-.004),(1,Y+.008),(0,Y+.008)]]+[[(q/ties,Y+.004),(q/ties+.35/ties,Y+.004),(q/ties+.35/ties,Y+.022),(q/ties,Y+.022)] for q in range(ties+1)]),1.); return z
def train():   # an engine and three coaches, drawn flat, facing right
    k=4; W,H=1200*k,170*k; i=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(i); c={q:(*v,255) for q,v in INK.items()}; pp=(*PAPER,255); R=lambda x,y,w,h,f,r=0:d.rounded_rectangle((x*k,y*k,(x+w)*k,(y+h)*k),r*k,fill=f); C=lambda x,y,r,f:d.ellipse(((x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k),fill=f)
    for j in range(3):
        x=20+j*268; R(x,46,252,92,c['teal'],8); R(x-5,34,262,18,c['pine'],8); R(x,104,252,10,pp); R(x,114,252,24,c['brick'],4)
        for q in range(6): R(x+14+q*39,60,29,34,pp,4); R(x+14+q*39,78,29,16,c['apricot'],3)
        for q in(44,208): C(x+q,146,17,c['pine']); C(x+q,146,8,pp)
        R(x+250,124,20,7,c['pine'])
    x=830; R(x,34,92,104,c['brick'],6); R(x-7,24,108,16,c['pine'],7); R(x+18,52,52,36,pp,5); R(x+90,64,206,58,c['brick'],10); R(x+90,64,206,14,c['apricot'],8); [R(x+q,62,7,62,c['pine']) for q in(118,176,236)]; R(x+252,26,28,42,c['pine'],3); R(x+244,18,44,14,c['pine'],5); C(x+160,60,17,c['apricot']); R(x+296,72,14,42,c['pine'],4); C(x+306,90,10,pp); R(x,120,316,16,c['pine'],4); d.polygon([((x+300)*k,136*k),((x+344)*k,160*k),((x+300)*k,160*k)],fill=c['pine'])
    for q,r in((38,24),(108,24),(170,24),(232,17),(280,17)): C(x+q,162-r,r,c['pine']); C(x+q,162-r,r*.62,c['brick']); C(x+q,162-r,r*.24,pp)
    a=np.asarray(i).astype(np.float32); rr=np.random.default_rng(1).random(a.shape[:2]); a[...,:3]*=(1-.16*(rr>.86)*(np.linspace(.2,1.5,H)[:,None]))[...,None]; return Image.fromarray(np.clip(a,0,255).astype('u1')).resize((1200,170),1)
if __name__=='__main__':
    what=sys.argv[1:] or ['p','w','b','t']
    def seps(z,w,h,x): [sv(z.sep(k).resize((w,h),1),'ink-'+k+x,34) for k in('apricot','brick','teal')]
    if 'p' in what: z=cover(780,1690,False); seps(z,440,953,''); i=z.out(); sv(i,'poster',52); i.save('/tmp/v/poster.png')
    if 'w' in what: z=cover(1800,1012,True); seps(z,960,540,'-w'); i=z.out(); sv(i.resize((1600,900),1),'poster-w',52); i.save('/tmp/v/poster-w.png')
    if 'b' in what:
        for n in range(5): i=band(n,900,560,False).out(); sv(i.resize((800,498),1),f'band{n}',50); i.save(f'/tmp/v/band{n}.png'); sv(band(n,1800,560,True).out().resize((1500,467),1),f'band{n}-w',46)
    if 't' in what: i=train(); sv(i,'train',86); i.save('/tmp/v/train.png')
