from lib import *
import sys
O='/tmp/lit/'
K=lambda *c:list(zip(np.linspace(0,1,len(c)),[q if len(q)==7 else '#'+''.join(z*2 for z in q[1:]) for q in c]))
def M_(vb,W,H): return lambda s,st=0:mask(s,vb,W,H,st)
def drop(c,m,dx,dy,s,op): sh=blur(np.roll(m,(dy,dx),(0,1)),s)*op; c[...,:3]*=(1-np.clip(sh,0,1))[...,None]
def paint(m,R,cols,k=.7,g=.04,sd=1):
    n=normals(puff(m,R,1.6),k); L=np.clip(n@(np.array([-.42,-.62,.66])),0,1); sp=np.clip(n@(np.array([-.2,-.34,.92])),0,1)**60; H,W=m.shape; return np.dstack([ramp(.10+.58*L**1.4,cols)*(1+g*noise(W,H,3,2,sd))[...,None]+sp[...,None]*.18,m])
def hair(m,R,cols,ang=(8,1),sd=2,k=.9):
    H,W=m.shape; h=nd.gaussian_filter(np.random.default_rng(sd).standard_normal((H,W)),ang); h/=h.std(); a=metal(m,R,cols,k=k,gain=.8); a[...,:3]*=np.clip(1+.26*h,0,2)[...,None]; return a
BK=K('#020203','#101218','#30363e','#98a4b0','#ffffff'); HR=K('#040202','#140806','#3e1e12','#9a6038','#ffe0b8')
def rays():   # painted poster ground: brush grain, two inks, worn paper
    W,H=720,1440; y,x=np.mgrid[0:H,0:W].astype(float); cx,cy=360,860; A=np.arctan2(y-cy,x-cx); R=np.hypot(x-cx,y-cy); s=blur((np.sin(A*14)>0).astype(float),1.6); br=noise(W,H,6,3,3); st=nd.gaussian_filter(np.random.default_rng(4).standard_normal((H,W)),(2,22)); st/=st.std(); t=np.clip(R/900,0,1); a=ramp(t,K('#ffd84a','#ff9a1a','#f0521a','#a81e2e')); b=ramp(t,K('#fff0a0','#ffc23a','#ff7a1a','#d83a28')); c=a*(1-s[...,None])+b*s[...,None]; c*=(1+.05*br+.045*st)[...,None]; cr=np.zeros((H,W))
    for q in (480,960): cr+=np.exp(-((y-q-3*np.sin(x/90))/1.8)**2)
    cr+=np.exp(-((x-360-3*np.sin(y/110))/1.8)**2); c=c*(1-.18*cr[...,None]); c+=(np.roll(cr,2,0)*.10)[...,None]; sp=np.clip(noise(W,H,2,1,8)-2.1,0,1); c=c*(1-sp[...,None])+np.array([1,.95,.85])*sp[...,None]*1.; save(c,O+'kiran.webp',(600,1200),66)
