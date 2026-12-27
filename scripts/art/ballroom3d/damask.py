# damask weave, drawn: one motif, mirrored, half-drop repeat. height map for velvet on satin
from PIL import Image,ImageDraw,ImageFilter; import math
S=3; W,H=480*S,720*S
def bez(p,n=24):
    o=[]
    for i in range(n+1):
        t=i/n; q=[*p]
        while len(q)>1: q=[((1-t)*a[0]+t*b[0],(1-t)*a[1]+t*b[1]) for a,b in zip(q,q[1:])]
        o.append(q[0])
    return o
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
def leaf(x,y,a,l,w,c=255):
    "a pointed leaf from (x,y) at angle a"
    ca,sa=math.cos(a),math.sin(a); f=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca)
    p=bez([(0,0),(l*.25,-w),(l*.7,-w*.9),(l,0)])+bez([(l,0),(l*.7,w*.7),(l*.25,w),(0,0)])
    for cx in (1,-1):
        q=[f(u,v) for u,v in p]; q=[(W/2+cx*(X*S),Y*S) for X,Y in q]; d.polygon(q,fill=c)
    g=[f(u,0) for u in (l*.12,l*.85)]
    for cx in (1,-1): d.line([(W/2+cx*X*S,Y*S) for X,Y in g],fill=0 if c else 255,width=2*S)
U=-math.pi/2
def drop(x,y,a,l,w):
    "a rounded petal, broad near its tip, with a hollow heart"
    ca,sa=math.cos(a),math.sin(a); f=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca)
    for k,c in ((1,255),(.62,0),(.36,255)):
        L=l*(.30+.70*(k**.5)) if k<1 else l; b=l*(1-k)*.42
        p=bez([(b,0),(b+(L-b)*.35,-w*k*.5),(L*1.02-b*.2,-w*k*1.25),(L-b*.5,0)])+bez([(L-b*.5,0),(L*1.02-b*.2,w*k*1.25),(b+(L-b)*.35,w*k*.5),(b,0)])
        for cx in (1,-1): d.polygon([(W/2+cx*X*S,Y*S) for X,Y in (f(u,v) for u,v in p)],fill=c)
# pomegranate palmette
for q,l,w in ((1.92,92,40),(1.44,118,46),(.96,140,50),(.48,158,54),(0,172,56)): drop(0,372,U+q,l,w)
d.pieslice([W/2-46*S,340*S,W/2+46*S,432*S],0,360,fill=255); d.ellipse([W/2-34*S,352*S,W/2+34*S,420*S],fill=0); 
for i in range(3):
    for j in range(-i,i+1,2): d.ellipse([W/2+(j*9-5)*S,(368+i*13)*S,W/2+(j*9+5)*S,(378+i*13)*S],fill=255)
for cx in (1,-1):
    P2=bez([(0,430),(20,500),(95,520),(120,470)])+bez([(120,470),(132,430),(92,418),(84,450)])[1:]; d.line([(W/2+cx*x*S,y*S) for x,y in P2],fill=255,width=11*S,joint='curve')
drop(0,440,-U,84,34)
# acanthus on the ogee band
P=bez([(0,690),(60,640),(215,560),(205,400)],16)+bez([(205,400),(195,250),(60,150),(0,60)],16)[1:]
for cx in (1,-1): d.line([(W/2+cx*x*S,y*S) for x,y in P],fill=255,width=9*S,joint='curve')
for i in range(2,len(P)-2,3):
    (x,y),(x2,y2)=P[i],P[i+1]; t=math.atan2(y2-y,x2-x)
    leaf(x,y,t+.75,58,13); leaf(x,y,t-.75,52,12)
leaf(0,120,U,95,20); leaf(0,120,U+.5,75,16); leaf(0,690,U,70,16); leaf(0,650,U+.8,60,13)
# half-drop: the motif again between
b=Image.new('L',(W,H),0)
for dx in (-W//2,W//2): b.paste(Image.new('L',(1,1)),(0,0)); t=Image.new('L',(W*2,H*2),0)
t=Image.new('L',(W,H),0); s=m.resize((int(W*.5),int(H*.5))); 
def add(im,x,y):
    lay=Image.new('L',(W,H),0); lay.paste(im,(x,y)); return lay
from PIL import ImageChops
for x in (-s.width//2,W-s.width//2):
    for y in (-s.height//2,H-s.height//2): t=ImageChops.lighter(t,add(s,x,y))
o=ImageChops.lighter(m,t).resize((480,720),Image.LANCZOS); o.save('ball/damask.png')
Image.merge('RGB',[o.point(lambda v,a=a,b=b:int(a+(b-a)*v/255)) for a,b in ((92,42),(10,2),(24,8))]).resize((960,1440)).crop((0,0,960,1440)).save('/tmp/dm.png')
