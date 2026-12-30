from lib import *
O='/tmp/lit/'
K=lambda *c:list(zip(np.linspace(0,1,len(c)),[q if len(q)==7 else '#'+''.join(z*2 for z in q[1:]) for q in c]))
MUS=K('#2a1602','#7a4a08','#d9961c','#ffd268','#fff6d0')
def M_(vb,W,H): return lambda s,st=0:mask(s,vb,W,H,st)
def drop(c,m,dx,dy,s,op): sh=blur(np.roll(m,(dy,dx),(0,1)),s)*op; c[...,:3]*=(1-sh*(c[...,3]>0))[...,None]
# wall
W,H=720,1440; yy,xx=np.mgrid[0:H,0:W].astype(float); u=((xx/90)%1-.5); v=(((yy+45*np.floor(xx/90)%2*1.)/120)%1-.5); 
leaf=np.zeros((H,W)); cell=mask('<path d="M30 6Q42 18 30 34Q18 18 30 6ZM30 34V54M30 46Q14 46 10 32Q26 32 30 46ZM30 46Q46 46 50 32Q34 32 30 46Z"/>','0 0 60 60',120,120); 
for i in range(-1,7):
    for j in range(-1,13): x0,y0=i*120+(j%2)*60,j*96; X=slice(max(0,x0),min(W,x0+120)); Y=slice(max(0,y0),min(H,y0+120)); leaf[Y,X]=np.maximum(leaf[Y,X],cell[Y.start-y0:Y.stop-y0,X.start-x0:X.stop-x0]) if X.stop>X.start and Y.stop>Y.start else 0
c=np.ones((H,W,3))*hexc('#0f4f52'); c=c*(1-leaf[...,None]*.42)+hexc('#d9b45e')*leaf[...,None]*.42; c*=(1+.05*noise(W,H,3,2,4))[...,None]
g=np.exp(-(((xx-360)/330)**2+((yy-560)/430)**2)); c*=(.34+.95*g)[...,None]*np.array([1.08,1,.9]); 
sk=1130; m=yy>sk; b=np.interp(yy,[sk,sk+8,sk+16,sk+80,sk+88,sk+94],[1.3,.8,.55,.5,.9,.2]); c=np.where(m[...,None],hexc('#0a3a3c')*b[...,None]*(.6+.6*g[sk-200:sk-199].repeat(H,0))[...,None],c)
fl=yy>sk+94; pl=noise(W,H,2,1,5); wd=ramp(.4+.12*np.sin(yy*.16+3*noise(W,H,90,2,6))+.03*pl,K('#1c0d06','#5a3218','#9a6232','#d9a060')); c=np.where(fl[...,None],wd*(np.exp(-(((xx-360)/400)**2+((yy-1240)/190)**2))*.95+.15)[...,None],c); save(c,O+'deewar.webp',(600,1200),66,.006)
# sofa
W,H=1128,600; M=M_('0 0 376 200',W,H); s=blank(W,H); tex=(1+.10*noise(W,H,2,2,9)+.08*noise(W,H,40,2,3))[...,None]
def vel(m,R,k=.9): 
    n=normals(puff(m,R,2),k); L=np.clip(n@(np.array([-.35,-.7,.62])/1.0),0,1); f=1-n[...,2]; c=ramp(.10+.52*L+.32*sm(.35,.95,f)*np.clip(-n[...,1]+.4,0,1),MUS)*tex; return np.dstack([c,m])
back=M('<path d="M26 150V52Q26 18 62 16Q188 2 314 16Q350 18 350 52V150Z"/>'); over(s,vel(back,60))
for x0 in (44,140,236): p=M(f'<rect x="{x0}" y="30" width="95" height="96" rx="20"/>'); drop(s,p,0,8,12,.4); over(s,vel(p,46)); 
for bx,by in [(91,72),(188,72),(284,72)]:
    q=np.hypot(xx[:H,:1]*0+np.mgrid[0:H,0:W][1]/3-bx,np.mgrid[0:H,0:W][0]/3-by); s[...,:3]*=(1-.55*np.exp(-(q/9)**2))[...,None]; over(s,metal(M(f'<circle cx="{bx}" cy="{by}" r="4.500"/>'),12,GOLD,gain=.9))
