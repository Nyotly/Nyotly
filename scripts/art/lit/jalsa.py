# lit pieces for the thank-you evening, the open invitation, movie night, prize day and the school picnic
from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
CP=K('#2a0e04','#8a4420','#c8784a','#f4b48a','#fff0e4'); TL=K('#042a2e','#0c5a60','#1a8a90','#90d4d4','#fff'); AP=K('#6a2a0a','#d87a3c','#f8a870','#ffd8b4','#fff8f0'); SL=K('#0c1a26','#2f4a5f','#5f7f98','#b0c8d8','#fff'); OR=K('#4a1602','#c0480a','#f4801c','#ffbe5c','#fff2c8')
def namune():   # eight sample cards: linen, wood, velvet, terrazzo, cane, leather, tile, copper
    W,H=360,900; y,x=np.mgrid[0:H,0:W].astype(float); M=M_('0 0 120 300',W,H); m=np.clip(M('<path d="M10 2H110Q118 2 118 10V290Q118 298 110 298H10Q2 298 2 290V10Q2 2 10 2Z"/>')-M('<circle cx="60" cy="282" r="6"/>'),0,1); r=np.random.default_rng(5)
    def out(i,c): 
        c=c*np.ones((H,W,1)); pap=(y>H-130)|(y<0); c=np.where(pap[...,None],hexc('#fbf7f1')*(1-.03*noise(W,H,3,2,i)[...,None]),c); e=np.exp(-((y-(H-130))/3.)**2)[...,None]*.35; c=c*(1-e); l=lit(m,6,K('#777','#ddd','#fff','#fff'),1,sp=.1)[...,:3]; save(np.dstack([np.clip(c*l*1.02,0,1),m]),O+f'namuna{i}.webp',(240,600),82)
    th=.5+.5*np.sin(x*1.5)*np.sin(y*1.5); n=noise(W,H,2,2,2); out(0,hexc('#d8d2c4')*(.86+.14*th+.05*n+.06*grain(W,H,4,(1,18))*.3+.06*grain(W,H,5,(18,1))*.3)[...,None])
    g=grain(W,H,6,(60,1.6)); rr=np.sin((x+18*np.sin(y/150.)+g*6)/9.); out(1,ramp(.5+.13*g+.14*rr,[(0,'#4a2410'),(.5,'#a8683a'),(1,'#dca874')]))
    v=noise(W,H,60,3,8); out(2,ramp(.42+.22*v+.03*grain(W,H,9,(1,1)),[(0,'#12283a'),(.5,'#2f5a78'),(1,'#8ab4cc')]))
    c=np.ones((H,W,3))*hexc('#eef0ec'); 
    for k in range(210):
        px,py,rad=r.uniform(0,W),r.uniform(0,H),r.uniform(5,17); a=r.uniform(0,3); q=np.abs((x-px)*np.cos(a)+(y-py)*np.sin(a))+.7*np.abs(-(x-px)*np.sin(a)+(y-py)*np.cos(a)); c[q<rad]=hexc(['#c27a4c','#7f9bb1','#2f4a5f','#d8b48a','#9aa89a'][k%5])
    out(3,c)
    u=(x%30)/30.; w=(y%30)/30.; hol=((u-.5)**2+(w-.5)**2)<.075; st=.75+.25*np.sin((x+y)*.55); out(4,np.where(hol[...,None],hexc('#6a4a2a'),hexc('#e4c088')*st[...,None]))
    l=noise(W,H,14,3,11); cr=np.abs(noise(W,H,20,2,12)); out(5,ramp(.5+.14*l-.35*np.exp(-(cr/.05)**2)*.5,[(0,'#3a1608'),(.5,'#9a5430'),(1,'#e0a478')]))
    tu,tv=(x%120)-60,(y%120)-60; rd=np.hypot(tu,tv); an=np.arctan2(tv,tu); pet=rd<(28+18*np.cos(an*8)); gr=(np.abs(tu)>57)|(np.abs(tv)>57); c=np.where(pet[...,None],hexc('#2f4a5f'),hexc('#f4f6f6')); c=np.where((np.abs(rd-56)<3)[...,None],hexc('#c27a4c'),c); c=np.where((rd<10)[...,None],hexc('#c27a4c'),c); c=np.where(gr[...,None],hexc('#c8c4ba'),c); out(6,c)
    b=grain(W,H,14,(1,40)); out(7,ramp(.45+.1*b+.3*np.sin(y/130.+x/300.),[(0,'#6a2e12'),(.4,'#c27a4c'),(.75,'#f4c09a'),(1,'#fff0e2')]))
