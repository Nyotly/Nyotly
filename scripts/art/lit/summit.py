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
PAINT=dict(lal=K('#3a0a08','#a8321e','#f0684a','#ffd0b8','#fff'),neel=K('#06162e','#1a4a7a','#4a90c8','#c8e8ff','#fff'),kesar=K('#4a2204','#c87410','#ffb040','#ffe8b8','#fff'),hara=K('#04241e','#0e6a58','#3ab89a','#c8fff0','#fff'),safed=K('#4a5060','#a8b0bc','#eef0f4','#ffffff','#fff'))
def box(c,x0,y0,w,h,col,s,sd=1,doors=False):   # one container, long side to us, corrugated, a little rust
    H,W=c.shape[:2]; X0,Y0,w_,h_=[int(round(v*s)) for v in (x0,y0,w,h)]; y,x=np.mgrid[0:h_,0:w_].astype(float); cor=np.sin(x/s*2*np.pi/3.3); d=np.cos(x/s*2*np.pi/3.3); v=.36+.13*np.clip(-d*3,-1,1)+.10*(1-y/h_); fr=np.minimum.reduce([x,y,w_-1-x,h_-1-y])/s; e=fr<1.7; v=np.where(e,.46+.12*(1-y/h_),v); v=np.where((fr<.5),.22,v); g=noise(w_,h_,3,3,sd); g2=noise(w_,h_,14,2,sd+7); col_=ramp(np.clip(v,0,1),PAINT[col]); ru=np.clip(g2+g*.6-1.5+ (y/h_)*.5,0,1)[...,None]; col_=col_*(1+.05*g)[...,None]*(1-ru*.6)+hexc('#6a3416')*ru*.6; c[Y0:Y0+h_,X0:X0+w_]=np.dstack([col_,np.ones((h_,w_))])[:H-Y0,:W-X0]
def bandar():
    W,H=720,1440; y,x=np.mgrid[0:H,0:W].astype(float); hz=1010; c=ramp(y/hz,[(0,'#0e1838'),(.35,'#2a3a6a'),(.6,'#7a6a90'),(.78,'#e08a5a'),(.92,'#ffc06a'),(1,'#ffe6a4')]); cl=noise(W,H,120,5,3); ys=nd.gaussian_filter(np.random.default_rng(6).standard_normal((H,W)),(9,120)); ys/=ys.std(); cc=np.clip(ys*.9+cl*.5-.7,0,1)*sm(150,560,y)*sm(hz,hz-160,y); c=c*(1-cc[...,None]*.5)+ramp(np.clip(1.15-(y/hz),0,1),K('#ffe0a0','#ff9a6a','#8a5a80'))*cc[...,None]*.5
    sx,sy=250,930; d=np.hypot(x-sx,y-sy); c+=(np.exp(-(d/250)**2)*.42)[...,None]*hexc('#ffd890'); s=sm(58,54,d)*(y<hz); c=c*(1-s[...,None])+hexc('#fff6d8')*s[...,None]
    r=np.random.default_rng(2)   # far cranes and town in the haze
    sil=np.zeros((H,W)); px=0
    while px<W: w=int(r.uniform(16,46)); h=int(r.uniform(12,74)*(.5+.8*abs(px/W-.35))); sil[hz-h:hz,px:px+w]=1; px+=w
    far=mask('<path d="M470 1010V880H476V1010ZM530 1010V880H536V1010ZM440 878H620V886H440ZM500 878L520 840L524 840L560 878ZM620 1010V900H625V1010ZM668 1010V900H673V1010ZM596 896H712V903H596ZM640 896L656 864L690 896Z"/>',f'0 0 {W} {H}',W,H); sil=np.maximum(sil,far); c=c*(1-sil[...,None]*.62)+hexc('#7a4a5a')*sil[...,None]*.62
    m=y>=hz; t=(y-hz)/(H-hz); n1=nd.gaussian_filter(r.standard_normal((H,W)),(1.6,26)); n1/=n1.std(); n2=nd.gaussian_filter(r.standard_normal((H,W)),(5,60)); n2/=n2.std(); wv=n1*(1-t*.4)+n2*t; w=ramp(np.clip(.62-.60*t+.13*wv,0,1),K('#0a1430','#1e3260','#5a5a88','#d8906a','#ffd890')); gl=np.exp(-((x-sx)/(34+150*np.clip(t,0,1)))**2)*(wv>.35-.5*(1-t))*(1-t*.55); w=w+(gl*.75)[...,None]*hexc('#ffd48a'); c=np.where(m[...,None],w,c); save(c,O+'bandar.webp',(600,1200),68)
