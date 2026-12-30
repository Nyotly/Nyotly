# lit pieces for the teddy bear party, the company Annual Day, the art exhibition, the cultural fest and sports day
from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
HN=K('#4a2404','#b8701c','#e8a848','#ffd890','#fff6dc'); CO=K('#2a1006','#6a3418','#a05a30','#d89868','#fde4cc'); CM=K('#7a6444','#dcc49a','#f8e8c8','#fffaf0','#fff'); GY=K('#2c3240','#707c94','#a4b0c8','#dce4f2','#fff'); PU=K('#1c0a3a','#56309a','#8a5ad0','#c8a8f8','#fff'); TL=K('#042a2e','#0c7078','#20aab0','#90e4e0','#fff'); IN=K('#070a2c','#1c2070','#3a40a8','#9098e8','#fff'); OR=K('#4a1602','#c0480a','#f4801c','#ffbe5c','#fff2c8')
def fur(L,p,R,c,sh=.34): return L(p,R,c,.95,.04,0,.2,sh)
def bada():   # the big bear: one eye missing, a loose thread where it was
    M,g,L=mk(1200,1500,400,500)
    fur(L,'<path d="M200 290Q330 280 350 420L356 520H44L50 420Q70 280 200 290Z"/>',90,HN); fur(L,'<ellipse cx="200" cy="440" rx="92" ry="92"/>',60,CM,.12)
    for x in (72,328): fur(L,f'<circle cx="{x}" cy="78" r="58"/>',50,HN); fur(L,f'<circle cx="{x}" cy="82" r="33"/>',26,CM,.2)
    fur(L,'<path d="M200 34Q356 34 360 186Q360 322 200 326Q40 322 40 186Q44 34 200 34Z"/>',120,HN); fur(L,'<ellipse cx="200" cy="236" rx="86" ry="66"/>',52,CM,.22)
    L('<path d="M164 200Q200 184 236 200Q232 232 200 236Q168 232 164 200Z"/>',17,BK,1.1,.7); L('<path d="M200 236V258Q184 280 160 266M200 258Q216 280 240 266"/>',4,BK,1,.2,6,0,.1,1)
    L('<circle cx="122" cy="160" r="23"/>',18,BK,1.2,.9); L('<path d="M252 146L300 174M300 146L252 174"/>',2,WD,.8,.05,2.5,0,.1,1); L('<path d="M276 160Q296 188 280 204Q268 216 288 232"/>',2,BK,1,.1,2.6,0,.2,2)
    L('<path d="M330 214Q352 196 348 168"/>',2,WD,.8,.05,3,0,0,0)
    for t in range(4): L(f'<path d="M{326+t*6} {212-t*12}L{340+t*5} {218-t*12}"/>',2,WD,.8,.05,3,0,0,0)
    for s in(-1,1): x=200+s*8; L(f'<path d="M{x} 336Q{200+s*70} 292 {200+s*92} 322Q{200+s*98} 366 {x} 344Z"/>',20,BL,1,.2,0,.05)
    L('<circle cx="200" cy="340" r="18"/>',14,BL,1,.2); save(g,O+'bhalu-bada.webp',(800,1000),84)
