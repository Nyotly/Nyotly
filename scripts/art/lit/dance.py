from kit import *
CO=K('#4a0a10','#c8341e','#f2644b','#ffb098','#fff'); PL=K('#1a0418','#5a1a48','#a83a7e','#f0a0d0','#fff')
def ghagra():
    S=1500; y,x=np.mgrid[0:S,0:S]; X,Y=(x-750)/740,(y-750)/740; R=np.hypot(X,Y); A=np.arctan2(Y,X); tw=A+R*.55; N=26
    ph=tw*N; pl=np.cos(ph); edge=.965+.028*np.cos(ph)+.008*np.cos(A*5+1); m=sm(edge,edge-.008,R)
    hgt=(pl*13+np.cos(ph*2+1)*3.2)*sm(.10,.5,R)*(.55+.6*R)-R*R*70; n=normals(blur(hgt*1.6,1.6),.9); L=np.clip(n@np.array([-.42,-.62,.66]),0,1)
    r=R/edge; base=np.ones((S,S,3))*hexc('#f2644b'); pan=((np.floor(ph/(2*np.pi))%2)==0); base=np.where((pan&(r<.70))[...,None],hexc('#e0407a'),base); 
    def band(a,b,c): 
        nonlocal base; k=(r>a)&(r<b); base=np.where(k[...,None],hexc(c),base)
    band(.70,.715,'#ffd878'); band(.715,.80,'#3b1238'); band(.80,.815,'#ffd878'); band(.815,.90,'#f2a02a'); band(.90,.93,'#ffd878'); band(.93,1.1,'#8a1a4a')
    # buti in the plum band, and small ones on the panels
    du=((tw*N*1.0/(2*np.pi))%1)-.5; q=np.hypot(du*2*np.pi*R/N*740,(r-.757)*740); base=np.where((q<20)[...,None],hexc('#ffd878'),base); base=np.where((q<11)[...,None],hexc('#f2644b'),base)
    for rr in (.36,.47,.58): q=np.hypot(du*2*np.pi*R/N*740,(r-rr)*740); base=np.where((q<8.5)[...,None],hexc('#ffe9a8'),base)
    q=np.hypot(du*2*np.pi*R/N*740,(r-.857)*740); base=np.where((q<9)[...,None],hexc('#8a1a4a'),base)
    c=base*(.22+1.02*L)[...,None]; c+=(np.clip(L-.72,0,1)*.7)[...,None]*hexc('#ffd8b0'); c*=(1+.04*grain(S,S,3,(1,1)))[...,None]; c*=(1-.5*np.exp(-(R/.2)**2))[...,None]; save(np.dstack([c,m]),O+'ghagra.webp',(900,900),80)
    # the dancer from above: arms, shoulders, hair, jasmine
    S=900; M=M_('0 0 300 300',S,S); y,x=np.mgrid[0:S,0:S]/3.; g=blank(S,S); SK=K('#4a1e0a','#9a5228','#d08a54','#f4c498','#fff0dc'); BL=K('#1a0418','#5a1a48','#8a2a68','#e08ac0')
    ar=M('<path d="M118 146Q70 132 44 88M182 150Q232 168 252 214"/>',17); drop(g,ar,6,18,16,.5); over(g,lit(ar,24,SK,1,sp=.05)); hd=M('<path d="M44 88Q34 68 40 52M44 88Q44 64 52 48M44 88Q54 70 62 60M252 214Q262 232 258 248M252 214Q254 238 246 252M252 214Q242 234 234 242"/>',6.5); over(g,lit(hd,9,SK,1,sp=.05)); bn=M('<path d="M40 100Q50 96 58 90M44 107Q55 102 62 96M237 206Q247 202 256 196M241 213Q251 209 260 203"/>',4); over(g,metal(bn,6,GOLD))
    sl=M('<path d="M118 146L92 136M182 150L208 160"/>',25); over(g,lit(sl,28,BL,1,sp=.1)); sh=M('<ellipse cx="150" cy="150" rx="52" ry="33" transform="rotate(10 150 150)"/>'); drop(g,sh,3,8,10,.4); over(g,lit(sh,44,BL,1,sp=.1)); 
    hr=M('<circle cx="150" cy="144" r="28"/>'); drop(g,hr,3,9,10,.5); a=lit(hr,60,K('#020102','#120a0c','#3a2824','#8a7068'),1,sp=.2); st=np.sin(np.abs(x-150)*1.3+(y-144)*.1); a[...,:3]*=(1+.25*st)[...,None]; over(g,a); pt=M('<path d="M150 118V146"/>',1.6); g[...,:3]=g[...,:3]*(1-pt[...,None])+hexc('#c8906a')*pt[...,None]; bu=M('<circle cx="150" cy="166" r="14"/>'); over(g,lit(bu,30,K('#020102','#1a1012','#4a3834','#a08880'),1,sp=.3))
    for i in range(15): t=i/15*2*np.pi; m=M(f'<circle cx="{150+17*np.cos(t):.1f}" cy="{166+17*np.sin(t):.1f}" r="4.600"/>'); over(g,lit(m,10,K('#a89a7a','#f4ecd8','#ffffff','#fff'),1,sp=0))
    over(g,metal(M('<circle cx="150" cy="116" r="4"/>'),7,GOLD)); save(g,O+'nartaki.webp',(520,520),84)