def jahaaz():
    s=3; W,H=440*s,250*s; M=M_('0 0 440 250',W,H); g=blank(W,H); CO=['neel','lal','safed','hara','kesar','neel','lal']; k=0
    for r_ in range(2):
        for i in range(5):
            if r_==1 and i==2: continue
            box(g,48+i*72,100-33*r_,71,32.4,['kesar','neel','lal','hara','safed','lal','hara','x','neel','kesar'][r_*5+i],s,10+r_*5+i)
    WH=K('#4a4a58','#a8a8b4','#f4f0ec','#ffffff'); over(g,lit(M('<path d="M8 134V40H40V134Z"/>'),6,WH,sp=.05)); over(g,lit(M('<path d="M2 40H46V24H2Z"/>'),5,WH,sp=.05)); gl=M('<path d="M6 28H42V36H6Z"/>'); over(g,np.dstack([ramp(np.mgrid[0:H,0:W][1]/(46*s),K('#ffe0a0','#ff9a5a','#2a3a6a')),gl])); 
    for wy in (52,68,84,100): over(g,np.dstack([np.ones((H,W,3))*hexc('#ffd890'),M(f'<path d="M14 {wy}h5v7h-5ZM22 {wy}h5v7h-5ZM30 {wy}h5v7h-5Z"/>')]))
    over(g,lit(M('<path d="M14 24V4H28V24Z"/>'),8,K('#3a0a08','#a8321e','#f0684a','#ffd0b8'))); over(g,np.dstack([np.ones((H,W,3))*hexc('#141b33'),M('<path d="M13 3H29V9H13Z"/>')]))
    hu=M('<path d="M0 132H436Q430 160 412 196Q404 214 384 214H22Q6 214 4 196Z"/>'); y,x=np.mgrid[0:H,0:W]/s; v=.42+.10*(1-(y-132)/80)+.05*noise(W,H,5,3,4)+.06*noise(W,H,60,2,8); c=ramp(v,K('#04081a','#14264a','#3a5a90','#a8c0e0')); red=sm(183,185,y); c=c*(1-red[...,None])+ramp(v,K('#2a0606','#8a2418','#d85a3a','#ffb090'))*red[...,None]; ln=sm(1.3,.5,np.abs(y-184)); c=c*(1-ln[...,None])+hexc('#f4f0e8')*ln[...,None]; pl=(np.abs(((x+.0)%54)-27)>26.4)|(np.abs(((y-132)%26)-13)>12.6); c*=(1-.16*pl)[...,None]; ru=np.clip(nd.gaussian_filter(np.random.default_rng(4).standard_normal((H,W)),(26,2))*26-1.6+(y-150)/60,0,1)*(y>150); c=c*(1-.35*ru[...,None])+hexc('#8a4a22')*.35*ru[...,None]; over(g,np.dstack([c,hu])); over(g,metal(M('<path d="M0 131H437"/>',3.4),5,K('#2a3450','#7a88a8','#e8ecf4','#fff')))
    for i in range(24): over(g,np.dstack([np.ones((H,W,3))*hexc('#e8ecf4'),M(f'<path d="M{4+i*18} 130V122"/>',.9)]))
    over(g,np.dstack([np.ones((H,W,3))*hexc('#e8ecf4'),M('<path d="M2 122H434"/>',.9)])); over(g,lit(M('<path d="M398 148h9v6h-3v9q6-1 7-7l4 1q-2 11-13 13q-11-2-13-13l4-1q1 6 7 7v-9h-3Z"/>'),4,WH)); fo=np.clip(nd.gaussian_filter(np.random.default_rng(9).standard_normal((H,W)),(1.5,7))*9+1.2-np.abs(y-214)/5,0,1)*(y>203)*(y<226); over(g,np.dstack([np.ones((H,W,3))*hexc('#fff0dc'),fo*.85])); save(g,O+'jahaaz.webp',(1000,568),82)
