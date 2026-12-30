from lib import *
O='/tmp/lit/'; PB='public/assets/nyotly-birthday/21-outfits/'
# his gown and his tuxedo, waltzing with nobody in them
g=load(PB+'gown-maroon.webp'); h,w=g.shape[:2]; G=np.zeros((h,300,4)); G[:,:w]=g; cx=146.5
for X in range(236,300):
    s=int(round(2*cx-X)); s=min(max(s,0),w-1); t=sm(236,256,X); G[:,X]=G[:,X]*(1-t)+g[:,s]*t
t_=load(PB+'tuxedo-navy.webp')
up=lambda a,k: np.clip(np.dstack([nd.zoom(a[...,i]*(a[...,3] if i<3 else 1),k,order=3) for i in range(4)]),0,1)
def pre(a,k): b=up(a,k); b[...,:3]/=np.maximum(b[...,3:4],1e-3); return np.clip(b,0,1)
def rot(a,d): im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'),'RGBA').rotate(d,resample=Image.BICUBIC,expand=True); return np.asarray(im,float)/255
G2=pre(G,2.05); T2=pre(t_,2.0); G2[...,:3]=np.clip(G2[...,:3]*1.22+.02,0,1); T2[...,:3]=np.clip(T2[...,:3]*1.25*np.array([.92,1.0,1.18]),0,1)
W,H=900,1120; c=blank(W,H); y,x=np.mgrid[0:H,0:W]
over(c,rot(T2,4),92,36); sh=np.zeros((H,W)); 
gg=rot(G2,-5); mk=np.zeros((H,W)); mk[70:70+gg.shape[0],262:262+min(gg.shape[1],W-262)]=gg[:,:W-262,3][:H-70]; c[...,:3]*=(1-.55*blur(np.roll(mk,-14,1),12))[...,None]; over(c,gg,262,70)
L=np.exp(-(((x-460)/420)**2+((y-60)/420)**2)); c[...,:3]=np.clip(c[...,:3]*(.62+.72*L[...,None]*hexc('#ffe9c4')),0,1)
# rim from the tall window behind
a=c[...,3]; r=np.clip(a-blur(np.roll(a,(5,-7),(0,1)),3),0,1)*(a>.5); c[...,:3]+=r[...,None]*hexc('#bcd0ff')*.5
base=int(np.where(a.max(1)>.5)[0].max())+1; Rf=c[:base][::-1].copy(); hR=H-base+0; Rf=nd.gaussian_filter(Rf,(3,2,0))[:hR]; Rf[...,3]*=np.linspace(.42,0,hR)[:,None]; o=blank(W,H); over(o,Rf,0,base-6); over(o,c); save(o,O+'joda.webp',(720,896),82)
# five instruments with nobody holding them
W,H=560,800; vb='0 0 140 200'; WOOD=[(0,'#180702'),(.3,'#6a2a10'),(.55,'#b85c22'),(.8,'#f0a85a'),(1,'#fff0d0')]; EB=[(0,'#050304'),(.4,'#1c1416'),(.7,'#5a4a4c'),(1,'#e8dcd8')]; yy,xx=np.mgrid[0:H,0:W]
def fig(i):
    c=blank(W,H); M=lambda s,st=0:mask(s,vb,W,H,st); m=lambda p,R,st=0,s=GOLD,**k: over(c,metal(M(p,st),R*4,s,**k)); gr=np.sin(xx/2.3+2*np.sin(yy/60))*.25
    def fiddle(cx,y0,k):
        T=f'<g transform="translate({cx} {y0}) scale({k})">'; body='<path d="M0 0Q26-1 27 20Q27 32 18 38Q14 44 20 51Q34 60 33 80Q32 104 0 105Q-32 104-33 80Q-34 60-20 51Q-14 44-18 38Q-27 32-27 20Q-26-1 0 0Z"/>'
        m(T+'<path d="M-4.500-62H4.500V8H-4.500Z"/></g>',3,0,EB,k=1.2); m(T+'<path d="M-6-62Q-8-78 0-80Q9-80 8-72Q7-67 2-69"/></g>',3,5*k,WOOD,k=1.2); m(T+''.join(f'<path d="M{s*5}{-56-q*9}H{s*15}"/>' for q in range(2) for s in (-1,1))+'</g>',1.5,3.4*k,EB)
        m(T+body+'</g>',12*k,0,WOOD,k=.95,bump=gr); m(T+body+'</g>',1,1.5*k,[(0,'#2a0f04'),(1,'#e8a860')]); m(T+'<path d="M-13 44Q-17 52-13 60Q-9 68-14 74M13 44Q17 52 13 60Q9 68 14 74"/></g>',1,2*k,EB); m(T+'<path d="M-3 4H3L6 40H-6Z"/><path d="M-6 80H6L4 102H-4Z"/></g>',2,0,EB); m(T+'<path d="M-9 62H9V66H-9Z"/></g>',1.2,0,WOOD); m(T+'<path d="M-3-62L-4.500 82M-1-62L-1.500 82M1-62L1.500 82M3-62L4.500 82"/></g>',.5,.8*k,SILVER)
        m(T+'<path d="M-46 84L46 34"/></g>',1.2,2.6*k,WOOD); m(T+'<path d="M-44 88L46 39"/></g>',.6,1.2*k,SILVER); m(T+'<path d="M-49 82h8v9h-8Z"/></g>',1.5,0,EB)
    if i==0: fiddle(70,92,.92)
    if i==1: fiddle(70,84,1.02); m('<path d="M70 190V199"/>',1.2,2.4)
    if i==2:
        m('<path d="M26 96H108Q114 96 114 104V118Q114 126 106 126H48Q40 126 40 118V108Q40 102 48 102H62"/>',2.6,6,k=1.3); m('<path d="M4 98Q14 97 26 96" />',2.4,5,k=1.3); m('<path d="M2 92Q6 98 2 104" />',1.5,4); m('<path d="M100 92Q118 88 134 60Q142 98 134 136Q118 106 100 100Z"/>',9,0,k=1.2); m('<ellipse cx="134.500" cy="98" rx="5" ry="37"/>',3,0,k=1.4); m(''.join(f'<path d="M{q} 84h9v54h-9Z"/>' for q in (60,72,84)),3.6,0,k=1.2); m(''.join(f'<path d="M{q+4.500} 84V74"/>' for q in (60,72,84)),1.2,2.6); m(''.join(f'<ellipse cx="{q+4.500}" cy="73" rx="5" ry="2.400"/>' for q in (60,72,84)),2,0,SILVER); m('<path d="M70 138V188M50 196Q70 180 90 196"/>',1.6,3.6,EB)
    if i==3: m('<path d="M40 182L22 48Q18 22 40 28Q70 44 104 18Q122 8 118 34L58 182"/>',4,9,k=1.1,bump=np.sin(yy/7)*.7); m('<path d="M34 176H66L74 192H26Z"/>',7,0,k=1.1); m(''.join(f'<path d="M{34+q*6.200} {40-(q-4)*(q-4)*.0+ (3 if q<6 else 3-(q-6)*3.4)}V{176-q*11.600}"/>' for q in range(13)),.5,.9,SILVER); m('<circle cx="116" cy="20" r="7"/><circle cx="26" cy="32" r="6"/>',5,0,k=1.2)
    if i==4: m('<path d="M12 104H128Q130 168 70 172T12 104Z"/>',22,0,[(0,'#1c0802'),(.3,'#7a3212'),(.55,'#c8702c'),(.8,'#ffc88a'),(1,'#fff4e0')],k=.95); m('<path d="M30 160L20 196M110 160L120 196M70 170V196"/>',2.4,5,EB); m('<ellipse cx="70" cy="104" rx="60" ry="15"/>',5,0,k=1.2); over(c,cloth(M('<ellipse cx="70" cy="102.500" rx="54" ry="11.500"/>'),200,'#f4e8ce',amb=.75)); m(''.join(f'<path d="M{70+58*np.cos(a)-2} {104+14*np.sin(a)}h4v12h-4Z"/>' for a in np.linspace(.2,2.94,7)),2,0); m('<path d="M22 44L56 96M118 40L82 97"/>',1.4,3,WOOD); over(c,cloth(M('<circle cx="57" cy="97" r="7.500"/><circle cx="81" cy="98" r="7.500"/>'),28,'#fbf4e4',k=.9,amb=.45))
    save(c,O+f'saaz{i}.webp',(336,480),82)
