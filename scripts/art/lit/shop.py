from kit import *
GN=K('#02140c','#0a5a38','#1fa86a','#8ae8b8','#f0fff6'); YL=K('#5a4202','#e0b020','#fbe58a','#fff6c8','#fff'); PW=K('#4a2a0c','#c08a4a','#f0cc94','#fff0d4')
def uljhan():
    # a ball of tangled string
    S=900; y,x=np.mgrid[0:S,0:S]/3.; g=blank(S,S); r=np.random.default_rng(6); M=M_('0 0 300 300',S,S); bs=M('<circle cx="150" cy="150" r="104"/>'); over(g,np.dstack([ramp(np.full((S,S),.22),GN),bs]))
    for i in range(34):
        a,b=r.uniform(.55,1.0),r.uniform(.05,1.0); th=r.uniform(0,np.pi); ph=r.uniform(0,6.28); t=np.linspace(0,2*np.pi*r.uniform(.6,.95),60)+ph; px,py=112*a*np.cos(t),112*np.sqrt(max(.05,1.05-a*a*.6))*b*np.sin(t); X,Y=150+px*np.cos(th)-py*np.sin(th),150+px*np.sin(th)+py*np.cos(th); d='M'+'L'.join(f'{u:.1f} {v:.1f}' for u,v in zip(X,Y)); m=M(f'<path d="{d}"/>',6.4); drop(g,m,2,5,5,.42); q=lit(m,9,GN,1,sp=.15); tw=np.sin((x+y*.9)*1.5+i); q[...,:3]*=(1+.16*tw)[...,None]; sh=np.clip(1.12-.5*np.hypot(x-128,y-118)/112,.45,1.15); q[...,:3]*=sh[...,None]; over(g,q)
    save(g,O+'uljhan.webp',(560,560),80)
    W,H=1200,42; M=M_('0 0 400 14',W,H); g=blank(W,H); q=lit(M('<path d="M0 7H400"/>',6.4),9,GN,1,sp=.15); xx=np.mgrid[0:H,0:W][1]/3.; yy=np.mgrid[0:H,0:W][0]/3.; q[...,:3]*=(1+.16*np.sin((xx+yy*.9)*1.5))[...,None]; over(g,q); save(g,O+'seedha.webp',(800,28),84)
def kaagaz():
    # crumpled paper ball, wire basket back and front
    S=480; y,x=np.mgrid[0:S,0:S]; r=np.random.default_rng(3); X,Y=(x-240)/215,(y-240)/215; an=np.arctan2(Y,X); rad=1+.05*np.sin(an*5+1)+.05*np.sin(an*9)+.03*np.sin(an*17+2); m=sm(rad,rad-.012,np.hypot(X,Y)); P=r.uniform(-1.1,1.1,(46,2)); h=np.full((S,S),9.); 
    for px,py in P: s1,s2=r.uniform(-.9,.9,2); h=np.minimum(h,np.abs((X-px)*s1+(Y-py)*s2)*1.4+np.hypot(X-px,Y-py)*.8)
    H=h*150-np.hypot(X,Y)**2*95; n=normals(blur(H,1.4),.62); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); c=ramp(.16+.82*L,K('#5a6068','#b8bec4','#f4f4f0','#ffffff')); save(np.dstack([c,m]),O+'gola.webp',(260,260),80)
    W,H=900,840; M=M_('0 0 300 280',W,H); 
    def wire(p,s,g): over(g,metal(M(f'<path d="{p}"/>',s),max(3,int(s*2.4)),K('#06080a','#22282c','#5a646a','#c0ccd2','#fff')))
    g=blank(W,H); wire('M20 34A130 24 0 0 1 280 34',7,g); wire(''.join(f'M{20+i*20} {34-24*np.sin(np.pi*i/13):.0f}L{62+i*13.5:.0f} {262-12*np.sin(np.pi*i/13):.0f}' for i in range(14)),2,g); g[...,:3]*=.6; save(g,O+'dabba-peeche.webp',(600,560),82)
    g=blank(W,H); wire(''.join(f'M{20+i*20} {34+24*np.sin(np.pi*i/13):.0f}L{62+i*13.5:.0f} {262+12*np.sin(np.pi*i/13):.0f}' for i in range(14)),3.2,g)
    for t in (.25,.5,.75): x0,x1=20+42*t,280-42*t; yy=34+228*t; wire(f'M{x0:.0f} {yy:.0f}Q150 {yy+44*(1-t*.4):.0f} {x1:.0f} {yy:.0f}',3.2,g)
    wire('M62 262Q150 288 238 262',7,g); wire('M20 34A130 24 0 0 0 280 34',8,g); save(g,O+'dabba-aage.webp',(600,560),82)
