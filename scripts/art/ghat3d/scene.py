# Mandir Bagh: a temple on the river steps, before and after sunrise. Seen from the water.
#   python scene.py <light> <kind> [scale] [spp]     light: night | blue | dawn     kind: p (portrait) | w (wide)
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
O='/home/claude/r3d/ghat/'
LIGHT,KIND=sys.argv[1],sys.argv[2]; SC=float(sys.argv[3]) if len(sys.argv)>3 else 1; SPP=int(sys.argv[4]) if len(sys.argv)>4 else 40
s=reset(); R.seed(5); P=KIND=='p'
def stone(name,a,b,c,rough=.8,sc=.9):
    m=ramp(mat(name,b,rough,bump=(9,.35)),[(.25,a),(.55,b),(.8,c)],sc=sc,detail=11); return m
sand=stone('sand',(.30,.150,.075),(.50,.29,.155),(.64,.42,.25)); pale=stone('pale',(.45,.31,.19),(.64,.48,.32),(.76,.62,.45)); red=stone('red',(.22,.055,.035),(.34,.10,.06),(.43,.17,.10)); dark=mat('dark',(.05,.02,.015),.9)
gold=mat('gold',(.95,.62,.22),.22,1); saff=mat('saff',(.95,.25,.02),.7,Sheen_Weight=.4); wood=stone('wood',(.05,.025,.015),(.12,.06,.035),(.2,.11,.06),.6,3)
fl=mat('fl',(0,0,0),1); b=fl.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.42,.08,1); b.inputs['Emission Strength'].default_value=26; glow=mat('gl',(0,0,0),1); b=glow.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.40,.10,1); b.inputs['Emission Strength'].default_value={'night':3.2,'blue':2.4,'dawn':.9}[LIGHT]
clay=mat('clay',(.42,.14,.06),.7)
def box(x,y,z,a,b,c,m,bev=.03,rz=0):
    "centre of the base"
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z+c/2),rotation=(0,0,rz)); o=bpy.context.object; o.scale=(a,b,c); bpy.ops.object.transform_apply(scale=True,location=False,rotation=False); o.data.materials.append(m)
    if bev: k=o.modifiers.new('b','BEVEL'); k.width=bev; k.segments=2
    return o
FLM=flame(fl); DIYA=lathe('diya',smoothprof([(.0005,0),(.30,.0),(.62,.16),(.70,.32),(.62,.30),(.0005,.12)],3),clay,14,link=False); BALL=spheremesh('ball',1,gold,14,10)
def diya(x,y,z,k=.11,e=1.5):
    inst(DIYA,(x,y,z),sc=k); inst(FLM,(x,y,z+k*.2),sc=k*1.35)
    if e: light('POINT',(x,y-.05,z+k*2.0),e*{'night':1,'blue':.8,'dawn':.25}[LIGHT],(1,.48,.16),.06)
# ---- the temple: curved tower with stacked ribs, turrets round it, a pillared porch
def shikhara(x,y,z,r,h,m=sand,rib=True):
    v=[];f=[]; seg=64
    def ring(t): return r*(1-.86*t**1.75)
    prof=[]; K=108
    for i in range(K+1):
        t=i/K; prof.append((ring(t)*(1.0,.985,.93)[i%3],z+h*t))
    for rr,zz in prof:
        for j in range(seg):
            a=2*PI*j/seg; # a square plan with projecting faces
            c,sn=math.cos(a),math.sin(a); q=max(abs(c),abs(sn)); sq=1/q; jj=(j+4)%16; off=([1.0]*2+[.965,.93,.93]+[.88,.84,.84,.84,.88]+[.93,.93,.965]+[1.0]*3)[jj] if rib else 1; k=(sq*.62+.38)*off; v.append((x+rr*k*c,y+rr*k*sn,zz))
    for i in range(K):
        for j in range(seg): a=i*seg+j;b=i*seg+(j+1)%seg; f.append((a,b,b+seg,a+seg))
    o=mesh('sh',v,f,m,False); top=z+h; R0=r*.20
    am=lathe('am',smoothprof([(.0005,-.02),(R0*1.0,-.02),(R0*1.75,R0*.35),(R0*1.75,R0*.6),(R0*1.0,R0*.95),(.0005,R0)],4),m,40,20,.12); am.location=(x,y,top)
    ka=lathe('ka',smoothprof([(.0005,0),(R0*.55,.0),(R0*.95,R0*.55),(R0*.5,R0*1.15),(R0*.25,R0*1.35),(R0*.42,R0*1.6),(R0*.06,R0*2.5),(.0005,R0*2.7)],4),gold,24); ka.location=(x,y,top+R0*.95); return top+R0*3.6
