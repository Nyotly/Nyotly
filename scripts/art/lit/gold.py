from lib import *
O='/tmp/lit/'
def glass(prof,W,H,shade,sg=3):   # prof: list of (y,r) in 0..H ; shade(nx,ny,nz,t,x,y)->rgb
    y,x=np.mgrid[0:H,0:W].astype(float); ys,rs=zip(*prof); r=np.interp(np.arange(H),ys,rs); r=nd.gaussian_filter1d(r,sg,mode='nearest'); dr=np.gradient(r); X=(x-W/2)/np.maximum(r[:,None],1e-3); m=sm(1,1-1.6/np.maximum(r[:,None],2),np.abs(X)); nx=np.clip(X,-1,1); nz=np.sqrt(1-nx*nx); s=1/np.sqrt(1+dr**2)[:,None]; n=np.stack([nx*s,np.broadcast_to(-dr[:,None]*s,nx.shape),nz*s],-1); return shade(n,X,x,y),m,n
def strips(nx):  # tall window reflections
    return .95*sm(.10,.035,np.abs(nx+.60))+.42*sm(.045,.012,np.abs(nx+.40))+.6*sm(.05,.015,np.abs(nx-.74))+.12*sm(.2,0,np.abs(nx-.35))
W,H=720,1400
P=[(0,72),(64,72),(66,86),(120,88),(124,78),(300,82),(400,100),(500,150),(600,222),(700,282),(790,308),(900,314),(1400,314)]
def sh(n,X,x,y):
    c=np.ones((H,W,3))*hexc('#04100a'); edge=sm(.55,1,np.abs(X)); c+=edge[...,None]*hexc('#1a4a2c')*.42+ (sm(.9,.2,np.abs(X))*.10)[...,None]*hexc('#3f8a50'); c+=strips(n[...,0])[...,None]*hexc('#eaffee')*(.62+.2*np.sin(y/300))[...,None]; c+=(sm(.35,.9,-n[...,1])*sm(.8,.2,np.abs(n[...,0]+.1))*.26)[...,None]*hexc('#d8ffe0'); return c
c,m,n=glass(P,W,H,sh,9); b=np.dstack([c,m])
# foil from the lip to the shoulder, crinkled
yy,xx=np.mgrid[0:H,0:W]; fm=m*(yy>-1)*(yy<(585+10*np.sin(xx/23)+7*np.sin(xx/9))); bump=noise(W,H,46,5,3)*4.4+np.sin(xx/7+3*noise(W,H,90,2,9))*.9*sm(120,520,yy); gx,gy=np.gradient(bump)[1],np.gradient(bump)[0]; nn=n.copy(); nn[...,0]-=gx*.95; nn[...,1]-=gy*.95; nn/=np.linalg.norm(nn,axis=-1,keepdims=True); g=ramp(studio(nn)*1.02,GOLD)*(.42+.58*np.sqrt(1-np.clip(np.abs(xx-W/2)/np.maximum(np.interp(np.arange(H),*zip(*P))[:,None],1),0,1)**2))[...,None]
g*=(1-.5*sm(8,0,np.abs(yy-122)))[...,None]; over(b,np.dstack([g,fm]))
# cold drops
r=np.random.default_rng(4)
for i in range(330):
    py=int(r.integers(600,1390)); rr=np.interp(py,*zip(*P)); px=int(W/2+(r.random()*2-1)*rr*.95); q=int(2+r.random()**3*9); y0,x0=np.mgrid[-q:q+1,-q:q+1]/max(q,1); d=np.hypot(x0,y0*(.86)); dm=sm(1,.75,d); co=np.ones(d.shape+(3,))*hexc('#0c2a18')+(sm(-.2,1,y0)*.42)[...,None]*hexc('#a8e8bc')+(sm(.34,.1,np.hypot(x0+.35,y0+.4))*1.0)[...,None]; over(b,np.dstack([co,dm*.85]),px-q,py-q)
