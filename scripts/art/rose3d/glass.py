# Stained glass: pieces of colour with lead between them, streaks, seeds and a darker edge to every piece, so that it reads as light through glass
import numpy as np, math, os, sys
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as G, distance_transform_edt as edt, label
T='/home/claude/nyotly/public/engine/templates/church-wedding-001/assets/'; PI=math.pi; rnd=np.random.default_rng(11)
RUBY=(176,18,44); COB=(28,70,186); AMB=(246,170,40); GRN=(34,128,84); VIO=(108,48,150); ICE=(196,226,244); ROSE=(244,150,170); CREAM=(255,238,196); SKY=(92,158,222); NIGHT=(20,34,104); ORG=(236,104,34)
class Pane:
    def __init__(z,w,h,ss=2,lead=5): z.w,z.h,z.s=w,h,ss; z.im=Image.new('RGB',(w*ss,h*ss),(0,0,0)); z.d=ImageDraw.Draw(z.im); z.l=Image.new('L',z.im.size,0); z.ld=ImageDraw.Draw(z.l); z.lw=lead
    def p(z,P,c,lead=None):
        q=[(x*z.s,y*z.s) for x,y in P]; c=tuple(int(max(0,min(255,v*(1+rnd.uniform(-.13,.13))))) for v in c); z.d.polygon(q,fill=c); z.ld.polygon(q,fill=0) if lead!=0 else None
        if lead!=0: z.line(P+[P[0]],lead)
    def line(z,P,w=None): q=[(x*z.s,y*z.s) for x,y in P]; W=int((w or z.lw)*z.s); z.ld.line(q,fill=255,width=W,joint='curve'); [z.ld.ellipse([x-W/2,y-W/2,x+W/2,y+W/2],fill=255) for x,y in q[::max(1,len(q)//40)]]
    def c(z,x,y,r,c,lead=None): z.p([(x+r*math.cos(t*PI/24),y+r*math.sin(t*PI/24)) for t in range(48)],c,lead)
    def out(z,mask=None,glow=1.,seed=3):
        a=np.asarray(z.im).astype(np.float32)/255; L=G(np.asarray(z.l).astype(np.float32)/255,.7); H,W=L.shape; r=np.random.default_rng(seed)
        def nz(sg): q=G(r.normal(size=(H//2+1,W//2+1)).astype(np.float32),sg); q=np.asarray(Image.fromarray(q/q.std()).resize((W,H),1)); return q
        wx,wy=nz((30,30))*26,nz((34,34))*26; Y,X=np.mgrid[:H,:W]; b0=nz((5,34)); st=b0[np.clip(Y+wy,0,H-1).astype(int),np.clip(X+wx,0,W-1).astype(int)]; s2=nz((44,44)); fine=nz((1.1,1.1))
        d=edt(L<.5); e=1-np.exp(-d/(9*z.s)); k=(.52+.62*e)*(1+.085*st+.12*s2+.022*fine)*glow
        sd=np.zeros((H,W),np.float32); ys=r.integers(0,H,H*W//5200); xs=r.integers(0,W,H*W//5200); sd[ys,xs]=1; sd=G(sd,1.5)*14; k=k+np.clip(sd,0,.45)
        o=a*k[...,None]; hot=np.clip(k-1.02,0,1)[...,None]; o=o+(1-o)*hot*.75; o=np.clip(o,0,1)**.92
        hi=G(L,(0,0)); gx=np.gradient(G(L,1.2*z.s),axis=0); ld=np.array([.07,.065,.075])+np.clip(-gx*2.2*z.s,0,.22)[...,None]*np.array([.9,.85,.8]); o=o*(1-L[...,None])+ld*L[...,None]
        im=Image.fromarray((o*255).clip(0,255).astype('u1')).resize((z.w,z.h),1)
        if mask is not None: im=im.convert('RGBA'); im.putalpha(mask.resize((z.w,z.h),1))
        return im
def save(i,n,q=84): i.save(T+n+'.webp',quality=q,method=6); return os.path.getsize(T+n+'.webp')//1024
def rot(P,a,cx,cy): c,s=math.cos(a),math.sin(a); return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in P]
def leafp(L,W,n=12): return [(L*t/n,-W*math.sin(PI*(t/n)**.8)) for t in range(n+1)]+[(L*t/n,W*math.sin(PI*(t/n)**.8)) for t in range(n,-1,-1)]
def flowerp(z,x,y,r,c,eye=AMB,n=5,a0=-PI/2,lead=3.2):
    for i in range(n): z.p(rot([(r*q*1.0,r*w) for q,w in((.12,-.10),(.45,-.34),(.80,-.36),(1.,-.14),(.93,0),(1.,.14),(.80,.36),(.45,.34),(.12,.10))],a0+i*2*PI/n,x,y),c,lead)
    z.c(x,y,r*.27,eye,lead)
def disc(w,r0,r1,k=2):
    m=Image.new('L',(w*k,w*k),0); d=ImageDraw.Draw(m); c=w*k/2; d.ellipse([c-r1*k,c-r1*k,c+r1*k,c+r1*k],fill=255)
    if r0: d.ellipse([c-r0*k,c-r0*k,c+r0*k,c+r0*k],fill=0)
    return m
if __name__=='__main__':
    # the rose window, in three sheets that turn behind the stone (stone radius 2.35 = 480 px)
    U=480/2.35; S=980; C=S/2; z=Pane(S,S,2,4.5); 
    for i in range(12):   # rounds
        a=2*PI*i/12-PI/2; x,y=C+1.88*U*math.cos(a),C+1.88*U*math.sin(a); c=(VIO,GRN)[i%2]; w=[(C+q*U*math.cos(a+t),C+q*U*math.sin(a+t)) for q,t in((1.45,-PI/12),(2.45,-PI/12),(2.5,0),(2.45,PI/12),(1.45,PI/12))]; z.p(w,(NIGHT,COB)[i%2]); z.c(x,y,.335*U,c); flowerp(z,x,y,.26*U,(CREAM,AMB)[i%2],(RUBY,CREAM)[i%2],6,a,2.8)
    A=z.out(disc(S,1.54*U,2.40*U)); print(save(A,'ring0'))
    z=Pane(S,S,2,4.5)
    for i in range(12):   # petals
        a=2*PI*i/12-PI/2; F=(RUBY,COB)[i%2]; w=[(C+q*U*math.cos(a+t),C+q*U*math.sin(a+t)) for q,t in((.40,-PI/12),(1.8,-PI/12),(1.86,0),(1.8,PI/12),(.40,PI/12))]; z.p(w,F); L=lambda P:rot([(p*U,q*U) for p,q in P],a,C,C)
        for g in(-1,1): z.p(L([(.44,g*.02),(.44,g*.115),(1.0,g*.265),(1.20,g*.325),(1.20,g*.235),(.98,g*.19),(.56,g*.075)]),(AMB,ICE)[i%2],3)
        z.p(L([(.50,-.018),(1.08,-.018),(1.08,.018),(.50,.018)]),GRN,2.4)
        for q,g in((.66,1),(.80,-1),(.92,1)): z.p(rot([(p*U*.23,v*U*.23) for p,v in leafp(1,.28)],a+g*.62,C+q*U*math.cos(a),C+q*U*math.sin(a)),GRN,2.6)
        x,y=C+1.30*U*math.cos(a),C+1.30*U*math.sin(a); flowerp(z,x,y,.25*U,(ROSE,CREAM)[i%2],AMB,5,a,3)
        for t in(-.55,0,.55): z.c(C+U*(1.33*math.cos(a)+.30*math.cos(a+t)),C+U*(1.33*math.sin(a)+.30*math.sin(a+t)),.036*U,(AMB,SKY)[i%2],2.4)
    B=z.out(disc(S,.38*U,1.60*U),seed=5); print(save(B,'ring1'))
    z=Pane(S,S,2,4.5); z.c(C,C,.60*U,NIGHT)
    for i in range(12): z.p(rot([(p*U,q*U) for p,q in((.27,-.07),(.50,-.13),(.50,.13),(.27,.07))],2*PI*i/12,C,C),(AMB,RUBY)[i%2],3)
    flowerp(z,C,C,.27*U,CREAM,AMB,6,-PI/2,3); D=z.out(disc(S,0,.52*U),seed=7); print(save(D,'ring2'))
    W=Image.new('RGBA',(S,S),(0,0,0,0)); [W.alpha_composite(q) for q in(A,B,D)]; W.save('/home/claude/r3d/rose/window.png')
    # its light on the floor: the same colours, soft
    f=np.asarray(W).astype(np.float32); al=f[...,3:]/255; f=f[...,:3]*al; f=np.stack([G(f[...,i],7) for i in range(3)],2); m=np.clip(G(al[...,0],10),0,1); f=np.clip(f*1.25,0,255); o=Image.fromarray(np.dstack([f,m*255]).astype('u1')).resize((520,520),1); print(save(o,'cast',80))
    W.convert('RGB').save('/tmp/v/w.png')