def pillar(x,y,z,h,r=.16,m=pale):
    o=lathe('pl',[(r*1.5,0),(r*1.5,.12),(r*1.15,.16),(r*1.15,.26),(r*.85,.32),(r*.80,h*.45),(r*.98,h*.47),(r*.98,h*.52),(r*.78,h*.54),(r*.74,h-.34),(r*1.0,h-.30),(r*1.25,h-.16),(r*1.7,h-.10),(r*1.7,h)],m,16); o.location=(x,y,z); return o
def cusp(x,y,z,w,h,m,d=.25):
    "a scalloped arch between two pillars: solid above, open below"
    n=48; v=[];f=[]
    for yy in (y-d/2,y+d/2):
        for i in range(n+1):
            u=i/n*2-1; a=(1-abs(u)**2.2)**.6 if abs(u)<1 else 0; sc=abs(math.sin((u+1)*PI*3.5))*.055*w; zz=z+h*.30+a*h*.58-sc*(1 if abs(u)<.97 else 0); v+=[(x+u*w/2,yy,min(z+h*.93,zz)),(x+u*w/2,yy,z+h)]
    N=(n+1)*2
    for i in range(n): a=i*2; f+=[(a,a+2,a+3,a+1),(N+a,N+a+1,N+a+3,N+a+2),(a,N+a,N+a+2,a+2)]
    return mesh('cu',v,f,m,False)
def dome(x,y,z,r,m=pale,ribs=16):
    o=lathe('do',smoothprof([(r*1.18,0),(r*1.18,r*.07),(r*.96,r*.10),(r*1.0,r*.30),(r*.93,r*.62),(r*.66,r*.95),(r*.28,r*1.12),(r*.10,r*1.2)],5),m,48); o.location=(x,y,z); k=lathe('kk',smoothprof([(r*.13,0),(r*.2,r*.1),(r*.09,r*.22),(r*.14,r*.32),(.012,r*.62),(.0005,r*.66)],4),gold,16); k.location=(x,y,z+r*1.18)
def chhatri(x,y,z,r,h=1.9,m=pale,n=6,lamp=True):
    lathe('b',[(.0005,0),(r*1.25,0),(r*1.25,.18),(r*1.15,.22),(.0005,.22)],m,n*2).location=(x,y,z)
    for i in range(n): a=2*PI*(i+.5)/n; pillar(x+r*.95*math.cos(a),y+r*.95*math.sin(a),z+.2,h,.085*max(.8,r),m)
    lathe('e',[(.0005,0),(r*1.05,0),(r*1.55,-.10),(r*1.55,-.05),(r*1.1,.16),(r*1.05,.3),(.0005,.3)],m,n*4).location=(x,y,z+h+.2); dome(x,y,z+h+.5,r*.95,m)
    if lamp: diya(x,y-.1,z+.22,.2,14)
def flag(x,y,z,h=1.6,w=1.3):
    o=lathe('fp',[(.025,0),(.025,h)],gold,8); o.location=(x,y,z); v=[];f=[]
    for i in range(13):
        t=i/12; v+=[(x+w*t,y+.10*math.sin(t*7),z+h-.03-.30*t*.9),(x+w*t,y+.10*math.sin(t*7+.4),z+h-.62+.29*t*.9)]
    for i in range(12): a=i*2; f.append((a,a+2,a+3,a+1))
    mesh('fg',v,f,saff)
