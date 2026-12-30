from kit import *
import colorsys
PK=K('#3a0424','#b01a78','#ff3dbb','#ff9ae0','#fff0fa'); CY=K('#03303a','#0a86a0','#2be4ff','#a8f6ff','#f2feff'); VI=K('#120424','#3a1068','#6a2aa8','#b07af0','#f0e2ff'); NT=K('#020308','#0a0e22','#1c2444','#5a6a9a','#dfe8ff'); OR=K('#4a1a02','#c85a0a','#ff9a2a','#ffd890','#fff6e4'); WH=K('#8a90a8','#dfe4f0','#ffffff','#fff')
def sleeves():
    # six invented record sleeves, and the crate
    S=600; M=M_('0 0 200 200',S,S); y,x=np.mgrid[0:S,0:S]/3.; r=np.random.default_rng(3); X,Y=x-100,y-100; R=np.hypot(X,Y); hx=lambda h:hexc(h)
    def pal(t,cs): return np.stack([np.interp(t,np.linspace(0,1,len(cs)),[hx(c)[k] for c in cs]) for k in range(3)],-1)
    A=[pal((np.sin(R*.35)+1)/2,['#5a1682','#ff3dbb']),
       np.where(((x+y)//22%2)[...,None]>0,hx('#ffb02a'),hx('#d8341a'))*1.,
       pal(np.clip(y/200,0,1),['#2be4ff','#0a2a8a']),
       np.where((((np.arctan2(Y,X)+3.14159)/6.2832*24)//1%2)[...,None]>0,hx('#f4ead0'),hx('#1a8a6a'))*1.,
       pal(np.clip((np.sin(x*.11+np.sin(y*.06)*2.4)+1)/2,0,1),['#ffd23a','#ff5a3a','#8a1a5a']),
       np.ones((S,S,3))*hx('#060a1c')]
    disc=lambda cx,cy,q:np.clip((q-np.hypot(x-cx,y-cy))*3+.5,0,1)[...,None]
    A[2]=A[2]*(1-disc(100,104,44))+hx('#fff2b0')*disc(100,104,44); 
    for k in range(6): A[2]=np.where((np.abs(y-(128+k*11)-3*np.sin(x*.09+k))<1.7)[...,None],hx('#fff2b0')*.9,A[2])
    A[3]=A[3]*(1-disc(100,100,30))+hx('#d8341a')*disc(100,100,30)
    n5=A[5]
    for q,c in ((72,'#ff3dbb'),(56,'#2be4ff'),(40,'#ff3dbb')): g=np.exp(-((R-q)/2.2)**2)+.35*np.exp(-((R-q)/9)**2); n5=n5+g[...,None]*hx(c)
    for a,L in ((-60,24),(0,34)): t=np.deg2rad(a); p=np.clip(X*np.cos(t)+Y*np.sin(t),0,L); d=np.hypot(X-p*np.cos(t),Y-p*np.sin(t)); n5=n5+(np.exp(-(d/2.4)**2)+.3*np.exp(-(d/8)**2))[...,None]
    A[5]=n5; m=M('<rect x="1" y="1" width="198" height="198" rx="3"/>'); ring=.05*np.exp(-((R-84)/3)**2)
    for i,a in enumerate(A): a=np.clip(a,0,1)*(1-ring+.03*r.standard_normal((S,S)))[...,None]; e=nd.distance_transform_edt(m>.5); a=a*(.72+.28*sm(0,9,e))[...,None]+(.10*np.exp(-(((x-y*.5)-40)/26)**2))[...,None]; save(np.dstack([a,m]),O+f'lp{i}.webp',(400,400),80)
    W,H=1140,540; M=M_('0 0 380 180',W,H); g=blank(W,H); PL=K('#1a0c06','#6a3a18','#a86a34','#dca468','#ffe4bc')
    for yy in (4,64,124): a=lit(M(f'<rect x="4" y="{yy}" width="372" height="54" rx="4"/>'),8,PL,1,sp=.12); a[...,:3]*=(1+.11*grain(W,H,yy+2,(2,60)))[...,None]; over(g,a)
    for xx in (4,338): a=lit(M(f'<rect x="{xx}" y="2" width="38" height="176" rx="4"/>'),8,PL,1,sp=.12); a[...,:3]*=(1+.11*grain(W,H,xx+3,(60,2)))[...,None]; drop(g,M(f'<rect x="{xx}" y="2" width="38" height="176" rx="4"/>'),2,3,4,.4); over(g,a)
    st=M('<path d="M132 78H248V104H132Z"/>',5)+M('<text x="190" y="99" font-family="DejaVu Sans" font-weight="bold" font-size="20" text-anchor="middle">A TO Z</text>'); g[...,:3]*=(1-.78*np.clip(st,0,1))[...,None]; save(g,O+'crate.webp',(760,360),82)
def bass():
    W,H=960,1200; M=M_('0 0 320 400',W,H); y,x=np.mgrid[0:H,0:W]/3.; g=blank(W,H); b=M('<rect x="6" y="6" width="308" height="388" rx="14"/>'); a=lit(b,12,NT,1,sp=.25); a[...,:3]*=(1+.05*noise(W,H,2,2,2))[...,None]; over(g,a); rm=M('<rect x="20" y="20" width="280" height="360" rx="8"/>',3); g[...,:3]+=rm[...,None]*hexc('#ff3dbb')*.8
    for cx,cy,q in ((160,96,54),(160,262,106)): over(g,metal(M(f'<circle cx="{cx}" cy="{cy}" r="{q+6}"/>'),10,K('#0a0c14','#3a4258','#8a96b4','#dfe8ff','#fff'))); over(g,np.dstack([np.zeros((H,W,3))+.02,M(f'<circle cx="{cx}" cy="{cy}" r="{q}"/>')]))
    save(g,O+'bhompu.webp',(600,750),84)
    S=720; yy,xx=np.mgrid[0:S,0:S]; X,Y=(xx-360)/352,(yy-360)/352; R=np.hypot(X,Y); m=np.clip((1-R)*352+.5,0,1); h=np.interp(R,[0,.30,.34,.78,.84,.92,1],[60,40,34,86,98,98,78]); h+=2.4*np.sin(R*90)*(R>.36)*(R<.76); n=normals(blur(h*1.7,1.5),1); c=ramp(.05+.62*np.clip(n@np.array([-.42,-.62,.66]),0,1)+.35*np.clip(n@np.array([-.2,-.34,.92]),0,1)**40,NT); c+=(np.exp(-((R-.88)/.03)**2)*.16)[...,None]*hexc('#ff3dbb'); save(np.dstack([c,m]),O+'cone.webp',(420,420),84)
    # a record
    c=ramp(.12+.10*np.sin(R*260)*(R>.38)+.55*np.abs(np.cos((np.arctan2(Y,X)-.7)))**22*(R>.36)+.3*np.abs(np.cos((np.arctan2(Y,X)+.9)))**30*(R>.36),NT); lb=(R<.35)[...,None]; c=np.where(lb,np.where(((np.arctan2(Y,X)>0))[...,None],hexc('#ff3dbb'),hexc('#ffb02a'))*(1-.3*R[...,None]),c); c=np.where((R<.30)[...,None]&(R>.285)[...,None],1.,c); al=m*np.clip((R-.035)*352,0,1); save(np.dstack([c,al]),O+'record.webp',(420,420),82)
def cheez():
    W,H=780,540; M=M_('0 0 260 180',W,H); y,x=np.mgrid[0:H,0:W]/3.
    g=blank(W,H); over(g,lit(M('<path d="M56 116Q44 18 130 16T204 116" />',15),14,NT,1,sp=.5)); over(g,lit(M('<path d="M66 60Q80 26 130 26T194 60" />',7),7,PK,1,sp=.3))
    for s,cx in ((1,56),(-1,204)): over(g,lit(M(f'<rect x="{cx-15}" y="92" width="30" height="74" rx="13"/>'),14,PK,1,sp=.4)); over(g,lit(M(f'<rect x="{cx-27 if s>0 else cx+3}" y="96" width="24" height="66" rx="11"/>'),12,NT,1,sp=.5))
    save(g,O+'headphone.webp',(520,360),84)
    g=blank(W,H); T='rotate(-22 130 90)'; pr=M(f'<path transform="{T}" d="M22 74Q60 58 220 62Q238 90 220 118Q60 124 22 108Q14 90 22 74Z"/>'); drop(g,pr,2,8,9,.4); a=lit(pr,30,K('#5a2a08','#c07c30','#efc07a','#ffe6bc','#fff8e8'),1,.05,3,sp=.08); br=np.clip(noise(W,H,16,3,7)*1.6-.55,0,1)*pr; a[...,:3]=a[...,:3]*(1-.6*br[...,None])+hexc('#7a3a10')*.6*br[...,None]; over(g,a); r=np.random.default_rng(4)
    for i in range(22): px,py=214+r.random()*18,66+r.random()*48; q=M(f'<ellipse transform="{T}" cx="{px:.0f}" cy="{py:.0f}" rx="{5+r.random()*4:.1f}" ry="4"/>'); over(g,lit(q,6,[K('#4a0a04','#b83018','#f0704a','#ffd0c0'),K('#0a3a0a','#3a9a2a','#a0e070','#f0ffd8'),K('#5a0a3a','#b83a8a','#f0a0d8','#fff')][i%3],1,sp=.3))
    fp=M(f'<path transform="{T}" d="M14 70Q50 58 128 60L118 122Q50 126 16 112Q8 90 14 70Z"/>'); drop(g,fp,2,3,4,.35); a=lit(fp,26,WH,.9,sp=.05); ch=M(''.join(f'<path transform="{T}" d="M{a_} 40V140"/>' for a_ in range(22,126,14)),5)*fp; a[...,:3]=a[...,:3]*(1-.75*ch[...,None])+hexc('#2be4ff')*.75*ch[...,None]*a[...,:3]; over(g,a); save(g,O+'roll.webp',(520,360),84)
    for i,cl in enumerate((PK,CY)):
        W2,H2=600,360; M2=M_('0 0 200 120',W2,H2); g=blank(W2,H2); so=M2('<path d="M10 92H186Q196 94 192 106Q188 114 176 114H22Q10 114 10 104Z"/>'); drop(g,so,1,4,5,.4); up=M2('<path d="M12 94Q8 40 24 20Q30 12 46 18Q66 26 76 20Q92 44 130 58Q180 66 190 94Z"/>'); over(g,lit(up,34,cl,1,.03,2,sp=.2)); over(g,lit(M2('<path d="M128 60Q184 66 190 94H136Q120 82 128 60Z"/>'),18,WH,1,sp=.15)); over(g,lit(M2('<path d="M84 34L104 24M96 44L116 32M110 52L128 42" />',5),5,WH,1)); over(g,lit(M2('<path d="M30 84L52 48L70 84" />',7),6,WH,1)); over(g,lit(so,9,WH,1,sp=.1)); save(g,O+f'joota{i}.webp',(400,240),84)
    W,H=600,300; M=M_('0 0 200 100',W,H)
    for i,cl in enumerate((PK,CY,OR,K('#0a3a1a','#1aa04a','#5af08a','#c8ffd8','#fff'))): g=blank(W,H); m=M('<path d="M100 8Q196 10 196 50T100 92T4 50T100 8ZM100 26Q26 28 26 50T100 74T174 50T100 26Z" fill-rule="evenodd"/>'); over(g,lit(m,12,cl,1,sp=.25)); save(g,O+f'band{i}.webp',(400,200),84)
{'sleeves':sleeves,'bass':bass,'cheez':cheez}[sys.argv[1]]()
