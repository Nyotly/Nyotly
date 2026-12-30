from kit import *
WOOD=K('#1a0a04','#5a2a10','#9a5424','#d08a4a','#f4c888')
def shelf():
    W,H=1200,1640; g=np.zeros((H,W,3))+hexc('#170b06'); r=np.random.default_rng(11); y,x=np.mgrid[0:H,0:W].astype(float)
    cols=['#12807c','#c4512d','#f4b73b','#0c3b40','#e8dcc0','#7a2438','#2a5a9a','#5a7a3a','#d8784a','#3a2a5a','#1a9a8c','#b83a4a','#e8a02a','#284a3a','#f0c8a0']
    rows=5; rh=H//rows
    for j in range(rows):
        y1=(j+1)*rh-34; cx=0
        while cx<W:
            w=int(r.integers(30,74)); w=min(w,W-cx) if W-cx<100 else w; 
            if W-cx-w<30: w=W-cx
            h=int(r.integers(int(rh*.62),int(rh*.86))); c=hexc(cols[r.integers(len(cols))]); y0=y1-h; X=(np.arange(w)+.5)/w*2-1
            nz=np.sqrt(np.clip(1-(X*.94)**2,0,1)); L=.30+.62*np.clip(X*-.42+nz*.78,0,1)+.5*np.exp(-((X+.46)/.13)**2)*.5; b=np.ones((h,w,3))*c*L[None,:,None]; b*=(1+.07*r.standard_normal((h,w)))[...,None]
            gl=ramp(np.clip(.25+.7*np.clip(X*-.42+nz*.78,0,1)+.35*np.exp(-((X+.46)/.13)**2),0,1),GOLD); lt=c.mean()>.62
            for q in ([.07,.09,.86,.88] if r.random()<.7 else [.14,.80]): a=int(h*q); b[a:a+3]=gl*(.45 if lt else 1)
            if r.random()<.6:
                a0,a1=int(h*.2),int(h*r.uniform(.42,.6)); k=max(6,int(w*.2)); lb=hexc(cols[r.integers(len(cols))]) if r.random()<.4 else None
                if lb is not None and not lt: b[a0:a1,3:-3]=(lb*L[None,:,None])[:,3:-3]
                for t in range(a0+10,a1-8,9):
                    if r.random()<.8: b[t:t+4,k:w-k]=b[t:t+4,k:w-k]*.25+gl[k:w-k]*.75*(1 if not lt else .4)
            b[:3]*=.6; g[y0:y1,cx:cx+w]=b; g[y0:y1,cx:cx+2]*=.35; cx+=w
        sh=np.exp(-np.clip(y-(j*rh),0,None)/46)*(y>=j*rh)*(y<y1); g*=(1-.8*sh)[...,None]
        t=np.clip((y-y1)/34,0,1)[y1:y1+34]; gr=grain(W,34,j+3,(1.5,40)); g[y1:y1+34]=ramp(.66-.42*t+.05*gr+.3*(t<.1),WOOD)
    save(solid(g),O+'almari.webp',(960,1312),72)