def slate():
    W,H=1080,900; M=M_('0 0 360 300',W,H); g=blank(W,H); bd=M('<rect x="8" y="62" width="344" height="230" rx="8"/>'); yy,xx=np.mgrid[0:H,0:W]; ck=nd.gaussian_filter(np.random.default_rng(3).standard_normal((H,W)),(3,26)); ck/=ck.std(); a=paint(bd,9,K('#06070a','#1a1e24','#2c323a','#5a646e'),.6,.03); a[...,:3]+=(np.clip(ck,0,3)*.014)[...,None]; over(g,a)
    ln=M('<path d="M8 146H352M8 206H352M122 146V292M236 146V206M236 206V292"/>',2.6); over(g,np.dstack([np.ones((H,W,3))*.93*(1+.1*ck[...,None]),np.clip(ln*(1+.3*ck),0,1)*.92]))
    def stripes(y0,flip):
        m=M(f'<rect x="8" y="{y0}" width="344" height="34" rx="4"/>'); s=blur((((xx/3+(1 if flip else -1)*(yy/3-y0))%68)<34).astype(float),1.1); n=normals(puff(m,9,1.4),.7); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); return np.dstack([(hexc('#f6f0e2')*s[...,None]+hexc('#14161a')*(1-s[...,None]))*(.3+.85*L)[...,None],m])
    over(g,stripes(64,False)); 
    for cx,cy in [(24,81),(24,114),(40,97)]: over(g,metal(M(f'<circle cx="{cx}" cy="{cy}" r="5"/>'),14,SILVER))
    save(g,O+'takhti.webp',(900,750),80)
    W,H=1080,132; M=M_('0 0 360 44',W,H); yy,xx=np.mgrid[0:H,0:W]; g=blank(W,H); m=M('<rect x="8" y="5" width="344" height="34" rx="4"/>'); s=blur((((xx/3+(yy/3-5))%68)<34).astype(float),1.1); n=normals(puff(m,9,1.4),.7); L=np.clip(n@np.array([-.42,-.62,.66]),0,1); over(g,np.dstack([(hexc('#f6f0e2')*s[...,None]+hexc('#14161a')*(1-s[...,None]))*(.3+.85*L)[...,None],m])); over(g,metal(M('<circle cx="24" cy="22" r="8"/>'),24,SILVER)); save(g,O+'baazu.webp',(900,110),82)
