from lib import *
import sys
from scipy.interpolate import PchipInterpolator as pchip
O='/tmp/lit/'
K=lambda *c:list(zip(np.linspace(0,1,len(c)),[q if len(q)==7 else '#'+''.join(z*2 for z in q[1:]) for q in c]))
def M_(vb,W,H): return lambda s,st=0:mask(s,vb,W,H,st)
def drop(c,m,dx,dy,s,op): sh=blur(np.roll(m,(dy,dx),(0,1)),s)*op; c[...,:3]*=(1-np.clip(sh,0,1))[...,None]
def lit(m,R,cols,k=.8,g=.0,sd=1,sp=.2,lo=.12,hi=.62):
    n=normals(puff(m,R,1.4),k); L=np.clip(n@(np.array([-.42,-.62,.66])),0,1); s=np.clip(n@(np.array([-.2,-.34,.92])),0,1)**50; H,W=m.shape; c=ramp(lo+hi*L**1.3,cols)
    if g: c*=(1+g*noise(W,H,3,2,sd))[...,None]
    return np.dstack([c+s[...,None]*sp,m])
def rot(a,d): im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'),'RGBA').rotate(d,resample=Image.BICUBIC,expand=False); return np.asarray(im,float)/255
def bagh():
    W,H=720,1440; r=np.random.default_rng(5); y,x=np.mgrid[0:H,0:W].astype(float); c=ramp(y/H,[(0,'#dff2e4'),(.28,'#a8d49a'),(.5,'#4f9a58'),(.63,'#2f7a40'),(.66,'#7ab84e'),(.8,'#58a03c'),(1,'#2c6b2a')])
    for i in range(210):
        px,py=int(r.uniform(-40,W)),int(r.uniform(0,900)); R=int(r.uniform(22,78)); col=['#f4fff0','#bfe6a0','#7cc070','#fff4c0','#e4ccff','#ffd8e8','#4a9a58'][r.integers(7)]; yy,xx=np.mgrid[-R:R,-R:R]/R; d=np.hypot(xx,yy); g=(sm(1,.92,d)*(.55+.45*sm(.6,.95,d)))*r.uniform(.08,.30); y0,x0=py-R,px-R; Y=slice(max(0,y0),min(H,y0+2*R)); X=slice(max(0,x0),min(W,x0+2*R)); q=g[Y.start-y0:Y.stop-y0,X.start-x0:X.stop-x0][...,None]; c[Y,X]=c[Y,X]*(1-q)+hexc(col)*q
    m=y>930; t=(y-930)/510; bl=noise(W,H,2,3,3); st=np.sin((x-360)/(18+90*np.clip(t,0,1))*1.0)*.5+.5; lawn=ramp(np.clip(.34+.22*bl+.20*(st>.5)+.25*np.exp(-(((x-360)/300)**2+((t-.35)/.3)**2)),0,1),K('#123a12','#2f7a2a','#7cc23e','#dcf08a')); e=sm(925,960,y)[...,None]; c=c*(1-e)+lawn*e; s=np.exp(-(((x-180)/420)**2+((y-160)/420)**2)); c=c+(s*.28)[...,None]*hexc('#fff6c8'); save(c,O+'bagh.webp',(600,1200),68)
