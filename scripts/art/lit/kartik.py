# lit pieces for the Halloween party, the exhibition of useful things and Little Chef Day
from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK
OR=K('#4a1602','#c0480a','#f4801c','#ffbe5c','#fff2c8'); GRN=K('#0a2a10','#2c6a2c','#5aa844','#b6e08a','#fff'); CK=K('#5a2e0e','#b87432','#e2a858','#f8d694','#fff6e0'); PU=K('#160630','#43207c','#7446c0','#b898f0','#fff'); CN=K('#5a3a14','#b88a48','#e2bc7a','#f8e2b0','#fffbee')
def kaddu():
    M,g,L=mk(1080,900,360,300); 
    for x,rx in ((78,66),(282,66),(116,74),(244,74),(180,82)): m=M(f'<ellipse cx="{x}" cy="176" rx="{rx}" ry="{112 if rx<70 else 119 if rx<80 else 116}"/>'); drop(g,m,2,2,14,.5); over(g,lit(m,150,OR,1.05,.05,sp=.2,lo=.10,hi=.66))
    L('<path d="M160 74Q168 40 140 20L166 6Q200 32 202 72Q182 86 160 74Z"/>',14,GRN,1.1,.2); save(g,O+'kaddu-bada.webp',(720,600),86)
    W,H=1080,900; f='<path d="M88 146L136 118L144 164Z"/><path d="M272 146L224 118L216 164Z"/><path d="M180 160L166 188H194Z"/><path d="M76 196Q180 262 284 196Q268 254 226 268L218 250L200 256L198 274Q180 278 158 274L156 254L138 250L130 268Q92 252 76 196Z"/>'; a=M(f); inn=blur(a,16); y,x=np.mgrid[0:H,0:W]/3.; r=np.hypot(x-180,(y-236)*1.1); c=ramp(np.clip(1.06-r/190,0,1),K('#7a2204','#f07a10','#ffc63a','#fff3a8','#fffef0')); edge=np.clip(a-np.roll(a,(-11,7),(0,1)),0,1); c=c*(1-edge[...,None]*.6)+edge[...,None]*.6*hexc('#e88a2c'); save(np.dstack([c,a]),O+'kaddu-munh.webp',(720,600),88)
def bhoothiya():
    M,g,L=mk(1200,420,400,140); L('<path d="M8 74Q60 70 150 66L396 58V68L150 78Q60 82 8 84Z"/>',5,WD,1,.3,0,.1)
    rng_=np.random.default_rng(4)
    for i in range(46): y0=54+i*.75; y1=8+i*2.7+rng_.uniform(-6,6); L(f'<path d="M126 {y0+6:.1f}Q80 {(y0+y1)/2:.1f} {6+rng_.uniform(0,26):.1f} {y1:.1f}" />',2,CN,1,.1,2.6,0,.12,2)
    L('<path d="M112 46H128V98H112Z"/>',5,PU,1,.4); save(g,O+'jhaadu.webp',(800,280),84)
    M,g,L=mk(780,720,260,240); W,H=780,720
    over(g,revolve([92,100,196,206],[86,92,92,84],130,W,H,GRN,3.,1.05,sm_=14)[0]); m=M('<path d="M40 96Q42 62 130 60Q218 62 220 96Q222 126 206 122Q196 118 192 134Q188 152 176 146Q166 140 164 118Q158 108 150 124Q146 166 132 162Q118 158 120 126Q112 110 104 128Q98 146 86 138Q78 130 74 118Q66 108 60 124Q46 136 40 96Z"/>'); drop(g,m,2,6,6,.35); over(g,lit(m,20,K('#2a4a06','#7ac01c','#b8ec4c','#e8ffa0','#fff'),1,sp=.4))
    for x,y in ((92,70),(168,70)): L(f'<circle cx="{x}" cy="{y}" r="19"/>',19,IV,1); L(f'<circle cx="{x+3}" cy="{y+3}" r="8"/>',6,BK,1,.6)
    L('<path d="M36 204H224V214H36Z"/>',4,IV,1); L('<path d="M108 204H152L168 236H92Z"/>',10,IV,1); save(g,O+'cake-hara.webp',(520,480),84)
    for i,(c1,c2,c3) in enumerate((('#1e6a2a','#5ade5a','#dcffc0'),('#6a1a8a','#c45af0','#f8d4ff'),('#a84a06','#ffa02a','#fff0b0'),('#0a5a7a','#3ac8ea','#d4faff'))):
        W,H=480,660; M,g,L=mk(W,H,160,220); prof=([20,64,86,120,196,206],[20,20,34,64,64,52]) if i%2==0 else ([20,74,96,196,206],[18,18,48,56,46]); col=K('#04040c',c1,c2,c3,'#ffffff'); r=revolve(*prof,80,W,H,col,3.,1.0,sm_=20)[0]; yy=np.mgrid[0:H,0:W][0]/3.; lev=sm(108,112,yy)[...,None]; glass=ramp(np.clip(r[...,:3].mean(-1)*1.1,0,1),K('#46506a','#94a8c0','#d4e4f0','#ffffff')); r[...,:3]=glass*(1-lev)+r[...,:3]*lev; r[...,3]*=(.62+.38*lev[...,0]); over(g,r); L('<path d="M62 6H98L94 34H66Z"/>',10,WD,1,.2,0,.2)
        for bx,by,br in ((58,150,6),(96,134,4.5),(84,172,7),(104,176,4)): b=M(f'<circle cx="{bx}" cy="{by}" r="{br}"/>'); over(g,np.dstack([np.ones((H,W,3)),b*.45]))
        save(g,O+f'sheeshi{i}.webp',(280,385),84)
