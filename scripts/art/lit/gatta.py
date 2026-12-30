from kit import *
CD=K('#5a3818','#b88a54','#e4bc88','#f8dcb4','#fff4e2'); CD2=K('#3e2410','#8a6034','#b8895a','#d8ac7c','#f0d4b0'); NV=K('#04081c','#1b2a52','#3a5490','#9ab4e8','#f0f6ff'); CO=K('#4a0c04','#a82a18','#dd4a35','#ff9a86','#fff0ec'); BU=K('#5a3a04','#d09a28','#ffc857','#ffeab0','#fff'); MI=K('#0c3a34','#3a8a7c','#7cc6b8','#ccf4ea','#fff'); IV=K('#9a8a6a','#ece2cc','#fffaf0','#fff'); STL=K('#141c24','#54626e','#a4b2be','#ecf2f8','#fff'); BR=K('#3a2204','#a8741a','#f0bc4a','#fff0b8','#fff'); EB=K('#040506','#16191e','#3a4048','#a8b2bc','#fff')
def cut(g,m,R=4,cl=CD,W=0,sh=(2,5,5,.32)):
    drop(g,m,*sh); a=lit(m,R,cl,1,sp=0); H_,W_=m.shape; a[...,:3]*=(1+.035*grain(W_,H_,3,(1,12)))[...,None]; over(g,a)
def model():
    W,H=900,300; M=M_('0 0 300 100',W,H)
    for i in range(3): # one storey of a card model: a slab, walls, windows, tiny people
        g=blank(W,H); inn=M('<path d="M22 14H278V84H22Z"/>'); a=lit(inn,4,K('#2a1808','#5a3a1c','#7a5430','#a87c50'),1,sp=0); over(g,a)
        PL=[[(22,44),(92,30),(166,30),(234,44)],[(22,30),(74,54),(150,26),(214,64)],[(22,62),(110,22),(156,22),(204,74)]][i]
        for px,pw in PL: cut(g,M(f'<path d="M{px} 10H{px+pw}V86H{px}Z"/>'))
        for px,pw in PL:
            if pw>50: w=M(f'<path d="M{px+pw/2-14} 26H{px+pw/2+14}V60H{px+pw/2-14}Z"/>'); g[...,:3]*=(1-.8*blur(w,.8))[...,None]; over(g,lit(M(f'<path d="M{px+pw/2-14} 26V60M{px+pw/2} 26V60M{px+pw/2+14} 26V60M{px+pw/2-14} 43H{px+pw/2+14}M{px+pw/2-14} 26H{px+pw/2+14}M{px+pw/2-14} 60H{px+pw/2+14}"/>',2.4),2,CD,1))
        for px in ((78,142),(140,204),(98,146))[i]: over(g,lit(M(f'<circle cx="{px}" cy="50" r="5"/><path d="M{px-6} 84V64Q{px} 54 {px+6} 64V84Z"/>'),4,IV,1))
        rl=M('<path d="M22 66H278M22 74H278"/>',1.6); 
        cut(g,M('<path d="M6 84H294V96H6Z"/>'),4,CD); e=M('<path d="M6 90H294" stroke-dasharray="2 3"/>',4); g[...,:3]*=(1-.35*e)[...,None]; save(g,O+f'manzil{i}.webp',(600,200),84)
    W,H=900,360; M=M_('0 0 300 120',W,H); g=blank(W,H) # the terrace
    for xx in (40,96,150,204,260): cut(g,M(f'<path d="M{xx-2} 70H{xx+2}V108H{xx-2}Z"/>'),2)
    cut(g,M('<path d="M20 78H280V84H20Z"/>'),2); cut(g,M('<path d="M6 104H294V116H6Z"/>')); 
    for cx,h in ((62,56),(240,44)): m=M(f'<path d="M{cx-3} 104V{h+22}H{cx+3}V104Z"/>'); cut(g,m,2,CD2); over(g,lit(M(f'<circle cx="{cx}" cy="{h+12}" r="19"/><circle cx="{cx-14}" cy="{h+22}" r="12"/><circle cx="{cx+14}" cy="{h+22}" r="12"/>'),12,MI,1,.08))
    save(g,O+'chhat.webp',(600,240),84)
    W,H=780,600; M=M_('0 0 260 200',W,H); g=blank(W,H) # the cap
    m=M('<path d="M66 92V142Q130 178 194 142V92Z"/>'); over(g,lit(m,30,NV,1,sp=.1)); bd=M('<path d="M130 26L252 80L130 136L8 80Z"/>'); drop(g,bd,0,8,8,.4); over(g,lit(bd,8,NV,1.1,sp=.15)); over(g,lit(M('<path d="M130 80L212 98Q222 100 222 110V136" />',4),3,BU,1)); m=M('<path d="M214 134H230L236 178Q222 186 208 178Z"/>'); drop(g,m,1,4,4,.3); over(g,lit(m,7,BU,1)); ln=M('<path d="M215 146L212 178M222 146V180M229 146L232 178"/>',1.4); g[...,:3]*=(1-.35*ln)[...,None]; over(g,lit(M('<circle cx="130" cy="80" r="6"/>'),6,BU,1,sp=.5)); save(g,O+'topi.webp',(520,400),84)
