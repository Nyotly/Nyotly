# Bodhi leaves, candles, books and one white thread, for the Buddhist wedding. No image of the Buddha.
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
import numpy as np
k=sys.argv[1]; spp=int(sys.argv[2]); sc=float(sys.argv[3]) if len(sys.argv)>3 else 1; O='/home/claude/r3d/bodhi/'+k+('' if sc==1 else '-t')+'.png'; s=reset(); s.view_settings.look='AgX - Punchy'
def half(t):   # half width of the leaf at t (0 stem, .78 shoulder of the tip, 1 end of the long tip)
    return .52*math.sin(PI*min(1,(t/.74))**.62)**.82 if t<.70 else .0
OUT=[(0,.0),(.03,.20),(.08,.36),(.16,.49),(.26,.545),(.38,.52),(.50,.43),(.60,.315),(.68,.20),(.74,.115),(.80,.060),(.88,.030),(.96,.014),(1,.002)]
def wid(t):
    for (a,x),(b,y) in zip(OUT,OUT[1:]):
        if a<=t<=b: q=(t-a)/(b-a); return x+(y-x)*q
    return 0
wid2=lambda t:(wid(max(0,t-.02))+2*wid(t)+wid(min(1,t+.02)))/4 if 0<t<1 else wid(t)
VE=[.05,.13,.21,.30,.39,.48,.57]
def leafpic(col,vein,path):   # colour map: a green leaf with its veins
    N=1024; y,x=np.mgrid[:N,:N]/(N-1.); u=(x-.5)*1.2; t=y; img=np.zeros((N,N,3)); from numpy.random import default_rng; r=default_rng(4)
    def bl(z,n):
        for _ in range(n): z=(z+np.roll(z,1,0)+np.roll(z,-1,0)+np.roll(z,1,1)+np.roll(z,-1,1))/5
        return z
    n=bl(r.normal(size=(N,N)),60); n/=n.std(); c=np.array(col)[None,None]*(1+.10*n[...,None]); v=np.exp(-(np.abs(u)/(.0085*(1.15-t)))**2)
    for q in VE:
        d=t-(q+np.abs(u)*(.62+.25*q)-(u*u)*.55); v=np.maximum(v,np.exp(-(d/.0040)**2)*np.clip(1-np.abs(u)*1.3,0,1)); 
    cell=bl(np.abs(bl(r.normal(size=(N,N)),4)),1); cell=(cell/cell.max()); c*= (1-.35*np.clip(cell*2-.4,0,1))[...,None]; m=v[...,None]; img=c*(1-m)+np.array(vein)*m; im=bpy.data.images.new('l',N,N); a=np.ones((N,N,4)); a[...,:3]=np.clip(img,0,1); im.pixels.foreach_set(a.astype('f').ravel()); im.pack(); return im
def leafmat(col,vein):
    m=mat('leaf',(1,1,1),.34,Coat_Weight=.25,Coat_Roughness=.3); n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexImage'); t.image=leafpic(col,vein,''); n.links.new(t.outputs[0],b.inputs['Base Color']); tr=n.nodes.new('ShaderNodeBsdfTranslucent'); n.links.new(t.outputs[0],tr.inputs[0]); mx=n.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.32; o=n.nodes['Material Output']; n.links.new(b.outputs[0],mx.inputs[1]); n.links.new(tr.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o.inputs[0]); bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; n.links.new(t.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal']); return m
def leaf(m,curl=.16,seed=0,L=2.6):   # hangs from the origin along -Y
    r=random.Random(seed); ph=r.random()*6; nu,nv=33,90; v=[];f=[];uv=[]
    for j in range(nv):
        t=j/(nv-1); w=wid2(t)
        for i in range(nu):
            q=i/(nu-1)*2-1; x=q*w; z=curl*abs(q)**1.6*w*1.4+.05*math.sin(t*7+ph+q*2)*abs(q)-.45*curl*t*t*1.6; notch=.055*(1-abs(q))**2*(1 if t<.02 else 0)
            yy=t-(.10*abs(q)**1.5*(1-min(1,t/.22)) if t<.22 else 0); v.append((x*L*.62*1.25,-yy*L,z*L*.7)); uv.append((q*w/1.2+.5,t))
    for j in range(nv-1):
        for i in range(nu-1): a=j*nu+i; f.append((a,a+1,a+nu+1,a+nu))
    d=mesh('leaf',v,f,m,link=False); l=d.uv_layers.new(); [setattr(l.data[li],'uv',uv[d.loops[li].vertex_index]) for li in range(len(d.loops))]; o=inst(d,(0,0,0)); return o