def chhote():   # four small bears, sitting; their faces and paws alone for peek-a-boo
    CC=[HN,CO,PK,GY]
    for i,c in enumerate(CC):
        M,g,L=mk(780,900,260,300)
        for x,a in((74,16),(186,-16)): fur(L,f'<ellipse transform="rotate({a} {x} 268)" cx="{x}" cy="262" rx="40" ry="32"/>',28,c); L(f'<ellipse cx="{x}" cy="264" rx="20" ry="17"/>',14,CM,1,.05,0,.1)
        fur(L,'<ellipse cx="130" cy="212" rx="66" ry="70"/>',56,c); fur(L,'<ellipse cx="130" cy="222" rx="38" ry="42"/>',30,CM,.16)
        for s in(-1,1): fur(L,f'<path d="M{130+s*48} 166Q{130+s*96} 186 {130+s*92} 226Q{130+s*76} 246 {130+s*62} 228L{130+s*44} 204Z"/>',20,c)
        def face(L,oy=0):
            for x in(58,202): fur(L,f'<circle cx="{x}" cy="{42+oy}" r="29"/>',26,c); fur(L,f'<circle cx="{x}" cy="{44+oy}" r="16"/>',13,CM,.2)
            fur(L,f'<path d="M130 {18+oy}Q216 {18+oy} 218 {94+oy}Q216 {166+oy} 130 {168+oy}Q44 {166+oy} 42 {94+oy}Q44 {18+oy} 130 {18+oy}Z"/>',66,c); fur(L,f'<ellipse cx="130" cy="{120+oy}" rx="44" ry="34"/>',28,CM,.2)
            L(f'<path d="M112 {102+oy}Q130 {94+oy} 148 {102+oy}Q146 {118+oy} 130 {120+oy}Q114 {118+oy} 112 {102+oy}Z"/>',9,BK,1.1,.7); L(f'<path d="M130 {120+oy}V{130+oy}Q122 {142+oy} 110 {135+oy}M130 {130+oy}Q138 {142+oy} 150 {135+oy}"/>',3,BK,1,.2,4,0,.1,1)
            for x in(90,170):
                if i==1 and x==170: L(f'<path d="M160 {74+oy}L180 {90+oy}M180 {74+oy}L160 {90+oy}"/>',2,BK,1,.1,4,0,0,0)
                else: L(f'<circle cx="{x}" cy="{82+oy}" r="11"/>',9,BK,1.2,.9)
            if i==2: 
                for s in(-1,1): L(f'<path d="M188 {24+oy}L{188+s*34} {6+oy}V{44+oy}Z"/>',10,RD,1,.25)
                L(f'<circle cx="188" cy="{25+oy}" r="9"/>',7,RD,1,.3)
            if i==3: L(f'<circle cx="90" cy="{82+oy}" r="25"/><circle cx="170" cy="{82+oy}" r="25"/><path d="M115 {80+oy}Q130 {72+oy} 145 {80+oy}"/>',3,BR,1.1,.5,5,0,.25,3)
        face(L)
        if i==0: L('<path d="M76 158Q130 188 184 158L188 180Q130 208 72 180Z"/>',12,GR,1,.1,0,.14); L('<path d="M160 184L188 178L196 236L170 240Z"/>',8,GR,1,.1,0,.14)
        if i==1: L('<path d="M96 214L128 206L134 236L102 244Z"/>',5,YL,1,.1,0,.1); L('<path d="M96 214L128 206L134 236L102 244Z"/>',2,WD,1,.1,2.4,0,0,0)
        if i==3: 
            for s in(-1,1): L(f'<path d="M130 176L{130+s*34} 162V194Z"/>',10,CR,1,.25)
            L('<circle cx="130" cy="178" r="8"/>',6,CR,1,.3)
        save(g,O+f'bhalu{i}.webp',(416,480),84)
        M,g,L=mk(780,540,260,180); face(L,4); save(g,O+f'munh{i}.webp',(416,288),84)
        M,g,L=mk(330,390,110,130); fur(L,'<path d="M55 6Q102 8 102 62L96 130H14L8 62Q8 8 55 6Z"/>',38,c); L('<ellipse cx="55" cy="60" rx="21" ry="18"/>',12,CM,1,.05,0,.1)
        for x,y in((28,36),(46,26),(66,26),(84,36)): L(f'<circle cx="{x}" cy="{y}" r="8"/>',7,CM,1,.05,0,.1)
        save(g,O+f'panja{i}.webp',(176,208),84)