def dabbe():
    s=8
    for n,col,sd in [('dabba0','kesar',41),('dabba1','neel',42)]: g=blank(72*s,33*s); box(g,.4,.3,71.2,32.4,col,s,sd); save(g,O+n+'.webp',(576,264),80)
    # doors, seen from the end, left and right leaf
    W,H=480,880; M=M_('0 0 120 220',W,H)
    for n,fl in [('kiwad-a',0),('kiwad-b',1)]:
        g=blank(W,H); y,x=np.mgrid[0:H,0:W]/4.; v=.38+.10*np.clip(-np.cos(y*2*np.pi/13)*2.4,-1,1)*(np.minimum(x,120-x)>9)*(np.minimum(y,220-y)>9)+.08*(1-y/220); gg=noise(W,H,4,3,7+fl); ru=np.clip(noise(W,H,40,3,17+fl)-.9+.5*(y/220),0,1)[...,None]; c=ramp(v,PAINT['neel'])*(1+.05*gg)[...,None]*(1-.5*ru)+hexc('#6a3416')*.5*ru; e=np.minimum.reduce([x,y,120-x,220-y]); c*=np.where(e<1,.4,1)[...,None]; over(g,np.dstack([c,np.ones((H,W))]))
        for rx in (34,84): m=M(f'<path d="M{rx} 4V216"/>',5.4); drop(g,m,5,4,5,.5); over(g,metal(m,9,SILVER,gain=.9))
        for rx in (34,84):
            for ry in (12,74,146,206): over(g,metal(M(f'<rect x="{rx-8}" y="{ry-4}" width="16" height="8" rx="2"/>'),7,SILVER,gain=.8))
            m=M(f'<path d="M{rx} 112H{rx+ (22 if rx<50 else 26)}"/>',6); drop(g,m,2,6,5,.5); over(g,metal(m,10,SILVER))
        save(g,O+n+'.webp',(300,550),80)
def crane():
    s=3; W,H=400*s,520*s; M=M_('0 0 400 520',W,H); g=blank(W,H); ST=K('#1a1008','#6a3410','#d8782a','#ffc48a','#fff0e0')
    tr=''.join(f'<path d="M{x} 14L{x+17} 46L{x+34} 14"/>' for x in range(0,400,34)); over(g,metal(M(tr,4),5,ST,gain=.8)); over(g,metal(M('<path d="M0 12H400M0 48H400"/>',8),11,ST,gain=.9)); lg=''.join(f'<path d="M352 {y}L388 {y+34}M388 {y}L352 {y+34}"/>' for y in range(56,520,34)); over(g,metal(M(lg,3),5,ST,gain=.7)); over(g,metal(M('<path d="M350 50V520M390 50V520"/>',9),12,ST,gain=.9)); save(g,O+'crane.webp',(800,1040),78)
    W,H=480,200; M=M_('0 0 120 50',W,H); g=blank(W,H); over(g,metal(M('<path d="M30 4H90V12H30Z"/>'),9,ST)); YL=K('#3a2404','#a86a08','#ffc02a','#fff0a8','#fff'); over(g,metal(M('<path d="M22 26H98V38H22ZM22 38H30V48H22ZM90 38H98V48H90Z"/>'),9,YL)); over(g,metal(M('<path d="M40 12L46 26M80 12L74 26"/>',2.4),4,SILVER)); save(g,O+'pakad.webp',(360,150),82)
