# four silver-print landscapes, made entirely by this script: a height map, sun, snow, mist, water and grain (no photograph is used)
import numpy as np, scipy.ndimage as nd, sys
from PIL import Image
O='/tmp/lit/'
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def nz(n,rng,m): return nd.zoom(rng.uniform(-1,1,(m+3,m+3)),n/m,order=3)[:n,:n]
def land(n,rng,o=9,gain=.5):   # ridged fractal heights, 0…1
    h=np.zeros((n,n)); a=1.; w=np.ones((n,n)); m=3
    for k in range(o):
        r=(1-np.abs(nz(n,rng,m)*1.5))**2; h+=a*r*w; w=np.clip(r*1.3,0,1); a*=gain; m=min(m*2,n//2)
    return (h-h.min())/(h.max()-h.min())
def shoot(h,W,H,cam,hor,fov=1.0,far=1.,snow=.4,sun=(-.75,.35,.5),haze=1.,amp=.34,rock=.16):
    n=h.shape[0]; gy,gx=np.gradient(h*amp*n); nn=np.stack([-gx,-gy,np.ones_like(h)],-1); nn/=np.linalg.norm(nn,axis=-1,keepdims=True); s=np.array(sun)/np.linalg.norm(sun); L=np.clip(nn@s,0,1)
    sh=np.zeros_like(h); ht=h*amp*n; cur=ht.copy(); st=2.5   # cast shadows
    for i in range(1,70): q=nd.shift(ht,(-s[1]*st*i,-s[0]*st*i),order=0,mode='nearest')-s[2]*st*i; cur=np.maximum(cur,q)
    lightm=1-sm(0,3,nd.gaussian_filter(cur-ht,.8)); tex=nd.gaussian_filter(np.random.default_rng(1).standard_normal((n,n)),1.1)*2; sn=sm(-.06,.10,h-snow+.16*(nn[...,2]-.72)+.02*tex); alb=rock*(1+.35*tex)*(1-sn)+.95*sn; col=alb*(.20+.95*L*lightm)+.05*sn
    zs=np.geomspace(6,n*.94*far,900); u=(np.arange(W)/W-.5)*fov; px=cam[0]*n+u[None,:]*zs[:,None]; py=cam[1]*n-zs[:,None]+0*u[None,:]; hh=nd.map_coordinates(ht,[py,px],order=1,mode='nearest'); F=W/fov; sy=(hh-cam[2]*n)/zs[:,None]*F; M=np.maximum.accumulate(sy,0); out=np.full((H,W),np.nan); dep=np.full((H,W),np.inf); rows=hor-np.arange(H)
    for c in range(W):
        k=np.searchsorted(M[:,c],rows); ok=k<len(zs); kk=np.minimum(k,len(zs)-1); lo=np.maximum(kk-1,0); a,b=M[lo,c],M[kk,c]; t=np.where(b>a,(rows-a)/np.maximum(b-a,1e-6),1).clip(0,1); dep[ok,c]=(zs[lo]+(zs[kk]-zs[lo])*t)[ok]
    ok=np.isfinite(dep); d=np.where(ok,dep,1); X=np.broadcast_to(cam[0]*n+u[None,:]*d,d.shape); Y=cam[1]*n-d; v=nd.map_coordinates(col,[Y,X],order=1,mode='nearest'); f=1-np.exp(-d/n*haze); v=v*(1-f)+.80*f; return np.where(ok,v,np.nan),np.where(ok,d,np.inf),nd.map_coordinates(ht,[Y,X],order=1,mode='nearest')
def cloud(H,W,rng,ay=3.):
    z=np.zeros((H,W)); a=1.; m=2
    for k in range(7): g=rng.uniform(-1,1,(int(m*ay)+3,m+3)); z+=a*nd.zoom(g,(H/(m*ay),W/m),order=3)[:H,:W]; a*=.55; m*=2
    return z
def finish(img,n,w,h,g=.02,con=1.15,vig=.45):
    rng=np.random.default_rng(9); H,W=img.shape; y,x=np.mgrid[0:H,0:W]; v=1-vig*(((x/W-.5)**2+(y/H-.5)**2)*2)**1.2; im=img*.85+nd.gaussian_filter(img,12)*.15; im=np.clip((im-.5)*con+.5,0,1)*v; im=np.clip(im+nd.gaussian_filter(rng.standard_normal((H,W)),.75)*g*2.2*(1.1-abs(im-.5)),0,1); t=np.dstack([im**.96,im,im**1.05]); Image.fromarray((t*255).astype('uint8')).resize((w,h),Image.LANCZOS).save(O+n,quality=80,method=6)
N=1100
def bowl(h,cx,cy,rx,ry,k): y,x=np.mgrid[0:N,0:N]/N; return h*(1-k*np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**1.6))
def jheel():
    rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 4); W,H,hor=1080,1350,690; h=land(N,rng); y,x=np.mgrid[0:N,0:N]/N; h=h*(.35+.95*sm(.75,.28,y)); h=bowl(h,.5,.86,.42,.34,1.); a,d,ht=shoot(h,W,H,(.5,.985,.012),hor,.95,snow=.33,haze=.6,amp=.23); sky=.34+.46*(np.arange(H)/hor)[:,None].clip(0,1)+.06*cloud(H,W,rng); land_=np.isfinite(a)&(ht>N*.23*.012); up=np.where(np.isfinite(a),a,sky); r=np.where(land_,up,sky)
    yy=np.arange(H)[:,None]+np.zeros((1,W)); wat=(~land_)&(yy>hor-2); rip=cloud(H,W,rng,14.); src=2*hor-yy+rip*np.clip((yy-hor)/H,0,1)*16; rf=nd.map_coordinates(nd.gaussian_filter(r,(3,.8)),[np.clip(src,0,hor-1),np.arange(W)[None,:]+rip*np.clip((yy-hor)/H,0,1)*14],order=1); rf=rf*(.92-.42*np.clip((yy-hor)/(H-hor),0,1))+.02*rip; r=np.where(wat,rf,r); m=np.exp(-((yy-hor+4)/15)**2)*.34; r=r*(1-m)+.86*m
    for q in range(17): cx,cy=rng.uniform(0,W),H-rng.uniform(-10,150)*(.4+rng.random()); R=rng.uniform(18,62)*(1+(cy-H+150)/300); X=np.arange(W)[None,:]; e=((X-cx)/R)**2+((yy-cy)/(R*.46))**2+.10*rip; mm=sm(1.05,.95,e); r=r*(1-mm)+np.clip(.05+.34*sm(.2,-1.,(yy-cy)/(R*.46))+.03*rip,0,1)*mm
    finish(r,'chitra-jheel.webp',720,900)