def khana():
    W,H=780,540; M=M_('0 0 260 180',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; PS=K('#5a2c08','#c07828','#f0b858','#ffe4a4','#fff8e0')
    pl=M('<ellipse cx="104" cy="144" rx="98" ry="28"/>'); drop(g,pl,2,7,8,.32); over(g,lit(pl,15,MI,1,sp=.4)); 
    for cx,cy,s,a in ((66,112,1,-7),(134,114,1,8),(100,96,1.080,0)): m=M(f'<path transform="translate({cx} {cy}) rotate({a}) scale({s})" d="M0 -50Q8 -50 14 -38L46 18Q50 30 34 34Q0 42 -34 34Q-50 30 -46 18L-14 -38Q-8 -50 0 -50Z"/>'); drop(g,m,2,5,6,.38); over(g,lit(m,28,PS,1.1,.07,cx,sp=.2)); cr=M(f'<path transform="translate({cx} {cy}) rotate({a}) scale({s})" d="M-38 26Q0 36 38 26M-6 -40L-30 14"/>',2); g[...,:3]*=(1-.25*cr)[...,None]
    gl=M('<path d="M196 34L204 156Q222 164 240 156L248 34Z"/>'); over(g,np.dstack([np.ones((H,W,3))*hexc('#e4f4f0'),gl*.4])); li=M('<path d="M198 62L204 152Q222 160 240 152L246 62Z"/>'); over(g,lit(li,18,K('#8a9a20','#d8e070','#f4f8b0','#fffff0'),.8,sp=.2)); 
    r=np.random.default_rng(5); over(g,lit(M(''.join(f'<circle cx="{r.uniform(206,238):.0f}" cy="{r.uniform(70,148):.0f}" r="{r.uniform(1.4,3):.1f}"/>' for _ in range(22))),3,IV,1,sp=.6)); m=M('<circle cx="246" cy="42" r="17"/>'); drop(g,m,1,3,4,.3); over(g,lit(m,6,K('#1a4a08','#4a9a20','#a0d850','#f0ffc0'),1)); over(g,lit(M('<circle cx="246" cy="42" r="13"/>'),4,K('#8ab030','#d8f080','#f8ffd0','#fff'),.8)); sp=M('<path d="M246 30V54M234 42H258M238 34L254 50M254 34L238 50"/>',1.4); g[...,:3]*=(1-.2*sp)[...,None]; over(g,np.dstack([np.ones((H,W,3)),M('<path d="M196 34L204 156Q222 164 240 156L248 34"/>',2.4)*.85])); over(g,lit(M('<path d="M216 140L208 12H214L222 140Z"/>'),4,CO,1)); save(g,O+'samosa.webp',(520,360),84)
    g=blank(W,H) # paper caps, ready to throw
    for cx,cy,s,cl in ((74,112,.86,BU),(188,110,.86,MI),(130,74,1.1,CO)): T=f'translate({cx} {cy}) scale({s})'; m=M(f'<g transform="{T}"><path d="M-34 0V32Q0 50 34 32V0Z"/></g>'); drop(g,m,2,6,7,.35); over(g,lit(m,17,cl,1,sp=.05)); m=M(f'<g transform="{T}"><path d="M0 -36L70 -4L0 28L-70 -4Z"/></g>'); drop(g,m,0,6,6,.35); over(g,lit(m,5,cl,1.1,sp=.05)); f=M(f'<g transform="{T}"><path d="M-70 -4H70M0 -36V28"/></g>',1.6); g[...,:3]*=(1-.2*f)[...,None]; over(g,lit(M(f'<g transform="{T}"><path d="M0 -4L46 6V40" /></g>',3),2,IV,1)); over(g,lit(M(f'<g transform="{T}"><path d="M40 38H52L56 62H36Z"/></g>'),4,IV,1))
    save(g,O+'kaagaz-topi.webp',(520,360),84)
    g=blank(W,H) # biryani under its lid
    c,_,_=revolve([78,84,104,140,166,172],[74,78,86,84,56,48],122,W,H,K('#3a1404','#a04a18','#e08848','#ffd0a0','#fff0e0'),3.,1.05,sm_=14); drop(g,c[...,3],2,8,9,.35); over(g,c); ri=M('<path d="M50 82Q60 40 122 38Q184 40 194 82Z"/>'); a=lit(ri,24,K('#8a5a10','#f0c860','#fff0c0','#fffdf0'),1,sp=0); over(g,a); r=np.random.default_rng(8)
    for k in range(230): px,py=r.uniform(56,188),r.uniform(42,82); inside=((px-122)/70)**2+((py-84)/44)**2<1; inside and over(g,lit(M(f'<path transform="translate({px:.0f} {py:.0f}) rotate({r.uniform(0,180):.0f})" d="M-6 0Q0 -2.600 6 0Q0 2.600 -6 0Z"/>'),2,[IV,BU,IV,K('#8a3a04','#e88020','#ffb858','#ffe4b8')][k%4],1)) if inside and k<90 else None
    for px,py in ((92,58),(140,50),(158,68)): over(g,lit(M(f'<path d="M{px} {py}q10 -12 18 0q-8 10 -18 0Z"/>'),4,K('#0a3a10','#2a8a30','#7ad070','#e0ffd8'),1))
    over(g,lit(M('<ellipse cx="122" cy="82" rx="75" ry="7"/>'),4,K('#3a1404','#a04a18','#e08848','#ffd0a0'),1)) if 0 else None
    m=M('<path d="M206 154Q200 92 222 62Q246 92 240 154Z"/>'); drop(g,m,2,5,6,.35); over(g,lit(m,17,K('#a87a3a','#f4dca0','#fffae4','#fff'),1,.05,sp=.2)); over(g,lit(M('<path d="M220 152H226V178H220Z"/>'),3,CD,1)); 
    for px,py in ((216,92),(230,108),(214,124),(228,138)): over(g,lit(M(f'<ellipse cx="{px}" cy="{py}" rx="3" ry="2"/>'),2,K('#1a4a08','#5aa030','#b0e080'),1))
    save(g,O+'biryani.webp',(520,360),84)
def auzaar():
    W=H=420; M=M_('0 0 140 140',W,H); g=blank(W,H); m=np.clip(M('<path d="M14 10L128 124H14Z"/>')-M('<path d="M36 64L74 102H36Z"/>'),0,1); drop(g,m,2,5,5,.3); a=lit(m,6,MI,1,sp=.4); a[...,3]*=.88; over(g,a); tk=M(''.join(f'<path d="M14 {20+i*9}h{8 if i%2 else 13}"/>' for i in range(11)),1.8); g[...,:3]*=(1-.6*tk)[...,None]; save(g,O+'guniya.webp',(280,280),84)
    g=blank(W,H); m=M('<path d="M44 50Q44 40 54 40H86Q96 40 96 50V126Q96 134 88 134H52Q44 134 44 126Z"/>'); drop(g,m,2,5,6,.3); over(g,lit(m,22,IV,1.1,sp=.5)); over(g,lit(M('<path d="M44 68H96V108H44Z"/>'),9,CO,1,sp=.2)); over(g,lit(M('<path d="M56 40L64 10H76L84 40Z"/>'),9,CO,1.1,sp=.5)); over(g,lit(M('<path d="M66 12L70 2L74 12Z"/>'),3,IV,1)); save(g,O+'gond.webp',(280,280),84)
    g=blank(W,H); T='transform="rotate(45 70 70)"'; m=M(f'<path {T} d="M58 28H82V132Q70 140 58 132Z"/>'); drop(g,m,2,5,6,.3); over(g,lit(m,11,BU,1.1,sp=.4)); over(g,metal(M(f'<path {T} d="M61 28V2L79 -10V28Z"/>'),5,STL)); over(g,lit(M(f'<path {T} d="M64 58H76V84H64Z"/>'),5,EB,1)); save(g,O+'cutter.webp',(280,280),84)
    g=blank(W,H); 
    for a,cl in ((-14,CD),(12,NV)): T=f'transform="rotate({a} 70 80)"'; m=M(f'<path {T} d="M58 14H82V130H58Z"/>'); drop(g,m,2,5,6,.3); over(g,lit(m,11,cl,1.1,sp=.2)); over(g,lit(M(f'<ellipse {T} cx="70" cy="14" rx="12" ry="5"/>'),4,IV,1)); over(g,lit(M(f'<path {T} d="M58 40H82V46H58Z"/>'),3,CO,1))
    save(g,O+'naksha.webp',(280,280),84)
    W,H=300,480; M=M_('0 0 100 160',W,H); g=blank(W,H) # a pair of dividers that walks
    for s in (1,-1): m=M(f'<path transform="translate({0 if s>0 else 100} 0) scale({s} 1)" d="M46 24L54 28L26 128L18 156L20 126Z"/>'); drop(g,m,1,4,4,.3); over(g,metal(m,5,BR))
    over(g,metal(M('<circle cx="50" cy="26" r="13"/>'),10,BR)); over(g,metal(M('<path d="M46 0H54V14H46Z"/>'),4,BR)); over(g,lit(M('<circle cx="50" cy="26" r="5"/>'),4,CO,1,sp=.5)); save(g,O+'parkaar.webp',(200,320),84)
if __name__=='__main__': {'model':model,'khana':khana,'auzaar':auzaar}[sys.argv[1]]()
