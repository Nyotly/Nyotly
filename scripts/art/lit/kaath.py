# grown together: two trees twisted round each other in four seasons, a wood plane, planks rough and smooth, a shaving, a birdhouse, the blue hill train and plum cake
import sys, math; from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
CH=K('#3a1408','#8c3a1c','#c8693a','#f0b088'); MP=K('#8a5c2a','#d0a062','#f0d4a0','#fff4dc'); WN=K('#1c0c06','#4a2817','#80503a','#c09a80'); MO=K('#1c2408','#55632c','#8a9c4a','#d0dc90')
def wood(W,H,s,a,b,sd=1,wob=9,fr=26.):   # planed grain with a few eyes
    y,x=np.mgrid[0:H,0:W]/s; r=np.random.default_rng(sd); f=blur(r.standard_normal((H,W)),30); f/=f.std(); q=y+f*wob*.5+3*np.sin(x/70+sd)
    for i in range(2): cx,cy=r.uniform(.15,.85)*W/s,r.uniform(.2,.8)*H/s; d=np.hypot((x-cx)/3.2,y-cy); q+=np.sign(y-cy)*26*np.exp(-d/13)
    g=.5+.5*np.sin(q/fr*2*np.pi*2.2); g=.6*g+.4*(.5+.5*np.sin(q/fr*2*np.pi*7.3)); n=nd.gaussian_filter(r.standard_normal((H,W)),(.6,16)); n/=n.std(); t=np.clip(g*.8+n*.09+.1,0,1)[...,None]; return hexc(a)*(1-t)+hexc(b)*t
def trees(only=None):
    LV={'0':[MO,K('#2a4a10','#6a9a2e','#a8d05a','#e4f4a4')],'1':[K('#5a2404','#c8641a','#f2a03a','#ffdc94'),K('#5a1408','#b83a1c','#ea7440','#ffc49a')],'2':[K('#24303a','#4a6a60','#7a9c8a','#c4dcd0'),K('#1a3a34','#2e6a5a','#5aa08a','#b0dcc8')],'3':[K('#8a3a5a','#e08aa8','#fcc0d0','#fff0f4'),K('#6a8a2a','#a8cc5a','#d8ec9a','#f8ffdc')]}
    for f,(a,b) in LV.items():
        if len(sys.argv)>2 and sys.argv[2]!=f: continue
        M,g,L=mk(1080,1110,360,370); r=np.random.default_rng(11)
        L('<path d="M118 366Q150 330 152 292Q140 250 178 214Q216 180 196 138Q186 104 226 66L240 74Q212 108 222 138Q240 188 202 226Q176 254 186 290Q188 334 214 366Z"/>',15,WN,.9,.14,0,.14,.4,5)
        L('<path d="M250 366Q214 334 210 292Q222 250 184 216Q148 184 164 138Q174 106 132 68L118 78Q148 110 138 140Q122 188 160 226Q186 254 176 292Q176 336 150 366Z"/>',15,CH,.9,.14,0,.14,.4,5)
        L('<path d="M178 214Q216 180 196 138L222 138Q240 188 202 226Z"/>',12,WN,.9,.14,0,.14,.45,5)
        for i in range(74):
            t=r.uniform(0,6.28); d=r.uniform(0,1)**.55; x=180+150*d*math.cos(t); y=104+88*d*math.sin(t); s=r.uniform(.9,1.5); L(f'<path transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(0,360):.0f}) scale({s:.2f})" d="M0 -25Q24 -8 0 25Q-24 -8 0 -25Z"/>',7,a if x+r.normal(0,34)<180 else b,.9,.14,0,.06,.34,4)
        save(g,O+f'do-ped{f}.webp',(620,637),84)
