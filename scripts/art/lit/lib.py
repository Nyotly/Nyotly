# Small studio for lit artwork: flat shapes become rounded, lit pieces; bodies of revolution become glass and metal.
import numpy as np, io, cairosvg
from PIL import Image, ImageFilter
from scipy import ndimage as nd
rng=np.random.default_rng(7)
def hexc(h): return np.array([int(h[i:i+2],16)/255 for i in (1,3,5)])
def ramp(t,stops):
    t=np.clip(t,0,1); xs=[s[0] for s in stops]; cs=np.array([hexc(s[1]) for s in stops]); return np.stack([np.interp(t,xs,cs[:,k]) for k in range(3)],-1)
GOLD=[(0,'#1c0f03'),(.2,'#5a370c'),(.42,'#a87420'),(.6,'#d9a441'),(.78,'#ffdf8c'),(1,'#fffbe8')]
SILVER=[(0,'#0a0f24'),(.25,'#34406c'),(.5,'#8a9bc8'),(.75,'#dfe8ff'),(1,'#ffffff')]
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mask(svg,vb,W,H,st=0):
    s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" width="%d" height="%d"><g {G}>%s</g></svg>'%(vb,W,H,svg)
    s=s.replace('{G}',f'fill="none" stroke="#fff" stroke-width="{st}" stroke-linecap="round" stroke-linejoin="round"' if st else 'fill="#fff" stroke="none"')
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=W,output_height=H))); return np.asarray(im.convert('RGBA'),float)[...,3]/255
def blur(a,s): return nd.gaussian_filter(a,(s,s)+(0,)*(a.ndim-2)) if s else a
def normals(h,k=1): gy,gx=np.gradient(h); n=np.stack([-gx*k,-gy*k,np.ones_like(h)],-1); return n/np.linalg.norm(n,axis=-1,keepdims=True)
def puff(m,R,soft=1.5):
    d=nd.distance_transform_edt(m>.5); q=1-np.clip(d/R,0,1); return blur(R*np.sqrt(np.clip(1-q*q,0,1)),soft)
def studio(n):   # brightness seen in a mirror with this normal: big soft window up left, strip right, warm floor
    rx,ry,rz=2*n[...,2]*n[...,0],2*n[...,2]*n[...,1],2*n[...,2]**2-1
    v=.16+.2*sm(-.2,1,-ry)+.75*sm(.25,.05,np.abs(rx+.42)/1.1)*sm(-.95,-.1,-ry)*sm(1.05,.6,np.abs(ry+.2))
    v+=.55*sm(.13,.04,np.abs(rx-.72))+.22*sm(.3,.9,ry); v+=.5*sm(.86,1,rz)*.35; return v
def metal(m,R,stops=GOLD,k=1.2,bump=None,gain=1.0,soft=1.2):
    h=puff(m,R,soft); 
    if bump is not None: h=h+bump
    n=normals(h,k); v=studio(n)*gain; c=ramp(v,stops); d=nd.distance_transform_edt(m>.5); c*= (.55+.45*sm(0,3,d))[...,None]; return np.dstack([c,m])
def cloth(m,R,base,k=.8,tex=None,key=(-.45,-.65,.62),amb=.35,rim='#ffd9a0',soft=2):
    n=normals(puff(m,R,soft),k); L=np.array(key)/np.linalg.norm(key); dif=np.clip((n*L).sum(-1),0,1); b=base if isinstance(base,np.ndarray) else np.ones(m.shape+(3,))*hexc(base)
    if tex is not None: b=b*tex
    c=b*(amb+dif*.95)[...,None]; r=sm(.55,.98,1-n[...,2])*sm(-.2,.7,-n[...,1]*.6+n[...,0]*.5); c=c+r[...,None]*hexc(rim)*.55; return np.dstack([c,m])
def over(dst,src,x=0,y=0,op=1):
    H,W=dst.shape[:2]; h,w=src.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return dst
    s=src[y0-y:y1-y,x0-x:x1-x]; d=dst[y0:y1,x0:x1]; a=s[...,3:4]*op; da=d[...,3:4]; oa=a+da*(1-a); d[...,:3]=(s[...,:3]*a+d[...,:3]*da*(1-a))/np.maximum(oa,1e-6); d[...,3:4]=oa; return dst
def add(dst,c,x=0,y=0): # light
    H,W=dst.shape[:2]; h,w=c.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1>x0 and y1>y0: dst[y0:y1,x0:x1,:3]+=c[y0-y:y1-y,x0-x:x1-x]
    return dst
def glow(r,col,p=2.2): y,x=np.mgrid[-r:r,-r:r]/r; g=np.clip(1-np.sqrt(x*x+y*y),0,1)**p; return g[...,None]*hexc(col)
def blank(W,H): return np.zeros((H,W,4))
def solid(c): return np.dstack([c,np.ones(c.shape[:2])])
def load(f,size=None):
    im=Image.open(f).convert('RGBA'); 
    if size: im=im.resize(size,Image.LANCZOS)
    return np.asarray(im,float)/255
def noise(W,H,s,o=4,seed=1):
    r=np.random.default_rng(seed); t=np.zeros((H,W)); a=1
    for i in range(o): t+=a*nd.zoom(r.standard_normal((int(H/s)+3,int(W/s)+3)),s,order=1)[:H,:W] if s>1 else a*r.standard_normal((H,W)); a*=.5; s=max(1,s/2)
    return t/2
def save(a,f,size=None,q=84,grain=.0):
    a=np.clip(a,0,1).copy()
    if grain: a[...,:3]=np.clip(a[...,:3]+np.random.default_rng(3).standard_normal(a.shape[:2])[...,None]*grain,0,1)
    im=Image.fromarray((a*255+.5).astype('uint8'),'RGBA' if a.shape[2]==4 else 'RGB')
    if size: im=im.resize(size,Image.LANCZOS)
    if a.shape[2]==4 and a[...,3].min()>.996: im=im.convert('RGB')
    im.save(f,quality=q,method=6); print(f.split('/')[-1],im.size,__import__('os').path.getsize(f)//1024,'KB')
