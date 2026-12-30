from kit import *
def fr(W,H,sd,s=60,o=5): return noise(W,H,s,o,sd)
def jheel():
    # a lake between tea hills at sunrise; the left and right edges meet so that it can repeat
    W,H=1400,1640; y,x=np.mgrid[0:H,0:W]/1.; hz=860; u=x/W*2*np.pi; sky=ramp(np.clip(y/hz,0,1),K('#2a86b8','#6cc4d8','#c8ecdc','#ffe9a8','#ffc070')); sx,sy=.70*W,700; d=np.minimum(np.hypot(x-sx,y-sy),np.hypot(x-sx+W,y-sy)); sky+=np.exp(-(d/260)**2)[...,None]*hexc('#ffe08a')*.6; sky=np.where((d<58)[...,None],hexc('#fffbe0'),sky)
    cl=np.clip(noise(W,H,160,5,3)*1.0+np.sin(u*2+1)*.3-.25,0,1)*sm(60,240,y)*sm(760,420,y); cl=np.minimum(cl,np.roll(cl[:,::-1],0,1)*.0+cl); edge=sm(0,160,np.minimum(x,W-x)); sky=sky*(1-(cl*edge*.8)[...,None])+hexc('#ffffff')*(cl*edge*.8)[...,None]; img=sky.copy()
    for k,(base,am,c0,c1,sd) in enumerate(((650,70,'#6aa8b8','#a8d4cc',1),(720,60,'#3e8a86','#8ac8a0',2),(790,46,'#1e6a4a','#7ac85a',3))):
        rd=base-am*(np.sin(u[0]*(1+k)+k*1.7)+.5*np.sin(u[0]*(3+k)+k)+.25*np.sin(u[0]*7+k*2)); m=sm(-1,1,y-rd[None]); L=.5+.4*np.cos(u*(1+k)+k*1.7-1.0); c=ramp(np.clip(L-.1*(y-rd[None])/120,0,1),K(c0,c1)); 
        if k==2: rows=np.sin((y-rd[None])*.42+np.sin(u*5)*2); c*=(1+.12*rows)[...,None]
        img=img*(1-m[...,None])+c*m[...,None]
    ref=img[:hz][::-1]; w=np.zeros((H,W,3)); n=H-hz; yy=np.arange(n); src=np.clip((yy*1.02).astype(int),0,hz-1); wob=(np.sin(yy*.34+3*np.sin(yy*.05))*(1.5+yy*.022)); 
    for j in range(n): w[hz+j]=np.roll(ref[src[j]],int(wob[j]),0)
    dep=np.clip((y-hz)/n,0,1); w=w*(.88-.5*dep)[...,None]+hexc('#0f8fa8')*(.10+.42*dep)[...,None]; rp=np.clip(grain(W,H,5,(1.5,34))*(.35+dep)-.9,0,2); w+=rp[...,None]*hexc('#fff4d0')*.13; m=(y>=hz); img=np.where(m[...,None],w,img); bk=np.exp(-((y-hz)/5)**2); img*=(1-.45*bk)[...,None]
    save(solid(img),O+'jheel.webp',(1000,1171),76)
