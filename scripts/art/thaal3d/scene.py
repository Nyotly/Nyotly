# The shagun thaal from above, a motichoor ladoo, a shagun coin, and two photographs. python scene.py <thaal|ladoo|coin|thaalp|ladoop> size samples
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
from mathutils import noise
k=sys.argv[1]; sz=int(sys.argv[2]); spp=int(sys.argv[3]); s=reset(); s.cycles.max_bounces=8; s.view_settings.look='AgX - Punchy'
brass=mat('brass',(.98,.64,.20),.20,1); silver=mat('silver',(.93,.92,.90),.20,1); mar=mat('mar',(1.,.42,.01),.6,Subsurface_Weight=.2); mar2=mat('mar2',(1.,.68,.02),.6,Subsurface_Weight=.2); mauli=mat('mauli',(.78,.015,.02),.8,bump=(80,.3)); mauliy=mat('mauliy',(1.,.62,.02),.8,bump=(80,.3)); green=mat('green',(.06,.30,.05),.4,Subsurface_Weight=.1)
boon=[mat('bo%d'%i,c,.30,Subsurface_Weight=.35,Coat_Weight=.5) for i,c in enumerate(((1.,.34,.01),(1.,.42,.02),(.96,.27,.01),(1.,.52,.05)))]; alm=mat('alm',(.42,.17,.05),.55,bump=(30,.25)); kaju=mat('kaju',(.93,.79,.55),.5,Subsurface_Weight=.3); khaj=mat('khaj',(.30,.075,.02),.34,Coat_Weight=.4,bump=(12,.35)); coir=mat('coir',(.36,.19,.08),.9,bump=(46,.7)); ramp(coir,[(.30,(.10,.045,.015)),(.5,(.34,.18,.07)),(.72,(.62,.40,.19))],sc=9,detail=12); rice=mat('rice',(.97,.95,.88),.5,Subsurface_Weight=.3); roli=mat('roli',(.80,.01,.02),.95); mishri=mat('mishri',(.98,.97,.95),.12,Transmission_Weight=.5)
def ball(at,r,m,sc=(1,1,1),rot=(0,0,0),seg=20): bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=at,rotation=rot); o=bpy.context.object; o.scale=sc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def inst(o,at,rot=(0,0,0),sc=1): q=o.copy(); q.location=at; q.rotation_euler=rot; q.scale=[a*sc for a in o.scale]; bpy.context.scene.collection.objects.link(q); return q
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

def ladoo(at,r,n=420):
    ball(at,r*.93,boon[0],seg=40); src=ladoo.__dict__.setdefault('src',[ball((0,0,-90),1,m,seg=14) for m in boon])
    for i in range(n):
        z=1-2*(i+.5)/n; a=i*2.39996+R.random()*.35; q=math.sqrt(1-z*z); d=r*(.945+R.uniform(-.02,.025)); inst(src[R.randrange(4)],(at[0]+d*q*math.cos(a),at[1]+d*q*math.sin(a),at[2]+d*z),(0,0,0),r*R.uniform(.066,.086))
    for i in range(5): a=R.random()*6.28; t=R.uniform(.1,.65); inst(pist,(at[0]+r*1.0*math.sin(t)*math.cos(a),at[1]+r*1.0*math.sin(t)*math.sin(a),at[2]+r*1.0*math.cos(t)),(R.random(),t,a),r*.9)
pist=ball((0,0,-95),.10,green,(1.5,.42,.30))
def plate(R0=2.1):
    lathe('pl',smoothprof([(.0005,.02),(R0*.80,.02),(R0*.86,.06),(R0*.90,.20),(R0*.93,.235),(R0*1.0,.26),(R0*1.015,.245),(R0*.99,.21),(R0*.92,.16),(R0*.86,-.03),(.0005,-.04)],8),brass,200)
    for q,n in((.965,72),): 
        b=ball((0,0,-91),.030,brass,seg=12); [inst(b,(R0*q*math.cos(2*PI*i/n),R0*q*math.sin(2*PI*i/n),.262)) for i in range(n)]
    for rr in(.76,.735): bpy.ops.mesh.primitive_torus_add(major_radius=R0*rr,minor_radius=.010,major_segments=200,minor_segments=8,location=(0,0,.022)); bpy.context.object.data.materials.append(brass)
    for i in range(24):
        a=2*PI*i/24; P=[]; 
        for j in range(17): t=j/16; w=.115*math.sin(PI*t); rr=R0*(.42+.30*t); P.append((rr*math.cos(a)-w*math.sin(a),rr*math.sin(a)+w*math.cos(a),.024))
        P+=[(p[0]+2*(R0*(.42+.30*(1-j/16))*math.cos(a)-p[0]) ,p[1]+2*(R0*(.42+.30*(1-j/16))*math.sin(a)-p[1]),.024) for j,p in enumerate(P[::-1])]
        tube(P,.0075,brass,True,3)
