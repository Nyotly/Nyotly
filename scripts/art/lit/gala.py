from lib import *
O='/tmp/lit/'; PB='public/'; 
# the ballroom, 900 x 1845
W,H=900,1845; vb='0 0 400 820'; M=lambda s:mask('<g transform="translate(0 110) scale(1 .9)">'+s+'</g>',vb,W,H); yy,xx=np.mgrid[0:H,0:W]; YV=(yy/2.25-110)/.9; fl=1442
im=solid(np.ones((H,W,3))*hexc('#0c1540')*(1.25-.75*yy[...,None]/H)); da=noise(W,H,9,2,2); im[...,:3]*= (1+.05*da)[...,None]
arch=lambda x,w,t,b:f'<path d="M{x-w} {b}V{t+w}A{w} {w*1.25} 0 0 1 {x+w} {t+w}V{b}Z"/>'
wins=[(200,52,236,590),(70,40,268,590),(330,40,268,590)]
for (x,w,t,b) in wins:
    g=M(arch(x,w,t,b)); r=np.random.default_rng(int(x)); st=np.zeros((H,W)); st[r.integers(0,H,1500),r.integers(0,W,1500)]=r.random(1500)**4*3.4; sky=ramp((yy-700)/740,[(0,'#0a1450'),(.45,'#23409a'),(.8,'#5f7fd6'),(1,'#a8bdf0')])*.62+(blur(st,.9)*3)[...,None]; 
    if x==200: d=np.hypot(xx-520,yy-930); sky+=(sm(46,43,d)*.9+np.exp(-(d/150)**2)*.42)[...,None]*hexc('#fff3d8')
    over(im,np.dstack([sky,g]))
    bars=M(f'<path d="M{x-1.300} {t-8}h2.600V{b}h-2.600ZM{x-w} {t+w}h{2*w}v2.600h-{2*w}Z{"".join(f"M{x-w} {q}h{2*w}v2h-{2*w}Z" for q in range(t+w+58,b-10,58))}M{x-w*.5} {t+w}h2V{b}h-2ZM{x+w*.5-2} {t+w}h2V{b}h-2Z"/>')*g; over(im,metal(bars,4,k=1.3,gain=.72,soft=.8))
    fr=np.clip(M(arch(x,w+9,t-10,b))-M(arch(x,w,t,b)),0,1); shw=blur(M(arch(x,w+13,t-8,b)),12); im[...,:3]*=(1-.35*shw*(1-g))[...,None]; over(im,metal(fr,9,k=1.0,gain=.92))
    li=M(arch(x,w+3.500,t-4,b))-M(arch(x,w+1.500,t-2,b)); im[...,:3]*=(1-.5*np.clip(li,0,1))[...,None]
# pilasters and cornice
for x in (13,122,264,373):
    p=M(f'<path d="M{x} 250h14V590h-14ZM{x-5} 236h24v14h-24ZM{x-3} 228h20v8h-20ZM{x-4} 576h22v14h-22Z"/>'); fg=np.sin((xx/2.25-x)*2.7)*2.2; over(im,metal(p,12,k=.9,bump=fg*(YV<575)*(YV>252),gain=.70))
co=M('<path d="M-10 196H410V206H-10ZM-10 208H410V216H-10ZM-10 219H410V222H-10Z"/>'); over(im,metal(co,9,k=1.1,gain=.8)); dn=M(''.join(f'<path d="M{q} 224h7v7h-7Z"/>' for q in range(2,400,13))); over(im,metal(dn,7,k=1,gain=.72)); 
sk=M('<path d="M-10 580H410V592H-10Z"/>'); over(im,metal(sk,10,k=1,gain=.6))
# floor: polished checks in perspective with the room in it
f=yy-fl; z=1/np.maximum(f+26,1); u=(xx-450)*z*26; v=z*2300; ch=((np.floor(u/3.6+.5)+np.floor(v/2.6))%2); vein=noise(W,H,120,5,31); base=np.where(ch[...,None]>0,hexc('#1a2a6c'),hexc('#0a1238')); base=base*(1+.35*sm(.9,1.1,np.abs(vein)+.35)[...,None]*0+.22*vein[...,None]); refl=im[fl-(H-fl):fl,:,:3][::-1]; rf=nd.gaussian_filter(refl,(9,2.5,0)); fade=np.linspace(.85,.18,H-fl)[:,None,None]; im[fl:,:,:3]=base[fl:]*.75+rf*fade*.75; im[fl:,:,:3]+=(np.exp(-(((xx[fl:]-450)/330)**2+((yy[fl:]-1610)/110)**2))*.20)[...,None]*hexc('#ffd9a0')
# velvet at both sides: his maroon velvet, turned to midnight and hung
v=load(PB+'library/royal-mirror-garden/textures/rmg-x44-texture-velvet-maroon-a-v1.webp')[...,:3]; 
def curtain(flip):
    s=M('<path d="M-6 180H92Q104 300 62 400Q36 452 24 470Q40 560 34 650L-6 656Z"/>'); 
    if flip: s=s[:,::-1]
    X=(xx if not flip else W-1-xx)/2.25; Y=YV; wv=np.interp(Y,[180,400,470,656],[92,62,24,34]); q=X/np.maximum(wv,1); folds=np.sin(q*22+.6*np.sin(Y/60))*7+np.sin(q*47+Y/80)*2.4; n=normals(puff(s,16,2)*.6+folds*3.1,.42); L=np.clip(n@np.array([.35 if not flip else -.35,-.45,.82]),0,1); fab=1+.10*noise(W,H,3,2,40); c=hexc('#5a0f24')*(.10+1.05*L**2.1)[...,None]*fab[...,None]+(sm(.86,.99,L)*.42)[...,None]*hexc('#ff9a8a'); sh=blur(s,16); im[...,:3]*=(1-.5*np.clip(sh-s,0,1))[...,None]; over(im,np.dstack([c,s]))
    t=M('<path d="M-4 462Q14 476 32 464L34 474Q14 488-4 474Z"/>'); t=t[:,::-1] if flip else t; over(im,metal(t,8,k=1.2,bump=np.sin(xx/2.2)*1.2))
