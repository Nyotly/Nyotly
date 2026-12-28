import sys; sys.argv=['x','none']; exec(open('/home/claude/r3d/paper/paper.py').read())
T='/home/claude/nyotly/public/engine/templates/christian-wedding-001/assets/'; import os
def sv(i,n,q=80): i.save(T+n+'.webp',quality=q,method=6); return os.path.getsize(T+n+'.webp')
W=(253,250,243); GOLD=(214,164,72); CORAL=(238,132,96); TEAL=(28,104,114); AQUA=(150,205,196); BLUSH=(250,206,190); NIGHT=(24,58,92)
# scene layers
for q in('','-w'):
    for n in('far','church','water0','boat','water1','water2','palms','lace'): sv(Image.open(O+n+q+'.png'),n+q,72 if n!='lace' else 78)
# the bell: a body, a band cut with crosses and dots, a clapper
def bell():
    w,h=520,620; z=Sheet(w,h); cx=260; pr=[(26,70),(40,84),(62,104),(84,140),(98,190),(108,260),(120,330),(142,392),(176,440),(196,470),(196,498)]
    z.p([(cx-a,b) for a,b in pr]+[(cx+a,b) for a,b in pr[::-1]]); z.p([(cx+(24 if 1 else 0)*0-24,72),(cx-24,30),(cx+24,30),(cx+24,72)]); z.e(cx,30,34,28); z.e(cx,30,16,12,f=0)
    for i in range(9): z.e(cx-168+i*42,470,8,f=0)
    for i in range(7): z.arch(cx-108+i*36,372,15,42,0)
    z.l([(cx-112,300),(cx+112,300)],5,0); z.l([(cx-104,238),(cx+104,238)],5,0); rose(z,cx,268,22,0,255); [leaf(z,cx+s*30,268,46,0 if s>0 else math.pi,.28,0) for s in(-1,1)]; [z.e(cx+s*92,268,5,f=0) for s in(-1,1)]
    for s in(-1,1): leaf(z,cx+s*14,168,58,-.6 if s>0 else math.pi+.6,.3,0); leaf(z,cx+s*10,196,58,.35 if s>0 else math.pi-.35,.3,0)
    b=z.cut('bell',GOLD,(0,16,14,.45),tone=(186,126,44)); z=Sheet(w,h); z.l([(cx,420),(cx,540)],12); z.e(cx,556,34,30); c=z.cut('clap',(160,104,36),(0,12,10,.4)); return b,c