for i in range(5): fig(i)
# one coupe, full
W,H=360,420; y,x=np.mgrid[0:H,0:W]; X=(x-180)/170.
c=blank(W,H); r=np.interp(np.arange(H),[0,20,60,110,150,176,190,205],[164,166,160,138,96,44,12,6]); r[205:]=np.interp(np.arange(205,H),[205,330,372,392,404,420],[6,5,12,60,104,106]); r=nd.gaussian_filter1d(r,4,mode='nearest'); u=(x-180)/r[:,None]; m=sm(1.01,.985,np.abs(u))*(y>12)*(y<408); e=sm(.72,1,np.abs(u)); co=np.ones((H,W,3))*hexc('#e8f0ff'); al=(.10+.62*e**2+.5*sm(.06,.02,np.abs(u+.62))*(y<170)+.35*sm(.05,.015,np.abs(u-.5))*(y<150)+.55*(y>200)*sm(.5,.1,np.abs(u+.2)))*m
liq=m*(y>52)*(y<182)*sm(1,.95,np.abs(u)); b=np.random.default_rng(2); lc=ramp(.42+.34*np.sin(u*2.2+1.1)+.22*sm(110,52,y),[(0,'#7a4a0c'),(.4,'#e0a63a'),(.75,'#ffe08a'),(1,'#fffbe0')]); bub=np.zeros((H,W))
for i in range(90): bub[int(b.integers(62,170)),int(180+(b.random()-.5)*230)]=b.random()*9
lc=lc+(blur(bub,1.3))[...,None]; over(c,np.dstack([np.clip(lc,0,1),liq*.93])); over(c,np.dstack([co,np.clip(al,0,1)]))
for (cy,ry,op) in [(18,13,.95),(56,11,.6)]:
    q=np.abs(np.hypot((x-180)/(165-(cy>40)*7),(y-cy)/ry)-1)*ry; over(c,np.dstack([np.ones((H,W,3)),sm(2.6,.8,q)*op]))
