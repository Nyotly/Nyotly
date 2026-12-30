from lib import *
O='/tmp/lit/'
K=lambda *c:list(zip(np.linspace(0,1,len(c)),[q if len(q)==7 else '#'+''.join(z*2 for z in q[1:]) for q in c]))
def M_(vb,W,H): return lambda s,st=0:mask(s,vb,W,H,st)
def drop(c,m,dx,dy,s,op): sh=blur(np.roll(m,(dy,dx),(0,1)),s)*op; c[...,:3]*=(1-np.clip(sh,0,1))[...,None]
CORAL=K('#2a0806','#7a2016','#e05a40','#ff9a7a','#fff0e4')
def paint(m,R,cols,k=.7,g=.05,sd=1):
    n=normals(puff(m,R,1.6),k); L=np.clip(n@(np.array([-.42,-.62,.66])),0,1); sp=np.clip(n@(np.array([-.2,-.34,.92])),0,1)**60; H,W=m.shape; return np.dstack([ramp(.10+.58*L**1.4,cols)*(1+g*noise(W,H,3,2,sd))[...,None]+sp[...,None]*.18,m])
# the door, with a real hole for the brass eye
W,H=720,1440; M=M_('0 0 360 720',W,H); d=blank(W,H); al=M('<path d="M0 0H360V720H0Z"/>'); over(d,np.dstack([ramp(np.full((H,W),.47),CORAL)*(1+.05*noise(W,H,3,2,2)+.05*noise(W,H,60,2,3))[...,None],al]))
for x,y,w,h in [(26,24,140,236),(194,24,140,236),(26,580,140,118),(194,580,140,118)]:
    p=M(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>'); q=M(f'<rect x="{x+11}" y="{y+11}" width="{w-22}" height="{h-22}" rx="3"/>'); drop(d,np.clip(p-q,0,1),0,0,2,.55); over(d,paint(q,18,CORAL,.9)); hl=np.clip(p-np.roll(p,(-3,-3),(0,1)),0,1); d[...,:3]+=(hl*.30)[...,None]
hole=M('<circle cx="180" cy="402" r="86"/>'); ring=np.clip(M('<circle cx="180" cy="402" r="106"/>')-hole,0,1); drop(d,M('<circle cx="180" cy="402" r="106"/>'),8,18,16,.6); over(d,metal(ring,18,GOLD,k=1.1)); over(d,metal(M('<circle cx="180" cy="402" r="106"/>',2.5)*(1-hole),5,GOLD))
for a in range(8): an=a*np.pi/4+.39; over(d,metal(M(f'<circle cx="{180+96*np.cos(an):.1f}" cy="{402+96*np.sin(an):.1f}" r="4"/>'),7,GOLD,gain=.85))
sl=M('<rect x="118" y="528" width="124" height="26" rx="5"/>'); drop(d,sl,5,9,8,.6); over(d,metal(sl,14,GOLD)); over(d,metal(M('<rect x="130" y="535" width="100" height="12" rx="3"/>'),8,GOLD,gain=.55))
kn=M('<circle cx="322" cy="532" r="19"/>'); drop(d,kn,10,18,12,.7); over(d,metal(M('<rect x="306" y="502" width="32" height="78" rx="6"/>'),8,GOLD,gain=.8)); over(d,metal(kn,38,GOLD,k=1.1))
yy,xx=np.mgrid[0:H,0:W]; d[...,:3]*=(.34+.86*np.exp(-(((xx-330)/430)**2+((yy-760)/620)**2)))[...,None]; d[...,3]*=(1-hole); save(d,O+'darwaza.webp',(600,1200),76)
# bell
W=H=300; M=M_('0 0 100 100',W,H); b=blank(W,H); over(b,metal(M('<circle cx="50" cy="50" r="46"/>'),26,GOLD,k=1)); over(b,metal(M('<circle cx="50" cy="50" r="30"/>'),14,GOLD,gain=.55)); over(b,paint(M('<circle cx="50" cy="50" r="21"/>'),60,K('#8a7a60','#e8dcc0','#fff8ea','#ffffff'),.8)); save(b,O+'ghanti.webp',(200,200),84)
# gift
W,H=600,560; M=M_('0 0 200 186',W,H); g=blank(W,H); bd=M('<rect x="24" y="78" width="152" height="104" rx="4"/>'); y,x=np.mgrid[0:H,0:W]; dots=(np.hypot((x/3)%19-9.5,((y/3+9.5*(np.floor(x/57)%2)))%19-9.5)<3.2); dots=blur(dots.astype(float),1)[...,None]
def pap(m,R,c1='#1f8a86',c2='#ffe9b8'):
    n=normals(puff(m,R),.7); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); return np.dstack([(hexc(c1)*(1-dots)+hexc(c2)*dots)*(.28+.85*L)[...,None],m])