def planks():
    W,H=1200,900
    c=wood(W,H,3.,'#b88850','#f0d4a4',3); L_=np.linspace(1.04,.95,H)[:,None,None]; h=mask('<path d="M200 118Q148 60 108 96Q74 134 114 178L200 254L286 178Q326 134 292 96Q252 60 200 118Z"/>','0 0 400 300',W,H); hc=wood(W,H,3.,'#7a2e16','#b85a30',8,6,18.); hr=wood(W,H,3.,'#3a1e10','#6a4028',5,6,18.); yy,xx=np.mgrid[0:H,0:W]/3.; mix=np.where((xx+18*np.sin(yy/26)<200)[...,None],hc,hr); e=np.clip(blur(h,2)-h,0,1)*.9; o=c*L_*(1-h[...,None])+mix*h[...,None]; o*=(1-e)[...,None]; save(solid(np.clip(o,0,1)),O+'takhta-saaf.webp',(800,600),80)
    c=wood(W,H,3.,'#5a4a3c','#9a8670',3); r=np.random.default_rng(2); n=nd.gaussian_filter(r.standard_normal((H,W)),(1.,40)); n/=n.std(); n2=blur(r.standard_normal((H,W)),2); n2/=n2.std(); c=c*(1+.22*n+.1*n2)[...,None]; save(solid(np.clip(c,0,1)),O+'takhta-khurdura.webp',(800,600),70)
def plane():
    M,g,L=mk(960,660,320,220); L('<path d="M14 150H306Q312 150 312 158V196H8V158Q8 150 14 150Z"/>',10,MP,.9,.16,0,.18,.4,5); L('<path d="M8 192H312V202H8Z"/>',3,WN,.8,.15,0,.12,.3,2); L('<path d="M140 150L186 74L206 84L170 150Z"/>',4,STL,1.1,.5,0,0,.4,4); L('<path d="M118 150L170 92L188 104L156 150Z"/>',7,CH,.9,.2,0,.16,.35,4); L('<path d="M212 152Q206 104 236 84Q262 74 268 94Q252 108 262 128Q270 142 262 152Z"/>',16,CH,1,.24,0,.14,.4,5); L('<circle cx="62" cy="124" r="26"/>',20,CH,1,.28,0,.14,.4,5); L('<path d="M50 142H74V154H50Z"/>',4,BR,1.1,.5,0,0,.3,2); save(g,O+'randa.webp',(640,440),88)
    W,H=600,480; y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H)
    M=M_('0 0 200 160',W,H); 
    for sw,cl in ((26,MP),): 
        p='<path d="M28 132Q20 60 82 40Q146 26 160 80Q164 124 122 126Q90 122 94 92Q104 72 122 84" />'; m=M(p,sw); drop(g,m,3,10,9,.35); q=lit(m,20,cl,.9,sp=.1); n=nd.gaussian_filter(np.random.default_rng(3).standard_normal((H,W)),(1,9)); n/=n.std(); q[...,:3]*=(1+.05*n)[...,None]; over(g,q)
    save(g,O+'chheelan.webp',(400,320),86)
def birdhouse():
    M,g,L=mk(630,810,210,270); L('<path d="M34 104H176V244H34Z"/>',5,MP,.8,.12,0,.2,.35,4)
    for x in (62,90,118,146): L(f'<path d="M{x} 108V242"/>',1,WN,.6,.05,1.8,0,0,0)
    L('<path d="M34 106L105 34L176 106Z"/>',4,MP,.8,.12,0,.2,.2,2); L('<path d="M8 116L105 14L202 116L188 128L105 42L22 128Z"/>',9,CH,.9,.18,0,.16,.42,6); L('<circle cx="105" cy="120" r="33"/>',2,K('#120804','#1c0e08','#2a160c','#3a2014'),.6,.05,0,0,0,0); L('<circle cx="105" cy="120" r="34"/>',4,CH,.9,.2,7,.1,.3,2); L('<path d="M99 166H111V188H99Z"/>',5,WN,.9,.2,0,.1,.4,4); L('<path d="M24 240H186V254H24Z"/>',5,CH,.9,.18,0,.16,.4,4); save(g,O+'pakshi-ghar.webp',(420,540),88)
