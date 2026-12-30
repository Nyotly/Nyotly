from kit import *
WD=K('#2a1406','#7a4a20','#b8823e','#e4b878','#fff2d8'); BK=K('#0c0602','#2e1a0c','#5a3a20','#94704a','#d8b890'); GR=K('#04180e','#1f4d3a','#3a8a5a','#90d0a0','#f0fff4'); BZ=K('#2a1404','#7a4416','#c07a34','#f0bc78','#fff0d8'); STL=K('#141c24','#54626e','#a4b2be','#ecf2f8','#fff'); IV=K('#8a7a5a','#e4d8bc','#fffaf0','#fff'); EB=K('#040506','#16191e','#3a4048','#a8b2bc','#fff'); TL=K('#041c1a','#14504a','#2f8a80','#90d8cc','#e8fffa')
def tana():
    S=1260; M=M_('0 0 420 420',S,S); y,x=np.mgrid[0:S,0:S]/3.; X,Y=x-210,y-210; th=np.arctan2(Y,X); r=np.hypot(X,Y); w=1+.030*np.sin(3*th+.6)+.018*np.sin(5*th+2)+.010*np.sin(9*th); q=r/w; g=blank(S,S)
    m=np.clip((200+3*np.sin(41*th)+2.4*np.sin(67*th+1)-q)*3,0,1); drop(g,m,4,12,14,.4); a=lit(m,26,BK,1.4,sp=.05); a[...,:3]*=(1+.30*np.sin(th*58+2*np.sin(q*.3))*sm(176,186,q))[...,None]; over(g,a)
    m=np.clip((182-q)*3,0,1); a=lit(m,8,WD,.8,sp=.05); n=nd.gaussian_filter(np.random.default_rng(3).standard_normal((S,S)),2); edges=np.cumsum([0]+[7,6,5,8,7,9,6,4,8,9,7,6,8,7,5,9,8,7,6,8,7,6,8,7,6]); edges=edges/edges[-1]*180
    t=np.zeros((S,S))
    for e in edges[1:]: d=q-e; t+=np.where(d<0,np.exp(d/2.6),np.exp(-d/.5))
    tone=1.12-.34*sm(20,0,q)-.1*sm(120,182,q); a[...,:3]*=(tone*(1-.46*np.clip(t,0,1))*(1+.05*n/n.std()))[...,None]; ck=M('<path d="M210 210L236 196L262 190M210 210L196 232L190 262M210 210L188 200"/>',1.6); a[...,:3]*=(1-.6*ck)[...,None]; over(g,a); save(g,O+'tana.webp',(840,840),80)
    # leaf
    W=H=480; M=M_('0 0 160 160',W,H); g=blank(W,H); m=M('<path d="M20 146Q8 60 60 24Q104 -4 148 10Q160 60 128 104Q90 150 20 146Z"/>'); drop(g,m,2,6,6,.3); over(g,lit(m,22,GR,1.1,sp=.3)); ln=M('<path d="M20 146Q70 90 136 24M50 116Q50 84 44 62M50 116Q84 122 108 116M80 84Q82 54 78 32M80 84Q112 88 136 78"/>',2.4); g[...,:3]=g[...,:3]*(1-.45*ln[...,None])+.45*ln[...,None]*hexc('#c8f0c8'); save(g,O+'patta.webp',(320,320),84)
def paudha():
    W,H=600,840; M=M_('0 0 200 280',W,H)
    lf=lambda x,y,a,s: f'<path transform="translate({x} {y}) rotate({a}) scale({s})" d="M0 0Q-22 -26 0 -64Q22 -26 0 0Z"/>'
    for i,(top,L) in enumerate(((170,[(100,176,-38,.62),(100,176,38,.62),(100,178,0,.7)]),(112,[(100,176,-62,.66),(100,170,62,.66),(100,144,-48,.7),(100,138,48,.7),(100,116,0,.8)]),(56,[(100,184,-68,.6),(100,178,68,.6),(100,152,-60,.8),(100,146,60,.8),(100,116,-52,.8),(100,108,52,.8),(100,82,-36,.74),(100,76,36,.74),(100,66,0,.86)]))):
        g=blank(W,H); over(g,lit(M(f'<path d="M100 214V{top+4}"/>',6),4,WD,1))
        for l in L: m=M(lf(*l)); drop(g,m,1,4,5,.28); over(g,lit(m,10,GR,1.1,sp=.3)); ln=M(f'<path transform="translate({l[0]} {l[1]}) rotate({l[2]}) scale({l[3]})" d="M0 0V-54"/>',2); g[...,:3]*=(1-.28*ln)[...,None]
        c,_,_=revolve([206,212,226,230,276],[44,46,45,42,31],100,W,H,BZ,3.,1,sm_=10); drop(g,c[...,3],0,-2,5,.25); over(g,c); over(g,lit(M('<ellipse cx="100" cy="211" rx="42" ry="7"/>'),5,K('#120804','#3a2010','#6a4224','#a8784c'),1,.12)); save(g,O+f'paudha{i}.webp',(400,560),84)
