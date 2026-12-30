from lib import *
W,H=720,460; yy,xx=np.mgrid[0:H,0:W].astype(float); T=np.zeros((H,W)); u=1-yy/H; r=np.random.default_rng(3)
wx=(blur(np.random.default_rng(1).standard_normal((H*2,W)),30)[:H]*30*46)*(u**.8); 
for i in range(34):
    cx=r.uniform(30,W-30); w=r.uniform(24,62); h=r.uniform(.45,1.02)*(1-.45*abs(cx/W-.5)*2); ph=r.uniform(0,6); c=cx+wx+np.sin(u*7+ph)*20*u; d=np.abs(xx-c)/(w*np.clip(1-(u/h),0,1)**.75+1e-3); T=np.maximum(T,np.clip(1-d,0,1)**.8*np.clip(1.15-u/h,0,1))+np.clip(1-d,0,1)*np.clip(1-u/h,0,1)*.09
T=blur(np.clip(T,0,1.6),1.6); t=np.clip(T/1.25,0,1); c=ramp(t,[(0,'#5a0800'),(.22,'#c22a04'),(.45,'#ff7a12'),(.7,'#ffc63e'),(1,'#fffbe0')]); a=sm(.02,.34,t); o=np.dstack([c,a])
for i in range(40): add(o,glow(5,'#ffd070',1.5)*0,0,0)
save(o,'/tmp/lit/aag.webp',(560,358),80)
