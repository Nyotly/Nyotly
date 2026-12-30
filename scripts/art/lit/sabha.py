# lit pieces for inaugurations, convocations, lane parties and old friends
from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK
GD=K('#2e1a04','#9a6414','#dca03c','#ffe09a','#fffbe8'); MB=K('#8a8490','#dcd8dc','#f8f6f6','#ffffff','#ffffff')
def pardah():   # one half of a velvet curtain
    W,H=700,1400; y,x=np.mgrid[0:H,0:W]/W; f=np.sin(x*38+np.sin(y*2.2)*1.1+1.6*np.sin(x*9))*.5+.5; f2=np.sin(x*81+y*1.4)*.5+.5; s=.16+.62*f**1.5+.10*f2; s*=1-.16*y; g=np.random.default_rng(2).standard_normal((H,W)); s+=nd.gaussian_filter(g,(14,.8))*.10; c=ramp(np.clip(s,0,1),K('#1c0206','#5e0a18','#a8182c','#e04a56','#ffb0a8')); hem=sm(1.90,1.905,y)*(1-sm(1.955,1.96,y)); gold=ramp(np.clip(.2+.7*f,0,1),GD); c=c*(1-hem[...,None])+gold*hem[...,None]; m=(y<1.972+.012*np.sin(x*38+1.1)).astype(float); fr=(y>1.955)*(.5+.5*np.sin(x*420))>.35; m=np.where(y>1.958,m*fr,m); save(np.dstack([c,m]),O+'pardah.webp',(560,1120),80)
def sangemarmar():
    W=1100; rng_=np.random.default_rng(12); z=noise(W,W,220,6,3); z2=noise(W,W,160,6,8); y,x=np.mgrid[0:W,0:W]/W; v=np.abs(np.sin((x*2.1+y*3.3+z*1.0)*3.1)); v2=np.abs(np.sin((x*4.1-y*2.0+z2*1.2)*2.7)); ve=np.exp(-v*22)*.5+np.exp(-v2*34)*.3; b=.955+.025*z-ve*.30*(.6+.6*np.clip(z2,-1,1)); c=np.stack([b*1.0,b*.985,b*.975],-1); save(np.dstack([np.clip(c,0,1),np.ones((W,W))]),O+'sangemarmar.webp',(720,720),72)
def chhadi():   # a ceremonial mace
    W,H=420,1500; M,g,L=mk(W,H,140,500); over(g,revolve([96,110,150,300,470,486],[9,8,7,7,7,9],70,W,H,K('#1a0804','#5e2c14','#9a5428','#d8925a','#ffe0c0'),3.,1.05,sm_=8)[0])
    for y0 in (150,226,302,378,454): over(g,revolve([y0-9,y0-4,y0+4,y0+9],[8,13,13,8],70,W,H,GD,3.,1.05,sm_=5)[0])
    over(g,revolve([478,484,494],[10,15,9],70,W,H,GD,3.,1.05,sm_=5)[0]); over(g,revolve([26,34,52,76,96,104],[10,26,36,34,18,11],70,W,H,GD,3.,1.1,sm_=10)[0])
    for i in range(-2,3): L(f'<path d="M{70+i*9} 30Q{70+i*17} 64 {70+i*7} 100"/>',2,GD,1,.5,2.6,0,.25,2)
    L('<path d="M46 28L38 6L54 16L70 0L86 16L102 6L94 28Z"/>',6,GD,1.1,.5); L('<circle cx="70" cy="22" r="7"/>',6,RD,1.1,.6); save(g,O+'chhadi.webp',(280,1000),86)
