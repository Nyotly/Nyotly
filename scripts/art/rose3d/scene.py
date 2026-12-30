# A stone nave with a rose window. dark: before the light comes; lit: the sun is behind the glass (its colours are laid on by the page)
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; m_=sys.argv[2]; spp=int(sys.argv[3]); sc=float(sys.argv[4]) if len(sys.argv)>4 else 1; W=k=='w'; O='/home/claude/r3d/rose/'; r=random.Random(4)
s=reset(); st=mat('stone',(.70,.62,.52),.86,bump=(26,.16)); ramp(st,[(.30,(.56,.49,.40)),(.55,(.72,.64,.53)),(.75,(.82,.75,.64))],3.2,detail=9)
def blocks(m,bw,bh,axis):   # courses of ashlar
    n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexBrick'); t.inputs['Scale'].default_value=1; t.inputs['Brick Width'].default_value=bw; t.inputs['Row Height'].default_value=bh; t.inputs['Mortar Size'].default_value=.012; t.inputs['Mortar Smooth'].default_value=.4
    t.inputs['Color1'].default_value=(1,1,1,1); t.inputs['Color2'].default_value=(.80,.80,.80,1); t.inputs['Mortar'].default_value=(.42,.42,.42,1); g=n.nodes.new('ShaderNodeTexCoord'); p=n.nodes.new('ShaderNodeSeparateXYZ'); q=n.nodes.new('ShaderNodeCombineXYZ'); n.links.new(g.outputs['Object'],p.inputs[0]); n.links.new(p.outputs[axis[0]],q.inputs[0]); n.links.new(p.outputs[axis[1]],q.inputs[1]); n.links.new(q.outputs[0],t.inputs[0])
    x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; l=b.inputs['Base Color'].links[0]; n.links.new(l.from_socket,x.inputs[6]); n.links.new(t.outputs[0],x.inputs[7]); n.links.new(x.outputs[2],b.inputs['Base Color'])
    bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.03; n.links.new(t.outputs[0],bp.inputs['Height']); o=b.inputs['Normal'].links[0].from_node; n.links.new(o.outputs[0],bp.inputs['Normal']); n.links.new(bp.outputs[0],b.inputs['Normal']); return m
wall=blocks(st.copy(),.95,.46,(0,2)); side=blocks(st.copy(),.95,.46,(1,2)); flo=blocks(st.copy(),1.1,1.1,(0,1)); flo.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.34
wood=mat('oak',(.17,.085,.04),.42,bump=(14,.12)); ramp(wood,[(.35,(.11,.05,.022)),(.65,(.26,.14,.065))],2.2); gold=mat('gold',(.90,.62,.26),.26,1); wax=mat('wax',(.95,.90,.78),.45,Subsurface_Weight=.4); red=mat('runner',(.30,.03,.06),.9,Sheen_Weight=.5)
HW=5.2 if W else 3.05; Y1=0; CZ=8.7; RR=2.35; D=16; SP=7.0
def prism(pts,y0,y1,m,smooth=False):
    n=len(pts); v=[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts]; f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; return mesh('p',v,f,m,smooth)
def pointed(hw,sp,top,n=26):   # a pointed arch outline from left springing to right
    h=top-sp; R_=(hw*hw+h*h)/(2*hw); a1=math.asin(min(1,h/R_)); L=[(-hw+R_-R_*math.cos(a1*i/n),sp+R_*math.sin(a1*i/n)) for i in range(n+1)]; return L+[(-x,z) for x,z in L[-2::-1]]
# the end wall, a ring of quads round the window
N=96; ring=[(RR*math.cos(2*PI*i/N),CZ+RR*math.sin(2*PI*i/N)) for i in range(N)]; X=HW+3; far=[]
for i in range(N):
    a=2*PI*i/N; c,q=math.cos(a),math.sin(a); t=min(X/abs(c) if abs(c)>1e-6 else 1e9,((15-CZ) if q>0 else CZ)/abs(q) if abs(q)>1e-6 else 1e9); far.append((c*t,CZ+q*t))
