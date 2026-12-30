from kit import *
CB=K('#040c3a','#1d3fd2','#4a6cf4','#a8bcff','#f0f4ff'); CO=K('#4a1002','#c03414','#f9502f','#ff9a80','#fff0ec'); YE=K('#5a3a00','#d8940a','#ffc02b','#ffe89a','#fffbe8'); MI=K('#063a30','#2aa888','#7df0cf','#d0fff0','#fff'); IV=K('#8a94b4','#dfe6f8','#fbfcff','#fff'); STL=K('#141c24','#54626e','#a4b2be','#ecf2f8','#fff'); WD=K('#3a1c08','#a8683a','#e0a868','#ffe0b4','#fff8ec'); EB=K('#040506','#16191e','#3a4048','#a8b2bc','#fff')
def paper(m,cl,W,H,sd=3): a=lit(m,5,cl,.9,sp=0); a[...,:3]*=(1+.03*grain(W,H,sd,(1.4,1.4)))[...,None]; return a
def haath():
    W,H=480,900; M=M_('0 0 160 300',W,H); HD='<path d="M50 176Q24 150 14 124Q12 110 24 110Q34 112 46 130L40 52Q40 38 50 38T62 50L66 104L68 30Q69 16 80 16T91 30L90 104L98 40Q101 28 111 30T120 46L112 112L126 72Q132 62 141 66T146 82L126 146Q120 168 110 178V210H50Z"/>'
    for i,(cl,sl) in enumerate(((CO,CB),(YE,CO),(MI,YE),(CB,MI))):
        g=blank(W,H); sv=M('<path d="M38 204H122L130 300H30Z"/>'); m=M(HD); drop(g,m,3,7,8,.35); over(g,paper(m,cl,W,H,i)); drop(g,sv,1,-3,5,.25); over(g,paper(sv,sl,W,H,i+4)); over(g,paper(M('<path d="M34 200H126V218H34Z"/>'),IV,W,H)); ln=M('<path d="M66 150Q84 138 104 150M60 130Q54 142 58 160"/>',2.4); g[...,:3]*=(1-.22*ln)[...,None]; save(g,O+f'haath{i}.webp',(320,600),84)
    W,H=600,780; M=M_('0 0 200 260',W,H)
    for n,p in (('prashn','<path d="M36 82Q32 16 102 14Q170 18 168 82Q166 118 132 136Q118 146 118 172H80Q78 130 104 110Q128 96 126 80Q122 54 100 54Q76 56 76 84Z"/><circle cx="99" cy="216" r="26"/>'),('uttar','<path d="M66 14H134L122 172H78Z"/><circle cx="100" cy="216" r="26"/>')): g=blank(W,H); m=M(p); drop(g,m,4,12,11,.4); over(g,lit(m,30,CO if n=='prashn' else YE,1.1,sp=.5)); save(g,O+n+'.webp',(400,520),84)
