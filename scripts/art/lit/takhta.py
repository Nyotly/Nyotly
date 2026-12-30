from kit import *
RD=K('#5a0c04','#c02616','#e0301e','#ff8a78','#ffe0da'); BL=K('#04123e','#1238a0','#2a62e8','#8ab0ff','#e4edff'); YL=K('#7a5000','#e09a0a','#ffc21a','#ffe48a','#fffbe0'); PL=K('#5a3a1a','#b88448','#e4b878','#f8dcac','#fff6e4'); INK=K('#020203','#16161a','#3a3a42','#9a9aa4','#fff'); STL=K('#1e2228','#5a626a','#a8b0b6','#e4e9ec','#ffffff'); PLA=K('#8a8478','#dcd6ca','#f8f5ee','#fff')
def gr(a,sd=4,s=(2,46),k=.09): H,W=a.shape[:2]; a[...,:3]*=(1+k*grain(W,H,sd,s))[...,None]; return a
def bricks():
    # wooden toy blocks and furniture made of them: arch, square, half round, stool, table, chair
    S=540; M=M_('0 0 180 180',S,S)
    for nm,p,cl in (('gol','<circle cx="90" cy="90" r="82"/>',RD),('chaukor','<rect x="10" y="10" width="160" height="160" rx="5"/>',BL),('tikon','<path d="M90 12L172 164H8Z"/>',YL),('mehraab','<path d="M8 170V90A82 82 0 0 1 172 90V170H126V94A36 36 0 0 0 54 94V170Z"/>',PL)):
        g=blank(S,S); m=M(p); a=lit(m,15,cl,1,sp=.22,lo=.2,hi=.5); over(g,gr(a,5,(1.5,40),.05 if cl is not PL else .10)); save(g,O+f'{nm}.webp',(360,360),84)
    W,H=900,960; M=M_('0 0 300 320',W,H); y,x=np.mgrid[0:H,0:W]/3.
    g=blank(W,H)   # round table, three legs
    for p in ('M92 70L70 306H86L112 70Z','M208 70L230 306H214L188 70Z','M142 78H158V316H142Z'): over(g,gr(lit(M(f'<path d="{p}"/>'),9,PL,1,sp=.15),4,(40,2)))
    t=M('<ellipse cx="150" cy="58" rx="142" ry="42"/>'); b=M('<path d="M8 58V74Q20 116 150 118T292 74V58Q280 100 150 100T8 58Z"/>'); over(g,lit(b,8,RD,1,sp=.3)); over(g,np.dstack([ramp(.42+.22*np.exp(-(((x-104)/80)**2+((y-46)/18)**2)),RD),t])); save(g,O+'mez.webp',(600,640),84)
    g=blank(W,H)   # square stool
    for p in ('M64 110L52 300H72L88 110Z','M236 110L248 300H228L212 110Z','M112 118H128L126 262H112ZM172 118H188V262H176Z'): over(g,gr(lit(M(f'<path d="{p}"/>'),9,PL,1,sp=.15),4,(40,2)))
    over(g,lit(M('<path d="M70 210H230V222H70Z"/>'),6,PL,1)); over(g,np.dstack([ramp(.42+.0*x+.2*np.exp(-(((x-120)/70)**2+((y-76)/20)**2)),BL),M('<path d="M66 52H234L264 100H36Z"/>')])); over(g,lit(M('<path d="M36 100H264V122H36Z"/>'),8,BL,1,sp=.3)); save(g,O+'stool.webp',(600,640),84)
    g=blank(W,H)   # arch chair
    for p in ('M70 200L58 308H74L90 200Z','M230 200L242 308H226L210 200Z'): over(g,gr(lit(M(f'<path d="{p}"/>'),8,PL,1,sp=.15),4,(40,2)))
    bk=M('<path d="M66 196V96A84 84 0 0 1 234 96V196H198V98A48 48 0 0 0 102 98V196Z"/>'); over(g,lit(bk,14,YL,1,sp=.25)); over(g,np.dstack([ramp(.5+.2*np.exp(-(((x-120)/70)**2+((y-196)/14)**2)),YL),M('<path d="M72 176H228L254 214H46Z"/>')])); over(g,lit(M('<path d="M46 214H254V232H46Z"/>'),7,YL,1,sp=.3)); save(g,O+'kursi.webp',(600,640),84)