def pital():
    # the engine telegraph: face, handle
    S=1000; y,x=np.mgrid[0:S,0:S]; X,Y=(x-500)/480,(y-500)/480; R=np.hypot(X,Y); A=np.arctan2(Y,X); M=M_('0 0 240 240',S,S); g=blank(S,S); over(g,metal(sm(1.0,.99,R),70,GOLD,k=.9,bump=np.sin(A*0)*0)); f=sm(.80,.79,R); drop(g,f,0,0,14,.5); c=np.ones((S,S,3))*hexc('#f6efdc')*(1.02-.18*R**2)[...,None]*(1+.02*noise(S,S,3,2,2))[...,None]; over(g,np.dstack([c,f]))
    cols=['#141b33','#1a4a7a','#0e6a58','#c8541e']; 
    for i in range(4):
        a0=-np.pi+.16+i*(np.pi-.32)/4; m=((A>a0)&(A<a0+(np.pi-.32)/4)&(R>.36)&(R<.77)).astype(float); over(g,np.dstack([np.ones((S,S,3))*hexc(cols[i])*(1.1-.3*R)[...,None],blur(m,1.2)]))
    m=((A>.16)&(A<np.pi-.16)&(R>.36)&(R<.77)).astype(float); over(g,np.dstack([np.ones((S,S,3))*hexc('#d8cdb0'),blur(m,1.2)])); ln=sum(sm(.006,.003,np.abs(R-q)) for q in (.36,.77)); over(g,np.dstack([np.ones((S,S,3))*hexc('#8a5a14'),np.clip(ln,0,1)]))
    for i in range(12): an=i*np.pi/6; over(g,metal(M(f'<circle cx="{120+103*np.cos(an):.1f}" cy="{120+103*np.sin(an):.1f}" r="4"/>'),14,GOLD,gain=.9))
    gl=np.clip(np.exp(-(((X+.3)*.8+(Y+.34)*.8)/.16)**2)*sm(.78,.7,R)*.24,0,1); over(g,np.dstack([np.ones((S,S,3)),gl])); save(g,O+'mukh.webp',(680,680),82)
    W,H=300,1000; M=M_('0 0 72 240',W,H); g=blank(W,H); over(g,metal(M('<path d="M31 120L28 26H44L41 120Z"/>'),20,GOLD)); over(g,metal(M('<path d="M36 34L25 60H47Z"/>'),16,GOLD)); over(g,lit(M('<rect x="22" y="-4" width="28" height="36" rx="13"/>'),50,K('#1a0804','#5a2410','#b8582a','#ffc8a0','#fff'),1,sp=.4)); over(g,metal(M('<circle cx="36" cy="120" r="26"/>'),40,GOLD)); over(g,metal(M('<circle cx="36" cy="120" r="13"/>'),20,GOLD,gain=.8)); save(g,O+'dasta.webp',(204,680),82)
    # bell
    W,H=600,660; M=M_('0 0 200 220',W,H); g=blank(W,H); over(g,metal(M('<path d="M100 6A16 16 0 1 0 100.100 6"/>',8),12,GOLD)); over(g,lit(M('<circle cx="100" cy="196" r="15"/>'),50,K('#3a1a04','#a8640e','#ffd05a','#fff8d8'),1,sp=.4)); yy,xx=np.mgrid[0:H,0:W]/3.; pr=np.interp(yy[:,0],[36,42,54,80,120,158,176,184,190],[8,26,40,50,54,64,82,90,88])[:,None]; nx=np.clip((xx-100)/pr,-1,1); m=np.clip((pr-np.abs(xx-100))*3+.5,0,1)*(yy>36)*(yy<190); dy=np.gradient(pr[:,0])[:,None]*3; n=np.stack([nx,-.35*dy*np.ones_like(nx)*np.abs(1-nx**2),np.sqrt(np.clip(1-nx**2,0,1))+.02],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); v=studio(n); 
    for q in (62,68,150,156,168): v-=.16*np.exp(-((yy-q)/.9)**2); v+=.12*np.exp(-((yy-q-1.6)/.9)**2)
    over(g,np.dstack([ramp(v,GOLD),m])); save(g,O+'ghanta.webp',(420,462),82)
    # counter case
    W,H=1020,480; M=M_('0 0 340 160',W,H); g=blank(W,H); cs=np.clip(M('<rect x="4" y="4" width="332" height="152" rx="22"/>')-M('<rect x="34" y="32" width="272" height="96" rx="8"/>'),0,1); over(g,metal(cs,34,GOLD,k=.8)); 
    for cx,cy in [(19,20),(321,20),(19,140),(321,140)]: over(g,metal(M(f'<circle cx="{cx}" cy="{cy}" r="6"/>'),14,GOLD)); g[...,:3]*=(1-.6*M(f'<path d="M{cx-4} {cy-3}L{cx+4} {cy+3}"/>',1.8))[...,None]
    save(g,O+'ginti.webp',(680,320),84)
