from kit import *
DN=K('#081424','#1a3452','#2b4f74','#6a96c0','#dcecfc'); TN=K('#2a1204','#7a4418','#c98548','#f0c08a','#fff0dc'); RD=K('#3a0804','#a02a18','#d8452f','#f68a74','#ffe4dc'); IV=K('#8a7a5a','#e4d8bc','#fffaf0','#fff'); EB=K('#040506','#16191e','#3a4048','#a8b2bc','#fff'); STL=K('#141c24','#54626e','#a4b2be','#ecf2f8','#fff'); MT=K('#06302a','#2a8a78','#7ad0bc','#d4fff2','#fff'); BR=K('#3a2204','#a8741a','#f0bc4a','#fff0b8','#fff'); GL=K('#4a1804','#a85418','#e09a4a','#ffd898')
def skutar():
    W,H=1200,960; M=M_('0 0 400 320',W,H); y,x=np.mgrid[0:H,0:W]/3.
    def tyre(g,cx,cy):
        m=M(f'<circle cx="{cx}" cy="{cy}" r="42"/>'); drop(g,m,2,5,6,.35); d=np.hypot(x-cx,y-cy); over(g,lit(np.clip(m-(d<22),0,1),11,EB,1,sp=.3)); over(g,metal(M(f'<circle cx="{cx}" cy="{cy}" r="23"/>'),12,STL)); over(g,lit(M(f'<circle cx="{cx}" cy="{cy}" r="8"/>'),7,RD,1,sp=.4))
    g=blank(W,H); tyre(g,82,262); tyre(g,318,262)
    over(g,metal(M('<path d="M322 262L300 128" />',12),6,STL)); over(g,lit(M('<path d="M298 80L322 224L304 232L276 96Z"/>'),12,MT,1,sp=.3))
    fl=M('<path d="M146 236H300Q312 250 296 256H146Z"/>'); over(g,lit(fl,9,EB,1)); lg=M('<path d="M270 92Q290 84 300 104L326 212Q316 246 286 250Q270 180 262 110Z"/>'); drop(g,lg,3,4,8,.35); over(g,lit(lg,18,MT,1.1,sp=.35))
    bd=M('<path d="M26 218Q30 150 96 146L190 150Q204 190 180 244Q164 258 134 254Q126 210 84 210Q50 212 40 238Q24 240 26 218Z"/>'); drop(g,bd,2,6,9,.4); over(g,lit(bd,34,MT,1.1,sp=.4)); over(g,metal(M('<path d="M44 196Q90 168 186 188" />',4),3,STL)); se=M('<path d="M58 146Q62 122 92 124L196 126Q214 128 208 148Q130 156 58 146Z"/>'); drop(g,se,0,6,6,.4); over(g,lit(se,14,K('#1a0a04','#5a2c14','#8e5230','#d09a70','#fff0e0'),1,sp=.25)); ln=M('<path d="M66 140Q130 146 202 140"/>',1.6); g[...,:3]=g[...,:3]*(1-.7*ln[...,None])+hexc('#f0d8b8')*.7*ln[...,None]
    hd=M('<path d="M262 64Q280 44 314 56Q330 70 316 96Q290 106 268 92Z"/>'); drop(g,hd,2,5,7,.35); over(g,lit(hd,20,MT,1.1,sp=.4)); over(g,metal(M('<ellipse cx="318" cy="76" rx="11" ry="17"/>'),9,STL)); over(g,lit(M('<ellipse cx="320" cy="76" rx="7" ry="13"/>'),9,K('#a87a18','#ffd860','#fff4c0','#fff'),1,sp=.6)); over(g,metal(M('<path d="M286 60L256 46" />',6),4,STL)); over(g,lit(M('<path d="M262 48L236 40" />',12),7,EB,1)); over(g,metal(M('<path d="M296 54Q300 30 280 18" />',3),3,STL)); over(g,metal(M('<ellipse cx="272" cy="16" rx="17" ry="12"/>'),9,STL))
    pl=M('<path d="M12 196H34V226H12Z"/>'); over(g,lit(M('<path d="M16 214Q14 200 28 198V222Q16 226 16 214Z"/>'),7,RD,1,sp=.6)); save(g,O+'skutar.webp',(800,640),84)
    W,H=480,300; M=M_('0 0 160 100',W,H); g=blank(W,H); over(g,metal(M('<path d="M18 26L122 62" />',12),7,STL)); over(g,metal(M('<circle cx="18" cy="26" r="15"/>'),12,STL)); m=M('<path d="M106 52H152Q158 60 152 68H106Q100 60 106 52Z"/>'); drop(g,m,1,5,5,.4); a=lit(m,9,EB,1,sp=.4); over(g,a); ln=M('<path d="M114 54V66M122 54V66M130 54V66M138 54V66M146 54V66"/>',2); g[...,:3]*=(1-.6*ln)[...,None]; save(g,O+'kick.webp',(320,200),86)