b,c=bell(); sv(b,'bell'); sv(c,'clap')
def night(z,w): [z.e(x,y,r,f=0) for x,y,r in [(R.uniform(40,w-40),R.uniform(40,330),R.uniform(2,6)) for _ in range(46)]]
# light boxes, 800 square: a far sheet and a near sheet each; the light behind them is CSS
w=h=800
z=Sheet(w,h); z.r(0,0,w,h); night(z,w); z.arch(400,560,260,360,0); z.l([(400,200),(400,560)],9); z.l([(272,390),(528,390)],9); z.p([(272,560),(272,430),(330,470),(300,560)]); z.p([(528,560),(528,430),(470,470),(500,560)]); sv(z.cut('box0a',(46,92,132),(0,14,14,.5),tone=(30,64,104)),'box0a')
z=Sheet(w,h); z.p([(0,800),(0,640),(800,640),(800,800)]); z.p([(300,640),(270,560),(530,560),(500,640)]); [z.e(300+i*22,556,15,13) for i in range(10)]; [z.e(320+i*22,538,14,12) for i in range(8)]; [z.e(350+i*22,522,13,11) for i in range(5)]
for x in(150,650): z.p([(x-54,640),(x-46,610),(x+46,610),(x+54,640)]); z.l([(x,610),(x,540)],9); z.e(x,522,13,20)
[z.r(40+i*60,676,72+i*60,684,0) for i in range(12)]; [leaf(z,70+i*66,740,54,-.5+(i%2)*1.0,.32,0) for i in range(11)];
for x,y in((130,120),(670,150),(250,40),(550,60)): z.l([(x,0),(x,y)],3); z.p([(x-26,y),(x-34,y+22),(x-20,y+70),(x+20,y+70),(x+34,y+22),(x+26,y)]); [z.l([(x-14+k*14,y+16),(x-14+k*14,y+58)],5,0) for k in range(3)]
sv(z.cut('box0b',CORAL,(0,16,16,.5),tone=(204,92,66)),'box0b')
z=Sheet(w,h); z.r(0,0,w,h); z.arch(400,720,430,640,0); [z.arch(x,700,86,300,0) for x in(80,720)]; z.e(400,250,1,f=0); 
z2=Sheet(w,h); church(z2,400,700,.80); z.im.paste(255,mask=z2.im); sv(z.cut('box1a',W,(0,14,14,.5),tone=(236,240,234)),'box1a')
z=Sheet(w,h); z.p([(0,800),(0,700),(320,690),(380,560),(420,560),(480,690),(800,700),(800,800)]); [ (rose(z,x,y,r),) for x,y,r in((60,690,58),(150,730,46),(740,690,58),(650,730,46),(230,760,36),(570,760,36),(30,600,40),(770,600,40))]; [leaf(z,x,y,90,a,.3) for x,y,a in((90,640,-1.1),(710,640,-2.0),(180,700,-.7),(620,700,-2.4),(40,560,-1.3),(760,560,-1.8))]; sv(z.cut('box1b',TEAL,(0,16,16,.5),tone=(16,74,84)),'box1b')
z=Sheet(w,h); z.p([(0,620)]+[(x,560-40*math.sin(x*.008)) for x in range(0,801,10)]+[(800,620)]); palm(z,120,640,420,60,.9); palm(z,700,640,470,-70,.95); z.p([(0,800),(0,612)]+[(x,612+5*math.sin(x*.06)) for x in range(0,801,8)]+[(800,800)]); [z.l([(x+t,y+2*math.sin(t*.2)) for t in range(0,60,6)],3,0) for x,y in [(R.uniform(0,740),R.uniform(636,690)) for _ in range(14)]]; sv(z.cut('box2a',AQUA,(0,14,14,.46),tone=(84,168,168)),'box2a')
z=Sheet(w,h); z.p([(20,800),(60,650),(740,650),(780,800)]); [z.e(60+i*40,652,20,16) for i in range(18)]; [z.r(400-a,650-b,400+a,650-b+c_) for a,b,c_ in((110,70,72),(82,132,66),(54,186,58))]; [z.e(400-100+i*25,582,8,f=0) for i in range(9)]; [z.e(400-72+i*24,520,7,f=0) for i in range(7)]; [z.e(400-42+i*21,466,6,f=0) for i in range(5)]; rose(z,400,440,34); 
for x in(160,250,560,650): z.p([(x-26,650),(x-4,640),(x-4,590),(x-26,560),(x-24,520),(x+24,520),(x+26,560),(x+4,590),(x+4,640),(x+26,650)])
z.l([(x,70+90*math.sin(math.pi*x/800)) for x in range(0,801,20)],4); [z.p([(x-26,y),(x+26,y),(x,y+58)]) for x,y in [(50+i*78,70+90*math.sin(math.pi*(50+i*78)/800)) for i in range(10)]]; [leaf(z,90+i*70,740,56,-.5+(i%2),.32,0) for i in range(10)]; sv(z.cut('box2b',(252,226,190),(0,16,16,.5),tone=(240,196,150)),'box2b')
# one rose, five rings of petals
def ring(n,r0,r1,wd,name,col,tone):
    z=Sheet(520,520); P=[]
    for t in np.linspace(0,2*math.pi,720): u=((t*n/(2*math.pi))%1)*2-1; rr=r1*(.70+.30*(1-abs(u)**2.6)**.5)*(1-.035*math.cos(u*3.1)); P.append((260+rr*math.cos(t),260+rr*math.sin(t)))
    z.p(P)
    for i in range(n):
        a=2*math.pi*i/n; z.l([(260+r0*1.2*math.cos(a),260+r0*1.2*math.sin(a)),(260+r1*.70*math.cos(a),260+r1*.70*math.sin(a))],3.4,0); m=a+math.pi/n; [z.l([(260+q*r1*math.cos(m+d*.5),260+q*r1*math.sin(m+d*.5)) for q,d in((.62,k_*.16),(.80,k_*.20))],2.4,0) for k_ in(-1,0,1)]
    sv(z.cut(name,col,(0,10,10,.42),tone=tone),name)