def ghar():   # useful things from Indian homes
    W,H=900,840; M,g,L=mk(W,H,300,280); ST=K('#0c1018','#4a5664','#98a6b4','#e4ecf4','#ffffff'); L('<path d="M212 142L276 92L290 104L232 192Z"/>',12,ST,1.1,.5); over(g,revolve([84,96,120,170,226,236],[34,58,88,100,86,70],140,W,H,ST,3.,1.08,sm_=30)[0]); over(g,revolve([64,72,84,90],[6,12,40,42],140,W,H,ST,3.,1.05,sm_=3)[0]); L('<circle cx="140" cy="60" r="10"/>',10,BK,1,.6)
    for x in (62,218): L(f'<path d="M{x-7} 84H{x+7}V112H{x-7}Z"/>',5,ST,1,.4)
    save(g,O+'ketli-adhoori.webp',(600,560),86); M,g,L=mk(600,360,200,120); L('<path d="M22 112V74Q22 16 100 16Q178 16 178 74V112"/>',8,K('#0c1018','#4a5664','#98a6b4','#e4ecf4','#ffffff'),1.1,.5,11); L('<path d="M58 26Q100 10 142 26Q148 38 138 42Q100 28 62 42Q52 38 58 26Z"/>',11,K('#200a04','#6a2a12','#a8502a','#e0966a','#ffe0c8'),1,.3,0,.12); save(g,O+'ketli-hattha.webp',(400,240),86)
    W,H=660,660; M,g,L=mk(W,H,220,220); r,nx,m=revolve([22,30,46,62,96,140,186,196],[72,62,40,42,84,94,56,50],110,W,H,BR,3.,1.08,sm_=20)[:3]; over(g,r); e=M('<ellipse cx="110" cy="24" rx="70" ry="11"/>'); over(g,lit(e,6,K('#2e1a04','#6a420c','#9a6a1c','#dca03c','#ffe09a'),.8)); L('<ellipse cx="110" cy="24" rx="70" ry="11"/>',3,BR,1,.4,4)
    for y0 in (84,92,150): L(f'<path d="M{110-(70 if y0<100 else 90)} {y0}Q110 {y0+13} {110+(70 if y0<100 else 90)} {y0}"/>',2,BR,1,.4,2.2,0,.2,2)
    save(g,O+'lota.webp',(480,480),86)
    W,H=780,840; M,g,L=mk(W,H,260,280); yy,xx=np.mgrid[0:H,0:W]/3.; mm=M('<path d="M34 34Q130 62 226 34L186 140L226 252Q130 280 34 252L74 140Z"/>'); u=(xx-130)/np.maximum(np.interp(yy[:,0],[34,140,252],[96,56,96])[:,None],1); th=np.arcsin(np.clip(u,-1,1)); a=np.sin(th*9+yy*.105); b=np.sin(th*9-yy*.105); stv=np.maximum(sm(.72,.95,a),sm(.72,.95,b)); base=ramp(.18+.34*np.sqrt(np.clip(1-u*u,0,1))-.1*u,CN); cane=ramp(np.clip(.36+.5*np.sqrt(np.clip(1-u*u,0,1))-.14*u+.05*np.sin(yy*3),0,1),CN); c=base*.42*(1-stv[...,None])+cane*stv[...,None]; over(g,np.dstack([c,mm]))
    for p in ('<path d="M34 34Q130 62 226 34"/>','<path d="M74 140Q130 158 186 140"/>','<path d="M34 252Q130 280 226 252"/>'): L(p,8,CN,1.1,.2,15)
    e=M('<ellipse cx="130" cy="34" rx="99" ry="23"/>'); drop(g,e,1,5,6,.4); rd=np.hypot((xx-130)/99,(yy-34)/23); c=lit(e,14,RD,.9,.05)[...,:3]*(.84+.16*np.sin(rd*34)[...,None]); over(g,np.dstack([c,e])); L('<ellipse cx="130" cy="34" rx="99" ry="23"/>',5,CN,1,.2,8); save(g,O+'moodha.webp',(520,560),86)
    W,H=720,900; M,g,L=mk(W,H,240,300); L('<path d="M46 14H60V292H46Z"/>',7,WD,1.1,.3,0,.08); m=M('<path d="M60 26H206Q226 26 226 46V146Q226 166 206 166H60Z"/>'); yy,xx=np.mgrid[0:H,0:W]/3.; w=np.sin(xx*1.5)*np.sin(yy*1.5); k=((np.abs(((xx-143)/5).round())+np.abs(((yy-96)/5).round()))%8)<3; c=np.where(k[...,None],hexc('#d23a2a'),hexc('#f4d590'))*(.84+.16*w)[...,None]; c=c*(1.05-.22*((yy-26)/140)[...,None]); drop(g,m,2,6,6,.35); over(g,np.dstack([c,m])); L('<path d="M60 26H206Q226 26 226 46V146Q226 166 206 166H60"/>',4,K('#0a3a34','#14705e','#2aa88c','#9ae8d0','#fff'),1,.2,8); save(g,O+'haath-pankha.webp',(480,600),86)
