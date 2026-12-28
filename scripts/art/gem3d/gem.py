# the stone, worked out on paper first: the same sums as the shader in ring-ceremony-001/own.js. python gem.py out.png size tilt turn light
import numpy as np, sys
from PIL import Image
rad=np.radians
def planes():
    g=.02; P=[]; T=.56; zt=g+(1-T)*np.tan(rad(34.5)); add=lambda t,a,d,s=1:P.append((np.sin(rad(t))*np.cos(rad(a)),np.sin(rad(t))*np.sin(rad(a)),s*np.cos(rad(t)),d))
    P.append((0,0,1,zt))
    for k in range(8): a=k*45; add(34.5,a,np.sin(rad(34.5))+np.cos(rad(34.5))*g); add(22,a+22.5,np.sin(rad(22))*T*np.cos(rad(22.5))+np.cos(rad(22))*zt); add(40.8,a,np.sin(rad(40.8))+np.cos(rad(40.8))*g,-1)
    for k in range(16): a=11.25+k*22.5; add(41,a,np.sin(rad(41))+np.cos(rad(41))*g); add(42.3,a,np.sin(rad(42.3))+np.cos(rad(42.3))*g,-1); P.append((np.cos(rad(a)),np.sin(rad(a)),0,1.0))
    return np.array(P)
PL=planes()
def fract(x): return x-np.floor(x)
def hsh(x,y): x=fract(x*123.34); y=fract(y*456.21); q=x*(x+45.32)+y*(y+45.32); return fract((x+q)*(y+q))
def env(d,L):
    # a ring of bright windows round a dark room, in three groups; the one looking is the dark middle; a few small lamps give the flashes
    sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); x,y=d[...,0],d[...,1]; v=np.clip(d[...,2],-1,1); r=np.hypot(x,y); a=np.arctan2(y,x)
    e=.03+1.9*sm(.20,.36,r)*(1-sm(.74,.86,r))*sm(0,.2,v)*(.62+.38*sm(-.4,.4,np.cos(a*3+L)))+.35*sm(.88,.95,r)*sm(0,.1,v)
    c=5.; cx=np.floor(x*c+L*.7); cy=np.floor(y*c); fx=fract(x*c+L*.7)-.5; fy=fract(y*c)-.5; return e+sm(.24,.08,np.hypot(fx,fy))*(hsh(cx,cy)>.72)*sm(.05,.3,v)*5.
def render(S,tilt,turn,L,fov=1.12,bg=None):
    y,x=np.mgrid[0:S,0:S]; x=(x+.5)/S*2-1; y=1-(y+.5)/S*2; o=np.stack([x*fov,y*fov,np.full_like(x,4.)],-1); d=np.zeros_like(o); d[...,2]=-1
    ct,st=np.cos(tilt),np.sin(tilt); ca,sa=np.cos(turn),np.sin(turn); Rx=np.array([[1,0,0],[0,ct,-st],[0,st,ct]]); Rz=np.array([[ca,-sa,0],[sa,ca,0],[0,0,1]]); M=Rx@Rz   # stone → world
    o=o@M; d=d@M; N=PL[:,:3]; D=PL[:,3]
    dn=d@N.T; on=o@N.T; t=(D-on)/np.where(np.abs(dn)<1e-6,1e-6,dn); tn=np.where(dn<0,t,-1e9); i=tn.argmax(-1); near=tn.max(-1); near2=np.sort(tn,-1)[...,-2]; far=np.where(dn>0,t,1e9).min(-1); hit=(near<far)&(near>0)
    n=N[i]; p=o+d*near[...,None]; cosi=-(d*n).sum(-1); F0=.17; F=F0+(1-F0)*(1-np.clip(cosi,0,1))**5; r=d+2*cosi[...,None]*n; col=np.repeat((F*env(r@M.T,L))[...,None],3,-1)
    eta=1/2.42; k=1-eta*eta*(1-cosi**2); d=eta*d+(eta*cosi-np.sqrt(k))[...,None]*n; T=(1-F); 
    for b in range(6):
        dn=d@N.T; t=(D-p@N.T)/np.where(dn>1e-5,dn,1e-5); t=np.where(dn>1e-5,t,1e9); i=t.argmin(-1); q=np.take_along_axis(t,i[...,None],-1); n=N[i]; p=p+d*np.maximum(q,0); c=(d*n).sum(-1); any_=0
        for ch,ior in enumerate((2.395,2.42,2.452)):
            kk=1-ior*ior*(1-c*c); ok=kk>0; f=np.where(ok,F0+(1-F0)*(1-np.sqrt(np.clip(kk,0,1)))**5,1); out=ior*d+((np.sqrt(np.clip(kk,0,1))-ior*c)[...,None])*n; col[...,ch]+=np.where(ok,T*(1-f)*env(out@M.T,L),0); any_=any_+f/3
        T=T*any_; d=d-2*c[...,None]*n
    col=np.clip(col,0,None); col=1-np.exp(-col*1.75); w=col**1.25; col=np.array([.035,.13,.16])*(1-w)+w*np.array([1.,1.,1.]); ln=np.clip(1-(near-near2)/.012,0,1)[...,None]; col=col+(1-col)*ln*.55; col[~hit]=0; return col,hit
if __name__=='__main__':
    S=int(sys.argv[2]); W=[render(S,tl,tu,l)[0] for tl,tu,l in((-.02,.39,0),(-.06,.45,.4),(-.13,.2,.8),(-1.30,.2,.2))]; Image.fromarray((np.concatenate(W,1)**(1/1.9)*255).astype('uint8')).save(sys.argv[1])