def star3():
    W,H=840,900; V='0 0 280 300'
    # the hero: a swoop of hair, sideburns, gold aviators, a scarf knotted at the neck
    M=M_(V,W,H); g=blank(W,H); over(g,hair(M('<path d="M52 118Q30 40 112 18Q196-4 228 52Q242 78 230 124Q222 86 200 68Q150 92 84 76Q64 90 52 118ZM50 112L66 108L72 176L58 178ZM232 112L216 108L210 176L224 178Z"/>'),46,HR,(2,14),2))
    gl='M66 110Q104 96 132 112Q136 152 104 166Q68 162 66 110ZM216 110Q178 96 150 112Q146 152 178 166Q214 162 216 110Z'; lm=M(f'<path d="{gl}"/>'); yy,xx=np.mgrid[0:H,0:W]; le=ramp((yy/3-100)/70,K('#1a0a2a','#5a1e4a','#e05a3a','#ffc25a')); le+=(sm(26,18,np.abs((xx/3+yy/3*.7)%150-70))*.32)[...,None]; over(g,np.dstack([le,lm*.96])); over(g,metal(M(f'<path d="{gl}"/>',5),9,GOLD,k=1.2)); over(g,metal(M('<path d="M128 112Q141 104 154 112M124 100H158"/>',4.5),8,GOLD,k=1.2))
    over(g,hair(M('<path d="M141 196Q118 184 92 200Q116 212 141 204Q166 212 190 200Q164 184 141 196Z"/>'),18,HR,(1,8),5)); sc=K('#2a0410','#a81a3a','#ff5a7a','#ffc0c8','#fff'); over(g,metal(M('<path d="M66 236Q140 268 216 236L222 258Q140 290 60 258Z"/>'),30,sc,gain=.75)); over(g,metal(M('<path d="M140 262L176 296L150 300L134 276ZM138 262L98 290L116 298L144 276Z"/>'),24,sc,gain=.75)); over(g,metal(M('<rect x="124" y="250" width="34" height="28" rx="12"/>'),26,sc,gain=.8)); save(g,O+'hero.webp',(620,664),82)
    # the heroine: hair as tall as it will go, a flower, cat-eye glasses with dots, lipstick, pearls
    g=blank(W,H); over(g,hair(M('<path d="M46 150Q26 70 70 44Q92-4 150 4Q214 2 224 52Q258 84 236 152Q232 178 246 196Q222 204 212 176Q222 120 196 92Q140 112 88 90Q60 116 68 176Q60 204 34 196Q50 176 46 150Z"/>'),60,HR,(2,14),7)); over(g,metal(M('<path d="M58 60Q140 92 226 60L230 74Q140 106 54 74Z"/>'),18,K('#04201e','#0f6a62','#3ad0b8','#c8fff0','#fff'),gain=.75)); PT=K('#4a0424','#c81e6a','#ff6aa8','#ffd0e4','#fff')
    for a in range(6): over(g,metal(M(f'<ellipse cx="0" cy="-15" rx="11" ry="16" transform="translate(212 58) rotate({a*60})"/>'),26,PT,gain=.8))
    over(g,metal(M('<circle cx="212" cy="58" r="8"/>'),20,GOLD)); ce='M58 100Q104 104 130 122Q132 156 100 160Q68 158 58 100ZM224 100Q178 104 152 122Q150 156 182 160Q214 158 224 100Z'; dots=blur((np.hypot((xx/3)%15-7.5,(yy/3+7.5*(np.floor(xx/45)%2))%15-7.5)<3).astype(float),1)[...,None]; fr=M(f'<path d="{ce}"/>',13); a=metal(fr,18,K('#1a0408','#c8281a','#ff6a4a','#ffd8c8','#fff'),k=1); a[...,:3]=a[...,:3]*(1-dots)+dots*(a[...,:3].mean(-1,keepdims=True)*1.1+.35); lm=M(f'<path d="{ce}"/>'); le=ramp((yy/3-100)/62,K('#0a1a1e','#12444a','#3a9a92')); le+=(sm(22,15,np.abs((xx/3+yy/3*.7)%140-60))*.35)[...,None]; over(g,np.dstack([le,lm*.96])); over(g,a); over(g,a*0+metal(M('<path d="M126 122Q141 114 156 122"/>',8),10,K('#1a0408','#c8281a','#ff6a4a','#ffd8c8')))
    LP=K('#3a0208','#b80e26','#ff3a4a','#ffb0b0','#fff'); over(g,metal(M('<path d="M104 206Q124 190 141 199Q158 190 178 206Q160 212 141 210Q122 212 104 206Z"/>'),16,LP,gain=.85)); over(g,metal(M('<path d="M104 207Q122 214 141 212Q160 214 178 207Q162 230 141 230Q120 230 104 207Z"/>'),24,LP,gain=.95))
    for i in range(15): t=(i-7)/7; over(g,metal(M(f'<circle cx="{141+t*74:.1f}" cy="{276-26*t*t:.1f}" r="7"/>'),22,K('#4a3a3a','#c8b0a8','#fff0e8','#ffffff')))
    save(g,O+'heroine.webp',(620,664),82)
    # the villain: white hat, one gold monocle, a thin moustache, a chain
    g=blank(W,H); WH=K('#5a4a40','#b8a898','#f4e8d8','#ffffff'); cr=M('<path d="M72 92Q70 14 104 16Q124 20 141 32Q158 20 178 16Q212 14 210 92Z"/>'); over(g,cloth(cr,60,'#f0e4d0',k=.9,tex=(1+.05*noise(W,H,2,2,3))[...,None])); bd=M('<path d="M70 72Q141 92 212 72L213 96Q141 116 69 96Z"/>'); over(g,metal(bd,16,K('#0a0206','#3a0a1a','#8a1a34','#ff8aa0'),gain=.75)); br=M('<path d="M14 92Q40 76 72 90Q141 114 210 90Q242 76 268 92Q236 128 141 130Q46 128 14 92Z"/>'); drop(g,br,0,-5,8,.4); over(g,cloth(br,26,'#f6ecda',k=.8,tex=(1+.05*noise(W,H,2,2,4))[...,None]))
    over(g,hair(M('<path d="M66 122L82 126L84 176L70 172ZM216 122L200 126L198 176L212 172ZM84 142Q102 132 124 142L122 148Q102 140 86 150Z"/>'),14,HR,(8,1),3)); ey=M('<circle cx="184" cy="160" r="25"/>'); le=ramp((yy/3-135)/50,K('#e8f4f8','#9ab8c8','#4a6a80')); over(g,np.dstack([le,ey*.5])); over(g,np.dstack([np.ones((H,W,3)),ey*sm(9,6,np.abs((xx/3+yy/3*.7)-290))*.7])); over(g,metal(M('<circle cx="184" cy="160" r="26"/>',5.5),9,GOLD,k=1.2))
    for i in range(20): t=i/19; over(g,metal(M(f'<circle cx="{208+20*np.sin(t*3.0):.1f}" cy="{170+t*108:.1f}" r="2.600"/>'),7,GOLD))
    over(g,hair(M('<path d="M141 206Q126 198 108 208Q92 216 78 200Q84 222 108 220Q130 218 141 210Q152 218 174 220Q198 222 204 200Q190 216 174 208Q156 198 141 206Z"/>'),12,HR,(1,6),9))
    for i in range(17): t=(i-8)/8; over(g,metal(M(f'<ellipse cx="{141+t*84:.1f}" cy="{284-34*t*t:.1f}" rx="7" ry="5" transform="rotate({-t*38:.0f} {141+t*84:.1f} {284-34*t*t:.1f})"/>',3),6,GOLD))
    save(g,O+'khalnayak.webp',(620,664),82)
