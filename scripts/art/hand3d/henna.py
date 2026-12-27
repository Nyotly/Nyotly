# the henna: lines in the picture's own pixels (1000 x 1700), in the order a cone would lay them
import numpy as np, json, math
from PIL import Image, ImageDraw
P=lambda x,z:np.array([(x+.86)*500,850-(z-.46)*500]); S=[]   # stroke: (width, points, filled, region)
J=np.load('/home/claude/r3d/hand/joints.npy',allow_pickle=True)
def st(pts,w=4,fill=0,reg='palm'): S.append((w*1.12,[tuple(p) for p in pts],fill,reg))
def dot(c,r,reg): st([c],r*2,0,reg)
def bez(*Q,n=12):
    Q=np.array(Q,float); m=len(Q)-1; t=np.linspace(0,1,n)[:,None]; return sum(math.comb(m,i)*t**i*(1-t)**(m-i)*Q[i] for i in range(m+1))
def leaf(a,b,wd,reg,w=3.4,vein=True,fill=0):
    a,b=np.array(a,float),np.array(b,float); d=b-a; n=np.array([-d[1],d[0]])*wd; m=a+d*.42; st(np.vstack([bez(a,m+n,b),bez(b,m-n,a)]),w,fill,reg)
    if vein and not fill: st([a,a+d*.72],w*.6,0,reg)
# fingers
for k,pts,rr in J:
    c=[P(p[0],p[2]) for p in pts]; reg='f'+k
    for s in(2,1,0):
        a,b=c[s],c[s+1]; d=b-a; L=np.linalg.norm(d); u=d/L; v=np.array([-u[1],u[0]]); R0,R1=rr[s]*500*.93,rr[s+1]*500*(.93 if s<2 else .80)
        q=lambda t,o,bow=.16: a+u*(t*L)+v*(o*(R0+(R1-R0)*t))+u*((o*o)*-bow*R0)   # t along, o across -1..1
        line=lambda t,w=4,o=.97: st([q(t,x) for x in np.linspace(-o,o,11)],w,0,reg)
        if s==2:   # dipped tip
            edge=[q(.16,x) for x in np.linspace(-1.05,1.05,13)]; tip=[b+u*R1*1.25*math.cos(x)*1.0+v*R1*1.22*math.sin(x) for x in np.linspace(1.5,-1.5,17)]
            st(np.vstack([edge,tip]),5,1,reg); line(.075,4)
            for x in(-.72,-.36,0,.36,.72): dot(q(-.01,x),3.4,reg)
        if s==1:
            line(.90,5); line(.80,3); line(.12,3); line(.03,5)
            for i in range(-3,4):   # net
                for sg in(1,-1):
                    T=np.linspace(.12,.80,9); O=[i*.55+sg*(t-.46)*2.3 for t in T]; pp=[q(t,o) for t,o in zip(T,O) if abs(o)<=.99]
                    if len(pp)>1: st(pp,2.6,0,reg)
            for t in(.29,.46,.63):
                for x in(-.55,0,.55): dot(q(t,x+(0 if t==.46 else .27)),3,reg) if abs(x+(0 if t==.46 else .27))<.9 else None
        if s==0:
            base=.52 if k!='p' else .50; line(.93,5); line(.86,3)
            m=q(base,0); 
            for sg in(-1,1): leaf(m,q(.80,sg*.72),.34*sg,reg)
            leaf(m,q(.82,0),.30,reg,3.4)
            for sg in(-1,1): st(bez(m,q(base-.10,sg*.55),q(base+.08,sg*.95),q(base+.17,sg*.62)),3,0,reg)
            for j in range(4): dot(q(base-.10-.07*j,0),4.6-j*.8,reg)
