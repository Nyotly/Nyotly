# the children's play: a cardboard cloud, sun, frog, flower and raindrops, and four children dressed as weather
import math; from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
from PIL import Image, ImageFilter
SKY=K('#1a4a8a','#3a84cc','#7abcec','#d4eefc','#fff'); CLD=K('#7c94b4','#c4d6e8','#f2f8fe','#ffffff'); EDGE=K('#7a4a1c','#b8803e','#e0b070','#f4d8a4'); GN=K('#0c4a1e','#2a9a3e','#64ca5a','#c0f09a'); LG=K('#5a8a1a','#a4d23e','#d4f07a','#f8ffd0'); SUNK=K('#b85a00','#f8a010','#ffc93a','#fff0a0'); TM=K('#7a0e10','#d8322a','#ff6a50','#ffc8b0')
def im(g): return Image.fromarray((np.clip(g,0,1)*255).astype('uint8'))
def tape(L,x,y,r): L(f'<path transform="translate({x} {y}) rotate({r})" d="M-13 -5L-10 -4L-13 -1L-10 1L-13 5H13L10 2L13 0L10 -2L13 -5Z"/>',1.5,IV,.5,.1,0,.05,.18,1)
CL='M38 128Q8 128 8 98Q8 72 34 68Q36 34 72 32Q90 6 126 14Q152 18 160 42Q196 38 204 66Q234 68 234 98Q234 128 204 128Z'
def cloud(f=None,s=3.2,tp=True):
    M,g,L=mk(int(242*s),int(146*s),242,146)
    L(f'<path transform="translate(3 6)" d="{CL}"/>',2,EDGE,.6,.06,0,.12,.3,3); L(f'<path d="{CL}"/>',4,CLD,.7,.1,0,.05,.24,3)
    L('<path d="M56 100Q70 84 88 96M104 64Q122 46 142 62M156 104Q172 90 190 100"/>',1.5,SKY,.5,.05,4,.05,0,0)
    if tp: tape(L,60,60,-34); tape(L,192,72,28)
    return g if f is None else save(g,O+f,None,88)
def sunray(s=3.):
    M,g,L=mk(int(240*s),int(240*s),240,240); P=''.join(f'<path transform="rotate({i*22.5} 120 120)" d="M{102} 44L120 {6 if i%2 else 18}L138 44Z"/>' for i in range(16))
    L(P,4,TM,.8,.12,0,.06,.25,3); L('<circle cx="120" cy="120" r="86"/>',5,SUNK,.6,.12,0,.05,.25,3); return g
def leafcrown(s=3.):
    M,g,L=mk(int(240*s),int(200*s),240,200); L('<path d="M40 150Q4 140 14 104Q8 66 48 60Q58 18 104 24Q136 2 168 28Q212 30 208 72Q240 92 222 126Q220 156 190 152Z"/>',8,GN,.8,.1,0,.08,.25,3)
    r=np.random.default_rng(4)
    for i in range(34):
        x,y=r.uniform(28,206),r.uniform(36,140); L(f'<path transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(0,360):.0f}) scale(1.2)" d="M0 -11Q10 0 0 12Q-10 0 0 -11Z"/>',2,LG if i%3 else GN,.7,.12,0,.04,.22,1.5)
    for x,y in ((60,70),(176,60),(196,116)): L(f'<circle cx="{x}" cy="{y}" r="10"/>',5,TM,1,.3,0,.04,.25,2)
    return g
def froghood(s=3.):
    M,g,L=mk(int(200*s),int(130*s),200,130); L('<path d="M20 126Q14 50 100 46Q186 50 180 126Q172 92 100 92T20 126Z"/>',9,GN,.8,.14,0,.05,.3,3)
    for x in (52,148): L(f'<circle cx="{x}" cy="42" r="29"/>',9,GN,.9,.16,0,.05,.28,3); L(f'<circle cx="{x}" cy="40" r="19"/>',7,IV,.8,.2,0,.03,.2,2); L(f'<circle cx="{x+3}" cy="43" r="9"/>',4,BK,1,.4)
    return g