def props():
    # reel
    S=720; M=M_('0 0 240 240',S,S); g=blank(S,S); y,x=np.mgrid[0:S,0:S]; R=np.hypot(x/3-120,y/3-120); A=np.arctan2(y/3-120,x/3-120); film=M('<circle cx="120" cy="120" r="96"/>'); c=ramp(.12+.10*np.sin(R*3.1)+.55*np.abs(np.cos(A-.8))**14+.35*np.abs(np.cos(A+.5))**22,K('#0a0404','#3a1410','#a8503a','#ffd8c0')); over(g,np.dstack([c,film])); hl=''.join(f'<circle cx="{120+64*np.cos(i*2*np.pi/5-1.57):.1f}" cy="{120+64*np.sin(i*2*np.pi/5-1.57):.1f}" r="31"/>' for i in range(5)); pl=np.clip(M('<circle cx="120" cy="120" r="114"/>')-M(hl)-M('<circle cx="120" cy="120" r="9"/>'),0,1); drop(g,pl*.0+pl,4,8,8,.45); over(g,metal(pl,12,SILVER,k=.9)); over(g,metal(M('<circle cx="120" cy="120" r="24"/>')-M('<circle cx="120" cy="120" r="9"/>'),22,GOLD)); g[...,3]*=(1-M('<circle cx="120" cy="120" r="8"/>')); save(g,O+'reel.webp',(420,420),82)
    # briefcase shut and open
    TN=K('#1a0a04','#5a2a10','#b86a30','#f0b070','#fff0d8')
    W,H=600,480; M=M_('0 0 200 160',W,H)
    def grain(m,R,sd): 
        a=paint(m,R,TN,.8,.05,sd); lt=noise(W,H,4,3,sd+2); a[...,:3]*=(1+.07*lt)[...,None]; return a
    g=blank(W,H); over(g,metal(M('<path d="M74 40V24Q74 14 84 14H116Q126 14 126 24V40"/>',9),14,TN)); b=M('<rect x="8" y="34" width="184" height="118" rx="13"/>'); over(g,grain(b,26,1)); d=M('<path d="M8 76H192"/>',1.6); g[...,:3]*=(1-d*.8)[...,None]; ts=M('<rect x="15" y="41" width="170" height="104" rx="8"/>',1.2); g[...,:3]+=(ts*((np.mgrid[0:H,0:W].sum(0)%15)<9)*.32)[...,None]
    for x0 in (38,140): over(g,metal(M(f'<rect x="{x0}" y="66" width="22" height="22" rx="4"/>'),10,GOLD)); over(g,metal(M(f'<circle cx="{x0+11}" cy="80" r="4"/>'),9,GOLD,gain=.6))
    for x0,y0 in [(8,34),(168,34),(8,128),(168,128)]: over(g,metal(M(f'<path d="M{x0+ (0 if x0<50 else 24)} {y0+(12 if y0<50 else 12)}V{y0+(24 if y0<50 else 0)}H{x0+(24 if x0<50 else 0)}V{y0+(0 if y0<50 else 24)}H{x0+(13 if 1 else 0)}Q{x0+(0 if x0<50 else 24)} {y0+(0 if y0<50 else 24)} {x0+(0 if x0<50 else 24)} {y0+12}Z"/>')*b,8,GOLD,gain=.8))
    save(g,O+'peti.webp',(400,320),82)
    g=blank(W,H); lid=M('<path d="M22 4H178Q188 4 189 14L194 78H6L11 14Q12 4 22 4Z"/>'); over(g,grain(lid,20,3)); li=M('<path d="M28 12H172Q180 12 181 20L185 72H15L19 20Q20 12 28 12Z"/>'); over(g,metal(li,14,K('#2a0420','#8a1a5a','#e0408a','#ffb0d0'),gain=.6)); bs=M('<path d="M6 80H194V142Q194 154 182 154H18Q6 154 6 142Z"/>'); over(g,grain(bs,20,1)); tr=M('<path d="M14 80H186V96H14Z"/>'); over(g,metal(tr,12,K('#1a0214','#5a0e3a','#a82a68','#ff8ac0'),gain=.6))
    for x0 in (38,140): over(g,metal(M(f'<rect x="{x0}" y="100" width="22" height="18" rx="4"/>'),10,GOLD))
    save(g,O+'peti-khuli.webp',(400,320),82)
    # dressing-room door star
    S=600; M=M_('0 0 200 200',S,S); g=blank(S,S); pt=lambda r1,r2:' '.join(f'{100+(r1 if i%2==0 else r2)*np.sin(i*np.pi/5):.1f},{104-(r1 if i%2==0 else r2)*np.cos(i*np.pi/5):.1f}' for i in range(10)); m=M(f'<polygon points="{pt(96,40)}"/>'); y,x=np.mgrid[0:S,0:S]; A=np.arctan2(x/3-100,104-y/3); R=np.hypot(x/3-100,y/3-104); f=((A/(np.pi/5))%2); up=np.where(f<1,1,-1); tilt=np.where(np.floor((A%(2*np.pi))/(np.pi/5))%2==0,1,-1); an=np.round((A%(2*np.pi))/(2*np.pi/5))*(2*np.pi/5)+tilt*.55; n=np.stack([np.sin(an)*.55,-np.cos(an)*.55,np.full_like(an,.8)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); L=np.clip(n@np.array([-.45,-.7,.55]),0,1); c=ramp(.18+.72*L+.06*noise(S,S,2,2,3),GOLD); over(g,np.dstack([c,m])); over(g,metal(M(f'<polygon points="{pt(96,40)}"/>',2.4),6,GOLD)); save(g,O+'sitara.webp',(360,360),84)
def car():
    W,H=1200,540; M=M_('0 0 400 180',W,H); g=blank(W,H); CR=K('#2a1a08','#a88a50','#f4e0b0','#fff6e0','#ffffff'); body=M('<path d="M14 118Q12 86 44 80L104 72Q132 28 186 26H238Q288 28 312 74Q366 78 382 96Q390 108 386 128Q384 138 372 138H28Q14 136 14 118Z"/>'); yy,xx=np.mgrid[0:H,0:W]; n=normals(puff(body,64,2),1.0); v=studio(n); c=ramp(np.clip(v*.62+.16,0,1),CR); two=blur((yy/3>100-4*np.sin(xx/3/60)).astype(float),1); c2=ramp(np.clip(v*.8+.05,0,1),K('#1a0204','#8a1420','#e8402e','#ffb0a0','#fff')); c=c*(1-two[...,None])+c2*two[...,None]; over(g,np.dstack([c,body])); over(g,metal(M('<path d="M16 100Q120 90 384 100"/>',2.6),6,SILVER))
    wn=M('<path d="M118 72Q140 38 182 36H196V74ZM204 74V36H236Q276 38 296 74Z"/>'); gl=ramp((yy/3-34)/42,K('#e8f8ff','#8ac0d0','#2a5a6a')); gl+=(sm(14,9,np.abs((xx/3+yy/3*.8)%90-40))*.25)[...,None]; over(g,np.dstack([gl,wn])); over(g,metal(M('<path d="M118 72Q140 38 182 36H196V74ZM204 74V36H236Q276 38 296 74Z"/>',2.6),6,SILVER)); g[...,:3]*=(1-.6*M('<path d="M200 76V136M112 78Q108 110 118 136M304 78Q312 104 300 136"/>',1.4))[...,None]; over(g,metal(M('<rect x="178" y="88" width="16" height="5" rx="2"/><rect x="284" y="88" width="16" height="5" rx="2"/>'),6,SILVER))
    over(g,metal(M('<rect x="6" y="122" width="40" height="12" rx="6"/><rect x="354" y="122" width="40" height="12" rx="6"/>'),14,SILVER)); over(g,metal(M('<circle cx="374" cy="102" r="9"/>'),20,K('#c8a040','#ffe9a0','#ffffff','#ffffff'))); over(g,metal(M('<circle cx="24" cy="104" r="6"/>'),14,K('#2a0204','#c81a1a','#ff7a6a','#fff')))
    for cx in (88,320):
        for s_,r_,st in [('t',30,K('#020202','#141414','#303030','#6a6a6a')),('w',22,K('#8a8478','#e8e0d0','#ffffff','#fff')),('h',16,SILVER),('c',7,SILVER)]: over(g,metal(M(f'<circle cx="{cx}" cy="138" r="{r_}"/>'),{'t':12,'w':8,'h':22,'c':14}[s_],st))
    save(g,O+'gaadi.webp',(600,270),82)
def projector():
    W,H=780,720; M=M_('0 0 260 240',W,H); g=blank(W,H); GR=K('#0a1210','#2a4640','#6a9a8a','#c8f0dc','#fff')
    for cx,cy in [(78,52),(182,52)]:
        hl=''.join(f'<circle cx="{cx+27*np.cos(i*2*np.pi/5):.1f}" cy="{cy+27*np.sin(i*2*np.pi/5):.1f}" r="12"/>' for i in range(5)); over(g,np.dstack([np.ones((H,W,3))*.08,M(f'<circle cx="{cx}" cy="{cy}" r="42"/>')])); over(g,metal(np.clip(M(f'<circle cx="{cx}" cy="{cy}" r="48"/>')-M(hl),0,1),9,SILVER)); over(g,metal(M(f'<circle cx="{cx}" cy="{cy}" r="9"/>'),18,GOLD))
    bd=M('<path d="M44 108H200Q212 108 212 120V188Q212 200 200 200H44Q32 200 32 188V120Q32 108 44 108Z"/>'); drop(g,bd,0,-6,8,.5); over(g,paint(bd,24,GR,.9)); over(g,metal(M('<path d="M210 132H232V128H252V176H232V172H210Z"/>'),20,SILVER)); over(g,metal(M('<path d="M56 200L40 232H54L74 200ZM188 200L204 232H190L170 200Z"/>'),12,K('#020202','#1a1e1c','#4a524e','#a8b4ae')))
    for i in range(6): s=M(f'<rect x="{52+i*12}" y="150" width="6" height="34" rx="3"/>'); g[...,:3]*=(1-.85*s)[...,None]
    over(g,metal(M('<circle cx="160" cy="154" r="22"/>'),12,GOLD)); over(g,np.dstack([ramp(.5+.5*noise(W,H,20,1,2)*.0+.3,K('#ff7a1a','#ffc25a','#fff6d0')),M('<circle cx="160" cy="154" r="14"/>')])); save(g,O+'mashin.webp',(520,480),82)
F=dict(rays=rays,slate=slate,star3=star3,props=props,car=car,projector=projector)
for a in sys.argv[1:]: F[a]()
