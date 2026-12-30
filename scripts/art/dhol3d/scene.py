# The dholak: its skin from above, one ankle bell, and three photographs. python scene.py <head|bell|dhol|bells|floor> size samples
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; sz=int(sys.argv[2]); spp=int(sys.argv[3]); s=reset(); s.cycles.max_bounces=8; s.view_settings.look='AgX - Punchy'
wood=mat('wood',(.42,.12,.04),.28,Coat_Weight=.6,bump=(5,.05)); ramp(wood,[(.3,(.30,.07,.025)),(.55,(.50,.15,.05)),(.8,(.62,.22,.08))],sc=2.2,detail=9); hide=mat('hide',(.93,.80,.58),.62,bump=(26,.05)); ramp(hide,[(.3,(.80,.58,.33)),(.6,(.90,.72,.47)),(.85,(.95,.81,.58))],sc=1.7,detail=8); rope=mat('rope',(.93,.86,.72),.85,bump=(60,.4)); brass=mat('brass',(.95,.62,.20),.16,1); pink=mat('pink',(.85,.02,.22),.55,Sheen_Weight=.5); teal=mat('teal',(.0,.28,.30),.5,Sheen_Weight=.5); mar=mat('mar',(1.,.42,.01),.6,Subsurface_Weight=.2)
def wsky(c,e): world(c,e)
def tube(P,r,m,cyc=False,res=8):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; q=cu.splines.new('NURBS' if not cyc else 'POLY'); q.points.add(len(P)-1)
    for a,b in zip(q.points,P): a.co=(*b,1)
    q.use_cyclic_u=cyc; 
    if not cyc: q.use_endpoint_u=True; q.order_u=3
    o=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); return o
def twist(P,r,m):   # a rope of three strands
    n=len(P); out=[]
    for q in range(3):
        L=[]
        for i,p in enumerate(P):
            p=Vector(p); d=(Vector(P[(i+1)%n])-Vector(P[i-1])).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); a=i*.55+q*2.094; L.append(tuple(p+(u*math.cos(a)+w*math.sin(a))*r*.55))
        out.append(tube(L,r*.62,m,True,4))
    return out
def hoop(R,r,z,m,par=None): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=160,minor_segments=20,location=(0,0,z)); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); o.parent=par; return o
def ghungroo(at,r,rot=0,par=None):
    prof=[(.0005,r)]+[(r*math.sin(a),r*math.cos(a)) for a in [PI*i/40 for i in range(1,40)]]+[(.0005,-r)]
    o=lathe('g',prof,brass,64); b=o.data; cut=[f.index for f in b.polygons if (lambda c:c.z<-.18*r and (abs(c.x)<.085*r or abs(c.y)<.085*r))(sum((b.vertices[v].co for v in f.vertices),Vector())/len(f.vertices))]
    import bmesh; q=bmesh.new(); q.from_mesh(b); q.faces.ensure_lookup_table(); bmesh.ops.delete(q,geom=[q.faces[i] for i in cut],context='FACES'); q.to_mesh(b); q.free(); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=-r*.09; o.location=at; o.rotation_euler=(0,0,rot); o.parent=par
    c=hoop(r*1.0,r*.045,0,brass,o); l=hoop(r*.20,r*.055,r*1.14,brass,o); l.rotation_euler=(PI/2,0,0); return o
def dholak(M):   # a barrel with a head at each end, laced with rope, brass rings on the lacing
    e=empty(); L=1.35; prof=smoothprof([(.60,-L),(.66,-L*.8),(.78,-L*.3),(.80,0),(.77,L*.3),(.68,L*.8),(.62,L)],8); o=lathe('body',prof,wood,96); o.parent=e
    for z,R,q in((-L,.60,-1),(L,.62,1)): d=lathe('skin',[(.0005,z+q*.05),(R*.98,z+q*.05),(R*1.03,z+q*.03),(R*1.06,z-q*.05)],hide,96); d.parent=e; [setattr(t,'parent',e) for t in twist([((R*1.09)*math.cos(a),(R*1.09)*math.sin(a),z-q*.03) for a in [2*PI*i/220 for i in range(220)]],.042,rope)]; hoop(R*1.07,.02,z-q*.09,brass,e)
    n=12
    for i in range(n):
        for d in(0,1):
            a0=2*PI*i/n; a1=2*PI*(i+(.5 if d==0 else -.5))/n; P=[]
            for j in range(15): t=j/14; z=-L+.08+(2*L-.16)*t; rr=.665+.15*math.sin(PI*t)**.8; a=a0+(a1-a0)*t; P.append((rr*math.cos(a),rr*math.sin(a),z))
            tube(P,.0165,rope).parent=e
        a=2*PI*i/n; g=hoop(.05,.014,0,brass,e); g.location=(.79*math.cos(a),.79*math.sin(a),-L*.35); g.rotation_euler=(PI/2,0,a)
    e.matrix_world=M; return e
def powder(c,at,r,n,h=.10):
    m=mat('pw%f'%at[0],c,.95); d=bpy.data.meshes.new('p'); v=[];f=[]
    for i in range(n):
        q=R.random()**.6; a=R.random()*6.28; x,y=at[0]+math.cos(a)*q*r,at[1]+math.sin(a)*q*r; z=at[2]+max(0,h*(1-q*1.5))*R.random()**.3; w=R.uniform(.006,.017); b=len(v); v+=[(x,y,z+w),(x+w,y,z),(x-w*.5,y+w*.9,z),(x-w*.5,y-w*.9,z)]; f+=[(b,b+1,b+2),(b,b+2,b+3),(b,b+3,b+1),(b+1,b+3,b+2)]
    d.from_pydata(v,[],f); d.materials.append(m); o=bpy.data.objects.new('p',d); bpy.context.scene.collection.objects.link(o)
    if h>.03: lathe('hp',smoothprof([(.0005,h*1.0),(r*.25,h*.72),(r*.55,h*.2),(r*.75,.0)],6),m,48).location=at