curtain(0); curtain(1)
pel=M('<path d="M-10 176H410V214Q376 256 342 214Q308 256 274 214Q237 262 200 214Q163 262 126 214Q92 256 58 214Q24 256-10 214Z"/>'); X=xx/2.25; sw=np.abs(((X+10)/68)%1-.5); fo=np.sin((YV-214+sw*70)*.42)*6; n=normals(puff(pel,20,2)*.7+fo*2.6,.42); L=np.clip(n@np.array([-.2,-.55,.81]),0,1); c=hexc('#64122a')*(.12+1.0*L**2)[...,None]+(sm(.87,.99,L)*.36)[...,None]*hexc('#ff9a8a'); sh=blur(np.roll(pel,16,0),14); im[...,:3]*=(1-.5*np.clip(sh-pel,0,1))[...,None]; over(im,np.dstack([c,pel])); fr=np.clip(np.roll(pel,11,0)-pel,0,1)*(yy>690); over(im,metal(fr,6,k=1.2,bump=np.sin(xx*1.1)*1.6,gain=.95))
im[:,:,:3]*=np.interp(yy,[0,470,640,1845],[.13,.30,.85,1.08])[...,None]
g=np.exp(-(((xx-450)/420)**2+((yy-980)/420)**2)); im[...,:3]+= (g*.10)[...,None]*hexc('#ffd9a0'); im[...,:3]*=(1-.42*sm(.62,1.25,np.hypot((xx-450)/520,(yy-1050)/900)))[...,None]
save(im[...,:3],O+'hall.webp',(800,1640),74,.008)
# the chandelier
W,H=1100,900; c=blank(W,H); vb='0 0 440 360'; M=lambda s:mask(s,vb,W,H); yy,xx=np.mgrid[0:H,0:W]; r=np.random.default_rng(6)
def crystal(x,y,w,h):  # a cut drop, lit from its own light
    q=max(3,int(w)); p=max(4,int(h)); Y,X=np.mgrid[-p:p+1,-q:q+1].astype(float); X/=q; Y/=p; ww=np.where(Y<-.25,(Y+1)/.75,(1-Y)/1.25); mm=sm(1.03,.9,np.abs(X)/np.maximum(ww,.02)); fac=(np.floor((X/np.maximum(ww,.05)+1)*1.5)+3*(Y>-.25)).astype(int)%6; b=np.array([.5,.95,.36,.78,.28,.62])[fac]*(.72+.5*r.random()); co=ramp(b,[(0,'#27356e'),(.4,'#8fa6dc'),(.72,'#fff0cc'),(1,'#ffffff')]); over(c,np.dstack([co,mm*.94]),int(x)-q,int(y)-p)
S=2.5
over(c,metal(M('<path d="M217 0h6v70h-6Z"/>'),7,k=1.3))
for (cy,rx,ry,t) in [(78,44,8,13),(132,176,22,15),(222,112,15,12)]: # back rims
    over(c,metal(np.clip(M(f'<ellipse cx="220" cy="{cy}" rx="{rx}" ry="{ry}"/>')-M(f'<ellipse cx="220" cy="{cy+2}" rx="{rx-5}" ry="{ry-3}"/>'),0,1),6,gain=.55))