# ---- the ground plan. water at z=0, seen from y negative; each terrace further back and higher
def flight(y0,z0,n,run,rise,x0,x1,m=sand):
    for i in range(n): box((x0+x1)/2,y0+run*(i+.5)+3,z0+rise*i-.6,x1-x0,run+6,rise+.6,m if i%3 else pale,.02)
    return y0+run*n,z0+rise*n
W=30
y,z=flight(0,-.45,9,.62,.27,-W,W); y1,z1=y,z        # to the first terrace
box(0,y+7,z-1,2*W,12,1.0,sand,.03); y+=2.6
yb,zb=flight(y,z,13,.52,.27,-5.4,5.4,pale)              # the middle flight, between two bastions
for sg in (-1,1):
    box(sg*(5.4+12),y+4.6,z-.2,24,8.6,3.9,sand,.05); box(sg*17.4,y+.25,z+3.62,24.4,.6,.30,pale,.05); box(sg*17.4,y+.18,z+.0,24.3,.5,.45,red,.05)
    for k in range(6):
        xx=sg*(7.3+k*3.6); box(xx,y+.30,z+.5,.42,.35,3.1,pale,.04); 
        if k<5:
            xm=xx+sg*1.8; box(xm,y+.34,z+.62,2.0,.10,2.6,dark,0); cusp(xm,y+.18,z+.9,2.3,2.5,pale,.3); diya(xm,y+.05,z+.62,.15,7)
    chhatri(sg*6.7,y+1.5,z+3.8,1.05); chhatri(sg*14.6,y+1.6,z+3.8,1.25,2.2)
    for k in range(10): box(sg*(8.2+k*.62),y+.35,z+3.9,.22,.22,.55,pale,.04)
    box(sg*11,y+.35,z+4.42,6.4,.34,.13,pale,.03)
y=yb; z=zb; box(0,y+16,z-1,2*W,32,1.0,sand,.03); yt=y+7.2
# plinth and temple
for i,(a,h) in enumerate(((8.4,.45),(7.8,.45),(7.2,.5))): box(0,yt+1.5,z+.45*i,a*2,a*1.7,h,[red,pale,sand][i],.05)
flight(yt-8.0,z,6,.40,.235,-2.6,2.6,pale)
for sg in (-1,1): box(sg*2.9,yt-6.6,z,.5,3.0,1.0,red,.04); inst(BALL,(sg*2.9,yt-7.7,z+1.18),sc=.2)
zt=z+1.4
box(0,yt+3.4,zt,8.2,7.2,3.7,sand,.05); top=shikhara(0,yt+3.6,zt+3.7,4.3,13.2); flag(0,yt+3.6,top-.4,2.2,2.1)
for sg in (-1,1):
    for (dx,dy,r,h,z2) in ((3.3,.2,1.5,5.4,3.3),(4.0,3.4,1.7,6.6,3.3),(1.9,-.2,1.05,3.6,3.7),(2.75,1.2,1.65,9.3,4.2)): shikhara(sg*dx,yt+dy+.6,zt+z2-.3,r,h,pale if r<1.2 else sand)
    box(sg*5.6,yt+2.5,zt,3.2,5.8,3.0,sand,.05); dome(sg*5.7,yt+1.4,zt+3.1,1.35)
    for k in range(3): xm=sg*(4.9+k*.75); box(xm,yt-.42,zt+.5,.42,.10,1.7,glow if k==1 else dark,0); box(xm,yt-.47,zt+2.25,.6,.2,.12,pale,.03)
# porch
pw=5.4; py=yt-4.4
box(0,py+1.6,zt-.02,pw+1,4.6,.2,pale,.03)
for sg in (-1,1):
    for xx in (1.15,2.7):
        for yy in (py-.3,py+2.6): pillar(sg*xx,yy,zt+.18,3.0,.20)
