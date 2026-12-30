from lib import *
O='/tmp/lit/'
def wood(W,H,base,seed=1,sc=1.0,vert=False):
    if vert: return np.transpose(wood(H,W,base,seed,sc),(1,0,2))
    yy,xx=np.mgrid[0:H,0:W].astype(float); r=np.random.default_rng(seed); w=blur(r.standard_normal((H,W//6+2)),(14)); w=nd.zoom(w,(1,6.2),order=1)[:H,:W]; w/=w.std(); f=(yy/sc)+w*16; ring=.5+.5*np.sin(f*.17+2.2*np.sin(f*.023)); fine=nd.gaussian_filter(r.standard_normal((H,W)),(.5,26)); fine/=fine.std(); t=np.clip(.34+.36*ring+.11*fine,0,1); return ramp(t,base)
WAL=[(0,'#1c0c06'),(.35,'#43200f'),(.65,'#74401f'),(1,'#b0703c')]; PINE=[(0,'#6a3f1a'),(.35,'#a06c34'),(.65,'#cf9a58'),(1,'#f0cd94')]
# buttoned oxblood leather
W,H=720,1440; yy,xx=np.mgrid[0:H,0:W].astype(float); a=120.; b=150.; u=xx/a+yy/b; v=xx/a-yy/b; fu,fv=np.abs((u+.5)%1-.5)*2,np.abs((v+.5)%1-.5)*2; h=np.sqrt(np.clip((1-(1-fu)**0*0-(fu*0))*1,0,1))*0+ (np.cos(np.pi*((u+.5)%1-.5))*np.cos(np.pi*((v+.5)%1-.5)))**.42*46; cu=np.round(u); cv=np.round(v); 
gu,gv=(np.floor(u)+.5+np.round(u-np.floor(u)-.5)),(np.floor(v)); bu=np.round(u-.5)+.5; bv=np.round(v-.5)+.5; bx=(bu+bv)/2*a; by=(bu-bv)/2*b; d=np.hypot(xx-bx,yy-by); h=h*sm(4,46,d)+noise(W,H,5,3,4)*.35; n=normals(blur(h,1.4),.62); L=np.array([-.4,-.62,.68]); L/=np.linalg.norm(L); q=np.clip(n@L,0,1); hv=np.array([-.22,-.36,.9]); hv/=np.linalg.norm(hv); sp=np.clip(n@hv,0,1)**38
c=hexc('#7a1526')*(.10+.95*q**1.5)[...,None]+sp[...,None]*hexc('#ffb09a')*.42; bt=sm(13,11.5,d); bn=np.stack([(xx-bx)/13,(yy-by)/13,np.ones_like(xx)*.7],-1); bn/=np.linalg.norm(bn,axis=-1,keepdims=True); c=c*(1-bt[...,None])+ramp(studio(bn),GOLD)*bt[...,None]; c*=(1-.5*sm(20,12,d)*(1-bt))[...,None]
g=np.exp(-(((xx-360)/330)**2+((yy-860)/420)**2)); c*=(.20+1.05*g)[...,None]; c[:,:,:]*=np.interp(yy,[0,420,640],[.42,.5,1])[...,None]; save(c,O+'chamda.webp',(600,1200),70,.006)
# the record
S=900; y,x=np.mgrid[0:S,0:S]; X,Y=(x-S/2)/(S/2-4),(y-S/2)/(S/2-4); R=np.hypot(X,Y); A=np.arctan2(Y,X); m=sm(1.003,.996,R); gr=.5+.5*np.sin(R*S*1.35+np.sin(A*3)*.4); band=1-.75*sum(sm(.006,.002,np.abs(R-q)) for q in (.52,.63,.735,.84)); an=np.abs(np.cos(A-.95))**26+.75*np.abs(np.cos(A+.35))**44; sh=an*(.34+.30*gr)*sm(.36,.42,R)*sm(.985,.96,R)*band
def tawa(c1,c2,f):
    c=ramp(.035+.07*gr*sm(.36,.42,R)*band,[(0,'#050304'),(.2,'#2c2228'),(1,'#ffeade')]); c+=(sm(.99,.975,R)*sm(.95,.975,R)*.10)[...,None]; lb=sm(.352,.346,R); lab=np.ones((S,S,3))*hexc(c1); lab=np.where((Y<-.03)[...,None],hexc(c2),lab); lab*=(1+.05*noise(S,S,5,2,9))[...,None]; st=sm(.006,.002,np.abs(R-.325))+sm(.006,.002,np.abs(R-.12)); lab=lab*(1-.5*np.clip(st,0,1))[...,None]
    for w_,yy_ in [(.17,.10),(.12,.16),(.15,.22)]: t=sm(.004,.0,np.abs(Y-yy_)-.012)*sm(.004,0,np.abs(X)-w_); lab=lab*(1-t[...,None]*.7)
    c=c*(1-lb[...,None])+lab*lb[...,None]; c*=(1-sm(.022,.018,R)*.95)[...,None]; save(np.dstack([np.clip(c,0,1),m]),O+f,(560,560),82)
tawa('#f0503a','#ffb27a','tawa.webp'); tawa('#5fa3a0','#d9a45b','tawa-b.webp'); save(np.dstack([np.ones((S,S,3))*hexc('#ffeade'),np.clip(sh*.95+an*.10*sm(.352,.34,R),0,1)]),O+'chamak.webp',(480,480),78)
# the deck: walnut box, metal platter ring, two knobs, a red lamp
W,H=940,1130; b=blank(W,H); M=lambda s,st=0:mask(s,'0 0 376 452',W,H,st); yy,xx=np.mgrid[0:H,0:W].astype(float)
box_=M('<rect x="4" y="4" width="368" height="444" rx="22"/>'); n=normals(puff(box_,26,2),.55); L=np.clip(n@np.array([-.35,-.55,.76]),0,1); wd=wood(W,H,WAL,5,1.2)*(.5+.72*L)[...,None]; wd+=(np.exp(-(((xx-300)/330)**2+((yy-160)/300)**2))*.12)[...,None]*hexc('#ffd0a0'); over(b,np.dstack([wd,box_]))
R=np.hypot(xx-158*2.5,yy-196*2.5)/2.5; sh=np.exp(-np.clip(np.hypot(xx-166*2.5,yy-210*2.5)/2.5-132,0,99)**2/260)*.6; b[...,:3]*=(1-sh*box_)[...,None]; pl=sm(142,141,R); A=np.arctan2(yy-490,xx-395); ph=np.stack([np.cos(A)*((R-137)/5).clip(-1,1)*(R>132),np.sin(A)*((R-137)/5).clip(-1,1)*(R>132),np.ones_like(R)*.9],-1); ph/=np.linalg.norm(ph,axis=-1,keepdims=True); pc=ramp(studio(ph)*.85+.1*np.abs(np.cos(A*1-1))**20,SILVER)*np.array([1,.95,.9]); dots=(R>134)*(R<139)*(np.sin(A*120)>.3); pc*=(1-.45*dots)[...,None]; over(b,np.dstack([pc,pl])); over(b,np.dstack([np.ones((H,W,3))*hexc('#17090a'),sm(131,130,R)]))
for (kx,ky,r_) in [(52,404,22),(112,404,22),(330,404,15)]:
    q=np.hypot(xx/2.5-kx,yy/2.5-ky); s_=np.exp(-np.clip(np.hypot(xx/2.5-kx-4,yy/2.5-ky-8)-r_,0,99)**2/40)*.7; b[...,:3]*=(1-s_*box_)[...,None]; a_=np.arctan2(yy/2.5-ky,xx/2.5-kx); nn=np.stack([np.cos(a_)*sm(r_*.55,r_,q)*1.1,np.sin(a_)*sm(r_*.55,r_,q)*1.1,np.ones_like(q)],-1); nn/=np.linalg.norm(nn,axis=-1,keepdims=True); kc=ramp(studio(nn)*.8+.12*np.abs(np.cos(a_-.6))**18+.05,GOLD); kc*=(1-.6*sm(1.6,.8,np.abs(xx/2.5-kx))*(yy/2.5<ky-2)*(q<r_*.8))[...,None]; over(b,np.dstack([kc,sm(r_,r_-.7,q)]))
q=np.hypot(xx/2.5-286,yy/2.5-404); over(b,np.dstack([ramp(1-q/7,[(0,'#6a0404'),(.5,'#ff3a1a'),(1,'#fff0e0')]),sm(6,5.3,q)])); b[...,:3]+=(np.exp(-(q/16)**2)*.5*box_)[...,None]*hexc('#ff4a2a'); save(b,O+'deck.webp',(752,904),80)
# the arm
W,H=360,1320; a=blank(W,H); M=lambda s,st=0:mask(s,'0 0 90 330',W,H,st); over(a,metal(M('<circle cx="45" cy="38" r="35"/>'),26,[(0,'#0a0608'),(.4,'#2c2226'),(.7,'#8a7a80'),(1,'#ffffff')],k=.8)); over(a,metal(M('<circle cx="45" cy="38" r="24"/>'),40,GOLD,k=.7)); over(a,metal(M('<path d="M33 0H57V24H33Z"/>'),40,SILVER,k=.8)); over(a,metal(M('<path d="M45 38V214Q45 236 34 262"/>',8.5),17,SILVER,k=1.05)); over(a,metal(M('<circle cx="45" cy="38" r="10"/>'),36,SILVER,k=.8)); over(a,metal(M('<path d="M24 254L42 262L33 310Q31 316 24 313L13 309Q9 307 10 302Z"/>'),18,[(0,'#2a0604'),(.4,'#a8200e'),(.7,'#ff6a4a'),(1,'#fff0e8')],k=.9)); over(a,metal(M('<path d="M44 274Q56 276 58 288"/>',3),6,SILVER)); save(a,O+'baazu.webp',(180,660),84)
# the crate
W,H=960,380; c=blank(W,H); M=lambda s,st=0:mask(s,'0 0 320 126',W,H,st); yy,xx=np.mgrid[0:H,0:W].astype(float)
for i,(y0,y1) in enumerate([(2,60),(66,124)]):
    p=M(f'<path d="M3 {y0}H317V{y1}H3Z"/>'); 
    if i==0: p=np.clip(p-M('<rect x="118" y="18" width="84" height="25" rx="12"/>'),0,1)
    n=normals(puff(p,9,1.2),.7); L=np.clip(n@np.array([-.3,-.6,.74]),0,1); over(c,np.dstack([wood(W,H,PINE,11+i,1.0)*(.36+.86*L)[...,None],p]))
for xk in (2,280):
    p=M(f'<path d="M{xk} 0H{xk+38}V126H{xk}Z"/>'); sd=blur(np.roll(p,(6,8),(0,1)),6); c[...,:3]*=(1-.5*np.clip(sd-p,0,1))[...,None]; n=normals(puff(p,9,1.2),.7); L=np.clip(n@np.array([-.3,-.6,.74]),0,1); over(c,np.dstack([wood(W,H,PINE,21+xk,.8,True)*(.42+.9*L)[...,None],p]))
    for yk in (14,50,76,112):
        for dx in (10,28): over(c,metal(M(f'<circle cx="{xk+dx}" cy="{yk}" r="2.600"/>'),8,SILVER,gain=.8))
c[...,:3]*=np.interp(yy,[0,380],[1.08,.62])[...,None]; save(c,O+'peti.webp',(800,317),80)

# worn cover, cork, table, tape
S=600; y,x=np.mgrid[0:S,0:S]; q=np.hypot(x-300,y-300)/300; g=noise(S,S,2,31,3); g2=noise(S,S,9,32,2); w=np.exp(-((q-.93)/.018)**2)*np.clip(.5+g2,0,1.4)*.34+np.clip(g-1.5,0,1)*.2; e=np.minimum.reduce([x,y,S-1-x,S-1-y])/S; w+=np.clip(1-e/.014,0,1)*np.clip(.5+g*.6,0,1)*.6; w+=np.clip(1-(x+y)/(S*1.1),0,1)*.16; d=np.clip((x+y)/(S*2)-.45,0,1)*.7; al=np.clip(np.where(w>d,w,d),0,1); save(np.dstack([np.where((w>d)[...,None],hexc('#fff4e4'),hexc('#1a0608')),al]),O+'ghisa.webp',(480,480),70)
S=420; y,x=np.mgrid[0:S,0:S]; q=np.hypot(x-210,y-210)/206; r=np.random.default_rng(8); f=blur(r.standard_normal((S,S)),1.6); f/=f.std(); f2=blur(r.standard_normal((S,S)),4); f2/=f2.std(); t=np.clip(.56+.13*f+.12*f2,0,1); c=ramp(t,[(0,'#4a2410'),(.3,'#9a6234'),(.6,'#d29a60'),(1,'#f4d2a0')]); c*=(1-.4*sm(.0,.02,.0+np.exp(-((q-.70)/.02)**2)-.5))[...,None]*(1.06-.3*sm(.9,1,q))[...,None]; save(np.dstack([np.clip(c,0,1),sm(1,.99,q)]),O+'kaag.webp',(260,260),76)
c=wood(720,1080,[(0,'#1c0d06'),(.4,'#4a2712'),(.7,'#7a4722'),(1,'#a8703e')],17,1.3); y=np.arange(1080)[:,None]; c*=(1-.75*np.exp(-((y%270)/3.)**2))[...,None]; save(c,O+'mez.webp',(600,900),66,.004)
W,H=960,600; t=blank(W,H); M=lambda z,st=0:mask(z,'0 0 320 200',W,H,st); b_=M('<rect x="4" y="4" width="312" height="192" rx="16"/>'); b_=np.clip(b_-M('<rect x="22" y="20" width="276" height="116" rx="7"/>'),0,1); over(t,metal(b_,12,[(0,'#0c0406'),(.4,'#2c1418'),(.75,'#5a3a3e'),(1,'#ffe8e0')],k=.8,gain=.9)); over(t,metal(M('<path d="M66 196L80 152H240L254 196Z"/>'),12,[(0,'#080204'),(.4,'#1c0c10'),(.75,'#4a3034'),(1,'#ffe8e0')],k=.7,gain=.85)); wn=np.clip(M('<rect x="74" y="60" width="172" height="50" rx="25"/>')-M('<circle cx="108" cy="85" r="17"/><circle cx="212" cy="85" r="17"/>'),0,1); over(t,metal(wn,12,[(0,'#120608'),(.5,'#2a1216'),(.8,'#6a4a4e'),(1,'#fff0ea')],k=.7,gain=.9))
for cx,cy in [(16,16),(304,16),(16,184),(304,184),(160,176)]: over(t,metal(M(f'<circle cx="{cx}" cy="{cy}" r="4.500"/>'),12,SILVER,gain=.8))
save(t,O+'tape.webp',(640,400),78)