def shahad():   # honey pot, dipper, a wagon full of bears
    M,g,L=mk(900,960,300,320); over(g,revolve([70,80,95,115,140,170,200,230,255,275,290,300],[80,84,98,113,125,131,132,128,119,108,98,90],150,900,960,CR,3.,1.02,sm_=22)[0]); L('<ellipse cx="150" cy="72" rx="86" ry="17"/>',8,CR,1,.3); L('<path d="M70 72Q150 40 230 72Q232 96 214 100Q208 152 194 150Q182 148 184 108Q160 116 142 108Q142 134 130 134Q118 134 118 106Q96 108 86 98Q64 92 70 72Z"/>',12,HN,1.2,1); L('<path d="M84 176H216V244H84Z"/>',8,IV,1,.08,0,.05); L('<path d="M150 190Q178 190 178 212Q176 234 150 236Q124 234 122 212Q122 190 150 190ZM122 184A12 12 0 1 0 128 200M178 184A12 12 0 1 1 172 200"/>',4,HN,1,.1,0,0,.1,1); save(g,O+'shahad.webp',(480,512),85)
    M,g,L=mk(480,1080,160,360); L('<path d="M74 6Q80 2 86 6L88 220H72Z"/>',8,WD,1,.25,0,.06)
    for k,(y,w) in enumerate(((216,30),(236,42),(256,46),(276,42),(296,30))): L(f'<ellipse cx="80" cy="{y}" rx="{w}" ry="8"/>',8,WD,1,.25,0,.06,.45,4)
    L('<path d="M52 208Q80 196 108 208Q134 236 126 272Q116 308 88 314Q86 356 80 356Q74 356 72 314Q40 306 34 272Q28 236 52 208Z" fill-opacity=".62"/>',22,HN,1.2,1.1,0,0,.1,2); save(g,O+'shahad-dandi.webp',(240,540),85)
    M,g,L=mk(1200,900,400,300)
    for i,x in enumerate((36,140,244)): over(g,load(O+f'bhalu{(i*2+1)%4}.webp',(378,436)),x*3-20,20)
    L('<path d="M20 146H380L366 232H34Z"/>',22,RD,1,.3); L('<path d="M14 140H386V156H14Z"/>',6,RD,1.1,.4); L('<path d="M120 180H280" />',3,IV,1,.1,9,0,0,0)
    for x in(92,308): L(f'<circle cx="{x}" cy="246" r="42"/>',16,BK,1,.4); L(f'<circle cx="{x}" cy="246" r="24"/>',9,IV,1,.2); L(f'<circle cx="{x}" cy="246" r="8"/>',6,RD,1,.4)
    save(g,O+'thela.webp',(720,540),84)
