# the last evening on the terrace: a paper plane folded from lecture notes, a cutting glass with a strip of tape, a pigeon, a big phone
import sys, math; from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
from natak import over_
PP=K('#8a92b0','#d8deee','#ffffff','#ffffff'); P2=K('#5a6288','#a4aed0','#dce4f6','#fff')
def plane():
    W,H=1200,720; M=M_('0 0 400 240',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; r=np.random.default_rng(4)
    def face(p,cols,ang,k=1.,sh=.4):
        m=M(p); drop(g,m,2,8,9,sh); q=lit(m,5,cols,.6,g=.03,sp=.05); u=x*math.cos(ang)+y*math.sin(ang); v=-x*math.sin(ang)+y*math.cos(ang); ln=(np.abs((v%15)-7.5)<.7); nz=blur(r.standard_normal((H,W)),(2.5)); nz/=nz.std(); w=nd.gaussian_filter(r.standard_normal((H,W)),(1,1)); wr=((v%15)>3)&((v%15)<11)&(nd.gaussian_filter(r.standard_normal((H,W)),(2.2,2.2))*11>1.0)&(((u//44)+(v//15)*3)%5<4); q[...,:3]=np.where(ln[...,None],q[...,:3]*np.array([.72,.82,1.]),q[...,:3]); q[...,:3]=np.where(wr[...,None],q[...,:3]*.25+np.array([.1,.2,.62])*.75,q[...,:3]); q[...,:3]*=k; over(g,q)
    face('<path d="M390 96L150 128L178 206Z"/>',P2,.32,.8); face('<path d="M390 96L8 74L150 128Z"/>',PP,.08); face('<path d="M390 96L150 128L120 170L104 116Z"/>',P2,.2,.72,.3); face('<path d="M390 96L62 20L150 122Z"/>',PP,.24,1.,.45); save(g,O+'kaagaz-jahaaz.webp',(800,480),86)
def glass():
    M,g,L=mk(600,780,200,260); TEA=K('#4a1a06','#a8541e','#d88a44','#f0b878'); L('<path d="M32 26H168L150 240Q148 250 138 250H62Q52 250 50 240Z"/>',12,K('#8aa0b4','#c8d8e4','#eef6fa','#fff'),.9,.4,0,0,.35,6); L('<path d="M38 64H162L147 230Q146 238 138 238H62Q54 238 53 230Z"/>',14,TEA,.9,.2,0,.02,.1,1)
    for x in (62,82,100,118,138): L(f'<path d="M{x} 70L{100+(x-100)*.84:.0f} 232"/>',2,K('#e8b07a','#f0c08a','#f8d8a8','#ffe8c8'),.6,.1,3,0,0,0)
    L('<ellipse cx="100" cy="65" rx="62" ry="9"/>',4,K('#8a4a1a','#c8803e','#e8a868','#f8d0a0'),.6,.2,0,.05,0,0); L('<path d="M30 24Q100 10 170 24Q100 38 30 24Z"/>',3,IV,.8,.3,4,0,0,0); L('<path d="M46 40L62 226" />',2,K('#fff','#fff','#fff','#fff'),.3,.1,6,0,0,0); save(g,O+'cutting-bada.webp',(460,598),88)
def pigeon():
    M,g,L=mk(720,600,240,200); GY=K('#2a3448','#6a7a98','#a4b4cc','#e4ecf6'); DK=K('#141c2c','#36425a','#66748e','#a8b4c8'); NK=K('#0c3a34','#1e7a6a','#6a5aa8','#b8a0e0')
    for x in (108,130): L(f'<path d="M{x} 158V184M{x-9} 188L{x} 180L{x+11} 188"/>',2,K('#8a1e2a','#d84a50','#f08080','#ffc0c0'),.8,.15,5,.03,.25,2)
    L('<path d="M30 96L8 130L66 138Q90 168 134 164Q186 154 186 104Q190 70 176 52Q150 34 134 62Q118 86 82 84Q52 82 30 96Z"/>',26,GY,.9,.16,0,.05,.32,4); L('<path d="M134 62Q150 34 176 52Q188 68 186 100Q160 108 138 88Q126 76 134 62Z"/>',16,NK,.9,.22,0,.05,.12,2); L('<circle cx="166" cy="46" r="24"/>',18,GY,.9,.16,0,.05,.28,3); L('<path d="M186 42L210 52L186 58Q180 50 186 42Z"/>',5,K('#3a3a44','#6a6a78','#a8a8b4','#e8e8f0'),.9,.2,0,.05,.3,2); L('<circle cx="172" cy="42" r="7"/>',4,K('#b84a10','#f08a2a','#ffc070','#fff0c0'),.8,.2,0,0,0,0); L('<circle cx="173" cy="42" r="3.600"/>',2,BK,1,.4,0,0,0,0)
    L('<path d="M24 118Q58 90 112 96Q142 104 132 126Q104 152 50 140Z"/>',13,GY,.9,.16,0,.05,.35,4); L('<path d="M46 128Q84 132 122 116M40 136Q80 144 118 130"/>',2,DK,.8,.1,6,.04,0,0); save(g,O+'kabootar.webp',(560,467),88)
def mobile():
    M,g,L=mk(660,1200,220,400); L('<path d="M34 6H186Q212 6 212 32V368Q212 394 186 394H34Q8 394 8 368V32Q8 6 34 6Z"/>',12,BK,1.1,.5,0,0,.4,6); L('<path d="M36 14H184Q204 14 204 34V366Q204 386 184 386H36Q16 386 16 366V34Q16 14 36 14Z"/>',3,K('#0a0c14','#10131e','#181c2a','#22283a'),.5,.05,0,0,0,0); a=M('<path d="M36 22H184Q196 22 196 34V366Q196 378 184 378H36Q24 378 24 366V34Q24 22 36 22Z"/>'); g[...,3]*=1-a; save(g,O+'mobile.webp',(440,800),88)
if __name__=='__main__': {k:v for k,v in globals().items() if callable(v)}[sys.argv[1]]()