def silk(col,amp=.16,seed=1):
    m=mat('silk',col,.34,Sheen_Weight=.5,Coat_Weight=.15); N=240; v=[]
    for j in range(N+1):
        for i in range(N+1):
            x=(i/N-.5)*11; y=(j/N-.5)*11+1.5; q=noise.noise(Vector((x*.32+seed,y*.32,2))); z=amp*(math.sin(x*.9+y*1.5+q*5)+.4*math.sin(x*2.3-y+q*9))*min(1,max(.05,(math.hypot(x,y)-1.0)/1.6)); b=max(0,y-2.6); v.append((x,y-b*.5,z+b*b*.22-.02))
    mesh('silk',v,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(N) for i in range(N)],m)
def marigold(at,r,c=mar):
    V=[];F=[]
    for q in range(7):
        n=20-q*2
        for i in range(n):
            v,f=petal2(r*(.62-.06*q),r*.17,.3,.5,.6,5,5,R.random(),.75,.3); M=Matrix.Translation((at[0],at[1],at[2]+r*.12*q))@Matrix.Rotation(i/n*6.28+q*.4,4,'Z')@Matrix.Translation((0,r*(.36-.052*q),0))@Matrix.Rotation(.15+q*.20,4,'X'); b=len(V); V+=[tuple(M@Vector(p)) for p in v]; F+=[tuple(b+z for z in g) for g in f]
    mesh('mg',V,F,c)
from mathutils import noise
light('AREA',(-3.2,-2.4,5),520,(1,.90,.78),2.0,target=(0,0,0)); light('AREA',(3.6,-1.6,3),200,(1,.62,.78),1.4,target=(0,0,.3)); light('AREA',(0,4,4),260,(1,.80,.55),2,target=(0,0,.5)); world((.55,.40,.50),.55)
O=f'/home/claude/r3d/dhol/{k}.png'
if k=='head':
    lathe('sk',[(.0005,.02),(.985,.02),(1.02,.0),(1.05,-.10)],hide,128); twist([(1.075*math.cos(a),1.075*math.sin(a),-.02) for a in [2*PI*i/300 for i in range(300)]],.050,rope); hoop(1.16,.050,-.09,wood); hoop(1.215,.020,-.10,brass)
    for i in range(16): a=2*PI*(i+.5)/16; tube([(1.06*math.cos(a),1.06*math.sin(a),.03),(1.13*math.cos(a),1.13*math.sin(a),.035),(1.21*math.cos(a+.05),1.21*math.sin(a+.05),-.02),(1.24*math.cos(a+.1),1.24*math.sin(a+.1),-.2)],.024,rope)
    c=cam((0,0,8),(0,0,0),50); c.data.type='ORTHO'; c.data.ortho_scale=2.52; render(O,sz,sz,spp,alpha=True,exp=.05)
if k=='bell': ghungroo((0,0,0),1,.6); cam((0,-7,1.1),(0,0,.10),88); render(O,sz,int(sz*1.08),spp,alpha=True,exp=.05)
if k=='dhol':
    silk((.55,.01,.16)); dholak(Matrix.Translation((.0,.35,.84))@Matrix.Rotation(-.50,4,'Z')@Matrix.Rotation(PI/2,4,'Y')); marigold((-1.55,-1.0,.05),.42); marigold((-1.05,-1.45,.04),.34,mat('mg2',(1.,.70,.02),.6)); marigold((1.5,-1.1,.05),.38); cam((-.7,-7.2,3.4),(0,.05,.62),66,2.8); render(O,sz,sz,spp,exp=-.15)
if k=='bells':
    silk((.0,.20,.22),.12,4)
    for q in range(3):
        n=26; [ghungroo((x,y,.19+.0),.19,R.random()*3) for x,y in [((1.75-q*.44)*math.cos(a)*1.05,(1.75-q*.44)*math.sin(a)*.95) for a in [2*PI*i/(n-q*6)+q*.1 for i in range(n-q*6)]]]; tube([((1.75-q*.44)*math.cos(a)*1.05,(1.75-q*.44)*math.sin(a)*.95,.40) for a in [2*PI*i/80 for i in range(80)]],.05,pink,True)
    marigold((0,0,.03),.42); cam((0,-6.4,4.2),(0,.1,.15),70,3.2); render(O,sz,sz,spp,exp=-.1)
if k=='floor':
    silk((.96,.46,.03),.10,7); 
    for i,(c,x,y) in enumerate((((.86,.01,.24),-1.1,.55),((1.,.62,.01),.15,1.0),((.0,.40,.42),1.25,.35),((1.,.26,.01),-.35,-.75),((.25,.02,.42),.95,-.95))):
        lathe('b',smoothprof([(.0005,.02),(.30,.03),(.46,.14),(.54,.30),(.565,.31),(.50,.12),(.32,-.01),(.0005,-.01)],6),brass,64).location=(x,y,.03); powder(c,(x,y,.16),.50,1500,.36); powder(c,(x-.15,y-.75,.0),.55,500,.01)
    cam((.2,-6.2,4.4),(.05,.05,.2),70,3.4); render(O,sz,sz,spp,exp=-.1)