def putli():   # a cloth puppet in pieces, then four small ones, whole
    HB=[(IN,YL,PK),(PK,GR,YL),(YL,IN,RD),(TL,OR,PU)]; SK=K('#4a2208','#a86a34','#dca468','#f8d4a4','#fff0dc')
    def sir(L,i,x,y,z=1):
        a,b,c=HB[i]; T=f'transform="translate({x} {y}) scale({z})"'
        L(f'<path {T} d="M0 -58Q46 -58 46 -8Q44 46 0 62Q-44 46 -46 -8Q-46 -58 0 -58Z"/>',34*z,SK,1,.25)
        if i%2==0:
            L(f'<path {T} d="M-58 -26Q-66 -92 0 -98Q66 -92 58 -26Q30 -46 0 -46Q-30 -46 -58 -26Z"/>',24*z,c,1,.2,0,.06)
            for k in range(3): L(f'<path {T} d="M{-54+k*6} {-34-k*20}Q0 {-70-k*16} {54-k*6} {-52-k*14}"/>',3*z,b,1,.2,5*z,0,.2,2)
            L(f'<path {T} d="M0 -98Q-16 -126 8 -138Q22 -118 8 -96Z"/>',7*z,b,1,.3); L(f'<path {T} d="M-32 22Q-12 8 0 20Q12 8 32 22Q46 12 44 2Q50 34 22 32Q8 32 0 26Q-8 32 -22 32Q-50 34 -44 2Q-46 12 -32 22Z"/>',5*z,BK,1,.3)
        else:
            L(f'<path {T} d="M-52 70Q-72 -92 0 -92Q72 -92 52 70L36 66Q52 -40 0 -58Q-52 -40 -36 66Z"/>',14*z,c,1,.2,0,.06); L(f'<path {T} d="M-46 60Q-62 -82 0 -82Q62 -82 46 60"/>',2*z,b,1,.2,4*z,0,0,0); L(f'<path {T} d="M0 -78V-46"/>',2*z,BR,1,.4,4*z); L(f'<circle {T} cx="0" cy="-38" r="8"/>',6*z,BR,1.1,.5); L(f'<path {T} d="M-12 30Q0 40 12 30Q0 24 -12 30Z"/>',3*z,RD,1,.3)
        for s in(-1,1): L(f'<path {T} d="M{s*20-15} -14Q{s*20} -30 {s*20+15} -14Q{s*20} -2 {s*20-15} -14Z"/>',4*z,IV,1,.1,0,0,.25,2); L(f'<circle {T} cx="{s*20}" cy="-15" r="6.500"/>',5*z,BK,1.1,.6,0,0,0,0); L(f'<path {T} d="M{s*20-17} -28Q{s*20} -42 {s*20+17} -28"/>',2*z,BK,1,.2,4*z,0,0,0); L(f'<circle {T} cx="{s*47}" cy="8" r="8"/>',6*z,BR,1.1,.5)
        L(f'<path {T} d="M0 -10L-7 12H7Z"/>',4*z,SK,1.2,.2,0,0,.15,1)
    def dhad(L,i,x,y,z=1):
        a,b,c=HB[i]; T=f'transform="translate({x} {y}) scale({z})"'
        L(f'<path {T} d="M-34 62Q0 48 34 62Q70 200 104 292Q58 316 0 316Q-58 316 -104 292Q-70 200 -34 62Z"/>',34*z,a,1,.14,0,.05)
        for k in range(-3,4): L(f'<path {T} d="M{k*9} 66Q{k*18} 200 {k*28} 306"/>',5*z,a,1.1,.1,7*z,0,.3,3)
        for yy,w,cc in((232,86,b),(256,94,c),(286,102,b)): L(f'<path {T} d="M{-w} {yy-6}Q0 {yy+20} {w} {yy-6}"/>',5*z,cc,1,.25,9*z,0,.15,2)
        L(f'<path {T} d="M-40 0Q0 -14 40 0L36 72Q0 84 -36 72Z"/>',18*z,c,1,.18,0,.05); L(f'<path {T} d="M0 -4V76"/>',3*z,b,1,.2,9*z); L(f'<path {T} d="M-36 66Q0 80 36 66"/>',4*z,BR,1.1,.5,8*z)
        for k in(-1,0,1): L(f'<circle {T} cx="{k*15}" cy="{16+abs(k)*-4}" r="6"/>',5*z,BR,1.1,.5)
    M,g,L=mk(480,660,160,220); sir(L,0,80,142); save(g,O+'putli-sir.webp',(320,440),86)
    M,g,L=mk(720,1020,240,340); dhad(L,0,120,16); save(g,O+'putli-dhad.webp',(480,680),85)
    M,g,L=mk(240,480,80,160); L('<path d="M22 8Q40 0 58 8L62 118H18Z"/>',18,HB[0][2],1,.16,0,.05); L('<path d="M18 104H62"/>',4,YL,1,.3,10); L('<path d="M26 118H54Q60 146 40 154Q20 146 26 118Z"/>',12,SK,1,.2); save(g,O+'putli-haath.webp',(160,320),86)
    M,g,L=mk(900,240,300,80); L('<path d="M10 30H290Q298 40 290 50H10Q2 40 10 30Z"/>',10,WD,1.1,.3,0,.08); L('<path d="M128 14H172V66H128Z"/>',10,WD,1.1,.3,0,.08); L('<circle cx="150" cy="40" r="9"/>',7,BR,1.1,.6); save(g,O+'putli-danda.webp',(600,160),86)
    for i in range(4):
        M,g,L=mk(720,1200,240,400); a,b,c=HB[i]
        for s in(-1,1): u=(i+(s>0))%2; L(f'<path d="M{120+s*34} 160Q{120+s*84} {110 if u else 190} {120+s*92} {76 if u else 240}"/>',15,c,1,.14,28); L(f'<circle cx="{120+s*92}" cy="{66 if u else 250}" r="13"/>',11,SK,1,.2)
        dhad(L,i,120,142,.82); sir(L,i,120,100,.66 if i%2 else .62); save(g,O+f'putla{i}.webp',(336,560),84)