def ghar():   # four Goan fronts
    for i,(w,r,d) in enumerate((('#2a6ac0','#fff','#f4c430'),('#e8b020','#fff','#1e7a5a'),('#d84a3a','#fff','#2a6ac0'),('#2e9a7a','#fff','#c83a2a'))):
        W,H=660,960; M,g,L=mk(W,H,220,320); wc=hexc(w); base=K('#%02x%02x%02x'%tuple(int(255*q*.35) for q in wc),w,'#%02x%02x%02x'%tuple(int(255*min(1,q*.85+.2)) for q in wc),'#ffffff'); tx=1+.05*noise(W,H,9,3,i+2)[...,None]
        a=lit(M('<path d="M12 72H208V318H12Z"/>'),6,base,.6,.03,sp=.05,lo=.26,hi=.42); a[...,:3]*=tx; over(g,a); TL=K('#4a1206','#a83a1c','#d8643a','#f8a878','#ffe8d8')
        m=M('<path d="M110 8L216 66V80H4V66Z"/>'); a=lit(m,5,TL,.6,.05,sp=.05); yy,xx=np.mgrid[0:H,0:W]/3.; a[...,:3]*=(.74+.32*np.abs(np.sin(xx*.40)))[...,None]*(.86+.16*(np.sin(yy*.9)>-.2))[...,None]; drop(g,m,0,9,5,.42); over(g,a); L('<path d="M0 74H220V84H0Z"/>',4,IV,.8,.05)
        for x in (12,198): L(f'<path d="M{x} 84H{x+10}V318H{x}Z"/>',4,IV,.8,.05)
        for (x,y) in ((34,108),(134,108)):
            L(f'<path d="M{x-6} {y+4}Q{x+26} {y-24} {x+58} {y+4}V{y+78}H{x-6}Z"/>',5,IV,.8,.05); m=M(f'<path d="M{x} {y+6}Q{x+26} {y-16} {x+52} {y+6}V{y+72}H{x}Z"/>'); over(g,np.dstack([np.ones((H,W,3))*hexc('#2a1c16'),m]))
        L('<path d="M74 198Q110 170 146 198V318H74Z"/>',5,IV,.8,.05); dc=hexc(d); DK=K('#%02x%02x%02x'%tuple(int(255*q*.3) for q in dc),d,'#%02x%02x%02x'%tuple(int(255*min(1,q*.8+.25)) for q in dc),'#ffffff'); L('<path d="M82 202Q110 182 138 202V318H82Z"/>',4,DK,.9,.1,0,.05)
        for x in (88,113): 
            for y in (212,264): L(f'<path d="M{x} {y}H{x+19}V{y+42}H{x}Z"/>',4,DK,1.3,.12)
        L('<circle cx="109" cy="262" r="3.4"/>',3,GD,1,.6); save(g,O+f'ghar{i}.webp',(440,640),82)
def murti():   # a founder in marble, for a cap to land on
    W,H=720,900; M,g,L=mk(W,H,240,300); ST=K('#5a5a66','#a8a8b4','#dcdce4','#f8f8fc','#ffffff'); L('<path d="M40 236Q46 186 92 176L100 160H140L148 176Q194 186 200 236Z"/>',30,ST,1,.1); L('<path d="M104 176L120 208L136 176L148 186L122 236L92 186Z"/>',8,ST,1,.1); L('<path d="M84 96Q82 44 120 42Q158 44 156 96Q154 138 140 154Q120 170 100 154Q86 138 84 96Z"/>',42,ST,1.1,.12); L('<path d="M80 92Q70 34 120 28Q170 34 160 92Q156 72 146 64Q120 74 94 64Q84 72 80 92Z"/>',12,ST,1,.1)
    for x in (81,159): L(f'<ellipse cx="{x}" cy="104" rx="7" ry="13"/>',6,ST,1,.1)
    L('<path d="M96 134Q120 122 144 134Q142 148 128 142Q120 138 112 142Q98 148 96 134Z"/>',7,ST,1.1,.1)
    for x in (103,137): L(f'<circle cx="{x}" cy="102" r="13"/>',3,ST,1,.3,3.4); L(f'<path d="M{x-9} 86Q{x} 80 {x+9} 86"/>',3,ST,1,.1,4)
    L('<path d="M117 102H123M120 98L116 122H124Z"/>',4,ST,1,.1,2); L('<path d="M28 236H212V252H28Z"/>',6,ST,1,.1); L('<path d="M44 252H196V300H44Z"/>',6,ST,.9,.1); save(g,O+'murti.webp',(480,600),84)
def deep():   # a tall brass lamp with five unlit wicks
    W,H=900,1500; M,g,L=mk(W,H,300,500); A=lambda ys,rs,k=16,t=3.: over(g,revolve(ys,rs,150,W,H,GD,3.,1.08,sm_=k)[0])
    A([446,452,470,484,492],[52,74,92,98,96],6); A([150,170,190,214,236,262,286,318,350,384,410,432,450],[13,15,30,15,13,26,17,14,16,30,20,34,58],14)
    A([58,72,86,100,112],[5,9,24,17,24],7); A([26,40,56,62],[2,8,12,5],5); A([108,118,130,146,156],[126,122,96,44,16],9)
    e=M('<ellipse cx="150" cy="108" rx="126" ry="17"/>'); over(g,lit(e,9,K('#2e1a04','#6a420c','#a8741c','#dca03c','#ffe09a'),.8)); L('<ellipse cx="150" cy="108" rx="126" ry="17"/>',4,GD,1,.5,5); o=M('<ellipse cx="150" cy="110" rx="104" ry="11"/>'); over(g,np.dstack([ramp(np.full((H,W),.5),K('#5a3206','#8a5210','#c88a2a')),o*.75])); A([58,72,86,100,110],[5,9,24,17,24],7)
    for x,y in ((38,104),(92,117),(150,122),(208,117),(262,104)): L(f'<path d="M{x-5} {y+5}Q{x} {y-14} {x+5} {y+5}Z"/>',3,IV,1,.1,0,0,.2,2)
    save(g,O+'deep.webp',(600,1000),86)