# label: cream paper wrapped round, gold edge and an embossed star
lw=.80; ly0,ly1=905,1290; Xn=(xx-W/2)/314; lm=(np.abs(Xn)<lw)*(yy>ly0+16*np.sqrt(1-np.clip(Xn,-1,1)**2)-16)*(yy<ly1+16*np.sqrt(1-np.clip(Xn,-1,1)**2)-16)*1.; th=np.arcsin(np.clip(Xn,-1,1)); u=th/np.arcsin(lw); v=(yy-ly0)/(ly1-ly0); pap=np.ones((H,W,3))*hexc('#120d07')*(1+.25*noise(W,H,4,2,6))[...,None]; ed=np.minimum(1-np.abs(u),np.minimum(v,1-v)*.95); gl=sm(.075,.069,ed)*sm(.045,.051,ed)+sm(.10,.096,ed)*sm(.086,.09,ed)
aa=np.arctan2((v-.40)*(ly1-ly0),u*th.max()*0+u*.927*314); rad=np.hypot((v-.40)*(ly1-ly0),u*.927*314); k=np.abs(((aa+np.pi/2)/(2*np.pi/5)+.5)%1-.5)*2; star=sm(4,0,rad-96*(.40+.60*(1-k)**1.15)); facet=((((aa+np.pi/2)/(2*np.pi/10))%1)>.5)*1.
rays=sm(.55,.62,np.abs(((aa)/(2*np.pi/48))%1-.5)*2)*sm(112,116,rad)*sm(150,132,rad); line=sm(1.6,.6,np.abs(v-.80)*385-0)*sm(.5,.47,np.abs(u))
gm=np.clip(gl+star+rays*.8+line,0,1); gv=.46+.34*np.sin(u*3.1+v*2+.6)+star*(facet*.38-.16); pap=pap*(1-gm[...,None])+ramp(gv,GOLD)*gm[...,None]; pap*=(.32+.78*np.cos(th))[...,None]; pap+=(strips(np.clip(Xn,-1,1))*.13)[...,None]; over(b,np.dstack([pap,lm]))
save(b,O+'botal.webp',(480,933),84)
# the cork
W,H=330,480; 
def ck(n,X,x,y):
    g=noise(W,H,26,5,12); sp=noise(W,H,7,2,15); c=np.ones((H,W,3))*hexc('#d9a86c')*(1+.10*g)[...,None]; c-= (sm(1.0,1.7,sp)*.42)[...,None]*hexc('#d9a86c'); c-=(sm(1.5,2.2,-sp)*.25)[...,None]; d=np.clip(n[...,0]*-.5+n[...,1]*-.45+n[...,2]*.74,0,1); return c*(.30+.86*d)[...,None]+ (sm(.6,1,n[...,0])*.18)[...,None]*hexc('#ffd98a')
c,m,n=glass([(0,0),(3,66),(10,98),(26,128),(60,146),(110,148),(150,138),(176,112),(196,92),(230,88),(400,94),(480,96)],W,H,ck); cap=np.dstack([c,m]); yy,xx=np.mgrid[0:H,0:W]
wm=m*sm(5.5,3.5,np.abs(yy-168+0*xx)); 
for s in (-1,1): wm=np.maximum(wm,m*sm(5,3,np.abs((xx-W/2)-s*(np.abs(168-yy)*.0+ (yy-6)*.62*0+ np.interp(yy,[0,168],[8,118]))))*(yy<168))
wm=np.maximum(wm,m*sm(5,3,np.abs(xx-W/2))*(yy<168)); hs=nd.gaussian_filter(wm,2.5); wn=normals(hs*9,1); over(cap,np.dstack([ramp(studio(wn)*1.05,GOLD),wm])); save(cap,O+'kaag.webp',(220,320),84)
# bokeh and a black glass table
W,H=900,1800; yy,xx=np.mgrid[0:H,0:W]; im=np.ones((H,W,3))*hexc('#080503'); im+=(np.exp(-(((xx-450)/520)**2+((yy-900)/620)**2))*.5)[...,None]*hexc('#6a4410'); r=np.random.default_rng(12); a=np.zeros((H,W,3))
for i in range(74):
    q=int(r.integers(14,66)); cx,cy=int(r.integers(-30,W+30)),int(r.normal(840,330)); y0,x0=np.mgrid[-q-3:q+4,-q-3:q+4]; d=np.hypot(x0,y0)/q; d2=(sm(1.03,.94,d)*(.5+.5*sm(.55,1,d))); far=.12+.5*r.random()**2; add(a,d2[...,None]*hexc(['#ffcf6a','#ffe7a8','#e08a2a','#fff3d0'][i%4])*far,cx,cy)
