# lit pieces for Children's Day, the parents' meeting, the vow renewal and the business dinner
from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
SK=[K('#3a1a0a','#8a5230','#c08456','#e8b88c','#ffe8d4'),K('#2a1208','#6e3e22','#a0683e','#d49c70','#ffdcc0'),K('#4a2412','#a86a42','#dca074','#f8cca4','#fff0e0')]
OR=K('#4a1602','#c0480a','#f4801c','#ffbe5c','#fff2c8'); TL=K('#042a2e','#0c7078','#20aab0','#90e4e0','#fff'); PU=K('#1c0a3a','#56309a','#8a5ad0','#c8a8f8','#fff'); CNC=K('#5a3a14','#b88a48','#e2bc7a','#f8e2b0','#fffbee')
def bachche():   # five round children, sitting or arms up
    HR=['<path d="M70 82Q62 30 120 26Q178 30 170 82Q160 56 120 58Q80 56 70 82Z"/>','<path d="M68 92Q56 28 120 24Q184 28 172 92Q168 60 146 54Q104 62 88 56Q74 66 68 92Z"/><circle cx="58" cy="78" r="21"/><circle cx="182" cy="78" r="21"/>','<path d="M68 84Q60 22 124 24Q180 28 172 84Q158 50 142 60Q134 44 120 60Q108 46 98 62Q82 54 68 84Z"/>','<path d="M66 122Q50 24 120 22Q190 24 174 122L160 116Q168 66 146 56Q100 66 88 54Q72 74 80 116Z"/>','<path d="M66 74Q66 26 120 24Q174 26 174 74Z"/>']
    CL=[RD,YL,TL,PU,OR]; ST=[YL,PK,OR,YL,BL]
    for i in range(5):
        M,g,L=mk(720,960,240,320); s=SK[i%3]; up=i%2==0
        for sg in (0,1):
            p=('M{a} 184Q{b} 150 {c} 104' if up else 'M{a} 184Q{b} 214 {c} 250').format(a=84 if sg==0 else 156,b=48 if sg==0 else 192,c=30 if sg==0 else 210); L(f'<path d="{p}"/>',13,CL[i],1,.12,28); L(f'<circle cx="{30 if sg==0 else 210}" cy="{96 if up else 258}" r="15"/>',15,s,1,.12)
        for x in (92,148): L(f'<path d="M{x} 262V302"/>',12,s,1,.1,25); L(f'<path d="M{x-(22 if x<120 else 12)} 296H{x+(12 if x<120 else 22)}V312H{x-(22 if x<120 else 12)}Z"/>',8,BK,1,.4)
        L('<path d="M84 162Q120 150 156 162Q172 214 178 272Q120 286 62 272Q68 214 84 162Z"/>' if i in(1,3) else '<path d="M80 164Q120 150 160 164L164 262H76Z"/>',28,CL[i],1,.12,0,.04)
        if i in (0,4):
            for y in (190,216,242): L(f'<path d="M78 {y}H162"/>',3,ST[i],1,.1,9,0,0,0)
        elif i==2: L('<path d="M120 186L128 206L150 208L133 221L139 243L120 231L101 243L107 221L90 208L112 206Z"/>',6,ST[i],1,.2,0,0,.2,2)
        else:
            for x,y in ((92,196),(148,196),(120,222),(84,248),(156,248)): L(f'<circle cx="{x}" cy="{y}" r="8"/>',6,ST[i],1,.1,0,0,.1,1)
        L('<circle cx="70" cy="98" r="11"/><circle cx="170" cy="98" r="11"/>',9,s,1,.1); L('<path d="M120 36Q174 36 174 92Q174 150 120 152Q66 150 66 92Q66 36 120 36Z"/>',46,s,1,.1)
        L(HR[i],14,BK if i!=4 else GR,1.1,.35)
        if i==4: L('<path d="M60 70Q120 52 180 70Q196 82 176 84Q120 70 64 84Q44 82 60 70Z"/>',7,GR,1.1,.3)
        for x in (98,142): L(f'<ellipse cx="{x}" cy="98" rx="6.500" ry="8.500"/>',5,BK,1.2,.9,0,0,.05,1)
        L('<path d="M98 116Q120 146 142 116Q120 124 98 116Z"/>',4,K('#3a0610','#8a1428','#c83048','#ff90a0','#fff'),1,.1,0,0,.05,1)
        q=blur(M('<circle cx="84" cy="116" r="10"/><circle cx="156" cy="116" r="10"/>'),8)*.4; g[...,:3]=g[...,:3]*(1-q[...,None])+hexc('#ff5a5a')*q[...,None]
        save(g,O+f'bachcha{i}.webp',(300,400),85)