def frog():
    M,g,L=mk(720,560,240,186)
    L('<path d="M60 126Q14 118 16 156Q18 174 70 172L84 150ZM180 126Q226 118 224 156Q222 174 170 172L156 150Z"/>',9,GN,.8,.14,0,.06,.3,3); L('<path d="M44 124Q36 62 120 60T196 124Q194 170 120 170T44 124Z"/>',12,GN,.8,.14,0,.06,.3,3); L('<path d="M74 132Q76 100 120 100T166 132Q160 164 120 164T74 132Z"/>',6,LG,.6,.1,0,.05,.12,1.5)
    for x in (78,162): L(f'<circle cx="{x}" cy="52" r="29"/>',9,GN,.9,.16,0,.05,.28,3); L(f'<circle cx="{x}" cy="50" r="19"/>',7,IV,.8,.2,0,.03,.2,2); L(f'<circle cx="{x+2}" cy="53" r="9"/>',4,BK,1,.4)
    L('<path d="M80 92Q120 124 160 92"/>',2,K('#0c3a1a','#1a5a2a','#2a7a3a','#4a9a5a'),.6,.1,5,0,0,0)
    for x in (58,182): L(f'<circle cx="{x}" cy="98" r="9"/>',3,TM,.5,.05,0,0,0,0)
    L('<path d="M78 156Q60 176 52 180H96L98 160ZM162 156Q180 176 188 180H144L142 160Z"/>',6,GN,.8,.14,0,.05,.25,2); tape(L,120,152,8); save(g,O+'gatta-mendak.webp',(480,373),88)
def phool():
    M,g,L=mk(600,900,200,300); L('<path d="M96 110H106V298H96Z"/>',3,WD,.7,.1,0,.15,.25,2); L('<path d="M100 214Q44 206 34 158Q88 156 100 208ZM104 244Q156 238 168 192Q116 190 104 238Z"/>',6,GN,.8,.12,0,.06,.25,3)
    for i in range(8): L(f'<path transform="rotate({i*45} 100 92)" d="M100 82Q66 50 82 18Q100 -2 118 18Q134 50 100 82Z"/>',7,TM if i%2 else PK,.8,.12,0,.05,.25,3)
    L('<circle cx="100" cy="92" r="29"/>',10,SUNK,.9,.16,0,.06,.28,3); save(g,O+'gatta-phool.webp',(400,600),88)
def drops():
    M,g,L=mk(330,450,110,150); p='M55 8Q100 72 100 98A45 45 0 0 1 10 98Q10 72 55 8Z'; L(f'<path transform="translate(2 4)" d="{p}"/>',2,EDGE,.6,.06,0,.12,.3,2); L(f'<path d="{p}"/>',7,SKY,.7,.16,0,.05,.2,2); save(g,O+'gatta-boond.webp',(220,300),88)
def bucket():
    M,g,L=mk(780,780,260,260); L('<path d="M34 78Q30 6 130 6T226 78"/>',4,STL,1.1,.5,6,0,.25,3); R,_,_=revolve([70,76,84,88,150,156,236,244],[108,110,110,102,92,93,80,80],130,780,780,STL,3,1.02); g[:]=np.where(R[...,3:]>g[...,3:]*0+.01,R*1,g) if False else over_(g,R)
    L('<ellipse cx="130" cy="77" rx="100" ry="15"/>',4,SKY,.6,.3,0,.04,.1,1); L('<path d="M66 76Q90 68 116 76T170 76T200 78"/>',1,CLD,.5,.1,3,0,0,0); save(g,O+'baalti-barish.webp',(560,560),88)
def over_(a,b): o=a.copy(); m=b[...,3:]; o[...,:3]=np.where(m+a[...,3:]>0,(b[...,:3]*m+a[...,:3]*a[...,3:]*(1-m))/np.maximum(m+a[...,3:]*(1-m),1e-6),0); o[...,3:]=m+a[...,3:]*(1-m); return o
def shp(b,q,x,y,w,op=.4):
    q=q.crop(q.getbbox()); q=q.resize((w,int(q.height*w/q.width)),Image.LANCZOS); s=Image.new('RGBA',q.size,(20,20,50,0)); s.putalpha(q.getchannel('A').point(lambda v:int(v*op))); s=s.filter(ImageFilter.GaussianBlur(6)); b.alpha_composite(s,(x+3,y+10)); b.alpha_composite(q,(x,y))
def kids():
    for i,(who,back,front) in enumerate((('bachcha1',(im(sunray()),62,0,396),None),('bachcha3',None,(im(cloud(tp=False)),70,300,380)),('bachcha4',None,(im(froghood()),131,34,258)),('bachcha2',None,(im(leafcrown()),112,0,296)))):
        k=Image.open(O+who+'.webp').convert('RGBA'); k=k.crop(k.getbbox()); k=k.resize((int(k.width*520/k.height),520),Image.LANCZOS); b=Image.new('RGBA',(520,620),(0,0,0,0))
        if back: shp(b,*back)
        b.alpha_composite(k,(260-k.width//2,92))
        if front: shp(b,*front)
        b.save(O+f'natak{i}.webp',quality=88)
if __name__=='__main__':
    cloud('gatta-badal.webp'); frog(); phool(); drops(); bucket(); kids()