im+=blur(a,1.4)*.62+blur(a,20)*.35; tb=1500; sh=sm(tb-1,tb+3,yy); refl=im[2*tb-H-0:tb][::-1] if 2*tb-H>=0 else im[:tb][::-1]; q=refl[:H-tb]; q=nd.gaussian_filter(q,(26,5,0)); im[tb:]=q*.55+hexc('#0a0603')*.5; im[tb-2:tb+2]+=.12*hexc('#ffd98a'); save(np.clip(im,0,1),O+'raat.webp',(720,1440),70,.01)
# the clock
S=1080; y,x=np.mgrid[0:S,0:S]; X,Y=(x-S/2)/(S/2-6),(y-S/2)/(S/2-6); R=np.hypot(X,Y); A=np.arctan2(X,-Y); m=sm(1.002,.996,R)
hh=np.where(R>.86,(1-((R-.93)/.07)**2).clip(0)**.5*.07,0)+np.where((R>.80)&(R<=.86),(1-((R-.83)/.03)**2).clip(0)**.5*.022,0); nr=-np.gradient(hh,axis=1),-np.gradient(hh,axis=0); k=S/2*1.0; n=np.stack([nr[0]*k,nr[1]*k,np.ones_like(X)],-1); fl=(R>.86)*(np.sin(A*60)*.35); n[...,0]+=fl*np.cos(A)*.6; n[...,1]+=fl*np.sin(A)*.6; n/=np.linalg.norm(n,axis=-1,keepdims=True); c=ramp(studio(n)*1.05+.05,GOLD)
gu=np.sin(A*72+18*np.sin(R*16))*.5+.5; dial=np.ones((S,S,3))*hexc('#0d0905')*(1+.9*gu*sm(.62,.2,R))[...,None]; dial+=((np.abs(np.cos(A*1.0-.6))**10)*.16*sm(.8,.1,R))[...,None]*hexc('#ffdf9a'); dial+= (sm(.5,0,np.hypot(X+.3,Y+.42))*.10)[...,None]
di=sm(.80,.795,R); c=c*(1-di[...,None])+dial*di[...,None]
q=(A/(2*np.pi)*60+.5)%1-.5; big=(np.abs(((A/(2*np.pi)*12+.5)%1)-.5)<.03); tk=sm(.09,.06,np.abs(q))*(R>.735)*(R<.775)+big*(R>.70)*(R<.775); tk=np.clip(tk,0,1); c=c*(1-tk[...,None])+hexc('#ffe39a')*tk[...,None]
from PIL import ImageDraw,ImageFont
import glob
fz=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Serif' in f and 'Bold' in f and 'Italic' not in f and 'Oblique' not in f]; F=ImageFont.truetype(fz[0],76); T=Image.new('L',(S,S)); 
for i,t in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']):
    L=Image.new('L',(300,140)); ImageDraw.Draw(L).text((150,70),t,font=F,fill=255,anchor='mm'); L=L.rotate(-i*30 if i not in (4,5,6,7,8) else -i*30+180,expand=True,resample=Image.BICUBIC); a=i*np.pi/6; px,py=S/2+np.sin(a)*S*.29,S/2-np.cos(a)*S*.29; T.paste(255,(int(px-L.width/2),int(py-L.height/2)),L)
t=np.asarray(T,float)/255; tn=normals(blur(t,2)*6,1); sd=blur(np.roll(t,(7,5),(0,1)),5); c=c*(1-.55*sd*di)[...,None]; c=c*(1-t[...,None])+ramp(studio(tn)*.8+.28,GOLD)*t[...,None]; sha=sm(.80,.70,R)*0+1-.55*sm(.70,.80,R)*di; c*=sha[...,None]; save(np.dstack([c,m]),O+'ghadi.webp',(760,760),84)
# crumpled gold foil: small flat facets, each leaning its own way
from scipy.spatial import cKDTree
W,H=700,1100; r=np.random.default_rng(31); yy,xx=np.mgrid[0:H,0:W].astype(float); jx=blur(r.standard_normal((H,W)),26)*620; jy=blur(r.standard_normal((H,W)),26)*620; nn=np.zeros((H,W,2)); 
for (N,a,s_) in [(90,.42,2.2),(420,.26,1.2),(1500,.12,.8)]:
    p=np.stack([r.random(N)*(W+200)-100,r.random(N)*(H+200)-100],1); g=r.standard_normal((N,2))*a; _,k=cKDTree(p).query(np.stack([(xx+jx*.4).ravel(),(yy+jy*.4).ravel()],1)); nn+=blur(g[k].reshape(H,W,2),s_)
n=np.stack([nn[...,0],nn[...,1],np.ones((H,W))],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); c=ramp(studio(n)*.82+.2,GOLD); save(c,O+'panni.webp',(560,880),70)
