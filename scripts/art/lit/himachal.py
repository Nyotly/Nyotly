# the winter camp in the hills: snowy deodars, a stone and wood house, a snowman, marshmallows, patterned mittens, a pom-pom, siddu, and three campers dressed for it
from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
from guru import bunai
from natak import im,shp
from PIL import Image
SN=K('#7a9cc4','#c4dcf2','#f4faff','#ffffff'); DG=K('#06281e','#14543e','#2a8a62','#8ad8a8'); GT=K('#404040','#8a8a8a','#c0c0c0','#e8e8e8','#fff')
def wool(M,g,W,H,s,p,ba=(),R=22):
    m=M(p); drop(g,m,3,10,10,.4); y,x=np.mgrid[0:H,0:W]/s; c=bunai('#d42a52','#5a0820',W,H)
    for a,b,q in ba: c=np.where(q(x,y,a,b)[...,None],bunai('#fff6e4','#a8906a',W,H),c)
    q=lit(m,R*s/3,GT,.9,sp=.05)[...,:3].mean(-1); over(g,np.dstack([np.clip(c*(q[...,None]*1.25+.08),0,1),m]))
def deodar():
    M,g,L=mk(690,960,230,320); L('<path d="M104 262H126V316H104Z"/>',7,WD,.8,.15,0,.2,.3,3)
    for i,(y,w,hh) in enumerate(((282,112,92),(226,94,86),(172,76,78),(122,57,70),(76,38,62))):
        n=7; x0=115-w; e=''.join(f'Q{x0+w*2*(k+.5)/n:.1f} {y+16+ (k%2)*5} {x0+w*2*(k+1)/n:.1f} {y-7 if k<n-1 else y-4}' for k in range(n)); L(f'<path d="M115 {y-hh}Q{115-w*.36:.1f} {y-hh*.3:.1f} {x0} {y-4}{e}Q{115+w*.36:.1f} {y-hh*.3:.1f} 115 {y-hh}Z"/>',11,DG,1,.16,0,.12,.35,4)
        L(f'<path d="M115 {y-hh-2}Q{115-w*.33:.1f} {y-hh*.34:.1f} {x0+4} {y-9}Q{115-w*.62:.1f} {y-14} {115-w*.46:.1f} {y-24}Q{115-w*.26:.1f} {y-10} {115-w*.1:.1f} {y-30}Q{115+w*.1:.1f} {y-12} {115+w*.3:.1f} {y-30}Q{115+w*.4:.1f} {y-14} {115+w-6:.1f} {y-9}Q{115+w*.33:.1f} {y-hh*.34:.1f} 115 {y-hh-2}Z"/>',7,SN,.8,.1,0,.04,.25,3)
    save(g,O+'deodar-barf.webp',(480,668),88)
def makaan():
    M,g,L=mk(1080,840,360,280); ST=K('#3a3c4a','#74788a','#aab0c0','#e0e4ee'); m=M('<path d="M44 158H316V272H44Z"/>'); L('<path d="M44 158H316V272H44Z"/>',4,ST,.6,.05,0,.1,.3,3); r=np.random.default_rng(2)
    for j in range(7):
        x=46-(j%2)*12
        while x<314:
            w=r.uniform(20,38); a,b=max(x,45),min(x+w-2,315); x+=w
            if b-a>6: L(f'<path d="M{a:.0f} {159+j*16}h{b-a:.0f}v14h-{b-a:.0f}Z"/>',3,[ST,K('#4a4650','#8a8490','#bcb6c0','#eae6ee'),K('#3a4450','#6a7a8c','#a0b0c0','#dce8f0')][int(r.integers(3))],.8,.1,0,.1,.12,1)
    L('<path d="M22 146H338V162H22Z"/>',4,WD,.9,.15,0,.2,.35,4); L('<path d="M56 96H304V148H56Z"/>',3,WD,.7,.1,0,.22,.3,3)
    for i in range(9): L(f'<path d="M{62+i*28} 100h5v44h-5z"/>',2,K('#2a1404','#5a3214','#8a5a2c','#b88a54'),.8,.1,0,.1,.2,1)
    LT=K('#e88a1a','#ffc04a','#ffe48a','#fffbe0')
    for x in (74,130,202,258): L(f'<path d="M{x} 106h28v32h-28z"/>',2,LT,.4,.05,0,0,.2,1); L(f'<path d="M{x+13} 106h2.500v32h-2.500zM{x} 121h28v2.500h-28z"/>',1,WD,.6,.05,0,0,0,0)
    for x in (66,260): L(f'<path d="M{x} 192h36v38h-36z"/>',2,LT,.4,.05,0,0,.25,1); L(f'<path d="M{x-5} 230h46v7h-46zM{x+16.5} 192h3v38h-3z"/>',2,WD,.8,.1,0,.1,.25,2)
    L('<path d="M150 188h60v84h-60z"/>',3,K('#4a0a1a','#a8183c','#dc4a6a','#ffb0c0'),.9,.14,0,.1,.3,3); L('<circle cx="199" cy="232" r="4.500"/>',3,BR,1.1,.5,0,0,.3,1); L('<path d="M250 26h26v44h-26z"/>',3,ST,.8,.1,0,.12,.3,3); L('<path d="M246 20h34v10h-34z"/>',4,SN,.8,.1,0,.04,.2,2)
    L('<path d="M8 104L92 30H268L352 104Q356 110 348 110H12Q4 110 8 104Z"/>',8,K('#2a3448','#4a5a78','#7a8cac','#b4c4dc'),.8,.1,0,.1,.35,4); L('<path d="M6 102L92 24Q180 16 268 24L354 102Q352 112 336 104Q322 92 306 104Q292 114 276 102Q256 90 240 102Q222 114 204 102Q186 90 168 102Q150 114 132 102Q116 90 100 102Q84 114 68 103Q48 92 34 104Q12 114 6 102Z"/>',11,SN,.8,.1,0,.05,.28,3); save(g,O+'makaan-pahad.webp',(720,560),88)