def tube(P,r,m,seg=8):
    V=[];F=[];n=len(P)
    for i,p in enumerate(P):
        d=(Vector(P[min(n-1,i+1)])-Vector(P[max(0,i-1)])).normalized(); u=d.orthogonal().normalized() if i==0 else (u0-d*u0.dot(d)).normalized(); u0=u; w=d.cross(u)
        for q in range(seg): t=2*PI*q/seg; V.append(tuple(Vector(p)+(u*math.cos(t)+w*math.sin(t))*r))
    for i in range(n-1):
        for q in range(seg): a=i*seg+q; b=i*seg+(q+1)%seg; F.append((a,b,b+seg,a+seg))
    return mesh('t',V,F,m)
def rope(P,r,m,ply=3,tw=9.):   # spun cotton: strands wound round each other
    n=len(P); L=[0]
    for a,b in zip(P,P[1:]): L.append(L[-1]+(Vector(b)-Vector(a)).length)
    for k_ in range(ply):
        Q=[]
        for i,p in enumerate(P):
            d=(Vector(P[min(n-1,i+1)])-Vector(P[max(0,i-1)])).normalized(); u=d.orthogonal().normalized() if i==0 else (u0-d*u0.dot(d)).normalized(); u0=u; w=d.cross(u); t=L[i]/r/tw*2*PI+2*PI*k_/ply; Q.append(tuple(Vector(p)+(u*math.cos(t)+w*math.sin(t))*r*.52))
        tube(Q,r*.60,m,7)
def smooth(C,n=400):
    C=[Vector(c) for c in C]; o=[]; m=len(C)-1
    for i in range(n):
        x=i/(n-1)*m; a=min(m-1,int(x)); t=x-a; p0,p1,p2,p3=C[max(0,a-1)],C[a],C[a+1],C[min(m,a+2)]; o.append(tuple(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)))
    return o
cot=mat('cot',(.95,.94,.91),.8,Sheen_Weight=.5,bump=(60,.25)); G1=((.20,.46,.10),(.66,.80,.36))
def cloth(col,z=0,S=30):
    m=mat('cloth',col,.92,Sheen_Weight=.35); n=m.node_tree; w=n.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=34; w2=n.nodes.new('ShaderNodeTexWave'); w2.bands_direction='Y'; w2.inputs['Scale'].default_value=34; a=n.nodes.new('ShaderNodeMath'); a.operation='ADD'; n.links.new(w.outputs[1],a.inputs[0]); n.links.new(w2.outputs[1],a.inputs[1]); b=n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.12; n.links.new(a.outputs[0],b.inputs['Height']); n.links.new(b.outputs[0],n.nodes['Principled BSDF'].inputs['Normal']); N=90; v=[((i/N-.5)*S,(j/N-.5)*S,z+.16*noise.noise(Vector((i/N*5,j/N*5,0)))) for j in range(N+1) for i in range(N+1)]; return mesh('c',v,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(N) for i in range(N)],m)
if k in('leafa','leafb'):
    o=leaf(leafmat((.20,.48,.10) if k=='leafa' else (.30,.52,.10),G1[1]),.17 if k=='leafa' else .13,3 if k=='leafa' else 8); tube(smooth([(0,0,0),(.03,.25,.03),(-.02,.6,.0)],20),.022,mat('st',(.45,.42,.16),.5)); world((.75,.86,1),.6); light('AREA',(-3,3,5),420,(1,.95,.86),2,target=(0,-1.2,0)); light('AREA',(3,-3,-3),160,(1,.92,.7),3,target=(0,-1.2,0)); c=cam((0,-1.02,9),(0,-1.02,0),50); c.data.type='ORTHO'; c.data.ortho_scale=3.5; render(O,int(760*sc),int(1160*sc),spp,alpha=True)
elif k=='photo-leaf':
    cloth((.06,.17,.36)); m=leafmat(G1[0],G1[1]); a=leaf(m,.14,3); a.location=(-.9,1.35,.42); a.rotation_euler=(.03,.05,-.42); b=leaf(m,.12,8); b.location=(1.0,1.30,.46); b.rotation_euler=(.03,-.05,.46)
    rope(smooth([(-6,2.2,.24),(-3.4,1.9,.26),(-1.5,1.75,.36),(-.9,1.42,.52),(-.2,1.62,.42),(.05,1.05,.36),(-.42,.72,.36),(-.25,1.35,.46),(.3,1.65,.48),(1.0,1.36,.60),(1.7,1.8,.38),(3.6,1.6,.26),(6,2.3,.24)],900),.058,cot); world((.55,.7,1),.35); light('AREA',(-4,4,6),950,(1,.93,.82),1.6,target=(0,0,0)); cam((0,-3.9,6.2),(0,.12,.2),56,f=3.6); render(O,int(1200*sc),int(900*sc),spp)