for (xx,ww) in ((0,2.3),(-1.92,1.55),(1.92,1.55)): cusp(xx,py-.3,zt+1.0,ww,2.35,pale)
box(0,py+1.3,zt+3.2,pw+1.7,4.8,.16,pale,.05); box(0,py+1.3,zt+3.36,pw+.6,4.0,.42,red,.05); box(0,py+1.3,zt+3.78,pw+1,4.3,.14,pale,.04); dome(0,py+1.6,zt+3.9,1.9,sand)
for sg in (-1,1): dome(sg*2.6,py-.1,zt+3.9,.55); 
box(0,yt-.3,zt+.2,1.5,.3,2.3,mat('in',(.5,.16,.05),.7),.02); [diya(q*.38,yt-.62,zt+.30+abs(q)*.0,.13,9) for q in (-1,0,1)]; light('POINT',(0,yt-1.6,zt+2.2),{'night':150,'blue':130,'dawn':50}[LIGHT],(1,.50,.18),.3); [box(q*.95,yt-.5,zt+.2,.22,.3,2.7,gold,.03) for q in (-1,1)]; box(0,yt-.5,zt+2.75,2.4,.35,.25,gold,.03)
bell=lathe('bell',smoothprof([(.0005,.62),(.07,.6),(.10,.5),(.20,.42),(.26,.2),(.30,.08),(.42,0),(.38,0),(.25,.1),(.0005,.35)],4),gold,28,link=False)
for xx in (0,-1.9,1.9): inst(bell,(xx,py-.3,zt+2.15 if xx==0 else zt+2.0),sc=.95 if xx==0 else .6); lathe('ch',[(.018,0),(.018,.9)],gold,6).location=(xx,py-.3,zt+2.7 if xx==0 else zt+2.35)
# marigold strings on porch and bastions
mg=ramp(mat('mg',(1,.35,.02),.6),[(0,(.95,.20,.005)),(1,(1,.52,.03))],rnd=True); wh=mat('wh',(.95,.9,.8),.6); MB=[spheremesh('mb',1,mg,8,6),spheremesh('wb',1,wh,8,6)]
def swag(a,b,sag,n=26,r=.075):
    for i in range(n+1): t=i/n; p=Vector(a).lerp(Vector(b),t); inst(MB[0 if i%5 else 1],(p.x,p.y,p.z-sag*4*t*(1-t)),sc=r*R.uniform(.9,1.1))
for a,b in ((-3.2,-1.15),(-1.15,1.15),(1.15,3.2)): swag((a,py-.62,zt+3.2),(b,py-.62,zt+3.2),.5,30,.085)
for sg in (-1,1):
    for xx in (1.15,2.7): 
        for i in range(16): inst(MB[0 if i%4 else 1],(sg*xx,py-.62,zt+3.15-i*.13),sc=.075)
    for k in range(5): xx=sg*(7.3+k*3.6); swag((xx,yb-9.36+2.5,z1+3.6),(xx+sg*3.6,yb-9.36+2.5,z1+3.6),.55,34,.085)
# lamps down the steps
for sg in (-1,1):
    for i in range(13): diya(sg*4.95,y1+2.6+.52*(i+.35),z1+.27*(i+1),.13,3.0 if i%2 else 0)
    for i in range(8):
        for k in range(1,5 if P else 9):
            if R.random()<.62: diya(sg*(k*1.55+R.uniform(-.5,.5)),.62*(i+.35),-.45+.27*(i+1),.115,2.2 if (i+k)%2 else 0)
    lathe('pil',[(.34,0),(.34,.3),(.22,.36),(.20,2.6),(.36,2.7),(.36,2.86),(.0005,2.86)],pale,12).location=(sg*5.4,y1+1.5,z1); diya(sg*5.4,y1+1.5,z1+2.86,.32,26)