def kamra():   # santoor, samovar and cup, paint tin, hand-painted knobs
    M,g,L=mk(1200,660,400,220); L('<path d="M86 24H314L388 186H12Z"/>',14,WD,1,.3,0,.1); L('<path d="M96 36H304L368 174H32Z"/>',4,K('#5a2e10','#b8783c','#e8b478','#ffe0b4','#fff'),1,.15,0,.12,.1,2)
    for sx in(-1,1): 
        for k in range(8): t=k/7; L(f'<path d="M{200+sx*(58+t*26):.0f} {44+t*122:.0f}h7v10h-7z"/>',2,WD,1,.3,0,0,.3,2)
    for k in range(24): t=k/23; y=46+t*122; hw=100+t*60; L(f'<path d="M{200-hw:.0f} {y:.0f}H{200+hw:.0f}"/>',1,STL if k%3 else BR,1.2,.5,1.3,0,.35,2)
    for sx in(-1,1):
        for k in range(12): t=k/11; L(f'<circle cx="{200+sx*(110+t*66):.0f}" cy="{44+t*124:.0f}" r="3.200"/>',3,BR,1.2,.6,0,0,.3,2)
    save(g,O+'santoor.webp',(800,440),85)
    M,g,L=mk(330,900,110,300); L('<path d="M52 8Q60 4 62 20L66 210Q88 226 74 246Q56 256 46 238Q40 222 54 210Z"/>',9,WD,1.1,.35,0,.07); save(g,O+'mizrab-santoor.webp',(110,300),86)
    M,g,L=mk(840,960,280,320); over(g,revolve([60,72,90,120,160,200,226,240,250,290,300],[34,44,62,82,86,72,40,34,58,62,62],140,840,960,K('#2a0e04','#8a4420','#d08050','#ffd0a8','#fff4ea'),3.,1.05,sm_=6)[0]); L('<path d="M196 130Q246 128 250 178L262 182V194H238V184Q236 152 200 158Z"/>',10,CP,1.1,.5); L('<path d="M78 120Q26 118 30 168Q32 200 72 192" />',10,CP,1.1,.5,11); L('<ellipse cx="140" cy="60" rx="36" ry="8"/>',6,CP,1,.4); L('<path d="M134 24H146L150 56H130Z"/><circle cx="140" cy="20" r="11"/>',8,BR,1.1,.6); save(g,O+'samovar.webp',(420,480),85)
    M,g,L=mk(480,390,160,130); L('<path d="M16 24H144Q142 92 104 104H56Q18 92 16 24Z"/>',34,K('#5a6a78','#c8d8e4','#f8fbff','#fff'),1,.35); L('<ellipse cx="80" cy="24" rx="64" ry="13"/>',5,IV,1,.2); L('<ellipse cx="80" cy="25" rx="55" ry="9"/>',4,K('#7a3a04','#d08018','#f0b040','#ffe08a','#fff'),1,.4,0,0,.05,1); L('<path d="M56 102H104L112 116H48Z"/>',6,IV,1,.2)
    for x in(40,64,96,120): L(f'<path d="M{x} 52Q{x+9} 62 {x} 74Q{x-9} 62 {x} 52Z"/>',3,SL,1,.2,0,0,.1,1)
    save(g,O+'kahwa.webp',(280,228),86)
    M,g,L=mk(840,840,280,280); L('<path d="M34 96Q140 -46 246 96"/>',5,STL,1.1,.5,6); over(g,revolve([90,98,262,270],[106,104,104,106],140,840,840,SILVER,3.,1.02,sm_=2)[0]); L('<path d="M36 124H244V240H36Z"/>',70,IV,.9,.1); L('<ellipse cx="140" cy="92" rx="105" ry="19"/>',7,STL,1.1,.4); L('<ellipse cx="140" cy="93" rx="92" ry="14"/>',5,CP,1,.3); L('<path d="M58 98Q74 112 74 134Q74 152 66 152Q58 152 58 136Q58 118 46 106ZM96 106Q112 114 110 164Q108 184 100 184Q92 184 92 164Q92 122 84 106Z"/>',8,CP,1.1,.6); save(g,O+'dibba-rang.webp',(500,500),85)
    for i,(c,e) in enumerate(((SL,IV),(CP,IV),(IV,SL),(K('#1a2e24','#4a7460','#8ab49a','#d4ecdc','#fff'),IV))):
        M,g,L=mk(600,600,200,200); L('<circle cx="100" cy="100" r="92"/>',12,BR,1.1,.5); L('<circle cx="100" cy="100" r="80"/>',70,c,1,.7); L('<circle cx="100" cy="100" r="62"/>',2,e,1,.1,3,0,.05,1)
        for k in range(12): L(f'<path transform="rotate({k*30} 100 100)" d="M100 30Q107 38 100 48Q93 38 100 30Z"/>',3,e,1,.1,0,0,.05,1)
        save(g,O+f'latthu{i}.webp',(320,320),86)