def pakshi():
    # kingfisher, side view, facing left; perch post
    W,H=960,960; M=M_('0 0 320 320',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); BL=K('#021a4a','#0a4ab0','#1a9ae8','#8ae4ff','#fff'); RU=K('#4a1604','#b8541a','#f09040','#ffd4a0','#fff'); BR=K('#2a1006','#6a2e14','#b0643a','#f0b890','#fff'); f=grain(W,H,3,(1.2,7)); f2=grain(W,H,5,(7,1.2))
    def st(m,R,cl,t=f): a=lit(m,R,cl,1,lo=.16,hi=.56,sp=.05,soft=3); a[...,:3]*=(1+.07*t)[...,None]; return a
    tl=M('<path d="M214 214Q262 236 290 284Q262 282 232 262Q208 246 200 230Z"/>'); over(g,st(tl,26,BL)); bd=M('<path d="M104 112Q88 176 126 226Q160 262 208 246Q246 220 236 168Q222 116 176 100Z"/>'); over(g,st(bd,100,BR,f2)); th=M('<path d="M98 116Q84 170 118 206Q136 196 140 160Q142 124 128 104Z"/>'); a=st(bd,100,K('#8a8070','#e8e0d0','#ffffff','#fff')); a[...,3]=blur(th,3)*bd; over(g,a)
    wg=M('<path d="M154 116Q226 108 252 170Q268 214 278 256Q222 250 184 218Q150 184 154 116Z"/>'); drop(g,wg,-2,8,10,.45); a=st(wg,46,BL,f2); ln=np.sin((y*.8+x*.55)*.34); a[...,:3]*=(1-.24*sm(.72,1,ln)*sm(150,190,y))[...,None]; over(g,a); cv=M('<path d="M158 118Q204 110 226 146Q206 172 176 168Q156 150 158 118Z"/>'); over(g,st(cv,34,BR,f2)); bk=M('<path d="M206 208Q238 222 272 252Q234 246 206 228Z"/>'); g[...,:3]*=(1-.55*bk)[...,None]
    hd=M('<path d="M82 78Q92 34 144 36Q196 44 192 100Q182 134 136 132Q86 128 82 78Z"/>'); drop(g,hd,2,8,10,.4); over(g,st(hd,70,BR)); 
    bi=M('<path d="M96 76Q50 82 4 104Q50 112 98 104Z"/>'); drop(g,bi,2,5,5,.3); over(g,lit(bi,16,K('#4a0404','#c81a0a','#ff5a30','#ffb898','#fff'),1,sp=.4)); ln=M('<path d="M8 104Q56 96 98 92"/>',1.6); g[...,:3]*=(1-.6*ln)[...,None]
    over(g,np.dstack([np.zeros((H,W,3))+np.array([.06,.02,.01]),M('<circle cx="116" cy="76" r="12"/>')])); over(g,lit(M('<circle cx="116" cy="76" r="9.500"/>'),18,K('#120402','#3a1408','#6a2a14'),1,sp=.6)); over(g,np.dstack([np.ones((H,W,3)),M('<circle cx="112.500" cy="72" r="3.200"/>')]))
    over(g,lit(M('<path d="M150 246Q146 262 138 266M172 250Q172 264 166 270"/>',7),9,K('#4a0404','#c81a0a','#ff5a30','#ffb898'),1)); save(g,O+'kilkila.webp',(640,640),82)
    W,H=360,600; M=M_('0 0 120 200',W,H); g=blank(W,H); c,nx,yy=revolve([10,16,196],[34,38,42],60,W,H,K('#1a0c04','#5a3a20','#9a7048','#d8b080'),3.,1,add_=.05); c[...,:3]*=(1+.16*grain(W,H,3,(26,1.6)))[...,None]; over(g,c); t=M('<ellipse cx="60" cy="13" rx="36" ry="8"/>'); y,x=np.mgrid[0:H,0:W]/3.; r=np.hypot((x-60)/36,(y-13)/8); over(g,np.dstack([ramp(.62+.10*np.sin(r*26),K('#5a3a20','#b88a5a','#f0d0a0')),t])); save(g,O+'khoonta.webp',(200,333),80)
    W,H=300,150; M=M_('0 0 100 50',W,H); g=blank(W,H); over(g,metal(M('<path d="M6 26Q30 2 66 20L92 6Q86 26 92 44L66 32Q30 48 6 26Z"/>'),24,SILVER)); over(g,np.dstack([np.zeros((H,W,3)),M('<circle cx="22" cy="23" r="3.400"/>')])); save(g,O+'machhli.webp',(120,60),84)
def patthar():
    W,H=300,180; M=M_('0 0 100 60',W,H); g=blank(W,H); a=lit(M('<path d="M6 34Q8 12 46 8Q90 8 95 30Q94 50 52 54Q10 54 6 34Z"/>'),40,K('#1e2a34','#5a6a78','#a0b0bc','#e8f0f4'),1,sp=.1); a[...,:3]*=(1+.09*noise(W,H,4,3,2))[...,None]; over(g,a); save(g,O+'patthar.webp',(170,102),84)
    # badges
    IC=[('#ff8a2b','<path d="M100 50L156 142H44ZM100 84L82 142H118Z" fill-rule="evenodd"/>'),('#0f9fb0','<path d="M36 96Q100 124 164 96Q150 136 100 138T36 96ZM128 46L104 122L96 120L118 44Q132 34 128 46Z"/>'),('#e03a72','<path d="M104 38L148 84L104 136L64 84ZM104 136Q92 152 106 160Q92 164 86 156Z"/>'),('#2e8b57','<path d="M100 44Q132 84 126 110Q120 136 100 136T74 110Q74 88 88 78Q90 92 98 92Q106 70 100 44ZM54 140L146 156V146L54 130ZM54 156L146 140V130L54 146Z"/>')]
    S=600
    for i,(cl,ic) in enumerate(IC):
        M=M_('0 0 200 200',S,S); y,x=np.mgrid[0:S,0:S]/3.; g=blank(S,S); m=M('<circle cx="100" cy="100" r="96"/>'); tw=.5*np.sin((x+y)*2.2)+.5*np.sin((x-y)*2.2); over(g,cloth(m,20,hexc(cl)*np.ones((S,S,3)),.7,(1+.08*tw)[...,None],amb=.5,rim='#fff0c8')); r=np.hypot(x-100,y-100); a_=np.arctan2(y-100,x-100); ring=sm(1,0,np.abs(r-88)-7); hh=ring*8+2.4*np.sin(a_*120)*ring; n=normals(blur(hh,.8),.8); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); over(g,np.dstack([ramp(.2+.75*L,K('#6a4a02','#e0a81a','#ffd23f','#fff2b0')),ring])); im=M(ic); st=2.0*np.sin((x*.9+y*.35)*3.1)*im; n=normals(blur(puff(im,12)+st,.8),.8); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); drop(g,im,2,4,5,.35); over(g,np.dstack([ramp(.28+.7*L,K('#8a7a5a','#f0e4c8','#ffffff')),im])); save(g,O+f'tamga{i}.webp',(340,340),80)
