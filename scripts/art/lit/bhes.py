from kit import *
SK=K('#4a2410','#a86a40','#d89a6a','#f4c89c','#ffe8d0'); HR=K('#0a0604','#241612','#4a322a','#a88a7a'); OR=K('#5a1c00','#d8680a','#ff9a2e','#ffcc8a','#fff2de'); IV=K('#8a7a6a','#eadfd0','#fffaf2','#fff'); WH=K('#7a88a0','#ccd6e4','#f6f9ff','#fff','#fff'); PK=K('#5a0a34','#d8387e','#ff5fa2','#ffb0d2','#fff0f7'); VI=K('#12063a','#3e1f8a','#6a40c8','#b89cf4','#f2ecff'); YE=K('#5a3a00','#d8980a','#ffc72e','#ffe99a','#fffbe8'); AQ=K('#023a3a','#12888a','#25b7b7','#9af0ec','#f0ffff'); RD=K('#4a040e','#b0182e','#e93a56','#ff9aa8','#fff0f2'); GR=K('#0a3a14','#2a9a40','#6ad070','#c8f8c0','#f6fff2'); STL=K('#141c24','#54626e','#a4b2be','#ecf2f8','#fff')
W,H=900,1440
def face(g,L,cy=112):
    L(f'<ellipse cx="150" cy="{cy}" rx="43" ry="44"/>',40,SK,.9,.05)
    for cx in (133,167): over(g,lit(M_('0 0 300 480',W,H)(f'<ellipse cx="{cx}" cy="{cy-2}" rx="6" ry="8"/>'),6,HR,1,sp=.3)); over(g,np.dstack([np.ones((H,W,3)),M_('0 0 300 480',W,H)(f'<circle cx="{cx-2}" cy="{cy-5}" r="2.400"/>')]))
    ck=blur(M_('0 0 300 480',W,H)(f'<circle cx="122" cy="{cy+14}" r="8"/><circle cx="178" cy="{cy+14}" r="8"/>'),5)*g[...,3]; g[...,:3]=g[...,:3]*(1-.42*ck[...,None])+.42*ck[...,None]*hexc('#f0584a'); sm_=M_('0 0 300 480',W,H)(f'<path d="M134 {cy+15}Q150 {cy+32} 166 {cy+15}Q150 {cy+20} 134 {cy+15}Z"/>'); g[...,:3]=g[...,:3]*(1-.9*sm_[...,None])+.9*sm_[...,None]*hexc('#8a1c1c')
def N(): g=blank(W,H); M=M_('0 0 300 480',W,H); return g,M,(lambda p,R,cl,k=1,sp=.2,st=0,mt=0:(drop(g,(m:=M(p,st)),1,5,6,.28),over(g,metal(m,R,cl) if mt else lit(m,R,cl,k,sp=sp))))
def cutup(g,n): 
    im=Image.fromarray((np.clip(g,0,1)*255).astype('uint8'),'RGBA').resize((600,960),Image.LANCZOS); im.save(O+f'{n}.webp',quality=84,method=6)
def sher():
    g,M,L=N(); L('<path d="M196 330Q262 330 262 262Q262 226 238 226" />',9,OR,1.1,.2,19)
    for x in (112,162): L(f'<path d="M{x-3} 300H{x+31}V436H{x-3}Z"/>',15,OR,1.1); L(f'<path d="M{x-12} 440Q{x-10} 418 {x+14} 418T{x+40} 440Q{x+40} 456 {x+14} 456T{x-12} 440Z"/>',15,OR,1.1); L(f'<ellipse cx="{x+14}" cy="444" rx="18" ry="9"/>',8,IV,1)
    L('<path d="M96 188Q70 214 58 262Q56 282 70 284Q84 282 88 264L104 226ZM204 188Q230 214 242 262Q244 282 230 284Q216 282 212 264L196 226Z"/>',16,OR,1.1); L('<path d="M102 176Q150 160 198 176Q216 250 200 330Q150 346 100 330Q84 250 102 176Z"/>',40,OR,1); L('<path d="M150 200Q186 206 184 264Q180 318 150 320T116 264Q114 206 150 200Z"/>',28,IV,.8)
    L('<path d="M84 60Q62 34 78 18Q100 14 116 38ZM216 60Q238 34 222 18Q200 14 184 38Z"/>',14,OR,1.1); L('<path d="M90 50Q78 36 84 28Q98 28 106 42ZM210 50Q222 36 216 28Q202 28 194 42Z"/>',8,PK,1); L('<path d="M150 24Q222 26 226 106Q224 184 150 186Q76 184 74 106Q78 26 150 24Z"/>',52,OR,1); face(g,L,114)
    st=M('<path d="M150 28L142 62H158ZM124 34L122 60L134 58ZM176 34L178 60L166 58ZM76 96L98 104L78 112ZM224 96L202 104L222 112ZM80 128L102 128L86 142ZM220 128L198 128L214 142ZM98 204L118 214L96 222ZM202 204L182 214L204 222ZM94 240L114 248L92 256ZM206 240L186 248L208 256ZM96 278L116 284L96 294ZM204 278L184 284L204 294ZM110 352H143V362L110 366ZM110 386H143V396L110 400ZM160 352H193V362L160 366ZM160 386H193V396L160 400Z"/>')*(g[...,3]>.5); g[...,:3]*=(1-.86*blur(st,.6))[...,None]; ns=M('<path d="M141 118Q150 114 159 118L150 128Z"/>'); over(g,lit(ns,5,HR,1,sp=.3)); wh=M('<path d="M112 122L94 118M112 128L94 130M188 122L206 118M188 128L206 130"/>',2); g[...,:3]*=(1-.7*wh)[...,None]; cutup(g,'sher')