def curtain(cy,rx,ry,n,l0,l1,front=1):
    for i in range(n):
        a=np.pi*(i+.5)/n; X=220+np.cos(a)*rx; Y=cy+(np.sin(a)*ry if front else -np.sin(a)*ry*.4); k=int(l0+(l1-l0)*np.sin(a))
        for j in range(k): crystal(X*S,(Y+9+j*9.2)*S,8.6+1.6*np.sin(a),12.5)
curtain(78,42,7,13,1,3); 
for i in range(26): # strings from the crown to the wide ring
    a=np.pi*(i+.5)/26; 
    for j in range(15): t=(j+.5)/15; X=220+np.cos(a)*(40+(172-40)*t); Y=84+np.sin(a)*(7+14*t)+ (132-84)*t+26*np.sin(np.pi*t)*(.55); crystal(X*S,Y*S,4.6,5.6)
curtain(132,172,21,52,2,4); 
over(c,metal(np.clip(M('<path d="M44 132A176 22 0 0 0 396 132V144A176 24 0 0 1 44 144Z"/>'),0,1),9,k=1.25,bump=np.sin(xx/6.3)*1.1)); over(c,metal(M('<path d="M176 78A44 8 0 0 0 264 78V90A44 9 0 0 1 176 90Z"/>'),8,k=1.25))

for i in range(20):
    a=np.pi*(i+.5)/20
    for j in range(8): t=(j+.5)/8; crystal((220+np.cos(a)*(150+(110-150)*t))*S,(150+np.sin(a)*20+(222-152)*t+7*np.sin(np.pi*t))*S,4.8,6)
curtain(222,108,14,34,3,6)
for i in range(12):
    a=np.pi*(i+.5)/12
    for j in range(9): t=(j+.5)/9; crystal((220+np.cos(a)*90*(1-t))*S,(262+np.sin(a)*10*(1-t)+46*t)*S,4.8,6); over(c,metal(M('<path d="M108 222A112 15 0 0 0 332 222V232A112 17 0 0 1 108 232Z"/>'),8,k=1.25,bump=np.sin(xx/6.3)*1.1)); crystal(220*S,318*S,17,30); 
cn=c.copy()
pts=[]
for i in range(11):
    a=np.pi*(i+.5)/11; X=220+np.cos(a)*182; Y=134+np.sin(a)*24; arm=M(f'<path d="M{X-3.6} {Y-28}h7.200v26h-7.200Z"/>'); y0,y1,x0,x1=int((Y-34)*S),int((Y+8)*S),int((X-14)*S),int((X+14)*S); sub=arm[y0:y1,x0:x1]; over(c,cloth(sub,8,'#f6ead0',k=1),x0,y0); cp=M(f'<path d="M{X-8} {Y-3}h16l-4 8h-8Z"/>')[y0:y1,x0:x1]; over(c,metal(cp,6),x0,y0); pts.append((int(X*S),int((Y-37)*S)))
save(np.dstack([c[...,:3]*.82,c[...,3]]),O+'jhoomar-off.webp',(760,622),80)
for (X,Y) in pts:
    q=26; b,a=np.mgrid[-q:q,-14:14].astype(float); f=np.clip(1-np.hypot(a/(6.5*np.clip((b+q)/q,.05,1.0)*np.clip((q-b)/14,.0,1)+.6),b/q*.7),0,1); co=ramp(f**.6,[(0,'#ff8a1e'),(.5,'#ffd060'),(1,'#fffdf0')]); over(c,np.dstack([co,sm(0,.28,f)]),X-14,Y-q)
L=np.zeros((H,W,3))
for (X,Y) in pts: add(L,glow(120,'#ffc36a',2.6)*.55,X-120,Y-120)
a=c[...,3:4]; c[...,:3]=c[...,:3]*(1+L*1.25)+L*.30*a; ha=L.max(-1)*.75; out=blank(W,H); out[...,:3]=hexc('#ffcf86'); out[...,3]=np.clip(ha,0,.8); over(out,c)
r=np.random.default_rng(3)
for i in range(46):
    X,Y=int(r.normal(550,230)),int(r.uniform(250,760)); 
    if 0<X<W and 0<Y<H and c[Y,X,3]>.6: q=int(r.integers(9,26)); b,a_=np.mgrid[-q:q+1,-q:q+1]/q; s=np.clip(np.exp(-np.abs(a_)*26)*np.clip(1-np.abs(b),0,1)**2+np.exp(-np.abs(b)*26)*np.clip(1-np.abs(a_),0,1)**2,0,1); over(out,np.dstack([np.ones(s.shape+(3,)),s]),X-q,Y-q)
save(out,O+'jhoomar.webp',(760,622),80)
