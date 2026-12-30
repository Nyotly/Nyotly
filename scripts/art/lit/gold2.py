from lib import *
O='/tmp/lit/'
# hourglass: frame and glass; the sand stays live in the page
vb='0 0 260 380'; W,H=780,1140; M=lambda s,st=0:mask(s,vb,W,H,st); yy,xx=np.mgrid[0:H,0:W]; c=blank(W,H)
bulb=M('<path d="M46 40H214Q214 140 138 190Q214 240 214 340H46Q46 240 122 190Q46 140 46 40Z"/>'); d=nd.distance_transform_edt(bulb>.5); e=sm(26,0,d); hw=np.maximum(1,np.array([np.count_nonzero(bulb[i]>.5)/2 for i in range(H)]))[:,None]; u=(xx-390)/hw
al=bulb*(.05+.5*e**1.6+.62*sm(.07,.02,np.abs(u+.70))*sm(0,.2,np.abs(yy/H-.5))+.3*sm(.05,.01,np.abs(u-.62))); over(c,np.dstack([np.ones((H,W,3))*hexc('#fff3d8'),np.clip(al,0,1)]))
for X in (30,230): over(c,metal(M(f'<path d="M{X-6} 40H{X+6}V340H{X-6}ZM{X-9} 96h18v9h-18ZM{X-9} 275h18v9h-18ZM{X-10} 186h20v9h-20Z"/>'),16,k=1.1))
for y0 in (10,336): over(c,metal(M(f'<path d="M22 {y0}H238Q244 {y0+3} 244 {y0+8}H16Q16 {y0+3} 22 {y0}ZM10 {y0+9}H250V{y0+23}H10ZM16 {y0+24}H244Q244 {y0+31} 238 {y0+33}H22Q16 {y0+31} 16 {y0+24}Z"/>'),15,k=1.15))
save(c,O+'ret.webp',(520,760),84)
# two masks: gilt and black velvet with a gilt edge
vb='-8 -26 316 164'; W,H=948,492; M=lambda s,st=0:mask(s,vb,W,H,st); sh='M150 40Q190 6 262 14Q300 20 292 66Q280 128 214 126Q172 124 150 88Q128 124 86 126Q20 128 8 66Q0 20 38 14Q110 6 150 40Z'; ey='M52 68Q84 34 124 72Q88 98 52 68ZM248 68Q216 34 176 72Q212 98 248 68Z'; yy,xx=np.mgrid[0:H,0:W]
for k in range(2):
    c=blank(W,H); fe=[]
    for (q,s0) in [('M150 44Q158 6 206-20',9),('M150 44Q146 4 98-20',9),('M150 44Q152 6 154-22',8)]:
        over(c,metal(M(f'<path d="{q}"/>',s0),14,GOLD if k else [(0,'#1a0406'),(.4,'#7a1020'),(.7,'#d8485a'),(1,'#ffd8d8')],bump=np.sin(xx/3.2+yy/2.4)*1.6,k=1.1))
    f=np.clip(M(f'<path d="{sh}"/>')-M(f'<path d="{ey}"/>'),0,1); fl=np.sin(xx/17+6*np.sin(yy/60))*np.sin(yy/15+4*np.sin(xx/70))*2.2
    over(c,metal(f,52,k=.8,bump=fl,gain=1.0) if k else cloth(f,52,np.ones((H,W,3))*hexc('#1a1420')*(1+.22*noise(W,H,3,2,5))[...,None],k=.9,amb=.5))
    ed=np.clip(M(f'<path d="{sh}"/>',7)+M(f'<path d="{ey}"/>',5),0,1); over(c,metal(ed,9,k=1.3,bump=np.sin((xx+yy)/4.2)*1.2)); g=M('<path d="M150 50l9 13-9 15-9-15Z"/>'); over(c,metal(g,14,[(0,'#2a0208'),(.4,'#a80e2a'),(.75,'#ff6a7a'),(1,'#ffffff')],k=1.2)); save(c,O+f'nakaab{k}.webp',(600,311),84)
# crown cap from above
S=520; y,x=np.mgrid[0:S,0:S]; X,Y=(x-S/2)/(S/2-6),(y-S/2)/(S/2-6); R=np.hypot(X,Y); A=np.arctan2(Y,X); ed=.955+.045*np.cos(A*21); m=sm(ed+.008,ed-.008,R); t=sm(.72,.95,R); nx=X/np.maximum(R,.01)*(t*.9)+-np.sin(A)*np.sin(A*21)*.6*t; ny=Y/np.maximum(R,.01)*(t*.9)+np.cos(A)*np.sin(A*21)*.6*t; nx-=X*.12*(1-t); ny-=Y*.12*(1-t); n=np.stack([nx,ny,np.ones_like(X)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); c=ramp(studio(n)*.8,[(0,'#030202'),(.35,'#17120c'),(.62,'#4a3c26'),(.85,'#c8b490'),(1,'#fff8e4')]); ring=sm(.015,.005,np.abs(R-.60)); k=np.abs(((A+np.pi/2)/(2*np.pi/5)+.5)%1-.5)*2; star=sm(.01,0,R-.46*(.40+.60*(1-k)**1.15)); f=((((A+np.pi/2)/(2*np.pi/10))%1)>.5); g=np.clip(ring+star,0,1)[...,None]; c=c*(1-g)+ramp(.62+star*(f*.3-.14)-.2*Y,GOLD)*g; save(np.dstack([c,m]),O+'cap.webp',(260,260),84)
# shaker and glass
W,H=360,600; vb='0 0 90 150'
def body(prof,cols):
    y,x=np.mgrid[0:H,0:W].astype(float); ys,rs=zip(*prof); r=nd.gaussian_filter1d(np.interp(np.arange(H),ys,rs),2.5,mode='nearest'); dr=np.gradient(r); X=(x-W/2)/np.maximum(r[:,None],1); m=sm(1,1-2/np.maximum(r[:,None],3),np.abs(X))*(r[:,None]>2); nx=np.clip(X,-1,1); n=np.stack([nx,np.broadcast_to(-dr[:,None]*.8,nx.shape),np.sqrt(1-nx*nx)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); v=.16+.9*sm(.16,.05,np.abs(nx+.52))+.38*sm(.06,.02,np.abs(nx+.2))+.62*sm(.09,.03,np.abs(nx-.68))+.18*sm(.3,0,np.abs(nx-.25))-.15*n[...,1]; return np.dstack([ramp(v,cols),m])
c=body([(8,0),(12,34),(22,42),(78,44),(90,40),(96,60),(112,88),(200,118),(214,122),(226,124),(230,130),(236,124),(560,90),(578,86),(584,0)],GOLD); yy=np.mgrid[0:H,0:W][0]; c[...,:3]*=(1-.55*sm(3,0,np.abs(yy-92))-.55*sm(3,0,np.abs(yy-231)))[...,None]; save(c,O+'shaker.webp',(180,300),84)