def mez():
    WD=K('#1c0b04','#54260f','#9a5426','#e0a060','#fff0d8')
    S=720; y,x=np.mgrid[0:S,0:S].astype(float); g=blank(S,S); M=M_('0 0 240 240',S,S); r=np.random.default_rng(3); gr=nd.gaussian_filter(r.standard_normal((S,S)),(1.2,30)); gr/=gr.std(); w=noise(S,S,70,2,5)
    for i in range(8):
        a=i*45+22.5; q=f'<g transform="rotate({a} 120 120)"><rect x="100" y="4" width="40" height="38" rx="13"/></g>'; m=M(q); over(g,lit(m,30,K('#0a1430','#243c74','#5a80c0','#c8dcff','#fff'),.9)); over(g,lit(M(f'<g transform="rotate({a} 120 120)"><path d="M100 14Q120-6 140 14"/></g>',7),12,WD))
    tp=M('<circle cx="120" cy="120" r="78"/>'); drop(g,tp,6,14,16,.6); wd=ramp(.44+.10*np.sin((y/3+w*22)*.55)+.05*gr,WD); n=normals(puff(tp,10,1.5),.8); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); over(g,np.dstack([wd*(.42+.86*L)[...,None],tp])); sh=np.exp(-(((x-270)/110)**2+((y-250)/70)**2)); g[...,:3]+=(sh*.16*tp)[...,None]; 
    for i in range(8): a=i*45+22.5; over(g,lit(M(f'<g transform="rotate({a} 120 120)"><rect x="108" y="50" width="24" height="18" rx="1.500"/></g>'),3,K('#8a8478','#e8e2d4','#fff','#fff'),sp=0))
    over(g,lit(M('<circle cx="120" cy="120" r="17"/>'),30,K('#04241e','#0e6a58','#3ab89a','#c8fff0'),1)); 
    for i in range(7): a=i*51; over(g,lit(M(f'<ellipse cx="120" cy="108" rx="6" ry="10" transform="rotate({a} 120 120)"/>'),14,K('#8a4a10','#ffb040','#ffe8b8','#fff')))
    save(g,O+'mez.webp',(380,380),82)
    # microphone and cup
    W,H=480,720; M=M_('0 0 160 240',W,H); g=blank(W,H); BK=K('#020203','#14161c','#3a404c','#a8b0bc','#fff'); over(g,metal(M('<path d="M20 236Q20 214 80 214T140 236Z"/>'),24,BK)); over(g,metal(M('<path d="M80 216V150Q80 128 74 112"/>',7),10,SILVER)); hd=M('<path d="M44 34Q52 6 82 14Q112 24 104 56L90 112L52 100Z"/>'); a=metal(hd,40,SILVER,k=1); y,x=np.mgrid[0:H,0:W]; mesh=((np.sin((x+y*.6)*.75)>.2)&(np.sin((x*.6-y)*.75)>.2)); band=sm(62,60,y/3+(x/3-78)*.28); a[...,:3]*=(1-.55*mesh*band)[...,None]; over(g,a); over(g,metal(M('<path d="M48 62L104 76"/>',6),9,GOLD)); save(g,O+'mike.webp',(260,390),82)
    W,H=720,540; M=M_('0 0 240 180',W,H); g=blank(W,H); CH=K('#6a7488','#c8d0dc','#ffffff','#ffffff'); over(g,lit(M('<ellipse cx="112" cy="150" rx="100" ry="22"/>'),24,CH,sp=.1)); over(g,lit(M('<path d="M168 66Q214 56 208 92Q202 122 154 122"/>',11),16,CH)); yy,xx=np.mgrid[0:H,0:W]/3.; pr=np.interp(yy[:,0],[40,60,100,130,148],[66,64,54,40,28])[:,None]; nx=np.clip((xx-108)/pr,-1,1); m=np.clip((pr-np.abs(xx-108))*3+.5,0,1)*(yy>40)*(yy<148); n=np.stack([nx,-.2+0*nx,np.sqrt(np.clip(1-nx**2,0,1))+.02],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); c=ramp(.30+.75*studio(n),CH); bl=sm(1.6,.8,np.abs(yy-70-2*np.sin(xx/5)))+sm(1.2,.6,np.abs(yy-78)); c=c*(1-np.clip(bl,0,1)[...,None])+hexc('#1a4a7a')*np.clip(bl,0,1)[...,None]; over(g,np.dstack([c,m])); over(g,lit(M('<ellipse cx="108" cy="41" rx="66" ry="13"/>'),8,CH)); over(g,np.dstack([ramp(.4+.3*(xx/200),K('#2a0e04','#8a4418','#d8884a')),M('<ellipse cx="108" cy="42" rx="59" ry="9.500"/>')])); save(g,O+'pyaala.webp',(400,300),82)
    # crate and its lid
    W,H=600,420; M=M_('0 0 200 140',W,H); PI=K('#2a1404','#8a541e','#d8a05a','#ffe4b0','#fff4dc'); g=blank(W,H); y,x=np.mgrid[0:H,0:W]; gr=nd.gaussian_filter(np.random.default_rng(8).standard_normal((H,W)),(1,34)); gr/=gr.std()
    for i in range(3): a=lit(M(f'<rect x="8" y="{6+i*44}" width="184" height="42" rx="2"/>'),6,PI,sp=0); a[...,:3]*=(1+.10*gr)[...,None]; over(g,a)
    for x0 in (8,170): m=M(f'<rect x="{x0}" y="4" width="22" height="134" rx="2"/>'); drop(g,m,4,4,6,.4); over(g,lit(m,7,PI,sp=0))
    for x0 in (19,181):
        for y0 in (18,36,62,80,106,124): over(g,metal(M(f'<circle cx="{x0}" cy="{y0}" r="2"/>'),5,SILVER,gain=.7))
    save(g,O+'khokha.webp',(400,280),78); W,H=630,78; M=M_('0 0 210 26',W,H); g=blank(W,H); a=lit(M('<rect x="2" y="3" width="206" height="20" rx="3"/>'),8,PI,sp=.05); a[...,:3]*=(1+.10*np.resize(gr,(H,W))*0)[...,None]; over(g,a); save(g,O+'dhakkan.webp',(420,52),80)
F=dict(bandar=bandar,jahaaz=jahaaz,dabbe=dabbe,crane=crane,pital=pital,mez=mez)
for a in sys.argv[1:]: F[a]()