def minar():   # a clock tower and a studded door
    W,H=840,1560; M,g,L=mk(W,H,280,520); SS=K('#4a2412','#a8653a','#dca070','#f6cfa4','#fff2e0'); TX=1+.05*noise(W,H,7,3,4)[...,None]
    def T(p,R=6,c=SS,k=.8,st=0): a=lit(M(p,st),R,c,k,.02,sp=.08,lo=.2,hi=.5); a[...,:3]*=TX; drop(g,a[...,3],1,6,7,.35); over(g,a)
    T('<path d="M58 180H222V520H58Z"/>'); 
    for x in (58,206): T(f'<path d="M{x-6} 176H{x+22}V520H{x-6}Z"/>')
    for y in (176,330,496): T(f'<path d="M44 {y}H236V{y+14}H44Z"/>',4)
    for x in (92,132,172):
        T(f'<path d="M{x-6} 400Q{x+8} 374 {x+22} 400V484H{x-6}Z"/>',4); over(g,np.dstack([ramp(np.clip(.3+.5*np.mgrid[0:H,0:W][0]/H,0,1),K('#1a1030','#e8a040','#ffe9a0')),M(f'<path d="M{x} 402Q{x+8} 386 {x+16} 402V478H{x}Z"/>')]))
    T('<circle cx="140" cy="258" r="62"/>',8,GD); over(g,lit(M('<circle cx="140" cy="258" r="52"/>'),8,IV,.6)); 
    for i in range(12): L(f'<path transform="rotate({i*30} 140 258)" d="M138 212H142V222H138Z"/>',1,BK,1,.1,0,0,.1,1)
    T('<path d="M78 176V120Q78 108 88 108H192Q202 108 202 120V176Z"/>'); 
    for x in (92,126,160): over(g,np.dstack([np.ones((H,W,3))*hexc('#2a1830'),M(f'<path d="M{x} 176V136Q{x+14} 114 {x+28} 136V176Z"/>')]))
    T('<path d="M66 104H214V114H66Z"/>',4); a=revolve([28,40,60,84,104],[3,20,50,66,62],140,W,H,K('#0a1440','#2a3a8a','#5a6cc4','#b0bcf0','#fff'),3.,1.05,sm_=14)[0]; over(g,a); T('<path d="M138 4H142V34H138Z"/>',2,GD); T('<circle cx="140" cy="26" r="6"/>',5,GD)
    for x in (52,228): T(f'<path d="M{x-10} 176L{x} 140L{x+10} 176Z"/>',5); T(f'<circle cx="{x}" cy="138" r="4"/>',4,GD)
    save(g,O+'minar.webp',(560,1040),84)
    W,H=600,1500; M,g,L=mk(W,H,200,500); wd=1+.10*grain(W,H,5,(26,1.2)); a=lit(M('<path d="M200 4Q60 30 6 170V496H200Z"/>'),8,K('#1a0804','#5e2c14','#8a4a24','#c0804a'),.8,.02,sp=.1); a[...,:3]*=wd[...,None]; over(g,a)
    for y in (180,290,400): a=lit(M(f'<path d="M28 {y}H178V{y+84}H28Z"/>'),9,K('#1a0804','#4a2010','#7a3e1e','#b87440'),1.2,.02,sp=.1); a[...,:3]*=wd[...,None]; drop(g,a[...,3],0,3,4,.5); over(g,a); L(f'<path d="M28 {y}H178V{y+84}H28Z"/>',2,GD,1,.3,2.4)
    for y in (184,226,268,294,336,378,404,446,480):
        for x in (18,188): L(f'<circle cx="{x}" cy="{y}" r="5"/>',5,GD,1.2,.6)
    L('<path d="M200 4Q60 30 6 170V496"/>',4,GD,1,.3,7); L('<path d="M64 156Q90 92 178 60V156Z"/>',3,GD,1,.3,3); L('<circle cx="168" cy="340" r="20"/>',6,GD,1.2,.7,9); L('<circle cx="168" cy="318" r="8"/>',7,GD,1.2,.7); save(g,O+'dwar.webp',(400,1000),84)
if __name__=='__main__': globals()[sys.argv[1]]()