for x0 in (40,188): p=M(f'<rect x="{x0}" y="108" width="148" height="42" rx="15"/>'); drop(s,p,0,-10,10,.5); over(s,vel(p,40))
fr=M('<path d="M30 144H346V176H30Z"/>'); drop(s,fr,0,-6,8,.5); over(s,vel(fr,16))
for x0 in (4,322): p=M(f'<path d="M{x0} 178V96Q{x0} 70 {x0+25} 70Q{x0+50} 70 {x0+50} 96V178Z"/>'); drop(s,p,0,2,14,.5); over(s,vel(p,60))
for x0 in (24,340): over(s,metal(M(f'<path d="M{x0} 178H{x0+13}L{x0+9} 198H{x0+4}Z"/>'),12,K('#120804','#5a3218','#b87840','#ffe0b0')))
save(s,O+'sofa.webp',(900,479),82)
# hats
for k,(a,b_) in enumerate([('#e8412e','#fff0d8'),('#1f8a86','#ffd268'),('#8a3a9a','#ffb0c8')]):
    W,H=300,390; M=M_('0 0 100 130',W,H); h_=blank(W,H); con=M('<path d="M50 20L88 118Q50 132 12 118Z"/>'); y,x=np.mgrid[0:H,0:W]; t=(y/3-20)/100; w=np.clip(t*38,.5,99); nx=np.clip((x/3-50)/w,-1,1); n=np.stack([nx,-.35*np.ones_like(nx),np.sqrt(np.clip(1-nx**2,0,1))+.05],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); br=studio(n); st=np.sin((y/3*.9+nx*14)*.34)>0; stb=blur(st.astype(float),1.2)[...,None]; col=hexc(a)*(1-stb)+hexc(b_)*stb; c=col*(.25+1.05*br)[...,None]+(np.clip(br-.75,0,1)*.9)[...,None]; over(h_,np.dstack([c,con])); 
    r=np.random.default_rng(k); pm=np.zeros((H,W)); 
    for i in range(130): an=r.uniform(0,6.28); L=r.uniform(26,44); 
    pom=sm(1,.82,np.hypot(x-150,y-52)/(44+5*np.sin(np.arctan2(y-52,x-150)*37)+4*np.sin(np.arctan2(y-52,x-150)*61))); over(h_,cloth(pom,40,b_,k=.9,tex=(1+.28*noise(W,H,3,2,k+3))[...,None])); el=M('<path d="M12 118Q50 132 88 118"/>',3.5); over(h_,metal(el,6,GOLD)); save(h_,O+f'topi{k}.webp',(220,286),82)
# balloons
for k,a in enumerate(['#ff4a3a','#ffc23a','#2aa8a0']):
    W,H=360,460; M=M_('0 0 120 153',W,H); b=blank(W,H); m=M('<path d="M60 4C94 4 114 30 114 60C114 96 82 124 60 130C38 124 6 96 6 60C6 30 26 4 60 4Z"/>'); over(b,metal(M('<path d="M60 126L51 142Q60 147 69 142Z"/>'),14,K('#1a0404',a,'#ffffff'),gain=.7)); y,x=np.mgrid[0:H,0:W]; X,Y=(x/3-60)/55,(y/3-62)/62; z=np.sqrt(np.clip(1-X**2-Y**2,0,1)); L=np.clip(X*-.42+Y*-.62+z*.66,0,1); base=hexc(a); c=base*(.24+.92*L)[...,None]+base*(.35*sm(.55,1,np.hypot(X,Y))*sm(-.2,.9,Y))[...,None]; w=sm(.16,.10,np.abs(X+.42+Y*.12))*sm(.30,.24,np.abs(Y+.42)); c+=(w*.62)[...,None]; c+=(np.exp(-(((X-.5)/.10)**2+((Y-.42)/.2)**2))*.25)[...,None]; over(b,np.dstack([c,m*.97])); save(b,O+f'gubbara{k}.webp',(240,307),82)