def maidan():
    M,g,L=mk(1080,1080,360,360); yy,xx=np.mgrid[0:1080,0:1080]/3.; a=np.arctan2(yy-180,xx-180); m=M('<circle cx="180" cy="180" r="170"/>'); drop(g,m,3,14,14,.4); base=lit(m,20,YL,1,.06,sp=.3)[...,:3]; seg=((a/(np.pi/4)).astype(int)+(a<0))%2; CC=[hexc('#e84a3a'),hexc('#ffc928')]; tone=(base.mean(-1,keepdims=True)/.72); c=np.where(seg[...,None]>0,CC[0],CC[1])*tone; over(g,np.dstack([np.clip(c,0,1),m]))
    for i in range(4): L(f'<path transform="rotate({i*45} 180 180)" d="M14 180H346"/>',5,STL,1.1,.5,8)
    L('<circle cx="180" cy="180" r="160"/>',6,STL,1.1,.5,9); L('<circle cx="180" cy="180" r="30"/>',16,BL,1,.5); save(g,O+'chakkar.webp',(600,600),84)
    M,g,L=mk(900,900,300,300); ring=np.clip(M('<circle cx="150" cy="150" r="142"/>')-M('<circle cx="150" cy="150" r="98"/>'),0,1); drop(g,ring,3,12,12,.45); yy,xx=np.mgrid[0:900,0:900]/3.; r=np.hypot(yy-150,xx-150); a=np.arctan2(yy-150,xx-150); c=lit(ring,20,K('#0a0a10','#1c1c26','#34343f','#80808e','#d8d8e4'),1.1,.05,sp=.25); gr=(np.sin(a*70)>.55)&(r>126); c[...,:3]*=np.where(gr[...,None],.45,1); over(g,c); q=np.clip(M('<circle cx="150" cy="150" r="118"/>',5),0,1); g[...,:3]=g[...,:3]*(1-q[...,None])+hexc('#ffffff')*.94*q[...,None]; save(g,O+'tyre.webp',(520,520),84)
    M,g,L=mk(1320,300,440,100); L('<path d="M14 50L74 24V76Z"/>',18,CNC,1,.1); L('<path d="M10 50L34 40V60Z"/>',9,BL,1,.2); L('<rect x="72" y="16" width="352" height="68" rx="9"/>',34,BL,1,.2); L('<rect x="104" y="16" width="300" height="68" rx="2"/>',34,K('#8a8470','#e0d8c0','#fffbec','#fff'),1,.1); 
    for x in (112,390): L(f'<path d="M{x} 16V84"/>',3,BL,1,.2,6,0,0,0)
    save(g,O+'kreyon.webp',(880,200),86)
    M,g,L=mk(900,720,300,240)
    for j,(x,col) in enumerate(((66,OR),(150,GR),(234,PK))): L(f'<path d="M{x-6} 150H{x+6}V226Q{x} 234 {x-6} 226Z"/>',5,CNC,1,.1,0,.1); L(f'<path d="M{x-24} 20Q{x} 2 {x+24} 20L{x+33} 158Q{x} 174 {x-33} 158Z"/>',26,col if j!=1 else K('#3a4a14','#8aa040','#c4d480','#eaf4c0','#fff'),1,.14,0,.08); L(f'<path d="M{x-13} 34L{x-16} 144M{x} 30V148M{x+13} 34L{x+16} 144"/>',3,col if j!=1 else GR,.8,.1,3,0,.1,1)
    save(g,O+'kulfi.webp',(560,448),84)
    M,g,L=mk(900,840,300,280); L('<path d="M60 96Q150 6 240 96"/>',6,STL,1.1,.5,8); over(g,revolve([88,100,250,262],[96,96,70,66],150,900,840,RD,3.,1.05,sm_=6)[0]); L('<ellipse cx="150" cy="94" rx="98" ry="17"/>',8,K('#4a0a08','#a82a1c','#ea5a44','#ffb0a0','#fff'),1,.3); L('<path d="M66 92Q82 54 118 66Q142 36 178 60Q222 50 236 92Q150 112 66 92Z"/>',22,CNC,.9,.05,0,.14); L('<path d="M150 150L160 172L184 174L166 190L172 214L150 201L128 214L134 190L116 174L140 172Z"/>',7,YL,1,.2); L('<path d="M214 74L272 8"/>',7,GR,1,.3,14); L('<path d="M260 10L274 -2L290 14L278 26Z"/>',6,GR,1,.3); save(g,O+'baalti.webp',(480,448),84)
