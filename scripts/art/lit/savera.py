# the first morning of the year: a sun under a patchwork quilt, a dog asleep on the step, an alarm clock, gumboots, a pine, a pine cone and frost on a window
import sys, math; from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
from guru import bunai
GT=K('#404040','#8a8a8a','#c0c0c0','#e8e8e8','#fff'); SU=K('#d8560a','#ff9a1e','#ffd04a','#fff2a8'); PN=K('#0a2c22','#1e6a50','#48a47a','#a8e0c0'); CO=K('#8a1e10','#e8452e','#ff7f66','#ffd0c4')
def sun():
    for f,wake in (('sooraj-soya',0),('sooraj-jaaga',1)):
        M,g,L=mk(900,900,300,300); P=''.join(f'<path transform="rotate({i*20} 150 150)" d="M134 48Q138 {20 if i%2 else 8} 150 {10 if i%2 else -2}Q162 {20 if i%2 else 8} 166 48Z"/>' for i in range(18)); L(P,7,SU,.9,.14,0,.04,.25,3); L('<circle cx="150" cy="150" r="104"/>',60,SU,.8,.14,0,.05,.28,4)
        for x in (88,212): L(f'<circle cx="{x}" cy="178" r="17"/>',14,CO,.4,.05,0,0,0,0)
        if wake:
            for x in (112,188): L(f'<ellipse cx="{x}" cy="142" rx="11" ry="15"/>',7,BK,1,.5)
            L('<path d="M108 182Q150 232 192 182Q150 200 108 182Z"/>',7,K('#5a0c10','#a81e24','#d84a48','#ffb0a8'),.8,.1,0,0,.1,1)
        else:
            L('<path d="M94 144Q112 160 130 144M170 144Q188 160 206 144"/>',2.5,BK,.6,.1,7,0,0,0); L('<ellipse cx="150" cy="190" rx="13" ry="10"/>',7,K('#5a0c10','#a81e24','#d84a48','#ffb0a8'),.8,.1,0,0,.1,1)
        L('<path d="M144 156Q150 172 158 158" />',2,K('#b84a08','#c85a10','#d86a1a','#e88a3a'),.6,.05,5,0,0,0); save(g,O+f+'.webp',(600,600),88)
def quilt():
    W,H=1260,1080; M=M_('0 0 420 360',W,H); g=blank(W,H); e='M12 30Q40 10 80 22T160 18T240 24T330 14T408 30L414 330Q380 352 330 340T230 348T130 340T10 334Z'; m=M(f'<path d="{e}"/>'); drop(g,m,3,12,14,.4); y,x=np.mgrid[0:H,0:W]/3.; r=np.random.default_rng(6)
    wx=x+3*np.sin(y/40); wy=y+4*np.sin(x/46); X=np.floor(wx/60).astype(int); Y=np.floor(wy/60).astype(int); C=[hexc(q) for q in ('#f2553f','#ffd6c4','#bfe3ea','#1f3a57','#ffc85a','#fffaf2','#4a9a8a','#f08aa0')]; idx=((X*3+Y*5)+(X*Y)%3)%8; c=np.zeros((H,W,3))
    for i,q in enumerate(C): c[idx==i]=q
    u,v=wx%60-30,wy%60-30; alt=((X+Y)%3); INK=[hexc(q) for q in ('#fffaf2','#f2553f','#1f3a57','#ffd6c4','#f2553f','#4a9a8a','#ffd6c4','#fffaf2')]; ink=np.zeros((H,W,3))
    for i,q in enumerate(INK): ink[idx==i]=q
    pat=np.where(alt==0,(np.hypot((u+30)%15-7.5,(v+30)%15-7.5)<2.6),np.where(alt==1,(np.abs(u)+np.abs(v)<19)&(np.abs(u)+np.abs(v)>12),(np.hypot(u,v)<17*(.62+.38*np.cos(6*np.arctan2(v,u)))))); pt=blur(pat.astype(float),.8)[...,None]; c=c*(1-pt)+ink*pt
    seam=np.minimum(30-np.abs(u),30-np.abs(v)); hgt=np.clip(seam/9,0,1)**.6*10+blur(r.standard_normal((H,W)),26)*170+blur(r.standard_normal((H,W)),9)*16; n=normals(blur(hgt*m,2),.32); l=np.clip(n@np.array([-.42,-.62,.66]),0,1); ed=np.clip(nd.distance_transform_edt(m>.5)/34,0,1)**.5; st=((np.abs(seam-3.2)<.6)&(((x+y)%7)<4)); c=np.where(st[...,None],hexc('#fffaf2'),c); over(g,np.dstack([np.clip(c*((.34+l*.98)*(.72+.28*ed))[...,None],0,1),m])); save(g,O+'razai.webp',(840,720),86)
