import numpy as np
from skimage.measure import marching_cubes
H=.0068
lo=np.array([-.75,-.55,-1.7]); hi=np.array([1.12,.42,2.12]); n=((hi-lo)/H).astype(int)
X=(lo[0]+H*np.arange(n[0]))[:,None,None].astype('f4'); Y=(lo[1]+H*np.arange(n[1]))[None,:,None].astype('f4'); Z=(lo[2]+H*np.arange(n[2]))[None,None,:].astype('f4')
def cone(a,b,ra,rb,sy=1.,X=X,Y=Y,Z=Z):
    "tapered capsule; sy squashes front to back"
    a=np.array(a,'f4');b=np.array(b,'f4'); S=np.array([1,1/sy,1],'f4'); A=a*S;B=b*S; d=B-A; L=(d*d).sum()
    px,py,pz=X-A[0],Y/sy-A[1],Z-A[2]; t=np.clip((px*d[0]+py*d[1]+pz*d[2])/L,0,1); r=ra+(rb-ra)*t
    return (np.sqrt((px-t*d[0])**2+(py-t*d[1])**2+(pz-t*d[2])**2)-r)*min(1,sy)
def ell(c,r): k=np.sqrt(((X-c[0])/r[0])**2+((Y-c[1])/r[1])**2+((Z-c[2])/r[2])**2); return (k-1)*min(r)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def bez(P,n=14):
    P=np.array(P,float); t=np.linspace(0,1,n)[:,None]; m=len(P)-1
    from math import comb
    return sum(comb(m,i)*t**i*(1-t)**(m-i)*P[i] for i in range(m+1))
# palm
f=None
def add(g,k):
    global f; f=g.astype('f4') if f is None else smin(f,g,k).astype('f4')
F={'i':((.315,.0,.97),[.36,.24,.19],(.10,.085),.06),'m':((.085,.0,1.03),[.41,.27,.20],(.104,.086),.012),'r':((-.145,.0,.985),[.385,.25,.195],(.099,.082),-.045),'p':((-.355,.0,.865),[.30,.18,.17],(.086,.068),-.135)}
W=[(0.0,.02,.05)]
for k,(m,L,r,sl) in F.items(): add(cone((m[0]*.62,.02,.10),(m[0],m[1],m[2]-.02),.155,.118 if k!='p' else .108,.80),.10)
add(cone((-.02,.03,-1.75),(-.01,.03,-.12),.250,.196,.76),.12); add(cone((-.01,.03,-.12),(0,.03,.15),.196,.26,.74),.14)
add(ell((.265,-.085,.36),(.20,.135,.33)),.12); add(ell((-.285,-.055,.36),(.155,.125,.36)),.12)
add(ell((.31,-.05,.90),(.12,.09,.11)),.10); add(ell((.09,-.05,.95),(.12,.09,.10)),.10); add(ell((-.14,-.05,.91),(.12,.09,.10)),.10); add(ell((-.33,-.04,.80),(.10,.085,.10)),.10)
# thumb
T=[(.20,-.02,.20),(.50,-.10,.50),(.70,-.135,.78),(.79,-.15,1.03)]
g=cone(T[0],T[1],.17,.125,.92); g=smin(g,cone(T[1],T[2],.118,.098,.92),.05); g=smin(g,cone(T[2],T[3],.105,.074,.86),.04); g=smin(g,ell((.752,-.185,.94),(.085,.06,.12)),.05); add(g,.13)
joints=[]
f=smax(f,-ell((-.01,-.62,.56),(.30,.50,.40)),.16)   # the hollow of the palm
for k,(m,L,r,sl) in F.items():
    bend={'i':(.05,.16,.12),'m':(.03,.14,.10),'r':(.05,.22,.16),'p':(.04,.24,.18)}[k]
    p=np.array(m,float); a=0; pts=[p]; ang=0
    for l,b in zip(L,bend): ang+=b; p=p+l*np.array([np.sin(sl*2),-np.sin(ang),np.cos(ang)]); pts.append(p)
    rr=np.linspace(r[0],r[1],4)*1.07; g=cone(pts[0]-np.array([0,0,.12]),pts[1],rr[0]*1.06,rr[1],.93); g=smin(g,cone(pts[1],pts[2],rr[1]*1.0,rr[2]*.985,.93),.03); g=smin(g,cone(pts[2],pts[3],rr[2],rr[3]*.80,.90),.03)
    for a,b,q in((0,1,.62),(1,2,.5),(2,3,.55)):   # soft pads on the front of each part
        c=pts[a]+(pts[b]-pts[a])*q; ln=np.linalg.norm(pts[b]-pts[a]); g=smin(g,ell(c+np.array([0,-.035,0]),(rr[a]*.86,rr[a]*.80,ln*.42)),.05)
    add(g,.052); joints.append((k,pts,rr))
