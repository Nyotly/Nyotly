from kit import *
WD=K('#140804','#4a2410','#8a4e26','#c8885a','#f0c8a0'); LT=K('#1a0a04','#4a2410','#7a4424','#b8805a','#f0d0b0')
def bahi():
    W,H=1200,1500; M=M_('0 0 400 500',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; cv=M('<rect x="0" y="0" width="400" height="500" rx="10"/>'); a=lit(cv,16,K('#1a0406','#5a1218','#8a2a2a','#d0807a'),.8,lo=.2,hi=.4,sp=.1); a[...,:3]*=(1+.07*noise(W,H,4,3,2))[...,None]; over(g,a); pg=M('<rect x="16" y="14" width="368" height="472" rx="3"/>'); drop(g,pg,2,4,5,.5); p=ramp(.62+.05*noise(W,H,60,4,3)-.16*np.exp(-(x-16)/12)-.05*sm(300,400,x),K('#8a7448','#e8dcb8','#fffaea')); over(g,np.dstack([p,pg]))
    def rule(d,w,c,op=.8): m=M(f'<path d="{d}"/>',w)*op; g[...,:3]=g[...,:3]*(1-m[...,None])+hexc(c)*m[...,None]
    rule(''.join(f'M18 {70+i*26}H382' for i in range(16)),1,'#8ab0c0',.7); rule('M64 16V484M268 16V484M330 16V484',1.4,'#c86a6a',.8); rule('M18 58H382M18 61H382',1.2,'#5a7a4a',.8)
    r=np.random.default_rng(4); INK='#1a2a5a'
    for i in range(12):
        yy=90+i*26-4; xx=72; d=f'M{xx} {yy}'; n=int(r.integers(5,11))
        for k in range(n*3): xx+=r.uniform(3,6); d+=f'Q{xx-2:.0f} {yy-r.uniform(-2,10):.0f} {xx:.0f} {yy-r.uniform(0,3):.0f}'
        rule(d,1.7,INK,.8)
        for col in (24,276,338):
            x0=col+4; s=''
            for k in range(3 if col==24 else 4): s+=f'M{x0} {yy-r.uniform(5,9):.0f}q{r.uniform(3,7):.0f} {r.uniform(-4,2):.0f} {r.uniform(1,4):.0f} {r.uniform(5,9):.0f}q{r.uniform(-4,3):.0f} 3 {r.uniform(1,4):.0f} 0'; x0+=9
            rule(s,1.6,INK,.8)
    save(g,O+'bahi.webp',(800,1000),80)
def kalam():
    W,H=1140,240; M=M_('0 0 380 80',W,H); g=blank(W,H); over(g,metal(M('<path d="M4 41L40 28Q52 26 58 31V51Q52 56 40 54Z"/>'),18,GOLD)); sl=M('<path d="M8 41H38"/>',1.2); g[...,:3]*=(1-.9*sl)[...,None]; over(g,np.dstack([np.zeros((H,W,3)),M('<circle cx="40" cy="41" r="2.400"/>')])); OV=K('#050804','#1a2410','#3a4a20','#90a868','#f0ffd8'); over(g,lit(M('<path d="M56 27Q100 18 160 18H352Q372 22 372 41T352 64H160Q100 64 56 55Z"/>'),44,OV,1.1,sp=.6)); 
    for xx,w in ((152,5),(162,12),(178,5),(346,5)): over(g,metal(M(f'<path d="M{xx} 17H{xx+w}V65H{xx}Z"/>'),20,GOLD))
    save(g,O+'kalam.webp',(620,131),84)
    W,H=1200,120; M=M_('0 0 400 40',W,H); g=blank(W,H); over(g,metal(M('<path d="M2 4H398V36H2Z"/>'),9,GOLD)); tk=M(''.join(f'<path d="M{10+i*9.5:.1f} 5V{12 if i%5 else 18}"/>' for i in range(41)),1.1); g[...,:3]*=(1-.8*tk)[...,None]; save(g,O+'futta.webp',(760,76),82)
def baag():
    # garden bench, champa branch, single flower
    W,H=1080,570; M=M_('0 0 360 190',W,H); g=blank(W,H); gr=grain(W,H,3,(1.3,30))
    def w(p,R=9): 
        m=M(p); drop(g,m,0,5,6,.4); a=lit(m,R,WD,1,sp=.15); a[...,:3]*=(1+.11*gr)[...,None]; over(g,a)
    IR=K('#040604','#1a2214','#3a4830','#90a080','#e8f4d8')
    for cx in (40,320): over(g,metal(M(f'<path d="M{cx} 184V112Q{cx} 96 {cx+(8 if cx<180 else -8)} 88V20M{cx-14} 184H{cx+14}M{cx-22} 92Q{cx-26} 74 {cx} 76"/>',8),10,IR))
    for yy in (22,42,62): w(f'<rect x="20" y="{yy}" width="320" height="14" rx="4"/>')
    w('<path d="M18 104H342L352 118H8Z"/>'); w('<path d="M8 118H352V128H8Z"/>',6); w('<path d="M14 90H346L342 104H18Z"/>',7); save(g,O+'bench.webp',(720,380),82)
    def champa(g,M,cx,cy,k,rot):
        for i in range(5): a=rot+i*72; m=M(f'<path transform="translate({cx} {cy}) rotate({a}) scale({k})" d="M0 4Q-15-8-12-26Q-4-38 10-30Q20-16 0 4Z"/>'); drop(g,m,1,3,3,.28); H,W=m.shape; yy,xx=np.mgrid[0:H,0:W]/3.; q=np.hypot(xx-cx,yy-cy)/(32*k); a_=lit(m,int(26*k)+4,WHT,.9,lo=.3,hi=.55,sp=0); t=sm(.75,.05,q); a_[...,:3]=a_[...,:3]*(1-t[...,None])+a_[...,:3]*hexc('#ffb81c')*t[...,None]*1.02; over(g,a_)
    W,H=240,240; M=M_('0 0 80 80',W,H); g=blank(W,H); champa(g,M,40,42,1.0,8); save(g,O+'champa.webp',(160,160),84)
    W,H=1140,720; M=M_('0 0 380 240',W,H); g=blank(W,H); BK=K('#1a1410','#5a4a3c','#98846c','#d8c8b0'); 
    for p,s in (('M392 20Q300 40 240 90Q200 120 130 118',17),('M300 46Q250 40 200 26Q150 16 96 34',12),('M236 92Q210 140 170 176Q150 194 118 200',11),('M130 118Q96 116 60 104',10),('M170 176Q190 200 200 226',8)): a=lit(M(f'<path d="{p}"/>',s),s+4,BK,1,sp=0); a[...,:3]*=(1+.12*noise(W,H,6,3,s))[...,None]; over(g,a)
    LF=K('#04200a','#1a5a26','#4a9a3a','#a8dc78','#f0ffd0')
    for tx,ty in ((60,104),(96,34),(118,200),(200,226),(130,118),(200,26)):
        for i in range(7): an=i*51+tx; m=M(f'<path transform="translate({tx} {ty}) rotate({an})" d="M4 0Q22-13 52 0Q22 13 4 0Z"/>'); drop(g,m,1,4,4,.35); a=lit(m,16,LF,1,sp=.2); v=M(f'<path transform="translate({tx} {ty}) rotate({an})" d="M6 0H48"/>',1.2); a[...,:3]=a[...,:3]*(1-.5*v[...,None])+hexc('#d8f0a0')*.5*v[...,None]; over(g,a)
        for dx,dy,k in ((-10,-6,.52),(12,4,.56),(-2,13,.46)): champa(g,M,tx+dx,ty+dy,k,tx+dx*9)
    save(g,O+'champa-daal.webp',(760,480),80)
def ghadi():
    W,H=780,1200; M=M_('0 0 260 400',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; st=M('<path d="M88 0H172L178 104H82ZM82 296H178L172 400H88Z"/>'); a=lit(st,26,LT,1,sp=.1); a[...,:3]*=(1+.08*noise(W,H,5,3,3))[...,None]; over(g,a); sw=M('<path d="M94 0L88 100M166 0L172 100M88 300L94 400M172 300L166 400"/>',2)*(np.sin(y*1.3)>0); g[...,:3]=g[...,:3]*(1-sw[...,None])+hexc('#e8c898')*sw[...,None]
    over(g,metal(M('<path d="M244 184H258V216H244Z"/>'),9,GOLD)); lg=M('<path d="M70 116L84 86H100L104 116ZM190 116L176 86H160L156 116ZM70 284L84 314H100L104 284ZM190 284L176 314H160L156 284Z"/>'); over(g,metal(lg,14,GOLD)); m=M('<circle cx="130" cy="200" r="116"/>'); drop(g,m,2,8,10,.4); R=np.hypot(x-130,y-200); h=np.interp(R,[0,96,99,108,114,116],[0,0,8,16,11,0])*3; n=normals(blur(h,2),.7); over(g,np.dstack([ramp(studio(n)+.05,GOLD),m])); f=sm(97,95.5,R); over(g,np.dstack([ramp(.78-.18*R/96,K('#c8b88a','#fbf4de','#ffffff')),f])); tk=M(''.join(f'<path d="M130 {110 if i%5 else 110}V{115 if i%5 else 123}" transform="rotate({i*6} 130 200)"/>' for i in range(60)),1.6)+M(''.join(f'<path d="M130 111V124" transform="rotate({i*30} 130 200)"/>' for i in range(12)),4); tk=np.clip(tk,0,1); g[...,:3]=g[...,:3]*(1-tk[...,None])+hexc('#6a4a10')*tk[...,None]; save(g,O+'haathghadi.webp',(440,677),82)
    for nme,L_,w in (('kaanta-bada',84,5),('kaanta-chhota',58,7)): W,H=60,600; M=M_('0 0 20 200',W,H); g=blank(W,H); over(g,metal(M(f'<path d="M10 {100-L_}L{10+w/2} {92}V112H{10-w/2}V92Z"/>'),4,K('#1a1404','#4a3a10','#a8842a','#f0d88a'))); over(g,metal(M('<circle cx="10" cy="100" r="6"/>'),8,GOLD)); save(g,O+nme+'.webp',(30,300),86)
def samman():
    # tray; garland; shawl with coconut; tea
    W,H=960,180; M=M_('0 0 320 60',W,H); g=blank(W,H); over(g,revolve([12,16,22,32,38],[154,156,150,112,60],160,W,H,SILVER,3.)[0]); over(g,np.dstack([ramp(.5+.25*np.sin(np.linspace(0,11,W))[None].repeat(H,0),SILVER),M('<ellipse cx="160" cy="16" rx="150" ry="11"/>')])); save(g,O+'thaal-chaandi.webp',(640,120),82)
    W,H=720,480; M=M_('0 0 240 160',W,H); y,x=np.mgrid[0:H,0:W]/3.
    # marigold sprite
    S=96; Ms=M_('0 0 32 32',S,S); sp={}
    for nm,cl in (('o',K('#5a1a02','#e06a0a','#ffa82a','#ffe08a')),('y',K('#6a4a02','#e8b010','#ffd84a','#fff4b0'))):
        s=blank(S,S)
        for rr,n_ in ((10,11),(6,8),(2,4)):
            for i in range(n_): a=i/n_*2*np.pi+rr; m=Ms(f'<circle cx="{16+rr*np.cos(a):.1f}" cy="{16+rr*np.sin(a):.1f}" r="5"/>'); drop(s,m,0,1,2,.3); over(s,lit(m,11,cl,1,sp=0))
        sp[nm]=s
    g=blank(W,H); t=np.linspace(0,2*np.pi,30,endpoint=False)
    for i,a in enumerate(t): over(g,sp['o' if i%5 else 'y'],int((120+78*np.cos(a))*3)-48,int((104+34*np.sin(a))*3)-48)
    for i in range(5): over(g,sp['y' if i%2 else 'o'],int((120+(i-2)*9)*3)-48,int((140-abs(i-2)*2)*3)-48)
    save(g,O+'haar.webp',(480,320),82)
    g=blank(W,H); f=grain(W,H,3,(1,1)); 
    for i,(yy,h_) in enumerate(((128,24),(104,26),(80,26))): m=M(f'<path d="M{22+i*4} {yy}H{206-i*3}Q{220-i*3} {yy} {220-i*3} {yy+h_/2}T{206-i*3} {yy+h_}H{22+i*4}Q{12+i*4} {yy+h_/2} {22+i*4} {yy}Z"/>'); drop(g,m,0,4,5,.4); b=np.where((np.abs(x-(196-i*3))<9)[...,None],hexc('#e8b84a'),hexc('#8a1a2a')); b=np.where(((np.abs(x-(196-i*3))<9)&(np.sin(y*1.6)>.3))[...,None],hexc('#8a1a2a'),b); a=cloth(m,22,b,.9,(1+.05*f)[...,None],amb=.42); over(g,a)
    co=K('#1a0c04','#5a3416','#9a6a38','#d8b080'); m=M('<path d="M100 82Q64 74 72 44Q84 14 108 22L114 4L122 22Q146 20 148 48Q148 80 118 84Z"/>'); drop(g,m,2,6,8,.45); a=lit(m,60,co,1,sp=.05); a[...,:3]*=(1+.22*grain(W,H,6,(14,1)))[...,None]; over(g,a); kk=M('<circle cx="104" cy="42" r="8"/>'); over(g,lit(kk,10,K('#5a0410','#d01a2a','#ff7a6a'),1,sp=0)); save(g,O+'shawl.webp',(480,320),82)
    g=blank(W,H); PC=K('#5a6a4a','#d0dcc0','#ffffff','#fff'); over(g,lit(M('<path d="M186 62Q226 60 222 92T180 116"/>',9),12,PC,1)); c,nx,yy=revolve([44,50,84,114,130,136],[62,64,58,40,24,30],122,W,H,PC,3.,1); z=np.sqrt(np.clip(1-nx**2,0,1)); c[...,:3]=ramp(.3+.66*np.clip(nx*-.42+z*.8,0,1),PC); bd=(yy>58)&(yy<64)|(yy>67)&(yy<69); c[...,:3]=np.where(bd[...,None],hexc('#b8862a')*1.05,c[...,:3]); over(g,c); over(g,np.dstack([ramp(np.full((H,W),.8),PC),M('<ellipse cx="122" cy="45" rx="62" ry="10"/>')])); over(g,np.dstack([ramp(.5+.2*np.sin(np.hypot((x-122)/56,(y-46)/8)*6),K('#6a2a0a','#b8642a','#e8a868')),M('<ellipse cx="122" cy="47" rx="54" ry="7.500"/>')])); sc=revolve([134,138,144,150],[84,86,70,36],122,W,H,PC,3.,1); s=sc[0]; s[...,:3]=ramp(.35+.55*np.clip(sc[1]*-.42+np.sqrt(np.clip(1-sc[1]**2,0,1))*.8,0,1),PC); over(g,s); over(g,revolve([120,130,136],[22,24,30],122,W,H,PC,3.)[0]); save(g,O+'pyaala.webp',(480,320),82)
def aur():
    # glass paperweights
    S=480; y,x=np.mgrid[0:S,0:S]; X,Y=(x-240)/230,(y-240)/230; R=np.hypot(X,Y); A=np.arctan2(Y,X); z=np.sqrt(np.clip(1-R*R,0,1))
    for i,cs in enumerate((('#1a5a3a','#7ad89a','#fff6c0'),('#6a3a0a','#f0a83a','#fff0b0'),('#2a3a8a','#7aa8f0','#ffffff'),('#7a1a3a','#f07a9a','#fff0f0'))):
        d=R*1.18; n_=6+i; pet=np.abs(np.cos(A*n_/2+d*2.4)); sw=np.where(d<.30+.46*pet,1,0.); sw=blur(sw.astype(float),2); c=ramp(.2+.5*z,K(cs[0],cs[0],cs[1])); c=c*(1-sw[...,None])+ramp(1-d,K(cs[0],cs[1],cs[2]))*sw[...,None]*1.05; cn=sm(.17,.14,d); c=c*(1-cn[...,None])+hexc(cs[2])*cn[...,None]
        r_=np.random.default_rng(i); b=np.zeros((S,S))
        for q in range(16): bx,by,bs=r_.uniform(-.7,.7),r_.uniform(-.7,.7),r_.uniform(.012,.03); b+=np.exp(-(((X-bx)**2+(Y-by)**2)/bs**2))
        c+=(b*.7)[...,None]; c*=(.55+.6*np.clip(-X*.3-Y*.5+z*.8,0,1))[...,None]; c+=(sm(.82,.98,R)*.35*np.clip(Y+.3,0,1))[...,None]; h1=np.exp(-(((X+.34)/.26)**2+((Y+.50)/.13)**2)*1.6); c+=h1[...,None]*.85; c+=(np.exp(-((X-.36)**2+(Y-.56)**2)/.014)*.4)[...,None]; save(np.dstack([c,sm(1,.99,R)]),O+f'patthar-kaanch{i}.webp',(260,260),82)
    # white sedan with garland
    W,H=600,330; M=M_('0 0 200 110',W,H); g=blank(W,H); YL=K('#6a6a58','#c8c8b4','#fffff4','#ffffff'); m=M('<path d="M10 82Q4 62 22 56L52 50Q66 24 90 22H122Q142 24 154 50L180 56Q196 60 192 82Q190 88 182 88H20Q12 88 10 82Z"/>'); over(g,lit(m,60,YL,1,sp=.2,soft=2)); over(g,lit(M('<path d="M60 50Q72 31 92 30H98V50ZM104 30H120Q136 32 145 50H104Z"/>'),14,K('#0a1a24','#2a5a70','#8ac8d8','#e8fbff'),.8,sp=.4)); ln=M('<path d="M101 28V84M70 60H78M112 60H120M52 52Q48 70 54 86M150 52Q154 70 148 86"/>',1.3); g[...,:3]*=(1-.5*ln)[...,None]; over(g,metal(M('<path d="M4 78H26V84H4ZM174 78H196V84H174ZM20 70H182V72H20Z"/>'),6,SILVER)); over(g,lit(M('<circle cx="187" cy="66" r="6"/>'),14,K('#c8a040','#fff4c0','#fff'),1))
    for cx in (48,152): over(g,lit(M(f'<circle cx="{cx}" cy="88" r="16"/>'),18,BLK,1)); over(g,metal(M(f'<circle cx="{cx}" cy="88" r="9"/>'),18,SILVER))
    save(g,O+'gaadi.webp',(400,220),84)
    # watering can, sapling pot
    W,H=720,600; M=M_('0 0 240 200',W,H); g=blank(W,H); CN=K('#0a140a','#2e4a24','#6a8a4a','#c0d89a','#fff'); over(g,metal(M('<path d="M150 74Q226 40 218 104T160 158M96 60Q126 10 160 58"/>',9),12,CN)); over(g,lit(M('<path d="M84 130L22 74L30 66L92 98Z"/>'),14,CN,1,sp=.3)); over(g,metal(M('<path d="M4 72L32 48L42 62L18 86Z"/>'),14,GOLD)); c,nx,yy=revolve([62,68,170,180],[42,43,50,46],122,W,H,CN,3.,1,add_=.05); over(g,c); over(g,revolve([84,90],[45.5,46],122,W,H,GOLD,3.)[0]); over(g,revolve([154,160],[49.5,50],122,W,H,GOLD,3.)[0]); over(g,np.dstack([np.zeros((H,W,3))+.05,M('<ellipse cx="122" cy="63" rx="40" ry="6"/>')])); save(g,O+'fawwara.webp',(420,350),84)
    W,H=600,900; M=M_('0 0 200 300',W,H); g=blank(W,H); TE=K('#3a1004','#a8482a','#e08a5a','#ffd0a8'); LF=K('#04200a','#1a5a26','#4a9a3a','#a8dc78','#f0ffd0'); over(g,lit(M('<path d="M100 200Q104 130 98 60"/>',8),10,K('#1a1410','#5a4a3c','#98846c','#d8c8b0'),1,sp=0))
    for tx,ty,s in ((98,60,1),(101,110,.8)):
        for i in range(7 if s==1 else 4): an=-160+i*(140/6 if s==1 else 60); m=M(f'<path transform="translate({tx} {ty}) rotate({an}) scale({s})" d="M4 0Q30-17 72 0Q30 17 4 0Z"/>'); drop(g,m,1,4,4,.3); over(g,lit(m,20,LF,1,sp=.2))
    over(g,revolve([190,212,216,286,292],[52,54,48,36,34],100,W,H,TE,3.,1,add_=.05)[0]); over(g,np.dstack([K and ramp(np.full((H,W),.4),K('#1a0c06','#4a2a18','#7a4a2a')),M('<ellipse cx="100" cy="192" rx="48" ry="7"/>')])); save(g,O+'paudha.webp',(330,495),84)
F=dict(bahi=bahi,kalam=kalam,baag=baag,ghadi=ghadi,samman=samman,aur=aur)
for a in sys.argv[1:]: F[a]()
