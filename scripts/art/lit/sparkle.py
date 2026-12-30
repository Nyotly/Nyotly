from lib import *
O='/tmp/lit/'
# the mirror ball
S=960; y,x=np.mgrid[0:S,0:S]; X=(x-S/2)/(S/2-8); Y=(y-S/2)/(S/2-8); r2=X*X+Y*Y; m=sm(1.004,.996,np.sqrt(r2)); Z=np.sqrt(np.clip(1-r2,0,1))
rows=21; lat=np.arcsin(np.clip(Y,-1,1)); ri=np.floor((lat/np.pi+.5)*rows).astype(int).clip(0,rows-1); latc=((ri+.5)/rows-.5)*np.pi; cols=np.maximum(6,np.round(2*rows*np.cos(latc))).astype(int); lon=np.arctan2(X,Z+1e-9)+.13*ri
cf=(lon/(2*np.pi)+.5)*cols; ci=np.floor(cf); lonc=((ci+.5)/cols-.5)*2*np.pi-.13*ri; key=(ri*97+ci.astype(int)*31)%4096; R=np.random.default_rng(5); j=R.standard_normal((4096,2))*.27; tint=R.random((4096,)); 
la=latc+j[key,0]; lo=lonc+j[key,1]; n=np.stack([np.cos(la)*np.sin(lo),np.sin(la),np.cos(la)*np.cos(lo)],-1); rx,ry,rz=2*n[...,2]*n[...,0],2*n[...,2]*n[...,1],2*n[...,2]**2-1
base=.1+.34*sm(-.5,1,-ry); c=ramp(base,[(0,'#0c0630'),(.3,'#3a2a86'),(.6,'#9aa4e6'),(1,'#f4f6ff')])
for (a,b,q,col,p) in [(-.5,-.62,.34,'#ffffff',1.5),(.72,-.3,.2,'#ff5fb0',1.25),(-.85,.32,.22,'#3fe4f6',1.1),(.35,.72,.28,'#ff7ac0',.8),(.1,-.95,.3,'#fff2c0',1),(-.2,.55,.18,'#ffe04a',.75),(.6,.25,.13,'#ffffff',.9),(-.15,-.1,.12,'#ffffff',.7)]:
    d=np.sqrt((rx-a)**2+(ry-b)**2+(rz-np.sqrt(max(0,1-a*a-b*b))*.6)**2*.25); c+=(sm(q*1.9,q*.6,d)*p)[...,None]*hexc(col)
c*=(.72+.5*tint[key])[...,None]; fr=cf-ci; fy=((lat/np.pi+.5)*rows)%1; wpx=np.cos(latc)*2*np.pi/cols*np.maximum(np.cos(lon-.13*ri),.05)*(S/2); g=np.minimum(np.minimum(fr,1-fr)*wpx,np.minimum(fy,1-fy)*np.pi/rows*(S/2)*np.maximum(np.cos(lat),.1)); c*=sm(.4,2.4,g)[...,None]*.82+.18; c+=(sm(3.4,1.6,g)*sm(.5,1.6,g)*.16)[...,None]
c*=(.34+.66*sm(0,.62,Z))[...,None]; ball=np.dstack([c,m])
save(ball,O+'gola.webp',(560,560),86)
# star glints on the ball are drawn in css
# fireworks: three bursts
def burst(S,cols,seed,arms=70,grav=.13):
    r=np.random.default_rng(seed); a=np.zeros((S,S,3)); 
    for i in range(arms):
        th=2*np.pi*(i+r.random()*.7)/arms; v=(.78+.22*r.random())*(1 if i%3 else .62); col=hexc(cols[i%len(cols)]); N=130
        for k in range(N):
            t=k/N; rr=v*(1-np.exp(-2.6*t))/(1-np.exp(-2.6)); px=S/2+np.cos(th)*rr*S*.40; py=S/2+np.sin(th)*rr*S*.40+grav*t*t*S*.42
            br=(t**1.3)*(.35+.65*r.random()) if t<.93 else 2.2
            xi,yi=int(px),int(py)
            if 1<xi<S-2 and 1<yi<S-2: a[yi,xi]+=col*br*2.2+(br>1.8)*1.4
    core=blur(a,1.1)*2.6+blur(a,3.4)*5+blur(a,11)*9; core+=blur(np.eye(1)[0,0]*np.zeros((S,S,3)),0); y,x=np.mgrid[0:S,0:S]; d=np.hypot(x-S/2,y-S/2)/(S/2); core+=(np.exp(-(d/.09)**2)*.9)[...,None]*hexc('#fff4d8')+(np.exp(-(d/.5)**2)*.16)[...,None]*hexc(cols[0]); al=np.clip(core.max(-1),0,1); rgb=core/np.maximum(core.max(-1,keepdims=True),1e-4); rgb=rgb+np.clip(core-1,0,1)*.7; return np.dstack([np.clip(rgb,0,1),al])
