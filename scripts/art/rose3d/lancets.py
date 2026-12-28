# Four tall windows for the story, and a clear pane that waits for a name
import sys; sys.path.insert(0,'/home/claude/r3d/rose'); from glass import *
W,H=420,940
def outline(m,n=22):   # pointed head, m = inset
    hw=W/2-m; sp=330; h=sp-m*1.35; R_=(hw*hw+h*h)/(2*hw); a1=math.asin(min(1,h/R_)); L=[(W/2-hw+R_-R_*math.cos(a1*i/n),sp-R_*math.sin(a1*i/n)) for i in range(n+1)]; side=[(m,H-m-(H-m-sp)*i/12) for i in range(12)]
    left=side+L; return left+[(W-x,y) for x,y in left[::-1][1:]]
O,I=outline(5),outline(40)
def frame(z,cols):
    for i in range(0,len(O)-1,2): j=min(i+2,len(O)-1); z.p([O[i],O[(i+j)//2],O[j],I[j],I[(i+j)//2],I[i]],cols[(i//2)%len(cols)],4)
    for k in range(6): x0,x1=40+(W-80)*k/6,40+(W-80)*(k+1)/6; z.p([(x0,H-40),(x1,H-40),(x1,H-5),(x0,H-5)],cols[k%len(cols)],4)
    z.line(I+[I[0]],7); z.line(O+[O[0]],10)
def rays(z,cx,cy,cols,n=22,rings=(0,130,260,420,900)):
    for k in range(len(rings)-1):
        for i in range(n):
            a,b=2*PI*(i+(k%2)*.5)/n,2*PI*(i+1+(k%2)*.5)/n; r0,r1=rings[k],rings[k+1]; c=cols[min(k,len(cols)-1)]; c=c[i%len(c)]; z.p([(cx+r0*math.cos(a),cy+r0*math.sin(a)),(cx+r1*math.cos(a),cy+r1*math.sin(a)),(cx+r1*math.cos((a+b)/2),cy+r1*math.sin((a+b)/2)),(cx+r1*math.cos(b),cy+r1*math.sin(b)),(cx+r0*math.cos(b),cy+r0*math.sin(b))],c,3.4)
def mask(): k=2; m=Image.new('L',(W*k,H*k),0); ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in outline(1)],fill=255); return m
def hills(z,rows):
    for pts,c in rows: z.p([(0,H)]+pts+[(W,H)],c,4)
def organ():
    z=Pane(W,H,2,4.5); rays(z,W/2,300,[[ICE,CREAM],[SKY,ICE],[COB,SKY],[COB,NIGHT]],20,(0,110,230,380,900))
    n=9; xs=[52+i*(W-104)/n for i in range(n+1)]; tops=[430,360,300,250,205,250,300,360,430]
    for i in range(n):
        x0,x1=xs[i]+2,xs[i+1]-2; t=tops[i]; xm=(x0+x1)/2; c=(AMB,(250,196,90))[i%2]; z.p([(x0,t+16),(xm,t-8),(x1,t+16),(x1,640),(x0,640)],c,4); z.p([(x0,640),(x1,640),(xm+7,740),(xm-7,740)],ORG,4); z.p([(x0+5,606),(x1-5,606),(xm,628)],(70,30,20),3)
    z.p([(40,740),(W-40,740),(W-40,800),(40,800)],(120,50,24),4)
    for i in range(14): x=60+i*(W-120)/14; z.p([(x,806),(x+(W-120)/14,806),(x+(W-120)/14,846),(x,846)],CREAM if i%7 not in(1,4) else ICE,3)
    z.p([(40,850),(W-40,850),(W-40,H-36),(40,H-36)],RUBY,4)
    for x,y,r in((110,250,17),(306,232,17),(250,150,15)): z.c(x,y,r,RUBY,3); z.p([(x+r-3,y),(x+r+4,y),(x+r+4,y-62),(x+r-3,y-62)],RUBY,3); z.p([(x+r+4,y-62),(x+r+26,y-46),(x+r+22,y-32),(x+r+4,y-44)],RUBY,3)
    frame(z,[RUBY,AMB]); return z.out(mask(),seed=21)
def candle():
    z=Pane(W,H,2,4.5); rays(z,W/2,330,[[(255,226,120)],[AMB,(252,196,84)],[ORG,(214,72,36)],[VIO,(74,30,120)],[NIGHT,(44,30,110)]],18,(0,74,150,250,390,900))
    z.p([(W/2,196),(W/2+34,290),(W/2+40,340),(W/2+20,384),(W/2,394),(W/2-20,384),(W/2-40,340),(W/2-34,290)],(255,206,74),4); z.p([(W/2,274),(W/2+17,336),(W/2+10,374),(W/2,380),(W/2-10,374),(W/2-17,336)],(255,250,226),3)
    z.p([(W/2-4,390),(W/2+4,390),(W/2+4,416),(W/2-4,416)],(40,24,20),2)
    for k in range(3): y=416+k*92; z.p([(W/2-44,y),(W/2+44,y),(W/2+44,y+92),(W/2-44,y+92)],(CREAM,(255,228,170),CREAM)[k],4)
    z.p([(W/2+44,416),(W/2+58,440),(W/2+58,500),(W/2+50,512),(W/2+44,500)],CREAM,3); z.p([(W/2-104,692),(W/2+104,692),(W/2+70,740),(W/2-70,740)],AMB,4); z.p([(W/2-26,740),(W/2+26,740),(W/2+40,850),(W/2-40,850)],ORG,4); z.p([(W/2-90,850),(W/2+90,850),(W/2+90,H-36),(W/2-90,H-36)],AMB,4)
    frame(z,[COB,AMB]); return z.out(mask(),seed=22)
def train():
    z=Pane(W,H,2,4.5); rays(z,292,262,[[(255,244,200)],[(120,160,220),(96,136,206)],[COB,(40,84,190)],[NIGHT,(24,44,120)],[(18,28,86),NIGHT]],20,(0,54,120,220,350,1000)); z.c(292,262,54,(255,246,208),4)
    for x,y in((120,200),(164,300),(100,372),(214,160),(330,392)): z.p([(x+(13 if i%2==0 else 5)*math.cos(i*PI/4),y+(13 if i%2==0 else 5)*math.sin(i*PI/4)) for i in range(8)],AMB,2.4)
    hills(z,[([(0,470),(70,430),(150,480),(240,425),(330,470),(W,430)],(58,48,140)),([(0,540),(90,505),(200,556),(310,500),(W,548)],(30,96,110)),([(0,640),(140,612),(280,640),(W,606)],GRN)])
    for i in range(3):
        x=46+i*112; z.p([(x,560),(x+106,560),(x+106,652),(x,652)],(RUBY,(196,34,40),RUBY)[i],4); z.p([(x-2,548),(x+108,548),(x+106,560),(x,560)],AMB,3)
        for j in range(3): z.p([(x+8+j*33,574),(x+32+j*33,574),(x+32+j*33,606),(x+8+j*33,606)],(255,224,120),3)
        for j in(24,82): z.c(x+j,664,14,(60,60,90),3.4)
    z.p([(0,680),(W,680),(W,694),(0,694)],AMB,3); 
    for i in range(9): z.p([(i*48,700),(i*48+46,700),(i*48+36,900),(i*48-24,900)],((36,110,70),(60,140,70),(28,90,84))[i%3],3.4)
    z.p([(0,770),(120,748),(260,772),(W,744),(W,H),(0,H)],(36,120,76),4)
    for i,x in enumerate((90,170,250,330)): flowerp(z,x,836+(i%2)*22,34,(CREAM,ROSE)[i%2],AMB,5,i,3)
    frame(z,[SKY,CREAM]); return z.out(mask(),seed=23)
def rings():
    z=Pane(W,H,2,4.5); rays(z,W/2,360,[[(255,226,206),(255,240,214)],[ROSE,(250,186,190)],[RUBY,(206,30,60)],[(130,14,50),RUBY],[VIO,(80,20,90)]],20,(64,110,190,310,440,1000)); z.c(W/2,360,66,(255,240,206),3)
    def ring(cx,cy,r,c):
        for i in range(16): a,b=2*PI*i/16,2*PI*(i+1)/16; z.p([(cx+q*math.cos(t),cy+q*math.sin(t)) for q,t in((r,a),(r,(a+b)/2),(r,b),(r-24,b),(r-24,(a+b)/2),(r-24,a))],c,3)
    ring(W/2-46,380,92,AMB); ring(W/2+46,380,92,(255,206,96))
    z.p([(W/2+46-18,262),(W/2+46+18,262),(W/2+46+30,280),(W/2+46,312),(W/2+46-30,280)],ICE,3.4)
    for s in(-1,1):
        z.p([(W/2+s*6,H-40),(W/2+s*20,760),(W/2+s*70,640),(W/2+s*78,644),(W/2+s*32,764),(W/2+s*20,H-40)],GRN,3)
        for q,g in((700,.5),(780,.9),(850,.6)): z.p(rot([(p*96,v*96) for p,v in leafp(1,.17)],-PI/2+s*(1.1 if g<.8 else .9),W/2+s*24,q),(46,140,84),3)
        x,y=W/2+s*84,596   # a lily
        for i in range(5): z.p(rot([(p*92,v*92) for p,v in leafp(1,.20)],-PI/2+(i-2)*.46+s*.1,x,y+40),(CREAM,(255,250,236))[i%2],3)
        z.c(x,y+34,11,AMB,2.6)
    x,y=W/2,690
    for i in range(5): z.p(rot([(p*88,v*88) for p,v in leafp(1,.20)],-PI/2+(i-2)*.46,x,y+40),ROSE,3)
    z.c(x,y+34,11,AMB,2.6); frame(z,[AMB,VIO]); return z.out(mask(),seed=24)
S=Image.new('RGB',(1720,940),(20,18,26))
for i,(n,f) in enumerate((('organ',organ),('candle',candle),('train',train),('rings',rings))): a=f(); print(n,save(a,'lancet-'+n,82)); S.paste(a.convert('RGB'),(i*430,0),a)
S.save('/tmp/v/l.png')

# loose panes for the initials, oak for the hymn board, limestone for the walls
from scipy.spatial import Voronoi
r=np.random.default_rng(8); P=r.uniform(-80,880,(150,2))
for _ in range(3):
    v=Voronoi(P); P=np.array([v.vertices[v.regions[v.point_region[i]]].mean(0) if -1 not in v.regions[v.point_region[i]] and v.regions[v.point_region[i]] else P[i] for i in range(len(P))])
v=Voronoi(P); z=Pane(800,800,2,5); C=(RUBY,COB,AMB,ROSE,VIO,ORG,SKY,GRN,CREAM,RUBY,COB)
for i in range(len(P)):
    q=v.regions[v.point_region[i]]
    if q and -1 not in q: z.p([tuple(v.vertices[k]) for k in q],C[r.integers(len(C))],4)
save(z.out(None,glow=1.12,seed=31),'panes',80)
Y,X=np.mgrid[:700,:700]; n=G(r.normal(size=(700,700)),(60,3)); n/=n.std(); m=G(r.normal(size=(700,700)),(120,24)); m/=m.std(); f=np.sin((X+m*26)*.09)*.5+.5; k=.80+.12*n*.6+.22*f+.05*m; o=np.stack([118*k,66*k,32*k],2); o*=(.93+.07*(G(r.normal(size=(700,700)),(8,.6))*6)[...,None]); print(save(Image.fromarray(o.clip(0,255).astype('u1')),'oak',72))
w=720; b=np.ones((w,w))*1.; r2=np.random.default_rng(5)
def per(sg): q=G(r2.normal(size=(w,w)),sg,mode='wrap'); return q/q.std()
base=per(60)*.020+per(14)*.012+per(1.2)*.014
for j in range(4):
    y0=j*180; off=(j%2)*180
    for i in range(-1,3): x0=i*360+off; xs=np.arange(x0,x0+360)%w; b[y0:y0+180][:,xs]*=1+r2.uniform(-.035,.03)
L=np.zeros((w,w)); 
for j in range(4): L[j*180:j*180+3]=1; off=(j%2)*180; [L.__setitem__((slice(j*180,j*180+180),slice((i*360+off)%w,(i*360+off)%w+3)),1) for i in range(2)]
L=G(L,1.1,mode='wrap'); hi=np.roll(L,3,0); t=(b+base)*(1-.20*L)+.05*hi; o=np.stack([236*t,226*t,209*t],2); print(save(Image.fromarray(o.clip(0,255).astype('u1')),'stone',74))
S=Image.new('RGB',(1500,740)); [S.paste(Image.open(T+n+'.webp').convert('RGB').resize((490,490)),(i*500,0)) for i,n in enumerate(('panes','oak','stone'))]; S.save('/tmp/v/m.png')