def phool():
    def fl(f,n,L,w,cols,cen,rings=1,S=480,tip='round'):
        g=blank(S,S); M=M_('0 0 200 200',S,S)
        for k in range(rings):
            sc=1-.27*k
            for i in range(n):
                a=i*360/n+(180/n)*(k%2)+3*np.sin(i*2.3+k); l=L*sc; ww=w*sc; p=(f'M0 0C{-ww} {-l*.35} {-ww} {-l*.96} 0 {-l}C{ww} {-l*.96} {ww} {-l*.35} 0 0Z' if tip=='round' else f'M0 0C{-ww} {-l*.4} {-ww*1.1} {-l*.9} {-ww*.36} {-l}L0 {-l*.92}L{ww*.36} {-l}C{ww*1.1} {-l*.9} {ww} {-l*.4} 0 0Z'); q=f'<path transform="translate(100 100) rotate({a:.1f})" d="{p}"/>'; m=M(q); drop(g,m,3,5,6,.32); pe=lit(m,22,cols,.8,sp=.10,lo=.16,hi=.66); y,x=np.mgrid[0:S,0:S]; R=np.hypot(x-S/2,y-S/2)/(S/2); pe[...,:3]*=(.62+.44*sm(.05,.6,R))[...,None]; A=np.arctan2(y-S/2,x-S/2); pe[...,:3]*=(1+.05*np.sin((A*180/np.pi-a)*1.7))[...,None]; over(g,pe)
        d=M('<circle cx="100" cy="100" r="%d"/>'%cen[0]); drop(g,d,2,4,6,.4); a=lit(d,40,cen[1],1,sp=.1); r=np.random.default_rng(3); bu=blur(r.standard_normal((S,S)),2.4); bu/=bu.std(); a[...,:3]*=(1+.24*bu)[...,None]; over(g,a); save(g,O+f'{f}.webp',(300,300),82)
    fl('phool-a',9,92,30,K('#5a0e4a','#c8408a','#ff8ac0','#ffd8ea','#fff'),(17,K('#6a3a04','#d8901a','#ffd84a','#fff6b0')),1,tip='cut'); fl('phool-b',15,94,13,K('#8a94a8','#d8dee8','#ffffff','#ffffff'),(23,K('#7a4a04','#e0a01a','#ffe04a','#fffac0')),2); fl('phool-c',14,92,17,K('#6a1a04','#d85a1a','#ff9a4a','#ffd8a0','#fff4e0'),(10,K('#6a1a04','#d85a1a','#ffb04a','#ffe0b0')),4)
    # a hanging wisteria
    W,H=300,900; g=blank(W,H); r=np.random.default_rng(9); M=M_('0 0 100 300',W,H); LF=K('#0a2a10','#1e5a2a','#5aa84a','#c8ec9a','#fff')
    for a_,x,y in [(-62,50,6),(58,50,6),(-30,46,10),(34,54,8)]: over(g,lit(M(f'<path transform="translate({x} {y}) rotate({a_-0})" d="M0 0Q-13 26 0 60Q13 26 0 0Z"/>'),16,LF))
    over(g,lit(M('<path d="M50 0Q53 150 50 286"/>',2.4),4,LF)); pts=[]
    for i in range(150): t=(i/150)**.9; pts.append((t,r.uniform(-1,1)))
    pal=[K('#2a1458','#5a34a8','#9a74e0','#d8c4ff','#fff'),K('#3a1e6a','#7a4ec8','#bf9bf0','#ecdcff','#fff'),K('#4a2a7a','#9a78d8','#dcc8ff','#ffffff','#fff')]
    for t,u in sorted(pts,key=lambda q:-q[0]):
        w=(34*np.sin(np.pi*min(1,.16+t*.0+.84*(1-t)**.75)))*1.0+3; x=50+u*w; y=34+t*250; s=1.25-.75*t; k=0 if t>.72 else (1 if r.random()<.6 else 2); an=u*46+r.uniform(-14,14); m=M(f'<path transform="translate({x:.1f} {y:.1f}) rotate({an:.0f}) scale({s:.2f})" d="M0-7C-9-9-11 2-3 7Q0 10 3 7C11 2 9-9 0-7Z"/>'); drop(g,m,1,4,4,.24); over(g,lit(m,9,pal[k],1,sp=.12)); 
    save(g,O+'lata.webp',(180,540),82)
