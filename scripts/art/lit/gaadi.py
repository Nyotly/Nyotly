from kit import *
TE=K('#02201f','#07565a','#1a8a8e','#7ad4d2','#e4fffc'); YE=K('#5a3a00','#d89a08','#ffc629','#ffe99a','#fffbe8'); BR=K('#3a0c04','#a83418','#e8562a','#ffa482','#fff0ea'); IV=K('#8a8a7a','#e0e2d4','#fbfcf4','#fff'); EB=K('#040506','#16191e','#3a4048','#a8b2bc','#fff'); STL=K('#141c24','#54626e','#a4b2be','#ecf2f8','#fff'); GD=K('#3a2204','#a8741a','#f0bc4a','#fff0b8','#fff'); GL=K('#0a2a3a','#2a6a84','#7ac0d4','#dcf6ff','#fff'); GN=K('#06300e','#1f7a3a','#4ab868','#b8f0c0','#f4fff4'); PK=K('#4a0828','#b02a6a','#f06aa0','#ffc0dc','#fff')
def truck():
    W,H=1140,1140; M=M_('0 0 380 380',W,H); g=blank(W,H); L=lambda p,R,cl,k=1,sp=.2,st=0,d=None:(drop(g,(m:=M(p,st)),*(d or (1,4,5,.3))),over(g,lit(m,R,cl,k,sp=sp)))
    for x in (40,284): L(f'<path d="M{x} 296H{x+56}V360Q{x+56} 368 {x+48} 368H{x+8}Q{x} 368 {x} 360Z"/>',12,EB)
    L('<path d="M46 110H334Q342 110 342 118V300H38V118Q38 110 46 110Z"/>',20,TE,1.1); L('<path d="M30 40Q190 6 350 40V108H30Z"/>',16,YE,1.1); L('<path d="M42 50Q190 20 338 50V96H42Z"/>',6,BR,1)
    for i,x in enumerate(range(66,330,31)): L(f'<circle cx="{x}" cy="{70-6*np.sin((x-46)/288*3.14):.0f}" r="10"/>',9,[IV,YE,GN,PK][i%4],1,.5)
    for x in range(44,342,22): L(f'<path d="M{x} 104H{x+18}L{x+9} 124Z"/>',5,[BR,IV,GN][x//22%3],1)
    L('<path d="M58 134H322L332 214H48Z"/>',9,EB,1); L('<path d="M66 142H186V206H57Z"/>',14,GL,1,.5); L('<path d="M194 142H314L323 206H194Z"/>',14,GL,1,.5); over(g,np.dstack([np.ones((H,W,3)),M('<path d="M84 142L64 190L70 200L108 142ZM210 142L200 180L204 192L232 142Z"/>')*.45]))
    r=''.join(f'<path d="M{x} {142}q-3 14 0 24"/>' for x in range(74,312,17)); over(g,lit(M(r,2.4),2,EB,1)); [over(g,lit(M(f'<circle cx="{x}" cy="170" r="5"/>'),5,[BR,YE,GN,PK,IV][(x//17)%5],1,sp=.4)) for x in range(74,312,17)]
    L('<path d="M96 226H284V282H96Z"/>',8,YE,1); [over(g,metal(M(f'<path d="M106 {y}H274" />',6),4,STL)) for y in (238,251,264,276)]
    for x in (66,314): L(f'<circle cx="{x}" cy="252" r="24"/>',14,STL,1,.4); L(f'<circle cx="{x}" cy="252" r="17"/>',16,K('#c8941a','#ffe07a','#fff8d0','#fff'),1,.7); L(f'<path d="M{x-14} 218H{x+14}V226H{x-14}Z"/>',5,BR,1,.6)
    L('<path d="M26 296H354Q360 296 360 304V326Q360 334 354 334H26Q20 334 20 326V304Q20 296 26 296Z"/>',14,YE,1.1); st=M(''.join(f'<path d="M{x} 296H{x+20}L{x+4} 334H{x-16}Z"/>' for x in range(38,350,44)))*M('<path d="M22 298H358V332H22Z"/>'); g[...,:3]*=(1-.86*st)[...,None]; L('<path d="M138 304H242V328H138Z"/>',5,IV,1)
    for s in (1,-1): T=f'transform="translate({0 if s>0 else 380} 0) scale({s} 1)"'; over(g,metal(M(f'<path {T} d="M46 150H18V170" />',5),4,STL)); L(f'<path {T} d="M8 168H28V208H8Z"/>',7,STL,1,.5); over(g,lit(M(f'<path {T} d="M36 338V356" />',3),3,EB,1)); L(f'<path {T} d="M28 354H44L48 372H24Z"/>',5,[BR,PK][s>0],1)
    save(g,O+'truck-aage.webp',(760,760),82)
    W,H=1140,660; M=M_('0 0 380 220',W,H); g=blank(W,H); L=lambda p,R,cl,k=1,sp=.2,st=0:(drop(g,(m:=M(p,st)),1,4,5,.3),over(g,lit(m,R,cl,k,sp=sp)))
    L('<path d="M14 40H254V166H14Z"/>',13,TE,1.1); L('<path d="M14 28H254V48H14Z"/>',8,YE,1.1); L('<path d="M14 148H254V166H14Z"/>',7,BR,1); 
    for x in (30,106,182): L(f'<path d="M{x} 60H{x+58}V138H{x}Z"/>',6,IV,1); L(f'<path d="M{x+29} 70L{x+51} 99L{x+29} 128L{x+7} 99Z"/>',8,[YE,BR,YE][x//76],1); L(f'<circle cx="{x+29}" cy="99" r="8"/>',7,TE,1,.4)
    L('<path d="M262 166V64Q262 48 280 48H322Q334 48 340 62L356 104Q366 106 366 118V166Z"/>',20,YE,1.1,.35); L('<path d="M290 62H320Q328 62 331 70L343 104H290Z"/>',10,GL,1,.5); L('<path d="M256 34Q300 22 336 42L330 52H262Z"/>',8,BR,1); L('<path d="M352 126H370V140H352Z"/>',6,K('#c8941a','#ffe07a','#fff8d0','#fff'),1,.6); L('<path d="M10 164H372V176H10Z"/>',5,EB,1)
    for x in (56,98,304): L(f'<circle cx="{x}" cy="182" r="26"/>',11,EB,1,.3); over(g,metal(M(f'<circle cx="{x}" cy="182" r="13"/>'),10,STL)); L(f'<circle cx="{x}" cy="182" r="5"/>',5,BR,1,.5)
    save(g,O+'truck.webp',(760,440),82)
def cheez():
    W,H=780,540; M=M_('0 0 260 180',W,H)
    def N(): 
        g=blank(W,H); return g,(lambda p,R,cl,k=1,sp=.2,st=0,mt=0:(drop(g,(m:=M(p,st)),2,5,6,.34),over(g,metal(m,R,cl) if mt else lit(m,R,cl,k,sp=sp))))
    g,L=N(); L('<path d="M62 62Q62 22 96 22T130 62" />',4,TE,1,.2,7); L('<path d="M34 56H158L164 170H28Z"/>',13,YE,1.1); L('<path d="M66 88H126V130H66Z"/>',5,TE,1); L('<path d="M96 94L103 106L117 108L107 117L110 126L96 119L82 126L85 117L75 108L89 106Z"/>',5,IV,1); L('<ellipse cx="204" cy="152" rx="52" ry="20"/>',12,IV,1,.4); 
    for cx,cy in ((186,134),(222,138),(204,120)): over(g,lit(M(f'<path d="M{cx} {cy}m-15 0a15 10 0 1 1 30 0a15 10 0 1 1 -30 0M{cx-8} {cy}a8 5 0 1 1 16 0a4 3 0 1 1 -8 0" />',5),4,K('#6a2000','#d86a08','#ffa22a','#ffdf9a','#fff'),1,sp=.6))
    save(g,O+'thaila.webp',(520,360),84)
    g,L=N(); L('<path d="M20 150H240V168H20Z"/>',8,EB,1); L('<path d="M96 44H206Q220 44 220 58V138Q220 150 206 150H96Z"/>',34,TE,1.1,.4); f=M(''.join(f'<path d="M{x} 52V142"/>' for x in range(108,216,11)),2.6); g[...,:3]*=(1-.4*f)[...,None]; L('<path d="M118 26H172V50H118Z"/>',8,YE,1.1,.3); L('<path d="M212 58Q242 60 242 97T212 136Z"/>',16,TE,1.1,.4); L('<circle cx="66" cy="98" r="44"/>',34,YE,1.1,.4); L('<path d="M44 20H80V64H44Z"/>',12,YE,1.1,.3); L('<path d="M38 12H86V26H38Z"/>',6,STL,1,.3,0,1); L('<circle cx="66" cy="98" r="22"/>',14,STL,1,.3,0,1); L('<circle cx="66" cy="98" r="9"/>',8,BR,1,.5); L('<path d="M8 84H28V112H8Z"/>',7,STL,1,.3,0,1); save(g,O+'motor.webp',(520,360),84)
    g,L=N(); L('<ellipse cx="96" cy="128" rx="90" ry="40"/>',18,STL,1,.3,0,1); L('<ellipse cx="96" cy="124" rx="74" ry="29"/>',5,STL,1,.3,0,1)
    for cx,cy,cl in ((58,112,K('#5a2c04','#c07810','#f0b83a','#fff0b0')),(98,104,GN),(136,114,BR)): L(f'<path d="M{cx-19} {cy-8}Q{cx-16} {cy+14} {cx} {cy+14}T{cx+19} {cy-8}Z"/>',10,STL,1,.3,0,1); L(f'<ellipse cx="{cx}" cy="{cy-8}" rx="18" ry="6"/>',5,cl,1,.3)
    for cx,cy in ((82,140),(112,138)): L(f'<ellipse cx="{cx}" cy="{cy}" rx="26" ry="11"/>',8,K('#6a3a0c','#c08436','#f0c878','#fff0c4'),1)
    L('<path transform="rotate(9 214 96)" d="M180 40H246V152H180Z"/>',7,EB,1,.4); T='transform="rotate(9 214 96)"'; over(g,lit(M(f'<path {T} d="M187 48H239V68H187Z"/>'),4,K('#4a6a4a','#a0c090','#d8f0c0','#f8fff0'),1)); 
    for i in range(12): over(g,lit(M(f'<rect {T} x="{187+(i%3)*18.5}" y="{76+(i//3)*18}" width="14" height="13" rx="3"/>'),4,BR if i==11 else YE if i in(2,5,8) else IV,1,sp=.2))
    save(g,O+'khaana-hisaab.webp',(520,360),84)
    g,L=N(); L('<path d="M82 24Q40 20 46 52Q54 86 98 88M178 24Q220 20 214 52Q206 86 162 88" />',5,GD,1,.3,9,1); L('<path d="M80 14H180Q184 78 154 100Q142 108 142 126H118Q118 108 106 100Q76 78 80 14Z"/>',36,GD,1,.3,0,1); L('<path d="M98 124H162V138H98Z"/>',6,GD,1,.3,0,1); L('<path d="M84 138H176V170H84Z"/>',8,TE,1.1,.3); L('<path d="M130 32L138 50L158 52L143 65L148 84L130 74L112 84L117 65L102 52L122 50Z"/>',7,YE,1,.4); save(g,O+'inaam.webp',(520,360),84)
if __name__=='__main__': {'truck':truck,'cheez':cheez}[sys.argv[1]]()