SAT=K('#3a0404','#a81a14','#ff4a34','#ff9a7a','#fff0e8')
over(g,pap(bd,10)); rb=M('<path d="M88 78H112V182H88Z"/>'); drop(g,rb,3,2,5,.5); over(g,metal(rb,30,SAT,gain=.75)); ld=M('<rect x="16" y="54" width="168" height="34" rx="5"/>'); drop(g,ld*0+M('<rect x="24" y="80" width="152" height="12"/>'),0,5,8,.8); over(g,pap(ld,12)); over(g,metal(M('<path d="M86 54H114V88H86Z"/>'),30,SAT,gain=.75))
for p in ['M98 54Q30 60 28 28Q28 6 52 10Q84 18 98 54Z','M102 54Q170 60 172 28Q172 6 148 10Q116 18 102 54Z']: q=M(f'<path d="{p}"/>'); drop(g,q,2,6,8,.35); over(g,metal(q,30,SAT,k=.9,gain=.85))
for p in ['M92 48Q50 48 46 30Q46 20 56 22Q76 26 92 48Z','M108 48Q150 48 154 30Q154 20 144 22Q124 26 108 48Z']: over(g,metal(M(f'<path d="{p}"/>'),14,K('#1a0202','#4a0a06','#8a1a10','#d8402a'),gain=.7))
over(g,metal(M('<rect x="84" y="36" width="32" height="26" rx="10"/>'),22,SAT)); save(g,O+'tohfa.webp',(400,373),82)
# milk
W,H=480,540; M=M_('0 0 160 180',W,H); g=blank(W,H)
for x0 in (8,82):
    p=f'M{x0+22} 6H{x0+48}V34Q{x0+66} 60 {x0+66} 82V166Q{x0+66} 176 {x0+56} 176H{x0+14}Q{x0+4} 176 {x0+4} 166V82Q{x0+4} 60 {x0+22} 34Z'; m=M(f'<path d="{p}"/>'); a=paint(m,60,K('#7a8a9a','#c8d4dc','#ffffff','#ffffff'),.9,.0); a[...,3]*=np.where(np.mgrid[0:H,0:W][0]<54*3,.45,.98); over(g,a); X=np.mgrid[0:H,0:W][1]/3-x0; g[...,:3]+=((sm(3,1,np.abs(X-14))*.6+sm(2,.5,np.abs(X-58))*.3)*m*sm(150,170,np.mgrid[0:H,0:W][0]))[...,None]; over(g,metal(M(f'<rect x="{x0+18}" y="2" width="34" height="13" rx="4"/>'),14,K('#2a0404','#c8281a','#ff7a5a','#fff')))