for i,(cs,sd) in enumerate([(['#ff4fa0','#ff9ad0','#ffd0e8'],1),(['#ffcf4a','#fff0b8','#ff9a3d'],2),(['#35e0f2','#b8f6ff','#9b6bff'],3)]): save(burst(700,cs,sd,[72,84,64][i]),O+f'phool{i+1}.webp',(520,520),78)
# the city over the water
W,H=1500,1500; hz=1120; yy,xx=np.mgrid[0:H,0:W]; t=yy/hz
sky=ramp(t,[(0,'#0b0626'),(.35,'#1f0f55'),(.62,'#4a1d84'),(.82,'#a03a9c'),(.95,'#f07aa0'),(1,'#ffb48a')]); cl=noise(W,H,260,5,4); cl=blur(cl,3); st=sm(.1,1.5,cl+.35*np.sin(yy/90+cl))*sm(.25,.6,t)*sm(1.05,.8,t); sky=sky*(1-st[...,None]*.42)+hexc('#ff9ac0')*st[...,None]*.2; r=np.random.default_rng(8); stars=np.zeros((H,W)); stars[r.integers(0,760,520),r.integers(0,W,520)]=r.random(520)**3*3; sky+=(blur(stars,1)*5)[...,None]; im=solid(sky)
for L,(n,lo,hi,col,haze,lit) in enumerate([(46,90,330,'#5a2a86',.55,.1),(34,120,480,'#34165f',.26,.3),(24,90,400,'#1a0b3c',.0,.46)]):
    x0=-20
    while x0<W:
        w=int(r.integers(44,104)*(1+.22*L)); h=int(r.integers(lo,hi)*(1 if r.random()>.2 else 1.25)); y0=hz-h+L*16; a,b=max(0,x0),min(W,x0+w)
        if b>a:
            sh=np.linspace(.75,1.3,b-a)[None,:,None]; col_=hexc(col)*sh; seg=im[y0:hz+L*16,a:b,:3]; q=np.linspace(0,1,seg.shape[0])[:,None,None]; seg[:]=col_*(1-haze*.5*q)+hexc('#ff8ab0')*haze*q*.55; seg[:2]+=.12
            if r.random()>.55: 
                mx=(a+b)//2; k=int(r.integers(18,70)); im[y0-k:y0,mx-1:mx+2,:3]=hexc(col); add(im,glow(16,'#ff3a5a',2),mx-16,y0-k-16)
            sx,sy=9+L*2,13+L*3
            for wy in range(y0+12,hz+L*16-10,sy):
                for wx in range(a+6,b-7,sx):
                    if r.random()<lit*(.4+.6*(r.random()>.3)): c_=hexc(['#ffd98a','#ffe9c0','#ffb46a','#8fd8ff','#ff8ac8'][r.choice(5,p=[.42,.26,.16,.09,.07])]); im[wy:wy+5+L*2,wx:wx+4+L,:3]=c_*(.6+.6*r.random())
        x0+=w+int(r.integers(-6,16))
lights=np.clip(im[...,:3]-.62,0,1); im[...,:3]+=blur(lights,5)*1.7+blur(lights,20)*2.2
base=hz+30; ref=im[base-(H-base):base,:, :3][::-1]; ref=nd.gaussian_filter(ref,(16,2.2,0)); ry_=np.arange(H-base)[:,None]; sh=(np.sin(ry_*.55+3*np.sin(xx[:H-base]*.013+ry_*.05))*(3+ry_*.03)).astype(int); ref=np.take_along_axis(ref,np.clip(xx[:H-base]+sh,0,W-1)[...,None].repeat(3,2),1); im[base:,:,:3]=ref*.74*np.linspace(1,.42,H-base)[:,None,None]+hexc('#150830')*.25; im[base-3:base+2,:,:3]=hexc('#ffc890')*.5
save(im[...,:3],O+'shehar.webp',(1100,1100),72,.008)
