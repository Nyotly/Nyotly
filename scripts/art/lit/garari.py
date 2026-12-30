from kit import *
IN=K('#0a0a2c','#2c2a7c','#4e4cb4','#b0aef0','#f4f3ff'); CO=K('#4a1604','#c85a30','#ee8259','#ffc4a8','#fff4ee'); LI=K('#22204a','#6a66c8','#8e8ae6','#d4d2ff','#faf9ff'); PE=K('#6a3a20','#e8ac8c','#ffd9c4','#fff4ec','#fff'); BR=K('#2e1a04','#9a6414','#dca03c','#ffe09a','#fffbe8'); STL=K('#141418','#5a5a60','#a8a8b4','#f0f0f6','#fff'); SK=K('#4a2410','#a86a40','#d89a6a','#f4c89c','#ffe8d0'); SD=K('#6a3a1c','#c08050','#ecb488','#ffdcbc','#fff3e8'); IV=K('#9a9486','#ece6d8','#fffdf6','#fff')
def gear(n,S,teeth,cl,out,hub=1):
    M=M_('0 0 300 300',S,S); g=blank(S,S); r0,r1=112,142; a=2*np.pi/teeth; pts=[]
    for i in range(teeth):
        t=i*a
        for q,r in ((-.30,r0),(-.17,r1),(.17,r1),(.30,r0)): pts.append((150+r*np.sin(t+q*a),150-r*np.cos(t+q*a)))
    d='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'Z'; k=5 if teeth>11 else 4; ho=''.join(f'<circle cx="{150+68*np.cos(q):.1f}" cy="{150+68*np.sin(q):.1f}" r="{24 if k==5 else 27}"/>' for q in np.arange(k)*2*np.pi/k+.3)+'<circle cx="150" cy="150" r="11"/>'; m=np.clip(M(f'<path d="{d}" stroke-linejoin="round"/>')-M(ho),0,1); drop(g,m,4,12,11,.42); over(g,lit(m,9,cl,1.1,sp=.45)); q=M('<circle cx="150" cy="150" r="102"/>',2); g[...,:3]*=(1-.35*q*g[...,3])[...,None]; rg=np.clip(M('<circle cx="150" cy="150" r="29"/>')-M('<circle cx="150" cy="150" r="11"/>'),0,1); drop(g,rg,1,4,4,.35); over(g,metal(rg,8,BR)); save(g,O+n+'.webp',(out,out),84)
def pahiye(): gear('garari-a',900,14,IN,600); gear('garari-b',780,12,CO,520); gear('garari-c',660,10,LI,440)
def pana():
    W,H=1260,420; M=M_('0 0 420 140',W,H); g=blank(W,H); jaw='<path d="M28 34Q46 8 78 14Q104 20 112 44H316Q326 16 356 14Q392 14 400 50Q404 84 382 108Q356 126 330 112Q318 104 314 94H112Q104 118 78 124Q46 130 28 104L56 92Q70 88 70 70T56 48Z"/>'; m=np.clip(M(jaw)-M('<circle cx="360" cy="68" r="21"/>'),0,1); drop(g,m,3,10,9,.42); over(g,metal(m,10,STL)); q=M('<path d="M122 54H306V86H122Z"/>'); g[...,:3]*=(1-.16*q)[...,None]; e=np.clip(q-np.roll(q,4,0),0,1); g[...,:3]*=(1-.4*e)[...,None]; save(g,O+'pana.webp',(840,280),84)
    S=480; M=M_('0 0 160 160',S,S); g=blank(S,S); hx='M80 6L146 43V117L80 154L14 117V43Z'; m=M(f'<path d="{hx}" stroke-linejoin="round"/>'); drop(g,m,2,7,7,.4); over(g,metal(m,12,STL)); q=M('<circle cx="80" cy="80" r="58"/>'); over(g,lit(q,8,IV,.7,sp=.1)); save(g,O+'dhibri.webp',(320,320),84)
