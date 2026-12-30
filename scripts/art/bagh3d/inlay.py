# marble inlay: a border and a field of eight-point stars, drawn as stone would be cut
from PIL import Image, ImageDraw; import math, numpy as np
S=2048; k=3; W=S
def star(n,R,r,cx,cy,rot=0): return [(cx+(R if i%2==0 else r)*math.cos(rot+math.pi*i/n),cy+(R if i%2==0 else r)*math.sin(rot+math.pi*i/n)) for i in range(2*n)]
def base(w,h,seed):
    r=np.random.default_rng(seed); import scipy.ndimage as N
    q=lambda s:(lambda z:(z-z.mean())/z.std())(N.gaussian_filter(r.normal(size=(h//4,w//4)),s,mode='wrap')); f=q(26)*.6+q(9)*.3; v=np.abs(q(16)+.35*q(5)); vein=np.exp(-v*9)*.16; g=np.clip(.945+f*.018-vein,0,1); a=np.stack([g*1.0,g*.985,g*.962],2); return Image.fromarray((a*255).clip(0,255).astype('uint8')).resize((w,h),1)
G=(24,92,72); R_=(190,64,92); O=(214,168,86); L=(232,150,160)
def field(p,w,h,step,seed=1):
    im=base(w,h,seed); d=ImageDraw.Draw(im)
    for j in range(-1,h//step+2):
        for i in range(-1,w//step+2):
            x,y=i*step+step/2,j*step+step/2
            d.polygon(star(8,step*.40,step*.40*.765,x,y,math.pi/8),fill=G); d.polygon(star(8,step*.36,step*.36*.765,x,y,math.pi/8),fill=(246,241,232)); d.polygon(star(8,step*.24,step*.105,x,y),fill=R_); d.ellipse([x-step*.055,y-step*.055,x+step*.055,y+step*.055],fill=O)
            X,Y=x+step/2,y+step/2; d.polygon([(X,Y-step*.2),(X+step*.2,Y),(X,Y+step*.2),(X-step*.2,Y)],fill=O); d.polygon([(X,Y-step*.15),(X+step*.15,Y),(X,Y+step*.15),(X-step*.15,Y)],fill=(246,241,232)); d.polygon(star(4,step*.11,step*.045,X,Y),fill=G)
            for (dx,dy) in((1,0),(0,1)): a,b=x+dx*step/2,y+dy*step/2; d.ellipse([a-step*.045,b-step*.045,a+step*.045,b+step*.045],fill=L)
    im.save(p)
def border(p,w,h,seed=2):   # a creeper that repeats: stem, leaves, roses
    im=base(w,h,seed); d=ImageDraw.Draw(im); d.rectangle([0,h*.06,w,h*.10],fill=G); d.rectangle([0,h*.90,w,h*.94],fill=G); d.rectangle([0,h*.125,w,h*.14],fill=O); d.rectangle([0,h*.86,w,h*.875],fill=O)
    P=w/4; pts=[(x,h/2+math.sin(x/P*2*math.pi)*h*.17) for x in range(-10,w+20,4)]; d.line(pts,fill=G,width=int(h*.022),joint='curve')
    for i in range(9):
        x=i*P/2-0; s=1 if i%2 else -1; cx=x+P*.25; cy=h/2+ (h*.17)*(1 if i%2==0 else -1); R=h*.155
        for q in range(8): a=q*math.pi/4+.2; d.ellipse([cx+math.cos(a)*R*.55-R*.42,cy-(1 if i%2==0 else -1)*h*.02+math.sin(a)*R*.55-R*.42,cx+math.cos(a)*R*.55+R*.42,cy-(1 if i%2==0 else -1)*h*.02+math.sin(a)*R*.55+R*.42],fill=R_ if q%2 else L)
        d.ellipse([cx-R*.28,cy-(1 if i%2==0 else -1)*h*.02-R*.28,cx+R*.28,cy-(1 if i%2==0 else -1)*h*.02+R*.28],fill=O)
        for t in(-1,1):
            lx,ly=x+t*P*.06,h/2; an=.9*t*s; l=h*.20; poly=[(lx+math.cos(an)*l*u-math.sin(an)*l*.24*math.sin(math.pi*u)*sg,ly+math.sin(an)*l*u+math.cos(an)*l*.24*math.sin(math.pi*u)*sg) for sg,us in((1,[z/10 for z in range(11)]),(-1,[1-z/10 for z in range(11)])) for u in us]; d.polygon(poly,fill=(52,128,92))
    im.save(p)
D='/home/claude/r3d/bagh/'; field(D+'field.png',2048,2048,256); border(D+'border.png',2048,256)
