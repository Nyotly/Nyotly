import numpy as np; from PIL import Image
st=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); fr=lambda x:x-np.floor(x); mix=lambda a,b,t:a+(b-a)*t
def h(x,y): return fr(np.sin(x*127.1+y*311.7)*43758.5453)
def no(x,y): i,j=np.floor(x),np.floor(y); f,g=x-i,y-j; f=f*f*(3-2*f); g=g*g*(3-2*g); return mix(mix(h(i,j),h(i+1,j),f),mix(h(i,j+1),h(i+1,j+1),f),g)
fb=lambda x,y:no(x,y)*.55+no(x*2.1,y*2.1)*.28+no(x*4.3,y*4.3)*.17
#        zenith          horizon         sun            sand lit        sand shade      road           dune far        light
KEY=np.array([[(.30,.36,.58),(1.,.66,.44),(1.,.86,.62),(.93,.60,.38),(.58,.31,.29),(.27,.21,.26),(.70,.42,.42)],
[(.10,.46,.62),(.74,.90,.88),(1.,.98,.86),(1.,.80,.50),(.84,.56,.30),(.34,.33,.36),(.93,.72,.48)],
[(.27,.12,.36),(1.,.46,.16),(1.,.80,.32),(.92,.42,.18),(.45,.14,.20),(.20,.12,.20),(.56,.18,.24)],
[(.012,.03,.10),(.07,.15,.28),(.95,.95,.86),(.11,.15,.25),(.04,.06,.14),(.045,.055,.10),(.05,.08,.17)]])
def frame(W,H,d,dist,hz=.42,curve=1.):
    y,x=np.mgrid[:H,:W].astype(float); u=(x-W/2)/W*(W/min(W,H*.62)); v=(hz*H-y)/min(W,H*.62); q=d*3; i=int(min(2,np.floor(q))); C=mix(KEY[i],KEY[i+1],st(0,1,q-i)); ni=max(0,min(1,(d-.80)/.2))
    sx=.16; sy=[.06,.62,.10,.55]; sy=mix(sy[i],sy[i+1],st(0,1,q-i)); R=[.17,.055,.24,.05]; R=mix(R[i],R[i+1],st(0,1,q-i)); V=np.maximum(v,0)
    sky=mix(C[1],C[0],(1-np.exp(-V*2.3))[...,None]); r=np.hypot(u-sx,v-sy); sky=sky+(np.exp(-r*3.2)*.40*(1-ni*.7))[...,None]*C[2]; sky=mix(sky,C[2],st(R+.004,R-.004,r)[...,None]); 
    if ni>0: s=st(.985,1.,h(np.floor(x/3),np.floor(y/3)))*ni*st(.02,.3,V); sky=sky+s[...,None]
    bands=0
    for k,(a,f,o) in enumerate(((.10,1.3,3.),(.055,2.4,9.))): ht=a*(fb(u*f+o+dist*.0006*(k+1),np.full_like(u,o))*1.5-.28); sky=mix(sky,mix(C[6],C[4],k*.55)*(1+.18*(fb(u*7,v*30)-.5))[...,None],st(.002,-.002,v-ht)[...,None])
    z=.62/np.maximum(1e-3,-v); zz=np.minimum(z,90); c=curve*(.42*np.sin((zz+dist)*.045)+.30*np.sin((zz+dist)*.019+1.)-(.42*np.sin(dist*.045)+.30*np.sin(dist*.019+1.)))*zz*.16; X=u*z-c; w=zz+dist
    rip=fb(X*1.1+3,w*.9)*.6+.4*np.sin(X*5+w*2.+fb(X*.7,w*.3)*9)*np.exp(-zz*.13); g=mix(C[4],C[3],np.clip(.48+.42*rip,0,1)[...,None]); g=g*(1-.10*st(.55,.7,fb(X*.35,w*.12))[...,None])
    e=np.abs(X); aa=.004*z+.002; on=lambda a,b:st(aa,-aa,np.maximum(a-e,e-b)); ro=C[5]*(1+.22*(no(X*30,w*12)-.5)+.10*np.exp(-((e-.42)/.13)**2))[...,None]; ro=mix(ro,C[3]*.92,(st(.72,1.05,e+.30*fb(X*2,w*.7)))[...,None]*.75)
    g=mix(g,ro,on(-1,1.)[...,None]); wh=mix(np.array([.97,.93,.82]),C[5]*2,ni*.45); g=mix(g,wh,(on(.86,.91)*.85)[...,None]); da=st(.0,.03,fr(w/3.2))*st(.55,.52,fr(w/3.2)); g=mix(g,wh,(on(-1,.035)*da*.95)[...,None])
    g=g+ (ni*np.exp(-((X-.0)/(.35+z*.16))**2)*np.exp(-z*.16)*1.0)[...,None]*np.array([1,.86,.58])*mix(.32,g*3,.6)
    haze=1-np.exp(-z*.035); g=mix(g,C[1],(haze*.80)[...,None]); im=np.where((v>0)[...,None],sky,g)
    # poles and shrubs
    sp=7.; 
    for k in range(9,-1,-1):
        zk=(k+1)*sp-(dist%sp); idx=np.floor(dist/sp)+k+1; ck=curve*(.42*np.sin((zk+dist)*.045)+.30*np.sin((zk+dist)*.019+1.)-(.42*np.sin(dist*.045)+.30*np.sin(dist*.019+1.)))*zk*.16
        px=u*zk-ck; py=v*zk+.62; hz2=(1-np.exp(-zk*.035))*.8; aa=.006*zk
        a=np.minimum.reduce([np.maximum(abs(px+1.75)-.035,np.maximum(py-2.35,-py)),np.maximum(abs(px+1.75)-.36,abs(py-2.14)-.03),np.maximum(abs(px+1.75)-.27,abs(py-1.90)-.03),np.maximum(abs(abs(px+1.75)-.30)-.02,abs(py-2.20)-.05)]); im=mix(im,mix(C[4]*.45,C[1],hz2),st(aa,-aa,a)[...,None])
        ox=1.9+1.6*h(idx,3.); si=1 if h(idx,7.)>.35 else -1; rr=.20+.26*h(idx,5.); s=np.hypot((px-si*ox)/1.25,(py-rr*.75))-rr*(.72+.45*no(px*9+idx,py*9)); s=np.maximum(s,-py); col=mix(np.array([.42,.44,.20])*C[3]*1.25,C[4]*.6,st(rr*1.2,.0,py)[...,None]); im=mix(im,mix(col,C[1],hz2),st(aa,-aa,s)[...,None])
    return Image.fromarray((np.clip(im,0,1)*255).astype('u1'))
if __name__=='__main__':
    S=Image.new('RGB',(1990,1060)); [S.paste(frame(390,844,d,z).resize((490,1060)),(k*498,0)) for k,(d,z) in enumerate(((0.02,3),(.34,40),(.68,95),(.99,140)))]; S.save('/tmp/s/a.png')