q=sm(1,.96,np.hypot((x-180)/156,(y-56)/10.)); over(c,np.dstack([np.ones((H,W,3))*hexc('#fff0b8'),q*.55])); q=np.abs(np.hypot((x-180)/105,(y-404)/10)-1)*10; over(c,np.dstack([np.ones((H,W,3)),sm(2.6,.8,q)*.8])); save(c,O+'coupe.webp',(240,280),84)
# powder compact lid: fluted sunburst; and a cloakroom disc
S=760; y,x=np.mgrid[0:S,0:S]; X,Y=(x-S/2)/(S/2-4),(y-S/2)/(S/2-4); R=np.hypot(X,Y); A=np.arctan2(Y,X); m=sm(1.003,.995,R); tilt=np.cos(A*18)*.55*sm(.14,.3,R)*sm(.90,.86,R); nx=-np.sin(A)*tilt; ny=np.cos(A)*tilt; rim=((R-.95)/.05).clip(-1,1)*(R>.90); btn=(R/.15).clip(0,1)*(R<.15); nx+=X/np.maximum(R,.01)*(rim*.8+btn*.8); ny+=Y/np.maximum(R,.01)*(rim*.8+btn*.8); n=np.stack([nx,ny,np.ones_like(X)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); c=ramp(studio(n)*.86+.18+.12*(1-R),GOLD); c*=(1-.45*sm(.03,0,np.abs(R-.895))-.45*sm(.02,0,np.abs(R-.155)))[...,None]; save(np.dstack([c,m]),O+'dhakkan.webp',(520,520),82)
br=np.sin(R*S*1.1)*.05; n=np.stack([X*.22+X/np.maximum(R,.01)*(((R-.93)/.07).clip(-1,1)*(R>.86)*.8+br),Y*.22+Y/np.maximum(R,.01)*(((R-.93)/.07).clip(-1,1)*(R>.86)*.8+br),np.ones_like(X)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); hole=np.hypot(X,Y+.72); c=ramp(studio(n)*.7+.3,GOLD)*(1-.4*sm(.17,.11,hole))[...,None]; save(np.dstack([c,m*sm(.105,.12,hole)]),O+'disc.webp',(260,260),82)