save(g,O+'doodh.webp',(320,360),82)
# padlock body, shackle, dial
W,H=780,960; M=M_('0 0 260 320',W,H); g=blank(W,H); over(g,metal(M('<path d="M70 150V84A60 60 0 0 1 190 84V150"/>',27),40,SILVER,k=1)); bd=M('<circle cx="130" cy="194" r="120"/>'); drop(g,bd,0,-6,12,.6); BL=K('#04101a','#0e3a4a','#2a7a86','#8ad8d8','#f4ffff'); over(g,metal(bd,64,BL,k=.9)); over(g,metal(M('<circle cx="130" cy="194" r="100"/>',5),8,SILVER)); save(g,O+'taala.webp',(520,640),80)
S=600; y,x=np.mgrid[0:S,0:S]; X,Y=(x-300)/300,(y-300)/300; R=np.hypot(X,Y); A=np.arctan2(Y,X); kn=sm(.02,-.01,R-(.985+.012*np.sin(A*90))); n=np.stack([np.cos(A)*sm(.86,1,R)*1.2,np.sin(A)*sm(.86,1,R)*1.2,np.ones_like(R)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); c=ramp(studio(n)*.30,K('#080a0c','#1c2226','#5a666a','#dfe8ea')); c+=((np.abs(np.cos(A-.8))**20+.6*np.abs(np.cos(A+.5))**30)*.10)[...,None]
c=c*(.8+.25*np.sin(A*90)*sm(.86,.95,R))[...,None]
g=np.dstack([c,kn]); M=M_('0 0 200 200',S,S); ts=''.join(f'<path d="M100 18V{30 if i%5 else 38}" transform="rotate({i*9} 100 100)"/>' for i in range(40)); t=M(ts,1.8); over(g,np.dstack([np.ones((S,S,3))*hexc('#fff3da'),t])); nu=M(''.join(f'<text x="100" y="54" font-family="DejaVu Sans" font-weight="bold" font-size="13" text-anchor="middle" transform="rotate({i*45} 100 100)">{i*5}</text>' for i in range(8))); over(g,np.dstack([np.ones((S,S,3))*hexc('#fff3da'),nu])); over(g,metal(M('<circle cx="100" cy="100" r="37"/>'),20,SILVER,k=1)); over(g,metal(M('<circle cx="100" cy="100" r="28"/>'),8,SILVER,gain=.75)); save(g,O+'chakri.webp',(420,420),82)
# radio
W,H=450,960; M=M_('0 0 150 320',W,H); g=blank(W,H); Bk=K('#050606','#1a1f1e','#46504e','#a8b4b0','#ffffff'); over(g,metal(M('<path d="M30 6Q30 2 37 2T44 6V110H30Z"/>'),12,Bk)); over(g,metal(M('<rect x="92" y="72" width="30" height="30" rx="5"/>'),12,Bk)); bd=M('<path d="M22 92H128Q140 92 140 106V296Q140 316 122 316H28Q10 316 10 296V106Q10 92 22 92Z"/>'); y,x=np.mgrid[0:H,0:W]; YL=K('#2a1402','#8a5206','#ffb81e','#ffdc7a','#fffbe8'); over(g,paint(bd,34,YL,.9)); gr=M('<rect x="24" y="168" width="102" height="86" rx="10"/>'); drop(g,gr,0,-3,5,.4); over(g,paint(gr,10,Bk,.7)); sl=((y/3-176)%11<5)*(gr>.9)*(y/3>174)*(y/3<250)*(np.abs(x/3-75)<42); g[...,:3]*=(1-.8*blur(sl.astype(float),1))[...,None]; sc=M('<rect x="24" y="110" width="102" height="44" rx="6"/>'); over(g,paint(sc,6,Bk,.6)); sc=M('<rect x="31" y="116" width="88" height="32" rx="3"/>'); over(g,np.dstack([ramp(.4+.4*(1-y/H*2)+.25*(((x+y)/3%120)<34),K('#1a2a10','#7a9a3a','#c8e06a','#f4ffc0')),sc]))
over(g,metal(M('<circle cx="42" cy="284" r="13"/>'),20,K('#2a0404','#c8281a','#ff7a5a','#fff'))); 
for cx in (82,110): over(g,metal(M(f'<rect x="{cx-10}" y="275" width="20" height="17" rx="5"/>'),14,Bk))
save(g,O+'radio.webp',(300,640),82)
# the disguise
W,H=900,660; M=M_('0 0 300 220',W,H); g=blank(W,H); fr=np.clip(M('<circle cx="78" cy="72" r="56"/><circle cx="222" cy="72" r="56"/><path d="M118 52Q150 34 182 52V70Q150 54 118 70Z"/>')-M('<circle cx="78" cy="72" r="43"/><circle cx="222" cy="72" r="43"/>'),0,1); BK=K('#020203','#0c0e12','#2a3038','#98a4b0','#ffffff'); sk=paint(M('<path d="M134 60Q150 52 166 60L176 112Q190 124 182 138Q168 152 150 146Q132 152 118 138Q110 124 124 112Z"/>'),50,K('#6a2a1a','#c87850','#f0ae82','#ffdcc0'),1.0,.03); over(g,sk); y,x=np.mgrid[0:H,0:W]; mo=M('<path d="M150 134Q132 122 104 128Q70 136 52 170Q30 178 22 160Q20 206 74 204Q124 200 150 162Q176 200 226 204Q280 206 278 160Q270 178 248 170Q230 136 196 128Q168 122 150 134Z"/>'); drop(g,mo,0,-3,6,.5); st=noise(W,H,2,1,4); hair=nd.gaussian_filter(np.random.default_rng(2).standard_normal((H,W)),(1.0,9)); hair/=hair.std(); a=metal(mo,34,K('#080302','#2a120a','#5a2e18','#b87848','#ffe0b8'),k=.9,gain=.75); a[...,:3]*=(1+.28*hair)[...,None]; over(g,a); br=M('<path d="M24 22Q60-6 124 24L118 38Q66 14 30 36ZM276 22Q240-6 176 24L182 38Q234 14 270 36Z"/>'); a=metal(br,14,K('#080302','#2a120a','#5a2e18','#b87848'),gain=.8); a[...,:3]*=(1+.28*hair)[...,None]; over(g,a); over(g,metal(fr,16,BK,k=1.1))
for cx in (78,222): lens=M(f'<circle cx="{cx}" cy="72" r="43"/>'); X,Y=x/3-cx,y/3-72; over(g,np.dstack([np.ones((H,W,3)),lens*(.10+.34*sm(4,2,np.abs(X+Y*.5+14)-7)*sm(40,30,np.hypot(X,Y)))]))
save(g,O+'bhes.webp',(600,440),82)
# pot plant, big leaves with a gap in the middle
W,H=690,720; M=M_('-25 0 230 240',W,H); g=blank(W,H); LF=K('#04160c','#0e4a26','#2a8a48','#8ad878','#f0ffd8'); LF2=K('#030f0a','#083620','#1a6a3a','#5ab060','#d8ffc8')
for i,(an,L,w) in enumerate([(-78,108,30),(78,108,30),(-52,128,32),(52,128,32),(-22,134,30),(22,134,30),(-98,84,26),(98,84,26),(-36,96,26),(38,98,26)]):
    q=f'<path transform="translate(90 172) rotate({an})" d="M0 0Q{-w} {-L*.45} 0 {-L}Q{w} {-L*.45} 0 0Z"/>'; m=M(q); drop(g,m,4,8,8,.4); a=metal(m,34,LF2 if i<4 else LF,k=.7,gain=.72); v=M(f'<path transform="translate(90 172) rotate({an})" d="M0 0V{-L*.92}'+''.join(f'M0 {-L*t:.0f}L{-w*.42:.0f} {-L*(t+.12):.0f}M0 {-L*t:.0f}L{w*.42:.0f} {-L*(t+.12):.0f}' for t in (.2,.35,.5,.65))+'"/>',1.3)*m; a[...,:3]+=(v*.22)[...,None]*hexc('#d8ffb0'); over(g,a)
pt=M('<path d="M46 170H134L124 232Q122 238 114 238H66Q58 238 56 232Z"/>'); x=np.mgrid[0:H,0:W][1]/3-25; nx=np.clip((x-90)/43,-1,1); n=np.stack([nx,0*nx,np.sqrt(1-nx**2)],-1); PT=K('#3a0a06','#a83a20','#ff7a50','#ffc8a0','#fff'); over(g,np.dstack([ramp(studio(n)*.72,PT),pt])); rm=M('<rect x="40" y="160" width="100" height="21" rx="4"/>'); drop(g,rm,0,8,8,.5); over(g,np.dstack([ramp(studio(n)*.82,PT),rm])); save(g,O+'gamla.webp',(384,400),80)
# clip and switch
W,H=180,300; M=M_('0 0 60 100',W,H); g=blank(W,H); over(g,metal(M('<path d="M22 30V74Q22 88 32 88T42 74V22Q42 8 28 8T14 22V72"/>',6),9,SILVER)); save(g,O+'pin.webp',(90,150),86)
W,H=600,840; M=M_('0 0 200 280',W,H); g=blank(W,H); over(g,metal(M('<rect x="6" y="6" width="188" height="268" rx="16"/>'),13,GOLD,k=.8)); y,x=np.mgrid[0:H,0:W]; hh=nd.gaussian_filter(np.random.default_rng(5).standard_normal((H,W)),(.5,40)); hh/=hh.std(); g[...,:3]*=(1+.07*hh)[...,None]
for cy in (34,246): over(g,metal(M(f'<circle cx="100" cy="{cy}" r="9"/>'),20,GOLD)); g[...,:3]*=(1-.7*M(f'<path d="M94 {cy-4}L106 {cy+4}"/>',2.5))[...,None]
over(g,metal(M('<circle cx="100" cy="140" r="42"/>'),20,GOLD,gain=.8)); g[...,:3]*=(1-.93*M('<rect x="86" y="112" width="28" height="56" rx="14"/>'))[...,None]; save(g,O+'switch.webp',(400,560),82)
W,H=180,360; M=M_('0 0 60 120',W,H); g=blank(W,H); over(g,metal(M('<path d="M22 112L14 26Q14 6 30 6T46 26L38 112Q30 118 22 112Z"/>'),46,GOLD,k=1.1)); save(g,O+'dandi.webp',(120,240),84)

# three heads for the hats: skin, hair, ears; eyes are drawn on the page so that they can look round
for k,(sk,hr,f) in enumerate([('#d79a6a','#120806','M8 66Q2 6 60 4Q118 6 112 66Q104 34 84 30Q52 44 24 34Q12 44 8 66Z'),('#a8683e','#1a0c06','M6 74Q-2 4 60 2Q122 4 114 74Q106 52 100 34Q74 40 48 26Q24 34 18 50Q10 60 6 74Z'),('#e8b48a','#3a1c0e','M10 60Q8 8 60 6Q112 8 110 60Q104 36 88 26Q70 36 60 24Q46 38 30 28Q14 38 10 60Z')]):
    W,H=480,560; M=M_('-10 -6 140 152',W,H) if 0 else M_('0 0 120 140',W,H); g=blank(W,H); S=K('#3a1408',*[('#%02x%02x%02x'%tuple(int(v*255) for v in hexc(sk)*q)) for q in (.55,1)],'#ffe4c8','#fff6ea'); S[2]=(.62,S[2][1])
    for cx in (9,111): over(g,paint(M(f'<ellipse cx="{cx}" cy="78" rx="9" ry="13"/>'),30,S,.8,.02))
    over(g,paint(M('<path d="M60 8C96 8 110 36 108 72C106 112 84 138 60 138C36 138 14 112 12 72C10 36 24 8 60 8Z"/>'),170,S,1.15,.02)); hm=M(f'<path d="{f}"/>'); drop(g,hm*0+hm,0,8,8,.35); a=metal(hm,40,K('#060302',hr,'#5a3420','#c89060'),k=.8,gain=.8); hh=nd.gaussian_filter(np.random.default_rng(k).standard_normal((H,W)),(8,1)); hh/=hh.std(); a[...,:3]*=(1+.22*hh)[...,None]; over(g,a); no=M('<path d="M53 92Q60 86 67 92Q70 101 60 102Q50 101 53 92Z"/>'); over(g,paint(no,20,S,1,.02),0,0,.8); save(g,O+f'sir{k}.webp',(240,280),82)
