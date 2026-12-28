# turmeric paste: height maps lit like something wet; splashes, hand prints and a finger's smear. Written for the Thapa design.
import numpy as np; from PIL import Image; from scipy import ndimage as N
rng=np.random.default_rng(5); O='/home/claude/r3d/haldi/'
def noise(s,sc,seed): r=np.random.default_rng(seed).normal(size=(s,s)); q=N.gaussian_filter(r,sc,mode='wrap'); return q/q.std()
def lit(h,mask,name,size,base=(252,190,26),deep=(222,134,8)):
    "h: height; mask: 0..1 cover"
    gy,gx=np.gradient(N.gaussian_filter(h,1.1)); k=5.5; n=np.dstack([-gx*k,-gy*k,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); L=np.array([-.45,-.62,.64]); L/=np.linalg.norm(L); d=np.clip(n@L,0,1); H=L+np.array([0,0,1.]); H/=np.linalg.norm(H); sp=np.clip(n@H,0,1)**46
    t=np.clip(h/(np.percentile(h[mask>.5],92)+1e-6),0,1)[...,None]; col=np.array(deep)*(1-t)+np.array(base)*t; rgb=col*(.58+.60*d[...,None])+sp[...,None]*np.array([255,240,190])*.62
    a=np.clip(mask,0,1); im=Image.fromarray(np.dstack([rgb.clip(0,255),a*255]).astype('u1'),'RGBA').resize(size if isinstance(size,tuple) else (size,size),1); im.save(O+name+'.png'); return im
def splash(seed,S=900,arms=17,core=.20,name='s'):
    r=np.random.default_rng(seed); y,x=np.mgrid[:S,:S]/S-.5; f=np.zeros((S,S)); ang=np.sort(r.uniform(0,2*np.pi,arms))
    def blob(cx,cy,q,p=2.0): return np.exp(-(((x-cx)**2+(y-cy)**2)/(q*q))**(p/2)*1.4)
    th=np.arctan2(y,x); rr=np.hypot(x,y)/(core*(1+.10*np.sin(3*th+seed)+.07*np.sin(5*th+seed*2)+.04*np.sin(9*th))); f+=1.1/(1+np.exp((rr-1.0)*24))
    for a in ang:
        L=core+r.gamma(2.2,.055); L=min(L,.45); w=r.uniform(.012,.034); m=int(L/.008); 
        for i in range(m): t=i/m; q=w*(1.25-.95*t)+.004; f+=.55*blob(np.cos(a)*L*t,np.sin(a)*L*t,q)
        e=r.uniform(.016,.036); f+=1.15*blob(np.cos(a)*L,np.sin(a)*L,e)
        for j in range(r.integers(0,3)): d=L+r.uniform(.03,.10); b=a+r.normal(0,.07); q=r.uniform(.005,.015); f+=1.1*blob(np.cos(b)*d,np.sin(b)*d,q) if d<.48 else 0
    f*=1+.05*noise(S,14,seed); m=1/(1+np.exp(-(f-.42)*26)); h=np.sqrt(np.clip(f-.36,0,1.0))*13+m*noise(S,11,seed+9)*.34+m*noise(S,34,seed+3)*1.3; h=N.gaussian_filter(h,2.6); return lit(h,m,name,640)
ims=[splash(s,name=f'splash{i+1}',arms=a,core=c) for i,(s,a,c) in enumerate(((3,17,.19),(8,22,.15),(21,13,.23),(34,26,.12)))]
def print_(name,flip,seed,wet=1.):
    H=Image.open('/home/claude/r3d/hand/hand.png').crop((90,60,900,1190)); a=np.asarray(H)[...,3]/255.; g=np.asarray(H.convert('L')).astype(float)
    if flip: a=a[:,::-1]; g=g[:,::-1]
    S=a.shape; d=N.distance_transform_edt(a>.5); 
    # skin that touches the wall: pads press, the hollow of the palm and the joints hardly do
    q=N.gaussian_filter(g,9); q=(q-q[a>.5].mean())/q[a>.5].std(); n1=noise(max(S),20,seed)[:S[0],:S[1]]; n2=noise(max(S),2.2,seed+1)[:S[0],:S[1]]
    pr=np.clip(d/16,0,1)*1.0+.30*np.clip(q,-1.6,1.6)+.20*n1+.05*n2; yy,xx=np.mgrid[:S[0],:S[1]]; cx=S[1]*(.41 if not flip else .59); hollow=np.exp(-(((xx-cx)/120)**2+((yy-S[0]*.66)/130)**2)); pr-=.85*hollow; 
    w=np.clip((((xx-S[1]*(.40 if not flip else .60))/(S[1]*.40))**2*.16+yy/S[0]-.87)/.035,0,1); pr-=3*w     # the wrist never touches
    m=1/(1+np.exp(-(pr-.42)*9)); m=N.gaussian_filter(m,.9); h=m*2.2+np.clip(6-abs(d-7),0,6)*.50*m+n1*1.1*m; return lit(N.gaussian_filter(h,3.2),m*wet,name,(486,678))
P=[print_('print-l',False,4),print_('print-r',True,11)]
# a long smear by a finger, fading at its end
S=(260,1000); y,x=np.mgrid[:S[0],:S[1]]; n=noise(1000,3,2)[:260]; st=N.gaussian_filter1d(np.random.default_rng(4).normal(size=(260,1)),2.4,axis=0); st/=st.std(); c=130+14*np.sin(x/190.); u=(y-c)/74; edge=1-abs(u)**3; fade=np.clip((1000-x)/520,0,1)**.7*np.clip(x/40,0,1); q=edge*1.0+.32*st*(.5+x/900)+.10*n-(1-fade)*1.25; m=1/(1+np.exp(-(q-.32)*12)); h=m*2.0+st*m*.5+np.clip(1-abs(abs(u)-.86)*7,0,1)*3*m+.3*noise(1000,16,8)[:260]*m; lit(N.gaussian_filter(h,1.6),m,'smear',(900,234))
W=Image.new('RGB',(1900,1420),(250,243,230)); X=0
for i,im in enumerate(ims): W.paste(im.resize((470,470)),(i*475,0),im.resize((470,470)))
for i,im in enumerate(P): W.paste(im,(i*520+40,500),im)
s=Image.open(O+'smear.png'); W.paste(s.resize((800,208)),(1090,640),s.resize((800,208))); W.save('/tmp/v/paste.jpg')