mesh('wall',[(x,0,z) for x,z in ring]+[(x,0,z) for x,z in far],[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)],wall,False)
mold=st
def torus(R_,rr,y,z=CZ,x=0,m=mold,seg=120):
    v=[];f=[]
    for i in range(seg):
        a=2*PI*i/seg
        for j in range(12): b=2*PI*j/12; q=R_+rr*math.cos(b); v.append((x+q*math.cos(a),y+rr*math.sin(b),z+q*math.sin(a)))
    for i in range(seg):
        for j in range(12): f.append((i*12+j,((i+1)%seg)*12+j,((i+1)%seg)*12+(j+1)%12,i*12+(j+1)%12))
    return mesh('t',v,f,m)
for R_,rr,y in((RR+.02,.10,-.02),(RR+.22,.13,-.06),(RR+.46,.09,-.03),(RR-.10,.07,.16)): torus(R_,rr,y)
mesh('reveal',[(q[0],y,q[1]) for y in(0,.6) for q in ring],[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)],st)
# tracery: twelve petals, twelve small rounds, an eye
def bar(a,b,w,y=.18):
    dx,dz=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dz); nx,nz=-dz/L*w,dx/L*w; v=[]
    for p in(a,b): v+=[(p[0]+nx,y+.09,CZ+p[1]+nz),(p[0]+nx*.5,y-.06,CZ+p[1]+nz*.5),(p[0]-nx*.5,y-.06,CZ+p[1]-nz*.5),(p[0]-nx,y+.09,CZ+p[1]-nz)]
    mesh('b',v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],st,False)
torus(.46,.06,.17,m=st,seg=60)
for i in range(12):
    a=2*PI*i/12+PI/12; bar((.46*math.cos(a),.46*math.sin(a)),(1.52*math.cos(a),1.52*math.sin(a)),.045)
    b=2*PI*i/12; torus(.335,.045,.17,CZ+1.88*math.sin(b),1.88*math.cos(b),st,40)
    P=[]   # the round head of each petal
    for q in range(17): t=PI*q/16; c=1.33; w=.335; P.append(((c+w*math.sin(t))*math.cos(b)-(-w*math.cos(t))*math.sin(b),(c+w*math.sin(t))*math.sin(b)+(-w*math.cos(t))*math.cos(b)))
    for u,v in zip(P,P[1:]): bar(u,v,.042)
# floor, side walls, piers, ribs
mesh('floor',[(-9,-D-14,0),(9,-D-14,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],flo,False)
for sx in(-1,1): mesh('sw',[(sx*HW*1.05,-D-14,0),(sx*HW*1.05,0,0),(sx*HW*1.05,0,SP+.3),(sx*HW*1.05,-D-14,SP+.3)],[(0,1,2,3)],side,False)
def arch(y,hw,top,w=.34,d=.55):
    I=[(-hw,0)]+pointed(hw,SP,top)+[(hw,0)]; E=[(-hw-w,0)]+pointed(hw+w,SP,top+w*1.25)+[(hw+w,0)]; n=len(I); v=[(x,y,z) for x,z in I]+[(x,y,z) for x,z in E]+[(x,y+d,z) for x,z in I]; f=[]
    for i in range(n-1): f+=[(i,i+1,n+i+1,n+i),(i,2*n+i,2*n+i+1,i+1)]
    mesh('ar',v,f,st,False)
    for q,rr,yy in((I,.075,y),([(x*1.02+(-.17 if x<0 else .17 if x>0 else 0),z+.16 if z>SP else z) for x,z in I],.055,y-.02),(I,.07,y+d)):
        V=[];F=[]; m=len(q)
        for i,(x,z) in enumerate(q):
            a=q[max(0,i-1)]; b=q[min(m-1,i+1)]; dx,dz=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dz) or 1; nx,nz=-dz/L,dx/L
            for j in range(10): t=2*PI*j/10; V.append((x+nx*rr*math.cos(t),yy+rr*math.sin(t),z+nz*rr*math.cos(t)))
        for i in range(m-1):
            for j in range(10): F.append((i*10+j,(i+1)*10+j,(i+1)*10+(j+1)%10,i*10+(j+1)%10))
        mesh('mo',V,F,st)
    for sx in(-1,1):
        lathe('cap',smoothprof([(.10,SP-.34),(.13,SP-.30),(.12,SP-.24),(.22,SP-.06),(.24,SP),(.12,SP+.03)],4),st,24).location=(sx*hw,y,0); lathe('bs',smoothprof([(.26,0),(.26,.18),(.18,.26),(.20,.34),(.10,.44)],4),st,24).location=(sx*hw,y,0)