# uplights that pick out the towers
for sg in (-1,1): light('AREA',(sg*7.5,yt-3,zt+3.6),{'night':620,'blue':480,'dawn':0.01}[LIGHT],(1,.52,.22),1.2,target=(0,yt+3,zt+11))
for x,yy,hh in ((-6.7,yb-7.86+1.5,z1+4.4),(6.7,yb-7.86+1.5,z1+4.4)): light('POINT',(x,yy,hh),{'night':30,'blue':24,'dawn':3}[LIGHT],(1,.5,.2),.2)
# birds
for _ in range(17): x,zz,yy=R.uniform(-9,9),R.uniform(15,27),R.uniform(18,34); q=R.uniform(.25,.5); a=R.uniform(.1,.7); mesh('bird',[(x-q,yy,zz+q*a),(x-q*.45,yy,zz+q*a*1.1),(x,yy,zz),(x+q*.45,yy,zz+q*a*1.1),(x+q,yy,zz+q*a),(x,yy,zz-.09)],[(0,1,5),(1,2,5),(2,3,5),(3,4,5)],dark,False)
# trees
lm=[ramp(mat('lf%d'%i,(.05,.12,.03),.6),[(0,a),(1,b)],rnd=True) for i,(a,b) in enumerate((((.020,.055,.022),(.075,.14,.04)),((.03,.07,.02),(.12,.17,.05))))]
LV=[leaf(m,.30,.10) for m in lm]
def tree(x,y,z,h,r,n):
    for q in range(5): a=q*1.3; bpy_t=[(x,y,z),(x+.1,y,z+h*.35),(x+r*.4*math.cos(a),y+r*.4*math.sin(a),z+h*.62),(x+r*.75*math.cos(a),y+r*.75*math.sin(a),z+h*.85)]; c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=.14*h/6; sp=c.splines.new('POLY'); sp.points.add(3); [setattr(sp.points[i],'co',(*p,1)) or setattr(sp.points[i],'radius',1.3-.35*i) for i,p in enumerate(bpy_t)]; c.materials.append(wood); s.collection.objects.link(bpy.data.objects.new('t',c))
    CL=[(x+r*.7*math.cos(a)*R.uniform(.3,1),y+r*.7*math.sin(a)*R.uniform(.3,1),z+h*R.uniform(.55,1.0),r*R.uniform(.34,.52)) for a in [R.random()*6.28 for _ in range(12)]]
    for _ in range(n):
        cx,cy,cz,cr=R.choice(CL); d=Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,.75))).normalized()*cr*R.uniform(.75,1.05); inst(R.choice(LV),(cx+d.x,cy+d.y,cz+d.z),(R.uniform(-1,1),R.uniform(-1,1),R.random()*6),R.uniform(1.1,2.0))
tree(-10.5,yt-1,z,8.5,3.6,5200); tree(11.5,yt+.5,z,9.5,4.0,5600)
if not P: tree(-22,yt,z,10,4.6,5200); tree(23,yt+2,z,11,5,5200); chhatri(-19,yt-4,z,1.5,2.4); chhatri(18.5,yt-5,z,1.5,2.4)
# boats and floating lamps
def boat(x,y,rz,k=1.0,lamp=True):
    e=empty((x,y,0)); e.rotation_euler=(0,0,rz); e.scale=(k,)*3; v=[];f=[]; n=28; m=9
    for inner in (0,1):
        for i in range(n+1):
            u=i/n*2-1; w=.62*(1-abs(u)**2.6)**.75*(1-.08*inner); sh=.42+.60*abs(u)**2.6; dp=-.22+.52*abs(u)**3+.05*inner
            for j in range(m): a=PI*j/(m-1); v.append((2.6*u*(1-.02*inner),-w*math.cos(a),dp+(sh-dp)*(1-math.sin(a)**.7)))
    N=(n+1)*m
    for q in (0,1):
        for i in range(n):
            for j in range(m-1): a=q*N+i*m+j; g=(a,a+m,a+m+1,a+1); f.append(g if q else g[::-1])
    for i in range(n):
        for j in (0,m-1): a=i*m+j; f.append((a,a+m,N+a+m,N+a))
    mesh('boat',v,f,wood).parent=e
    for u in (-1.1,0,1.0): o=box(u,0,.26,.3,1.05,.05,pale,.01); o.parent=e
    if lamp: inst(DIYA,(1.5,0,.34),sc=.22,parent=e); inst(FLM,(1.5,0,.39),sc=.3,parent=e); light('POINT',(1.5,0,.85),14*{'night':1,'blue':.8,'dawn':.3}[LIGHT],(1,.5,.18),.1,parent=e)