def katori(x,y,r,fill):
    lathe('kt',smoothprof([(.0005,.03),(r*.55,.04),(r*.85,r*.32),(r*.97,r*.62),(r*1.03,r*.66),(r*1.05,r*.62),(r*.90,r*.22),(r*.55,-.01),(.0005,-.01)],6),brass,96).location=(x,y,.03)
    if fill=='roli': lathe('ro',smoothprof([(.0005,r*.62),(r*.4,r*.52),(r*.8,r*.40),(r*.9,r*.36)],6),roli,64).location=(x,y,.03)
    if fill=='rice':
        g=ball((0,0,-92),.034,rice,(1.9,.55,.5),seg=10); lathe('rc',smoothprof([(.0005,r*.58),(r*.5,r*.5),(r*.9,r*.36)],6),rice,48).location=(x,y,.02)
        for i in range(520): a=R.random()*6.28; q=math.sqrt(R.random())*r*.86; inst(g,(x+q*math.cos(a),y+q*math.sin(a),.05+r*(.58-.25*(q/r)**2)+R.random()*.02),(R.random()*.5,R.random()*.5,R.random()*3.1))
    if fill=='mishri':
        g=ball((0,0,-93),.07,mishri,(1,.9,.8),seg=6)
        for i in range(150): a=R.random()*6.28; q=math.sqrt(R.random())*r*.8; inst(g,(x+q*math.cos(a),y+q*math.sin(a),.05+r*.34+R.random()*r*.3*(1-q/r)),(R.random()*3,R.random()*3,R.random()*3),R.uniform(.7,1.1))
def nuts(cx,cy,rx,m,n,sz,sc):
    g=ball((0,0,-94-cx),sz,m,sc,seg=16)
    for i in range(n): a=R.random()*6.28; q=math.sqrt(R.random()); inst(g,(cx+q*rx*math.cos(a),cy+q*rx*math.sin(a),.03+sz*.45+(1-q)*rx*.55*R.random()+.02),(R.uniform(-.35,.35),R.uniform(-.35,.35),R.random()*6.28),R.uniform(.88,1.1))
def coconut(at,r,rot):
    e=empty(); o=ball((0,0,0),r,coir,(1.22,1,1),seg=64); o.parent=e; tip=lathe('tip',smoothprof([(.0005,r*.62),(r*.05,r*.5),(r*.16,r*.2),(r*.42,-.05*r)],6),coir,32); tip.parent=e; tip.rotation_euler=(0,PI/2,0); tip.location=(r*1.14,0,0)
    g=ball((0,0,-99),.010,coir,(9,1,1),seg=6)
    for i in range(900): z=1-2*(i+.5)/900; a=i*2.39996; q=math.sqrt(1-z*z); n=Vector((z*1.0/1.22,q*math.cos(a),q*math.sin(a))).normalized(); t=Vector((1,R.uniform(-.5,.5),R.uniform(-.5,.5))); t=(t-t.dot(n)*n).normalized(); o2=inst(g,(1.22*r*z*1.005,r*q*math.cos(a)*1.005,r*q*math.sin(a)*1.005)); o2.rotation_mode='QUATERNION'; o2.rotation_quaternion=(t+n*.10).to_track_quat('X','Z'); o2.scale=(9*R.uniform(.6,1.3),1,1); o2.parent=e
    for q in range(17):
        x=(-.34+.68*(q/16))*r+R.uniform(-.01,.01); rr=r*math.sqrt(max(.01,1-(x/(1.22*r))**2))*1.012; P=[(x+.03*r*math.sin(a+q)+.05*r*math.cos(a),rr*math.cos(a),rr*math.sin(a)) for a in [2*PI*i/60 for i in range(60)]]; tube(P,r*.026,mauli if q%3 else mauliy,True,4).parent=e
    e.matrix_world=Matrix.Translation(at)@Matrix.Rotation(rot,4,'Z'); return e
