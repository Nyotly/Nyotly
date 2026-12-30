from lib import *
import sys
O='/tmp/lit/'
K=lambda *c:list(zip(np.linspace(0,1,len(c)),[q if len(q)==7 else '#'+''.join(z*2 for z in q[1:]) for q in c]))
def M_(vb,W,H): return lambda s,st=0:mask(s,vb,W,H,st)
def drop(c,m,dx,dy,s,op): sh=blur(np.roll(m,(dy,dx),(0,1)),s)*op; c[...,:3]*=(1-np.clip(sh,0,1))[...,None]
def lit(m,R,cols,k=.8,g=.0,sd=1,sp=.18,lo=.12,hi=.62,soft=1.4):
    n=normals(puff(m,R,soft),k); L=np.clip(n@(np.array([-.42,-.62,.66])),0,1); s=np.clip(n@(np.array([-.2,-.34,.92])),0,1)**50; H,W=m.shape; c=ramp(lo+hi*L**1.3,cols)
    if g: c*=(1+g*noise(W,H,3,2,sd))[...,None]
    return np.dstack([c+s[...,None]*sp,m])
def grain(W,H,sd=3,s=(1.2,30)): g=nd.gaussian_filter(np.random.default_rng(sd).standard_normal((H,W)),s); return g/g.std()
def revolve(ys,rs,cx,W,H,stops,s=3.,gain=1,tilt=.0,add_=0,sm_=0):   # a turned body: radius rs at heights ys (view units)
    yy,xx=np.mgrid[0:H,0:W]/s; pr=np.interp(yy[:,0],ys,rs); pr=(nd.gaussian_filter1d(pr,sm_,mode='nearest') if sm_ else pr)[:,None]; nx=np.clip((xx-cx)/np.maximum(pr,.01),-1,1); m=np.clip((pr-np.abs(xx-cx))*s+.5,0,1)*(yy>ys[0])*(yy<ys[-1]); dy=np.gradient(pr[:,0])[:,None]*s; n=np.stack([nx,-.35*dy*np.abs(1-nx**2)+tilt,np.sqrt(np.clip(1-nx**2,0,1))+.02],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); return np.dstack([ramp(studio(n)*gain+add_,stops),m]),nx,yy
CARD=K('#3a2410','#8a5c2e','#c8955a','#eac798','#fff0d8'); BLK=K('#020203','#14161c','#3a404c','#a8b0bc','#fff'); WHT=K('#6a7488','#c8d0dc','#ffffff','#ffffff')