if P: boat(-3.9,-3.4,.32,.95); boat(4.4,-8.2,-.5,.9)
else: boat(-9.5,-3.6,.25,1.05); boat(11,-6.5,-.35,1.05); boat(16,-2.2,.1,.9,False)
for _ in range(34 if P else 60): x=R.uniform(-5,5) if P else R.uniform(-15,15); yy=-1.3-R.random()**1.3*11; diya(x,yy,.0,.085+.0*yy,.7 if R.random()<.45 else 0)
# water
wm=mat('water',(.010,.020,.030),.045,0,IOR=1.33); n=wm.node_tree; bs=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,1.9,1); t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1.5; t.inputs['Detail'].default_value=5; bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; bp.inputs['Distance'].default_value=.5; n.links.new(tc.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],t.inputs[0]); n.links.new(t.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],bs.inputs['Normal']); bs.inputs['Specular IOR Level'].default_value=1.0
mesh('w',[(-90,-60,0),(90,-60,0),(90,1,0),(-90,1,0)],[(0,1,2,3)],wm,False)
# the far bank and haze, then the sky
hz=mat('hz',(0,0,0),1); 
wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; n=wd.node_tree; bg=n.nodes['Background']; tc=n.nodes.new('ShaderNodeTexCoord'); sp=n.nodes.new('ShaderNodeSeparateXYZ'); r=n.nodes.new('ShaderNodeValToRGB'); n.links.new(tc.outputs['Generated'],sp.inputs[0]); 
nz=n.nodes.new('ShaderNodeTexNoise'); mpp=n.nodes.new('ShaderNodeMapping'); mpp.inputs['Scale'].default_value=(1.5,1.5,7); n.links.new(tc.outputs['Generated'],mpp.inputs[0]); n.links.new(mpp.outputs[0],nz.inputs[0]); nz.inputs['Scale'].default_value=2.0; nz.inputs['Detail'].default_value=7
ad=n.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value={'night':.10,'blue':.22,'dawn':.30}[LIGHT]; n.links.new(nz.outputs[0],ad.inputs[0]); n.links.new(sp.outputs['Z'],ad.inputs[2]); n.links.new(ad.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],bg.inputs[0])
SK={'night':[(0,(.050,.060,.150)),(.25,(.030,.045,.135)),(.55,(.012,.022,.085)),(1,(.005,.010,.045))],'blue':[(0,(1.0,.46,.30)),(.17,(.90,.40,.40)),(.34,(.34,.27,.52)),(.62,(.12,.16,.42)),(1,(.05,.08,.28))],'dawn':[(0,(1.0,.44,.10)),(.18,(1.0,.50,.18)),(.32,(.98,.50,.33)),(.52,(.62,.42,.50)),(.72,(.26,.33,.56)),(1,(.12,.22,.50))]}[LIGHT]
e=r.color_ramp.elements
for i,(p,c) in enumerate(SK): q=e[i] if i<2 else e.new(p); q.position=p; q.color=(*c,1)
bg.inputs[1].default_value={'night':.75,'blue':.62,'dawn':.85}[LIGHT]
def sun(e_,col,rot,ang): d=bpy.data.lights.new('sun','SUN'); d.energy=e_; d.color=col; d.angle=math.radians(ang); o=bpy.data.objects.new('sun',d); o.rotation_euler=rot; s.collection.objects.link(o)
if LIGHT=='night': sun(.35,(.5,.62,1),(math.radians(48),0,math.radians(-38)),3)
if LIGHT=='blue': sun(.55,(1,.55,.45),(math.radians(80),0,math.radians(-72)),12)
if LIGHT=='dawn': sun(4.6,(1,.58,.27),(math.radians(70),0,math.radians(-52)),1.2)
if P: cam((0,-19.5,3.9),(0,20,11.0),27); w,h=900,1950
else: cam((0,-20,3.4),(0,20,9.6),41); w,h=1920,1080
def boxes():
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); print('SHORE',[round(1-wv(s,s.camera,Vector((0,yy,0))).y,4) for yy in (0,-4,-9)])
s.render.resolution_x=int(w*SC); s.render.resolution_y=int(h*SC); boxes()
render(f'{O}{LIGHT}-{KIND}{"" if SC==1 else "-t"}.png',int(w*SC),int(h*SC),SPP,exp={'night':1.15,'blue':.75,'dawn':.02}[LIGHT])
