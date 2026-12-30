from kit import *
BK=K('#3a0e06','#8a301c','#b04a30','#e09a80','#ffece4'); IV=K('#9a8a6a','#ece0c4','#fff8e8','#fff'); RF=K('#1a2a2a','#3f5a5a','#6a8a88','#b8d0cc','#fff'); GN=K('#06220e','#1f5a34','#2f7a4f','#8ac8a0','#f0fff4'); LF=K('#0a2a10','#2a6a34','#4f9a4c','#b0dc90','#f8ffe8'); WD=K('#2a1206','#7a4420','#b87440','#f0c898','#fff4e4'); BR=K('#2e1a04','#9a6414','#dca03c','#ffe09a','#fffbe8'); STL=K('#141418','#5a5a60','#a8a8b0','#f0f0f4','#fff'); SL=K('#0a0c10','#242a30','#3a424a','#6a747e'); SK=K('#4a2410','#a86a40','#d89a6a','#f4c89c'); GD=K('#4a3a10','#8a9a3c','#b0c45c','#e4f0a0')
def school():
    W,H=1320,960; M=M_('0 0 440 320',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=np.dstack([hexc('#5aaede')*(1-np.clip(y/190,0,1))[...,None]+hexc('#eef6ea')*np.clip(y/190,0,1)[...,None],np.ones((H,W))])
    c=noise(W,H,150,4,7); c=sm(.52,.78,c)*sm(150,30,y); g[...,:3]=g[...,:3]*(1-.8*c[...,None])+.8*c[...,None]
    for d,c1,c2 in (('M0 128Q50 66 104 104T200 72T300 100T440 56V320H0Z','#8ab4c8','#b8d4d4'),('M0 156Q70 110 150 140T300 120T440 140V320H0Z','#5a9a80','#8abf94')): m=M(f'<path d="{d}"/>'); a=lit(m,16,K('#20443a',c1,c2,'#e8f4e8'),.7,sp=0); over(g,a)
    def ped(px,py,s,n=1):   # deodar: stacked drooping tiers
        for i in range(5): w=(8+i*6.5)*s; yy=py-62*s+i*13*s; m=M(f'<path d="M{px} {yy-13*s}Q{px+w*.5} {yy} {px+w} {yy+10*s}Q{px+w*.4} {yy+7*s} {px} {yy+13*s}Q{px-w*.4} {yy+7*s} {px-w} {yy+10*s}Q{px-w*.5} {yy} {px} {yy-13*s}Z"/>'); drop(g,m,0,4,4,.25); over(g,lit(m,7,GN,1.1,.05,i+n,sp=0))
    for q in ((22,200,1.3),(54,192,.9),(416,198,1.35),(384,188,1.),(100,176,.7),(350,172,.75)): ped(*q)
    gr=M('<path d="M0 206Q220 190 440 206V320H0Z"/>'); over(g,lit(gr,20,GD,.6,.06,5,sp=0)); L=lambda p,R,cl,k=1,sp=.15,st=0,dr=(2,6,6,.32):(drop(g,(m:=M(p,st)),*dr),over(g,lit(m,R,cl,k,sp=sp)))
    pt=M('<path d="M196 320Q214 250 214 216H228Q230 250 262 320Z"/>'); over(g,lit(pt,10,K('#6a4a20','#c8a878','#ecd4a8','#fff4dc'),.7,.1,sp=0))
    L('<path d="M70 216V128H370V216Z"/>',4,BK,.6,.0); ys=((y-128)//5.5); br=((np.abs(((y-128)%5.5)-.4)<.55)|(np.abs(((x+(ys%2)*6.5)%13)-.4)<.55))*M('<path d="M70 216V128H370V216Z"/>'); g[...,:3]=g[...,:3]*(1-.28*br[...,None])+.28*br[...,None]*hexc('#f0d0b8')
    L('<path d="M54 132L84 98H356L386 132Z"/>',7,RF,1,.3); rl=M(''.join(f'<path d="M{92+i*11} 98L{72+i*12.6} 132"/>' for i in range(25)),1); g[...,:3]*=(1-.25*rl)[...,None]
    L('<path d="M188 132V92L220 66L252 92V132Z"/>',4,BK,.6); L('<path d="M178 96L220 60L262 96L256 101L220 71L184 101Z"/>',5,IV,1); L('<circle cx="220" cy="98" r="11"/>',5,IV,1); over(g,np.dstack([np.ones((H,W,3))*hexc('#3a1a10'),M('<path d="M220 91V98L225 101"/>',2)]))
    for i in range(8):
        px=84+i*34+(20 if i>3 else 0)
        L(f'<path d="M{px} 196V158Q{px+11} 144 {px+22} 158V196Z"/>',4,K('#0a1a24','#2a4a58','#5a8a98','#d0f0f4'),.8,.5); wd=M(f'<path d="M{px} 196V158Q{px+11} 144 {px+22} 158V196ZM{px+11} 150V196M{px} 172H{px+22}"/>',2.2); over(g,lit(wd,2,IV,1))
    L('<path d="M206 216V166Q220 150 234 166V216Z"/>',5,WD,1); ln=M('<path d="M220 157V216"/>',1.4); g[...,:3]*=(1-.6*ln)[...,None]; L('<path d="M196 214H244V220H196Z"/>',2,IV,1); L('<path d="M190 138H250V148H190Z"/>',4,GN,1,.3)
    L('<path d="M66 212H200V218H66ZM240 212H374V218H240Z"/>',3,IV,1)
    # the bell on its post, a sheesham tree and a bench
    L('<path d="M312 268V196H318V204H344V210H318V268Z"/>',3,WD,1); L('<path d="M330 210Q340 212 342 226L347 234H323L328 226Q330 212 336 210Z"/>',7,BR,1.1,.5)
    L('<path d="M112 278Q116 236 106 206L116 200Q124 236 126 278Z"/>',6,WD,1)
    for cx,cy,r in ((84,186,28),(112,166,32),(142,184,27),(124,200,22),(98,204,20)):
        rg=np.random.default_rng(int(cx)); 
        for k in range(15): a=rg.random()*6.28; q=r*np.sqrt(rg.random())*.86; m=M(f'<circle cx="{cx+q*np.cos(a):.1f}" cy="{cy+q*np.sin(a)*.8:.1f}" r="{7+rg.random()*6:.1f}"/>'); drop(g,m,0,2,3,.12); over(g,lit(m,7,LF,1.1,.05,k+1,sp=0))
    L('<path d="M54 268H112V273H54ZM54 256H112V261H54ZM60 273V286H65V273ZM101 273V286H106V273ZM60 250V273H64V250ZM102 250V273H106V250Z"/>',2,GN,1,.3)
    for px,py,s,c1,sk in ((270,292,1,'#2f7a4f',1),(290,296,.84,'#e8e4d8',1),(176,290,.9,'#c8432c',1)):
        cl=K('#1a1a1a',c1,c1,'#ffffff'); L(f'<path d="M{px-5*s} {py}V{py-14*s}H{px+5*s}V{py}H{px+1.5*s}V{py-9*s}H{px-1.5*s}V{py}Z"/>',2,SK,1,.05,0,(1,3,3,.3)); L(f'<path d="M{px-8*s} {py-10*s}Q{px-8*s} {py-28*s} {px} {py-28*s}T{px+8*s} {py-10*s}Z"/>',5,cl,1,.1,0,(1,3,3,.2)); L(f'<circle cx="{px}" cy="{py-34*s}" r="{6*s}"/>',5,K('#0a0604','#2a1812','#4a2e22','#8a6a5a'),1,.1,0,(0,2,2,.2))
    save(g,O+'school.webp',(1100,800),86)
def ghanta():
    W,H=780,960; g,M=blank(W,H),M_('0 0 260 320',W,H); L=lambda p,R,cl,k=1,sp=.3,st=0,mt=0:(drop(g,(m:=M(p,st)),3,8,8,.35),over(g,metal(m,R,cl) if mt else lit(m,R,cl,k,sp=sp)))
    L('<path d="M130 4Q152 4 152 26T130 48T108 26T130 4M130 16Q120 16 120 26T130 36T140 26T130 16Z"/>',7,BR,1,.4,0,1); c,_,_=revolve([44,54,72,120,190,232,252,266,278],[14,40,56,64,78,96,112,116,110],130,W,H,BR,3.,1.08,sm_=16); drop(g,c[...,3],5,14,14,.4); over(g,c)
    for y0 in (84,96,226,246): y,x=np.mgrid[0:H,0:W]/3.; ln=np.exp(-((y-y0-((x-130)/110)**2*-6)/1.1)**2)*(g[...,3]>.6); g[...,:3]*=(1-.42*ln)[...,None]; g[...,:3]=1-(1-g[...,:3])*(1-.3*np.roll(ln,5,0))[...,None]
    L('<ellipse cx="130" cy="290" rx="21" ry="20"/>',18,BR,1,.4,0,1); save(g,O+'ghanta.webp',(520,640),84)
    W,H=1140,630; g,M=blank(W,H),M_('0 0 380 210',W,H); L=lambda p,R,cl,k=1,sp=.3,st=0:(drop(g,(m:=M(p,st)),3,9,9,.4),over(g,lit(m,R,cl,k,sp=sp)))
    for px in (46,318): L(f'<path d="M{px} 14H{px+16}V204H{px}Z"/>',5,K('#0a1a10','#22422e','#3a6248','#8ab89a'),1)
    for y0,h in ((22,64),(94,22)): L(f'<path d="M14 {y0}H366Q372 {y0} 372 {y0+6}V{y0+h-6}Q372 {y0+h} 366 {y0+h}H14Q8 {y0+h} 8 {y0+h-6}V{y0+6}Q8 {y0} 14 {y0}Z"/>',6,GN,1.1,.35); 
    L('<path d="M4 134H376L380 158Q380 164 374 164H6Q0 164 0 158Z"/>',7,GN,1.1,.35); gr=grain(W,H,4,(1.2,40)); g[...,:3]*=(1+.07*gr)[...,None].clip(.8,1.2); ch=(nd.gaussian_filter(np.random.default_rng(9).standard_normal((H,W)),(4,14))); ch=(ch>ch.std()*2.3)*(g[...,3]>.9)*1.; ch=blur(ch,.8); g[...,:3]=g[...,:3]*(1-.8*ch[...,None])+.8*ch[...,None]*hexc('#c89a68'); save(g,O+'bench.webp',(760,420),84)
def dhaal():
    S=480
    for i,(cl,ic) in enumerate(((BK,'M50 62H110V104H50ZM66 62L74 50H86L94 62M80 74A10 10 0 1 0 80.100 74'),(K('#04203a','#1f5a8a','#4a96cc','#c0e4fa','#fff'),'M56 92A15 15 0 0 1 62 66A19 19 0 0 1 98 69A13 13 0 0 1 100 94ZM64 104L58 116M82 104L76 116M100 104L94 116'),(GN,'M50 96V82L58 66H102L110 82V96ZM50 82H110'),(K('#4a2c02','#c07a10','#f0ac30','#ffe4a0','#fffbea'),'M80 50A13 13 0 1 0 80.100 50M52 114Q52 84 80 84T108 114'))):
        g,M=blank(S,S),M_('0 0 160 160',S,S); L=lambda p,R,c2,k=1,sp=.4,st=0,mt=0:(drop(g,(m:=M(p,st)),2,6,6,.35),over(g,metal(m,R,c2) if mt else lit(m,R,c2,k,sp=sp)))
        SH='M80 6Q108 22 144 22V78Q144 126 80 154Q16 126 16 78V22Q52 22 80 6Z'; L(f'<path d="{SH}"/>',8,BR,1,.4,0,1); L(f'<path transform="translate(80 80) scale(.88) translate(-80 -80)" d="{SH}"/>',9,cl,1.1,.4); L(f'<path d="{ic}" stroke-linecap="round" stroke-linejoin="round"/>',2,IV,1,.2,5.5); save(g,O+f'dhaal{i}.webp',(320,320),84)
if __name__=='__main__': {k:v for k,v in globals().items() if callable(v)}[sys.argv[1]]()