def cheez():
    W,H=780,540; M=M_('0 0 260 180',W,H)
    def N(): g=blank(W,H); return g,(lambda p,R,cl,k=1,sp=.2,st=0,mt=0:(drop(g,(m:=M(p,st)),2,5,6,.34),over(g,metal(m,R,cl) if mt else lit(m,R,cl,k,sp=sp))))
    gear=lambda cx,cy,r,n:''.join(f'<path transform="translate({cx} {cy}) rotate({a*360/n})" d="M-{r*.17:.1f} -{r*1.24:.1f}H{r*.17:.1f}L{r*.26:.1f} -{r*.8:.1f}H-{r*.26:.1f}Z"/>' for a in range(n))+f'<path d="M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0"/>'
    g,L=N(); L('<path transform="rotate(-5 84 100)" d="M20 34H70L80 48H156V166H20Z"/>',9,CB,1.1); L('<path transform="rotate(4 96 92)" d="M44 26H150V132H44Z"/>',4,IV,.6,0); ln=M('<path transform="rotate(4 96 92)" d="M58 46H118M58 62H136M58 78H130"/>',3.4); g[...,:3]=g[...,:3]*(1-.4*ln[...,None])+.4*ln[...,None]*hexc('#1d3fd2'); L('<path transform="rotate(-5 84 100)" d="M20 78H156V166H20Z"/>',9,CB,1.1)
    for cx,cy,r,n,cl in ((196,66,34,10,YE),(226,130,24,8,CO),(166,134,20,8,MI)): L(gear(cx,cy,r,n),8,cl,1.1,.4); L(f'<circle cx="{cx}" cy="{cy}" r="{r*.42:.0f}"/>',6,IV,1,.4)
    save(g,O+'paath.webp',(520,360),84)
    g,L=N(); L('<path transform="rotate(-8 130 90)" d="M22 40H150V150H22Z"/>',4,MI,.8,0); L('<path transform="rotate(5 120 96)" d="M60 34H190V148H60Z"/>',4,YE,.8,0); hs=M('<path transform="rotate(5 120 96)" d="M92 148V96L122 70L152 96V148"/>',2.4); g[...,:3]*=(1-.5*hs)[...,None]
    T='transform="rotate(-38 160 100)"'
    for s in (1,-1): L(f'<path {T} d="M{160-s*3} 108Q{160+s*14} 60 {160+s*13} 0Q{160+s*3} 40 {160-s*9} 104Z"/>',6,STL,1,.4,0,1)
    for s in (1,-1): L(f'<path {T} d="M{160+s*4} 106Q{160+s*8} 122 {160+s*20} 126A19 23 0 1 {1 if s>0 else 0} {160+s*4} 146Q{160+s*4} 124 {160-s*5} 110" />',5,CO,1.1,.5,9)
    L(f'<circle {T} cx="160" cy="107" r="5"/>',4,STL,1,.3,0,1); save(g,O+'kainchi.webp',(520,360),84)
    g,L=N(); L('<path d="M66 96Q130 190 196 74" />',2,IV,1,0,3.4)
    for cx,cy,a,cl in ((46,82,24,CO),(214,62,-24,CB)): T=f'transform="rotate({a} {cx} {cy})"'; L(f'<path {T} d="M{cx-32} {cy-40}H{cx+32}V{cy+40}Q{cx} {cy+50} {cx-32} {cy+40}Z"/>',28,cl,1.1,.5); L(f'<ellipse {T} cx="{cx}" cy="{cy-40}" rx="32" ry="10"/>',6,STL,1,.3,0,1); over(g,np.dstack([np.ones((H,W,3))*hexc('#141a30'),M(f'<ellipse {T} cx="{cx}" cy="{cy-40}" rx="26" ry="7"/>')])); [L(f'<path {T} d="M{cx-32} {cy+d}Q{cx} {cy+d+9} {cx+32} {cy+d}" />',2,YE,1,.4,4) for d in (-14,20)]
    save(g,O+'dibba-phone.webp',(520,360),84)
def tukde():
    S=450; M=M_('0 0 150 150',S,S); k=lambda x,y:f'<circle cx="{x}" cy="{y}" r="15"/>'
    for i,(cl,ad,cut) in enumerate(((CO,k(128,75),k(75,118)),(YE,k(75,128),k(32,75)),(MI,k(75,22),k(118,75)),(CB,k(22,75),k(75,32)))): g=blank(S,S); m=np.clip(np.maximum(M('<path d="M26 26H124V124H26Z"/>'),M(ad))-M(cut),0,1); drop(g,m,2,6,6,.32); over(g,lit(m,9,cl,1.1,sp=.35)); save(g,O+f'tukda{i}.webp',(300,300),84)
    W,H=720,840; M=M_('0 0 240 280',W,H); g=blank(W,H); y,x=np.mgrid[0:H,0:W]/3.; rg=np.clip(M('<circle cx="104" cy="104" r="102"/>')-M('<circle cx="104" cy="104" r="86"/>'),0,1); hd=M('<path d="M168 178L182 166L236 246Q238 262 224 268Q214 268 208 260Z"/>'); drop(g,hd,3,8,8,.35); over(g,lit(hd,12,CO,1.1,sp=.5)); drop(g,rg,3,8,9,.35); over(g,metal(rg,9,STL)); save(g,O+'lens.webp',(480,560),84)
if __name__=='__main__': {'haath':haath,'cheez':cheez,'tukde':tukde}[sys.argv[1]]()
