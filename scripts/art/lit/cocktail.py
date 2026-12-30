from kit import *
OR=K('#6a1e02','#e06a14','#ff9a2e','#ffd27a','#fff'); TL=K('#021a1e','#0a4a52','#1a8a90','#7ad8d4','#e8ffff'); MU=K('#5a3402','#c8800a','#f9b02b','#ffe08a','#fffbe0'); RU=K('#2a0602','#8a2410','#d8502a','#ffa07a','#ffeae0')
def ribs(W,H,cx,cy,rx,ry,n): y,x=np.mgrid[0:H,0:W]/3.; return np.sin(np.arctan2((y-cy)/ry,(x-cx)/rx)*n)
def nichod():
    # glass juicer (dish, ribbed cone) front view, half orange cut side down, coupe-like tall glass
    W,H=960,420; M=M_('0 0 320 140',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; c,nx,yy=revolve([78,84,104,122,130],[148,150,132,96,92],160,W,H,TL,3.,1,add_=.1); c[...,3]*=.80; over(g,c); hd=M('<path d="M296 92Q322 88 316 108T282 116"/>',9); a=lit(hd,12,TL,1); a[...,3]*=.85; over(g,a); r=M('<ellipse cx="160" cy="82" rx="149" ry="12"/>'); a=np.dstack([ramp(.62+.2*np.sin(x*.05),TL),r*.75]); over(g,a); over(g,np.dstack([ramp(.6+.1*noise(W,H,20,2,3),OR),M('<ellipse cx="160" cy="84" rx="126" ry="8"/>')*.95])); cn=M('<path d="M160 12Q176 14 186 44L200 84Q160 92 120 84L134 44Q144 14 160 12Z"/>'); h=puff(cn,80,2)+9*np.cos((x-160)/np.maximum(8+(y-10)*.48,6)*7.5); n=normals(blur(h,1.2)*cn,.8); a=np.dstack([ramp(studio(n)+.25,TL),cn*.93]); over(g,a); save(g,O+'nichod.webp',(720,315),84)
    W,H=600,420; M=M_('0 0 200 140',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; m=M('<path d="M8 126Q2 14 100 10Q198 14 192 126Q100 142 8 126Z"/>'); a=lit(m,150,OR,1.1,lo=.14,hi=.6,sp=.35); po=nd.gaussian_filter(np.random.default_rng(4).standard_normal((H,W)),2); po/=po.std(); a[...,:3]*=(1-.10*np.clip(po-.3,0,2))[...,None]; over(g,a); over(g,lit(M('<path d="M92 12Q100 4 108 12Q104 20 96 20Z"/>'),6,K('#2a4a10','#6a9a2a','#c8e87a'))); save(g,O+'aadhi.webp',(480,336),82)
    W,H=360,780; M=M_('0 0 120 260',W,H); y,x=np.mgrid[0:H,0:W]/3.
    g=blank(W,H); c,nx,yy=revolve([10,250],[44,38],60,W,H,WHT,3.); an=np.abs(nx); al=c[...,3]*(.05+.5*sm(.86,.98,an)+.75*sm(.08,.03,np.abs(nx+.56))+.35*sm(.05,.02,np.abs(nx-.6))+.55*(yy>240)); over(g,np.dstack([np.ones((H,W,3)),np.clip(al,0,1)])); rm=M('<ellipse cx="60" cy="10" rx="44" ry="5"/>',2); over(g,np.dstack([np.ones((H,W,3)),rm*.8])); save(g,O+'lamba.webp',(240,520),84)
    g=blank(W,H); c,nx,yy=revolve([14,240],[43,38],60,W,H,WHT,3.); z=np.sqrt(np.clip(1-nx**2,0,1)); base=ramp((yy-14)/226,K('#ffd85a','#ffb02a','#ff7a1a','#e8401a','#b81a2a')); c[...,:3]=base*(.72+.4*np.clip(nx*-.42+z*.7,0,1))[...,None]; over(g,c); save(g,O+'sharbat.webp',(240,520),82)
def piyala():
    # cocktail glass with stem: four drinks
    W,H=720,1020; M=M_('0 0 240 340',W,H); y,x=np.mgrid[0:H,0:W]/3.; ys=[60,90,120,146,160,170,178]; rs=[96,97,90,68,42,18,8]
    for i,st in enumerate((K('#ffd85a','#ff9a2a','#f0502a','#c8202a'),K('#f08ab0','#c82a6a','#8a0a3a','#5a0424'),K('#e8f08a','#a8cc3a','#5a9a1e','#2a6a10'),K('#e8ffff','#c0eef0','#90d8dc','#6ac0c8'))):
        g=blank(W,H); c,nx,yy=revolve([74,90,120,146,160,170],[93,93,86,64,38,14],120,W,H,WHT,3.); z=np.sqrt(np.clip(1-nx**2,0,1)); c[...,:3]=ramp((yy-74)/96,st)*(.74+.42*np.clip(nx*-.42+z*.7,0,1))[...,None]; over(g,c); s=M('<ellipse cx="120" cy="74" rx="93" ry="12"/>'); over(g,np.dstack([ramp((x-30)/200*.3,st)*1.08,s])); 
        for a_,b_ in ((92,72),(146,76)): over(g,np.dstack([np.ones((H,W,3))*.97,M(f'<path d="M{a_-14} {b_-7}L{a_+8} {b_-12}L{a_+16} {b_+4}L{a_-8} {b_+9}Z"/>')*.5]))
        bub=np.zeros((H,W)); r=np.random.default_rng(i)
        for q in range(22): bx,by=r.uniform(60,180),r.uniform(88,150); bub+=np.exp(-((np.hypot(x-bx,y-by)-1.6)/.5)**2)*.7
        g[...,:3]+=(bub*(g[...,3]>.9)*.5)[...,None]; save(g,O+f'jaam{i}.webp',(480,680),82)
    g=blank(W,H); c,nx,yy=revolve(ys,rs,120,W,H,WHT,3.); an=np.abs(nx); al=c[...,3]*(.04+.5*sm(.88,.99,an)+.7*sm(.09,.03,np.abs(nx+.58))*(yy<150)+.3*sm(.05,.02,np.abs(nx-.62))); over(g,np.dstack([np.ones((H,W,3)),np.clip(al,0,1)])); over(g,np.dstack([np.ones((H,W,3)),M('<ellipse cx="120" cy="60" rx="96" ry="13"/>',2.2)*.85])); st,_,_=revolve([172,186,300,312,320,326],[8,5,5,10,58,60],120,W,H,SILVER,3.,1,add_=.2); st[...,3]*=.72; over(g,st); save(g,O+'piyala.webp',(480,680),84)
    W,H=540,540; M=M_('0 0 180 180',W,H); g=blank(W,H); over(g,metal(M('<path d="M92 24L70 176"/>',3.4),5,K('#5a3a14','#c89a5a','#f0d0a0','#fff0d8')))
    y,x=np.mgrid[0:H,0:W]/3.; m=M('<path d="M92 14Q160 24 174 82Q160 72 146 84Q130 68 112 80Q94 62 76 74Q58 60 42 72Q28 62 14 72Q34 18 92 14Z"/>'); a_=np.arctan2(y-14,x-92); sg=np.floor(a_/(np.pi/9)); base=np.where((sg%2==0)[...,None],hexc('#f0502a'),hexc('#ffd05a')); over(g,cloth(m,60,base,.9,None,amb=.4,rim='#ffe8c0')); rb=np.abs(((a_/(np.pi/9))%1)-.0)<.05; g[...,:3]*=(1-.3*rb*m)[...,None]; over(g,lit(M('<circle cx="92" cy="13" r="5"/>'),8,TL,1)); save(g,O+'chhatri.webp',(300,300),84)
def lava():
    W,H=540,1140; M=M_('0 0 180 380',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; c,nx,yy=revolve([64,150,250,286],[34,54,64,50],90,W,H,WHT,3.); z=np.sqrt(np.clip(1-nx**2,0,1)); c[...,:3]=ramp(.25+.6*(yy-64)/222+.25*z-.2,K('#4a0a3a','#a82a4a','#ff7a3a','#ffc85a')); over(g,c); an=np.abs(nx); al=c[...,3]*(.45*sm(.86,.98,an)+.6*sm(.08,.03,np.abs(nx+.6))); over(g,np.dstack([np.ones((H,W,3)),np.clip(al,0,1)])); over(g,revolve([22,28,66,70],[20,24,36,37],90,W,H,GOLD,3.)[0]); over(g,revolve([282,290,330,362,372],[53,54,34,60,62],90,W,H,GOLD,3.)[0]); save(g,O+'lava.webp',(300,633),84)
def kameez():
    for i in range(3):
        W,H=720,720; M=M_('0 0 240 240',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); over(g,metal(M('<path d="M120 44V30Q120 18 130 18T140 28M66 66Q120 36 174 66"/>',4),6,SILVER)); m=M('<path d="M86 52L36 76L14 134L48 148L60 122V226H180V122L192 148L226 134L204 76L154 52Q120 76 86 52Z"/>')
        if i==0: b=np.ones((H,W,3))*hexc('#f0702a'); rr=np.hypot((x%48)-24,(y%48)-24); b[rr<20]=hexc('#ffd05a'); b[rr<13]=hexc('#c8401f'); b[rr<6]=hexc('#fff1d6')
        elif i==1:
            b=np.ones((H,W,3))*hexc('#0e6a70'); 
            for q in range(13): cx,cy=26+(q*61)%200,60+(q*83)%160; a_=np.arctan2(y-cy,x-cx); r=np.hypot(x-cx,y-cy); pt=r<(15*(.62+.38*np.abs(np.cos(a_*2.5)))); b[pt]=hexc(['#ffb83a','#ff7a5a','#fff1d6'][q%3]); b[r<4]=hexc('#8a2410')
        else: w=((x*.5+18*np.sin(y*.05))%44)/44; b=np.stack([np.interp(w,[0,.24,.26,.49,.51,.74,.76,1],[hexc(c)[k] for c in ('#c8401f','#c8401f','#f9a72b','#f9a72b','#fff1d6','#fff1d6','#7a1a4a','#7a1a4a')]) for k in range(3)],-1)
        fold=1+.13*np.sin(x*.16+np.sin(y*.03)*2)*sm(90,220,y); a=cloth(m,44,b,.8,fold[...,None],amb=.42,rim='#fff0c8'); over(g,a); ln=M('<path d="M120 74V226M60 122Q58 100 66 84M180 122Q182 100 174 84"/>',1.4); g[...,:3]*=(1-.45*ln)[...,None]
        for cy in (104,136,168,200): over(g,lit(M(f'<circle cx="125" cy="{cy}" r="3.200"/>'),6,WHT,1))
        cl=M('<path d="M86 50L116 74L92 104L66 66ZM154 50L124 74L148 104L174 66Z"/>'); drop(g,cl,0,5,6,.4); over(g,cloth(cl,18,b*.96+.04,.9,None,amb=.45)); save(g,O+f'kameez{i}.webp',(440,440),80)
def tv():
    W,H=1080,960; M=M_('0 0 360 320',W,H); g=blank(W,H); over(g,metal(M('<path d="M180 60L110 6M180 60L256 4"/>',4),6,SILVER)); 
    for cx,cy in ((110,6),(256,5)): over(g,lit(M(f'<circle cx="{cx}" cy="{cy}" r="5"/>'),8,SILVER))
    over(g,lit(M('<path d="M70 288L52 318H66L92 288ZM290 288L308 318H294L268 288Z"/>'),8,K('#2a1004','#7a4418','#c88a4a'))); m=M('<path d="M44 48H316Q346 48 348 80Q352 170 348 262Q346 292 316 292H44Q14 292 12 262Q8 170 12 80Q14 48 44 48Z"/>'); over(g,lit(m,60,OR,1,sp=.45,soft=3)); bz=M('<path d="M50 70H246Q264 70 266 90Q270 170 266 250Q264 270 246 270H50Q32 270 30 250Q26 170 30 90Q32 70 50 70Z"/>'); over(g,lit(bz,12,BLK,1)); sc=M('<path d="M60 82H236Q252 82 254 98Q258 170 254 242Q252 258 236 258H60Q44 258 42 242Q38 170 42 98Q44 82 60 82Z"/>'); g[...,3]*=1-sc; g[...,:3]*=(1-sc)[...,None]
    for cy in (104,156): over(g,metal(M(f'<circle cx="308" cy="{cy}" r="20"/>'),16,GOLD)); over(g,metal(M(f'<rect x="305" y="{cy-15}" width="6" height="30" rx="3"/>'),5,SILVER))
    for j in range(7): over(g,np.dstack([np.zeros((H,W,3))+.12,M(f'<rect x="288" y="{196+j*10}" width="40" height="4" rx="2"/>')]))
    save(g,O+'tv.webp',(720,640),84)
def baaki():
    W,H=600,360; M=M_('0 0 200 120',W,H); g=blank(W,H); m=M('<path d="M8 30Q10 14 28 14H172Q184 14 188 30L194 62V92Q194 98 188 98H12Q6 98 6 92V44Z"/>'); a=lit(m,34,MU,1,sp=.3); y=np.mgrid[0:H,0:W][0]/3.; over(g,a); lo=M('<path d="M6 60H194V92Q194 98 188 98H12Q6 98 6 92Z"/>'); over(g,lit(lo,20,K('#7a4a28','#d8b08a','#fff1d6','#ffffff'),1,sp=.2)); over(g,lit(M('<path d="M24 24H66V50H20ZM74 24H116V50H74ZM124 24H166L178 50H124Z"/>'),10,K('#0a1a24','#2a5a70','#8ac8d8','#e8fbff'),.8,sp=.4)); over(g,lit(M('<path d="M30 4Q100-2 176 6Q178 12 170 13H36Q28 12 30 4Z"/>'),12,TL,1,sp=.3)); over(g,lit(M('<circle cx="188" cy="74" r="6"/>'),12,K('#c8a040','#fff4c0','#fff'),1))
    for cx in (48,152): over(g,lit(M(f'<circle cx="{cx}" cy="98" r="16"/>'),18,BLK,1)); over(g,metal(M(f'<circle cx="{cx}" cy="98" r="9"/>'),18,SILVER))
    save(g,O+'van.webp',(360,216),84)
    S=420; y,x=np.mgrid[0:S,0:S]; X,Y=(x-210)/204,(y-210)/204; R=np.hypot(X,Y)
    for i,cc in enumerate((('#f0702a','#ffd05a'),('#0e6a70','#7ad8c0'),('#c8401f','#ffb08a'),('#f9a72b','#fff1d6'))):
        ck=.5+.12*nd.gaussian_filter(np.random.default_rng(i).standard_normal((S,S)),1.6)/.18; L=1-.18*sm(.86,1,R); c=np.where(((R*7).astype(int)%2==0)[...,None],hexc(cc[0]),hexc(cc[1])); c=np.where((R<.60)[...,None],hexc('#fff1d6'),c); c=c*(L*(1+.05*(ck-.5)))[...,None]; c+=(.12*np.clip(-X*.6-Y*.7,0,1))[...,None]; save(np.dstack([c,sm(1,.985,R)]),O+f'tikiya{i}.webp',(230,230),80)
F=dict(nichod=nichod,piyala=piyala,lava=lava,kameez=kameez,tv=tv,baaki=baaki)
for a in sys.argv[1:]: F[a]()