def jeb():
    W,H=840,900; M=M_('0 0 280 300',W,H); y,x=np.mgrid[0:H,0:W]/3.; r=np.random.default_rng(3); g=blank(W,H); pk=M('<path d="M14 24H266V250L140 292L14 250Z"/>'); tex=1+.13*grain(W,H,3,(.8,5))+.10*grain(W,H,4,(5,.8))
    a=lit(pk,9,DN,1,sp=0,soft=2.5); a[...,:3]*=tex[...,None]; drop(g,pk,3,8,9,.4); over(g,a); 
    st=[(p,q) for p,q in (('M24 60V244L140 280L256 244V60',0),('M30 60V240L140 273L250 240V60',0),('M24 58H256M24 66H256',0))]
    for d,_ in st: s=M(f'<path d="{d}" stroke-dasharray="6 5"/>',2); g[...,:3]=g[...,:3]*(1-s[...,None])+hexc('#f0a24a')*s[...,None]
    hm=M('<path d="M14 24H266V56H14Z"/>'); sh=blur(hm,14); a=lit(hm,8,DN,1.1,sp=0,soft=2.5); a[...,:3]*=tex[...,None]; over(g,a); over(g,metal(M('<circle cx="140" cy="100" r="11"/>'),8,BR)); save(g,O+'jeb.webp',(560,600),84)
    W,H=780,300; M=M_('0 0 260 100',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H)
    for cx in (70,190): gl=M(f'<path d="M{cx-44} 30Q{cx-44} 16 {cx-28} 16H{cx+30}Q{cx+46} 16 {cx+44} 34Q{cx+38} 78 {cx} 78Q{cx-38} 78 {cx-44} 30Z"/>'); g=over(g,np.dstack([np.ones((H,W,3))*hexc('#dff0f8'),gl*.35])); fr=M(f'<path d="M{cx-44} 30Q{cx-44} 16 {cx-28} 16H{cx+30}Q{cx+46} 16 {cx+44} 34Q{cx+38} 78 {cx} 78Q{cx-38} 78 {cx-44} 30Z"/>',9); over(g,lit(fr,6,EB,1,sp=.6)); 
    over(g,lit(M('<path d="M112 34Q130 20 148 34" />',9),6,EB,1,sp=.5)); over(g,np.dstack([np.ones((H,W,3)),M('<path d="M44 34L62 26L44 60ZM164 34L182 26L164 60Z"/>')*.5])); save(g,O+'chashma.webp',(520,200),86)
    W,H=150,780; M=M_('0 0 50 260',W,H); g=blank(W,H); over(g,lit(M('<path d="M15 14Q25 4 35 14V256H15Z"/>'),13,K('#1a0408','#6a1420','#b02a3a','#f07a84','#ffe4e4'),1,sp=.7)); over(g,metal(M('<path d="M13 116H37V126H13ZM31 18H38V96Q38 104 33 104V24H31Z"/>'),4)); save(g,O+'kalam.webp',(100,520),86)