def cheez():
    W,H=780,540; M=M_('0 0 260 180',W,H); g=blank(W,H) # the first lathe
    m=M('<path d="M16 120H244V140H232L226 172H200L196 140H66L62 172H34L28 140H16Z"/>'); drop(g,m,2,7,8,.35); over(g,lit(m,12,TL,1.1,sp=.3)); m=M('<path d="M18 52Q18 44 28 44H78Q88 44 88 54V120H18Z"/>'); drop(g,m,2,5,7,.35); over(g,lit(m,17,TL,1.1,sp=.35)); over(g,metal(M('<path d="M88 62H104V104H88Z"/>'),9,STL)); over(g,metal(M('<path d="M104 52H116V114H104Z"/>'),8,STL)); m=M('<path d="M116 74H150V78H164V74H190V92H164V88H150V92H116Z"/>'); drop(g,m,1,5,5,.35); over(g,metal(m,9,BZ)); m=M('<path d="M206 62H236Q244 62 244 72V120H200V78Q200 62 206 62Z"/>'); over(g,lit(m,14,TL,1.1,sp=.35)); over(g,metal(M('<path d="M188 78L206 72V94L188 88Z"/>'),6,STL)); m=M('<path d="M128 100H160V120H128Z"/>'); over(g,lit(m,7,EB,1)); over(g,metal(M('<path d="M138 102L134 90" />',6),4,STL)); over(g,metal(M('<circle cx="144" cy="130" r="11"/>'),8,STL)); 
    for cx,cy in ((36,62),(54,62),(72,62)): over(g,lit(M(f'<circle cx="{cx}" cy="{cy}" r="6"/>'),6,[K('#4a0408','#b01a24','#f0413a','#ff9a90'),K('#5a3a04','#c89018','#ffd04a','#fff0b4'),IV][(cx-36)//18],1,sp=.6))
    over(g,metal(M('<path d="M30 84H76V106H30Z"/>'),5,STL)); over(g,metal(M('<path d="M242 96L254 84" />',5),3,STL)); over(g,lit(M('<circle cx="255" cy="83" r="5"/>'),5,EB,1,sp=.5)); save(g,O+'kharad.webp',(520,360),84)
    g=blank(W,H) # wooden medal
    for p,cl in (('<path d="M92 -4H124L142 72H112Z"/>',GR),('<path d="M168 -4H136L118 72H148Z"/>',IV)): m=M(p); drop(g,m,1,4,5,.3); over(g,lit(m,7,cl,1,sp=.1))
    m=M('<circle cx="130" cy="114" r="60"/>'); drop(g,m,3,9,9,.4); over(g,metal(m,13,BZ)); y,x=np.mgrid[0:H,0:W]/3.; d=np.hypot(x-130,y-114); c2=M('<circle cx="130" cy="114" r="46"/>'); a=lit(c2,5,WD,.8,sp=.1); a[...,:3]*=(1-.38*np.clip(sum(np.exp(-((d-e)/1.1)**2) for e in (8,14,20,27,33,39)),0,1))[...,None]; over(g,a); st=M('<path d="M130 84L139 104L161 106L144 120L150 142L130 130L110 142L116 120L99 106L121 104Z"/>'); drop(g,st,1,4,4,.45); over(g,metal(st,9,BZ)); save(g,O+'padak.webp',(520,360),84)
    g=blank(W,H) # a veena
    nk=M('<path d="M62 92L236 70L238 82L64 108Z"/>'); drop(g,nk,2,7,7,.35); over(g,lit(nk,8,BZ,1.1,sp=.35)); fr=M(''.join(f'<path d="M{96+i*11.5:.1f} {87-i*1.45:.1f}v13"/>' for i in range(12)),2.2); g[...,:3]=g[...,:3]*(1-.8*fr[...,None])+.8*fr[...,None]*hexc('#fff0c8'); bl=M('<circle cx="50" cy="106" r="44"/>'); drop(g,bl,3,8,9,.4); over(g,lit(bl,40,BZ,1.1,sp=.5)); over(g,lit(M('<circle cx="50" cy="104" r="34"/>'),6,WD,.8)); over(g,lit(M('<path d="M34 96H66V104H34Z"/>'),4,IV,1)); 
    for cx,cy in ((38,84),(62,84)): over(g,lit(M(f'<circle cx="{cx}" cy="{cy}" r="4"/>'),3,EB,1))
    gd=M('<circle cx="200" cy="120" r="28"/>'); drop(g,gd,2,6,7,.35); over(g,lit(gd,28,K('#4a1c04','#a85a18','#e89a3a','#ffd48a'),1.1,sp=.5)); m=M('<path d="M232 66Q252 60 250 42Q244 30 234 38Q228 48 236 52Q228 60 232 66Z"/>'); drop(g,m,1,4,5,.35); over(g,metal(m,9)); s=M('<path d="M50 98L234 72M50 101L235 75M50 104L236 78"/>',1); g[...,:3]=g[...,:3]*(1-.8*s[...,None])+.8*s[...,None]*hexc('#fff4d8')
    for i in range(4): xx=212+i*7; over(g,lit(M(f'<path d="M{xx} {60-i}V{72-i}" />',4),3,EB,1))
    save(g,O+'veena.webp',(520,360),84)
if __name__=='__main__': {'tana':tana,'paudha':paudha,'cheez':cheez}[sys.argv[1]]()