def antariksh():
    g,M,L=N()
    for x in (108,158): L(f'<path d="M{x-2} 300H{x+36}V420H{x-2}Z"/>',17,WH,1); L(f'<path d="M{x-8} 420H{x+42}V446Q{x+42} 456 {x+32} 456H{x+2}Q{x-8} 456 {x-8} 446Z"/>',14,RD,1.1,.4); L(f'<path d="M{x-2} 362H{x+36}V376H{x-2}Z"/>',6,AQ,1)
    L('<path d="M80 184H220V292H80Z"/>',14,STL,1); L('<path d="M96 186Q66 212 52 262Q50 284 66 286Q82 284 88 264L106 226ZM204 186Q234 212 248 262Q250 284 234 286Q218 284 212 264L194 226Z"/>',18,WH,1); 
    for cx in (60,240): L(f'<circle cx="{cx}" cy="276" r="17"/>',14,RD,1.1,.4)
    L('<path d="M98 176Q150 162 202 176Q214 250 204 330Q150 342 96 330Q86 250 98 176Z"/>',36,WH,1); L('<path d="M96 306Q150 320 204 306V324Q150 338 96 324Z"/>',7,RD,1.1,.4); L('<path d="M116 222H184V278H116Z"/>',9,AQ,1,.4)
    for cx,cl in ((130,RD),(150,YE),(170,GR)): L(f'<circle cx="{cx}" cy="238" r="7"/>',7,cl,1,.6)
    L('<path d="M124 254H176V268H124Z"/>',4,WH,1); L('<path d="M106 172H194V190H106Z"/>',8,STL,1,.3,0,1); hd=M('<circle cx="150" cy="100" r="84"/>'); drop(g,hd,2,6,8,.3); over(g,lit(hd,60,WH,1)); vz=M('<path d="M150 34Q214 36 214 100Q212 164 150 166Q88 164 86 100Q86 36 150 34Z"/>'); over(g,lit(vz,10,K('#0a1a3a','#1c3a6a','#3a6ab0','#9ac8f4'),1)); face(g,L,106); L('<path d="M108 92Q112 62 150 60Q188 62 192 92Q176 74 150 78Q124 74 108 92Z"/>',12,HR,1); gl=vz*.16; over(g,np.dstack([np.ones((H,W,3))*hexc('#cfe8ff'),gl])); over(g,np.dstack([np.ones((H,W,3)),blur(M('<path d="M98 96Q100 50 144 44Q114 60 108 104Z"/>'),1)*.75])); L('<path d="M214 74L236 40" />',4,STL,1,.3,5,1); L('<circle cx="238" cy="36" r="9"/>',9,RD,1.1,.6); cutup(g,'antariksh')