def train():
    BLU=K('#0a1c4a','#1e4a9e','#4a84d8','#b8d8f8'); M,g,L=mk(1260,480,420,160)
    for x in (12,122): 
        L(f'<path d="M{x} 40H{x+100}V122H{x}Z"/>',6,BLU,.9,.24,0,.04,.35,4); L(f'<path d="M{x-4} 32H{x+104}Q{x+106} 32 {x+106} 40V46H{x-6}V40Q{x-6} 32 {x-4} 32Z"/>',5,IV,.9,.2,0,.04,.3,3); L(f'<path d="M{x} 92H{x+100}V98H{x}Z"/>',2,IV,.7,.1,0,.03,0,0)
        for i in range(3): L(f'<path d="M{x+9+i*30} 54h22v30h-22z"/>',3,K('#e8a030','#ffd070','#fff0b8','#fffbe8'),.5,.1,0,0,.2,1)
        for q in (24,76): L(f'<circle cx="{x+q}" cy="130" r="13"/>',5,BK,1,.4,0,0,.3,3); L(f'<circle cx="{x+q}" cy="130" r="6"/>',3,BR,1,.4,0,0,0,0)
    L('<path d="M236 120H410V130H236Z"/>',3,BK,1,.3,0,0,.3,3); L('<path d="M238 30H290V124H238Z"/>',6,BLU,.9,.24,0,.04,.35,4); L('<path d="M230 22H298V34H230Z"/>',5,IV,.9,.2,0,.04,.3,3); L('<path d="M248 46h30v28h-30z"/>',3,K('#e8a030','#ffd070','#fff0b8','#fffbe8'),.5,.1,0,0,.2,1)
    L('<path d="M288 58H386Q400 58 400 72V108Q400 120 386 120H288Z"/>',28,BLU,1.1,.4,0,.03,.35,4)
    for x in (312,344,374): L(f'<path d="M{x} 57h6v64h-6z"/>',2,BR,1,.4,0,0,.2,1)
    L('<path d="M352 58L346 16H376L370 58Z"/>',9,BK,1.1,.45,0,0,.35,3); L('<path d="M342 10H380V20H342Z"/>',4,BR,1.1,.5,0,0,.3,2); L('<path d="M314 58Q314 40 324 40T334 58Z"/>',7,BR,1.1,.5,0,0,.3,2); L('<circle cx="402" cy="78" r="9"/>',5,YL,1,.4,0,0,.2,2); L('<path d="M396 120L418 142H380V120Z"/>',4,RD,.9,.25,0,.03,.3,3)
    for x,r in ((262,17),(306,17),(350,17),(386,11)): L(f'<circle cx="{x}" cy="128" r="{r}"/>',6,BK,1,.4,0,0,.3,3); L(f'<circle cx="{x}" cy="128" r="{r*.5}"/>',3,BR,1,.4,0,0,0,0)
    save(g,O+'nilgiri-rail.webp',(840,320),88)
def cake():
    M,g,L=mk(840,600,280,200); L('<ellipse cx="140" cy="150" rx="130" ry="40"/>',7,IV,.9,.3,0,.02,.4,6); L('<ellipse cx="140" cy="146" rx="104" ry="28"/>',4,IV,.7,.1,0,.02,.12,2); CK=K('#200c04','#5a2a10','#8a4a22','#c8946a'); L('<path d="M54 142V74L206 52Q232 54 230 72V146Q200 162 130 160Q74 156 54 142Z"/>',10,CK,.9,.12,0,.34,.45,5); r=np.random.default_rng(5)
    for i in range(30): x,y=r.uniform(64,222),r.uniform(86,150); L(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(4,8):.1f}" ry="{r.uniform(3,6):.1f}"/>',3,[K('#1a0410','#4a1028','#8a2a48','#d88aa0'),YL,CH,WN][i%4],1,.3,0,.03,.3,1)
    L('<path d="M50 78Q46 60 70 60L200 40Q236 38 236 62Q236 80 222 76Q214 100 204 78Q186 72 172 84Q164 112 152 88Q132 78 118 90Q108 108 98 90Q78 82 70 92Q52 96 50 78Z"/>',8,IV,.9,.24,0,.03,.35,3); L('<circle cx="150" cy="46" r="13"/>',11,RD,1.1,.5,0,0,.35,3); L('<path d="M136 44Q112 30 104 42Q116 56 136 48ZM164 42Q184 24 196 36Q184 52 164 46Z"/>',5,GR,.9,.2,0,.05,.3,2); save(g,O+'plum-cake.webp',(700,500),88)
if __name__=='__main__': {k:v for k,v in globals().items() if callable(v)}[sys.argv[1]]()
