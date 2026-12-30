from kit import *
WAX={'a':K('#5a1e08','#c86a34','#f6a86f','#ffd8b8','#fff4e8'),'b':K('#6a4a0a','#d8a83a','#f3cf70','#ffeeb8','#fffaea'),'c':K('#3a040e','#8a1e30','#c8485c','#f0a0a8','#ffe4e4'),'d':K('#8a7a5a','#d8c8a0','#fff3e0','#ffffff'),'e':K('#041a16','#1a5a4a','#4a9a84','#a8dcc8','#f0fff8')}
def maachis():
    W,H=1080,480; M=M_('0 0 360 160',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; m=M('<path d="M8 12H352V148H8Z"/>'); a=lit(m,10,K('#4a0a14','#b93a4e','#d85a6a','#f4a8b0'),.5,lo=.25,hi=.35,sp=.05); a[...,:3]*=(1+.05*noise(W,H,4,3,2))[...,None]; over(g,a)
    st=M('<path d="M8 104H352V142H8Z"/>'); n=grain(W,H,5,(1.2,1.2)); over(g,np.dstack([ramp(.34+.13*n+.05*noise(W,H,30,2,3),K('#120806','#3a1e18','#6a4238','#a07a6a')),st])); 
    lb=M('<rect x="70" y="20" width="220" height="74" rx="37"/>'); over(g,lit(lb,4,K('#c8a868','#fff3e0','#ffffff'),.5,sp=0)); rg=M('<rect x="76" y="26" width="208" height="62" rx="31"/>',2.4); g[...,:3]=g[...,:3]*(1-rg[...,None])+hexc('#b93a4e')*rg[...,None]
    fl=M('<path d="M180 30Q204 56 196 72Q190 84 180 84Q168 84 164 72Q160 58 172 50Q174 60 180 60Q184 46 180 30Z"/>'); g[...,:3]=g[...,:3]*(1-fl[...,None])+ramp((y-30)/54,K('#f3cf70','#f6a86f','#b93a4e'))*fl[...,None]; dt=M(''.join(f'<circle cx="{cx}" cy="57" r="4"/>' for cx in (102,122,142,218,238,258))); g[...,:3]=g[...,:3]*(1-dt[...,None])+hexc('#0f4a40')*dt[...,None]; save(g,O+'maachis.webp',(720,320),82)
    for nme,burnt in (('teeli',0),('teeli-jali',1)):
        W,H=600,90; M=M_('0 0 200 30',W,H); g=blank(W,H); m=M('<path d="M18 11.500H196V18.500H18Z"/>'); a=lit(m,8,K('#5a3a14','#c89a5a','#f0d0a0','#fff0d8'),.9,sp=0); a[...,:3]*=(1+.09*grain(W,H,3,(.8,24)))[...,None]; yy,xx=np.mgrid[0:H,0:W]/3.; 
        if burnt: a[...,:3]*=(.12+.88*sm(20,52,xx))[...,None]
        over(g,a); over(g,lit(M('<path d="M4 15Q4 6 16 7Q28 8 28 15T16 23Q4 24 4 15Z"/>'),14,BLK if burnt else K('#3a040a','#a81a2a','#f0484a','#ffb8a8'),1,sp=.1)); save(g,O+nme+'.webp',(400,60),84)
def mombatti():
    # five odd candles and their holders: (radius, top, base-top)
    BR=GOLD; TE=K('#4a1408','#a8482a','#e08a5a','#ffd0a8','#fff0e0'); GR=K('#02120e','#0f4a3c','#2a8a70','#90dcc0','#f0fff8'); BL=K('#06102a','#1e3a7a','#4a7ac8','#b0d0ff','#fff'); WH=K('#7a7466','#d8d0bc','#fffaf0','#ffffff')
    S=[('a',9,60,[(300,11),(304,14),(312,13),(330,6),(344,8),(372,6),(388,12),(396,34),(402,36)],BR),('b',15,150,[(338,20),(342,24),(352,22),(366,12),(384,18),(396,36),(402,37)],BL),('c',8,20,[(330,13),(336,24),(346,28),(372,30),(392,26),(402,20)],GR),('d',22,210,[(368,30),(374,40),(384,42),(394,40),(402,34)],TE),('e',10,110,[(322,12),(328,16),(340,10),(350,5),(376,5),(390,16),(398,32),(402,33)],WH)]
    for k,r_,t,hd,mt in S:
        W,H=300,1230; g=blank(W,H); M=M_('0 0 100 410',W,H); yb=hd[0][0]+4; c,nx,yy=revolve([t,t+2,t+8,yb],[r_*.7,r_*.95,r_,r_*1.04],50,W,H,WAX[k],3.,1); 
        z=np.sqrt(np.clip(1-nx**2,0,1)); L=np.clip(nx*-.42+z*.8,0,1); c[...,:3]=ramp(.2+.55*L+.35*np.exp(-(yy-t)/46),WAX[k]); over(g,c)
        rg=np.random.default_rng(ord(k)); 
        for q in range(4): dx=rg.uniform(-.8,.8)*r_; ln=rg.uniform(20,80); dm=M(f'<path d="M{50+dx:.1f} {t+3}V{t+ln:.0f}"/>',r_*.42); over(g,lit(dm,9,WAX[k],1,lo=.3,hi=.5,sp=.15))
        over(g,np.dstack([np.zeros((H,W,3))+.08,M(f'<path d="M50 {t+2}Q51 {t-6} 49 {t-10}"/>',2)])); over(g,revolve([q[0] for q in hd],[q[1] for q in hd],50,W,H,mt,3.,1,add_=.06 if mt is not BR else 0)[0]); save(g,O+f'batti-{k}.webp',(150,615),82)
def rasoi():
    # fridge magnets: apricot, leaf, lemon
    W=H=240; M=M_('0 0 80 80',W,H)
    g=blank(W,H); a=lit(M('<circle cx="40" cy="44" r="29"/>'),60,K('#6a2004','#d8702a','#ffa860','#ffd8a0','#fff'),1,sp=.4); over(g,a); cr=M('<path d="M40 16Q26 44 42 72"/>',2); g[...,:3]*=(1-.35*blur(cr,3))[...,None]; over(g,lit(M('<path d="M40 18Q52 2 68 8Q62 24 40 18Z"/>'),10,K('#0a2a10','#2a7a3a','#8ad86a','#f0ffd8'),1)); save(g,O+'khubani.webp',(150,150),84)
    g=blank(W,H); over(g,lit(M('<path d="M8 42Q14 22 34 18Q58 14 70 34Q78 38 74 46Q66 66 44 68Q18 68 8 42Z"/>'),50,K('#6a5202','#e0b81a','#ffe45a','#fff8b0','#fff'),1,sp=.4)); save(g,O+'nimbu.webp',(150,150),84)
    # scale: body with round dial, pan
    W,H=840,840; M=M_('0 0 280 280',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; over(g,revolve([28,44],[14,14],140,W,H,SILVER,3.)[0]); m=M('<path d="M72 40H208Q222 40 226 56L250 252Q252 268 236 268H44Q28 268 30 252L54 56Q58 40 72 40Z"/>'); over(g,lit(m,40,K('#041a16','#0f5a4a','#3a9a80','#a8e8d0','#fff'),1,sp=.45,soft=3)); over(g,lit(M('<path d="M50 268H76V278H50ZM204 268H230V278H204Z"/>'),8,BLK)); d=M('<circle cx="140" cy="154" r="88"/>'); drop(g,d,2,5,8,.4); over(g,metal(d,12,GOLD)); f=M('<circle cx="140" cy="154" r="79"/>'); over(g,np.dstack([np.ones((H,W,3))*hexc('#fff3e0')*(1.03-.1*np.hypot(x-140,y-154)/79)[...,None],f])); tk=M(''.join(f'<path d="M140 82V{92 if i%5 else 99}" transform="rotate({i*7.2} 140 154)"/>' for i in range(50)),1.5); g[...,:3]*=(1-.85*tk)[...,None]; save(g,O+'taraazu.webp',(560,560),82)
    W,H=840,180; M=M_('0 0 280 60',W,H); g=blank(W,H); over(g,revolve([14,18,24,40,48,52],[128,130,124,96,60,30],140,W,H,SILVER,3.)[0]); over(g,np.dstack([ramp(.45+.25*np.sin(np.linspace(0,9,W))[None].repeat(H,0),SILVER),M('<ellipse cx="140" cy="16" rx="126" ry="8"/>')])); save(g,O+'palda.webp',(560,120),82)
    W,H=90,480; M=M_('0 0 30 160',W,H); g=blank(W,H); over(g,lit(M('<path d="M15 6L20 88H10Z"/>'),8,K('#3a040e','#b93a4e','#f08a98'),1)); over(g,metal(M('<circle cx="15" cy="80" r="8"/>'),14,GOLD)); save(g,O+'suyi.webp',(45,240),86)
def khaana():
    W,H=900,540; M=M_('0 0 300 180',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; c,nx,yy=revolve([8,12,18,24,30],[4,11,11,5,6],150,W,H,GOLD,3.); th=np.linspace(0,np.pi/2,24); ys=[28+128*(1-np.cos(t)) for t in th]; rs=[2+126*np.sin(t) for t in th]; b,_,_=revolve(ys+[164,170],rs+[131,131],150,W,H,SILVER,3.,1); over(g,b); over(g,c); save(g,O+'dhakkan-gol.webp',(600,360),84)
    W,H=960,150; M=M_('0 0 320 50',W,H); g=blank(W,H); over(g,revolve([10,14,18,26,30],[154,156,150,110,70],160,W,H,SILVER,3.)[0]); over(g,np.dstack([ramp(.5+.25*np.sin(np.linspace(0,11,W))[None].repeat(H,0),SILVER),M('<ellipse cx="160" cy="13" rx="150" ry="9"/>')])); save(g,O+'thaal.webp',(640,100),82)
    W,H=780,360; M=M_('0 0 260 120',W,H); y,x=np.mgrid[0:H,0:W]/3.
    # cutlets
    g=blank(W,H); CR=K('#2a0c02','#7a3a10','#c87a30','#f4bc70','#fff0cc')
    for cx,cy in ((92,74),(170,72),(52,96),(130,98),(208,96)): m=M(f'<ellipse cx="{cx}" cy="{cy}" rx="40" ry="18"/>'); drop(g,m,0,6,7,.4); a=lit(m,34,CR,1,sp=.05); a[...,:3]*=(1+.2*noise(W,H,4,3,int(cx)))[...,None]; over(g,a)
    for i in range(9): over(g,lit(M(f'<path transform="translate({60+i*18} {62+(i*37%26)}) rotate({i*50})" d="M0 0Q8-8 16 0Q8 7 0 0Z"/>'),5,K('#0a2a10','#2a7a3a','#8ad86a')))
    save(g,O+'cutlet.webp',(520,240),82)
    # appam and stew
    g=blank(W,H); m=M('<ellipse cx="100" cy="92" rx="94" ry="24"/>'); r=np.hypot((x-100)/94,(y-92)/24); a=np.dstack([ramp(.72+.2*sm(.7,.2,r)-.45*sm(.72,1,r)*(1+.4*noise(W,H,5,3,2)),K('#8a4a14','#e0a85a','#fff0d0','#ffffff')),m]); hl=np.clip(noise(W,H,4,2,8)-.7,0,1)*sm(.95,.6,r); a[...,:3]*=(1-.3*hl)[...,None]; over(g,a); m2=M('<ellipse cx="100" cy="86" rx="40" ry="11"/>'); over(g,lit(blur(m2,4),40,K('#d8c8a0','#fff8e8','#fff'),.7,sp=0)); c,nx,yy=revolve([44,48,60,80,96,104],[60,61,58,46,30,28],192,W,H,K('#4a1408','#a8482a','#e08a5a','#ffd0a8','#fff0e0'),3.,1,add_=.05); drop(g,c[...,3],0,8,9,.4); over(g,c); s=M('<ellipse cx="192" cy="46" rx="55" ry="11"/>'); over(g,np.dstack([ramp(.6+.12*noise(W,H,12,3,4),K('#c88a3a','#f8d890','#fff6d8')),s])); 
    for q,(cx,cy,cl) in enumerate(((168,44,'c'),(190,41,'e'),(212,46,'a'),(196,49,'c'),(178,50,'a'),(226,43,'e'))): over(g,lit(M(f'<ellipse cx="{cx}" cy="{cy}" rx="9" ry="4.500"/>'),10,{'c':K('#8a2a02','#f07a1a','#ffc07a'),'e':K('#0a3a14','#3a8a3a','#a0e080'),'a':K('#a89a6a','#fff0c8','#fff')}[cl],1,sp=.2))
    save(g,O+'appam.webp',(520,240),82)
    # pudding
    g=blank(W,H); c,nx,yy=revolve([26,30,40,78,94,100],[44,52,58,72,80,80],130,W,H,WHT,3.,1); z=np.sqrt(np.clip(1-nx**2,0,1)); c[...,:3]=ramp(.35+.6*np.clip(nx*-.42+z*.8,0,1),K('#b8a890','#f4e8d8','#ffffff','#fff')); fl=np.cos(np.arcsin(np.clip(nx,-1,1))*18); c[...,:3]*=(1-.1*sm(.2,1,fl))[...,None]; over(g,c); s=M('<ellipse cx="130" cy="29" rx="45" ry="9"/>'); over(g,np.dstack([ramp(np.full((H,W),.9),K('#d8c8b0','#ffffff')),s])); cr=M('<path d="M90 28Q84 60 94 66Q104 62 102 42Q112 34 122 40Q120 76 132 82Q142 74 138 42Q150 34 158 42Q160 60 168 60Q176 52 170 28Q130 14 90 28Z"/>'); over(g,lit(cr,20,K('#3a1002','#a8480a','#f0902a','#ffd48a','#fff'),1,sp=.5)); over(g,lit(M('<path d="M118 26Q112 6 134 6Q152 8 146 26Q130 32 118 26Z"/>'),26,K('#6a2004','#d8702a','#ffa860','#ffd8a0','#fff'),1,sp=.4)); save(g,O+'khubani-pudding.webp',(520,240),82)
def aur():
    S=420; y,x=np.mgrid[0:S,0:S]; X,Y=(x-210)/204,(y-210)/204; R=np.hypot(X,Y)
    for i,cl in enumerate((K('#6a3a02','#d88a08','#ffc428','#fff0a0'),K('#3a0404','#a01a12','#e84a2a','#ffb090'),K('#1a2a06','#5a7a1e','#a0b84a','#e8f0b0'),K('#1a0a04','#4a2410','#8a5230','#d0a080'))):
        h=np.interp(R,[0,.76,.84,.94,1],[0,0,22,24,6])*1.6; n=normals(blur(h,2),.7); c=ramp(studio(n)+.05,SILVER); g=np.dstack([c,sm(1,.985,R)]); pl=np.clip(1-R/.8,0,1)*60+noise(S,S,60,3,i)*8+nd.gaussian_filter(np.random.default_rng(i).standard_normal((S,S)),1.2)*3.4; n=normals(pl,.7); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); over(g,np.dstack([ramp(.18+.68*L,cl)*(1-.5*sm(.62,.8,R))[...,None],sm(.80,.785,R)])); save(g,O+f'masala{i}.webp',(230,230),80)
    W,H=600,150; M=M_('0 0 200 50',W,H); g=blank(W,H); over(g,metal(M('<path d="M60 21Q130 17 190 20Q198 25 190 30Q130 33 60 29Z"/>'),10,SILVER)); over(g,metal(M('<ellipse cx="38" cy="25" rx="34" ry="18"/>'),30,SILVER)); save(g,O+'chamach.webp',(360,90),86)
    # scooter
    W,H=540,420; M=M_('0 0 180 140',W,H); g=blank(W,H); AP=K('#6a2208','#e0803a','#ffb47a','#ffe0c0','#fff')
    for cx in (40,142): over(g,lit(M(f'<circle cx="{cx}" cy="114" r="20"/>'),18,BLK,1)); over(g,metal(M(f'<circle cx="{cx}" cy="114" r="11"/>'),18,SILVER))
    over(g,lit(M('<path d="M16 100Q14 66 46 62H84Q96 64 100 96H118L128 44H138L146 94Q150 100 142 104H66Q62 90 42 90Q26 92 24 106Q16 108 16 100Z"/>'),34,AP,1,sp=.4,soft=2)); over(g,lit(M('<path d="M22 60Q24 48 40 50H82Q92 52 90 62Z"/>'),14,K('#2a0c04','#7a3a1a','#c87a4a','#ffd0a8'),1)); over(g,metal(M('<path d="M132 46L126 28M114 30L140 24"/>',5),7,SILVER)); over(g,lit(M('<circle cx="142" cy="42" r="9"/>'),18,K('#c8a040','#fff4c0','#fff'),1)); over(g,lit(M('<path d="M122 90Q124 78 144 78Q164 80 166 96L160 98Q156 90 144 90Z"/>'),12,AP,1,sp=.3)); over(g,lit(M('<path d="M20 20H64V50H20Z"/>'),8,K('#7a0a1a','#b93a4e','#f08a98'),1)); over(g,metal(M('<path d="M42 20V50M20 34H64"/>',3),5,GOLD)); save(g,O+'scooter.webp',(300,233),84)
    # pudding dish for the end: bowl, pudding surface, spoon standing
    W,H=900,540; M=M_('0 0 300 180',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); c,nx,yy=revolve([44,50,62,100,140,156,166,170],[138,142,140,124,84,50,56,56],150,W,H,WAX['c'],3.,1,add_=.06); over(g,c); over(g,np.dstack([ramp(np.full((H,W),.12)+.5*sm(46,70,y),WAX['c']),M('<ellipse cx="150" cy="50" rx="134" ry="33"/>')])); save(g,O+'katora.webp',(600,360),82)
    g=blank(W,H); s=M('<ellipse cx="150" cy="54" rx="126" ry="28"/>'); a=lit(blur(s,5),60,K('#b89a78','#f8ecdc','#ffffff','#fff'),.8,sp=0); a[...,3]=s; over(g,a); sw=np.abs(np.sin(np.arctan2((y-54)*4.5,x-150)*1+np.hypot((x-150)/126,(y-54)/28)*8)); a=ramp(.5+.2*noise(W,H,20,2,3),K('#7a2a04','#e0801a','#ffc870')); over(g,np.dstack([a,s*sm(.86,.96,sw)*.85*sm(1,.85,np.hypot((x-150)/126,(y-54)/28))])); 
    for cx,cy in ((110,46),(160,60),(196,44)): m=M(f'<path d="M{cx-18} {cy}Q{cx-16} {cy-20} {cx} {cy-20}T{cx+18} {cy}Q{cx} {cy+9} {cx-18} {cy}Z"/>'); drop(g,m,2,5,6,.35); over(g,lit(m,26,K('#6a2004','#d8702a','#ffa860','#ffd8a0','#fff'),1,sp=.5))
    save(g,O+'meetha-khubani.webp',(600,360),82)
    W,H=180,600; M=M_('0 0 60 200',W,H); g=blank(W,H); over(g,metal(M('<path d="M26 4Q30 0 34 4L34 130H26Z"/>'),9,SILVER)); over(g,metal(M('<ellipse cx="30" cy="160" rx="22" ry="34"/>'),30,SILVER)); save(g,O+'bada-chamach.webp',(120,400),86)
F=dict(maachis=maachis,mombatti=mombatti,rasoi=rasoi,khaana=khaana,aur=aur)
for a in sys.argv[1:]: F[a]()