TOP=CZ+RR+1.6
for i,y in enumerate((-3.6,-8.2,-12.8)): arch(y,HW,TOP+.25)
n=len(pointed(HW,SP,TOP)); V=[];F=[]   # vault between the ribs
for y in(-D-6,0): V+=[(x*1.05,y,z+.3) for x,z in pointed(HW,SP,TOP)]
mesh('vault',V,[(i,i+1,n+i+1,n+i) for i in range(n-1)],side)
# chancel steps, table, candles, flowers
for i in range(2): prism([(-HW-1,0),(-HW-1,.17*(2-i)),(HW+1,.17*(2-i)),(HW+1,0)],-2.0+i*.5,0,flo)
al=mat('linen',(.93,.90,.84),.8,Sheen_Weight=.3); prism([(-1.05,.34),(-1.05,1.24),(1.05,1.24),(1.05,.34)],-1.15,-.45,al); prism([(-1.12,1.24),(-1.12,1.30),(1.12,1.30),(1.12,1.24)],-1.22,-.38,wood)
prism([(-.035,1.3),(-.035,2.35),(.035,2.35),(.035,1.3)],-.70,-.63,gold); prism([(-.27,1.96),(-.27,2.03),(.27,2.03),(.27,1.96)],-.70,-.63,gold); lathe('cb',smoothprof([(.0005,1.44),(.06,1.42),(.10,1.34),(.16,1.30)],4),gold,24).location=(0,-.665,0)
fire=mat('fire',(1,.8,.4),.5); b=fire.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.62,.25,1); b.inputs['Emission Strength'].default_value=26
def candle(x,y,z,h,stand=True):
    if stand: lathe('cs',smoothprof([(.17,z),(.16,z+.03),(.04,z+.08),(.035,z+h*.5),(.07,z+h*.55),(.035,z+h*.62),(.04,z+h),(.09,z+h+.03)],4),gold,20).location=(x,y,0); z+=h
    lathe('cw',[(.0005,z+.03),(.036,z+.03),(.036,z+.42),(.0005,z+.42)],wax,16).location=(x,y,0); lathe('cf',smoothprof([(.0005,z+.44),(.022,z+.48),(.018,z+.54),(.0005,z+.63)],4),fire,12).location=(x,y,0); light('POINT',(x,y,z+.56),7 if m_=='dark' else 5,(1,.60,.28),.05)
for x in(-.8,.8): candle(x,-.75,1.30,.28)
for x in(-1.75,1.75): candle(x,-1.35,.34,1.5)
wm=mat('petal',(.98,.94,.88),.6,Subsurface_Weight=.5,Subsurface_Radius=(.05,.03,.02)); wm.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.90,.80,1); wm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.10 if m_=='lit' else .02; ramp(wm,[(.0,(.95,.92,.86)),(.6,(.98,.96,.93)),(1,(.93,.74,.70))],rnd=True); gm=mat('leaf',(.10,.20,.08),.5); ramp(gm,[(0,(.07,.16,.06)),(1,(.20,.30,.12))],rnd=True)
FL=[flower('ro%d'%i,[(7,.0,0,.13,.075,.15,.5,.3,.1),(6,.0,.02,.115,.07,.55,.6,.2,.1),(5,0,.03,.10,.06,.95,.7,.05,.1),(4,0,.04,.08,.05,1.25,.8,-.1,.1)],wm,i) for i in range(3)]; LF=[mesh('lf%d'%i,*petal(.22,.055,.3,.3,.2,seed=i),gm,link=False) for i in range(3)]
def posy(x,y,z,R_=.26,n=34):
    for i in range(n):
        a=r.random()*2*PI; t=math.acos(1-r.random()*1.0); d=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t))); p=Vector((x,y,z))+d*R_; e=d.to_track_quat('Z','Y').to_euler(); inst(r.choice(FL) if i%3 else r.choice(LF),p,e,r.uniform(.8,1.25))