def himputla():
    M,g,L=mk(720,990,240,330); L('<path d="M58 176L14 132M26 144L10 148M20 138L22 120M182 176L226 128M214 142L232 144M219 135L216 118"/>',2.5,WD,.9,.15,6,.15,.3,3); L('<circle cx="120" cy="232" r="88"/>',60,SN,.7,.12,0,.05,.3,4); L('<circle cx="120" cy="106" r="58"/>',40,SN,.7,.12,0,.05,.28,4)
    for x in (100,141): L(f'<circle cx="{x}" cy="96" r="7"/>',4,BK,1,.4)
    L('<path d="M118 106Q160 108 176 122Q144 126 116 118Q110 110 118 106Z"/>',5,K('#8a2e00','#ee7010','#ffa84a','#ffe0b0'),.9,.2,0,.05,.3,3)
    for x,y in ((92,128),(103,135),(116,138),(129,136)): L(f'<circle cx="{x}" cy="{y}" r="3.600"/>',2,BK,1,.3)
    W,H=720,990; wool(M,g,W,H,3.,'<path d="M66 150Q120 178 176 148L180 168Q122 200 62 170ZM150 168L176 164L190 226L160 232Z"/>',(),12); wool(M,g,W,H,3.,'<path d="M66 72Q66 18 120 18T174 72Z"/>',(),26)
    c=bunai('#fff6e4','#a8906a',W,H); m=M('<path d="M60 66Q120 50 180 66V84Q120 68 60 84Z"/>'); drop(g,m,1,5,5,.3); q=lit(m,20,GT,.9,sp=.05)[...,:3].mean(-1); over(g,np.dstack([np.clip(c*(q[...,None]*1.25+.08),0,1),m])); pom(g,120,16,17,3.); save(g,O+'himputla.webp',(480,660),88)
def pom(g,cx,cy,r,s,cols=('#fff6e4','#b8a07a')):
    H,W=g.shape[:2]; y,x=np.mgrid[0:H,0:W]/s; dx,dy=x-cx,y-cy; d=np.hypot(dx,dy)/r; a=np.arctan2(dy,dx); n=nd.gaussian_filter(np.random.default_rng(5).standard_normal((H,W)),1.2); n/=n.std(); m=np.clip((1+.07*n-d)*r*s*.35,0,1); l=np.clip(.62-.42*(dx*.5+dy*.7)/r+.16*n,0,1); over(g,np.dstack([hexc(cols[1])+(hexc(cols[0])-hexc(cols[1]))*l[...,None],m]))
def marsh():
    P='<path d="M34 30Q36 12 80 12T126 30Q140 70 126 110Q124 128 80 128T34 110Q20 70 34 30Z"/>'
    for f,st in (('marsh-kaccha',K('#a89cb4','#e2dae4','#fbf6f4','#ffffff')),('marsh-sunehra',K('#8a4408','#d88a30','#f8c874','#fff0cc'))):
        W,H=480,420; g=blank(W,H); M=M_('0 0 160 140',W,H); m=M(P); drop(g,m,2,8,9,.35); q=lit(m,70,st,.9,sp=.05)
        if 'sun' in f:
            n=nd.gaussian_filter(np.random.default_rng(4).standard_normal((H,W)),17); n/=n.std(); t=sm(.5,1.6,n)*.75; e=1-sm(0,46,nd.distance_transform_edt(m>.5)); t=np.clip(t+e*.55,0,.9)[...,None]; q[...,:3]=q[...,:3]*(1-t)+q[...,:3]*np.array([.62,.36,.16])*t
        over(g,q); hl=blur(M('<path d="M44 34Q78 20 112 32Q80 32 44 44Z"/>'),7); add(g,hl[...,None]*np.array([.4,.38,.34])*m[...,None]); save(g,O+f+'.webp',(480,420),88)