def kalamdaan():
    # pencil (long, blank for a name), eraser, markers x4
    W,H=1260,150; M=M_('0 0 420 50',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H)
    band=np.where(y<17,.40,np.where(y<33,.66,.30)); b=M('<path d="M44 7H372V43H44Z"/>'); c=ramp(band+.05*np.exp(-((y-19)/1.6)**2)*4+.02*grain(W,H,3,(.6,30)),GN); over(g,np.dstack([c,b])); wd=M('<path d="M46 7Q54 12 46 17Q56 25 46 33Q54 38 46 43L8 29V21Z"/>'); over(g,np.dstack([ramp(.5+.28*(1-np.abs(y-18)/22)+.05*grain(W,H,5,(1,20)),PW),wd])); over(g,lit(M('<path d="M20 25.500L2 25L20 20Z"/><path d="M20 20V30L2 25Z"/>'),8,BLK,1)); over(g,metal(M('<path d="M372 6H396V44H372Z"/>'),16,GOLD)); 
    for xx in (376,383,390): g[...,:3]*=(1-.35*M(f'<path d="M{xx} 6V44"/>',1.4))[...,None]
    over(g,lit(M('<path d="M396 7H410Q418 8 418 25T410 43H396Z"/>'),20,K('#6a1a2a','#e07a8a','#ffb8c0','#ffe8ea'),1)); save(g,O+'pencil.webp',(840,100),84)
    W,H=540,300; M=M_('0 0 180 100',W,H); g=blank(W,H); over(g,lit(M('<path d="M14 30L36 12H168L158 74L134 90H8Z"/>'),14,K('#8a8a88','#dcdcd8','#ffffff','#fff'),.8,sp=0)); over(g,lit(M('<path d="M64 26L78 12H168L158 74L136 90H54Z"/>'),12,GN,.8,sp=.1)); save(g,O+'rabar.webp',(330,183),84)
    for i,cl in enumerate((GN,K('#4a1a02','#d86a0a','#ffa03a','#ffd8a0','#fff'),K('#04203a','#0a6ab8','#3aa8f0','#b0e0ff','#fff'),K('#4a0220','#c01a5a','#f05a90','#ffc0d8','#fff'))):
        W,H=840,150; M=M_('0 0 280 50',W,H); g=blank(W,H); over(g,lit(M('<path d="M4 21L18 17V33L6 27Z"/>'),8,cl,1)); over(g,lit(M('<path d="M16 14H40V36H16Z"/>'),18,WHT,1)); over(g,lit(M('<path d="M38 6H266Q274 8 274 25T266 44H38Z"/>'),36,K('#6a7078','#d0d4d8','#ffffff','#fff'),1,sp=.3)); over(g,lit(M('<path d="M78 6H224V44H78Z"/>'),36,cl,1,sp=.3)); over(g,lit(M('<path d="M262 6Q274 8 274 25T262 44Z"/>'),16,cl,1)); save(g,O+f'marker{i}.webp',(560,100),84)
def soch():
    # a clear bulb; wood blackboard duster
    W,H=420,600; M=M_('0 0 140 200',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); m=M('<path d="M70 6Q130 8 130 66Q128 98 104 122Q98 132 98 146H42Q42 132 36 122Q12 98 10 66Q10 8 70 6Z"/>'); d=nd.distance_transform_edt(m>.5)/3; al=m*(.10+.62*sm(9,0,d)); a=np.dstack([np.ones((H,W,3))*np.array([.92,.97,1.0]),al]); over(g,a); h1=np.exp(-(((x-40)/11)**2+((y-50)/26)**2)); g[...,:3]=np.maximum(g[...,:3],h1[...,None]); g[...,3]=np.maximum(g[...,3],h1*.85*m); over(g,revolve([142,146,178,186,196],[30,31,30,22,10],70,W,H,GOLD,3.)[0])
    for yy in (152,160,168,176): g[...,:3]*=(1-.4*M(f'<path d="M39 {yy}Q70 {yy+6} 101 {yy}"/>',2.4))[...,None]
    save(g,O+'bulb.webp',(280,400),84)
    W,H=720,300; M=M_('0 0 240 100',W,H); g=blank(W,H); over(g,lit(M('<path d="M14 56H226V92H14Z"/>'),12,K('#2a3134','#6a7478','#a8b4b8','#e0e8ea'),1,sp=0)); a=lit(M('<path d="M10 24Q10 14 24 12H216Q230 14 230 24V60H10Z"/>'),20,PW,1,sp=.1); a[...,:3]*=(1+.08*grain(W,H,3,(1.2,28)))[...,None]; over(g,a); save(g,O+'duster.webp',(440,183),82)
F=dict(uljhan=uljhan,kaagaz=kaagaz,kalamdaan=kalamdaan,soch=soch)
for a in sys.argv[1:]: F[a]()