def mutthi():
    W,H=780,540
    for n,sk,sl in (('mutthi-a',SK,IN),('mutthi-b',SD,CO)):
        M=M_('0 0 260 180',W,H); g=blank(W,H); L=lambda p,R,cl,k=1,sp=.12,st=0:(drop(g,(m:=M(p,st)),1,5,6,.3),over(g,lit(m,R,cl,k,.03,sp=sp)))
        L('<path d="M0 46Q50 40 92 50V136Q50 146 0 142Z"/>',30,sl); L('<path d="M84 44Q98 40 108 44V142Q98 146 84 142Z"/>',7,IV)
        L('<path d="M104 52Q140 36 178 40L188 144Q140 156 104 136Z"/>',30,sk)
        for i in range(4): L(f'<path d="M166 {38+i*27}Q214 {30+i*27} 220 {48+i*27}Q222 {64+i*26} 204 {66+i*26}L164 {66+i*26}Q156 {52+i*27} 166 {38+i*27}Z"/>',13,sk,1.1)
        L('<path d="M118 84Q138 66 176 78Q196 86 192 102Q186 114 166 110Q140 108 122 116Z"/>',14,sk,1.1); save(g,O+n+'.webp',(520,360),84)
def khana():
    W,H=780,540; M=M_('0 0 260 180',W,H); BN=K('#5a2c08','#c8802e','#f0b25e','#ffe2ac','#fffbee'); VD=K('#4a1c04','#a85a12','#dc9430','#ffd488','#fff4d8'); GR=K('#06280e','#1f6a2c','#48a04a','#b4e4a0','#f4fff0'); RD=K('#4a0608','#a81a1c','#e04030','#ffa494','#fff')
    g=blank(W,H); L=lambda p,R,cl,k=1,sp=.2,st=0,gn=.0:(drop(g,(m:=M(p,st)),2,6,6,.36),over(g,lit(m,R,cl,k,gn,sp=sp)))
    L('<path d="M10 166L40 138H224L250 166Q130 178 10 166Z"/>',4,IV); L('<path d="M40 120Q36 158 72 160H190Q226 158 222 120Z"/>',22,BN,1,.1); L('<path d="M34 104Q44 90 130 92T228 104Q234 124 214 128Q130 136 46 128Q28 124 34 104Z"/>',9,GR); L('<ellipse cx="130" cy="98" rx="84" ry="25"/>',20,VD,1.1,.2,0,.10); L('<path d="M54 98Q66 116 80 104Q90 122 106 108Q118 124 134 108Q150 122 164 108Q178 118 206 98Q170 88 130 88T54 98Z"/>',6,RD,1,.6); L('<path d="M36 88Q34 22 130 20T224 88Q180 100 130 98T36 88Z"/>',40,BN,1,.16)
    fl=nd.gaussian_filter(np.random.default_rng(3).standard_normal((H,W)),(3,6)); fl=blur(((fl>fl.std()*2.1)*M('<path d="M60 70Q64 34 130 32T200 70Z"/>')),1); g[...,:3]=g[...,:3]*(1-.6*fl[...,None])+.6*fl[...,None]*hexc('#fff4dc'); L('<path d="M196 30Q230 20 248 44Q232 40 216 46Q202 46 196 30Z"/>',6,GR,1.1,.5); save(g,O+'vadapav.webp',(520,360),84)
    W,H=600,960; M=M_('0 0 200 320',W,H); g=blank(W,H); c,_,_=revolve([26,40,280,296],[62,80,80,64],100,W,H,K('#2a2c30','#8a9098','#d8dee6','#fff','#fff'),3.,1.05,sm_=8); drop(g,c[...,3],4,12,12,.4); over(g,c); bd=M('<path d="M20 48H180V270H20Z"/>'); y,x=np.mgrid[0:H,0:W]/3.; q=np.sin(y*.09+np.sin(x*.05)*1.6); col=np.where(q[...,None]>.1,hexc('#ff4c9f'),hexc('#c8f53a')); col=np.where(np.abs(q-.1)[...,None]<.09,hexc('#23094f'),col); sh=(c[...,:3].mean(-1)*.75+.38)[...,None]; over(g,np.dstack([np.clip(col*sh,0,1),bd])); m=M('<ellipse cx="100" cy="27" rx="62" ry="11"/>'); over(g,metal(m,4,STL)); m=M('<path d="M92 24H118Q124 24 124 28T118 32H92Q88 28 92 24Z"/>'); drop(g,m,0,2,2,.4); over(g,metal(m,3,STL)); save(g,O+'can.webp',(400,640),84)
if __name__=='__main__': {k:v for k,v in globals().items() if callable(v)}[sys.argv[1]]()