for x in(-.42,.42): posy(x,-.8,1.38,.17,22)
for x in(-2.3,2.3): posy(x,-1.2,1.35,.36,70); lathe('ur',smoothprof([(.20,.34),(.20,.40),(.07,.50),(.07,.80),(.24,1.0),(.27,1.14),(.24,1.16)],5),st,28).location=(x,-1.2,0)
# pews with a posy on each end
def pew(y,sx):
    x0=1.12; x1=HW+.4
    prism([(sx*x0,.44),(sx*x0,.50),(sx*x1,.50),(sx*x1,.44)],y,y+.46,wood); prism([(sx*x0,.55),(sx*x0,1.02),(sx*x1,1.02),(sx*x1,.55)],y-.05,y,wood); prism([(sx*x0,1.02),(sx*x0,1.08),(sx*x1,1.08),(sx*x1,1.02)],y-.09,y+.04,wood)
    e=[(y-.12,0),(y-.12,1.10),(y-.06,1.22),(y+.02,1.24),(y+.08,1.16),(y+.10,.98),(y+.20,.80),(y+.50,.70),(y+.54,.62),(y+.54,0)]; v=[(sx*(x0-.07),a,b) for a,b in e]+[(sx*(x0+.02),a,b) for a,b in e]; q=len(e); mesh('pe',v,[tuple(range(q)),tuple(range(2*q-1,q-1,-1))]+[(i,i+q,(i+1)%q+q,(i+1)%q) for i in range(q)],wood,False)
for i in range(7):
    y=-4.3-i*1.25
    for sx in(-1,1):
        pew(y,sx)
        if i%2==0: posy(sx*1.0,y+.1,.92,.13,20)
if k=='a':
    for o in list(bpy.data.objects):
        if o.type=='MESH': bpy.data.objects.remove(o)
    arch(0,2.3,9.2,.42,.5)
# light
if m_=='lit':
    world((.70,.60,.52),.07); g=bpy.data.materials.new('sky'); g.use_nodes=True; g.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.96,.90,1); g.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2
    light('AREA',(0,-.4,CZ),560,(1,.86,.72),4.2,target=(0,-9,1.0)); light('AREA',(0,-D-3,9),120,(1,.88,.76),6,target=(0,-3,3))
else:
    world((.20,.24,.40),.10); light('AREA',(0,-D-3,9),42,(.62,.70,1.),6,target=(0,-3,4))
if k=='a': cam((0,-20,4.9),(0,0,4.9),63); size=(900,1500)
elif k=='f': cam((-.10,-13.6,1.75),(1.05,-10.35,.95),40,3.2,3.3); size=(1200,900)
elif W: cam((0,-17.6,3.3),(0,0,6.25),43); size=(1600,900)
else: cam((0,-18.6,3.0),(0,0,5.75),36); size=(900,1700)
from bpy_extras.object_utils import world_to_camera_view as wv
s.render.resolution_x,s.render.resolution_y=size; bpy.context.view_layer.update()
for nme,p in(('centre',(0,.17,CZ)),('right',(RR,.17,CZ)),('top',(0,.17,CZ+RR)),('table',(0,-1.2,1.3)),('step',(0,-2,0)),('floorL',(-1,-6,0)),('floorR',(1,-6,0)),('floorN',(0,-12,0))): v=wv(s,s.camera,Vector(p)); print('AT',nme,round(v.x,4),round(1-v.y,4),flush=True)
render(f'{O}nave-{k}-{m_}{"" if sc==1 else "-t"}.png',int(size[0]*sc),int(size[1]*sc),spp,alpha=True,exp=-.30 if m_=='lit' else .25)
