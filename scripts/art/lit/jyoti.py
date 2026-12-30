from kit import *
AL=K('#0c0e10','#3a4046','#8a939a','#d4dade','#ffffff'); GR=K('#040506','#101316','#262b30','#4a525a','#aab4bc'); NE=K('#2a4a00','#7ab800','#c8ff2e','#f0ffb8','#ffffff')
def disc():
    # the dark disc of the eclipse: a worn stone moon, seen almost in shadow
    S=900; y,x=np.mgrid[0:S,0:S]; X,Y=(x-450)/436,(y-450)/436; R=np.hypot(X,Y); m=np.clip((1-R)*436+.5,0,1); r=np.random.default_rng(4); h=noise(S,S,120,5,8)*9+noise(S,S,20,3,3)*1.2
    for i in range(70):
        a,q=r.random()*6.28,np.sqrt(r.random())*.95; rr=r.random()**3*.15+.018; d=np.hypot(X-q*np.cos(a),Y-q*np.sin(a))/rr; h+=rr*150*(-.9*np.exp(-(d/.75)**4)+.5*np.exp(-((d-1)/.2)**2))
    n=normals(h+436*np.sqrt(np.clip(1-R**2,0,1))*.55,1.0); L=np.clip(n@np.array([-.5,-.6,.62]),0,1); c=ramp(.03+.5*L**1.5,GR); rim=np.clip((R-.93)/.07,0,1)**2; c+=rim[...,None]*hexc('#C8FF2E')*.35; save(np.dstack([c,m]),O+'chaand.webp',(600,600),84)
def orb():
    S=900; y,x=np.mgrid[0:S,0:S]; X,Y=(x-450)/440,(y-450)/440; R=np.hypot(X,Y); m=np.clip((1-R)*440+.5,0,1); z=np.sqrt(np.clip(1-R**2,0,1)); n=np.stack([X,Y,z],-1)
    v=studio(n); c=ramp(v*.9,GR); 
    # three ring grooves with light inside, tilted
    ca,sa=np.cos(-.42),np.sin(-.42); u=X*sa+Y*ca; w=u*.93+z*.36
    for k,(q,wd) in enumerate(((.0,.030),(.26,.012),(-.24,.012))): g=np.exp(-((w-q)/wd)**2)*(R<1); c=c*(1-.8*np.exp(-((w-q)/(wd*2.4))**2))[...,None]; c+=g[...,None]*hexc('#C8FF2E')*1.25+np.exp(-((w-q)/(wd*5))**2)[...,None]*hexc('#8AD800')*.3
    c+=np.exp(-(((X+.36)/.2)**2+((Y+.52)/.1)**2))[...,None]*.55; save(np.dstack([c,m]),O+'gola-orb.webp',(600,600),86)
def manch():
    W,H=1080,480; g=blank(W,H); a,nx,yy=revolve([18,30,44,120,134,150],[120,130,132,132,150,152],180,W,H,GR,3.,1.3,sm_=5); over(g,a); M=M_('0 0 360 160',W,H); y,x=np.mgrid[0:H,0:W]/3.; top=M('<ellipse cx="180" cy="30" rx="130" ry="20"/>'); over(g,np.dstack([ramp(.36+.3*np.exp(-(((x-180)/80)**2+((y-32)/12)**2)),GR),top]))
    ln=M('<path d="M48 124Q180 146 312 124"/>',3); g[...,:3]+=ln[...,None]*hexc('#C8FF2E'); g[...,:3]+=blur(ln,14)[...,None]*hexc('#C8FF2E')*1.4*g[...,3:4]; save(g,O+'chabutra.webp',(720,320),84)
def box():
    # the unmarked black box: lower half with light inside, and its lid
    W,H=1080,720; M=M_('0 0 360 240',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); over(g,lit(M('<path d="M22 40H338L330 232H30Z"/>'),12,GR,1,sp=.25)); lp=M('<path d="M22 26H338V56H22Z"/>'); over(g,np.dstack([ramp(.55+.45*np.exp(-((x-180)/110)**2),NE),lp])); over(g,lit(M('<path d="M14 48H346V62H14Z"/>'),6,GR,1.2,sp=.3)); g[...,:3]*=(1+.05*noise(W,H,2,2,1))[...,None]; e=M('<path d="M160 142H200" />',5); g[...,:3]+=e[...,None]*hexc('#C8FF2E')*.9; save(g,O+'peti.webp',(720,480),84)
    H=390; M=M_('0 0 360 130',W,H); g=blank(W,H); over(g,lit(M('<path d="M20 14Q22 6 32 6H328Q338 6 340 14L352 124H8Z"/>'),16,GR,1.1,sp=.35)); save(g,O+'dhakkan.webp',(720,260),84)