def taare():
    rng=np.random.default_rng(8); W,H,hor=1140,1140,1010; y,x=np.mgrid[0:H,0:W].astype(float); cx,cy=640,430; R=np.hypot(x-cx,y-cy); T=np.arctan2(y-cy,x-cx); a=.06+.20*(y/H)**2
    for i in range(400): r0,t0,w=rng.uniform(4,1100),rng.uniform(-np.pi,np.pi),rng.uniform(.6,1.4); b=np.abs(R-r0)<5; d=(T-t0)%(2*np.pi); a=a+np.where(b,np.exp(-((R-r0)/w)**2)*(d<.62),0)*rng.uniform(.15,.85)
    h=land(N,np.random.default_rng(12)); yy,xx=np.mgrid[0:N,0:N]/N; h=bowl(h*(.3+.9*sm(.8,.3,yy)),.5,.95,.5,.3,.96); l,d,ht=shoot(h,W,H,(.5,.985,.02),hor,1.05,snow=.24,haze=.2,amp=.23,sun=(.6,.4,.5)); r=np.where(np.isfinite(l),np.nan_to_num(l)*.42,a); hx,hy=800,1046; hut=(abs(x-hx)<46)*(y>hy-22)*(y<hy+36); roof=(y>hy-58)*(y<=hy-20)*(abs(x-hx)<(y-hy+60)*1.6); snow_=(y>hy-58)*(y<=hy-20)*(abs(x-hx)<(y-hy+60)*1.6)*(((y-hy+60)*1.6-abs(x-hx))<9); r=np.where(hut|roof,.035,r); r=np.where(snow_,.42,r); win=(abs(x-hx-12)<9)*(abs(y-hy-4)<10); r=np.where(win,1.,r)+nd.gaussian_filter(win.astype(float),24)*5; finish(np.clip(r,0,1),'chitra-taare.webp',720,720,.024,1.05)
