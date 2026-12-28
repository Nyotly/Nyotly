# Clear bar ice drawn from a height field: bevelled slab, melted ripples, trapped air, and a sheet of frost for the outside
import numpy as np; from PIL import Image, ImageFilter
W,H=900,760; rg=np.random.default_rng(5); y,x=np.mgrid[:H,:W].astype(float); st=lambda a,b,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
def noise(s,seed,o=4,sx=1,sy=1):
    r=np.random.default_rng(seed); a=np.zeros((H,W)); k=1.
    for i in range(o):
        n=max(2,int(W/s*2**i*sx)),max(2,int(H/s*2**i*sy)); a+=k*np.asarray(Image.fromarray(r.random((n[1],n[0])).astype('f4')).resize((W,H),Image.BICUBIC)); k*=.5
    return a/sum(.5**i for i in range(o))-.5
M=26; R=70; wob=noise(260,1,3)*26; qx=np.abs(x-W/2)-(W/2-M-R); qy=np.abs(y-H/2)-(H/2-M-R); d=-(np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-R)+wob*.5
A=st(0,2.5,d); b=np.clip(d/62,0,1); h=np.sqrt(1-(1-b)**2)*62+noise(230,2,3)*46+noise(70,3,3,1,1)*9; gy,gx=np.gradient(h); n=np.dstack([-gx,-gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
def lamp(v,s): v=np.array(v,float); v/=np.linalg.norm(v); q=np.clip((n*(v+np.array([0,0,1.]))/np.linalg.norm(v+np.array([0,0,1.]))).sum(2),0,1); return q**s
hi=lamp((-.75,-.85,.55),90)*1.25+lamp((.9,-.3,.5),60)*.55+lamp((.2,1.,.35),46)*.40; warm=lamp((.55,.95,.5),50)*.75; edge=np.exp(-d/9)*.62+np.exp(-((d-46)/9)**2)*.20*(.4+noise(90,4,3)*2)
air=np.zeros((H,W))
for i in range(520):
    s=rg.random(); cx,cy=(rg.normal(95,34) if s<.36 else rg.normal(W-95,34) if s<.72 else rg.uniform(60,W-60)),(rg.uniform(70,H-60) if s<.72 else rg.normal(H-84,24)); r=rg.uniform(.8,3.4); l=r*rg.uniform(1,4.5); y0,y1,x0,x1=[int(v) for v in(max(0,cy-l-3),min(H,cy+l+3),max(0,cx-r-3),min(W,cx+r+3))]
    if y1<=y0 or x1<=x0: continue
    q=np.hypot((x[y0:y1,x0:x1]-cx)/r,(y[y0:y1,x0:x1]-cy)/l); air[y0:y1,x0:x1]=np.maximum(air[y0:y1,x0:x1],(st(1.1,.8,q)*.30+st(1.05,.85,q)*st(.45,.9,q)*.5)*rg.uniform(.4,1))
cr=np.abs(noise(420,8,4)); crack=np.exp(-(cr/.0035)**2)*st(.0,.12,noise(300,9,2)+.02)*.40; cloud=np.clip(noise(200,11,5)*2.2+.2,0,1)*st(190,20,d)*.30
hi=np.clip(hi,0,1.3); a=np.clip(.10+hi+warm*.7+edge+air+cloud,0,1); c=np.ones((H,W,3))*np.array([.86,1.,.95]); c=c*(1-(warm*.8)[...,None].clip(0,1))+np.array([1,.76,.42])*(warm*.8)[...,None].clip(0,1); c=np.where((hi>.4)[...,None],1,c)
body=st(0,60,d)*.0; im=np.dstack([np.clip(c,0,1),a*A]); I=Image.fromarray((im*255).astype('u1'),'RGBA'); O='/home/claude/nyotly/public/engine/templates/wedding-cocktail-001/assets/'; I.save(O+'ice.webp',quality=78,method=6)
f=np.clip(.80+noise(9,21,3)*1.1+noise(60,24,3)*.35+noise(300,22,3)*.7,0,1); fern=0; F=Image.fromarray((np.dstack([np.ones((H,W,3))*np.array([.90,1,.97]),np.clip(f*.88,0,.95)*st(4,22,d)])*255).astype('u1'),'RGBA').resize((600,507),Image.LANCZOS); F.save(O+'frost.webp',quality=60,method=6)
S=Image.new('RGB',(1500,760),(5,58,49)); S.paste(I,(0,0),I); S.paste(F,(890,0),F); S.save('/tmp/s/a.png')