for k,(n,r0,r1,wd,c0) in enumerate(((9,70,240,.44,(255,250,244)),(8,60,196,.50,(254,234,222)),(7,48,152,.58,(250,212,196)),(6,34,108,.70,(243,178,156)),(5,18,66,.86,(236,142,116)))): ring(n,r0,r1,wd,f'rose{k}',c0,tuple(v*.95 for v in c0))
# a dove, a leaf and a star for the mobile
z=Sheet(320,240); z.p([(18,118),(60,92),(98,92),(132,110),(158,60),(206,18),(262,10),(238,52),(250,64),(226,86),(232,100),(204,120),(262,140),(306,130),(292,160),(302,182),(250,176),(196,186),(142,182),(96,158),(62,132),(40,130)]); z.e(72,108,4,f=0); [z.l([(166+i*20,104-i*9),(196+i*17,46-i*8)],4,0) for i in range(3)]; [z.l([(232+i*3,150+i*8),(286,146+i*14)],3,0) for i in range(3)]; sv(z.cut('dove',W,(0,9,8,.4)),'dove')
# the lace that lies over a photograph
z=Sheet(960,720); z.r(0,0,960,720); cx,cy=480,360
for r,n,s in((60,10,15),(112,16,17),(168,22,18),(224,28,18),(282,34,17),(340,42,17),(398,50,16),(456,58,16),(514,64,15),(572,70,15)):
    for i in range(n): a=2*math.pi*(i+(r//56%2)*.5)/n; x,y=cx+r*math.cos(a),cy+r*math.sin(a); (z.e(x,y,s*.8,f=0) if (r//56)%3==0 else leaf(z,x-s*1.1*math.cos(a),y-s*1.1*math.sin(a),s*2.3,a,.40,0) if (r//56)%3==1 else z.p([(x+s*math.cos(a+q*math.pi/2)*(1.1 if q%2==0 else .6),y+s*math.sin(a+q*math.pi/2)*(1.1 if q%2==0 else .6)) for q in range(4)],0))
z.e(cx,cy,28,f=0); z.e(cx,cy,14); sv(z.cut('doily',W,(0,10,12,.5)),'doily',74)
# the land and the lake as sheets of contour
cols=((232,246,240),(190,226,216),(120,186,180),(54,142,148),(20,92,104))
for k in range(1,5):
    z=Sheet(900,900); L=[(x,(150+k*62)+70*math.sin(x*.006+.6)+26*math.sin(x*.015+k*.5)-k*5) for x in range(0,901,12)]; Rr=[(x,(790-k*52)+58*math.sin(x*.005+2.4)+24*math.sin(x*.013+1-k*.4)) for x in range(900,-1,-12)]; z.p(L+Rr); sv(z.cut(f'map{k}',cols[k],(0,-10,10,.38)),f'map{k}',72)
def photo(layers,box,size,name,glow=(255,240,200)):
    w,h=900,1700; t=np.linspace(0,1,h)[:,None,None]; y,x=np.mgrid[:h,:w]; g=np.exp(-(((x-w/2)/(w*.42))**2+((y-h*.50)/(h*.26))**2))[...,None]; im=(np.array([126,196,204.])*(1-t)+np.array([255,226,186.])*t)*(1-g)+np.array(glow)*g; B=Image.fromarray(im.clip(0,255).astype('u1')).convert('RGBA'); [B.alpha_composite(Image.open(O+n+'.png')) for n in layers]; i=B.convert('RGB').crop(box).resize(size,1); sv(i,name,80); sv(i.resize((800,round(800*size[1]/size[0])),1),name+'-800',78)
photo(('far','church','water0','boat','water1','water2'),(60,1060,860,1660) and (70,900,850,1485),(1200,900),'photo-lake'); photo(('far','church','water0'),(150,320,750,770),(1200,900),'photo-spires')
B=Image.new('RGBA',(1200,900),(28,104,114,255)); 
for (x,y,s,a) in((600,440,1.35,0),(180,250,.9,20),(1030,230,.95,50),(230,730,.85,70),(980,720,1.0,110)):
    for k in range(5): p=Image.open(O+f'rose{k}.png').rotate(a+k*23,3); q=int(520*s); p=p.resize((q,q),1); B.alpha_composite(p,(max(0,x-q//2),max(0,y-q//2))) if x-q//2>=0 and y-q//2>=0 else B.paste(p,(x-q//2,y-q//2),p)
i=B.convert('RGB'); sv(i,'photo-roses'); sv(i.resize((800,600),1),'photo-roses-800')
V=Image.new('RGB',(1600,1250),(255,220,160)); 
for k in range(3):
    b=Image.new('RGBA',(800,800),(255,214,140)); [b.alpha_composite(Image.open(O+f'box{k}{q}.png')) for q in 'ab']; V.paste(b.convert('RGB').resize((400,400)),(k*410,0))
for n,x,y,s in(('bell',1240,0,.6),('clap',1240,0,.6),('dove',1240,400,1),('doily',0,420,.55)): p=Image.open(O+n+'.png'); p=p.resize((int(p.width*s),int(p.height*s)),1); V.paste(p,(x,y),p)
b=Image.new('RGB',(900,900),cols[0]); [b.paste(Image.open(O+f'map{k}.png'),(0,0),Image.open(O+f'map{k}.png')) for k in range(1,5)]; V.paste(b.resize((400,400)),(560,420))
for k,n in enumerate(('photo-lake','photo-spires','photo-roses')): V.paste(Image.open(T+n+'.webp').convert('RGB').resize((520,390)),(k*530,840))
V.save('/tmp/v/x.png'); print(sum(os.path.getsize(T+f) for f in os.listdir(T))//1024,'KB')