def seedhi():
    W,H=420,1680; M=M_('0 0 140 560',W,H); g=blank(W,H); MU=K('#2a1004','#8a4a1a','#d88a3a','#ffc878','#ffe8c0'); gr=grain(W,H,4,(30,1.2))
    def w(m,R): a=lit(m,R,MU,.9,sp=.25); a[...,:3]*=(1+.06*gr)[...,None]; return a
    for i in range(9): m=M(f'<path d="M22 {60+i*54}H118V{70+i*54}H22Z"/>'); drop(g,m,0,10,8,.3); over(g,w(m,14)); 
    for p in ('M16 22H32V528H16ZM108 22H124V528H108Z',): m=M(f'<path d="{p}"/>'); over(g,w(m,24))
    over(g,metal(M('<path d="M24 24Q24 4 12 6M116 24Q116 4 104 6"/>',8),12,GOLD)); 
    for cx in (24,116): over(g,metal(M(f'<path d="M{cx-9} 520H{cx+9}V540H{cx-9}Z"/>'),12,GOLD)); m=M(f'<circle cx="{cx}" cy="542" r="16"/>'); over(g,lit(m,30,BLK,1,sp=.4)); over(g,metal(M(f'<circle cx="{cx}" cy="542" r="6"/>'),12,GOLD))
    for i in (0,3,6): 
        for cx in (24,116): over(g,metal(M(f'<circle cx="{cx}" cy="{65+i*54}" r="3.600"/>'),8,GOLD))
    save(g,O+'seedhi.webp',(280,1120),82)
    # lamp clipped to the rail
    W,H=300,270; M=M_('0 0 100 90',W,H); g=blank(W,H); over(g,metal(M('<path d="M14 10Q40 4 50 26"/>',5),8,GOLD)); m=M('<path d="M40 24H62Q84 34 88 66H14Q18 34 40 24Z"/>'); over(g,lit(m,60,K('#4a1204','#c4512d','#ff8a5a','#ffd8c0','#fff'),1,sp=.4)); over(g,np.dstack([np.ones((H,W,3))*hexc('#fff0b0'),M('<ellipse cx="51" cy="67" rx="36" ry="7"/>')])); save(g,O+'batti.webp',(200,180),84)
CL={'lal':K('#2a0606','#8a2414','#d8502c','#ff9a70','#ffe0d0'),'neel':K('#021a1c','#0a5a58','#1a9a94','#7adcd0','#e0fffa'),'peela':K('#4a2a02','#c88410','#ffc03a','#ffe498','#fff8e0'),'baingani':K('#16061e','#4a1e5a','#8a4a9a','#d0a0e0','#f8e8ff')}
IC={'ghar':'<path d="M60 128V84L100 54L140 84V128ZM88 128V104H112V128Z" fill-rule="evenodd"/>','kalam':'<path d="M64 134L72 104L122 54L142 74L92 124ZM112 64L132 84" />','adla':'<path d="M58 78H122V62L146 86L122 110V94H58ZM142 118H78V102L54 126L78 150V134H142Z"/>','tara':'<path d="M100 50L113 84L150 86L121 109L131 146L100 125L69 146L79 109L50 86L87 84Z"/>'}
def cover(col,ic,nme):
    W,H=600,840; M=M_('0 0 200 280',W,H); g=blank(W,H); m=M('<path d="M4 8Q4 4 8 4H190Q196 4 196 10V270Q196 276 190 276H8Q4 276 4 272Z"/>'); a=lit(m,16,CL[col],.7,lo=.2,hi=.42,sp=.1); wv=(np.random.default_rng(2).standard_normal((H,W))*.5+grain(W,H,5,(6,.7))*.5+grain(W,H,6,(.7,6))*.5); a[...,:3]*=(1+.05*wv)[...,None]; y,x=np.mgrid[0:H,0:W]/3.; a[...,:3]*=(1.12-.3*(x*.5+y)/330)[...,None]; a[...,:3]*=(1-.5*np.exp(-((x-20)/2.4)**2))[...,None]; over(g,a)
    fr=M('<rect x="32" y="20" width="150" height="240" rx="6"/><rect x="38" y="26" width="138" height="228" rx="4"/>',1.7); over(g,metal(fr,4,GOLD))
    for sx,sy in ((44,32),(170,32),(44,248),(170,248)): over(g,metal(M(f'<path d="M{sx} {sy-7}L{sx+7} {sy}L{sx} {sy+7}L{sx-7} {sy}Z"/>'),7,GOLD))
    over(g,metal(M(f'<g transform="translate(7 {40 if nme!="kitab" else -10})">{IC[ic]}</g>',0),12,GOLD)); save(g,O+nme+'.webp',(400,560),82)