def mitten():
    W,H=630,780; M=M_('0 0 210 260',W,H); g=blank(W,H); st=lambda x,y,a,b:(y>a)&(y<b); dia=lambda x,y,a,b:(np.abs(((x-8)/26)%1-.5)*26+np.abs(y-a)<b)
    wool(M,g,W,H,3.,'<path d="M62 178V96Q62 20 114 20T166 96V178ZM66 146Q18 128 22 88Q28 66 48 82Q56 96 70 102Z"/>',((112,11,dia),(62,64.5,st),(150,152.5,st)),34); c=bunai('#fff6e4','#a8906a',W,H,7,7); m=M('<path d="M56 174H172V236Q114 246 56 236Z"/>'); drop(g,m,1,6,6,.35); q=lit(m,26,GT,.9,sp=.05)[...,:3].mean(-1); over(g,np.dstack([np.clip(c*(q[...,None]*1.25+.08),0,1),m])); save(g,O+'dastana-oon.webp',(420,520),88)
def patti():   # a fair isle band that repeats sideways: 24 stitches of 10 units
    W,H=720,264; y,x=np.mgrid[0:H,0:W]/3.; c=bunai('#d42a52','#5a0820',W,H); w=bunai('#fff6e4','#a8906a',W,H); n=bunai('#2a5a8a','#0c2440',W,H); X=np.floor(x/10)%12; Y=np.floor((y+np.abs((x/10)%1-.5)*11)/9)
    t=np.abs(X-6)+np.abs(Y-4.6); c=np.where((np.abs(t-3)<.7)[...,None],w,c); c=np.where((t<1.1)[...,None],n,c); c=np.where((((Y==0)|(Y==9))&(X%2==0))[...,None],w,c); save(solid(np.clip(c*1.1,0,1)),O+'patti-oon.webp',(480,176),84)
def pompom(): g=blank(480,480); pom(g,80,80,66,3.,('#f0486e','#5a0820')); save(g,O+'pompom.webp',(360,360),88)
def siddu():
    M,g,L=mk(840,480,280,160); L('<ellipse cx="140" cy="104" rx="132" ry="46"/>',9,WD,.9,.2,0,.2,.35,5); BUN=K('#8a6a44','#d8bc92','#f6e8cc','#fffaf0')
    for x,y in ((86,84),(190,84),(138,104)): L(f'<path transform="translate({x} {y})" d="M-50 10Q-44 -34 0 -36Q44 -34 50 10Q0 30 -50 10Z"/>',24,BUN,1,.24,0,.08,.35,4); L(f'<path transform="translate({x} {y})" d="M-34 -8Q0 4 34 -8M-20 -5l3 -8M-4 -2l1 -9M12 -3l-1 -8"/>',1.5,BUN,.6,.1,2.5,0,.3,1)
    save(g,O+'siddu.webp',(700,400),88)
def campers():
    W,H=600,330; M=M_('0 0 200 110',W,H); cap=blank(W,H); TOP=K('#0c3a2a','#1f7a56','#4ab486','#b8f0d0'); q=lit(M('<path d="M40 60Q38 20 100 16T160 60Z"/>'),60,TOP,.9,.1); over(cap,q); bm=M('<path d="M34 54Q100 40 166 54V88Q100 72 34 88Z"/>'); drop(cap,bm,1,5,5,.35); y,x=np.mgrid[0:H,0:W]/3.; zz=np.abs(((x/15)%1)-.5)*20; c=np.where(((y-zz>58)&(y-zz<63))[...,None],hexc('#ffc84a'),hexc('#c81e44')); c=np.where(((y-zz>66)&(y-zz<70))[...,None],hexc('#fff6e4'),c); l=lit(bm,30,GT,.9,sp=.05)[...,:3].mean(-1); over(cap,np.dstack([np.clip(c*(l[...,None]*1.2+.1),0,1),bm]))
    mf=Image.open(O+'muffler.webp').convert('RGBA'); cp=im(cap)
    for i,who in enumerate(('bachcha0','bachcha1','bachcha3','bachcha2')):
        k=Image.open(O+who+'.webp').convert('RGBA'); k=k.crop(k.getbbox()); k=k.resize((int(k.width*540/k.height),540),Image.LANCZOS); b=Image.new('RGBA',(480,620),(0,0,0,0)); b.alpha_composite(k,(240-k.width//2,76)); shp(b,cp,134,34,212); shp(b,mf,150,302,180); b.save(O+f'pahadi{i}.webp',quality=88)
if __name__=='__main__': {'deodar':deodar,'makaan':makaan,'himputla':himputla,'marsh':marsh,'mitten':mitten,'pompom':pompom,'patti':patti,'siddu':siddu,'campers':campers}[sys.argv[1]]()