def dog():
    M,g,L=mk(900,540,300,180); FU=K('#6a3a14','#c07a34','#e0a45c','#f8d8a8'); DK=K('#3a1c0a','#7a4420','#a86a38','#d8a878'); WH=K('#b8a894','#ece2d4','#fffaf2','#fff')
    L('<path d="M150 170Q40 176 30 124Q28 60 118 40Q236 22 268 92Q288 158 216 170Z"/>',44,FU,.8,.14,0,.06,.32,4); L('<path d="M232 146Q290 150 284 108Q292 170 214 172Q130 178 92 164Q160 168 232 146Z"/>',11,DK,.8,.14,0,.06,.28,3); L('<path d="M20 146Q14 94 72 88Q126 86 130 132Q128 168 80 170Q24 172 20 146Z"/>',30,FU,.9,.14,0,.06,.32,3); L('<path d="M14 150Q18 124 52 128Q82 134 78 154Q68 172 38 170Q14 168 14 150Z"/>',16,WH,.8,.14,0,.05,.22,2); L('<ellipse cx="24" cy="141" rx="11" ry="8.500"/>',6,BK,1.1,.5); L('<path d="M58 118Q70 126 82 118"/>',2,BK,.6,.1,5,0,0,0); L('<path d="M92 88Q134 84 140 124Q142 152 124 158Q108 148 104 122Q94 106 92 88Z"/>',12,DK,.9,.14,0,.06,.32,3); L('<path d="M88 162Q86 150 104 150H142Q154 152 152 162Q152 172 140 172H100Q88 172 88 162Z"/>',11,WH,.8,.14,0,.05,.28,2); save(g,O+'kutta-soya.webp',(700,420),88)
def clock():
    M,g,L=mk(780,900,260,300); L('<path d="M96 40Q130 4 164 40"/>',4,STL,1.1,.5,8,0,.3,2)
    for t in ('translate(74 58) rotate(-32)','translate(186 58) rotate(32)'): L(f'<path transform="{t}" d="M-44 14Q-44 -30 0 -30T44 14Z"/>',20,CO,1.1,.45,0,0,.35,4)
    for t in ('M70 252L48 288','M190 252L212 288'): L(f'<path d="{t}"/>',6,STL,1.1,.5,14,0,.3,3)
    L('<circle cx="130" cy="164" r="108"/>',18,CO,1.1,.4,0,0,.4,5); L('<circle cx="130" cy="164" r="89"/>',5,IV,.7,.1,0,.03,.3,2)
    for i in range(12): a=i*math.pi/6; L(f'<circle cx="{130+77*math.sin(a):.1f}" cy="{164-77*math.cos(a):.1f}" r="{4.5 if i%3==0 else 2.6}"/>',2,BK,.8,.1,0,0,0,0)
    save(g,O+'ghadi-alarm.webp',(520,600),88)