def aur():
    # compass
    S=840; y,x=np.mgrid[0:S,0:S]; X,Y=(x-420)/410,(y-420)/410; R=np.hypot(X,Y); M=M_('0 0 210 210',S,S); g=blank(S,S); h=np.interp(R,[0,.78,.82,.9,.96,1],[0,0,20,28,24,6])*3; n=normals(blur(h,2),.6); over(g,np.dstack([ramp(studio(n)+.06,GOLD),sm(1,.99,R)])); fc=sm(.80,.79,R); over(g,np.dstack([ramp(.75-.2*R,K('#c8b080','#fff6dc','#ffffff')),fc])); tk=M(''.join(f'<path d="M105 31V{37 if i%6 else 44}" transform="rotate({i*5} 105 105)"/>' for i in range(72)),1.3); g[...,:3]*=(1-.8*tk*fc)[...,None]; st=M('<path d="M105 46L112 98L164 105L112 112L105 164L98 112L46 105L98 98Z"/>'); g[...,:3]=g[...,:3]*(1-.22*st[...,None])+hexc('#0f9fb0')*.22*st[...,None]; save(g,O+'disha.webp',(560,560),82)
    W,H=150,660; M=M_('0 0 50 220',W,H); g=blank(W,H); over(g,lit(M('<path d="M25 6L36 110H14Z"/>'),14,K('#4a0420','#e03a72','#ff9ac0','#fff'),1)); over(g,metal(M('<path d="M25 214L36 110H14Z"/>'),14,SILVER)); over(g,metal(M('<circle cx="25" cy="110" r="10"/>'),16,GOLD)); save(g,O+'sui.webp',(75,330),86)
    # binocular mask piece: two barrels seen from behind
    W,H=1080,600; M=M_('0 0 360 200',W,H); g=blank(W,H)
    # socks and pegs
    for i,(c1,c2) in enumerate((('#e03a72','#ffd23f'),('#0f9fb0','#ffffff'))):
        W,H=300,450; M=M_('0 0 100 150',W,H); y=np.mgrid[0:H,0:W][0]/3.; g=blank(W,H); m=M('<path d="M22 8H66V78Q66 90 80 100Q96 112 84 128Q70 142 48 126Q22 108 22 84Z"/>'); b=np.where(((y//9)%2==0)[...,None],hexc(c1),hexc(c2)); kn=1+.08*np.sin(np.mgrid[0:H,0:W][1]*1.5); over(g,cloth(m,40,b,.9,kn[...,None],amb=.42,rim='#fff0c8')); save(g,O+f'moza{i}.webp',(160,240),82)
    W,H=90,210; M=M_('0 0 30 70',W,H); g=blank(W,H); a=lit(M('<path d="M6 4H13L14 66H8ZM24 4H17L16 66H22Z"/>'),9,K('#5a3a14','#c89a5a','#f0d0a0','#fff0d8'),1); over(g,a); over(g,metal(M('<path d="M4 30H26"/>',4),5,SILVER)); save(g,O+'chimti.webp',(45,105),86)
    # bus
    W,H=600,330; M=M_('0 0 200 110',W,H); g=blank(W,H); LE=K('#04240e','#1a6a34','#3aa85a','#a8e8a8','#fff'); m=M('<path d="M8 20Q10 10 22 10H178Q192 12 193 26V88Q192 94 186 94H14Q8 94 8 88Z"/>'); over(g,lit(m,30,K('#7a5a1a','#f0d08a','#fffbe8','#ffffff'),1,sp=.3)); over(g,lit(M('<path d="M8 56H193V88Q192 94 186 94H14Q8 94 8 88Z"/>'),18,LE,1,sp=.3)); over(g,lit(M('<path d="M18 22H48V48H18ZM54 22H84V48H54ZM90 22H120V48H90ZM126 22H156V48H126ZM162 22H186V60H162Z"/>'),9,K('#0a1a24','#2a5a70','#8ac8d8','#e8fbff'),.8,sp=.4)); over(g,lit(M('<path d="M40 2H150V11H40Z"/>'),8,K('#6a2a02','#ff8a2b','#ffd0a0'),1)); over(g,lit(M('<circle cx="190" cy="76" r="5"/>'),10,K('#c8a040','#fff4c0','#fff'),1))
    for cx in (46,150): over(g,lit(M(f'<circle cx="{cx}" cy="92" r="16"/>'),18,BLK,1)); over(g,metal(M(f'<circle cx="{cx}" cy="92" r="9"/>'),18,SILVER))
    save(g,O+'bus.webp',(360,198),84)
    # wooden arrow board
    for i,cl in enumerate((K('#7a2a04','#e0701a','#ff9a4a','#ffd0a0'),K('#02303a','#0f8090','#3ab8c4','#b0f0f4'),K('#6a4a02','#e0a81a','#ffd23f','#fff2b0'),K('#5a0a2a','#c02a5a','#f06a94','#ffc8d8'))):
        W,H=480,270; M=M_('0 0 160 90',W,H); g=blank(W,H); m=M('<path d="M8 12L122 8L152 44L124 80L8 76L14 44Z"/>'); a=lit(m,16,cl,.8,lo=.2,hi=.5,sp=.05); a[...,:3]*=(1+.10*grain(W,H,i+3,(1.4,34)))[...,None]; over(g,a); 
        for cy in (28,60): over(g,metal(M(f'<circle cx="26" cy="{cy}" r="3.600"/>'),7,SILVER))
        save(g,O+f'patti{i}.webp',(280,158),82)
    # canoe with paddle
    W,H=1080,420; M=M_('0 0 360 140',W,H); g=blank(W,H); over(g,lit(M('<path d="M20 22Q180 60 340 22Q330 52 180 56Q30 52 20 22Z"/>'),20,K('#1a0a04','#4a2410','#7a4a24'),1)); m=M('<path d="M8 12Q24 20 30 30Q180 66 330 30Q336 20 352 12Q350 84 300 104Q180 122 60 104Q10 84 8 12Z"/>'); a=lit(m,60,K('#7a1a02','#e8641a','#ff8a2b','#ffc890','#fff'),1,sp=.35); over(g,a); over(g,lit(M('<path d="M9 14Q24 24 31 34Q180 70 329 34Q336 24 351 14"/>',6),8,K('#3a1a08','#a8703a','#e8c08a','#fff0d8'),1)); save(g,O+'naav.webp',(720,280),82)
    W,H=780,150; M=M_('0 0 260 50',W,H); g=blank(W,H); WD=K('#3a1a08','#a8703a','#e8c08a','#fff0d8'); over(g,lit(M('<path d="M6 21H190V29H6ZM2 18H14V32H2Z"/>'),10,WD,1)); over(g,lit(M('<path d="M184 25Q200 6 236 8Q258 12 258 25T236 42Q200 44 184 25Z"/>'),24,WD,1)); save(g,O+'chappu.webp',(420,81),84)
    # logs and coals
    W,H=960,390; M=M_('0 0 320 130',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); LG=K('#120804','#3a2010','#7a4e2a','#b88a5a'); gl=np.exp(-(((x-160)/80)**2+((y-84)/26)**2)); g[...,:3]=hexc('#ff7a20')*gl[...,None]; g[...,3]=gl*.9
    for p,cx,cy in (('M36 104L262 60',36,104),('M284 104L58 60',284,104),('M60 116L262 112',60,116)): m=M(f'<path d="{p}"/>',26); drop(g,m,0,6,8,.4); a=lit(m,32,LG,1,sp=0); a[...,:3]*=(1+.16*grain(W,H,cx,(1.4,18)))[...,None]; em=np.clip(noise(W,H,12,3,cx),0,2)*np.exp(-((x-160)/56)**2); a[...,:3]+=em[...,None]*hexc('#ff6a14')*.8; over(g,a); e=M(f'<circle cx="{cx}" cy="{cy}" r="13"/>'); r=np.hypot(x-cx,y-cy); over(g,np.dstack([ramp(.6+.14*np.sin(r*2.2),K('#5a3a20','#b88a5a','#f0d0a0')),e]))
    save(g,O+'lakdi.webp',(640,260),82)
F=dict(jheel=jheel,pakshi=pakshi,patthar=patthar,aur=aur)
for a in sys.argv[1:]: F[a]()