def coin(m,r=1):
    lathe('c',smoothprof([(.0005,.05),(r*.86,.05),(r*.88,.09),(r*.97,.095),(r*1.0,.07),(r*1.0,-.07),(.0005,-.07)],5),m,200); b=ball((0,0,-97),.022*r,m,seg=10); [inst(b,(r*.80*math.cos(a),r*.80*math.sin(a),.052)) for a in [2*PI*i/56 for i in range(56)]]
    g=ball((0,0,-98),.075*r,m,(1.65,.62,.45),seg=16)
    for sd in(-1,1):
        P=[(sd*r*.60*math.cos(a),r*.60*math.sin(a),.055) for a in [-1.25+2.15*i/20 for i in range(21)]]; tube(P,.013*r,m)
        for i in range(9):
            a=-.95+1.75*i/8
            for q in(-1,1): t=(PI/2+a+q*.55) if sd>0 else (PI/2-a-q*.55); inst(g,(sd*r*(.60+q*.055)*math.cos(a),r*(.60+q*.055)*math.sin(a),.07),(0,0,t),.86)
def full():
    plate(); coconut((-.55,.78,.52),.48,.42); 
    L=[(.62,.92,.30),(1.10,.55,.30),(.60,.40,.30),(1.16,1.06,.28),(.86,.70,.74)]; [ladoo((x,y,z),.285,300) for x,y,z in L]
    katori(-1.38,.12,.30,'roli'); katori(-1.22,-.55,.33,'rice'); nuts(-.42,-.82,.42,alm,64,.105,(1.55,.92,.55)); nuts(1.28,-.32,.36,kaju,44,.115,(1.5,.70,.6)); nuts(.62,-1.12,.38,khaj,26,.155,(1.75,.72,.70)); marigold((.02,1.42,.10),.26); marigold((-1.18,1.0,.08),.25,mar2); marigold((1.52,.32,.10),.20,mar2); marigold((-.98,-1.10,.08),.24)
O=f'/home/claude/r3d/thaal/{k}.png'; light('AREA',(-3.4,2.6,5.2),560,(1,.93,.82),1.8,target=(0,0,0)); light('AREA',(3.8,-1.8,3.4),170,(1,.70,.55),1.6,target=(0,0,.2)); world((1.,.80,.56),1.0)
if k=='thaal': full(); c=cam((0,0,9),(0,0,0),50); c.data.type='ORTHO'; c.data.ortho_scale=4.32; render(O,sz,sz,spp,alpha=True,exp=.18)
if k=='ladoo': ladoo((0,0,0),1,620); cam((0,-7,2.0),(0,0,0),100); render(O,sz,sz,spp,alpha=True,exp=.12)
if k=='coin': coin(silver); c=cam((0,0,8),(0,0,0),50); c.data.type='ORTHO'; c.data.ortho_scale=2.06; render(O,sz,sz,spp,alpha=True,exp=.18)
if k=='thaalp': silk((.62,.01,.12),.07,3); full(); cam((-.5,-7.4,4.6),(0,.05,.25),66,2.8); render(O,sz,sz,spp,exp=-.05)
if k=='ladoop':
    silk((.98,.55,.03),.07,5); katori(0,0,1.7,''); L=[(math.cos(a)*q,math.sin(a)*q,z) for q,z,n in((.98,.72,6),(.0,.80,1),(.52,1.22,3),(.0,1.68,1)) for a in [2*PI*i/n+z for i in range(n)]]; [ladoo(p,.48,360) for p in L]; marigold((-2.0,-1.0,.05),.40); marigold((2.05,-.6,.05),.34,mar2); cam((.4,-7.6,3.6),(0,.05,.75),66,3.0); render(O,sz,sz,spp,exp=-.05)