def lok():   # dummy-horse dancer, wooden printing block, dhol
    M,g,L=mk(1200,1080,400,360); SKN=K('#4a2208','#a86a34','#dca468','#f8d4a4','#fff0dc')
    L('<path d="M170 320L166 350H196L198 320M230 320L234 350H262L256 320"/>',5,BK,1,.2); L('<path d="M60 176Q200 150 330 186L344 326Q200 350 52 326Z"/>',34,PK,1,.14,0,.05)
    for k in range(9): L(f'<path d="M{66+k*32} 182L{58+k*35} 328"/>',4,PK,1.1,.1,6,0,.3,3)
    for y,cc in((214,YL),(294,YL),(312,IN)): L(f'<path d="M58 {y}Q200 {y+22} 340 {y}"/>',5,cc,1,.2,9,0,.2,2)
    L('<path d="M64 184Q20 190 22 260Q8 236 10 206Q18 170 60 168Z"/>',12,IN,1,.2); L('<path d="M296 190Q300 90 338 58L330 36L352 48Q378 62 394 104Q392 124 374 122L348 108Q344 150 346 200Z"/>',30,IV,1,.2); L('<path d="M296 184Q292 96 332 50Q306 60 290 96Q276 140 280 180Z"/>',8,IN,1,.2); L('<path d="M342 60L388 112M352 104Q366 96 372 82M320 116L348 124"/>',4,RD,1,.3,7); L('<circle cx="356" cy="76" r="6"/>',5,BK,1.1,.8)
    L('<path d="M166 176Q160 108 200 104Q240 108 234 176Z"/>',24,YL,1,.16,0,.05); L('<path d="M176 122Q120 128 112 74M224 122Q272 140 304 128"/>',12,YL,1,.14,24); L('<circle cx="110" cy="62" r="13"/><circle cx="312" cy="126" r="12"/>',11,SKN,1,.2)
    L('<path d="M200 40Q230 40 230 72Q228 106 200 108Q172 106 170 72Q170 40 200 40Z"/>',24,SKN,1,.2); L('<path d="M160 62Q156 14 200 12Q244 14 240 62Q200 42 160 62Z"/>',16,RD,1,.2,0,.06); L('<path d="M164 48Q200 24 236 44M172 30Q200 14 230 28"/>',3,YL,1,.2,5); L('<path d="M182 88Q192 80 200 87Q208 80 218 88Q208 97 200 92Q192 97 182 88Z"/>',3,BK,1,.2)
    for x in(188,212): L(f'<circle cx="{x}" cy="72" r="4"/>',3,BK,1,.4,0,0,0,0)
    save(g,O+'ghodi.webp',(640,576),84)
    M,g,L=mk(720,780,240,260); L('<path d="M92 10Q120 -2 148 10Q160 40 142 74V120H98V74Q80 40 92 10Z"/>',26,WD,1.1,.3,0,.08); L('<path d="M20 112H220Q230 116 230 126V192H10V126Q10 116 20 112Z"/>',18,WD,1,.2,0,.1)
    for k in range(9): L(f'<path d="M{16+k*24} 190H{34+k*24}L{31+k*24} 210H{19+k*24}Z"/>',4,IN,1,.2)
    save(g,O+'thappa.webp',(400,433),85)
    M,g,L=mk(1080,780,360,260); L('<path d="M66 40Q180 0 294 40Q316 130 294 220Q180 260 66 220Q44 130 66 40Z"/>',90,OR,1,.35,0,.06)
    for k in range(6): L(f'<path d="M{76+k*36} 44L{94+k*36} 216L{112+k*36} 44"/>',3,IV,1,.2,6,0,.25,2)
    for x in(62,298): L(f'<ellipse cx="{x}" cy="130" rx="38" ry="98"/>',12,WD,1,.3); L(f'<ellipse cx="{x}" cy="130" rx="29" ry="84"/>',20,IV,1,.1)
    L('<path d="M340 20L312 116M20 12L46 104"/>',7,WD,1,.3,11); save(g,O+'dhol.webp',(640,462),84)
