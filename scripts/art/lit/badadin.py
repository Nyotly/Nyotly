# christmas pieces: a tree dark and lit, its star, a stocking, a wreath, an advent door, a cracker in two halves, a tissue crown, a flaming pudding, a nutcracker, a manor, glass and gilt baubles, a bowl of gold, mistletoe
import sys, math; from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
from guru import bunai
GT=K('#404040','#8a8a8a','#c0c0c0','#e8e8e8','#fff'); FIR=K('#04140e','#0e3a2a','#1e6a4c','#6ab890'); GO=K('#4a2604','#b8741a','#f0bc4a','#fff0b8','#fffdf0'); EM=K('#02140e','#06402e','#0e7a56','#5ac89a','#e0fff0'); BU=K('#22040a','#6a1020','#a8243c','#e87a88','#ffd8dc'); GRN=K('#0a2a10','#1e6a2c','#4aa850','#c0f0a8'); WHI=K('#8a94a8','#dce2ec','#ffffff','#ffffff')
def tree():
    r=np.random.default_rng(7)
    for f,lit_ in (('ped-bujha',0),('ped-jala',1)):
        r=np.random.default_rng(7); M,g,L=mk(1080,1320,360,440); L('<path d="M164 392H196V428H164Z"/>',7,WD,.8,.15,0,.2,.3,3); L('<path d="M132 412H228L218 438H142Z"/>',7,BU,.9,.25,0,.05,.35,4)
        pts=[]
        for i,(y,w) in enumerate(((402,158),(344,142),(288,122),(234,100),(182,78),(132,55),(88,33))):
            n=int(15+w/5); P=''.join(f'<path transform="translate({180+(k/(n-1)*2-1)*w*.93:.0f} {y-15*abs(k/(n-1)*2-1)**2+r.uniform(-7,7):.0f}) rotate({(k/(n-1)*2-1)*-52+r.uniform(-9,9):.0f})" d="M0 -58Q15 -24 9 2L4 -4L0 8L-5 -4L-10 2Q-14 -24 0 -58Z"/>' for k in range(n)); L(P,7,FIR,1.1,.16,0,.12,.42,5); pts+=[(180+(k/6*2-1)*w*.78+r.uniform(-7,7),y-22-14*abs(k/6*2-1)+r.uniform(-5,5)) for k in range(7)]
        for i,(y,w) in enumerate(((368,140),(310,124),(256,104),(204,82),(154,58),(108,36))): L(f'<path d="M{180-w} {y-14}Q180 {y+42} {180+w} {y-20}"/>',3,GO,1.1,.5,5,0,.35,3)
        for i,(x,y) in enumerate(pts):
            if i%3==0: L(f'<circle cx="{x:.0f}" cy="{y+10:.0f}" r="10"/>',9,[GO,BU,WHI][(i//3)%3],1.1,.5,0,0,.4,3)
        if lit_:
            H,W=g.shape[:2]
            for i,(x,y) in enumerate(pts):
                if i%3: gl=glow(66,'#ffcf70',2.4); X,Y=int(x*3)-66,int(y*3)-66; add(g,gl*1.05*np.pad(np.ones((1,1,1)),0),X,Y) if 0<=X<W-132 and 0<=Y<H-132 else None
            g[...,:3]=np.clip(g[...,:3]*np.array([1.16,1.08,.98]),0,1.2)
        for i,(x,y) in enumerate(pts):
            if i%3: L(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.200"/>',3,K('#ffcf70','#fff0b8','#fffdf0','#fff') if lit_ else K('#3a3a2a','#6a6a50','#9a9a78','#d0d0b0'),.5,.1,0,0,0,0)
        save(g,O+f+'.webp',(720,880),84)
def star():
    M,g,L=mk(600,600,200,200); p=lambda R,r,o=0: 'M'+'L'.join(f'{100+(R if i%2==0 else r)*math.sin(i*math.pi/5+o):.1f} {100-(R if i%2==0 else r)*math.cos(i*math.pi/5+o):.1f}' for i in range(10))+'Z'
    L(f'<path d="{p(96,40)}"/>',26,GO,1.3,.55,0,0,.35,5); L(f'<path d="{p(56,23)}"/>',12,GO,1.4,.6,0,0,.3,3); L('<circle cx="100" cy="100" r="10"/>',8,WHI,1.1,.5,0,0,.3,2); save(g,O+'sitara-ped.webp',(420,420),88)
def stocking():
    W,H=780,1080; M=M_('0 0 260 360',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.
    def wl(p,c,d,R=24,sx=9):
        m=M(p); drop(g,m,3,11,11,.42); q=lit(m,R*3,GT,.9,sp=.05)[...,:3].mean(-1); over(g,np.dstack([np.clip(bunai(c,d,W,H,sx,sx-1)*(q[...,None]*1.25+.08),0,1),m]))
    wl('<path d="M70 70H198V210Q200 238 176 260L112 318Q78 344 46 318Q18 290 44 258L76 218Q82 208 78 190Z"/>','#1e6a4c','#04201a',34); wl('<path d="M44 258L62 236L120 310L112 318Q78 344 46 318Q18 290 44 258Z"/>','#f4ead6','#a8906a',26); wl('<path d="M198 176V210Q200 238 176 260L170 265Q146 232 176 196Z"/>','#f4ead6','#a8906a',18); wl('<path d="M58 22H210Q216 22 216 30V88Q216 96 210 96H58Q52 96 52 88V30Q52 22 58 22Z"/>','#fffaf0','#b8a078',28,8); L_=M('<path d="M196 24Q230 -4 236 24Q236 40 212 40"/>',5); drop(g,L_,1,4,3,.3); over(g,lit(L_,8,BU,.9,.2)); save(g,O+'moza-aag.webp',(520,720),86)
def wreath():
    M,g,L=mk(760,802,360,380); r=np.random.default_rng(5)
    for q in range(3):
        for i in range(46): a=i/46*6.283+q*.05; R=132+[-16,16,0][q]+r.uniform(-7,7); x,y=180+R*math.cos(a),188+R*math.sin(a); L(f'<path transform="translate({x:.0f} {y:.0f}) rotate({math.degrees(a)+r.uniform(-62,62)+(90 if q==2 else 0):.0f})" d="M0 -30Q13 -8 8 12L0 20L-8 12Q-13 -8 0 -30Z"/>',6,[FIR,GRN,FIR][q] if i%4 else GRN,1,.16,0,.08,.36,4)
    for i in range(9): a=i/9*6.283+.3; 
    for i in range(9):
        a=i/9*6.283+.3; x,y=180+134*math.cos(a),188+134*math.sin(a)
        for dx,dy in ((0,-9),(-9,6),(9,6)): L(f'<circle cx="{x+dx:.0f}" cy="{y+dy:.0f}" r="8.500"/>',7,RD,1.2,.55,0,0,.38,2)
    L('<path d="M180 306Q132 262 104 284Q88 312 122 326Q156 330 180 306ZM180 306Q228 262 256 284Q272 312 238 326Q204 330 180 306Z"/>',15,BU,1.1,.4,0,.03,.42,5); L('<path d="M170 310L132 374L158 364L170 378L186 316ZM190 310L228 374L202 364L190 378L174 316Z"/>',7,BU,1.1,.35,0,.03,.4,4); L('<path d="M164 292H196V322H164Z"/>',10,BU,1.1,.45,0,.03,.42,4); save(g,O+'gulmala.webp',(640,676),86)
def cracker():
    M,g,L=mk(1260,540,420,180); y,x=np.mgrid[0:540,0:1260]/3.
    def half(sx):
        T=f'transform="translate(210 0) scale({sx} 1)"'
        L(f'<path {T} d="M104 58Q120 90 104 122L118 118Q150 100 190 34L198 54L206 38L204 142L196 126L188 146Q150 80 118 62Z"/>',9,BU,1.1,.4,0,.03,.4,5)
        for i in range(5): L(f'<path {T} d="M116 90L{196} {48+i*21}"/>',2,GO,1,.4,2,0,0,0)
        L(f'<path {T} d="M-3 44H96Q110 58 110 90T96 136H-3Z"/>',30,BU,1.1,.42,0,.03,.42,6); L(f'<path {T} d="M100 62Q92 90 100 118H112Q104 90 112 62Z"/>',4,GO,1.1,.5,0,0,.35,3); L(f'<path {T} d="M56 44H74V136H56Z"/>',4,GO,1.1,.5,0,0,.2,2)
    for f,s in (('patakha-l',-1),('patakha-r',1)):
        g[:]=0; half(s); m=np.clip((x-210)*3+.5,0,1) if s>0 else np.clip((210-x)*3+.5,0,1); q=g.copy(); q[...,3]*=m; save(q[:, 630:] if s>0 else q[:, :630],O+f+'.webp',(420,360),88)
def crown():
    W,H=1080,540; M=M_('0 0 360 180',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; p='M10 164L20 50L62 96L98 26L140 88L180 12L220 88L262 26L298 96L340 50L350 164Q180 186 10 164Z'; m=M(f'<path d="{p}"/>'); drop(g,m,3,9,10,.35); r=np.random.default_rng(4); n=blur(r.standard_normal((H,W)),9); n/=n.std(); n3=normals(n*5+3*np.sin(x/7),.35); l=np.clip(n3@np.array([-.42,-.62,.66]),0,1); c=ramp(np.clip(.2+.75*l,0,1),K('#a8701a','#e8b03e','#ffd86a','#fff4c0')); over(g,np.dstack([c,m])); b=M('<path d="M13 134Q180 154 347 134L350 164Q180 186 10 164Z"/>'); over(g,np.dstack([c*np.array([.9,.84,.7]),b])); save(g,O+'mukut-kagaz.webp',(720,360),86)
def pudding():
    M,g,L=mk(960,900,320,300); L('<ellipse cx="160" cy="250" rx="150" ry="38"/>',9,WHI,1,.35,0,.02,.42,7); L('<ellipse cx="160" cy="246" rx="126" ry="28"/>',3,GO,1,.4,3,0,0,0); PU=K('#120402','#3e180a','#7a3a1a','#c08a5a'); L('<path d="M50 232Q34 108 160 100Q286 108 270 232Q220 262 160 262T50 232Z"/>',70,PU,.9,.2,0,.24,.45,6); r=np.random.default_rng(8)
    for i in range(46): a=r.uniform(3.2,6.2); d=r.uniform(.1,.92); x,y=160+104*d*math.cos(a),232+118*d*math.sin(a); L(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(4,8):.1f}" ry="{r.uniform(3,6):.1f}"/>',3,[K('#0a0204','#2a0a10','#5a1a24','#b06a70'),GO,BU,WD][i%4],1,.3,0,.03,.3,1)
    L('<path d="M92 134Q104 88 160 88T228 134Q234 162 218 164Q206 140 196 156Q190 188 176 160Q160 140 148 160Q138 180 128 158Q114 142 104 160Q86 166 92 134Z"/>',12,K('#c8a878','#f0dcb4','#fffaf0','#fff'),.9,.3,0,.03,.36,3); L('<path d="M154 88Q118 88 104 60Q118 62 122 52Q132 60 140 52Q156 64 154 88ZM166 88Q202 88 216 60Q202 62 198 52Q188 60 180 52Q164 64 166 88Z"/>',6,GRN,1,.3,0,.05,.36,3)
    for x,y in ((150,84),(170,84),(160,72)): L(f'<circle cx="{x}" cy="{y}" r="9"/>',8,RD,1.2,.55,0,0,.38,2)
    save(g,O+'pudding.webp',(720,675),86)
def nutcracker():
    M,g,L=mk(600,1140,200,380); SKN=K('#8a4a2a','#d8986a','#f8c8a0','#fff0e0'); BLU=K('#040c2a','#12307a','#3a68c8','#b0ccff')
    L('<path d="M66 262H98V340H66ZM102 262H134V340H102Z"/>',9,WHI,.9,.2,0,.03,.35,4); L('<path d="M58 318H98V352H52Q50 328 58 318ZM102 318H142Q150 328 148 352H102Z"/>',11,BK,1.1,.45,0,0,.35,4); L('<path d="M36 350H164V368H36Z"/>',6,GO,1.1,.5,0,0,.4,4)
    L('<path d="M34 156Q24 160 22 180V244Q24 258 38 258T54 244V170ZM166 156Q176 160 178 180V244Q176 258 162 258T146 244V170Z"/>',12,BLU,1,.3,0,.03,.36,4)
    for x in (38,162): L(f'<circle cx="{x}" cy="262" r="13"/>',10,WHI,.9,.25,0,.03,.3,3); L(f'<path d="M{x-24} 156Q{x} 138 {x+24} 156V168H{x-24}Z"/>',6,GO,1.1,.5,0,0,.35,3)
    L('<path d="M50 152H150V262Q100 276 50 262Z"/>',16,BU,1,.32,0,.03,.36,5); L('<path d="M50 224H150V240H50Z"/>',4,GO,1.1,.5,0,0,.3,2)
    for y in (168,186,204): L(f'<path d="M66 {y}H134"/>',2,GO,1.1,.5,4,0,.3,2); L(f'<circle cx="100" cy="{y}" r="5"/>',4,GO,1.1,.5,0,0,.3,2)
    L('<path d="M58 80Q56 72 64 72H136Q144 72 142 80L140 126Q136 156 100 156T60 126Z"/>',26,SKN,.9,.2,0,.04,.36,4); L('<path d="M62 118H138V136Q132 176 100 180Q68 176 62 136Z"/>',12,WHI,.9,.2,0,.06,.32,4)
    for x in (80,120): L(f'<circle cx="{x}" cy="98" r="8"/>',4,WHI,.8,.2,0,0,.2,1); L(f'<circle cx="{x}" cy="99" r="4.500"/>',2,BK,1,.4,0,0,0,0); L(f'<circle cx="{x+(8 if x>100 else -8)}" cy="114" r="8"/>',7,K('#d85a5a','#f08080','#f8a8a0','#ffd0c8'),.4,.05,0,0,0,0)
    L('<path d="M100 104L108 118H92Z"/>',4,SKN,.9,.2,0,.03,.3,2); L('<path d="M100 122Q84 112 70 124Q86 134 100 126Q114 134 130 124Q116 112 100 122Z"/>',5,BK,1.1,.4,0,.05,.3,2)
    L('<path d="M50 78L58 14H142L150 78Q100 92 50 78Z"/>',14,BLU,1.1,.35,0,.03,.38,4); L('<path d="M48 66Q100 82 152 66V80Q100 96 48 80Z"/>',5,GO,1.1,.5,0,0,.35,3); L('<path d="M100 24L106 40L122 41L110 51L114 66L100 57L86 66L90 51L78 41L94 40Z"/>',5,GO,1.2,.5,0,0,.35,2); save(g,O+'sainik.webp',(400,760),86)
    M,g,L=mk(240,210,80,70); L('<path d="M8 8H72V34Q66 62 40 64Q14 62 8 34Z"/>',10,WHI,.9,.2,0,.06,.32,3); L('<path d="M14 6H66V20H14Z"/>',3,BU,.9,.2,0,.03,.1,1); save(g,O+'sainik-jabda.webp',(160,140),86)
def manor():
    M,g,L=mk(1260,900,420,300); BRK=K('#3a1410','#8a3a30','#b86a58','#ecc0b0'); LT=K('#e88a1a','#ffc04a','#ffe48a','#fffbe0'); STO=K('#6a6058','#b8aca0','#e4dcd0','#fff'); SL=K('#1a2030','#3c465c','#6a788e','#b8c4d4')
    L('<path d="M70 104H350V276H70Z"/>',3,BRK,.6,.05,0,.16,.35,4)
    for x in (30,302): L(f'<path d="M{x} 84H{x+88}V276H{x}Z"/>',4,BRK,.7,.06,0,.16,.35,4)
    for x in (110,250): L(f'<path d="M{x} 34h22v60h-22z"/>',3,BRK,.8,.1,0,.14,.35,3); L(f'<path d="M{x-4} 28h30v10h-30z"/>',3,SN_,.8,.1,0,.03,.3,2)
    L('<path d="M62 108L100 58H320L358 108Z"/>',5,SL,.8,.12,0,.14,.35,4); L('<path d="M66 102L102 56H318L354 102Q330 92 300 100T240 98T180 101T120 97T66 102Z"/>',7,SN_,.8,.1,0,.04,.28,3)
    for x in (22,294): L(f'<path d="M{x} 88L{x+52} 18L{x+104} 88Z"/>',5,SL,.8,.12,0,.14,.35,4); L(f'<path d="M{x-2} 88L{x+52} 12L{x+106} 88L{x+94} 90L{x+52} 32L{x+10} 90Z"/>',7,SN_,.8,.1,0,.04,.28,3)
    W_=[(48,104),(78,104),(320,104),(350,104),(48,164),(78,164),(320,164),(350,164),(136,122),(170,122),(232,122),(266,122),(136,188),(266,188),(48,222),(78,222),(320,222),(350,222)]
    for i,(x,y) in enumerate(W_): L(f'<path d="M{x-3} {y-4}h28v44h-28z"/>',2,STO,.7,.1,0,.05,.3,2); L(f'<path d="M{x} {y}h22v36h-22z"/>',1,K('#141a30','#20284a','#2c3864','#4a5a90'),.5,.1,0,0,0,0); L(f'<path d="M{x+10} {y}h2v36h-2zM{x} {y+17}h22v2h-22z"/>',.6,STO,.5,.05,0,0,0,0)
    L('<path d="M176 276V204Q176 182 210 182T244 204V276Z"/>',4,STO,.8,.12,0,.06,.35,3); L('<path d="M184 276V208Q184 190 210 190T236 208V276Z"/>',4,K('#04201a','#0e4a34','#2a8a62','#a0e0c0'),.9,.2,0,.06,.3,2); L('<circle cx="210" cy="222" r="12"/>',3,GRN,1,.2,7,.1,.3,2); L('<circle cx="230" cy="244" r="3"/>',2,GO,1.1,.5,0,0,.2,1); L('<path d="M160 270H260V280H160ZM152 278H268V290H152Z"/>',4,STO,.8,.1,0,.06,.35,3); save(g,O+'haveli-barf.webp',(840,600),84); print([(round(x/4.2,2),round(y/3,2)) for x,y in W_])
SN_=K('#7a9cc4','#c4dcf2','#f4faff','#ffffff')
def bauble():
    S=720; y,x=np.mgrid[0:S,0:S]/3.; cx,cy,R=120,136,92; r_=np.hypot(x-cx,y-cy)/R; m=np.clip((1-r_)*R*3+.5,0,1); z=np.sqrt(np.clip(1-r_**2,0,1)); n=np.dstack([(x-cx)/R,(y-cy)/R,z]); lat=(y-cy)/R; lon=np.arctan2((x-cx)/R,z)
    band=(np.abs(lat)<.3); dia=(np.abs(((lon*2.6)%1)-.5)*.42+np.abs(lat)*.62<.17); line=(np.abs(np.abs(lat)-.33)<.018)|(np.abs(np.abs(lat)-.4)<.01)
    for f,cols in (('gola-kaanch',K('#5a7a78','#a8ccc4','#e4f8f2','#fff')),('gola-sona',GO),('gola-panna',EM)):
        M,g,L=mk(S,S,240,240); c=ramp(np.clip(studio(n)*1.05,0,1),cols); 
        if f!='gola-kaanch': 
            alt=ramp(np.clip(studio(n)*1.05,0,1),EM if f=='gola-sona' else GO); c=np.where((dia|line)[...,None],alt,c)
        else: c=c*.9+.1
        a=m*(np.clip(.34+.75*r_**3,0,.95) if f=='gola-kaanch' else 1); drop(g,m,2,12,12,.35) if 0 else None; hl=np.clip(1-np.hypot((x-88)/20,(y-96)/30),0,1)**.8; c=c+hl[...,None]*.75; a=np.clip(a+hl*m*.7,0,1); over(g,np.dstack([np.clip(c,0,1.2),a])); L('<path d="M106 34H134V50H106Z"/>',5,GO,1.1,.5,0,0,.4,3); L('<path d="M120 34Q106 12 120 8T122 34"/>',3,GO,1.1,.5,3.5,0,.3,2); save(g,O+f+'.webp',(480,480),86)
def bowl():
    M,g,L=mk(1200,720,400,240); R,_,_=revolve([70,78,100,150,190,206,212,230],[184,186,176,130,70,56,60,84],200,1200,720,EM,3,1.05,sm_=5); from natak import over_; g[:]=over_(g,R); L('<ellipse cx="200" cy="72" rx="188" ry="38"/>',7,EM,1.1,.5,0,0,.1,2); L('<ellipse cx="200" cy="76" rx="170" ry="30"/>',10,GO,1.2,.5,0,0,0,0); L('<path d="M70 78Q130 62 190 76T330 76M110 90Q190 78 280 92"/>',2,GO,1.3,.6,3,0,0,0); save(g,O+'katora-sona.webp',(800,480),86)
def mistletoe():
    M,g,L=mk(720,720,240,240); L('<path d="M120 4V70M120 70Q96 110 60 134M120 70Q124 120 118 176M120 70Q146 108 184 130"/>',3,GRN,.9,.2,6,.05,.3,3)
    for x,y,a in ((60,134,60),(76,120,-20),(42,146,110),(118,176,10),(104,150,40),(134,152,-40),(184,130,-60),(164,116,30),(200,144,-110),(120,196,0)): L(f'<path transform="translate({x} {y}) rotate({a})" d="M0 -6Q24 18 8 58Q0 68 -8 58Q-24 18 0 -6Z"/>',11,K('#1a3a10','#4a8a2a','#8ac858','#e0f8b8'),1,.24,0,.05,.38,4)
    for x,y in ((108,96),(124,104),(134,92),(82,136),(154,132),(116,142)): L(f'<circle cx="{x}" cy="{y}" r="10"/>',9,K('#8a9478','#dce4cc','#fbfff4','#fff'),1,.4,0,0,.35,3)
    L('<path d="M120 26Q86 -2 72 18Q74 42 120 32Q166 42 168 18Q154 -2 120 26Z"/>',10,BU,1.1,.4,0,.03,.4,4); save(g,O+'mistletoe.webp',(480,480),86)
if __name__=='__main__': {k:v for k,v in globals().items() if callable(v)}[sys.argv[1]]()