def khana():
    W,H=780,540; M=M_('0 0 260 180',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H)
    for cx in (92,172):
        c,_,_=revolve([26,34,60,130,150,156],[33,34,30,24,25,22],cx,W,H,GL,3.,1.05,sm_=18); drop(g,c[...,3],2,7,9,.35); over(g,c); gl=M(f'<path d="M{cx-34} 26L{cx-25} 156H{cx+25}L{cx+34} 26"/>',3); over(g,np.dstack([np.ones((H,W,3)),gl*.75])); rib=M(''.join(f'<path d="M{cx+a*1.0} 96L{cx+a*.86} 152"/>' for a in range(-22,23,9)),2.4); g[...,:3]=g[...,:3]+.18*rib[...,None]; over(g,np.dstack([np.ones((H,W,3)),M(f'<path d="M{cx-22} 36L{cx-17} 146"/>',5)*.55])); over(g,lit(M(f'<ellipse cx="{cx}" cy="34" rx="31" ry="7"/>'),7,K('#7a3a10','#c87a34','#f0b878','#fff0d8'),.8)); 
    over(g,lit(M('<path d="M120 164Q112 150 124 142Q130 128 142 138Q156 134 154 148Q164 156 152 164Z"/>'),12,K('#5a3a14','#b8894a','#e8c488','#fff4dc'),1,.12)); save(g,O+'chai.webp',(520,360),84)
    g=blank(W,H); pl=M('<ellipse cx="130" cy="122" rx="122" ry="46"/>'); drop(g,pl,2,9,9,.35); over(g,metal(pl,20,STL)); over(g,metal(M('<ellipse cx="130" cy="118" rx="104" ry="36"/>'),7,STL))
    for k in range(3):
        cy=112-k*13; m=M(f'<path d="M{44+k*4} {cy}Q46 {cy-28} 130 {cy-32}Q214 {cy-28} {216-k*3} {cy}Q212 {cy+24} 130 {cy+26}T{44+k*4} {cy}Z"/>'); drop(g,m,1,5,5,.4); n1=np.clip(grain(W,H,9+k,(7,9)),0,3); a=lit(m,13,K('#6a3a0c','#c08436','#f0c878','#fff0c4'),1,.10,k); a[...,:3]*=(1-.24*sm(.9,1.7,n1))[...,None]; over(g,a)
    m=M('<path d="M108 58L138 50L156 62V74L126 82L108 70Z"/>'); drop(g,m,1,4,5,.4); a=lit(m,8,K('#c8983a','#f8dc84','#fff6cc','#fff'),1,sp=.3); over(g,a); g[...,:3]*=(1-.12*M('<path d="M126 70L156 62V74L126 82Z"/>'))[...,None]; save(g,O+'paratha.webp',(520,360),84)
    g=blank(W,H); m=M('<path d="M44 124Q36 30 128 20Q212 22 220 104Q222 128 206 132L148 134Q140 158 108 160Q58 158 44 124Z"/>'); drop(g,m,3,8,9,.4); over(g,lit(m,54,RD,1.1,sp=.6)); vs=M('<path d="M126 78Q176 58 220 86Q226 116 208 126L140 130Q118 112 126 78Z"/>'); over(g,lit(vs,18,K('#04080e','#1a2a3a','#4a6a84','#c4e0f4','#fff'),1.1,sp=.7)); s=M('<path d="M62 60Q100 24 160 28"/>',8); over(g,lit(s,5,IV,1)); over(g,metal(M('<circle cx="124" cy="104" r="9"/>'),7,STL)); over(g,lit(M('<path d="M70 146Q92 176 128 156" />',7),4,EB,1)); save(g,O+'topi.webp',(520,360),84)
def auzaar():
    W,H=330,600; M=M_('0 0 110 200',W,H)
    L={'panna':(('<path d="M42 58Q22 42 28 14L48 34H62L82 14Q88 42 68 58V146Q84 160 74 182L62 170H48L36 182Q26 160 42 146Z"/>',STL,12,1),),
       'pechkas':(('<path d="M50 14H60V96H50Z"/>',STL,6,1),('<path d="M47 6H63L60 20H50Z"/>',STL,5,1),('<path d="M38 96Q55 86 72 96Q66 116 74 140Q78 184 55 190T36 140Q44 116 38 96Z"/>',RD,20,0)),
       'hathauda':(('<path d="M48 40H62L66 186Q55 194 44 186Z"/>',TN,10,0),('<path d="M22 22H72Q92 20 96 44Q86 38 74 50H22Q14 36 22 22Z"/>',EB,13,1)),
       'plas':(('<path d="M50 78Q22 110 26 184Q34 194 42 184Q42 124 62 92Z"/>',K('#04243a','#1a5f9a','#4aa0dc','#c4e8ff','#fff'),10,0),('<path d="M60 78Q88 110 84 184Q76 194 68 184Q68 124 48 92Z"/>',K('#04243a','#1a5f9a','#4aa0dc','#c4e8ff','#fff'),10,0),('<path d="M42 84Q34 66 44 14L53 10V60H57V10L66 14Q76 66 68 84Q55 98 42 84Z"/>',STL,11,1),('<circle cx="55" cy="76" r="8"/>',STL,6,1))}
    for n,P in L.items():
        g=blank(W,H)
        for p,cl,R,mt in P: m=M(p); drop(g,m,2,5,5,.4); over(g,metal(m,R,cl) if mt else lit(m,R,cl,1,sp=.35))
        save(g,O+n+'.webp',(220,400),86)
    W=H=300; M=M_('0 0 100 100',W,H)
    for n,cl,cc in (('striker',IV,'#d8452f'),('goti-kaali',EB,'#8a94a0'),('goti-laal',RD,'#ffd0c0')): g=blank(W,H); over(g,lit(M('<circle cx="50" cy="50" r="47"/>'),9,cl,1,sp=.4)); y,x=np.mgrid[0:H,0:W]/3.; d=np.hypot(x-50,y-50); rg=np.exp(-((d-32)/2)**2)+np.exp(-((d-20)/1.4)**2)+np.exp(-(d/6)**2); g[...,:3]=g[...,:3]*(1-.7*np.clip(rg,0,1))[...,None]+hexc(cc)*.7*np.clip(rg,0,1)[...,None]; save(g,O+n+'.webp',(200,200),86)
if __name__=='__main__': {'skutar':skutar,'jeb':jeb,'khana':khana,'auzaar':auzaar}[sys.argv[1]]()
