from kit import *
IV=K('#9a9486','#ece6d8','#fffdf6','#fff'); WD=K('#2a1206','#7a4420','#b87840','#e8b478','#fff0d8'); DK=K('#120804','#3e2010','#6a3c1e','#a87040','#f0d0a0'); BR=K('#2e1a04','#9a6414','#dca03c','#ffe09a','#fffbe8'); RD=K('#3a0408','#a81820','#e03a34','#ff9484','#fff'); GR=K('#06280e','#1f6a2c','#48a04a','#b4e4a0','#f4fff0'); BL=K('#0a1e3a','#1f5a94','#4a94d0','#a8d8f8','#fff'); KR=K('#4a2e14','#a87a48','#cfa06a','#ecc898','#fff4e0'); DG=K('#3a1e08','#a8692c','#dc9c50','#ffd090','#fff4e0'); BK=K('#08080a','#1a1a20','#34343e','#7a7a88','#f0f0f8'); PL=K('#2a1030','#6a2e6e','#9a4e96','#dca0d4','#fff'); TL=K('#04262a','#0e6a6a','#2ca09a','#9ce4dc','#f4fffe'); MG=K('#6a3000','#d07a0c','#f8ac28','#ffdc80','#fffbe8')
def mk(W,H,w,h):
    M=M_(f'0 0 {w} {h}',W,H); g=blank(W,H)
    def L(p,R,c,k=1,sp=.18,st=0,gn=.02,sh=.34,d=6): m=M(p,st); drop(g,m,1,d,d,sh); over(g,lit(m,R,c,k,gn,sp=sp)); return m
    return M,g,L
def kutta():   # the dog they fed
    M,g,L=mk(720,600,240,200)
    L('<path d="M196 96Q226 84 224 50Q240 84 218 108Q206 118 194 112Z"/>',10,DG); L('<path d="M150 120H172L170 186H148Z M176 116H200L198 186H178Z"/>',9,DG,1,.1); L('<path d="M76 92Q132 74 184 88Q210 98 206 126Q196 148 150 144Q100 150 78 140Z"/>',30,DG,1,.1); L('<path d="M78 118H102L98 186H78Z M106 124H128L124 186H106Z"/>',9,DG,1,.1)
    for x in (76,104,146,176): L(f'<path d="M{x} 176H{x+24}V186Q{x+10} 192 {x-4} 186Z"/>',5,IV)
    L('<path d="M44 62Q48 28 84 26Q118 28 120 66Q118 104 82 108Q46 102 44 62Z"/>',30,DG,1,.1); L('<path d="M18 86Q22 66 50 66Q70 70 68 90Q56 106 34 104Q16 100 18 86Z"/>',14,IV,1,.1); L('<path d="M96 34Q128 36 126 74Q122 96 106 86Q92 64 96 34Z"/>',10,DK,1,.1); L('<ellipse cx="25" cy="76" rx="10" ry="8"/>',6,BK,1.2,.7)
    L('<circle cx="62" cy="58" r="6"/>',4,BK,1,.8); L('<path d="M34 96Q48 102 60 94L56 112Q46 118 40 108Z"/>',6,RD,1,.2); L('<path d="M74 104Q96 110 118 94L122 104Q98 122 72 114Z"/>',5,RD); L('<circle cx="86" cy="119" r="8"/>',5,BR,1.2,.6); save(g,O+'kutta.webp',(480,400),84)
def phatak():  # one leaf of the blue gate
    M,g,L=mk(540,900,180,300); L('<path d="M8 40Q90 6 172 12V292H8Z M22 60V130H158V34Q90 28 22 60Z M22 146V276H158V146Z"/>',7,BL)
    for x in (38,64,90,116,142): L(f'<path d="M{x-5} 40H{x+5}V284H{x-5}Z"/>',5,BL,1.1)
    for x in (51,77,103,129): L(f'<path d="M{x} 74Q{x+16} 92 {x} 110Q{x-16} 92 {x} 74Z"/>',5,IV,1,.2)
    L('<circle cx="160" cy="140" r="9"/>',6,BR,1.2,.6); save(g,O+'phatak.webp',(360,600),84)
