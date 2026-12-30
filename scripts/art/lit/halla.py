# lit pieces for the college fest, the Jaipur trip, the golden jubilee, the concert and the open house
from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
HP=K('#5a0030','#c8145e','#ff3d8b','#ff9ac4','#fff'); CB=K('#0a0640','#2a1fc4','#5a4cf4','#b0a8ff','#fff'); CNC=K('#5a3a14','#b88a48','#e2bc7a','#f8e2b0','#fffbee'); STO=K('#5a2c14','#a8603a','#d8926a','#f4c8a4','#fff0e0'); IND=K('#06124a','#1a3a9a','#3a6ad4','#a4c4f8','#fff'); BLK2=K('#050507','#15151c','#2a2a34','#6a6a7a','#d0d0dc')
def shor():
    W,H=480,1080; M,g,L=mk(W,H,160,360); over(g,revolve([96,108,120,336,350],[40,58,62,62,54],80,W,H,HP,3.,1.05,sm_=8)[0]); 
    m=M('<path d="M18 168H142V286H18Z"/>'); yy,xx=np.mgrid[0:H,0:W]/3.; sh=ramp(np.clip(.5+.5*np.cos((xx-60)/46),0,1),K('#a88a00','#ffe600','#fff7a0','#fff')); over(g,np.dstack([sh,m])); L('<path d="M46 262L58 192L78 236L96 186L114 262Z"/>',4,CB,.8,.1,0,0,.05,1)
    over(g,revolve([64,76,98],[30,38,42],80,W,H,STL,3.,1.05,sm_=5)[0]); over(g,revolve([26,34,66],[17,21,21],80,W,H,IV,3.,1.,sm_=3)[0]); L('<path d="M52 40H64V50H52Z"/>',3,BK,1,.2,0,0,.1,1); save(g,O+'spray.webp',(320,720),86)
    M,g,L=mk(1080,840,360,280); L('<path d="M150 176L172 262Q176 272 188 270L204 266Q214 262 210 250L190 164Z"/>',12,BK,1,.4); L('<path d="M96 100L300 18Q330 120 312 240L108 178Q88 140 96 100Z"/>',60,HP,1,.35); L('<ellipse cx="306" cy="128" rx="34" ry="114"/>',14,YL,1,.4); L('<ellipse cx="308" cy="128" rx="24" ry="98"/>',18,K('#1a0420','#5a0a3a','#9a1450','#e0508a','#ffb0d0'),.9,.1); L('<ellipse cx="306" cy="132" rx="12" ry="30"/>',10,BK,1,.5); L('<path d="M44 104Q70 96 98 98L110 180Q80 184 54 178Q36 140 44 104Z"/>',24,CB,1,.35); L('<path d="M20 116H46V166H24Q14 140 20 116Z"/>',8,BK,1,.4); save(g,O+'bhopu.webp',(640,498),86)
    M,g,L=mk(1080,720,360,240); over(g,revolve([96,104,216,224],[150,156,156,150],180,1080,720,CNC,3.,1.,sm_=3)[0]); yy,xx=np.mgrid[0:720,0:1080]/3.; m=M('<path d="M24 104H336V216H24Z"/>'); wv=(np.sin(xx*.55+np.where(((yy//9)%2)>0,3.14,0))>0); q=(m*np.where(wv,.0,.17)); g[...,:3]*=(1-q)[...,None]
    for y in (102,160,220): L(f'<path d="M22 {y}Q180 {y+9} 338 {y}"/>',5,K('#3a2008','#8a5a26','#c89048','#f0cc8c','#fff'),1,.1,10)
    L('<ellipse cx="180" cy="98" rx="152" ry="27"/>',6,K('#3a2008','#8a5a26','#b88040','#e0b878','#fff'),.8,.05)
    for x,y in ((96,88),(180,80),(264,88),(138,102),(222,102)):
        L(f'<path d="M{x-38} {y+10}Q{x-34} {y-26} {x} {y-32}Q{x+34} {y-26} {x+38} {y+10}Q{x} {y+22} {x-38} {y+10}Z"/>',26,K('#9a8a78','#e4dccc','#fdf9f0','#fff'),1,.1)
        for k in range(7): a=-1.2+k*.4; L(f'<path d="M{x} {y-30}Q{x+18*np.sin(a):.1f} {y-24} {x+30*np.sin(a):.1f} {y-6}"/>',2,K('#8a7a68','#cfc4b2','#f4ecdc','#fff'),1,.05,2.6,0,.15,1)
    save(g,O+'momo.webp',(640,427),85)
    M,g,L=mk(900,480,300,160); over(g,revolve([64,74,118,128],[132,140,140,132],150,900,480,CNC,3.,1.,sm_=3)[0]); 
    m=M('<path d="M14 74Q150 6 286 74Q150 96 14 74Z"/>'); drop(g,m,1,4,5,.3); c=lit(m,40,CNC,1,.04); yy,xx=np.mgrid[0:480,0:900]/3.; c[...,:3]*=(.9+.1*np.sign(np.sin(xx*.5)*np.sin(yy*.9)))[...,None]; over(g,c); L('<path d="M136 38Q138 14 150 14Q162 14 164 38"/>',5,CNC,1,.2,9); save(g,O+'momo-dhakkan.webp',(620,331),85)
    M,g,L=mk(1200,840,400,280)
    L('<path d="M70 250L96 120M130 250L104 120M330 250L304 120M270 250L296 120"/>',4,STL,1.1,.5,5)
    L('<circle cx="200" cy="178" r="88"/>',12,HP,1,.4); m=M('<circle cx="200" cy="178" r="74"/>'); over(g,lit(m,6,K('#b0a8a0','#f0ece4','#fffefa','#fff'),.6,.02)); L('<path d="M178 212L188 146L204 188L216 138L226 212Z"/>',4,CB,.8,.1,0,0,.05,1)
    for x,y,r in ((146,82,40),(254,82,40)): over(g,revolve([y-6,y+44],[r,r-2],x,1200,840,HP,3.,1.)[0]); L(f'<ellipse cx="{x}" cy="{y-5}" rx="{r}" ry="11"/>',6,IV,1,.1)
    over(g,revolve([146,206],[46,46],62,1200,840,YL,3.,1.)[0]); L('<ellipse cx="62" cy="146" rx="46" ry="12"/>',6,IV,1,.1); over(g,revolve([136,220],[50,50],338,1200,840,YL,3.,1.)[0]); L('<ellipse cx="338" cy="136" rx="50" ry="12"/>',6,IV,1,.1)
    for x,y,t in ((60,62,-9),(340,56,9)): L(f'<path d="M{x} {y}V150"/>',3,STL,1,.5,5); L(f'<ellipse transform="rotate({t} {x} {y})" cx="{x}" cy="{y}" rx="60" ry="9"/>',6,BR,1.1,.7)
    save(g,O+'dhol-set.webp',(720,504),85)
    M,g,L=mk(960,660,320,220); L('<path d="M84 46H236Q286 46 300 110Q316 186 278 196Q254 198 232 154H88Q66 198 42 196Q4 186 20 110Q34 46 84 46Z"/>',34,CB,1,.35); L('<path d="M74 78H92V96H110V114H92V132H74V114H56V96H74Z"/>',6,BK,1.1,.5)
    for x,y,c in ((226,80,YL),(250,104,HP),(202,104,GR),(226,128,CR)): L(f'<circle cx="{x}" cy="{y}" r="12"/>',9,c,1,.6)
    for x in (124,194): L(f'<circle cx="{x}" cy="144" r="21"/>',14,BLK2,1.1,.4)
    save(g,O+'gamepad.webp',(560,385),85)
def gaana():
    M,g,L=mk(1200,1200,400,400); L('<rect x="10" y="12" width="380" height="376" rx="18"/>',12,BLK2,1,.2,0,.1); yy,xx=np.mgrid[0:1200,0:1200]/3.; m=M('<rect x="32" y="118" width="336" height="248" rx="8"/>'); w=.5+.25*np.sin(xx*1.9)*np.sin(yy*1.9); c=np.stack([.16+.1*w,.13+.08*w,.2+.12*w],-1); r=[np.hypot(xx-a,yy-b) for a,b in ((118,184),(282,184),(118,304),(282,304))]; 
    for q in r: c*=np.where(q<56,.62+.38*(q/56)**2,1)[...,None]
    over(g,np.dstack([np.clip(c,0,1),m])); L('<rect x="32" y="118" width="336" height="248" rx="8"/>',4,K('#5a5a68','#b0b0c0','#f0f0fa','#fff'),1,.4,6); p=M('<rect x="32" y="34" width="336" height="68" rx="6"/>'); over(g,lit(p,5,K('#6a1018','#c81e2e','#ff2b3d','#ff8a94','#fff'),.6,.03))
    for x in (120,168,216,264): L(f'<circle cx="{x}" cy="66" r="15"/>',10,BLK2,1.1,.6); L(f'<path d="M{x} 66L{x+7} 54"/>',2,IV,1,.1,3,0,.1,1)
    L('<circle cx="68" cy="68" r="17"/>',7,STL,1.1,.6); L('<circle cx="68" cy="68" r="9"/>',6,BK,1.2,.2); L('<rect x="318" y="50" width="28" height="34" rx="4"/>',5,BK,1,.4); 
    for x,y in ((26,26),(374,26),(26,374),(374,374)): L(f'<circle cx="{x}" cy="{y}" r="16"/>',9,STL,1,.4)
    save(g,O+'amp.webp',(720,720),85)
    M,g,L=mk(900,240,300,80); over(g,metal(M('<path d="M196 33H262L284 36L294 40L284 44L262 47H196Z"/>'),7,BR)); L('<path d="M226 32V48M250 32V48"/>',2,BK,1,.2,4,0,.1,1); L('<rect x="96" y="20" width="106" height="40" rx="8"/>',18,BLK2,1.1,.6); 
    for x in (112,122,132,142): L(f'<path d="M{x} 22V58"/>',2,BK,1,.3,3,0,.1,1)
    L('<path d="M0 40H100"/>',8,HP,1,.5,16); save(g,O+'jack.webp',(600,160),86)
    M,g,L=mk(780,960,260,320); L('<path d="M18 22Q18 10 30 10H230Q242 10 242 22L250 298Q250 312 236 312H24Q10 312 10 298Z"/>',22,HP,1,.35); L('<rect x="36" y="96" width="188" height="100" rx="8"/>',8,BK,1,.3)
    for x in (62,130,198): L(f'<circle cx="{x}" cy="52" r="23"/>',15,BLK2,1.1,.6); L(f'<path d="M{x} 52L{x-8} 36"/>',2,IV,1,.1,4,0,.1,1)
    L('<circle cx="130" cy="252" r="34"/>',8,STL,1.1,.6); L('<circle cx="130" cy="252" r="24"/>',14,STL,1.1,.8); save(g,O+'pedal.webp',(520,640),85)
    for i,c in enumerate((HP,CB,YL,GR)): M,g,L=mk(480,540,160,180); L('<path d="M80 172Q22 120 10 56Q8 14 80 10Q152 14 150 56Q138 120 80 172Z"/>',16,c,1,.6); save(g,O+f'mizrab{i}.webp',(300,338),84)
def jaipur():
    M,g,L=mk(1200,900,400,300); L('<path d="M20 262H380V288H20Z"/>',5,STO,1,.1,0,.06); L('<path d="M330 262H300V66L70 262H48L300 38H330Z"/>',10,STO,1,.12,0,.05); m=M('<path d="M300 66V262H70Z"/>'); drop(g,m,2,4,5,.3); over(g,lit(m,8,STO,.7,.06,lo=.24))
    for i in range(12): x=92+i*17.6; y=262-(x-70)*.852; L(f'<path d="M{x:.1f} {y:.1f}h17v-6"/>',3,K('#7a4020','#d8926a','#fff0e0','#fff'),1,.1,3,0,.2,1)
    for x in (140,196,252): h=(x-70)*.55; L(f'<path d="M{x-14} 262V{262-h*.6:.1f}Q{x} {262-h*.86:.1f} {x+14} {262-h*.6:.1f}V262Z"/>',5,K('#2a1008','#5a2c14','#7a4020','#b87040','#e8a878'),.7,.02,0,.04,.1,1)
    L('<path d="M298 40H334V24L316 6L298 24Z"/>',9,STO,1,.12,0,.05); L('<path d="M196 262A130 130 0 0 1 60 170" />',8,IV,1,.15,17); save(g,O+'dhoop-ghadi.webp',(720,540),85)
    P=[('M200 200Q170 130 200 70Q230 130 200 200Z',8,'#1a3a9a','#3ac0c8'),('M200 196Q150 150 172 86Q200 100 200 196ZM200 196Q250 150 228 86Q200 100 200 196Z',6,'#0a7a8a','#f0b820'),('M200 200L176 96L200 60L224 96Z',10,'#1a3a9a','#1e8a6a'),('M200 190C140 170 150 90 200 100C250 90 260 170 200 190Z',7,'#2a5ac4','#e8703a')]
    for i,(p,n,a,b) in enumerate(P):
        M,g,L=mk(900,900,300,300); s=.75; m=M('<circle cx="150" cy="150" r="142"/>'); drop(g,m,2,9,9,.4); over(g,lit(m,22,K('#8a98b8','#e0e8f4','#fdfeff','#fff'),1,.02,sp=.7)); 
        def pr(d,col,op=1): q=M(d)*op; g[...,:3]=g[...,:3]*(1-q[...,None])+hexc(col)*q[...,None]*(.75+.25*g[...,:3].mean(-1,keepdims=True))
        T=lambda d,k,cl:pr(''.join(f'<g transform="rotate({360/n*j+k} 150 150) translate(0 0) scale({s})"><path d="{d}"/></g>' for j in range(n)),cl)
        T(p,0,a); T('M200 82m-14 0a14 14 0 1 0 28 0a14 14 0 1 0 -28 0',180/n,b); q=np.clip(M('<circle cx="150" cy="150" r="132"/>',7),0,1); g[...,:3]=g[...,:3]*(1-q[...,None])+hexc(a)*q[...,None]; pr('<circle cx="150" cy="150" r="46"/>','#fdfeff'); q=np.clip(M('<circle cx="150" cy="150" r="46"/>',4),0,1); g[...,:3]=g[...,:3]*(1-q[...,None])+hexc(b)*q[...,None]
        gl=np.clip(M('<path d="M40 96Q70 40 128 26Q80 60 58 112Z"/>'),0,1)*.5; g[...,:3]=g[...,:3]*(1-gl[...,None])+gl[...,None]; save(g,O+f'neeli{i}.webp',(420,420),85)
    M,g,L=mk(720,840,240,280); over(g,revolve([16,26,40,64,96,140,190,236,262],[44,48,30,34,72,96,88,58,44],120,720,840,K('#8a98b8','#d8e2f2','#fcfdff','#fff'),3.,1.02,sm_=18)[0]); a=g[...,3].copy(); yy,xx=np.mgrid[0:840,0:720]/3.; pr_=np.interp(yy[:,0],[16,26,40,64,96,140,190,236,262],[44,48,30,34,72,96,88,58,44])[:,None]; u=np.arcsin(np.clip((xx-120)/pr_,-1,1)); f=(np.abs(np.sin(u*4))*26>np.abs(yy-140)*.72)&(np.abs(yy-140)<34); b=(np.abs(yy-98)<4)|(np.abs(yy-184)<4)|(np.abs(yy-52)<3)|(np.abs(yy-226)<4); q=(f|b).astype(float); q=nd.gaussian_filter(q,1.2)*(a>.5); lum=g[...,:3].mean(-1,keepdims=True); g[...,:3]=g[...,:3]*(1-q[...,None])+hexc('#1a3a9a')*q[...,None]*(.5+.6*lum); d=((np.abs(((u/.4)%1)-.5)<.17)&(np.abs(yy-206)<6)); q=nd.gaussian_filter(d.astype(float),1.2)*(a>.5); g[...,:3]=g[...,:3]*(1-q[...,None])+hexc('#20a0a8')*q[...,None]*(.5+.6*lum); save(g,O+'surahi.webp',(400,467),85)
if __name__=='__main__': globals()[sys.argv[1]]()
