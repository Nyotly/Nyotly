from kit import *
STL=K('#141418','#5a5a60','#a8a8b0','#f0f0f4','#fff'); GD=K('#3a2004','#a86a14','#f5b84b','#ffe6b0','#fff'); EB=K('#040506','#16191e','#3a4048','#a8b2bc','#fff'); TE=K('#02161a','#0a3c44','#1f6a74','#8ad0d4','#f0ffff'); RD=K('#3a0410','#9a1a26','#d8404a','#ff9a9a','#fff0f0'); IV=K('#8a7a6a','#eadfd0','#fffaf2','#fff'); YE=K('#5a3400','#d8900a','#ffc040','#ffe8a8','#fffbe8'); LE=K('#042a18','#14603a','#3f9a62','#a8e4b8','#f2fff4'); BL=K('#04183a','#1a4a8a','#3f86d0','#a8d4f8','#f2f9ff'); WD=K('#2a1206','#7a4420','#b87440','#f0c898','#fff4e4')
def chakri():
    S=900; M=M_('0 0 300 300',S,S); y,x=np.mgrid[0:S,0:S]/3.; g=blank(S,S); r=np.hypot(x-150,y-150)
    fl=np.clip(M('<circle cx="150" cy="150" r="116"/>')-M('<circle cx="150" cy="150" r="40"/>'),0,1); a=lit(fl,5,K('#0a0604','#2a1a12','#4a3224','#a88a70'),.6,sp=0); a[...,:3]*=(.86+.26*np.sin(r*2.6))[...,None]; over(g,a)
    d='<circle cx="150" cy="150" r="146"/>'; ho=''.join(f'<circle cx="{150+86*np.cos(t):.1f}" cy="{150+86*np.sin(t):.1f}" r="36"/>' for t in np.arange(5)*2*np.pi/5-np.pi/2)+'<circle cx="150" cy="150" r="12"/>'
    m=np.clip(M(d)-M(ho),0,1); drop(g,m,3,8,8,.45); b=metal(m,7,STL); t=np.arctan2(y-150,x-150); b[...,:3]*=(.80+.24*np.cos(2*t-.8)+.05*np.sin(r*3))[...,None]; over(g,b); over(g,metal(M('<circle cx="150" cy="150" r="142"/>',6),4,STL)); over(g,metal(np.clip(M('<circle cx="150" cy="150" r="28"/>')-M('<circle cx="150" cy="150" r="12"/>'),0,1),6,GD)); save(g,O+'chakri.webp',(600,600),84)
def machine():
    W,H=1050,900; M=M_('0 0 350 300',W,H); g=blank(W,H); L=lambda p,R,cl,k=1,sp=.25,st=0,mt=0:(drop(g,(m:=M(p,st)),3,8,8,.4),over(g,metal(m,R,cl) if mt else lit(m,R,cl,k,sp=sp)))
    L('<path d="M96 268L70 300H282L254 268Z"/>',8,EB); L('<path d="M54 74Q54 58 70 58H280Q298 58 298 76V256Q298 272 280 272H70Q54 272 54 256Z"/>',18,TE,1.1,.4); L('<path d="M66 84Q66 70 80 70H272Q286 70 286 84V246Q286 260 272 260H80Q66 260 66 246Z" />',2,GD,1,.4,3,1)
    L('<path d="M150 40H202V60H150ZM156 24H196V40H156Z"/>',8,EB); L('<path d="M84 96H190V240H84Z"/>',7,EB,.9,.3)
    for cy in (112,224): L(f'<circle cx="137" cy="{cy}" r="17"/>',8,STL,1,.4,0,1); L(f'<path d="M137 {cy-11}V{cy+11}M126 {cy}H148"/>',2,EB,1,.2,3)
    L('<path d="M106 140H168V196H106Z"/>',5,STL,1,.3,0,1); w=M('<path d="M118 150H156V186H118Z"/>'); over(g,np.dstack([np.ones((H,W,3))*hexc('#fff0c0'),w])); add(g,(blur(w,22)[...,None]*hexc('#ffb040')*.8)*(g[...,3:]>0))
    for i,cl in enumerate((RD,YE,LE)): L(f'<circle cx="{222+i*24}" cy="232" r="8"/>',7,cl,1,.6)
    y,x=np.mgrid[0:H,0:W]/3.; L('<circle cx="240" cy="134" r="40"/>',12,EB,1.1,.4); L('<circle cx="240" cy="134" r="33"/>',5,GD,1,.4,6,1); ls=M('<circle cx="240" cy="134" r="27"/>'); r=np.hypot(x-240,y-134)/27; c=hexc('#0a1a30')[None,None]*(1-.5*r[...,None])+np.clip(1-np.hypot(x-231,y-124)/16,0,1)[...,None]*hexc('#bfe4ff')*.9+np.clip(1-np.hypot(x-251,y-145)/11,0,1)[...,None]*hexc('#c07aff')*.6; over(g,np.dstack([np.clip(c,0,1),ls])); L('<path d="M210 196H288V210H210Z"/>',4,GD,1,.3,0,1); save(g,O+'machine.webp',(700,600),84)