def rasoi():
    W,H=1200,270; M,g,L=mk(W,H,400,90); LW=K('#4a2208','#a8682c','#dca25c','#f8d8a0','#fffbf0'); 
    for d in ('<rect x="4" y="33" width="60" height="24" rx="12"/>','<rect x="336" y="33" width="60" height="24" rx="12"/>'): L(d,12,K('#3a0a06','#a8281c','#e04a34','#ff9c84','#fff'),1.1,.5)
    L('<rect x="54" y="12" width="292" height="66" rx="16"/>',33,LW,1,.25,0,.05); save(g,O+'belan.webp',(800,180),84)
    M,g,L=mk(720,660,240,220); W_=K('#8a92a8','#d4dae8','#f6f8fe','#ffffff','#ffffff')
    for x,y,r in ((62,84,48),(178,84,48),(120,60,56),(94,102,46),(146,102,46)): L(f'<circle cx="{x}" cy="{y}" r="{r}"/>',46,W_,1,.05,0,0,.18)
    L('<path d="M60 108H180L174 178H66Z"/>',30,W_,1,.05,0,0,.2); L('<path d="M58 168Q120 184 182 168V204Q120 222 58 204Z"/>',12,W_,1,.05); 
    for x in (84,108,132,156): L(f'<path d="M{x} 124V162"/>',2,W_,.8,.0,2,0,.25,2)
    save(g,O+'chef-topi.webp',(480,440),84)
    SH={'0':'<path d="M100 12L126 68L188 74L142 116L156 178L100 146L44 178L58 116L12 74L74 68Z"/>','1':'<path d="M100 182Q14 120 14 70Q16 24 58 22Q88 22 100 50Q112 22 142 22Q184 24 186 70Q186 120 100 182Z"/>','2':'<circle cx="100" cy="100" r="84"/>','3':'<path d="M22 44Q22 20 46 20H154Q178 20 178 44V156Q178 180 154 180H46Q22 180 22 156Z"/>'}
    IC=[K('#7a1040','#e0408a','#ff86b8','#ffd0e4','#fff'),K('#0a4a5a','#2aa8c0','#7ae0ee','#d8fbff','#fff'),K('#5a2a0a','#8a4a1e','#b87038','#e8b07a','#fff'),K('#6a5a00','#e8b80a','#ffe04a','#fff6b0','#fff')]
    for i,(k,p) in enumerate(SH.items()):
        M,g,L=mk(600,600,200,200); st=M(p,12); L(p,16,CK,1,.1,0,.12); m=np.clip(M(p),0,1); inner=np.clip(m-M(p,22),0,1); inner=blur(inner,3); over(g,lit((inner>.5).astype(float)*np.clip(inner*2-1,0,1)**.3,9,IC[i],.8,.02,sp=.35))
        for x in (76,124): L(f'<ellipse cx="{x}" cy="94" rx="7" ry="9"/>',5,BK,1.2,.9,0,0,.1,1)
        L('<path d="M84 116Q100 132 116 116"/>',3,BK,1,.3,5,0,.1,1)
        for x,y in ((60,112),(140,112)): b=blur(M(f'<circle cx="{x}" cy="{y}" r="8"/>'),6); over(g,np.dstack([np.ones((600,600,3))*hexc('#ff6a8a'),b*.6*m]))
        save(g,O+f'biskut{i}.webp',(340,340),84)
if __name__=='__main__': globals()[sys.argv[1]]()