np.save('/home/claude/r3d/hand/joints.npy',np.array([(k,[list(map(float,q)) for q in pts],list(map(float,rr))) for k,pts,rr in joints],dtype=object),allow_pickle=True)
# creases: find the front surface, cut a soft thread along it
def front(x,z):
    i=int((x-lo[0])/H); k=int((z-lo[2])/H); c=np.where(f[i,:,k]<0)[0]; return lo[1]+H*c[0] if len(c) else None
def crease(P,w,dp,n=26):
    q=[(x,front(x,z),z) for x,z in bez(P,n)]; q=[a for a in q if a[1] is not None]; Q=np.array(q); m=.05
    i0=np.maximum(((Q.min(0)-m-lo)/H).astype(int),0); i1=((Q.max(0)+m-lo)/H).astype(int)+1; sl=tuple(slice(a,b) for a,b in zip(i0,i1)); g=None
    kw=dict(X=X[sl[0]],Y=Y[:,sl[1]],Z=Z[:,:,sl[2]])
    for i,(a,b) in enumerate(zip(q,q[1:])):
        t=(i+.5)/len(q); s=max(.25,1-(t-.7)*2.3) if t>.7 else min(1,.35+t*5); r=w*s; o=w*(1-dp); c=cone((a[0],a[1]+o,a[2]),(b[0],b[1]+o,b[2]),r,r,**kw); g=c if g is None else np.minimum(g,c)
    f[sl]=smax(f[sl],-g,.022)
crease([(.415,.735),(.13,.76),(.03,.42),(.115,.03)],.016,.85)     # life
crease([(.41,.755),(.20,.70),(-.06,.60),(-.27,.38)],.013,.8)   # head
crease([(-.45,.68),(-.20,.63),(.10,.72),(.20,.905)],.015,.85)     # heart
crease([(-.05,.12),(-.06,.30),(-.03,.45),(.0,.60)],.008,.55)     # fate
for k,pts,rr in joints:
    for j,(q,dz) in enumerate(((0,.085),(1,0),(2,0))):
        p=pts[q].copy(); p[2]+=dz; w=rr[q]*.80; crease([(p[0]-w,p[2]+.012),(p[0],p[2]-.016),(p[0]+w,p[2]+.012)],.0125,.8,9)
        if q: crease([(p[0]-w*.8,p[2]+.036),(p[0],p[2]+.018),(p[0]+w*.8,p[2]+.036)],.009,.6,8)
crease([(.62,.83),(.70,.775),(.79,.775)],.012,.8,9); crease([(-.19,-.055),(0,-.075),(.19,-.05)],.010,.7,14); crease([(-.18,-.115),(0,-.13),(.18,-.11)],.008,.5,14)
v,t,_,_=marching_cubes(f,0); v=v*H+lo; np.savez('/home/claude/r3d/hand/mesh.npz',v=v.astype('f4'),t=t[:,::-1].astype('i4')); print(len(v),len(t))