# thumb
T=[P(.50,.50),P(.70,.78),P(.79,1.03)]; reg='ft'
a,b=T[1],T[2]; d=b-a; L=np.linalg.norm(d); u=d/L; v=np.array([-u[1],u[0]]); q=lambda t,o: a+u*t*L+v*o*50-u*(o*o)*8
st([q(.30,x) for x in np.linspace(-1.08,1.0,11)]+[b+u*42*math.cos(x)+v*47*math.sin(x) for x in np.linspace(1.5,-1.5,15)],5,1,reg); st([q(.19,x) for x in np.linspace(-1.06,1.0,11)],4,0,reg); [dot(q(.09,x),3.4,reg) for x in(-.75,-.37,0,.37,.75)]
a,b=T[0],T[1]; d=b-a; L=np.linalg.norm(d); u=d/L; v=np.array([-u[1],u[0]]); q=lambda t,o: a+u*t*L+v*o*54-u*(o*o)*10
for t,w in((.86,3),(.79,5)): st([q(t,x) for x in np.linspace(-1,.97,11)],w,0,reg)
for sg in(-1,1): leaf(q(.36,0),q(.70,sg*.72),.32*sg,reg)
leaf(q(.34,0),q(.74,0),.30,reg); [dot(q(.26-.10*j,0),4.6-j*.8,reg) for j in range(3)]
# the flower of the palm
C=P(-.015,.52); G=1.2; ci=lambda r,n=49,a0=0,a1=2*math.pi: [C+G*r*np.array([math.cos(x),math.sin(x)]) for x in np.linspace(a0,a1,n)]
at=lambda r,x: C+G*r*np.array([math.cos(x),math.sin(x)])
st(ci(56),5); st(ci(64),2.6)
for i in range(16):
    x=2*math.pi*i/16; h=math.pi/16; st(bez(at(64,x-h),at(92,x-h*.9),at(94,x+h*.9),at(64,x+h)),3.2); dot(at(75,x),2.8,'palm')
st(ci(91),2.4)
for i in range(12):
    x=2*math.pi*i/12+.13; h=math.pi/12; st(np.vstack([bez(at(91,x-h),at(122,x-h*1.05),at(128,x-h*.2),at(143,x)),bez(at(143,x),at(128,x+h*.2),at(122,x+h*1.05),at(91,x+h))]),4)
    st(np.vstack([bez(at(95,x-h*.5),at(114,x-h*.6),at(129,x)),bez(at(129,x),at(114,x+h*.6),at(95,x+h*.5))]),2.2); st([at(97,x),at(118,x)],2.2); dot(at(136,x+h),4,'palm'); dot(at(147,x+h),2.6,'palm')
# leaves in an arc under the fingers
A=bez(P(-.45,.66),P(-.35,.84),P(-.05,.97),P(.24,.95),P(.41,.82),n=40); st(A[1:-1],3.4)
for i in range(3,38,4):
    t=A[i+1]-A[i-1]; t=t/np.linalg.norm(t); n=np.array([t[1],-t[0]]); leaf(A[i],A[i]+n*30+t*13,.34,'palm',3); (leaf(A[i],A[i]-n*20+t*13,.34,'palm',2.6,False) if 7<i<33 else None); dot(A[i]+n*39+t*4,2.8,'palm')
# vine up the thumb's mound
B=bez(P(.10,.05),P(.34,.12),P(.44,.34),P(.40,.52),P(.50,.52),n=34); st(B,3.6)
for i in range(3,32,4):
    t=B[i+1]-B[i-1]; t=t/np.linalg.norm(t); n=np.array([t[1],-t[0]]); leaf(B[i],B[i]+n*31+t*17,.34,'palm',3); (leaf(B[i],B[i]-n*27+t*17,.34,'palm',3) if i<30 else None)
# two mangoes on the other side
def mango(o,sc,fl,rot):
    c,s=math.cos(rot),math.sin(rot); f=lambda x,y: np.array(o)+sc*np.array([(x*fl)*c-y*s,(x*fl)*s+y*c])
    def sh(k,w):
        p=np.vstack([bez((0,40*k),(-44*k,36*k),(-40*k,-22*k),(-4*k,-46*k),n=14),bez((-4*k,-46*k),(12*k,-62*k),(34*k,-52*k),(28*k,-34*k),n=9),bez((28*k,-34*k),(18*k,-40*k),(14*k,-22*k),(26*k,2*k),(24*k,36*k),(0,40*k),n=14)]); st([f(*x) for x in p],w)
    sh(1,4.2); sh(.72,2.4)
    for i in range(3): leaf(f(-4,24),f((-16,-3,10)[i],-4),.3,'palm',2.4,False)
    for i in range(7): x=2.2+i*.52; dot(f(52*math.cos(x),5+50*math.sin(x)),2.8,'palm')