elif k=='photo-lamps':
    cloth((.72,.80,.88)); wx=mat('wx',(.96,.95,.92),.45,Subsurface_Weight=.4); f=mat('f',(1,.7,.3),.5,Emission_Color=(1,.62,.24,1),Emission_Strength=40); bk=mat('w',(.1,.08,.06),.8); pet=mat('pet',(.97,.97,.98),.5,Subsurface_Weight=.2); mid=mat('mid',(.95,.66,.12),.6)
    for x,y,h in((-1.5,.9,1.7),(-.6,1.5,2.3),(.5,1.2,1.35),(1.5,1.6,1.9)):
        o=lathe('can',smoothprof([(.0005,0),(.30,0),(.30,.05),(.295,h-.05),(.27,h),(.10,h-.05),(.0005,h-.06)],4),wx,40); o.location=(x,y,.1); o=lathe('wk',[(.016,h-.08),(.016,h+.10),(.0005,h+.10)],bk,8); o.location=(x,y,.1); o=lathe('fl',smoothprof([(.0005,h+.04),(.05,h+.12),(.062,h+.2),(.03,h+.36),(.0005,h+.5)],6),f,20); o.location=(x,y,.1); light('POINT',(x,y-.2,h+.45),95,(1,.64,.30),.1)
    F=flower2('wh',[(9,.05,0,.44,.17,.12,.35,.10,.10),(8,.03,.03,.36,.15,.55,.35,.05,.1),(6,.02,.05,.26,.11,.95,.35,.0,.1)],pet,3); C=spheremesh('m',.09,mid)
    for i in range(16): x=R.uniform(-2.8,2.8); y=R.uniform(-1.8,.4); inst(F,(x,y,.16),(R.uniform(-.25,.25),R.uniform(-.25,.25),R.random()*6),R.uniform(.7,1.05)); inst(C,(x,y,.24))
    world((.30,.42,.75),.5); light('AREA',(-4,-5,5),420,(.7,.82,1),3,target=(0,0,0)); cam((0,-6.4,3.0),(0,.55,1.05),48,f=2.8); render(O,int(1200*sc),int(900*sc),spp)
elif k=='photo-books':
    cloth((.80,.52,.16)); cols=[(.10,.26,.48),(.86,.84,.78),(.13,.34,.26),(.62,.16,.12),(.92,.66,.20)]; z=.1; pg=mat('pg',(.93,.90,.82),.8)
    for i,(w,d,h,a) in enumerate(((3.5,2.5,.42,.06),(3.2,2.3,.34,-.10),(3.3,2.2,.50,.03),(2.8,2.0,.30,.16),(2.6,1.9,.38,-.05))):
        m=mat('bk%d'%i,cols[i],.55,bump=(40,.06))
        for bx in((0,0,z,w,d,.045,m),(0,0,z+h-.045,w,d,.045,m),(0,-d/2+.02,z,w,.05,h,m),(0,.04,z+.045,w-.12,d-.14,h-.09,pg)): x,y,zz,bw,bd,bh,mm=bx; o=mesh('b',[(p*bw/2+x,q*bd/2+y,zz+r_*bh) for p in(-1,1) for q in(-1,1) for r_ in(0,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mm,False); o.rotation_euler=(0,0,a)
        z+=h+.01
    T=z+.06; rope(smooth([(-6,-1.6,.2),(-2.6,-1.75,.2),(-.5,-1.72,.2),(-.3,-1.52,.4),(-.3,-1.45,1.2),(-.3,-1.18,T-.1),(-.28,-.9,T),(-.05,-.2,T+.03),(.4,.30,T+.35),(1.15,.35,T+.32),(1.0,-.15,T+.10),(.1,-.12,T+.08),(-.8,-.3,T+.30),(-1.35,.15,T+.30),(-.8,.35,T+.16),(0,-.02,T+.10),(.35,-.6,T+.04),(.45,-1.1,T-.02),(.5,-1.45,1.4),(.52,-1.55,.5),(.7,-1.8,.2),(3,-2.0,.2),(6,-1.4,.2)],1200),.055,cot); m=leafmat(G1[0],G1[1]); a=leaf(m,.10,3,1.5); a.location=(1.9,-1.6,.40); a.rotation_euler=(.1,.1,.9)
    world((.8,.86,1),.45); light('AREA',(-4,-3,6),620,(1,.94,.84),1.8,target=(0,0,1)); cam((1.4,-7.2,4.6),(0,-.1,1.0),52,f=4); render(O,int(1200*sc),int(900*sc),spp)
print('DONE',k)
