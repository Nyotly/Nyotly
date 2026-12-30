from kit import *
GR=K('#04140c','#17402f','#3a7a58','#8fd0a4','#f0fff6'); RD=K('#3a0804','#a02a18','#d8452f','#f68a74','#ffe4dc'); PG=K('#9a8a6a','#eadfc4','#fffaf0','#fff'); WD=K('#1a0c04','#5a3418','#94602e','#d09a58','#f8dcac'); BR=K('#3a2204','#a8741a','#f0bc4a','#fff0b8','#fff'); EB=K('#050608','#1c2028','#4a525e','#b8c2cc','#fff'); SK=K('#0a2a3e','#3a86b0','#9ed8f0','#dcf4ff','#fff'); OW=K('#2a1408','#6e4322','#b07a42','#e4b878','#fff0d4')
def ped():
    # a tree whose leaves are pages
    W,H=1200,1080; M=M_('0 0 400 360',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; r=np.random.default_rng(4)
    tr=M('<path d="M176 360Q190 300 184 238Q150 210 112 176L118 168Q158 196 188 206Q186 160 168 108L178 104Q202 152 204 196Q232 160 276 128L284 136Q240 178 220 232Q216 300 236 360Z"/>'); a=lit(tr,17,WD,1.1,sp=.1); a[...,:3]*=(1+.10*grain(W,H,3,(30,2)))[...,None]; over(g,a)
    def leaf(cx,cy,s,an,col): 
        m=M(f'<g transform="translate({cx:.0f} {cy:.0f}) rotate({an:.0f}) scale({s:.2f})"><path d="M-20 -14Q-8 -20 2 -13Q12 -20 22 -14V13Q12 7 2 14Q-8 7 -20 13Z"/></g>'); drop(g,m,2,5,6,.34); a=lit(m,5,col,1,sp=.05); ln=M(f'<g transform="translate({cx:.0f} {cy:.0f}) rotate({an:.0f}) scale({s:.2f})"><path d="M-15 -8Q-8 -12 -2 -8M-15 -2Q-8 -6 -2 -2M-15 4Q-8 0 -2 4M6 -8Q12 -12 18 -8M6 -2Q12 -6 18 -2M6 4Q12 0 18 4"/></g>',1.3*s); a[...,:3]=a[...,:3]*(1-.45*ln[...,None])+hexc('#17402f')*.45*ln[...,None]; over(g,a)
    P=[]
    while len(P)<74:
        an,d=r.uniform(0,6.28),r.uniform(0,1)**.55; cx,cy=200+178*d*np.cos(an),112+98*d*np.sin(an)
        if all(np.hypot(cx-p[0],(cy-p[1])*1.2)>19 for p in P) or r.random()<.02: P.append((cx,cy))
    for i,(cx,cy) in enumerate(sorted(P,key=lambda q:q[1]+r.uniform(-20,20))): leaf(cx,cy,r.uniform(.85,1.2),r.uniform(-50,50),[PG,PG,PG,K('#0e3a22','#3a8a58','#5fb07a','#b4ecc4','#f4fff6'),PG,SK][i%6])
    save(g,O+'ped-panne.webp',(800,720),80)
    # a paper knife with a wooden handle
    W,H=270,960; M=M_('0 0 90 320',W,H); g=blank(W,H); b=M('<path d="M45 6Q62 60 58 204H32Q28 60 45 6Z"/>'); drop(g,b,4,8,8,.4); over(g,metal(b,16,K('#4a3208','#b08a34','#f0cc78','#fff6d4','#fff'))); a=lit(M('<path d="M34 200H56Q66 250 58 306Q45 318 32 306Q24 250 34 200Z"/>'),20,WD,1,sp=.4); over(g,a); over(g,metal(M('<path d="M28 196H62V210H28Z"/>'),7)); save(g,O+'chaku.webp',(180,640),84)
def cheez():
    W,H=780,540; M=M_('0 0 260 180',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H)
    bk=M('<path d="M60 40Q62 10 130 10Q198 10 200 40V120H60Z"/>'); a=lit(bk,34,GR,1); over(g,a)
    for cx,cy in ((95,48),(130,40),(165,48),(112,80),(148,80)): d=np.hypot(x-cx,y-cy); g[...,:3]*=(1-.55*np.exp(-(d/5)**2))[...,None]
    st=M('<path d="M66 106Q130 92 194 106V140H66Z"/>'); drop(g,st,0,-4,7,.3); over(g,lit(st,17,GR,1.1)); fr=M('<path d="M64 132H196V156Q130 164 64 156Z"/>'); over(g,lit(fr,13,GR,.9))
    for s in (1,-1): m=M(f'<path transform="translate({0 if s>0 else 260} 0) scale({s} 1)" d="M36 82Q38 64 56 66Q72 68 72 86V158H42Q36 130 36 82Z"/>'); drop(g,m,0,4,8,.35); over(g,lit(m,17,GR,1.1))
    over(g,lit(M('<path d="M52 158H64L60 176H52ZM196 158H208V176H200Z"/>'),5,WD,1)); m=M('<path d="M92 96Q112 84 130 96Q148 84 168 96L174 124Q150 112 130 124Q110 112 86 124Z"/>'); drop(g,m,1,6,7,.45); over(g,lit(m,8,PG,1)); ln=M('<path d="M98 102Q112 94 124 102M96 109Q112 101 124 109M136 102Q150 94 162 102M136 109Q150 101 164 109"/>',1.6); g[...,:3]*=(1-.5*ln)[...,None]; save(g,O+'aaram.webp',(520,360),84)
    g=blank(W,H) # a pop-up story book: a boat on waves
    cv=M('<path d="M16 124Q74 104 130 128Q186 104 244 124V170Q186 150 130 172Q74 150 16 170Z"/>'); drop(g,cv,2,7,9,.4); over(g,lit(cv,8,RD,1)); pg=M('<path d="M24 118Q76 98 130 122Q184 98 236 118V160Q184 142 130 164Q76 142 24 160Z"/>'); over(g,lit(pg,12,PG,1)); 
    for k,(yy,cl) in enumerate(((104,K('#0a3a5a','#2a78a8','#5ab0d8','#c0ecff')),(114,K('#083048','#1a5f8a','#3a96c4','#a4dcf4')))): m=M('<path d="'+f'M50 {yy+26}V{yy}'+''.join(f'Q{60+i*20+k*4} {yy-12} {70+i*20} {yy}' for i in range(7))+f'V{yy+26}Q130 {yy+44} 50 {yy+26}Z"/>'); drop(g,m,1,4,5,.35); over(g,lit(m,8,cl,1))if k else over(g,lit(m,8,cl,1))
    m=M('<path d="M82 84H178Q168 108 148 108H110Q92 108 82 84Z"/>'); drop(g,m,2,5,5,.35); over(g,lit(m,10,WD,1)); over(g,lit(M('<path d="M128 16H132V86H128Z"/>'),4,WD,1)); m=M('<path d="M136 18Q176 48 172 76H136ZM124 26Q96 52 98 76H124Z"/>'); drop(g,m,2,5,5,.3); over(g,lit(m,12,PG,1)); m=M('<path d="M60 124V112'+''.join(f'Q{70+i*20} 100 {80+i*20} 112' for i in range(6))+'V124Q130 150 60 124Z"/>'); drop(g,m,0,-2,4,.25); over(g,lit(m,8,K('#0a4a6a','#3a96c4','#8ad4f0','#e4faff'),1)); save(g,O+'kahani.webp',(520,360),84)
    g=blank(W,H) # two books changing hands
    for T,cl in (('rotate(-13 90 90) translate(24 14)',RD),('rotate(12 170 90) translate(112 26)',K('#04243a','#1a5f8a','#4aa0cc','#c4ecff','#fff'))):
        m=M(f'<g transform="{T}"><path d="M0 0H104V132H0Z"/></g>'); drop(g,m,3,9,10,.42); over(g,lit(M(f'<g transform="{T}"><path d="M4 6H110V138H4Z"/></g>'),6,PG,1)); a=lit(m,8,cl,1,sp=.15); over(g,a); over(g,lit(M(f'<g transform="{T}"><path d="M22 24H86V62H22Z"/></g>'),4,PG,.6,sp=0)); ln=M(f'<g transform="{T}"><path d="M32 36H76M38 48H70"/></g>',3.4); g[...,:3]=g[...,:3]*(1-.8*ln[...,None])+hexc('#17402f')*.8*ln[...,None]; over(g,metal(M(f'<g transform="{T}"><path d="M9 0H13V132H9Z"/></g>'),3)); over(g,lit(M(f'<g transform="{T} translate(54 96)"><path d="M0 18Q-22 2 -16 -9Q-8 -18 0 -7Q8 -18 16 -9Q22 2 0 18Z"/></g>'),7,BR,1,sp=.4))
    save(g,O+'adla-badli.webp',(520,360),84)
def ullu():
    for n in (0,1):
        W,H=780,840; M=M_('0 0 260 280',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H)
        over(g,lit(M('<path d="M0 238Q130 226 260 240V262Q130 250 0 262Z"/>'),12,WD,1)); bd=M('<path d="M54 60Q40 18 72 38Q130 8 188 38Q220 18 206 60Q226 120 212 186Q192 250 130 250T48 186Q34 120 54 60Z"/>'); a=lit(bd,56,OW,1,sp=.05); a[...,:3]*=(1+.08*grain(W,H,5,(9,3)))[...,None]; over(g,a)
        be=M('<path d="M130 118Q184 120 180 182Q168 240 130 240T80 182Q76 120 130 118Z"/>'); over(g,lit(be,34,K('#8a5a2a','#e0b47a','#fbe6c0','#fffaf0'),.8,sp=0)); fe=M(''.join(f'<path d="M{100+i*20+(j%2)*10-6} {150+j*18}Q{106+i*20+(j%2)*10-6} {162+j*18} {112+i*20+(j%2)*10-6} {150+j*18}"/>' for j in range(5) for i in range(3+(j%2==0))),2.6)*be; g[...,:3]*=(1-.5*fe)[...,None]
        for s in (1,-1): m=M(f'<path transform="translate({0 if s>0 else 260} 0) scale({s} 1)" d="M50 104Q24 150 44 206Q56 224 72 212Q84 160 72 112Z"/>'); drop(g,m,2,5,7,.35); over(g,lit(m,20,OW,1.1,sp=.05))
        for cx in (94,166):
            m=M(f'<circle cx="{cx}" cy="84" r="37"/>'); drop(g,m,0,4,6,.35); over(g,lit(m,22,PG,.8,sp=0))
            if n: over(g,lit(M(f'<circle cx="{cx}" cy="84" r="26"/>'),14,OW,1,sp=0)); ln=M(f'<path d="M{cx-20} 88Q{cx} 104 {cx+20} 88"/>',4); g[...,:3]*=(1-.85*ln)[...,None]
            else: over(g,lit(M(f'<circle cx="{cx}" cy="84" r="25"/>'),13,BR,1,sp=.1)); over(g,lit(M(f'<circle cx="{cx}" cy="84" r="16"/>'),9,EB,1,sp=.3)); over(g,np.dstack([np.ones((H,W,3)),M(f'<circle cx="{cx-6}" cy="77" r="5"/>')]))
        m=M('<path d="M118 98Q130 90 142 98L130 122Z"/>'); drop(g,m,0,4,4,.4); over(g,lit(m,9,BR,1,sp=.4)); over(g,lit(M('<path d="M96 246V234M106 248V234M116 246V234M144 246V234M154 248V234M164 246V234" />',7),4,BR,1)); save(g,O+f'ullu{n}.webp',(520,560),84)
def naav():
    W,H=540,390; M=M_('0 0 180 130',W,H)
    for i,cl in enumerate((RD,K('#5a3a04','#c89018','#ffd04a','#fff0b4','#fff'),K('#0a3a5a','#2a86b8','#7ac8ec','#dcf6ff','#fff'),K('#0e3a22','#3a8a58','#7accc0','#d8fff0','#fff'))):
        g=blank(W,H); b=M('<path d="M90 8L128 76H52Z"/>'); over(g,lit(b,14,cl,.9,sp=.05)); g[...,:3]*=(1-.3*M('<path d="M90 8L128 76H90Z"/>'))[...,None]; m=M('<path d="M6 58L90 82L174 58L146 118H34Z"/>'); drop(g,m,0,-3,6,.3); a=lit(m,8,cl,1,sp=.08); over(g,a); g[...,:3]*=(1-.22*M('<path d="M90 82L174 58L146 118H90Z"/>'))[...,None]; save(g,O+f'naav{i}.webp',(360,260),84)
    W,H=600,600; M=M_('0 0 200 200',W,H); g=blank(W,H); over(g,lit(M('<path d="M100 60V170Q100 186 86 186T72 172" />',6),4,WD,1)); m=M('<path d="M8 100Q14 18 100 12Q186 18 192 100Q178 84 161 98Q146 84 130 98Q115 84 100 98Q85 84 70 98Q54 84 39 98Q22 84 8 100Z"/>'); drop(g,m,0,6,6,.3); a=lit(m,60,RD,1,sp=.3); over(g,a); rb=M('<path d="M100 12Q42 40 39 98M100 12Q74 44 70 98M100 12Q126 44 130 98M100 12Q158 40 161 98"/>',2); g[...,:3]*=(1-.35*rb)[...,None]; save(g,O+'chhatri.webp',(400,400),84)
if __name__=='__main__': {'ped':ped,'cheez':cheez,'ullu':ullu,'naav':naav}[sys.argv[1]]()