def boot():
    M,g,L=mk(660,780,220,260); L('<path d="M52 30H126V148Q132 170 170 178Q206 188 202 224H50Q44 180 54 130Z"/>',26,YL,1.1,.45,0,.03,.35,4); L('<path d="M44 218H206Q210 242 200 244H54Q42 242 44 218Z"/>',6,CO,.9,.25,0,.05,.3,3); L('<path d="M46 20H132V46H46Z"/>',8,CO,1,.35,0,.03,.3,3); L('<path d="M62 60V130"/>',4,K('#ffffff','#ffffff','#ffffff','#ffffff'),.2,.05,7,0,0,0) if 0 else None; save(g,O+'gumboot.webp',(440,520),88)
def pine():
    M,g,L=mk(660,960,220,320); L('<path d="M100 250H120L124 318H96Z"/>',7,WD,.8,.15,0,.2,.3,3); r=np.random.default_rng(3)
    for i,(y,w) in enumerate(((268,100),(222,90),(178,76),(136,60),(98,44),(62,27))):
        n=13; P=''.join(f'<path d="M110 {y-46}Q{110+(k/(n-1)*2-1)*w*.7:.0f} {y-26} {110+(k/(n-1)*2-1)*w:.0f} {y+4-10*abs(k/(n-1)*2-1)**2+r.uniform(-4,4):.0f}Q{110+(k/(n-1)*2-1)*w*.45:.0f} {y-14} 110 {y-46}Z" stroke-width="9" stroke-linejoin="round" stroke="#fff"/>' for k in range(n)); L(P,8,PN,1.1,.14,0,.12,.4,5)
    save(g,O+'cheed.webp',(460,669),88)
def cone():
    M,g,L=mk(600,720,200,240); SC=K('#2e1406','#7a451c','#b87a3e','#f0c890'); L('<ellipse cx="100" cy="124" rx="58" ry="90"/>',30,SC,.8,.05)
    for j in range(9):
        y=212-j*21; n=[3,4,5,5,5,5,4,3,2][j]; w=[34,54,66,72,70,62,50,34,16][j]
        for k in range(n): x=100+(k-(n-1)/2)*w*2/max(n,1)*.92; L(f'<path transform="translate({x:.0f} {y}) rotate({(x-100)*.42:.0f})" d="M-19 -6Q-17 -24 0 -30Q17 -24 19 -6Q10 8 0 10Q-10 8 -19 -6Z"/>',9,SC,1.1,.16,0,.12,.4,4)
    L('<path d="M96 8h8v24h-8z"/>',3,WD,.8,.1,0,.1,.2,1); save(g,O+'cheed-phal.webp',(420,504),88)
def frost():
    W,H=780,1200; r=np.random.default_rng(9); from PIL import Image,ImageDraw; im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
    def fern(x,y,a,l,dep):
        k=max(1,int(l/9)); 
        for i in range(k):
            x2,y2=x+math.cos(a)*9,y+math.sin(a)*9; d.line((x,y,x2,y2),fill=235,width=1+dep); x,y=x2,y2; a+=r.normal(0,.05)
            if dep>0 and i%2==0 and l>22:
                for s in (-1,1): fern(x,y,a+s*(.95+r.normal(0,.08)),l*(1-i/k)*.42,dep-1)
    for i in range(54):
        t=r.uniform(0,2*(W+H)); x,y,a=(t,0,1.57) if t<W else ((W,t-W,3.14) if t<W+H else ((t-W-H,H,-1.57) if t<2*W+H else (0,t-2*W-H,0))); fern(x,y,a+r.normal(0,.5),r.uniform(90,210),2)
    m=np.asarray(im).astype(float)/255; yy,xx=np.mgrid[0:H,0:W]; e=np.minimum(np.minimum(xx,W-xx),np.minimum(yy,H-yy)); hz=np.clip(1-e/150,0,1)**1.5; n=blur(r.standard_normal((H,W)),2.5); n/=n.std(); a=np.clip(blur(m,.8)*(1-sm(130,215,e))+hz*(.62+.1*n),0,.97); save(np.dstack([np.ones((H,W,3))*np.array([.97,.995,1.]),a]),O+'paala.webp',(650,1000),80)
if __name__=='__main__': {k:v for k,v in globals().items() if callable(v)}[sys.argv[1]]()
