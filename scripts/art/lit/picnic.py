from kit import *
MG=K('#6a2a02','#e08a0a','#ffbe2a','#ffe68a','#fffbe0'); LF=K('#04200a','#1a5a22','#4a9a32','#a8dc6a','#f0ffd0'); CANE=K('#2a1204','#8a5420','#d09a4e','#f4d498','#fff4d8')
def aam(g,M,cx,cy,k,rot=0,blush=True):
    m=M(f'<path transform="translate({cx} {cy}) rotate({rot}) scale({k})" d="M-4-34Q26-40 34-6Q38 26 8 40Q-18 46-32 20Q-42-20-4-34Z"/>'); H,W=m.shape; a=lit(m,int(70*k)*2,MG,1,sp=.3,lo=.16,hi=.6); y,x=np.mgrid[0:H,0:W]/3.
    if blush: b=np.exp(-(((x-cx-14*k)/(22*k))**2+((y-cy+16*k)/(24*k))**2))*.55; a[...,:3]=a[...,:3]*(1-b[...,None])+a[...,:3]*hexc('#ff6a3a')*b[...,None]*1.05
    drop(g,m,2,6,8,.35); over(g,a); return m
def daal():
    # the branch with leaves; single mango; leaf
    W,H=1290,660; M=M_('0 0 430 220',W,H); g=blank(W,H); bk=grain(W,H,3,(1.4,14)); m=M('<path d="M-6 34Q90 12 190 44Q300 78 436 60V88Q300 102 184 66Q90 38-6 66Z"/>'); a=lit(m,34,K('#1a0c04','#5a3418','#96683a','#d0a878'),1,sp=0); a[...,:3]*=(1+.14*bk)[...,None]; over(g,a); r=np.random.default_rng(5)
    for tw in ('M120 40Q126 70 118 96','M216 62Q224 96 214 120','M316 76Q322 104 330 126','M60 40Q50 66 40 80','M390 74Q400 100 396 120'): over(g,lit(M(f'<path d="{tw}"/>',5),7,K('#1a0c04','#5a3418','#96683a'),1,sp=0))
    for i in range(46): 
        cx=r.uniform(0,430); cy=40+cx*.09+r.uniform(-26,34); an=r.uniform(20,160) if r.random()<.7 else r.uniform(-60,20); L=r.uniform(48,78); w=L*.17; m=M(f'<path transform="translate({cx:.0f} {cy:.0f}) rotate({an:.0f})" d="M0 0Q{L*.4:.0f} {-w*1.5:.0f} {L:.0f} 0Q{L*.4:.0f} {w*1.5:.0f} 0 0Z"/>'); drop(g,m,2,6,6,.4); a=lit(m,16,LF,1,sp=.22,lo=.08+.16*r.random(),hi=.56); v=M(f'<path transform="translate({cx:.0f} {cy:.0f}) rotate({an:.0f})" d="M2 0H{L-4:.0f}"/>',1.2); a[...,:3]=a[...,:3]*(1-.5*v[...,None])+hexc('#d8f0a0')*.5*v[...,None]; over(g,a)
    save(g,O+'daal.webp',(860,440),80)
    W,H=300,360; M=M_('0 0 100 120',W,H); g=blank(W,H); over(g,lit(M('<path d="M46 30Q44 14 50 2"/>',4),6,K('#1a0c04','#5a3418','#96683a'),1)); aam(g,M,50,70,1.12,0); save(g,O+'aam.webp',(200,240),84)
    # cut mango: hedgehog
    g=blank(W,H); m=M('<path d="M8 56Q50 30 92 56Q96 104 50 110Q4 104 8 56Z"/>'); over(g,lit(m,40,K('#4a3a02','#a8a01a','#e8c83a','#fff0a0'),1)); y,x=np.mgrid[0:H,0:W]/3.
    for j in range(5):
        for i in range(6):
            cx=14+i*14.4+(j%2)*2; cy=34+j*12+abs(i-2.5)*3.2; m=M(f'<rect x="{cx-6}" y="{cy-6}" width="12" height="13" rx="3"/>'); drop(g,m,0,3,3,.45); over(g,lit(m,12,MG,1,sp=.3))
    save(g,O+'aam-kata.webp',(200,240),84)