def gathri():   # kraft parcel, tied
    M,g,L=mk(840,780,280,260); m=L('<path d="M20 26Q140 18 260 26Q266 130 260 236Q140 244 20 236Q14 130 20 26Z"/>',16,KR,1,.08,0,.07,.42,12); q=blur(M('<path d="M20 26L128 118M260 26L152 118M20 236L128 144M260 236L152 144"/>',2.4),2); g[...,:3]*=(1-.3*q*g[...,3])[...,None]; save(g,O+'gathri.webp',(560,520),84)
def seb():
    M,g,L=mk(480,480,160,160); L('<path d="M80 42Q100 24 126 34Q154 52 146 92Q134 144 104 148Q88 146 80 142Q72 146 56 148Q26 144 14 92Q6 52 34 34Q60 24 80 42Z"/>',44,RD,1,.4); L('<path d="M76 46Q78 24 92 12L98 18Q86 30 84 48Z"/>',4,DK); L('<path d="M90 26Q110 4 138 12Q124 36 90 26Z"/>',7,GR,1.1); save(g,O+'seb.webp',(320,320),84)
def kaksha():   # a classroom chair from the front, name goes on the back rest
    M,g,L=mk(660,900,220,300); L('<path d="M44 150L30 292H44L58 160Z M176 150L190 292H176L162 160Z M66 150V262H78V150Z M142 150V262H154V150Z"/>',5,DK); L('<path d="M36 12H54L60 150H42Z M184 12H166L160 150H178Z"/>',7,WD); L('<path d="M34 26Q110 12 186 26V92Q110 80 34 92Z"/>',9,WD,1,.12); L('<path d="M44 104Q110 94 176 104V120Q110 110 44 120Z"/>',6,WD); L('<path d="M26 152Q110 140 194 152L202 176Q110 186 18 176Z"/>',9,WD,1.1,.14); L('<path d="M50 224H170V236H50Z"/>',5,DK); save(g,O+'kursi-kaksha.webp',(440,600),84)
def radio():
    M,g,L=mk(1140,840,380,280); L('<path d="M30 262H76V276H30Z M304 262H350V276H304Z"/>',5,DK); L('<path d="M24 60Q26 18 72 14H308Q354 18 356 60V250Q354 266 336 268H44Q26 266 24 250Z"/>',18,WD,1,.12,0,.05,.42,14); L('<path d="M42 54Q44 34 74 32H306Q336 34 338 54V138H42Z"/>',7,IV,.7,.1)
    gr=M('<path d="M54 46H326V130H54Z"/>'); y,x=np.mgrid[0:840,0:1140]/3.; w=(.5+.5*np.sin(x*2.1)*np.sin(y*2.1)); c=np.stack([.80*(.62+.38*w),.60*(.62+.38*w),.34*(.62+.38*w)],-1); over(g,np.dstack([np.clip(c,0,1),gr])); L('<path d="M54 60H326M54 76H326M54 92H326M54 108H326"/>',3,BR,1,.3,3.2)
    L('<path d="M42 152H338V206H42Z"/>',5,BR,1,.4); L('<path d="M48 157H332V201H48Z"/>',3,K('#3a2c10','#f4dca4','#fff4d0','#fffbea','#fff'),.4,.05)
    for x in (72,308): L(f'<circle cx="{x}" cy="236" r="21"/>',11,BR,1.2,.6); L(f'<circle cx="{x}" cy="236" r="12"/>',7,DK,1,.3)
    for i in range(5): L(f'<path d="M{124+i*27} 226H{146+i*27}V248H{124+i*27}Z"/>',5,IV,1,.2)
    save(g,O+'purana-radio.webp',(760,560),84)
