from kit import *
ST=K('#1a2a2c','#3e6a6a','#7aa8a4','#c0dcd8','#f4fffc'); RW=K('#1a0606','#5a1e1a','#8a3a30','#c87a68','#f4c8b8'); PE=K('#6a2a18','#d88a68','#fbcdb6','#fff0e6','#fff')
STEEL=K('#1e2228','#5a626a','#a8b0b6','#e4e9ec','#ffffff')
def almirah():
    # steel cupboard door with mirror; the shelves inside
    W,H=1080,1500; M=M_('0 0 360 500',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; m=M('<rect x="0" y="0" width="360" height="500" rx="4"/>'); a=lit(m,10,ST,.8,lo=.34,hi=.26,sp=.05); a[...,:3]*=(1+.02*noise(W,H,3,3,2)+.05*np.cos((x-120)*.02))[...,None]; over(g,a)
    for r in ('26 26 308 448',): X,Y,w,h=map(int,r.split()); over(g,lit(M(f'<path d="M{X} {Y}H{X+w}V{Y+h}H{X}ZM{X+8} {Y+8}V{Y+h-8}H{X+w-8}V{Y+8}Z" fill-rule="evenodd"/>'),7,ST,1,sp=.1))
    mr=M('<rect x="58" y="60" width="170" height="380" rx="6"/>'); over(g,metal(M('<rect x="52" y="54" width="182" height="392" rx="9"/>'),7,SILVER)); t=(x*.8+y*.5); c=ramp(.45+.22*np.sin(t*.018)+.22*np.exp(-((t-170)/26)**2)+.12*np.exp(-((t-214)/9)**2),K('#6a8088','#c8d8da','#f4fafa','#ffffff')); warm=np.exp(-(((x-150)/110)**2+((y-330)/150)**2)); c=c*(1-.35*warm[...,None])+hexc('#fbcdb6')*.35*warm[...,None]; over(g,np.dstack([c,mr]))
    over(g,metal(M('<rect x="262" y="190" width="46" height="120" rx="8"/>'),9,SILVER)); over(g,metal(M('<path d="M285 206V242"/>',9),12,SILVER)); over(g,metal(M('<circle cx="285" cy="280" r="17"/>'),10,GOLD)); over(g,np.dstack([np.zeros((H,W,3))+.03,M('<circle cx="285" cy="276" r="4"/><path d="M283 276H287V291H283Z"/>')])); save(g,O+'almirah.webp',(720,1000),82)
    g=blank(W,H); over(g,np.dstack([ramp(.30-.16*np.exp(-x/60)-.16*np.exp(-(360-x)/60)-.0*y,ST),m])); r=np.random.default_rng(5); cols=[('#c8485f','#f0d48a'),('#fff0d8','#b3211a'),('#2a6a5a','#f0d48a'),('#e8a02a','#8a1a2a'),('#4a3a8a','#f0c8a0'),('#f4b8a0','#8a3a30'),('#8a1a2a','#ffd878'),('#e8dcc8','#2a5a9a')]
    sh=(118,238,358,478)
    for k,yb in enumerate(sh):
        d=np.exp(-np.clip(y-(yb-120),0,None)/34)*(y<yb)*(y>yb-120); g[...,:3]*=(1-.65*d)[...,None]
        if k!=1:
            for sx in (24,190):
                n_=int(r.integers(4,6)); yy=yb-4
                for i in range(n_):
                    h_=int(r.integers(14,18)); c1,c2=cols[int(r.integers(len(cols)))]; w_=146-int(r.integers(0,8)); mm=M(f'<path d="M{sx+3} {yy-h_}H{sx+w_-6}Q{sx+w_} {yy-h_} {sx+w_} {yy-h_/2}T{sx+w_-6} {yy}H{sx+3}Q{sx-1} {yy-h_/2} {sx+3} {yy-h_}Z"/>'); fx=x-sx; b=np.where(((fx>18)&(fx<30)|(fx>w_-34)&(fx<w_-22))[...,None],hexc(c2),hexc(c1)); drop(g,mm,0,3,4,.35); over(g,cloth(mm,14,b,.9,(1+.05*np.sin(y*2.4))[...,None],amb=.45)); yy-=h_
        else:
            # letters tied in ribbon, a tin box
            for i in range(9): yy=yb-6-i*6; mm=M(f'<path d="M{40+(i%3)*3} {yy-6}H{164+(i%2)*4}V{yy}H{40+(i%3)*3}Z"/>'); drop(g,mm,0,2,3,.3); over(g,lit(mm,3,K('#a88a5a','#f0e0c0','#fffaf0') if i%3 else K('#a86a5a','#f4c8b8','#fff0e8'),.5,sp=0))
            over(g,lit(M(f'<path d="M94 {yb-62}H106V{yb-6}H94Z"/>'),5,K('#5a0a1a','#c8485f','#ff9aa8'),1)); over(g,lit(M(f'<path d="M100 {yb-62}Q72 {yb-86} 74 {yb-66}Q80 {yb-56} 100 {yb-62}Q128 {yb-86} 126 {yb-66}Q120 {yb-56} 100 {yb-62}Z"/>'),7,K('#5a0a1a','#c8485f','#ff9aa8'),1)); 
            mm=M(f'<rect x="206" y="{yb-70}" width="116" height="66" rx="7"/>'); drop(g,mm,0,4,5,.4); over(g,lit(mm,18,K('#04203a','#1a5a9a','#5aa0e0','#c8e8ff'),1,sp=.3)); over(g,lit(M(f'<path d="M202 {yb-76}H326V{yb-56}H202Z"/>'),7,K('#04203a','#1a5a9a','#5aa0e0','#c8e8ff'),1,sp=.3)); over(g,lit(M(f'<circle cx="264" cy="{yb-34}" r="14"/>'),10,K('#8a5a02','#f0c03a','#fff0a8'),1))
        over(g,lit(M(f'<path d="M4 {yb}H356V{yb+9}H4Z"/>'),6,ST,1,sp=.1))
    save(g,O+'khaane.webp',(720,1000),80)
    # key bunch: one key in the lock, the rest hanging on a ring
    W,H=420,720; M=M_('0 0 140 240',W,H); g=blank(W,H); over(g,metal(M('<path d="M64 6H76V44H64Z"/>'),8,GOLD)); over(g,metal(M('<path d="M70 40Q98 40 98 62T70 86T42 62T70 40ZM70 52Q56 52 56 63T70 74T84 63T70 52Z" fill-rule="evenodd"/>'),12,GOLD)); save(g,O+'chaabi-ek.webp',(210,360),84)
    g=blank(W,H); over(g,metal(M('<circle cx="70" cy="34" r="25"/>',5),6,SILVER))
    for an,cl,L_ in ((-26,SILVER,120),(-8,GOLD,138),(12,SILVER,112),(30,GOLD,126)): T=f'rotate({an} 70 50)'; m=M(f'<path transform="{T}" d="M70 48Q86 48 86 62T70 78T54 62T70 48ZM70 56Q63 56 63 62T70 69T77 62T70 56ZM65 76H75V{76+L_-40}H92V{76+L_-32}H82V{76+L_-24}H92V{76+L_-16}H75V{76+L_-10}H65Z" fill-rule="evenodd"/>'); drop(g,m,2,5,5,.4); over(g,metal(m,9,cl))
    save(g,O+'guchha.webp',(210,360),84)
def silai():
    W,H=1140,900; M=M_('0 0 380 300',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; tb=lit(M('<path d="M6 250H374L366 284H14Z"/>'),18,RW,1,sp=.15); tb[...,:3]*=(1+.09*grain(W,H,3,(1.4,34)))[...,None]; over(g,tb); wh=M('<path d="M330 78A46 46 0 1 1 329.900 78ZM330 92A32 32 0 1 0 330.100 92Z" fill-rule="evenodd"/>'); drop(g,wh,3,6,8,.4); over(g,metal(wh,14,SILVER)); over(g,metal(M('<path d="M330 92V156M302 108L358 140M302 140L358 108"/>',6),7,SILVER)); over(g,metal(M('<circle cx="330" cy="124" r="11"/>'),14,GOLD)); over(g,lit(M('<path d="M350 92L372 82" />',10),12,WHT,1)); 
    bd=M('<path d="M44 74Q46 52 70 50Q140 60 210 54Q270 48 300 70Q312 84 310 120V214Q312 224 322 228V250H30V228H234Q246 222 244 196V140Q240 112 210 110H92Q88 128 88 172H54Q42 120 44 74Z"/>'); drop(g,bd,3,8,10,.4); over(g,lit(bd,38,BLK,1,sp=.55,soft=2))
    gl=M('<path d="M106 82Q130 70 154 82T202 82M118 90Q130 100 142 90M166 74Q178 64 190 74M262 100Q286 110 280 140T262 190M270 120Q256 130 268 146M284 160Q270 168 276 184"/>',2.6)+M('<path d="M44 236H232" />',2); g[...,:3]=g[...,:3]*(1-np.clip(gl,0,1)[...,None])+hexc('#f0c860')*np.clip(gl,0,1)[...,None]
    for cx,cy in ((154,82),(280,140),(118,82)): over(g,lit(M(''.join(f'<ellipse cx="{cx}" cy="{cy-6}" rx="3.600" ry="6" transform="rotate({i*72} {cx} {cy})"/>' for i in range(5))),4,K('#6a1020','#c8485f','#ff9aa8'),1,sp=0)); 
    over(g,metal(M('<circle cx="66" cy="78" r="13"/>'),12,SILVER)); over(g,metal(M('<path d="M58 170H84V190H58Z"/>'),8,SILVER)); over(g,lit(M('<path d="M216 24H240V54H216Z"/>'),14,K('#5a0a1a','#c8485f','#ff9aa8'),1)); over(g,lit(M('<path d="M212 20H244V26H212ZM212 50H244V56H212Z"/>'),6,PE,1)); th=M('<path d="M216 34Q140 10 70 48L66 78L70 170"/>',1.4); g[...,:3]=g[...,:3]*(1-th[...,None])+hexc('#ff8a9a')*th[...,None]; g[...,3]=np.maximum(g[...,3],th); over(g,metal(M('<path d="M40 240H112V250H40Z"/>'),6,SILVER)); save(g,O+'silai.webp',(760,600),82)
    W,H=120,300; M=M_('0 0 40 100',W,H); g=blank(W,H); over(g,metal(M('<path d="M17 0H23V44H17ZM10 40H30V52H10ZM8 78H32V84H8ZM18 50H22V96L20 100L18 96Z"/>'),5,SILVER)); save(g,O+'sui-paanv.webp',(80,200),86)
def cooker():
    W,H=960,840; M=M_('0 0 320 280',W,H); g=blank(W,H); over(g,lit(M('<path d="M226 104H308Q318 106 318 116T308 128H226Z"/>'),18,BLK,1,sp=.4)); c,nx,yy=revolve([104,110,232,250,258],[108,110,110,102,90],140,W,H,STEEL,3.,1); over(g,c); over(g,revolve([98,102,114,118],[112,117,117,112],140,W,H,STEEL,3.)[0]); over(g,revolve([52,60,78,98],[30,70,104,114],140,W,H,STEEL,3.,.95)[0]); over(g,lit(M('<path d="M22 114Q4 112 2 126T22 140Z"/>'),14,BLK,1)); over(g,metal(M('<path d="M124 40H156V54H124Z"/>'),8,STEEL)); save(g,O+'cooker.webp',(640,560),82)
    W,H=210,240; M=M_('0 0 70 80',W,H); g=blank(W,H); over(g,revolve([6,12,46,52],[14,22,24,20],35,W,H,STEEL,3.)[0]); over(g,metal(M('<path d="M30 50H40V78H30Z"/>'),6,GOLD)); save(g,O+'seeti.webp',(140,160),84)
def chhota():
    # kettle/teapot, bell-metal plate with bowl, letters with a crayon sun
    W,H=780,480; M=M_('0 0 260 160',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); PC=K('#8a5a4a','#f0d0c0','#ffffff','#fff'); over(g,lit(M('<path d="M182 62Q236 48 230 92T176 124"/>',11),14,PC,1)); over(g,lit(M('<path d="M74 112Q34 108 26 58L14 46L30 42Q48 70 78 72Z"/>'),18,PC,1)); c,nx,yy=revolve([38,48,92,126,138,144],[34,48,62,52,34,36],128,W,H,PC,3.,1); z=np.sqrt(np.clip(1-nx**2,0,1)); c[...,:3]=ramp(.3+.66*np.clip(nx*-.42+z*.8,0,1),PC); over(g,c); over(g,lit(M('<path d="M92 40Q128 14 164 40Z"/>'),18,PC,1)); over(g,lit(M('<circle cx="128" cy="20" r="8"/>'),12,K('#5a0a1a','#c8485f','#ff9aa8'),1))
    for cx,cy,r_ in ((128,92,11),(104,98,7),(152,98,7)): over(g,lit(M(''.join(f'<circle cx="{cx+r_*.62*np.cos(i*1.257):.1f}" cy="{cy+r_*.62*np.sin(i*1.257):.1f}" r="{r_*.56:.1f}"/>' for i in range(5))),6,K('#5a0a1a','#c8485f','#ff9aa8'),1,sp=0)); over(g,lit(M(f'<circle cx="{cx}" cy="{cy}" r="{r_*.3:.1f}"/>'),4,GOLD))
    save(g,O+'chaidaani.webp',(480,295),84)
    g=blank(W,H); BM=K('#2a1604','#8a5a1a','#d0a04a','#ffe0a0','#fffbe8'); over(g,revolve([98,104,112,126,132],[112,116,112,78,50],130,W,H,BM,3.)[0]); over(g,np.dstack([ramp(.5+.2*np.sin(np.linspace(0,9,W))[None].repeat(H,0),BM),M('<ellipse cx="130" cy="101" rx="110" ry="13"/>')])); rc=lit(M('<path d="M64 100Q70 66 104 64Q138 66 142 100Q104 110 64 100Z"/>'),40,K('#8a8068','#ece4d0','#ffffff','#fff'),1,sp=0); rc[...,:3]*=(1-.16*np.clip(nd.gaussian_filter(np.random.default_rng(2).standard_normal((H,W)),(1.6,2.6))/.14,0,1))[...,None]; over(g,rc); c=revolve([66,70,92,102],[37,38,30,20],184,W,H,BM,3.)[0]; drop(g,c[...,3],0,4,6,.4); over(g,c); over(g,np.dstack([ramp(.5+.2*noise(W,H,9,3,3),K('#3a0a02','#a83a0a','#f0901a')),M('<ellipse cx="184" cy="68" rx="33" ry="6"/>')])); 
    for cx in (170,190): over(g,lit(M(f'<ellipse cx="{cx}" cy="66" rx="9" ry="5"/>'),8,K('#3a0a02','#8a3a12','#d88a4a'),1,sp=.3))
    save(g,O+'thaali-kansa.webp',(480,295),84)
    g=blank(W,H)
    for i,(an,cl) in enumerate(((-9,K('#a8785a','#f4d0b8','#fff4ec')),(7,K('#a88a5a','#f0e0c0','#fffaf0')),(-2,K('#a89a8a','#fff6ea','#ffffff')))): m=M(f'<path transform="rotate({an} 130 90)" d="M46 36H214V142H46Z"/>'); drop(g,m,1,5,7,.35); over(g,lit(m,4,cl,.5,sp=0)); fl=M(f'<path transform="rotate({an} 130 90)" d="M46 36L130 98L214 36"/>',1.6); g[...,:3]*=(1-.25*fl)[...,None]
    def cr(p,c_,w=4): m=M(f'<path d="{p}"/>',w)*(np.clip(.75+.5*nd.gaussian_filter(np.random.default_rng(1).standard_normal((H,W)),1)/.28,0,1)); g[...,:3]=g[...,:3]*(1-m[...,None])+hexc(c_)*m[...,None]
    cr('M130 68A16 16 0 1 1 129.900 68M130 60V52M130 108V118M105 84H96M155 84H165M112 66L106 60M148 66L154 60M112 102L106 108M148 102L154 108','#f0a01a'); cr('M124 82V84M136 82V84M122 90Q130 97 138 90','#c8485f',3); cr('M60 128Q80 118 96 128T132 128T168 128T200 126','#3a8a4a',4); save(g,O+'chitthi.webp',(480,295),84)
    # hand mirror frame, buttons, wooden hoop
    W,H=900,1080; M=M_('0 0 300 360',W,H); g=blank(W,H); fr=M('<path d="M150 6Q292 10 292 176Q290 344 150 350Q10 344 8 176Q8 10 150 6ZM150 36Q38 38 38 176Q38 318 150 320Q262 318 262 176Q262 38 150 36Z" fill-rule="evenodd"/>'); a=lit(fr,40,RW,1.1,sp=.35); a[...,:3]*=(1+.07*grain(W,H,3,(12,3)))[...,None]; over(g,a); over(g,metal(M('<path d="M150 36Q38 38 38 176Q38 318 150 320Q262 318 262 176Q262 38 150 36Z"/>',4),5,GOLD))
    for i in range(16): t=i/16*2*np.pi; cx,cy=150+127*np.cos(t),178+157*np.sin(t); over(g,lit(M(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.500"/>'),9,RW,1.2,sp=.3))
    save(g,O+'darpan.webp',(600,720),82)
    S=360; y,x=np.mgrid[0:S,0:S]; X,Y=(x-180)/172,(y-180)/172; R=np.hypot(X,Y)
    for i,cl in enumerate((K('#5a0a1a','#c8485f','#ff9aa8','#fff'),K('#6a5a3a','#f0dcb0','#fffaf0','#fff'),K('#1a3a1a','#6e9163','#b8dca8','#fff'),K('#2a0e0c','#7c3530','#c88078','#ffe0d8'))):
        h=np.interp(R,[0,.66,.74,.90,1],[8,8,22,26,0])*1.8; ho=np.ones((S,S)); 
        for px,py in ((-.2,-.2),(.2,-.2),(-.2,.2),(.2,.2)): ho*=sm(.075,.09,np.hypot(X-px,Y-py)); h-=14*np.exp(-(((X-px)**2+(Y-py)**2)/.012))
        n=normals(blur(h,2),.7); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); s=np.clip(n@np.array([-.2,-.34,.92]),0,1)**50; c=ramp(.12+.66*L,cl)+(s*.35)[...,None]; save(np.dstack([c,sm(1,.985,R)*ho]),O+f'batan{i}.webp',(200,200),84)
    S=900; y,x=np.mgrid[0:S,0:S]; X,Y=(x-450)/420,(y-470)/420; R=np.hypot(X,Y); g=np.zeros((S,S,4)); wv=1+.05*np.sin(x*.9)+.05*np.sin(y*.9); g[...,:3]=hexc('#fff4e8')*wv[...,None]*(1-.10*R)[...,None]; g[...,3]=sm(.90,.89,R); h=np.interp(R,[0,.86,.90,.96,1.0],[0,0,20,20,0])*2; n=normals(blur(h,2.5),.8); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); rg=sm(.86,.87,R)*sm(1,.99,R); an=np.arctan2(Y,X); wd=ramp(.2+.7*L+.03*np.sin(an*90+R*40),K('#4a2a0c','#c08a4a','#f0cc94','#fff0d4')); g[...,:3]*=(1-.4*np.exp(-((R-.84)/.03)**2))[...,None]; over(g,np.dstack([wd,rg])); M=M_('0 0 300 300',S,S); over(g,metal(M('<path d="M136 4H164V22H136ZM146 0H154V26H146Z"/>'),8,GOLD)); save(g,O+'ghera.webp',(600,600),82)
    # rocking chair
    W,H=840,960; M=M_('0 0 280 320',W,H); g=blank(W,H); gr=grain(W,H,3,(3,12))
    def w(p,s,R=12): m=M(f'<path d="{p}"/>',s); drop(g,m,2,4,5,.35); a=lit(m,R,RW,1,sp=.2); a[...,:3]*=(1+.07*gr)[...,None]; over(g,a)
    w('M22 270Q140 326 262 268',11); w('M74 186L62 286M206 186L222 284M86 24Q66 110 78 186M196 24Q214 110 202 186',11)
    for i in range(5): xx=104+i*18; w(f'M{xx} 40V176',6,8)
    w('M80 30Q140 8 202 30',16,20); w('M54 124Q50 118 84 118M54 124L62 186M226 124Q230 118 196 118M226 124L218 186',9); st=M('<path d="M56 176H224Q232 188 222 200H58Q48 188 56 176Z"/>'); a=lit(st,18,K('#5a0a1a','#c8485f','#ff9aa8','#fff'),1,sp=0); over(g,a); sl=M('<path d="M168 18Q206 14 212 40L216 150Q206 142 196 152Q186 142 176 152Q168 142 160 150Q168 80 160 30Z"/>'); drop(g,sl,2,6,8,.35); yy,xx=np.mgrid[0:H,0:W]/3.; b=np.where((((xx-168)%14<3)|((yy-20)%16<3))[...,None],hexc('#6e9163'),hexc('#fff0dc')); over(g,cloth(sl,20,b,.9,(1+.10*np.sin(xx*.6))[...,None],amb=.45)); save(g,O+'jhoolakursi.webp',(560,640),82)
F=dict(almirah=almirah,silai=silai,cooker=cooker,chhota=chhota)
for a in sys.argv[1:]: F[a]()