def barf():
    rng=np.random.default_rng(23); W,H,hor=1380,1030,430; h=land(N,np.random.default_rng(31)); yy,xx=np.mgrid[0:N,0:N]/N; h=bowl(h*(.3+.95*sm(.7,.25,yy)),.5,.95,.7,.42,1.); l,d,ht=shoot(h,W,H,(.5,.985,.020),hor,1.15,snow=.22,haze=.9,amp=.21); y,x=np.mgrid[0:H,0:W].astype(float); sky=.42+.34*(y/hor).clip(0,1)+.07*cloud(H,W,rng); r=np.where(np.isfinite(l),l,sky); g=sm(hor+6,hor+70,y); t=np.clip((y-hor)/(H-hor),0,1); dr=np.sin(t**.45*46+np.sin(x/210+t*3)*1.7+.5*cloud(H,W,rng,1.)); sn=.80+.055*dr*(.3+t)+.03*cloud(H,W,rng,5.)-.10*t; r=r*(1-g)+sn*g
    for i in range(48): t=i/47; py=H-30-(1-(1-t)**1.9)*(H-hor-72); px=360+500*t+140*np.sin(t*4.4)+(1 if i%2 else -1)*15*(1-t)**1.6; s=(1-t)**1.7*15+1.2; e=((x-px)/s)**2+((y-py)/(s*.6))**2; r=r-.52*np.exp(-e**1.6)+.12*np.exp(-((x-px-s*.3)/s)**2-((y-py-s*.62)/(s*.36))**2)
    px,py=722,hor+64; fig=((x-px)/5)**2+((y-py+12)/14)**2<1; hd=np.hypot(x-px,y-py+30)<5; pack=((x-px-6)/6)**2+((y-py+16)/9)**2<1; leg=(abs(x-px)<4)*(y>py-2)*(y<py+9); r=np.where(fig|hd|pack|leg,.05,r); finish(np.clip(r,0,1),'chitra-barf.webp',900,672,.02,1.1)
def nadi():
    rng=np.random.default_rng(37); W,H,hor=1080,1350,470; h=land(N,np.random.default_rng(44)); yy,xx=np.mgrid[0:N,0:N]/N; c=.5+.10*np.sin((1-yy)*13)*sm(1.,.8,yy)+.02; v=np.abs(xx-c); h=h*(.25+.9*sm(.0,.42,v)); h=h*sm(.004,.12,v)+.0; l,d,ht=shoot(h,W,H,(.52,.985,.14),hor,1.0,snow=.52,haze=1.3,amp=.27,sun=(-.6,-.5,.45)); sky=.62+.26*(np.arange(H)/hor)[:,None].clip(0,1)+.06*cloud(H,W,rng); Y=.985*N-np.where(np.isfinite(d),d,1); u=(np.arange(W)/W-.5)*1.0; X=.52*N+u[None,:]*np.where(np.isfinite(d),d,1); cc=.52+.10*np.sin((1-Y/N)*13)*sm(1.,.8,Y/N); riv=sm(.017,.012,np.abs(X/N-cc))*np.isfinite(d); r=np.where(np.isfinite(l),l,sky); r=r*(1-riv)+(.93+.03*cloud(H,W,rng,8.))*riv; finish(np.clip(r,0,1),'chitra-nadi.webp',720,900)
if __name__=='__main__': globals()[sys.argv[1]]()