def toffee():
    for i,c in enumerate((RD,MG,TL,PL)):
        M,g,L=mk(600,420,200,140); L('<path d="M62 70L10 22Q26 44 14 62Q28 70 14 80Q26 98 10 118Z M138 70L190 22Q174 44 186 62Q172 70 186 80Q174 98 190 118Z"/>',9,c,1.2,.5); L('<circle cx="100" cy="70" r="56"/>',30,c,1,.35); L('<circle cx="100" cy="70" r="40"/>',8,IV,.7,.1,0,.0,.2,2); save(g,O+f'toffee{i}.webp',(440,308),84)
def bunai(col,dark,W,H,sx=10.,sy=9.):   # knitted stitches, colour field
    y,x=np.mgrid[0:H,0:W]/3.; u=(x/sx)%1; v=(y/sy+np.abs(u-.5)*1.3)%1; s=np.sin(np.pi*np.clip(np.abs(u-.5)*2,0,1))**.6*np.sin(np.pi*v)**.5; s=blur(s,1.); return hexc(dark)+(hexc(col)-hexc(dark))*s[...,None]*1.08
def sweater():
    W,H=1080,1020; M=M_('0 0 360 340',W,H); g=blank(W,H); sh='<path d="M126 26Q180 58 234 26L290 50Q314 62 322 96L352 250L300 266L272 158V320H88V158L60 266L8 250L38 96Q46 62 70 50Z"/>'; m=M(sh); drop(g,m,3,12,12,.4); c=bunai('#d8483c','#6e1414',W,H); y,x=np.mgrid[0:H,0:W]/3.
    ba=(y>284)&(y<322); c=np.where((ba|((y>228)&((x<62)|(x>298))&(y>236)))[...,None],bunai('#fff2d8','#a8906a',W,H,7,7),c); zz=np.abs(((x/24)%1)-.5)*22; c=np.where((((y-zz>250)&(y-zz<258))|((y-zz>264)&(y-zz<270)))[...,None],bunai('#ffc84a','#8a5a10',W,H),c); q=lit(m,34,K('#404040','#8a8a8a','#c0c0c0','#e8e8e8','#fff'),.9,sp=.05)[...,:3].mean(-1); over(g,np.dstack([np.clip(c*(q[...,None]*1.25+.08),0,1),m])); L=M('<path d="M122 24Q180 66 238 24L230 44Q180 82 130 44Z"/>'); drop(g,L,0,4,4,.35); over(g,np.dstack([bunai('#fff2d8','#a8906a',W,H,7,7),L])); save(g,O+'sweater.webp',(720,680),84)
    W,H=1200,330; M=M_('0 0 400 110',W,H); g=blank(W,H); m=M('<path d="M34 14Q200 4 366 14V96Q200 104 34 96Z"/>'); f=M(''.join(f'<path d="M{34-26} {20+i*10}L36 {21+i*10}M{366} {21+i*10}L392 {20+i*10+(i%3-1)*3}"/>' for i in range(8)),4); drop(g,f,1,4,4,.3); over(g,np.dstack([np.ones((H,W,3))*hexc('#fff2d8'),f])); drop(g,m,2,10,9,.4); y,x=np.mgrid[0:H,0:W]/3.; c=bunai('#1f7a76','#06302e',W,H); c=np.where((((x>44)&(x<58))|((x>342)&(x<356)))[...,None],bunai('#fff2d8','#a8906a',W,H),c); c=np.where((((x>62)&(x<68))|((x>332)&(x<338)))[...,None],bunai('#ffc84a','#8a5a10',W,H),c); q=lit(m,18,K('#404040','#8a8a8a','#c0c0c0','#e8e8e8','#fff'),.9,sp=.05)[...,:3].mean(-1); over(g,np.dstack([np.clip(c*(q[...,None]*1.25+.08),0,1),m])); save(g,O+'muffler.webp',(800,220),84)
if __name__=='__main__': {k:v for k,v in globals().items() if callable(v)}[sys.argv[1]]()