def kitab(): cover('lal','ghar','kitab')
def jild(): cover('neel','ghar','jild0'); cover('peela','kalam','jild1'); cover('baingani','adla','jild2')
def billi():
    W,H=1080,960; M=M_('0 0 360 320',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); GI=K('#5a2206','#c86a1c','#f4a04a','#ffd498','#fff2dc'); fur=grain(W,H,3,(9,1.1)); fur2=grain(W,H,8,(1.1,8))
    def st(m,R,k,f): a=lit(m,R,GI,1,lo=.22,hi=.52,sp=0,soft=5); a[...,:3]*=(1+.05*(fur if f else fur2)+.04*fur)[...,None]; a[...,:3]*=(1-.34*k*(m>.4))[...,None]; e=nd.map_coordinates(m,[np.clip(np.arange(H)[:,None]+fur*2.4,0,H-1),np.clip(np.arange(W)[None]+fur2*2.4,0,W-1)],order=1); a[...,3]=e; return a
    # a stack of four books
    for i,(yy,x0,x1,c) in enumerate([(272,20,344,'neel'),(230,44,330,'lal'),(192,34,316,'peela')]):
        h=40 if i<2 else 36; pg=M(f'<rect x="{x0+12}" y="{yy+5}" width="{x1-x0-18}" height="{h-10}"/>'); ln=np.sin(y*5.2+noise(W,H,60,2,i)*.4)*.5+.5; over(g,np.dstack([ramp(.55+.3*ln-.25*np.clip((yy+14-y)/14,0,1),K('#a08a60','#e8dcbc','#fffdf4')),pg])); cv=M(f'<path d="M{x1} {yy}H{x0+14}Q{x0} {yy} {x0} {yy+h/2}T{x0+14} {yy+h}H{x1}V{yy+h-6}H{x0+18}Q{x0+10} {yy+h-8} {x0+10} {yy+h/2}T{x0+18} {yy+6}H{x1}Z"/>'); over(g,lit(cv,12,CL[c],1,sp=.2))
    bs=M('<ellipse cx="180" cy="190" rx="140" ry="8"/>'); g[...,:3]*=(1-.55*blur(bs,10))[...,None]
    # body, tail, head
    b=M('<path d="M58 194Q28 150 66 104Q104 62 170 66Q256 66 296 118Q322 160 304 194Q180 200 58 194Z"/>'); sx=np.sin((x*1.0-y*.35)*.17+noise(W,H,90,2,4)*.8); stb=sm(.35,.8,sx)*sm(170,110,y); over(g,st(b,190,stb,1))
    ln_=M('<path d="M210 196Q190 150 236 128" />',3); g[...,:3]*=(1-.35*blur(ln_,4))[...,None]
    tl=M('<path d="M296 176Q330 176 322 190Q300 204 250 196Q200 192 172 192"/>',21); drop(g,tl,0,8,8,.4); over(g,st(tl,34,sm(.3,.7,np.sin(x*.24)),1)); 
    er=M('<path d="M52 106L46 50L92 78ZM146 78L186 48L184 104Z"/>'); over(g,st(er,40,er*0,0)); over(g,lit(M('<path d="M60 96L56 66L82 82ZM156 82L178 64L176 96Z"/>'),12,K('#a84a4a','#f0a0a0','#ffd8d0'),.8,sp=0))
    hd=M('<path d="M116 72Q178 70 190 122Q194 176 116 178Q38 176 42 122Q54 70 116 72Z"/>'); drop(g,hd,6,16,16,.45); sh=sm(.3,.8,np.sin(np.arctan2(y-190,x-116)*13))*sm(112,86,y)+sm(.4,.8,np.sin(y*.34))*sm(38,60,np.abs(x-116))*(y>112)*.8; over(g,st(hd,130,np.clip(sh,0,1),0))
    mz=M('<path d="M116 134Q134 126 146 142Q146 164 116 166Q86 164 86 142Q98 126 116 134Z"/>'); over(g,lit(blur(mz,3),44,K('#c8a880','#fff0dc','#ffffff'),.8,sp=0,soft=4)); over(g,lit(M('<path d="M106 134H126L116 145Z"/>'),9,K('#8a2a2a','#e87a78','#ffc0b8'),1,sp=.4)); ln=M('<path d="M116 145V151M116 151Q108 160 98 154M116 151Q124 160 134 154"/>',2.4); g[...,:3]=g[...,:3]*(1-ln[...,None]*.85)+hexc('#4a1a08')*ln[...,None]*.85
    wh=M('<path d="M92 146L34 138M92 151L36 156M140 146L200 138M140 151L198 156"/>',1.1); g[...,:3]=g[...,:3]*(1-wh[...,None])+wh[...,None]; g[...,3]=np.maximum(g[...,3],wh*.8)
    pw=M('<path d="M62 196Q58 178 80 178Q102 178 98 196ZM112 196Q108 178 130 178Q152 178 148 196Z"/>'); drop(g,pw,0,6,6,.4); over(g,st(pw,36,pw*0,0)); base=g.copy()
    e=M('<path d="M66 122Q79 134 92 122M140 122Q153 134 166 122"/>',4); g[...,:3]=g[...,:3]*(1-e[...,None])+hexc('#3a1406')*e[...,None]; save(g,O+'billi.webp',(810,720),82)
    o=blank(W,H); fr=M('<ellipse cx="79" cy="122" rx="20" ry="18"/><ellipse cx="153" cy="122" rx="20" ry="18"/>'); o[...,:3]=base[...,:3]; o[...,3]=blur(fr,4)*0+fr; over(o,np.dstack([np.ones((H,W,3))*hexc('#2a0e04'),M('<ellipse cx="79" cy="121" rx="17" ry="16"/><ellipse cx="153" cy="121" rx="17" ry="16"/>')])); ey=M('<ellipse cx="79" cy="121" rx="14.500" ry="14"/><ellipse cx="153" cy="121" rx="14.500" ry="14"/>'); over(o,np.dstack([ramp((y-107)/28*.7+.15,K('#2a6a1a','#8ac83a','#e8f48a')),ey])); over(o,np.dstack([np.zeros((H,W,3))+.02,M('<ellipse cx="79" cy="121" rx="6.500" ry="11"/><ellipse cx="153" cy="121" rx="6.500" ry="11"/>')])); over(o,np.dstack([np.ones((H,W,3)),M('<circle cx="75" cy="115" r="3.600"/><circle cx="149" cy="115" r="3.600"/>')])); save(o[int(98*3):int(146*3),int(54*3):int(178*3)],O+'aankh.webp',None,84)