def lehar():   # shell, rings, starfish, canoe, crab, bottle
    y,x=np.mgrid[0:960,0:1080]/3.; dx,dy=x-180,286-y; a=np.arctan2(dx,np.maximum(dy,1)); r=np.hypot(dx,dy); R=240*np.cos(a*.78)**.5*(1+.028*np.cos(a*26)); m=np.clip((R-r)*3+.5,0,1)*(np.abs(a)<1.32)*(dy>0); u=r/np.maximum(R,1)
    for nm,cols,inn in (('seep-upar',K('#7a2a3a','#d8788a','#f8b8ae','#ffe4d4','#fffaf4'),0),('seep-andar',K('#8a6a8a','#e0c8dc','#fbeef2','#ffffff','#ffffff'),1)):
        rib=np.cos(a*26); sh=.5+.2*rib*np.clip(u*1.6,0,1)-.22*np.sin(a)*1.0+.18*(1-u)+(.0 if not inn else -.12*np.exp(-((u-.55)/.3)**2)); sh+=.05*np.sin(u*46+3*np.sin(a*3))*(u>.2); c=ramp(np.clip(sh,0,1),cols); 
        if inn: ir=.5+.5*np.sin(u*9+a*2)[...,None]; c=c*(1-.18*ir)+hexc('#a8e0e8')*.18*ir
        e=np.clip((u-.93)/.07,0,1)[...,None]; c=c*(1-e*.3)+e*.3; g=blank(1080,960); drop(g,m,3,10,10,.4); over(g,np.dstack([np.clip(c,0,1),m]))
        M=M_('0 0 360 320',1080,960); k=M('<path d="M124 268Q180 246 236 268L228 302Q180 312 132 302Z"/>'); drop(g,k,1,4,5,.35); over(g,lit(k,14,cols,1,.04)); save(g,O+nm+'.webp',(640,569),85)
    M,g,L=mk(900,660,300,220); GD=K('#3a1e02','#a86c10','#e8b440','#ffe9a0','#fffdf0')
    def rng(cx,cy,rx,ry,w): return np.clip(M(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>',w),0,1)
    a_=rng(108,120,78,78,19); b_=rng(192,120,78,78,19); drop(g,a_,2,9,9,.4); over(g,lit(a_,9,GD,1.2,sp=.8)); drop(g,b_,2,5,6,.4); over(g,lit(b_,9,GD,1.2,sp=.8)); half=a_.copy(); half[360:,:]=0; over(g,lit(a_,9,GD,1.2,sp=.8)*np.dstack([np.ones((660,900,3)),(half>.02).astype(float)])); L('<path d="M192 18L212 32L192 58L172 32Z"/>',8,K('#6a90b0','#c8e8f8','#ffffff','#fff'),1.2,.8); save(g,O+'angoothi.webp',(560,411),88)
    M,g,L=mk(720,720,240,240); p=''.join(f'<path transform="rotate({i*72} 120 124)" d="M92 118Q104 40 120 10Q136 40 148 118Z"/>' for i in range(5)); L(p+'<circle cx="120" cy="124" r="42"/>',26,OR,1,.1,0,.14)
    for i in range(5):
        for k in range(5): an=np.deg2rad(i*72); rr=24+k*18; L(f'<circle cx="{120+rr*np.sin(an):.1f}" cy="{124-rr*np.cos(an):.1f}" r="{4.6-k*.5}"/>',3,CNC,1,.1,0,0,.1,1)
    save(g,O+'taara-machhli.webp',(420,420),84)
    M,g,L=mk(1440,600,480,200); L('<path d="M8 40Q30 66 60 72H420Q450 66 472 40Q462 150 390 168H94Q18 150 8 40Z"/>',52,BL,1,.2,0,.05); L('<path d="M20 78Q40 96 74 98H408Q440 94 460 78L456 96Q440 112 408 114H76Q40 112 24 96Z"/>',6,YL,1,.2); L('<path d="M36 134Q60 152 96 156H386Q420 152 444 134L436 148Q416 166 388 168H94Q56 162 36 134Z"/>',6,RD,1,.2); L('<path d="M56 70H424V80H56Z"/>',5,WD,1,.2,0,.1); save(g,O+'hodi.webp',(880,367),85)
    M,g,L=mk(900,720,300,240)
    for s in (-1,1):
        for k,(yy,xx,h) in enumerate(((140,66,30),(158,72,44),(174,66,58))): X=150+s*xx; L(f'<path d="M{X} {yy}Q{X+s*36} {yy-12} {X+s*(44-k*6)} {yy+h}"/>',5,CR,1,.2,10)
        X=150+s*70; L(f'<path d="M{X} 112Q{X+s*46} 100 {X+s*42} 66"/>',8,CR,1,.2,14); L(f'<path d="M{150+s*114} 72Q{150+s*146} 50 {150+s*126} 12Q{150+s*122} 32 {150+s*112} 38Q{150+s*106} 24 {150+s*96} 12Q{150+s*78} 50 {150+s*114} 72Z"/>',16,CR,1,.35); L(f'<path d="M{150+s*22} 92V64"/>',4,CR,1,.2,8); L(f'<circle cx="{150+s*22}" cy="58" r="14"/>',14,IV,1); L(f'<circle cx="{150+s*20}" cy="60" r="7"/>',6,BK,1.2,.9)
    L('<path d="M150 82Q246 84 236 146Q214 200 150 202Q86 200 64 146Q54 84 150 82Z"/>',50,CR,1,.25,0,.08); L('<path d="M120 150Q150 176 180 150"/>',3,BK,1,.2,6,0,.1,1); save(g,O+'kekda.webp',(480,384),85)
    W,H=1200,480; M,g,L=mk(W,H,400,160); m=M('<path d="M30 46Q30 24 60 24H250Q290 26 310 56H362V104H310Q290 134 250 136H60Q30 136 30 114Z"/>'); G=K('#0a3a34','#2a8a7c','#7ad0c0','#d4fff4','#fff'); drop(g,m,2,10,10,.35); c=lit(m,46,G,1,sp=.8); c[...,3]*=.62; over(g,c); L('<path d="M66 52H234V110H66Z"/>',20,K('#8a7448','#e8d4a0','#fff6d8','#fff'),1,.1,0,.05); L('<path d="M144 50V112"/>',5,RD,1,.3,13); c=lit(m,46,G,1.1,sp=1.4); hl=np.clip(c[...,:3].mean(-1)-.78,0,1)*3; over(g,np.dstack([np.ones((H,W,3)),np.clip(hl,0,.8)*m])); L('<path d="M352 58H392Q396 80 392 102H352Z"/>',12,CNC,1,.1,0,.2); save(g,O+'botal-chitthi.webp',(760,304),86)
def bhoj():   # silver dome, platter, waiter, filter coffee, chocolates, plates
    SV=K('#14161c','#5c6470','#a8b2bc','#eef2f6','#ffffff'); W,H=1200,780; g=blank(W,H); M=M_('0 0 400 260',W,H); r=revolve([44,60,84,120,170,214,226],[12,78,122,156,172,178,186],200,W,H,SV,3.,1.05,sm_=16)[0]; over(g,r); r=revolve([4,16,28,38,48],[9,17,14,7,18],200,W,H,K('#2e1a04','#9a6414','#dca03c','#ffe09a','#fffbe8'),3.,1.1,sm_=4)[0]; over(g,r); m=M('<path d="M20 214H380Q386 228 372 236H28Q14 228 20 214Z"/>'); drop(g,m,1,6,7,.4); over(g,lit(m,9,SV,1.1,sp=.6)); 
    yy,xx=np.mgrid[0:H,0:W]/3.; lamp=np.exp(-(((xx-128)/16)**2+((yy-112)/34)**2))[...,None]*.7*g[...,3:]; g[...,:3]=g[...,:3]*(1-lamp)+hexc('#ffd890')*lamp; save(g,O+'cloche.webp',(760,494),86)
    M,g,L=mk(1200,240,400,80); L('<ellipse cx="200" cy="42" rx="192" ry="30"/>',14,SV,1.1,.5); m=M('<ellipse cx="200" cy="38" rx="150" ry="19"/>'); over(g,lit(m,8,SV,.6,.02,lo=.5,hi=.4)); L('<ellipse cx="200" cy="42" rx="188" ry="28"/>',4,SV,1.2,.8,5); save(g,O+'thaal-parosa.webp',(760,152),86)
    M,g,L=mk(840,1080,280,360); NV=K('#0a140e','#14382a','#1f5a42','#5aa888','#e0fff0')
    for x in (112,150): L(f'<path d="M{x} 250V336"/>',13,BK,1,.3,26); L(f'<path d="M{x-14} 330H{x+20}V346H{x-14}Z"/>',8,BK,1.1,.6)
    L('<path d="M88 126Q130 110 172 126L182 262H78Z"/>',30,NV,1,.2); L('<path d="M112 120H148L142 204H118Z"/>',10,IV,1,.1); L('<path d="M114 122L130 131L146 122V142L130 134L114 142Z"/>',6,BK,1.1,.5); 
    for y in (160,180): L(f'<circle cx="130" cy="{y}" r="4"/>',4,BR,1,.6,0,0,.2,1)
    L('<path d="M92 142Q56 190 84 226"/>',13,NV,1,.2,26); L('<circle cx="90" cy="230" r="13"/>',13,SK[0],1,.1); L('<path d="M66 200Q78 194 96 202L92 262L70 254Z"/>',7,IV,1,.1,0,.03)
    L('<path d="M168 142Q216 168 214 116"/>',13,NV,1,.2,26); L('<circle cx="214" cy="104" r="14"/>',14,SK[0],1,.1); L('<ellipse cx="214" cy="88" rx="58" ry="8"/>',6,SV,1.1,.6); 
    r=revolve([44,50,62,82],[4,24,38,42],214,840,1080,SV,3.,1.05,sm_=6)[0]; over(g,r); L('<circle cx="214" cy="42" r="6"/>',6,BR,1,.7)
    L('<path d="M130 26Q172 26 172 72Q172 116 130 118Q88 116 88 72Q88 26 130 26Z"/>',40,SK[0],1,.1); L('<path d="M86 66Q80 18 132 16Q182 20 174 66Q162 42 138 42Q104 40 86 66Z"/>',12,BK,1.1,.4)
    for x in (114,146): L(f'<ellipse cx="{x}" cy="76" rx="5" ry="6.500"/>',4,BK,1.2,.9,0,0,.05,1)
    L('<path d="M112 92Q130 102 148 92Q138 86 130 90Q122 86 112 92Z"/>',4,BK,1,.3); save(g,O+'parosnewala.webp',(420,540),85)
    M,g,L=mk(900,840,300,280); over(g,revolve([196,204,250,264],[88,88,72,66],150,900,840,BR,3.,1.08,sm_=8)[0]); L('<ellipse cx="150" cy="200" rx="88" ry="15"/>',7,K('#2e1a04','#6a420c','#9a6a1c','#dca03c','#ffe09a'),.9,.2); L('<ellipse cx="150" cy="202" rx="74" ry="10"/>',5,K('#2a1006','#5a2c12','#8a4e28','#c08a5c','#f0d0b0'),.9,.1); over(g,revolve([42,54,60,200,206],[60,60,50,44,42],150,900,840,BR,3.,1.08,sm_=6)[0]); L('<ellipse cx="150" cy="46" rx="60" ry="11"/>',5,BR,1,.4); L('<path d="M98 42Q104 16 132 24Q150 8 170 22Q198 16 202 42Q150 58 98 42Z"/>',14,K('#8a5a34','#d8b088','#f6e4cc','#fffaf0','#fff'),1,.1,0,.1); save(g,O+'davara.webp',(480,448),86)
    M,g,L=mk(1080,600,360,200); L('<path d="M10 80Q180 40 350 80L330 176Q180 206 30 176Z"/>',14,K('#0c1a12','#123d2e','#1f6a4e','#7ab89c','#e0fff0'),1,.2); 
    for i,(x,yy_) in enumerate(((76,92),(146,80),(216,80),(286,92),(110,138),(180,132),(250,138))):
        L(f'<path d="M{x-32} {yy_+8}Q{x} {yy_+34} {x+32} {yy_+8}L{x+26} {yy_+26}Q{x} {yy_+38} {x-26} {yy_+26}Z"/>',5,BR,1,.4); L(f'<path d="M{x-25} {yy_+10}Q{x-24} {yy_-22} {x} {yy_-24}Q{x+24} {yy_-22} {x+25} {yy_+10}Q{x} {yy_+24} {x-25} {yy_+10}Z"/>',22,K('#160804','#3e1a0c','#6a3018','#b87a50','#ffe0c8'),1,.5); L(f'<path d="M{x-12} {yy_-10}Q{x} {yy_-20} {x+12} {yy_-10}M{x-14} {yy_}Q{x} {yy_-10} {x+14} {yy_}"/>',2,K('#8a5a34','#e8c49a','#fff2de','#fff') if i%2 else K('#2a1006','#5a2c12','#8a4e28','#d8a070'),1,.1,3,0,.1,1)
    save(g,O+'chocolate.webp',(640,356),86)
if __name__=='__main__': globals()[sys.argv[1]]()