def ghungru():
    W,H=1140,780; M=M_('0 0 380 260',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; pd=M('<path d="M20 34Q190 78 360 34L372 176Q190 228 8 176Z"/>'); b=hexc('#8a1a4a')*np.ones((H,W,3)); over(g,cloth(pd,24,b,.7,(1+.07*np.sin(x*1.8)*np.sin(y*1.8))[...,None],amb=.4)); br=M('<path d="M22 40Q190 84 358 40M10 170Q190 222 370 170"/>',6); over(g,metal(br,7,GOLD)); over(g,lit(M('<path d="M20 60Q-6 90 6 130M360 60Q386 90 374 130"/>',7),9,K('#4a0420','#c02a5a','#ff8ab4'),1))
    for r_ in range(4):
        n=11 if r_%2==0 else 10
        for i in range(n):
            t=(i+.5+(0 if n==11 else .5))/11; cx=20+340*t; cy=66+r_*33+44*(1-(2*t-1)**2)*(1+r_*.05)-6; m=M(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="15.500"/>'); drop(g,m,2,7,5,.5); over(g,metal(m,46,GOLD,k=1.1)); s=M(f'<path d="M{cx-9:.1f} {cy+4:.1f}Q{cx:.1f} {cy+10:.1f} {cx+9:.1f} {cy+4:.1f}"/>',2.2); g[...,:3]*=(1-.9*s)[...,None]; over(g,metal(M(f'<circle cx="{cx:.1f}" cy="{cy-14:.1f}" r="4"/>',2),4,GOLD))
    save(g,O+'ghungru.webp',(760,520),82)
def metronome():
    W,H=720,1020; M=M_('0 0 240 340',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; WD=K('#1a0604','#6a2414','#a84a2a','#e8a070','#ffe4cc'); gr=grain(W,H,4,(26,1.2)); bd=M('<path d="M84 16Q120 4 156 16L210 292H30Z"/>'); a=lit(bd,34,WD,1,sp=.3); a[...,:3]*=(1+.09*gr)[...,None]; over(g,a); fc=M('<path d="M98 40H142L184 262H56Z"/>'); a=lit(fc,7,K('#2a0c08','#e0c890','#fff4dc','#ffffff'),.8,sp=0); over(g,a); over(g,metal(M('<path d="M98 40H142L184 262H56Z"/>',3),5,GOLD)); tk=M(''.join(f'<path d="M{112-i*2.2:.1f} {64+i*17}H{128+i*2.2:.1f}"/>' for i in range(6)),1.5); g[...,:3]*=(1-.6*tk)[...,None]; bs=M('<path d="M16 290H224L230 326H10Z"/>'); a=lit(bs,18,WD,1,sp=.3); a[...,:3]*=(1+.09*grain(W,H,5,(1.2,26)))[...,None]; over(g,a); over(g,lit(M('<path d="M24 326H50V336H24ZM190 326H216V336H190Z"/>'),7,BLK)); over(g,metal(M('<rect x="84" y="298" width="72" height="18" rx="4"/>'),8,GOLD)); save(g,O+'laya.webp',(480,680),82)
    W,H=180,840; M=M_('0 0 60 280',W,H); g=blank(W,H); over(g,metal(M('<path d="M30 8V270"/>',4),6,SILVER)); over(g,metal(M('<path d="M14 58H46L40 88H20Z"/>'),16,GOLD)); save(g,O+'lolak.webp',(110,513),84)
def saaz():
    # tabla pair
    W,H=1020,660; M=M_('0 0 340 220',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.
    def head(cx,cy,rx,ry,sx): 
        m=M(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>'); r=np.hypot((x-cx)/rx,(y-cy)/ry); over(g,np.dstack([ramp(.62+.16*sm(1,.8,r)-.12*((r>.80)&(r<.84)),K('#8a6a3a','#e8d4a8','#fff6e0')),m])); ec=np.hypot((x-cx-sx)/(rx*.44),(y-cy)/(ry*.44)); over(g,np.dstack([ramp(.2+.3*np.clip(1-ec,0,1)+.12*np.sin(ec*16),K('#020204','#1a1a22','#5a5a6a')),sm(1,.95,ec)]))
    c,nx,yy=revolve([58,72,110,150,186,200],[76,88,94,82,58,46],110,W,H,SILVER,3.); drop(g,c[...,3],0,10,14,.3); over(g,c)
    for i in range(13): xx=110+82*np.sin((i-6)/6.5*1.45); over(g,lit(M(f'<path d="M{xx:.1f} {62+12*np.cos((i-6)/6.5*1.45):.1f}L{110+(xx-110)*.62:.1f} 186"/>',3.4),4,K('#4a2a10','#b08050','#f0d0a0')))
    over(g,lit(M('<path d="M32 58Q110 92 188 58"/>',13),14,K('#3a1a08','#a86a3a','#e8b888'),1)); head(110,54,80,22,10)
    c,nx,yy=revolve([62,74,120,168,196,202],[50,57,62,66,64,60],252,W,H,K('#1a0804','#6a3016','#b0602e','#f0b080','#ffe8d0'),3.,1,add_=.04); c[...,:3]*=(1+.09*grain(W,H,3,(26,1.2)))[...,None]; over(g,c)
    for i in range(9): xx=252+54*np.sin((i-4)/4.5*1.4); over(g,lit(M(f'<path d="M{xx:.1f} {66+9*np.cos((i-4)/4.5*1.4):.1f}L{252+(xx-252)*1.14:.1f} 184"/>',3.2),4,K('#4a2a10','#b08050','#f0d0a0'))); 
    for i in range(4): xx=212+i*27; over(g,lit(M(f'<rect x="{xx-6}" y="126" width="12" height="24" rx="6"/>'),8,K('#3a1a0a','#c02a4a','#ff9ab0'),1))
    over(g,lit(M('<path d="M200 62Q252 86 304 62"/>',11),12,K('#3a1a08','#a86a3a','#e8b888'),1)); head(252,58,53,15,0); save(g,O+'tabla.webp',(600,388),82)
    # two sticks
    g=blank(W,H)
    for i,(p,c1,c2) in enumerate((('M50 190L290 30','#e0407a','#ffd878'),('M50 30L290 190','#1a9a8c','#fff1d0'))):
        m=M(f'<path d="{p}"/>',17); drop(g,m,2,9,9,.4); t=(x-50)/240; b=np.where((((t*11+(y-110)*.02)%1)<.5)[...,None],hexc(c1),hexc(c2)); n=normals(puff(m,26),1); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); over(g,np.dstack([b*(.3+.95*L)[...,None]+(L[...,None]>.93)*.12,m])); 
        for px,py in ((50,190 if i==0 else 30),(290,30 if i==0 else 190)): over(g,metal(M(f'<circle cx="{px}" cy="{py}" r="11"/>'),18,GOLD))
    save(g,O+'dandi.webp',(600,388),82)
def phool():
    # a rose from above, a jasmine-and-marigold ring, a stage lamp
    S=420; y,x=np.mgrid[0:S,0:S]; X,Y=(x-210)/200,(y-210)/200; R=np.hypot(X,Y); A=np.arctan2(Y,X); g=blank(S,S); M=M_('0 0 140 140',S,S)
    for ring,(n_,rr,sz,off) in enumerate(((6,40,27,0),(5,29,24,.5),(5,18,19,.2),(3,8,13,.6))):
        for i in range(n_): t=(i+off)/n_*2*np.pi; cx,cy=70+rr*np.cos(t),70+rr*np.sin(t); m=M(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{sz*.86:.1f}" ry="{sz}" transform="rotate({np.degrees(t):.0f} {cx:.1f} {cy:.1f})"/>'); drop(g,m,1,4,5,.4); over(g,lit(m,int(sz*2.4),K('#3a020c','#b01030','#ee3a58','#ffb0b8'),1.1,sp=0))
    save(g,O+'gulaab.webp',(220,220),82)
    S=1050; g=blank(S,S); M=M_('0 0 350 350',S,S); WH=K('#8a8a6a','#f0ecd4','#ffffff','#fff'); OR_=K('#5a1a02','#e06a0a','#ffa82a','#ffe08a')
    for i in range(46):
        t=i/46*2*np.pi; 
        for k in range(2): rr=148+(-9 if k else 9); cx,cy=175+rr*np.cos(t+k*.07),175+rr*np.sin(t+k*.07); big=(i%8==0 and k==0)
        cx,cy=175+148*np.cos(t),175+148*np.sin(t); 
        if i%6==0:
            for q in range(12): a=q/12*2*np.pi; m=M(f'<circle cx="{cx+8*np.cos(a):.1f}" cy="{cy+8*np.sin(a):.1f}" r="6.500"/>'); over(g,lit(m,12,OR_,1,sp=0))
            m=M(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="8"/>'); over(g,lit(m,14,OR_,1,sp=0))
        else:
            for q in range(5): a=q/5*2*np.pi+i; px,py=cx+7*np.cos(a),cy+7*np.sin(a); m=M(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="7" ry="4.600" transform="rotate({np.degrees(a):.0f} {px:.1f} {py:.1f})"/>'); drop(g,m,1,2,2,.18); over(g,lit(m,10,WH,1,sp=0))
            over(g,lit(M(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.600"/>'),5,OR_,1))
    save(g,O+'gajra.webp',(640,640),82)
    W,H=480,480; M=M_('0 0 160 160',W,H); g=blank(W,H); over(g,metal(M('<path d="M30 70Q30 18 80 18T130 70"/>',7),9,BLK)); over(g,metal(M('<path d="M72 4H88V24H72Z"/>'),9,SILVER)); m=M('<path d="M50 50Q80 38 110 50L122 122H38Z"/>'); over(g,lit(m,50,BLK,1,sp=.4)); 
    for yy in (62,72,82): over(g,np.dstack([np.zeros((H,W,3))+.02,M(f'<rect x="60" y="{yy}" width="40" height="4" rx="2"/>')]))
    over(g,lit(M('<path d="M34 116H126L132 134H28Z"/>'),9,BLK,1)); 
    for cx in (30,130): over(g,metal(M(f'<circle cx="{cx}" cy="78" r="8"/>'),12,SILVER))
    save(g,O+'batti-manch.webp',(260,260),84)
F=dict(ghagra=ghagra,ghungru=ghungru,metronome=metronome,saaz=saaz,phool=phool)
for a in sys.argv[1:]: F[a]()