def glass_():
    LEM=K('#c88a10','#f0c030','#ffe478','#fffad0')
    def ves(prof,W,H,liq0,liqcol,f,out,base=6,extra=None):   # prof(y)->half width in px ; two pictures: glass alone, drink alone
        y,x=np.mgrid[0:H,0:W].astype(float); from_=np.arange(H); w=np.where((from_>=prof[0][0])&(from_<=prof[-1][0]),pchip([p[0] for p in prof],[p[1] for p in prof])(np.clip(from_,prof[0][0],prof[-1][0])),0)[:,None]; cx=W/2; nx=np.clip((x-cx)/np.maximum(w,1),-1.2,1.2); m=np.clip(w-np.abs(x-cx)+.5,0,1)*(w>1); an=np.abs(nx); wall=sm(.86,.97,an); a=m*(.06+.55*wall**2+.30*sm(.985,1,an)); c=np.ones((H,W,3))*hexc('#f2fbf4'); c=c*(1-.55*(sm(.80,.90,an)*sm(1.0,.93,an)))[...,None]
        s=sm(.09,.05,np.abs(nx+.62))*.72+sm(.03,.01,np.abs(nx+.42))*.4+sm(.05,.02,np.abs(nx-.7))*.42; a=np.maximum(a,s*m*.9); c=c*(1-s[...,None])+s[...,None]
        b=(y>prof[-1][0]-base)&(y<=prof[-1][0]); bb=b*m; a=np.maximum(a,bb*.72); c=np.where((bb>0)[...,None],ramp(.45+.5*np.abs(np.sin(nx*5+y*.05)),K('#7a9a88','#d8ece0','#ffffff')),c); rim=np.exp(-(((x-cx)/np.maximum(w[int(prof[0][0])+2],1))**2+((y-prof[0][0]-9)/9)**2-1)**2/.05)*(np.abs(x-cx)<w[int(prof[0][0])+2]+3); a=np.maximum(a,rim*.85); c=np.where((rim>.3)[...,None],1.,c); g=np.dstack([c,np.clip(a,0,1)]); save(g,O+f+'.webp',out,84)
        l=blank(W,H); ml=m*(y>liq0)*(y<prof[-1][0]-base)*(an<.95); v=.62-.30*an**3+.22*np.exp(-((nx+.3)/.35)**2)+.16*sm(liq0+90,liq0,y); col=ramp(v,liqcol); over(l,np.dstack([col,np.clip(ml,0,1)*.93])); 
        if extra: extra(l,ml,x,y,cx)
        el=np.clip(1.4-((x-cx)/np.maximum(w[int(liq0)+8]*.95,1))**2-((y-liq0-4)/13)**2,0,1); el=np.clip((el-.4)*3,0,1); over(l,np.dstack([np.ones((H,W,3))*hexc('#fff8c4'),el*.95])); save(l,O+f+'-ras.webp',out,82)
    def slice_(l,cx,cy,R,rot_=0,ey=1.,al=.92):
        S=int(R*2+8); y,x=np.mgrid[0:S,0:S]; X,Y=(x-S/2)/R,(y-S/2)/(R*ey); d=np.hypot(X,Y); A=np.arctan2(Y,X)+rot_; seg=np.abs(((A/(2*np.pi/9))%1)-.5)*2; pulp=sm(.80,.76,d)*sm(.10,.16,d)*sm(.985,.93,seg*(.55+.45*d)+ .0); c=np.ones((S,S,3))*hexc('#fff6c0'); p=ramp(.5+.2*np.sin(d*30+seg*3)+.18*noise(S,S,2,2,4),K('#e8b010','#ffd838','#fff39a')); c=c*(1-pulp[...,None])+p*pulp[...,None]; rind=sm(.90,.94,d); c=c*(1-rind[...,None])+hexc('#f8c81a')*rind[...,None]; over(l,np.dstack([c,sm(1.0,.97,d)*al]),int(cx-S/2),int(cy-S/2))
    def ex(l,ml,x,y,cx): 
        q=blank(l.shape[1],l.shape[0]); slice_(q,cx-52,470,78,.3); slice_(q,cx+70,330,70,1,.86); slice_(q,cx+48,610,74,.8); q[...,3]*=(ml>.5)*.86; over(l,q)
    ves([(60,132),(100,122),(200,128),(420,186),(640,196),(720,178),(752,160)],560,800,78,LEM,'jag',(420,600),26,ex)
    # its handle and lip, drawn behind
    W,H=560,800; M=M_('0 0 280 400',W,H); g=blank(W,H); a=metal(M('<path d="M206 82Q276 74 268 170Q262 250 226 262"/>',15),15,K('#5a7a68','#a8c8b4','#e8f8ee','#ffffff'),k=1); a[...,3]*=.72; over(g,a); save(g,O+'dasta.webp',(420,600),84)
    ves([(20,118),(300,106),(470,96),(500,92)],280,520,70,LEM,'gilaas',(224,416),24)
    # ice
    S=240; M=M_('0 0 80 80',S,S); g=blank(S,S); m=M('<path d="M14 24L44 10L70 24L68 56L40 72L12 56Z"/>'); y,x=np.mgrid[0:S,0:S]; fa=[('M14 24L44 10L70 24L42 40Z',.95),('M14 24L42 40L40 72L12 56Z',.62),('M70 24L42 40L40 72L68 56Z',.36)]; 
    for p,v in fa: q=M(f'<path d="{p}"/>'); c=ramp(v+.16*noise(S,S,26,2,int(v*10)),K('#5a94a8','#b8e0ea','#ffffff')); over(g,np.dstack([c,q*(.52+.3*v)]))
    over(g,np.dstack([np.ones((S,S,3)),M('<path d="M14 24L42 40L70 24M42 40L40 72M14 24L44 10L70 24L68 56L40 72L12 56Z"/>',1.6)*.85])); save(g,O+'baraf.webp',(150,150),84)
    q=blank(260,260); slice_(q,130,130,120); save(q,O+'nimbu.webp',(180,180),82)