def daud():   # spoon and lemon from above, cones, torch
    M,g,L=mk(420,1560,140,520); L('<path d="M70 8Q128 10 124 92Q118 160 84 184L82 500Q70 516 58 500L56 184Q22 160 16 92Q12 10 70 8Z"/>',16,STL,1.1,.6); L('<path d="M70 24Q112 26 108 92Q100 148 70 154Q40 148 32 92Q28 26 70 24Z"/>',40,K('#f0f0f6','#c8c8d4','#8a8a98','#6a6a78','#fff'),1,.3,0,0,0,0); save(g,O+'chammach-lamba.webp',(224,832),86)
    M,g,L=mk(540,480,180,160); L('<path d="M10 80Q18 66 32 60Q62 16 100 20Q142 24 152 62Q164 66 172 78Q164 92 154 96Q138 136 96 140Q54 136 32 100Q18 94 10 80Z"/>',46,YL,1,.5,0,.09); save(g,O+'nimboo.webp',(288,256),86)
    for i,c in enumerate((RD,BL,GR,YL)):
        M,g,L=mk(600,840,200,280); L('<path d="M100 8V160"/>',4,WD,1,.3,7); L('<path d="M104 12Q142 0 188 22Q160 44 184 74Q142 58 104 78Z"/>',12,c,1,.2,0,.04); L('<path d="M22 244H178L188 268H12Z"/>',10,OR,1,.3); L('<path d="M88 128H112L152 250H48Z"/>',26,OR,1.1,.4); L('<path d="M78 158H122L132 190H68Z"/>',24,IV,1,.4); save(g,O+f'shanku{i}.webp',(288,403),84)
    M,g,L=mk(360,900,120,300); over(g,revolve([112,122,132,290],[40,42,34,12],60,360,900,GOLD,3.,1.05,sm_=4)[0]); L('<ellipse cx="60" cy="114" rx="40" ry="8"/>',6,GOLD,1,.5)
    for p,c,R in(('M60 4Q104 60 92 98Q80 118 60 118Q38 118 28 96Q20 66 44 50Q42 70 54 72Q66 44 60 4Z',K('#e83a08','#f86a10','#ffa020','#ffd040','#fff0a0'),20),('M62 48Q84 78 78 100Q70 116 60 116Q46 114 44 98Q46 84 58 84Q66 70 62 48Z',K('#ffc030','#ffe060','#fff6b0','#fff'),12)): L(f'<path d="{p}"/>',R,c,.7,.1,0,0,0,0)
    save(g,O+'mashaal.webp',(192,480),86)