mango(P(-.345,.20),1.05,1,-.35); mango(P(-.15,.03),.78,1,1.2)
# the cuff
reg='cuff'; hw=lambda z: 98+max(0,(-z-.25))*24 if z<-.2 else 110
q=lambda z,o: P(-.005,z)+np.array([o*hw(z),(1-o*o)*13]); ln=lambda z,w,o=1.0: st([q(z,x) for x in np.linspace(-o,o,15)],w,0,reg)
ln(-.17,5); ln(-.195,2.6)
for i in range(9): x=-.89+i*.2225; st(bez(q(-.195,x-.11),q(-.275,x-.10),q(-.275,x+.10),q(-.195,x+.11)),3.2,0,reg); dot(q(-.225,x),3,reg)
ln(-.285,3); ln(-.31,5)
for i in range(-6,7):
    for sg in(1,-1):
        pp=[q(z,o) for z,o in((z,i*.33+sg*(z+.415)*3.1) for z in np.linspace(-.52,-.31,9)) if abs(o)<=1]; (st(pp,2.8,0,reg) if len(pp)>1 else None)
for i in range(-3,4): dot(q(-.415,i*.33*.93),4.4,reg)
ln(-.52,5); ln(-.545,2.6)
for i in range(5):   # a row of lotuses
    x=-.8+i*.4; b=q(-.73,x)
    for a,l,w in((0,62,.26),(-.62,52,.26),(.62,52,.26),(-1.15,38,.3),(1.15,38,.3)): leaf(b,b+l*np.array([math.sin(a)*.72,-math.cos(a)]),w,reg,3.2,abs(a)<1)
    dot(q(-.59,x+.2),3.4,reg) if i<4 else None
ln(-.745,2.6); ln(-.77,5)
for i in range(7):
    x=-.86+i*.2867; l=[.20,.13][i%2]; st(bez(q(-.77,x-.14),q(-.86,x-.13),q(-.86,x+.13),q(-.77,x+.14)),3.4,0,reg); dot(q(-.80,x),3.4,reg); [dot(q(-.875-.035*j,x),4-j*.7,reg) for j in range(3 if i%2 else 5)]
print(len(S),sum(len(s[1]) for s in S)); json.dump([[round(w,1),fl,reg,[int(round(c)) for p in pts for c in p]] for w,pts,fl,reg in S],open('/home/claude/r3d/hand/henna.json','w'),separators=(',',':'))
import os,sys
im=Image.open('/home/claude/r3d/hand/'+('hand.png' if os.path.exists('/home/claude/r3d/hand/hand.png') else 't.png')).convert('RGBA').resize((1000,1700)); k=2; ink=Image.new('L',(1000*k,1700*k),0); D=ImageDraw.Draw(ink)
for w,pts,fl,_ in S:
    p=[(x*k,y*k) for x,y in pts]
    if fl: D.polygon(p,255)
    if len(p)>1: D.line(p,255,int(round(w*k)),joint='curve')
    r=w*k/2; [D.ellipse((x-r,y-r,x+r,y+r),255) for x,y in p]
ink=ink.resize((1000,1700),1); A=np.asarray(im).astype(float)/255; m=np.minimum(np.asarray(ink)/255.,A[...,3])[...,None]; col=np.array([.42,.10,.04]); rgb=A[...,:3]*(1-m*.88)+m*.88*A[...,:3]*col*1.0
bg=np.array([.16,.26,.13]); a=A[...,3:]; Image.fromarray(((rgb*a+bg*(1-a))*255).clip(0,255).astype('u1')).resize((700,1190),1).save('/home/claude/r3d/hand/prev.png')
