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
    # d: world direction, camera looks along -z. dark room, two soft boxes, many small lamps
    v=np.clip(d[...,2],-1,1); e=np.zeros(d.shape[:-1]); up=d[...,1]
    sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
    e+=1.5*sm(.55,.72,d[...,1])*sm(.0,.25,v)+.9*sm(.72,.86,-d[...,0])*sm(-.2,.2,v)
    c=6.; cx=np.floor(d[...,0]*c+L*.7); cy=np.floor(d[...,1]*c); fx=fract(d[...,0]*c+L*.7)-.5; fy=fract(d[...,1]*c)-.5; e+=sm(.30,.12,np.hypot(fx,fy))*(hsh(cx,cy)>.62)*sm(.05,.3,v)*4.2
    return e+.05+.13*sm(-.2,.9,v)*(1-sm(.93,.98,v)*.9)
def render(S,tilt,turn,L,fov=1.12,bg=None):
    y,x=np.mgrid[0:S,0:S]; x=(x+.5)/S*2-1; y=1-(y+.5)/S*2; o=np.stack([x*fov,y*fov,np.full_like(x,4.)],-1); d=np.zeros_like(o); d[...,2]=-1
    ct,st=np.cos(tilt),np.sin(tilt); ca,sa=np.cos(turn),np.sin(turn); Rx=np.array([[1,0,0],[0,ct,-st],[0,st,ct]]); Rz=np.array([[ca,-sa,0],[sa,ca,0],[0,0,1]]); M=Rx@Rz   # stone → world
    o=o@M; d=d@M; N=PL[:,:3]; D=PL[:,3]
    dn=d@N.T; on=o@N.T; t=(D-on)/np.where(np.abs(dn)<1e-6,1e-6,dn); tn=np.where(dn<0,t,-1e9); i=tn.argmax(-1); near=tn.max(-1); far=np.where(dn>0,t,1e9).min(-1); hit=(near<far)&(near>0)
    n=N[i]; p=o+d*near[...,None]; cosi=-(d*n).sum(-1); F0=.17; F=F0+(1-F0)*(1-np.clip(cosi,0,1))**5; r=d+2*cosi[...,None]*n; col=np.repeat((F*env(r@M.T,L))[...,None],3,-1)
    eta=1/2.42; k=1-eta*eta*(1-cosi**2); d=eta*d+(eta*cosi-np.sqrt(k))[...,None]*n; T=(1-F); 
    for b in range(6):
        dn=d@N.T; t=(D-p@N.T)/np.where(dn>1e-5,dn,1e-5); t=np.where(dn>1e-5,t,1e9); i=t.argmin(-1); q=np.take_along_axis(t,i[...,None],-1); n=N[i]; p=p+d*np.maximum(q,0); c=(d*n).sum(-1); any_=0
        for ch,ior in enumerate((2.36,2.42,2.50)):
            kk=1-ior*ior*(1-c*c); ok=kk>0; f=np.where(ok,F0+(1-F0)*(1-np.sqrt(np.clip(kk,0,1)))**5,1); out=ior*d+((np.sqrt(np.clip(kk,0,1))-ior*c)[...,None])*n; col[...,ch]+=np.where(ok,T*(1-f)*env(out@M.T,L),0); any_=any_+f/3
        T=T*any_; d=d-2*c[...,None]*n
    col=np.clip(col,0,None); col=1-np.exp(-col*1.55); col[~hit]=0; return col,hit
if __name__=='__main__':
    S=int(sys.argv[2]); W=[render(S,tl,tu,l)[0] for tl,tu,l in((-.0,.1,0),(-.45,.3,.4),(-1.0,.5,.8),(-1.35,.2,.2))]; Image.fromarray((np.concatenate(W,1)**(1/1.9)*255).astype('uint8')).save(sys.argv[1])