def saal():   # rosettes, popper, paint tubes
    for i,c in enumerate((PU,TL,PK,YL)):
        M,g,L=mk(600,780,200,260); L('<path d="M66 130L44 250L74 232L96 252L104 130Z"/><path d="M134 130L156 250L126 232L104 252L96 130Z"/>',10,c,1,.25,0,.04); L(''.join(f'<path transform="rotate({k*20} 100 98)" d="M82 98Q78 14 100 6Q122 14 118 98Z"/>' for k in range(18)),8,c,1,.25,0,.04)
        for k in range(18): L(f'<path transform="rotate({k*20+10} 100 98)" d="M100 60V14"/>',2,c,1.2,.1,3,0,.3,2)
        L('<circle cx="100" cy="98" r="54"/>',10,GOLD,1.1,.4); L('<circle cx="100" cy="98" r="46"/>',12,IV,1,.1); save(g,O+f'gulchha{i}.webp',(320,416),84)
    M,g,L=mk(780,900,260,300); L('<path d="M30 270L104 96L206 160L58 294Q28 298 30 270Z"/>',40,PU,1,.4,0,.03)
    for k in range(3): L(f'<path d="M{92-k*20} {128+k*48}L{182-k*36} {184+k*36}"/>',5,YL,1,.3,13)
    L('<ellipse transform="rotate(32 155 128)" cx="155" cy="128" rx="64" ry="24"/>',14,GOLD,1.1,.5); L('<ellipse transform="rotate(32 155 128)" cx="155" cy="128" rx="48" ry="15"/>',8,BK,1,.2); save(g,O+'topchi.webp',(416,480),85)
    for i,c in enumerate((K('#0a1240','#1c2c8a','#3a50d0','#98a8ff','#fff'),K('#4a0a02','#b8241a','#e84a34','#ff9a84','#fff'),K('#5a3000','#d08a10','#f8b830','#ffe49a','#fff'),K('#042a24','#0a6a5a','#1ca08a','#8ae0d0','#fff'))):
        M,g,L=mk(540,1080,180,360); L('<path d="M90 2Q116 14 104 40Q92 56 98 76H82Q74 50 86 34Q94 22 78 14Q80 4 90 2Z"/>',12,c,1.1,.6); L('<path d="M74 72H106V104H74Z"/>',9,STL,1.1,.5); L('<path d="M70 100H110Q152 122 154 156V318H26V156Q28 122 70 100Z"/>',40,STL,1,.4); L('<path d="M26 168H154V296H26Z"/>',42,IV,1,.15); L('<path d="M26 168H154V204H26Z"/>',42,c,1,.2); L('<path d="M20 312H160V346H20Z"/>',7,STL,1.1,.5)
        for y in(320,330,340): L(f'<path d="M22 {y}H158"/>',2,STL,1.2,.2,2,0,.4,1)
        save(g,O+f'nali{i}.webp',(240,480),85)
def rangsaaz():   # a long brush loaded with blue, a glass water jar
    M,g,L=mk(420,1560,140,520); L('<path d="M70 6Q82 8 82 30L84 250Q86 300 90 330H50Q54 300 56 250L58 30Q58 8 70 6Z"/>',16,K('#3a0602','#a8201a','#e0402c','#ff9a80','#fff'),1.1,.6); L('<path d="M50 326H90L94 396H46Z"/>',18,STL,1.2,.7)
    for y in(338,348,384): L(f'<path d="M48 {y}H92"/>',2,STL,1.3,.2,3,0,.4,1)
    L('<path d="M46 394H94Q108 430 96 464Q84 494 70 516Q56 494 44 464Q32 430 46 394Z"/>',26,K('#07103a','#1c2c8a','#3450d0','#8a9cff','#e8ecff'),1,.35,0,.05)
    for k in range(-3,4): L(f'<path d="M{70+k*7} 398Q{70+k*10} 440 {70+k*4} 500"/>',2,K('#07103a','#142070','#4a64e0','#a8b4ff','#fff'),1.1,.1,2,0,.3,1)
    save(g,O+'toolika.webp',(224,832),86)
    W,H=960,1140; M,g,L=mk(W,H,320,380); m=M('<path d="M30 20H290Q300 20 298 32L282 344Q280 366 258 366H62Q40 366 38 344L22 32Q20 20 30 20Z"/>'); inn=M('<path d="M42 30H278L264 340Q262 350 250 350H70Q58 350 56 340Z"/>'); c=lit(m,40,K('#7a94a8','#b8d0dc','#e8f4f8','#fff'),1,sp=1); a=m*(.34+.5*np.clip(m-inn,0,1)); g=np.dstack([c[...,:3],a]); hl=M('<path d="M58 44H78L86 320H70Z"/><path d="M252 52H262L252 300H246Z"/>'); hl=blur(hl,4)*.62; over(g,np.dstack([np.ones((H,W,3)),hl])); r=np.clip(M('<ellipse cx="160" cy="28" rx="134" ry="15"/>',7),0,1); over(g,np.dstack([np.ones((H,W,3)),r*.8])); save(g,O+'kaanch-jar.webp',(480,570),84)
if __name__=='__main__': [globals()[n]() for n in sys.argv[1:]]
