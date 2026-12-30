# Paper-cut light boxes for the Christian wedding: every layer is a cut sheet with grain, a bright cut edge and its own soft shadow. A church by a Kerala backwater.
import numpy as np, math, sys; from PIL import Image, ImageDraw, ImageFilter; from scipy import ndimage as N
O='/home/claude/r3d/paper/'; S=2; R=np.random.default_rng(12)
class Sheet:
    def __init__(z,w,h): z.w,z.h=w,h; z.im=Image.new('L',(w*S,h*S),0); z.d=ImageDraw.Draw(z.im)
    def p(z,pts,f=255): z.d.polygon([(x*S,y*S) for x,y in pts],fill=f); return z
    def r(z,x0,y0,x1,y1,f=255): z.d.rectangle([x0*S,y0*S,x1*S,y1*S],fill=f); return z
    def e(z,x,y,a,b=None,f=255): b=b or a; z.d.ellipse([(x-a)*S,(y-b)*S,(x+a)*S,(y+b)*S],fill=f); return z
    def l(z,pts,w,f=255): z.d.line([(x*S,y*S) for x,y in pts],fill=f,width=int(w*S),joint='curve'); [z.e(x,y,w/2,f=f) for x,y in (pts[0],pts[-1])]; return z
    def arch(z,x,y,w,h,f=0,pointed=True):   # x centre, y sill; pointed gothic window
        if pointed: r=w*1.05; P=[(x-w/2,y),(x-w/2,y-h*.55)]; top=y-h; P+=[(x-w/2+w/2*(1-math.cos(t))*1.0,y-h*.55-h*.45*math.sin(t)) for t in np.linspace(0,math.pi/2,14)]; P+=[(2*x-a,b) for a,b in P[::-1]]
        else: P=[(x-w/2,y),(x-w/2,y-h+w/2)]+[(x-w/2*math.cos(t),y-h+w/2-w/2*math.sin(t)) for t in np.linspace(0,math.pi,22)]+[(x+w/2,y)]
        return z.p(P,f)
    def cut(z,name,col,sh=(0,14,12,.42),grain=1.,thick=3,tone=None,q=82):
        m=np.asarray(z.im.resize((z.w,z.h),1)).astype(float)/255; H,W=m.shape; g=N.gaussian_filter(R.normal(size=(H,W)),.7); g/=g.std(); g2=N.gaussian_filter(R.normal(size=(H,W)),(3,5)); g2/=g2.std(); c=np.zeros((H,W,3))+np.array(col); 
        if tone is not None: t=np.linspace(0,1,H)[:,None,None]; c=c*(1-t)+np.array(tone)*t
        c=c*(1+.022*grain*g[...,None]+.012*grain*g2[...,None]); e=m-np.roll(np.roll(m,thick,0),thick//2,1); c=c+np.clip(e,0,1)[...,None]*46; e2=m-np.roll(np.roll(m,-thick,0),-thick//2,1); c=c*(1-.20*np.clip(e2,0,1)[...,None]); dx,dy,bl,al=sh; s=N.gaussian_filter(np.roll(np.roll(m,dy,0),dx,1),bl)*al; a=m+(1-m)*s; rgb=np.where((a>0)[...,None],(c*m[...,None]+np.array([16,40,48])*((1-m)*s)[...,None])/np.maximum(a,1e-4)[...,None],0); im=Image.fromarray(np.dstack([rgb.clip(0,255),a*255]).astype('u1'),'RGBA'); im.save(O+name+'.png'); return im
def rose(z,x,y,r,f=255,cutf=0):   # a paper rose: a scalloped disc with spiral cuts
    z.p([(x+r*(1+.10*math.cos(t*7))*math.cos(t),y+r*(1+.10*math.cos(t*7))*math.sin(t)) for t in np.linspace(0,2*math.pi,90)],f)
    for k in range(3):
        for j in range(5): a=j*2*math.pi/5+k*.6; q=r*(.80-.24*k); z.l([(x+q*(1-.10*u)*math.cos(a+u),y+q*(1-.10*u)*math.sin(a+u)) for u in np.linspace(0,.95,9)],max(1.2,r*.045),cutf)
    z.e(x,y,r*.10,f=cutf)
def leaf(z,x,y,l,a,w=.34,f=255):
    P=[]; 
    for s in(1,-1): P+=[(l*t,s*l*w*math.sin(math.pi*t)**.9*(1-.25*t)) for t in (np.linspace(0,1,14) if s>0 else np.linspace(1,0,14))]
    c,q=math.cos(a),math.sin(a); z.p([(x+u*c-v*q,y+u*q+v*c) for u,v in P],f); z.l([(x+l*.12*c,y+l*.12*q),(x+l*.86*c,y+l*.86*q)],1.4,0)
def palm(z,x,y,h,lean,s=1,f=255):
    T=[(x+lean*(t**1.6),y-h*t) for t in np.linspace(0,1,20)]; W=np.linspace(17,9,20)*s; z.p([(a-w/2,b) for (a,b),w in zip(T,W)]+[(a+w/2,b) for (a,b),w in list(zip(T,W))[::-1]],f); X,Y=T[-1]
    for k,a in enumerate((-2.95,-2.5,-2.0,-1.45,-.95,-.5,-.1,.35,2.8)):
        L=s*(215+20*(k%3)); mid=[(X+L*t*math.cos(a)+0,Y+L*t*math.sin(a)+L*.62*t*t) for t in np.linspace(0,1,26)]; z.l(mid,4*s,f)
        for i in range(2,26):
            px,py=mid[i]; dx,dy=mid[i][0]-mid[i-1][0],mid[i][1]-mid[i-1][1]; d=math.atan2(dy,dx); l=s*64*math.sin(math.pi*(i/27))**.6
            for sg in(1,-1): b=d+sg*(1.15-.5*i/26); ex,ey=px+l*math.cos(b),py+l*math.sin(b)+l*.22; n=b+math.pi/2; w=4.6*s; z.p([(px-w*math.cos(n),py-w*math.sin(n)),(ex,ey),(px+w*math.cos(n),py+w*math.sin(n))],f)
    for k in range(4): z.e(X-14*s+k*10*s,Y+12*s+(k%2)*9*s,9*s,11*s,f)
def church(z,cx,base,k=1.):   # white church front of the backwaters: gable, two belfries, three doors
    X=lambda v:cx+v*k; Y=lambda v:base-v*k; P=lambda q,f=255:z.p([(X(a),Y(b)) for a,b in q],f)
    P([(-150,0),(-150,330),(-128,346),(-128,372),(-96,372),(-84,410),(-52,424),(-40,470),(-20,492),(0,540),(20,492),(40,470),(52,424),(84,410),(96,372),(128,372),(128,346),(150,330),(150,0)])
    for s in(-1,1): P([(s*150,0),(s*150,420),(s*158,430),(s*158,446),(s*150,452),(s*150,560),(s*160,570),(s*160,584),(s*188,650),(s*197,694),(s*206,650),(s*234,584),(s*234,570),(s*244,560),(s*244,452),(s*236,446),(s*236,430),(s*244,420),(s*244,0)])
    for s in(-1,0,1): z.arch(X(s*197),Y(690),2,2) if 0 else None
    for s in(-1,1): P([(s*197-3,690),(s*197-3,742),(s*197+3,742),(s*197+3,690)]); P([(s*197-14,722),(s*197-14,728),(s*197+14,728),(s*197+14,722)])
    P([(-3.5,536),(-3.5,606),(3.5,606),(3.5,536)]); P([(-20,578),(-20,585),(20,585),(20,578)])
    c=lambda x,y,w,h,g=True: z.arch(X(x),Y(y),w*k,h*k,0,g)
    c(0,0,74,150); c(-94,0,52,112); c(94,0,52,112); [c(s*197,0+30,44,104) for s in(-1,1)]; [c(s*197,466,50,82,False) for s in(-1,1)]; [c(s*197,300,34,84) for s in(-1,1)]; [c(x,196,30,84) for x in(-94,94)]; [c(s*197,188,34,78) for s in(-1,1)]
    z.e(X(0),Y(286),56*k,f=0)
    for i in range(12): a=i*math.pi/6; z.l([(X(0)+12*k*math.cos(a),Y(286)+12*k*math.sin(a)),(X(0)+56*k*math.cos(a),Y(286)+56*k*math.sin(a))],4.4*k)
    z.e(X(0),Y(286),16*k); z.e(X(0),Y(286),9*k,f=0); z.l([(X(0)+36*k*math.cos(t),Y(286)+36*k*math.sin(t)) for t in np.linspace(0,6.3,50)],4*k)
    for x in range(-140,150,20): z.r(X(x-6),Y(176),X(x+6),Y(170),0) if abs(x)>46 else None
def lace(z,W,H,b,inner):   # a frame of paper lace round the picture
    z.r(0,0,W,H); z.p(inner,0)
def scene(w,h,wide):
    hz=int(h*(.665 if not wide else .70)); cx=w/2; k=(1.12 if not wide else .80)
    # 1 light and far hills are css; 2 far shore of palms
    z=Sheet(w,h); z.p([(0,hz+6)]+[(x,hz-46-26*math.sin(x*.011)-16*math.sin(x*.027+1)) for x in range(0,w+1,10)]+[(w,hz+6)]); [palm(z,x,hz-20,h*.10+R.uniform(0,50),R.uniform(-40,40),.42) for x in np.linspace(30,w-30,9 if not wide else 15)]; z.cut('far'+wide*'-w',(150,205,196),(0,8,10,.30),tone=(120,186,180))
    z=Sheet(w,h); church(z,cx,hz+8,k); z.p([(cx-330*k,hz+30),(cx-300*k,hz-2),(cx+300*k,hz-2),(cx+330*k,hz+30)]); z.cut('church'+wide*'-w',(253,252,247),(0,12,14,.46),tone=(236,244,240))
    for j,(dy,c) in enumerate((( 0,(94,176,176)),(h*.055,(54,142,148)),(h*.125,(28,104,114)))):   # water, three sheets of waves
        z=Sheet(w,h); y0=hz+22+dy; z.p([(0,h)]+[(x,y0+7*math.sin(x*.045+j*2)+4*math.sin(x*.11+j)) for x in range(0,w+1,6)]+[(w,h)])
        for q in range(26 if not wide else 40): x=R.uniform(0,w); y=y0+R.uniform(26,h*.12); l=R.uniform(26,90); z.l([(x+t,y+2.4*math.sin(t*.16)) for t in np.linspace(0,l,9)],3.2,0)
        z.cut(f'water{j}'+wide*'-w',c,(0,-7,9,.34),tone=tuple(v*.82 for v in c))
    # a houseboat, in coral paper
    y0=hz+22+h*.055; z=Sheet(w,h); bx=w*(.30 if not wide else .24); by=y0+10; s=1.25 if not wide else 1.1; f=lambda q:[(bx+a*s,by-b*s) for a,b in q]; z.p(f([(-150,34),(-120,8),(-70,-6),(70,-6),(118,8),(152,38),(120,26),(-116,26)])); z.p(f([(-88,24),(-92,60),(-70,86),(-30,98),(30,98),(66,86),(86,60),(82,24)])); [z.arch(bx+x*s,by-30*s,20*s,38*s,0,False) for x in(-60,-30,0,30,58)]; [z.l(f([(-86+3*i,62+6*i),(80-3*i,62+6*i)]),1.6,0) for i in range(5)]
    z.cut('boat'+wide*'-w',(238,132,96),(0,10,10,.42),tone=(206,92,66))
    z=Sheet(w,h); 
    if not wide: palm(z,70,h*.86,h*.36,-26,1.0); palm(z,w-66,h*.88,h*.43,30,1.05); 
    else: palm(z,150,h*1.0,h*.74,-30,1.05); palm(z,330,h*1.02,h*.50,30,.85); palm(z,w-190,h*1.0,h*.70,40,1.1)
    for sx in(0,1):
        for i in range(12): a=(-.2-.22*i) if sx==0 else (math.pi+.2+.22*i); leaf(z,(-10 if sx==0 else w+10)+0,h+6-i*9,R.uniform(130,210)*1.0,a,.26)
    z.cut('palms'+wide*'-w',(16,78,80),(0,16,16,.5),tone=(10,58,64))
    # the front sheet: an oval window edged with lace and roses
    z=Sheet(w,h); z.r(0,0,w,h); ax,ay=(w*.462,h*.455) if not wide else (w*.468,h*.455); P=lambda q,amp=0,n=0:[(cx+ax*q*np.sign(math.cos(t))*abs(math.cos(t))**.74*(1+amp*abs(math.sin(t*n))),h/2+ay*q*np.sign(math.sin(t))*abs(math.sin(t))**.74*(1+amp*abs(math.sin(t*n)))) for t in np.linspace(0,2*math.pi,900)]; z.p(P(.955,.014,30),0); n=74
    for i in range(n):   # eyelets that follow the edge
        a,b=P(1.012)[int(i/n*899)]; z.e(a,b,6.6,f=0); a,b=P(1.048)[int((i+.5)/n*899)]; z.e(a,b,3.4,f=0)
    for sx in(0,1):
        for sy in(0,1):
            X=(lambda v:v if sx==0 else w-v); Y=(lambda v:v if sy==0 else h-v)
            for (u,v,r) in((62,66,40),(136,50,25),(52,146,27)): rose(z,X(u),Y(v),r,255,0)
            for (u,v,l,a) in((104,100,64,.78),(176,58,50,.1),(60,196,50,1.5)): leaf(z,X(u),Y(v),l,math.atan2((1 if sy==0 else -1)*math.sin(a),(1 if sx==0 else -1)*math.cos(a)),.30,0)
    z.cut('lace'+wide*'-w',(255,253,248),(0,14,20,.55))
if len(sys.argv)<2 or sys.argv[1]=='scene':
    scene(900,1700,False); scene(1600,900,True)
    for q,(w,h) in(('',(900,1700)),('-w',(1600,900))):
        t=np.linspace(0,1,h)[:,None,None]; y,x=np.mgrid[:h,:w]; g=np.exp(-(((x-w/2)/(w*.42))**2+((y-h*.50)/(h*.26))**2))[...,None]; im=(np.array([126,196,204.])*(1-t)+np.array([255,226,186.])*t)*(1-g)+np.array([255,243,206.])*g; B=Image.fromarray(im.clip(0,255).astype('u1')).convert('RGBA')
        for n in('far','church','water0','boat','water1','water2','palms','lace'): B.alpha_composite(Image.open(O+n+q+'.png'))
        B.convert('RGB').save('/tmp/v/paper'+q+'.png')