def tokri():
    W,H=1080,900; M=M_('0 0 360 300',W,H); y,x=np.mgrid[0:H,0:W]/3.; 
    def weave(m,cx,rx,u=9.,v=8.):
        nx=np.clip((x-cx)/rx,-1,1); th=np.arcsin(nx)*rx; i=np.floor(th/u); fy=(y/v+(i%2)*.5)%1; fx=(th/u)%1; h=np.sin(fy*np.pi)*np.abs(np.sin(np.pi*((y/v+(i%2)*.5)%2)/2))+.0; L=.30+.55*np.sin(fy*np.pi)*(.7+.3*np.sin(fx*np.pi)); L=L*(1-.5*sm(.12,0,np.minimum(fx,1-fx))); z=np.sqrt(np.clip(1-nx**2,0,1)); L=L*(.35+.75*np.clip(nx*-.42+z*.8,0,1)); a=ramp(L*1.25,CANE); a*=(1+.05*noise(W,H,3,2,4))[...,None]; return np.dstack([a,m])
    # inside/back, front body, handle
    g=blank(W,H); bk=M('<ellipse cx="180" cy="124" rx="150" ry="24"/>'); over(g,np.dstack([ramp(.12+.2*sm(110,146,y),CANE),bk])); hn=M('<path d="M48 120Q60 8 180 8T312 120"/>',12); h=lit(hn,18,CANE,1.1); tw=np.sin((np.arctan2(y-120,x-180))*60); h[...,:3]*=(1+.22*tw)[...,None]; over(g,h); save(g,O+'tokri-peeche.webp',(720,600),82)
    g=blank(W,H); m=M('<path d="M30 124Q180 170 330 124L306 270Q300 290 280 290H80Q60 290 54 270Z"/>'); over(g,weave(m,180,156)); rm=M('<path d="M28 122Q180 170 332 122"/>',13); a=lit(rm,18,CANE,1.1); a[...,:3]*=(1+.24*np.sin(x*.62+y*.3))[...,None]; drop(g,rm,0,8,8,.4); over(g,a)
    ck=M('<path d="M96 146Q180 166 262 146L276 196Q258 190 246 206Q228 192 212 210Q196 194 180 212Q162 196 148 210Q132 194 116 206Q104 192 86 198Z"/>'); u=(np.floor((x+y*.04)/9)%2); v=(np.floor(y/9)%2); b=np.where((u+v==2)[...,None],hexc('#b3211a'),np.where((u+v==1)[...,None],hexc('#e07a6a'),hexc('#fffbef'))); drop(g,ck,0,8,10,.45); over(g,cloth(ck,30,b,.8,(1+.12*np.sin(x*.2))[...,None],amb=.45)); save(g,O+'tokri.webp',(720,600),82)
    # things: flask, sandwich, shuttlecock
    W,H=300,540; M=M_('0 0 100 180',W,H); g=blank(W,H); over(g,revolve([44,48,160,170,174],[26,32,32,30,26],50,W,H,K('#2a0404','#8a1410','#d83a2a','#ff9a80','#fff'),3.,1,add_=.05)[0]); over(g,revolve([26,34,44,50],[14,18,20,27],50,W,H,SILVER,3.)[0]); over(g,revolve([4,8,28],[17,20,21],50,W,H,WHT,3.,.9)[0]); over(g,revolve([88,94,118,124],[32.5,33,33,32.5],50,W,H,WHT,3.,.9)[0]); save(g,O+'thermos.webp',(160,288),84)
    W,H=420,300; M=M_('0 0 140 100',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); BR=K('#8a5a20','#e0b070','#fff0d0','#fffaf0'); 
    for dy,cl in ((0,None),(20,K('#1a5a1a','#5aaa3a','#c0ec90')),(30,None),(50,K('#7a1a0a','#e04a2a','#ffb090')),(60,None)):
        if cl is None: m=M(f'<path d="M12 {22+dy}L70 {8+dy*.94}L128 {22+dy}L70 {38+dy}Z"/><path d="M12 {22+dy}L70 {38+dy}L128 {22+dy}V{30+dy}L70 {46+dy}L12 {30+dy}Z"/>'); a=lit(m,16,BR,.7,lo=.35,hi=.4,sp=0); a[...,:3]*=(1-.10*np.clip(noise(W,H,4,3,dy),0,1))[...,None]; cr=M(f'<path d="M12 {22+dy}L70 {38+dy}L128 {22+dy}V{30+dy}L70 {46+dy}L12 {30+dy}Z"/>'); a[...,:3]*=(1-.16*cr)[...,None]; over(g,a)
        else: over(g,lit(M(f'<path d="M12 {26+dy-10}Q22 {40+dy-8} 34 {34+dy-4}Q46 {48+dy-6} 58 {40+dy-2}Q70 {54+dy-8} 82 {40+dy-2}Q94 {46+dy-6} 106 {34+dy-4}Q118 {38+dy-8} 128 {26+dy-10}L70 {42+dy-10}Z"/>',5),9,cl,1))
    save(g,O+'sandwich.webp',(240,171),84)
    W,H=270,330; M=M_('0 0 90 110',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.
    for i in range(9): t=(i-4)/4; m=M(f'<path d="M45 78L{45+t*40-7:.1f} {10+abs(t)*8:.1f}Q{45+t*40:.1f} {2+abs(t)*8:.1f} {45+t*40+7:.1f} {10+abs(t)*8:.1f}Z"/>'); drop(g,m,2,2,3,.25); over(g,lit(m,9,WHT,1,sp=0)); over(g,np.dstack([np.ones((H,W,3))*.72,M(f'<path d="M45 78L{45+t*40:.1f} {10+abs(t)*8:.1f}"/>',1)]))
    over(g,lit(M('<path d="M22 44Q45 52 68 44M28 58Q45 64 62 58"/>',2),3,K('#8a1410','#d83a2a','#ff9a80'))); over(g,lit(M('<path d="M31 76H59Q62 102 45 104Q28 102 31 76Z"/>'),24,K('#8a7a5a','#e8dcc0','#fff','#fff'),1)); over(g,lit(M('<path d="M30 74H60V82H30Z"/>'),5,K('#0a1a4a','#2a4a9a','#8aa8f0'))); save(g,O+'chidiya.webp',(170,208),84)
def rail():
    # racket (front), enamel mug, ant
    W,H=720,1260; M=M_('0 0 240 420',W,H); g=blank(W,H); over(g,np.dstack([np.ones((H,W,3)),M('<g fill="none" stroke="#fff" stroke-width="1.100">'+''.join(f'<path d="M{34+i*10} 20V256M14 {30+i*12}H226"/>' for i in range(18))+'</g>')*M('<ellipse cx="120" cy="134" rx="96" ry="118"/>')*.0+M(''.join(f'<path d="M{30+i*10} 14V256"/>' for i in range(19))+''.join(f'<path d="M20 {22+i*10}H220"/>' for i in range(24)),1)*M('<ellipse cx="120" cy="134" rx="98" ry="120"/>')])); 
    m=M('<ellipse cx="120" cy="134" rx="102" ry="124"/>',11); over(g,metal(m,14,K('#1a0404','#8a1410','#d83a2a','#ffa890','#fff'))); over(g,metal(M('<path d="M120 258V316"/>',9),12,SILVER)); hd=M('<rect x="108" y="310" width="24" height="106" rx="8"/>'); y,x=np.mgrid[0:H,0:W]/3.; a=lit(hd,30,K('#0a1230','#1e2f5c','#4a68a8','#a8c0f0'),1); a[...,:3]*=(1-.3*sm(.8,1,np.sin((y+x*.6)*.62)))[...,None]; over(g,a); save(g,O+'racket.webp',(400,700),82)
    W,H=780,600; M=M_('0 0 260 200',W,H); g=blank(W,H); hn=M('<path d="M196 60Q252 58 246 104T194 146"/>',15); over(g,lit(hn,20,WHT,1,sp=.2)); c,nx,yy=revolve([22,28,178,188],[90,92,86,80],110,W,H,WHT,3.,.9,add_=.04); z=np.sqrt(np.clip(1-nx**2,0,1)); c[...,:3]=ramp(.28+.66*np.clip(nx*-.42+z*.8,0,1)+.2*np.exp(-((nx+.5)/.07)**2),K('#5a6a88','#c8d4e4','#ffffff','#fff')); over(g,c); sp=np.clip(noise(W,H,3,2,8)-1.5,0,1)*c[...,3]; g[...,:3]*=(1-.5*sp)[...,None]; over(g,lit(M('<path d="M18 24Q18 14 110 14T202 24Q200 34 110 34T18 24Z"/>'),7,K('#060c28','#1e2f5c','#4a68c8','#c0d0ff'),1,sp=.4)); over(g,np.dstack([ramp(.2+.5*sm(16,32,y:=np.mgrid[0:H,0:W][0]/3.),K('#5a6a88','#c8d4e4')),M('<ellipse cx="110" cy="23" rx="80" ry="6"/>')])); save(g,O+'mug.webp',(520,400),82)
    W,H=300,180; M=M_('0 0 100 60',W,H); g=blank(W,H); AN=K('#120402','#4a1a0c','#9a4a2a','#f0b090','#fff'); over(g,lit(M('<path d="M44 34L36 54M50 36L52 56M56 34L68 54M44 30L30 44M58 30L74 42M76 22Q84 12 92 14M78 24Q88 20 96 24"/>',2.4),4,AN)); 
    for cx,cy,rx,ry in ((24,28,20,13),(50,30,12,8),(73,27,12,10)): over(g,lit(M(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>'),30,AN,1,sp=.5))
    over(g,np.dstack([np.ones((H,W,3)),M('<circle cx="77" cy="24" r="2.400"/>')])); save(g,O+'cheenti.webp',(150,90),86)
    W,H=150,120; M=M_('0 0 50 40',W,H); g=blank(W,H); a=lit(M('<path d="M6 24Q4 8 20 6Q36 2 44 14Q48 32 30 36Q10 38 6 24Z"/>'),20,CANE,1); a[...,:3]*=(1+.16*noise(W,H,5,3,2))[...,None]; over(g,a); save(g,O+'tukda.webp',(90,72),84)
def gaay():
    W,H=1080,960; M=M_('0 0 360 320',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); BR=K('#2a1206','#8a4a22','#c8824a','#f0c08a','#fff0dc'); CR=K('#8a7058','#e0ccb0','#fff6e8','#ffffff'); f=grain(W,H,3,(8,1)); 
    def st(m,R,cl,sd=3): a=lit(m,R,cl,1,lo=.2,hi=.5,sp=0,soft=5); a[...,:3]*=(1+.05*f)[...,None]; return a
    over(g,st(M('<path d="M108 220Q80 270 84 324H276Q280 270 252 220Z"/>'),90,BR))
    for s in (1,-1):
        T=f'translate(180 0) scale({s} 1) translate(-180 0)'; over(g,metal(M(f'<path transform="{T}" d="M136 74Q92 66 90 18Q106 44 150 56Z"/>'),20,K('#3a2a1a','#a8906a','#f0e0b8','#ffffff'))); er=M(f'<path transform="{T}" d="M124 92Q70 68 36 96Q50 132 122 118Z"/>'); over(g,st(er,30,BR)); over(g,lit(M(f'<path transform="{T}" d="M112 98Q76 84 54 98Q68 116 110 110Z"/>'),14,K('#a84a4a','#f0a8a0','#ffe0d8'),.8,sp=0))
    hd=M('<path d="M180 50Q242 48 246 110Q246 160 226 200Q214 236 180 238Q146 236 134 200Q114 160 114 110Q118 48 180 50Z"/>'); drop(g,hd,0,14,16,.4); over(g,st(hd,110,BR)); bl=M('<path d="M180 52Q206 62 198 110Q194 150 214 190H146Q166 150 162 110Q154 62 180 52Z"/>'); a=st(hd,110,CR); a[...,3]=blur(bl,5); over(g,a); mz=M('<path d="M180 178Q236 176 238 212Q236 252 180 254Q124 252 122 212Q124 176 180 178Z"/>'); drop(g,mz,0,6,12,.3); over(g,lit(mz,60,K('#8a4a4a','#e8a09a','#ffd4cc','#fff'),1,sp=.15,soft=4))
    for cx in (152,208): over(g,lit(M(f'<ellipse cx="{cx}" cy="208" rx="9" ry="7"/>'),10,K('#2a0a0a','#6a2a2a','#a85a5a'),1,sp=0))
    for cx in (138,222): over(g,np.dstack([np.zeros((H,W,3))+np.array([.10,.04,.02]),M(f'<ellipse cx="{cx}" cy="122" rx="13" ry="16"/>')])); over(g,np.dstack([np.ones((H,W,3)),M(f'<circle cx="{cx-4}" cy="115" r="4.600"/><circle cx="{cx+5}" cy="129" r="2"/>')])); over(g,np.dstack([np.zeros((H,W,3))+np.array([.10,.04,.02]),M(f'<path d="M{cx-14} 114L{cx-21} 106M{cx-9} 108L{cx-13} 99M{cx+14} 114L{cx+21} 106M{cx+9} 108L{cx+13} 99"/>',2)]))
    tf=M('<path d="M180 38Q206 44 204 80Q192 68 186 86Q178 70 168 82Q158 68 154 78Q152 46 180 38Z"/>'); over(g,st(tf,24,BR)); 
    rp=M('<path d="M118 262Q180 292 242 262"/>',8); over(g,lit(rp,10,K('#4a0606','#b3211a','#f06a5a'),1)); over(g,metal(M('<path d="M164 276Q164 268 180 268T196 276L202 304H158Z"/>'),26,GOLD)); over(g,metal(M('<circle cx="180" cy="308" r="6"/>'),8,GOLD)); save(g,O+'gaay.webp',(720,640),82)
    W,H=420,120; M=M_('0 0 140 40',W,H); g=blank(W,H); over(g,lit(M('<path d="M8 12Q70 30 132 12Q124 38 70 38T8 12Z"/>'),20,MG,1)); save(g,O+'chhilka.webp',(210,60),84)
F=dict(daal=daal,tokri=tokri,rail=rail,gaay=gaay)
for a in sys.argv[1:]: F[a]()