def cheez():
    # straw hat from above, woven in rings
    S=840; y,x=np.mgrid[0:S,0:S].astype(float); X,Y=(x-S/2)/(S/2-6),(y-S/2)/(S/2-6); R=np.hypot(X,Y*1.0); A=np.arctan2(Y,X); wv=np.sin(R*150)*.5+.5; br=np.sin(A*150+np.floor(R*150/6.283)*2.4)*.5+.5; h=np.where(R<.46,np.sqrt(np.clip(1-(R/.46)**4,0,1))*110,0)+wv*2.2+br*1.4+ 9*np.sin(A*3+.6)*sm(.5,1,R); n=normals(blur(h,1.2),.75); L=np.clip(n@np.array([-.5,-.6,.62]),0,1); c=ramp(.10+.78*L+.05*(br-.5),K('#4a2a08','#a86e20','#e8b85a','#ffe6a4','#fff8dc')); sh=np.exp(-np.clip(np.hypot(X-.06,Y-.09)-.46,0,1)**2/.006)*(R>.46)*.55; c*=(1-sh)[...,None]; rb=sm(.425,.435,R)*sm(.535,.525,R); rc=ramp(.2+.7*np.clip(np.cos(A+2.2)*.5+.5,0,1)+.05*np.sin(R*300),K('#2a0e4a','#6a3aa8','#b48ae8','#efe0ff')); c=c*(1-rb[...,None])+rc*rb[...,None]; e=sm(1,.985,R+.008*np.sin(A*40)); save(np.dstack([c,e]),O+'topi.webp',(560,560),80)
    # pot
    W,H=480,440; M=M_('0 0 160 146',W,H); g=blank(W,H); PT=K('#3a0a06','#a83a20','#ff8a5a','#ffd8b8','#fff'); xx=np.mgrid[0:H,0:W][1]/3; nx=np.clip((xx-80)/66,-1,1); n=np.stack([nx,0*nx,np.sqrt(1-nx**2)],-1); nz=(1+.05*noise(W,H,3,3,4))[...,None]; over(g,np.dstack([ramp(studio(n)*.72+.05,PT)*nz,M('<path d="M22 30H138L122 134Q120 142 112 142H48Q40 142 38 134Z"/>')])); rm=M('<rect x="12" y="8" width="136" height="32" rx="6"/>'); drop(g,rm,0,10,9,.5); over(g,np.dstack([ramp(studio(n)*.82+.05,PT)*nz,rm])); so=M('<ellipse cx="80" cy="13" rx="60" ry="7"/>'); over(g,np.dstack([ramp(.4+.3*noise(W,H,3,2,2),K('#1a0c06','#4a2a18','#8a5a38')),so])); save(g,O+'gamla.webp',(320,293),82)
    # stem with leaves
    W,H=240,420; M=M_('0 0 80 140',W,H); g=blank(W,H); LF=K('#0a2a10','#1e5a2a','#5aa84a','#c8ec9a','#fff'); over(g,lit(M('<path d="M40 140Q36 70 40 0"/>',5),8,LF))
    for a_,y in [(-58,96),(60,80),(-54,58),(56,44)]: over(g,lit(M(f'<path transform="translate(39 {y}) rotate({a_})" d="M0 0Q-13-18 0-44Q13-18 0 0Z"/>'),18,LF))
    save(g,O+'dandi.webp',(160,280),82)
    # one big leaf
    W,H=600,900; M=M_('0 0 200 300',W,H); g=blank(W,H); m=M('<path d="M100 296Q-10 210 22 92Q40 24 100 4Q160 24 178 92Q210 210 100 296Z"/>'); y,x=np.mgrid[0:H,0:W]; X,Y=x/3-100,y/3; ve=np.exp(-(((Y+np.abs(X)*.72)%30-15)/1.3)**2); h=puff(m,90,3)*.35+ -ve*3.4-6*np.exp(-(X/2.2)**2)+3*np.sin((Y+np.abs(X)*.72)/30*6.283); nn=normals(blur(h,1.6),.9); L=np.clip(nn@np.array([-.45,-.6,.66]),0,1); c=ramp(.06+.72*L**1.2,LF)+(np.clip(nn@np.array([-.2,-.34,.92]),0,1)**40*.2)[...,None]; c+=(np.exp(-(X/1.5)**2)*.25)[...,None]; over(g,np.dstack([c,m])); save(g,O+'patta.webp',(360,540),76)
    # croquet balls and a hoop
    for f,cols in [('gend0',K('#0a1a5a','#2a4ac8','#7a9aff','#e0e8ff','#fff')),('gend1',K('#4a0408','#c81e28','#ff6a6a','#ffd8d0','#fff')),('gend2',K('#5a3a04','#e0a010','#ffd84a','#fff6c0','#fff')),('gend3',K('#0a2a10','#1e8a3a','#6ad87a','#d8ffd8','#fff'))]:
        S=300; y,x=np.mgrid[0:S,0:S]; X,Y=(x-150)/146,(y-150)/146; z=np.sqrt(np.clip(1-X**2-Y**2,0,1)); L=np.clip(X*-.42+Y*-.62+z*.66,0,1); c=ramp(.10+.62*L,cols); sr=sm(.17,.14,np.abs(Y*.94+X*.34)); c=c*(1-sr[...,None])+hexc('#fff8ea')*(.25+.8*L)[...,None]*sr[...,None]; c+=(np.clip(X*-.36+Y*-.5+z*.79,0,1)**90*.9)[...,None]; c+=(sm(.7,1,np.hypot(X,Y))*sm(0,1,Y)*.18)[...,None]*hexc('#a8e080'); save(np.dstack([c,sm(1.01,.985,np.hypot(X,Y))]),O+f+'.webp',(170,170),84)
    W,H=360,390; M=M_('0 0 120 130',W,H); g=blank(W,H); over(g,metal(M('<path d="M18 128V46Q18 10 60 10T102 46V128"/>',8),14,K('#6a7a78','#c0ccc8','#ffffff','#ffffff'),k=1)); save(g,O+'gol.webp',(240,260),84)
    # bee
    W,H=360,300; M=M_('0 0 120 100',W,H); g=blank(W,H)
    for a_,x0 in [(-34,52),(-4,64)]: q=M(f'<ellipse cx="0" cy="-24" rx="13" ry="25" transform="translate({x0} 44) rotate({a_})"/>'); over(g,np.dstack([np.ones((H,W,3))*hexc('#f4fbff'),q*.62])); over(g,np.dstack([np.ones((H,W,3)),M(f'<ellipse cx="0" cy="-24" rx="13" ry="25" transform="translate({x0} 44) rotate({a_})"/>',1.4)*.9]))
    bd=M('<ellipse cx="56" cy="60" rx="35" ry="23"/>'); y,x=np.mgrid[0:H,0:W]; a=lit(bd,60,K('#6a3a04','#e0980e','#ffcf3a','#fff2a0','#fff'),1); st=blur((((x/3-24+((y/3-60)**2)*.012)%17)<7.5).astype(float),1.4)[...,None]; fz=nd.gaussian_filter(np.random.default_rng(2).standard_normal((H,W)),(3,1)); fz/=fz.std(); a[...,:3]=a[...,:3]*(1-st*.92)*(1+.14*fz)[...,None]; over(g,a); over(g,lit(M('<circle cx="94" cy="56" r="15"/>'),40,K('#080402','#2a1a10','#6a4a30','#d8b890'),1)); over(g,np.dstack([np.ones((H,W,3)),M('<circle cx="98" cy="52" r="5"/>')])); over(g,np.dstack([np.zeros((H,W,3)),M('<circle cx="99.500" cy="52.500" r="2.800"/>')])); over(g,np.dstack([np.ones((H,W,3))*.08,M('<path d="M98 42Q102 30 110 28M92 42Q92 30 98 24"/>',2)])); save(g,O+'makkhi.webp',(200,167),84)
    # a butterfly's right wing pair
    W,H=360,420; M=M_('0 0 120 140',W,H); 
    for f,cols in [('titli0',K('#1a0a4a','#4a34c8','#7aa0ff','#d8ecff','#fff')),('titli1',K('#5a1a04','#e06a10','#ffb03a','#fff0b0','#fff'))]:
        g=blank(W,H); y,x=np.mgrid[0:H,0:W]; A=np.arctan2(y/3-66,x/3); 
        for p in ['M2 72Q60 66 84 96Q92 130 54 134Q18 132 2 78Z','M2 66Q14 8 78 6Q116 8 112 40Q104 74 50 78Q16 78 2 72Z']: m=M(f'<path d="{p}"/>'); d=nd.distance_transform_edt(m>.5)/3; a=lit(m,16,cols,.7,sp=.1); ve=np.exp(-((((A*180/np.pi)%16)-8)/.9)**2)*.5; ed=sm(9,5,d); a[...,:3]*=(1-.92*np.clip(ed+ve,0,1))[...,None]; over(g,a)
        for cx,cy,r_ in [(98,20,2.6),(104,32,2.6),(88,13,2.2),(78,116,2.4),(70,126,2.2)]: over(g,np.dstack([np.ones((H,W,3)),M(f'<circle cx="{cx}" cy="{cy}" r="{r_}"/>')]))
        save(g,O+f+'.webp',(180,210),84)
    # dandelion clock: head and one seed
    S=840; r=np.random.default_rng(4); g=np.zeros((S,S)); y,x=np.mgrid[0:S,0:S]; ss=''.join((lambda a,l:f'<path d="M100 100L{100+l*np.cos(a):.1f} {100+l*np.sin(a):.1f}" />'+''.join(f'<path d="M{100+l*np.cos(a):.1f} {100+l*np.sin(a):.1f}l{9*np.cos(a+t):.1f} {9*np.sin(a+t):.1f}"/>' for t in (-1.25,-.85,-.42,0,.42,.85,1.25)))(r.uniform(0,6.283),86*np.sqrt(r.uniform(.03,1))) for i in range(230)); M=M_('0 0 200 200',S,S); f=M(ss,.42); f=np.clip(f*1.15+blur(f,3)*.35,0,1); q=blank(S,S); hz=sm(1,.2,np.hypot(x-420,y-420)/395)*.20; over(q,np.dstack([np.ones((S,S,3))*hexc('#f4fbf0'),hz])); over(q,np.dstack([np.ones((S,S,3)),f*.92])); over(q,lit(M('<circle cx="100" cy="100" r="10"/>'),30,K('#1a1206','#5a4420','#a88a50','#f0e0b0'),1)); save(q,O+'phoonk.webp',(420,420),46)
    S=200; M=M_('0 0 60 60',S,S); q=blank(S,S); f=M('<path d="M30 56V22'+''.join(f'M30 22L{30+19*np.sin(t):.1f} {22-19*np.cos(t):.1f}' for t in np.linspace(-1.5,1.5,11))+'"/>',.8); over(q,np.dstack([np.ones((S,S,3)),np.clip(f*1.2,0,1)])); over(q,np.dstack([np.ones((S,S,3))*hexc('#8a6a30'),M('<ellipse cx="30" cy="55" rx="1.800" ry="4"/>')])); save(q,O+'beej.webp',(100,100),84)
    # deck chair frame
    W,H=840,960; M=M_('0 0 280 320',W,H); g=blank(W,H); PN=K('#4a2408','#9a5a24','#e0a45c','#ffe0a8','#fff6e0')
    for p,s_ in [('M52 316L226 40',13),('M228 316L54 40',13)]: a=metal(M(f'<path d="{p}"/>',s_),14,PN,gain=.85); over(g,a)
    for p,s_ in [('M38 40H242',15),('M44 236H236',14),('M30 306H250',11)]: m=M(f'<path d="{p}"/>',s_); drop(g,m,0,8,7,.4); over(g,metal(m,14,PN,gain=.9))
    save(g,O+'kursi.webp',(480,549),82)
F=dict(bagh=bagh,phool=phool,glass=glass_,cheez=cheez)
for a in sys.argv[1:]: F[a]()