def chhota():
    W,H=780,540; M=M_('0 0 260 180',W,H); y,x=np.mgrid[0:H,0:W]/3.
    # pass on a neon cord
    g=blank(W,H); cd=M('<path d="M112 -4Q104 40 130 60Q156 40 148 -4"/>',7); over(g,lit(cd,6,NE,1)); over(g,metal(M('<path d="M122 54H138V74H122Z"/>'),6,AL)); pm=M('<rect x="58" y="72" width="144" height="100" rx="11"/>'); drop(g,pm,3,9,11,.5); over(g,lit(pm,9,GR,1,sp=.3)); g[...,:3]+=M('<circle cx="98" cy="122" r="20"/>',5)[...,None]*hexc('#C8FF2E'); g[...,:3]+=(M('<path d="M132 106H184M132 122H184M132 138H164"/>',6)*.5)[...,None]; over(g,np.dstack([np.zeros((H,W,3)),M('<rect x="118" y="78" width="24" height="7" rx="3.5"/>')])); save(g,O+'pass.webp',(520,360),84)
    # stage clicker
    g=blank(W,H); T='rotate(-32 130 90)'; b=M(f'<rect transform="{T}" x="30" y="60" width="200" height="60" rx="30"/>'); drop(g,b,4,11,12,.5); over(g,metal(b,30,AL,1.1)); bt=M(f'<circle transform="{T}" cx="74" cy="90" r="21"/>'); over(g,lit(bt,14,NE,1)); bb=M(f'<circle transform="{T}" cx="126" cy="90" r="13"/>'); over(g,lit(bb,9,GR,1,sp=.4)); over(g,lit(M(f'<path transform="{T}" d="M164 84H206V96H164Z"/>'),5,GR,1)); save(g,O+'clicker.webp',(520,360),84)
    # demo table with small orb under glass
    g=blank(W,H); over(g,revolve([118,124,136,150,166,172],[96,104,106,104,88,60],130,W,H,GR,3.,1.4,sm_=9)[0]); o=np.asarray(Image.open(O+'gola-orb.webp').convert('RGBA').resize((210,210)),float)/255; over(g,o,285,168); r1=(x-130)/74; r2=(y-120)/110; q=np.hypot(r1,r2)*(y<122); dm=((np.hypot(r1,r2)<1)&(y<122)).astype(float); f=dm*(.05+.9*np.exp(-((np.hypot(r1,r2)-.985)/.018)**2)+.45*np.exp(-(((r1+.62)/.07)**2+((r2+.45)/.28)**2))); over(g,np.dstack([np.ones((H,W,3))*[.93,1,.9],blur(np.clip(f,0,.95),1)])); save(g,O+'sheesha.webp',(520,360),84)
def pad():
    S=420; M=M_('0 0 140 140',S,S); g=blank(S,S); b=M('<rect x="8" y="8" width="124" height="124" rx="34"/>'); over(g,metal(b,14,AL,1)); over(g,lit(M('<rect x="17" y="17" width="106" height="106" rx="27"/>'),9,GR,1.1,sp=.35)); save(g,O+'pad.webp',(280,280),84)
    W,H=1080,480; M=M_('0 0 360 160',W,H); y,x=np.mgrid[0:H,0:W]/3.; b=M('<rect x="6" y="6" width="348" height="148" rx="16"/>'); br=nd.gaussian_filter1d(np.random.default_rng(2).standard_normal((H,W)),60,axis=1); br/=br.std(); a=lit(b,8,AL,1,lo=.30,hi=.2,sp=.2); a[...,:3]=np.clip(a[...,:3]*(1+.07*br+.35*np.exp(-((x-110-y*.5)/50)**2)+.2*np.exp(-((x-270-y*.5)/16)**2))[...,None],0,1); g=blank(W,H); over(g,a)
    for cx in (22,338):
        for cy in (22,138): over(g,lit(M(f'<circle cx="{cx}" cy="{cy}" r="6"/>'),8,GR,1.2,sp=.5)); g[...,:3]*=(1-M(f'<path d="M{cx-3} {cy}H{cx+3}"/>',1.6)*.9)[...,None]
    save(g,O+'patti.webp',(760,338),84)
{'disc':disc,'orb':orb,'manch':manch,'box':box,'chhota':lambda:(orb(),chhota()),'pad':pad}[sys.argv[1]]()