def dibbe():
    S=480; M=M_('0 0 160 160',S,S)
    for i,cl in enumerate((STL,GD,K('#0a1a1c','#2a5a60','#6aa4a8','#d4f4f4','#fff'),RD)):
        g=blank(S,S); m=M('<ellipse cx="80" cy="92" rx="74" ry="56"/>'); drop(g,m,2,8,7,.4); over(g,metal(m,8,cl) if i<3 else lit(m,8,cl,1,sp=.5)); m=M('<ellipse cx="80" cy="76" rx="74" ry="56"/>'); drop(g,m,0,4,4,.35); a=metal(m,10,cl) if i<3 else lit(m,10,cl,1,sp=.5); over(g,a); 
        for rx in (58,46): q=M(f'<ellipse cx="80" cy="76" rx="{rx}" ry="{rx*.757:.0f}"/>',2); g[...,:3]*=(1-.3*q)[...,None]; q=np.roll(q,3,0); g[...,:3]=1-(1-g[...,:3])*(1-.35*q)[...,None]
        save(g,O+f'dibba{i}.webp',(320,320),84)
def chhata():
    W,H=960,960; M=M_('0 0 320 320',W,H)
    for n,cs in (('khula',(RD,YE,LE,BL,RD,YE)),):
        g=blank(W,H); st=M('<path d="M160 60V286Q160 306 142 306T124 288" />',7); drop(g,st,2,5,5,.35); over(g,lit(st,4,WD,1,sp=.5)); X=[8,52,108,160,212,268,312]; tp=(160,34)
        dome=M('<path d="M8 168Q24 44 160 34Q296 44 312 168Q290 150 268 168Q240 148 212 168Q186 148 160 168Q134 148 108 168Q80 148 52 168Q30 150 8 168Z"/>'); drop(g,dome,2,10,10,.35)
        for i in range(6):
            a,b=X[i],X[i+1]; c1=(a-160)*.92+160; c2=(b-160)*.92+160; m=M(f'<path d="M{a} 168Q{c1:.0f} 70 160 34Q{c2:.0f} 70 {b} 168Q{(a+b)/2:.0f} 148 {a} 168Z"/>'); over(g,lit(m,13,cs[i],1.1,sp=.35))
        y,x=np.mgrid[0:H,0:W]/3.; g[...,:3]*=(1-.35*dome*np.clip((x-150)/220,0,1)-.0)[...,None]; add(g,(np.clip(1-np.hypot((x-96)/60,(y-80)/34),0,1)**1.5*dome)[...,None]*hexc('#ffffff')*.35); over(g,metal(M('<path d="M156 20H164V38H156Z"/>'),3,GD)); save(g,O+'chhata-khula.webp',(640,640),84)
    W,H=360,960; M=M_('0 0 120 320',W,H); g=blank(W,H); st=M('<path d="M60 14V286Q60 306 44 306T28 288" />',7); drop(g,st,2,5,5,.35); over(g,lit(st,4,WD,1,sp=.5))
    for d,cl in (('M60 30L30 214Q34 224 46 216Z',RD),('M60 30L90 214Q86 224 74 216Z',LE),('M60 30L42 216Q52 228 62 218Z',YE),('M60 30L78 216Q68 228 58 218Z',BL)): m=M(f'<path d="{d}"/>'); drop(g,m,1,4,4,.3); over(g,lit(m,9,cl,1.1,sp=.35))
    over(g,metal(M('<path d="M56 8H64V34H56Z"/>'),3,GD)); save(g,O+'chhata-band.webp',(240,640),84)