def kagaz():   # paper lanterns, balloon, cinema seat, date palm, big medal
    for i,c in enumerate((AP,TL,K('#7a6a4a','#f0dcb8','#fff4e0','#fffcf4','#fff'),OR)):
        W,H=780,900; y,x=np.mgrid[0:H,0:W]/3.; t=(y-26)/248.; R=112*np.sqrt(np.clip(1-(2*t-1)**2,0,1))*.94+18*((t>0)&(t<1)); rib=(t*13)%1; bul=4*rib*(1-rib); pr=R*(.955+.045*bul); m=np.clip((pr-np.abs(x-130))*3+.5,0,1)*(t>0)*(t<1); nx=np.clip((x-130)/np.maximum(pr,.1),-1,1); sh=.42+.34*np.sqrt(np.clip(1-nx**2,0,1))+.2*(rib<.5)*(1-rib*2)-.2*np.clip(rib*2-1,0,1)-.16*nx; g=blank(W,H); drop(g,m,2,10,12,.25); over(g,np.dstack([ramp(np.clip(sh,0,1),c)*(1-.03*noise(W,H,3,2,3))[...,None],m])); M=M_('0 0 260 300',W,H)
        for yy in(18,270): q=M(f'<path d="M92 {yy}H168V{yy+12}H92Z"/>'); drop(g,q,1,4,4,.3); over(g,lit(q,6,WD,1,.05,sp=.3))
        q=M('<path d="M130 4V20M122 282V298M130 282V300M138 282V298"/>',3); over(g,lit(q,3,WD,1)); save(g,O+f'kandeel{i}.webp',(390,450),84)
    M,g,L=mk(780,1080,260,360); y,x=np.mgrid[0:1080,0:780]/3.; m=M('<path d="M130 8Q244 8 246 126Q240 210 160 270H100Q20 210 14 126Q16 8 130 8Z"/>'); drop(g,m,2,10,12,.3); a=np.abs(x-130)/np.maximum(116*np.sqrt(np.clip(1-((y-126)/150)**2,.02,1)),1); seg=(np.arcsin(np.clip(a,0,1))/(np.pi/2)*4.5).astype(int)%2; l=lit(m,110,K('#888','#ddd','#fff','#fff'),1,.03,sp=.2)[...,:3]; over(g,np.dstack([np.clip(np.where(seg[...,None]>0,hexc('#f6a873'),hexc('#146169'))*l,0,1),m])); L('<path d="M36 168Q130 204 224 168L216 190Q130 224 44 190Z"/>',7,IV,1,.15); L('<path d="M102 270L112 308M158 270L148 308M130 272V308"/>',2,WD,1,.2,2.500,0,.1,1); L('<path d="M104 304H156L150 348Q130 354 110 348Z"/>',10,WD,1,.2,0,.16); save(g,O+'gubbara-garam.webp',(420,582),85)
    M,g,L=mk(720,840,240,280); V=K('#2a0406','#8a141c','#c8303a','#f08078','#ffe0d8'); L('<path d="M34 10H206Q220 12 220 28V176H20V28Q20 12 34 10Z"/>',22,V,1,.16,0,.05)
    for x in(62,91,120,149,178): L(f'<path d="M{x} 20V168"/>',3,V,1.1,.1,4,0,.3,3)
    for x in(6,212): L(f'<path d="M{x} 110H{x+22}V268H{x}Z"/>',8,BK,1,.4); L(f'<path d="M{x-2} 102H{x+24}V118H{x-2}Z"/>',6,WD,1.1,.4)
    save(g,O+'kursi-cinema.webp',(400,467),85)
    M,g,L=mk(600,240,200,80); L('<path d="M10 10H190Q198 40 182 66H18Q2 40 10 10Z"/>',24,V,1,.2,0,.05); save(g,O+'gaddi-cinema.webp',(360,144),86)
    M,g,L=mk(900,1260,300,420); L('<path d="M136 150Q142 280 128 414H176Q160 280 166 150Z"/>',14,WD,1,.12,0,.14)
    for k in range(11): L(f'<path d="M{133} {176+k*21}L151 {186+k*21}L169 {176+k*21}"/>',3,WD,1.1,.1,4,0,.35,3)
    for a in(-118,-92,-66,-40,-16,12,38,64,90,116): 
        s=''.join(f'<path d="M{t*11} {-1-((t/12.)**2)*0}L{t*11+20} {-22+t*.7:.1f}L{t*11+9} 0L{t*11+20} {22-t*.7:.1f}Z"/>' for t in range(1,12)); L(f'<g transform="translate(151 146) rotate({a-90}) ">{s}<path d="M0 -2L142 0L0 2Z"/></g>',4,GR,1,.12,0,.05,.3,4)
    L('<path d="M158 164Q206 158 208 178L206 190H164Z" />',2,WD,1,.1,3,0,.1,1); over(g,revolve([186,194,204,222,240,252],[15,14,24,30,24,12],190,900,1260,K('#3a1206','#a04a24','#d8804c','#ffc49a','#fff'),3.,1,sm_=4)[0]); save(g,O+'khejur.webp',(480,672),84)
    M,g,L=mk(900,1200,300,400); L('<path d="M44 2L118 2L176 196H124Z"/><path d="M256 2L182 2L124 196H176Z"/>',9,BL,1,.2,0,.04); L('<path d="M70 2H92L158 196H136Z"/><path d="M230 2H208L142 196H164Z"/>',4,IV,1,.15,0,.04,.1,1); L('<circle cx="150" cy="286" r="104"/>',16,GOLD,1.1,.5); L('<circle cx="150" cy="286" r="86"/>',3,GOLD,1.2,.3,4); L('<path d="M150 222L168 264L214 268L179 297L190 342L150 318L110 342L121 297L86 268L132 264Z"/>',20,GOLD,1.3,.6); L('<path d="M130 178H170V198H130Z"/>',5,GOLD,1.1,.5); save(g,O+'tamga-bada.webp',(450,600),86)
if __name__=='__main__': [globals()[n]() for n in sys.argv[1:]]