def chhota():
    # date stamp, side view
    W,H=480,660; M=M_('0 0 160 220',W,H); g=blank(W,H); c,nx,yy=revolve([6,14,34,60,78,92,104],[6,22,27,20,12,14,20],80,W,H,K('#2a0a02','#8a3410','#d86a2a','#ffb878','#fff0e0'),3.,.9,add_=.08); over(g,c); over(g,metal(M('<path d="M40 104H120V116H132V176H120V120H40V176H28V116H40Z"/>'),12,SILVER)); 
    for i,cx in enumerate((52,71,90,109)): a,_,_=revolve([124,126,172,174],[8.4,9,9,8.4],cx,W,H,BLK,3.,.9); over(g,a); over(g,lit(M(f'<rect x="{cx-6}" y="{136+i%2*4}" width="12" height="16" rx="2"/>'),3,K('#c8b898','#fff6e4','#fff'),.6,sp=0))
    over(g,metal(M('<path d="M22 172H138V188H22Z"/>'),12,GOLD)); over(g,lit(M('<path d="M28 188H132V198H28Z"/>'),8,K('#4a0a0a','#a82a2a','#f07a6a'),.8)); save(g,O+'mohar.webp',(320,440),84)
    # bookmarks with tassels
    for i,c in enumerate(('lal','neel','peela','baingani')):
        W,H=300,810; M=M_('0 0 100 270',W,H); g=blank(W,H); m=M('<path d="M18 70H82V264H18Z"/>'); a=lit(m,5,CL[c],.6,lo=.3,hi=.36,sp=.05); a[...,:3]*=(1+.05*noise(W,H,3,2,i))[...,None]; over(g,a); over(g,metal(M('<rect x="24" y="77" width="52" height="180" rx="3"/>',1.6),4,GOLD)); over(g,metal(M('<circle cx="50" cy="88" r="6"/>',3),5,GOLD)); over(g,lit(M('<path d="M50 88Q34 66 50 50"/>',2.6),6,GOLD,1)); ts=M('<path d="M40 52Q36 22 34 4H66Q64 22 60 52Z"/>'); a=lit(ts,26,CL[c],1,sp=0); a[...,:3]*=(1+.16*grain(W,H,i+2,(20,1.1)))[...,None]; over(g,a); over(g,metal(M('<path d="M39 44H61V52H39Z"/>'),6,GOLD)); save(g,O+f'nishan{i}.webp',(170,459),82)
    # thick book block standing, seen from the front top: page edges
    W,H=960,240; M=M_('0 0 320 80',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); pg=M('<path d="M14 14H306V74H14Z"/>'); over(g,np.dstack([ramp(.62+.2*np.sin(y*4.4+noise(W,H,80,2,3)*.6)-.3*sm(20,14,y),K('#8a7448','#e0d0a8','#fffbee')),pg])); over(g,lit(M('<path d="M4 8H316V18H4ZM4 68H316V78H4Z"/>'),8,CL['neel'],1)); save(g,O+'mota.webp',(640,160),80)
    # yellow taxi
    W,H=600,330; M=M_('0 0 200 110',W,H); g=blank(W,H); YL=K('#5a3202','#d89008','#ffc420','#ffe88a','#fffbe0'); m=M('<path d="M10 82Q4 62 22 56L52 50Q66 24 90 22H122Q142 24 154 50L180 56Q196 60 192 82Q190 88 182 88H20Q12 88 10 82Z"/>'); over(g,lit(m,60,YL,1,sp=.35,soft=2)); over(g,lit(M('<path d="M60 50Q72 31 92 30H98V50ZM104 30H120Q136 32 145 50H104Z"/>'),14,K('#0a1a24','#2a5a70','#8ac8d8','#e8fbff'),.8,sp=.4)); ln=M('<path d="M101 28V84M70 60H78M112 60H120M52 52Q48 70 54 86M150 52Q154 70 148 86"/>',1.3); g[...,:3]*=(1-.6*ln)[...,None]; over(g,lit(M('<path d="M88 14H116V22H88Z"/>'),6,K('#a83a10','#f07a3a','#ffe0c0'))); over(g,metal(M('<path d="M4 78H26V84H4ZM174 78H196V84H174Z"/>'),6,SILVER)); over(g,lit(M('<circle cx="187" cy="66" r="6"/>'),14,K('#c8a040','#fff4c0','#fff'),1)); over(g,lit(M('<rect x="9" y="61" width="6" height="10" rx="2"/>'),6,K('#6a0a0a','#e03a2a','#ffc0b0')))
    for cx in (48,152): over(g,lit(M(f'<circle cx="{cx}" cy="88" r="16"/>'),18,BLK,1)); over(g,metal(M(f'<circle cx="{cx}" cy="88" r="9"/>'),18,SILVER))
    save(g,O+'taxi.webp',(400,220),84)
    # banker's lamp (shade and foot), chain
    W,H=840,900; M=M_('0 0 280 300',W,H); g=blank(W,H); over(g,revolve([92,120,150,220,244,262,276,284],[5,5,9,6,10,30,56,58],140,W,H,GOLD,3.,1)[0]); over(g,metal(M('<path d="M140 100V60"/>',9),12,GOLD)); m=M('<path d="M42 96Q40 40 80 34H200Q240 40 238 96Q238 102 230 102H50Q42 102 42 96Z"/>'); a=lit(m,90,K('#01160c','#0a5a34','#1fae66','#9af0c0','#f0fff6'),1,sp=.6,soft=3); over(g,a); over(g,metal(M('<path d="M40 96H240V104H40Z"/>'),7,GOLD)); over(g,revolve([24,28,34,38],[4,10,10,14],140,W,H,GOLD,3.)[0]); save(g,O+'lamp.webp',(560,600),84)
    W,H=60,300; M=M_('0 0 20 100',W,H); g=blank(W,H); over(g,metal(M(''.join(f'<circle cx="10" cy="{4+i*6}" r="2.400"/>' for i in range(14))),6,GOLD)); over(g,revolve([84,87,95,99],[2,6,6,2],10,W,H,GOLD,3.)[0]); save(g,O+'zanjeer.webp',(40,200),88)
F=dict(shelf=shelf,seedhi=seedhi,kitab=kitab,jild=jild,billi=billi,chhota=chhota)
for a in sys.argv[1:]: F[a]()