def titli():
    g,M,L=N()
    for s in (1,-1):
        T=f'transform="translate({0 if s>0 else 300} 0) scale({s} 1)"'; L(f'<path {T} d="M128 246Q70 236 34 270Q14 304 44 318Q92 326 128 288Z"/>',22,AQ,1.1); L(f'<path {T} d="M132 236Q92 164 34 172Q2 184 14 226Q34 268 128 258Z"/>',26,PK,1.1)
        for cx,cy,r,cl in ((46,204,15,YE),(78,214,9,IV),(52,292,11,YE),(82,282,7,IV)): L(f'<circle {T} cx="{cx}" cy="{cy}" r="{r}"/>',r,cl,1,.3)
    for x in (116,160): L(f'<path d="M{x-3} 300H{x+27}V430H{x-3}Z"/>',14,VI,1.1); b=M(f'<path d="M{x-4} 340H{x+28}V356H{x-4}ZM{x-4} 372H{x+28}V388H{x-4}ZM{x-4} 404H{x+28}V420H{x-4}Z"/>'); over(g,lit(b,8,YE,1)); L(f'<path d="M{x-10} 442Q{x-8} 424 {x+12} 424T{x+36} 442Q{x+36} 456 {x+12} 456T{x-10} 442Z"/>',13,PK,1.1,.5)
    L('<path d="M106 184Q82 206 76 246Q76 262 88 262T102 244L112 218ZM194 184Q218 206 224 246Q224 262 212 262T198 244L188 218Z"/>',12,SK,1); L('<path d="M108 178Q150 166 192 178Q200 236 196 286L216 330Q150 350 84 330L104 286Q100 236 108 178Z"/>',30,VI,1.1); L('<path d="M102 276Q150 290 198 276V292Q150 306 102 292Z"/>',7,YE,1.1,.3)
    L('<path d="M136 160H164V186H136Z"/>',9,SK,1); 
    for cx in (84,216): L(f'<circle cx="{cx}" cy="58" r="25"/>',22,HR,1,.1)
    L('<path d="M150 40Q210 42 208 112Q206 158 150 160Q94 158 92 112Q90 42 150 40Z"/>',36,HR,1,.1); face(g,L,114); L('<path d="M104 104Q104 66 150 62Q196 66 196 104Q180 82 152 84Q122 80 104 104Z"/>',14,HR,1,.1); L('<path d="M100 78Q150 42 200 78" />',5,YE,1.1,.4,9)
    for s in (1,-1): T=f'transform="translate({0 if s>0 else 300} 0) scale({s} 1)"'; L(f'<path {T} d="M134 56Q126 28 108 18" />',3,VI,1,.2,5); L(f'<circle {T} cx="106" cy="16" r="9"/>',9,PK,1.1,.5)
    cutup(g,'titli')
def saman():
    W2,H2=420,420; M=M_('0 0 140 140',W2,H2)
    def N2(): g=blank(W2,H2); return g,(lambda p,R,cl,k=1,sp=.2,st=0,mt=0:(drop(g,(m:=M(p,st)),1,5,5,.32),over(g,metal(m,R,cl) if mt else lit(m,R,cl,k,sp=sp))))
    g,L=N2(); 
    for s in (1,-1): L(f'<path d="M{70-s*3} 84Q{70+s*12} 40 {70+s*11} 4Q{70+s*2} 30 {70-s*8} 80Z"/>',6,STL,1,.4,0,1)
    for s in (1,-1): L(f'<path d="M{70+s*4} 82Q{70+s*8} 94 {70+s*20} 96A16 19 0 1 {1 if s>0 else 0} {70+s*4} 114Q{70+s*4} 96 {70-s*5} 86" />',5,PK,1.1,.5,8)
    save(g,O+'kainchi-gulabi.webp',(280,280),84)
    g,L=N2(); L('<path d="M70 10Q110 30 104 70Q98 108 58 126Q34 84 44 46Q52 20 70 10Z"/>',18,AQ,1.1); q=M('<path d="M86 20Q70 70 48 134" />',3); over(g,lit(q,2,IV,1)); c=M('<path d="M78 50L60 40M74 64L52 54M68 80L46 72M62 96L44 90M80 48L102 52M76 62L104 70M70 78L98 88M64 94L86 106"/>',1.6); g[...,:3]*=(1-.28*c)[...,None]; save(g,O+'pankh.webp',(280,280),84)
    g,L=N2(); L('<path d="M24 96L108 30" />',4,STL,1,.4,6,1); L('<path d="M24 96Q10 112 26 122Q42 124 44 108L112 50" />',4,STL,1,.4,6,1); L('<path d="M96 22L122 42L128 62L112 66L92 46Q86 32 96 22Z"/>',10,RD,1.1,.6); save(g,O+'pin.webp',(280,280),84)
    g,L=N2(); L('<path d="M14 40Q42 12 70 34Q98 14 126 40Q118 58 104 64Q112 98 96 130Q84 110 70 128Q56 110 44 130Q28 98 36 64Q22 58 14 40Z"/>',22,YE,1.1); f=M('<path d="M36 64Q70 48 104 64M52 64Q48 92 52 116M88 64Q92 92 88 116M70 58V122"/>',2); g[...,:3]*=(1-.25*f)[...,None]; dt=M(''.join(f'<circle cx="{x}" cy="{y}" r="3.500"/>' for x,y in ((60,78),(80,78),(60,98),(80,98),(44,44),(96,44),(70,42)))); g[...,:3]=g[...,:3]*(1-dt[...,None])+dt[...,None]*hexc('#e93a56'); save(g,O+'dupatta.webp',(280,280),84)
if __name__=='__main__': {'sher':sher,'antariksh':antariksh,'titli':titli,'saman':saman}[sys.argv[1]]()
