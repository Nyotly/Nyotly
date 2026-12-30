# Cuttack silver filigree (tarkasi): peacock dish, boat, round plaque, locket
import math; from kit import *
from kala import mk,STL,BK,IV
SV=K('#2a2e3c','#7c88a0','#c4cede','#f0f4fa','#ffffff')
def curl(cx,cy,r,a0,turn,dr=.13,n=40):
    p=[]
    for i in range(n+1):
        t=i/n; rr=r*(1-t*(1-dr)); a=a0+turn*t*2*math.pi; p.append(f'{"M" if not i else "L"}{cx+rr*math.cos(a):.1f} {cy+rr*math.sin(a):.1f}')
    return ''.join(p)
W=lambda L,d,w=2.4,s=0:L(f'<path d="{d}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',2.2,SV,1.15,.7,w,0,.3,2)
def beads(L,pts,r=2.2): L(''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>' for x,y in pts),3,SV,1.2,.7,0,0,.3,1)
def mor():
    M,g,L=mk(1200,1200,400,400); c=(200,250)
    ring=[(200+186*math.cos(a),200+186*math.sin(a)) for a in np.linspace(0,2*math.pi,97)[:-1]]
    W(L,'M200 8A192 192 0 1 1 199.9 8Z',4); W(L,'M200 22A178 178 0 1 1 199.9 22Z',2.6); beads(L,ring,3)
    d=''
    for k in range(48):
        a=k/48*2*math.pi; d+=curl(200+170*math.cos(a),200+170*math.sin(a),8,a,1.4)
    W(L,d,1.7)
    for j in range(11):
        a=math.radians(-172+j*16.4); L0=138 if j%2 else 146; tx,ty=c[0]+L0*math.cos(a),c[1]+L0*math.sin(a)*1.06-14; nx,ny=-math.sin(a),math.cos(a); q=lambda t,o:(c[0]+(tx-c[0])*t+nx*o,c[1]-20+(ty-c[1]+20)*t+ny*o)
        A,B,C,D=q(.45,15),q(.95,24),q(.95,-24),q(.45,-15); W(L,f'M{c[0]} {c[1]-20}C{A[0]:.0f} {A[1]:.0f} {B[0]:.0f} {B[1]:.0f} {tx:.0f} {ty:.0f}C{C[0]:.0f} {C[1]:.0f} {D[0]:.0f} {D[1]:.0f} {c[0]} {c[1]-20}',2.8)
        e=q(.82,0); d=curl(*e,11,a,2.2,.1); 
        for t in (.36,.48,.6): 
            for s in (1,-1): u=q(t,s*6.5); d+=curl(*u,5.4,a+(0 if s>0 else math.pi),1.3)
        W(L,d,1.6); beads(L,[e],4)
    L('<path d="M158 296Q150 236 186 214Q202 202 200 176Q198 150 178 150L152 160L170 140Q182 122 204 128Q228 138 224 172Q220 204 236 224Q258 258 240 300Q200 330 158 296Z"/>',14,SV,.9,.5,0,.03,.5,6)
    W(L,curl(200,262,26,0,2.4,.1)+curl(176,284,12,1,1.6)+curl(224,284,12,2,1.6)+curl(204,222,10,0,1.6),2); beads(L,[(192,146)],4)
    W(L,'M196 128L186 104M202 126L200 100M208 128L214 104',2.2); beads(L,[(186,102),(200,98),(214,102)],4)
    W(L,'M180 306V336M220 306V336M164 340H236',3.4); W(L,''.join(curl(120+i*20,348,9,math.pi if i%2 else 0,1.5) for i in range(9)),2)
    save(g,O+'mor-chandi.webp',(760,760),86)
def boita():
    M,g,L=mk(1200,1080,400,360)
    W(L,'M20 226Q60 300 130 306H286Q352 298 384 206Q340 236 300 240H104Q56 244 20 226Z',4); W(L,'M46 250H360M66 274H342',2.4); d=''
    for i in range(17): d+=curl(84+i*15,257,7,math.pi*(i%2),1.4)
    for i in range(13): d+=curl(106+i*15,290,8,math.pi*(i%2),1.5)
    W(L,d,1.7); beads(L,[(60+i*14,240+max(0,abs(i-10)-7)*-3) for i in range(21)],2.6)
    for x,h,w in ((130,150,64),(222,196,84),(304,132,54)):
        W(L,f'M{x} 238V{238-h-16}',4.4); W(L,f'M{x-w/2} {238-h}Q{x+w*.72} {238-h*.62} {x-w/2} {238-24}Q{x-w*.1} {238-h*.52} {x-w/2} {238-h}Z',3); d=''
        for r in range(int(h/24)):
            for q in range(2): d+=curl(x-w*.06+q*12,238-34-r*22,7,r+q*3,1.5)
        W(L,d,1.6); W(L,f'M{x} {238-h-14}L{x+26} {238-h-8}L{x} {238-h}',2.4)
    save(g,O+'boita-chandi.webp',(720,648),86)
def thali():
    M,g,L=mk(1080,1080,360,360); L('<circle cx="180" cy="180" r="112"/>',14,SV,.75,.35,0,.05,.4,4)
    W(L,'M180 10A170 170 0 1 1 179.900 10Z',4.6); W(L,'M180 60A120 120 0 1 1 179.900 60Z',3.6); beads(L,[(180+170*math.cos(a),180+170*math.sin(a)) for a in np.linspace(0,2*math.pi,73)[:-1]],3.4); d=e=''
    for k in range(24):
        a=k/24*2*math.pi; d+=curl(180+138*math.cos(a),180+138*math.sin(a),13,a,1.8,.1); b=a+math.pi/24; e+=curl(180+157*math.cos(b),180+157*math.sin(b),7,b+3,1.4)
    W(L,d,2.1); W(L,e,1.7); beads(L,[(180+120*math.cos(a),180+120*math.sin(a)) for a in np.linspace(0,2*math.pi,61)[:-1]],2.2)
    save(g,O+'thali-chandi.webp',(720,720),86)
if __name__=='__main__': [globals()[n]() for n in sys.argv[1:]]