def auzaar():
    # spirit level, bubble, screwdriver, screw, tape measure, folding chair door plate, paint pot, vada pav, umbrella
    W,H=1140,240; M=M_('0 0 380 80',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); b=M('<rect x="4" y="8" width="372" height="64" rx="9"/>'); over(g,lit(b,13,YL,1,sp=.3)); wn=M('<rect x="130" y="20" width="120" height="40" rx="20"/>'); over(g,lit(M('<rect x="124" y="14" width="132" height="52" rx="26"/>'),7,INK,1,sp=.4)); c=ramp(.55+.35*np.sin(np.clip((y-20)/40,0,1)*3.14),K('#3a6a00','#a8d818','#e8ff7a','#fbffd8')); over(g,np.dstack([c,wn])); tk=M('<path d="M172 20V60M208 20V60"/>',2.4); g[...,:3]*=(1-.8*tk)[...,None]
    for cx in (44,336): over(g,lit(M(f'<circle cx="{cx}" cy="40" r="19"/><circle cx="{cx}" cy="40" r="13"/>'),6,INK,1)); over(g,np.dstack([ramp(.6+.3*np.exp(-((x-cx+4)/4)**2),K('#3a6a00','#a8d818','#e8ff7a','#fbffd8')),M(f'<circle cx="{cx}" cy="40" r="13"/>')]))
    save(g,O+'samtal.webp',(760,160),84)
    W,H=780,540; M=M_('0 0 260 180',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); bd=M('<path d="M58 34H150Q206 36 208 96V160H58Q46 160 46 148V46Q46 34 58 34Z"/>'); drop(g,bd,3,9,10,.4); over(g,lit(bd,20,RD,1,sp=.35)); dk=M('<circle cx="118" cy="98" r="44"/>'); over(g,lit(dk,9,INK,1,sp=.3)); over(g,np.dstack([ramp(.6+.0*x,STL),M('<circle cx="118" cy="98" r="28"/>')])); tp=M('<path d="M206 146H256V160H206Z"/>'); over(g,lit(tp,4,YL,1)); tks=M(''.join(f'<path d="M{a} 146V{154 if i%2 else 151}"/>' for i,a in enumerate(range(210,254,5))),1.2); g[...,:3]*=(1-.8*tks)[...,None]; over(g,metal(M('<path d="M250 142H256V170H250Z"/>'),4,STL)); save(g,O+'feeta.webp',(520,360),84)
    g=blank(W,H); T='rotate(-34 130 90)'; hd=M(f'<path transform="{T}" d="M18 74Q18 68 26 68H96Q104 68 106 76L112 80V100L106 104Q104 112 96 112H26Q18 112 18 106Z"/>'); drop(g,hd,3,9,9,.4); a=lit(hd,22,BL,1,sp=.4); gv=M(''.join(f'<path transform="{T}" d="M30 {yy}H92"/>' for yy in (80,90,100)),3); a[...,:3]*=(1-.4*gv)[...,None]; over(g,a); over(g,metal(M(f'<path transform="{T}" d="M112 85H226L240 81V99L226 95H112Z"/>'),7,STL)); save(g,O+'pechkas.webp',(520,360),84)
    g=blank(W,H); PV=K('#5a2a08','#b86a22','#e8ac62','#ffe0b0','#fff6e4'); wh=K('#a88a5a','#f0dcb4','#fff6e0','#fff'); m=M('<path d="M44 150Q40 104 58 100H202Q220 104 216 150Q214 164 200 164H60Q46 164 44 150Z"/>'); drop(g,m,2,7,8,.35); over(g,lit(m,20,PV,1,.04,3,sp=.1)); over(g,lit(M('<path d="M50 104H210V122H50Z"/>'),9,wh,1,.05,4,sp=.05)); ch=M('<path d="M54 108Q80 100 100 106T150 104T208 108V116Q180 124 150 116T96 118T54 116Z"/>'); over(g,lit(ch,6,K('#4a0a04','#b8280e','#f0603a','#ffc0a0'),1,.14,5,sp=.2)); vd=M('<path d="M68 92Q68 54 130 52T192 92Q190 112 130 114T68 92Z"/>'); drop(g,vd,1,4,5,.35); a=lit(vd,40,K('#4a2404','#a8660e','#e0a02a','#ffd870','#fff4c8'),1,sp=.08); cr=nd.gaussian_filter(np.random.default_rng(4).standard_normal((H,W)),3.2); cr/=cr.std(); a[...,:3]*=(1+.13*cr)[...,None]; over(g,a); tp=M('<path d="M50 78Q46 34 66 28Q130 18 194 28Q214 34 210 78Q200 88 184 82Q130 66 76 82Q60 88 50 78Z"/>'); drop(g,tp,1,5,6,.4); over(g,lit(tp,26,PV,1,.04,6,sp=.12)); cl=M('<path d="M196 150Q222 156 246 134Q250 128 244 126Q222 140 200 138Q188 142 196 150Z"/>'); drop(g,cl,2,5,5,.4); over(g,lit(cl,9,K('#0a2e08','#2a8a20','#7ad050','#e8ffd0'),1,sp=.5)); save(g,O+'vadapav.webp',(520,360),84)
    S=300; M=M_('0 0 100 100',S,S); g=blank(S,S); over(g,metal(M('<circle cx="50" cy="50" r="42"/>'),18,STL,1.1)); sl=M('<path d="M22 50H78M50 22V78"/>',9); g[...,:3]*=(1-.75*sl)[...,None]; save(g,O+'pench.webp',(200,200),84)
    W,H=1080,600; M=M_('0 0 360 200',W,H); g=blank(W,H); b=M('<rect x="6" y="6" width="348" height="188" rx="6"/>'); over(g,gr(lit(b,9,PL,1,sp=.12),6,(2.5,70),.12)); save(g,O+'phatta.webp',(720,400),82)
    # nameplate: brand mark sign half painted wall, ladder
    W,H=420,1200; M=M_('0 0 140 400',W,H); g=blank(W,H)
    for i in range(8): over(g,gr(lit(M(f'<path d="M{26-i*1.2+0:.1f} {40+i*44}H{114+i*1.2:.1f}V{50+i*44}H{26-i*1.2:.1f}Z"/>'),5,PL,1,sp=.15),i+2,(2,30)))
    for p in ('M24 4H36L24 396H10Z','M104 4H116L130 396H116Z'): over(g,gr(lit(M(f'<path d="{p}"/>'),6,PL,1,sp=.15),4,(40,2)))
    save(g,O+'seedhi.webp',(210,600),84)
def chhata():
    S=360; M=M_('0 0 120 120',S,S)
    for i,(cl,p) in enumerate(((BL,'M8 66Q10 14 60 12T112 66Q100 58 86 66Q73 58 60 66Q47 58 34 66Q20 58 8 66Z'),)): g=blank(S,S); over(g,metal(M('<path d="M60 60V100Q60 110 52 110T44 100" />',4),5,STL)); a=lit(M(f'<path d="{p}"/>'),30,cl,1,sp=.3); rb=M('<path d="M60 12Q34 34 34 66M60 12Q86 34 86 66M60 12V66"/>',1.6); a[...,:3]*=(1-.35*rb)[...,None]; over(g,a); save(g,O+'chhata.webp',(240,240),84)
{'bricks':bricks,'auzaar':auzaar,'chhata':chhata}[sys.argv[1]]()