def chai():
    W,H=780,540; M=M_('0 0 260 180',W,H); g=blank(W,H)
    for cx in (58,130,202):
        y,x=np.mgrid[0:H,0:W]/3.; gl=M(f'<path d="M{cx-27} 44L{cx-20} 160Q{cx} 168 {cx+20} 160L{cx+27} 44Z"/>'); drop(g,gl,2,7,8,.35); q=(x-cx)/25; base=np.clip(.55+.45*np.cos(q*1.5)-.18*q,0,1)[...,None]; tea=hexc('#c87a3a')*base+hexc('#5a2408')*(1-base); lq=(y>62)[...,None]; col=np.where(lq,tea,hexc('#e8f0f0')*(.6+.4*base)); rb=(np.sin(q*13)>.72)[...,None]; col=np.clip(col*(1+.18*rb),0,1); al=gl*np.where(y>62,.97,.42); over(g,np.dstack([col,al])); over(g,lit(M(f'<ellipse cx="{cx}" cy="62" rx="25" ry="6.500"/>'),4,K('#8a4a1a','#c8803e','#e8ac6c','#ffe0b8'),1,.06)); over(g,np.dstack([np.ones((H,W,3)),blur(M(f'<path d="M{cx-19} 52L{cx-14} 150" />',5),1.4)*.7])); over(g,np.dstack([np.ones((H,W,3)),M(f'<ellipse cx="{cx}" cy="44" rx="27" ry="6.500"/>',1.8)*.85])); over(g,np.dstack([np.ones((H,W,3)),M(f'<path d="M{cx-20} 157Q{cx} 165 {cx+20} 157"/>',2.4)*.6]))
    save(g,O+'chai.webp',(520,360),84)
    g=blank(W,H); pl=M('<ellipse cx="130" cy="130" rx="122" ry="38"/>'); drop(g,pl,2,9,9,.4); over(g,metal(pl,9,STL)); over(g,lit(M('<ellipse cx="130" cy="126" rx="100" ry="28"/>'),6,IV,.6)); rg=np.random.default_rng(5); BH=K('#4a1c04','#b05a10','#e89a30','#ffd88a','#fff4d8')
    for i in range(22):
        t=rg.random()*6.28; rr=(1-i/24)*76; cx=130+rr*np.cos(t); cy=122-i*2.6+rr*.22*np.sin(t); pts=[(cx+(17+rg.random()*9)*np.cos(a),cy+(13+rg.random()*8)*np.sin(a)) for a in np.arange(9)*.698]; d='M'+' '.join(f'{(pts[k][0]+pts[(k+1)%9][0])/2:.1f} {(pts[k][1]+pts[(k+1)%9][1])/2:.1f}Q{pts[(k+1)%9][0]:.1f} {pts[(k+1)%9][1]:.1f}' for k in range(9))+f' {(pts[0][0]+pts[1][0])/2:.1f} {(pts[0][1]+pts[1][1])/2:.1f}Z'; m=M(f'<path d="{d}"/>'); drop(g,m,1,4,4,.4); a=lit(m,11,BH,1.2,.12,seed_ if (seed_:=i+3) else 1,sp=.3); over(g,a); over(g,lit(M(f'<path d="M{cx-11:.0f} {cy:.0f}Q{cx:.0f} {cy-12:.0f} {cx+11:.0f} {cy-2:.0f}" />',2.4),2,K('#6a2408','#c86a1a','#f0b860','#fff0c8'),1))
    over(g,lit(M('<path d="M196 104Q226 84 240 60Q236 96 206 116Z"/>'),6,LE,1,sp=.5)); save(g,O+'bhaji.webp',(520,360),84)
if __name__=='__main__': {k:v for k,v in globals().items() if callable(v)}[sys.argv[1]]()
