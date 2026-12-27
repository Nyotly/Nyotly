# one bay of a lake-palace front, seen straight on; the window is left open so the page can put its own light behind it
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
O='/home/claude/r3d/jh/'; mode=sys.argv[1] if len(sys.argv)>1 else 'test'; s=reset()
stone=mat('stone',(.80,.70,.62),.62,bump=(9,.10)); ramp(stone,[(.3,(.66,.55,.49)),(.7,(.84,.75,.67))],sc=1.4); carve=mat('carve',(.86,.76,.67),.55); gold=mat('gold',(.90,.55,.16),.24,1); wood=mat('wood',(.10,.035,.02),.42,bump=(14,.12)); teal=mat('teal',(.02,.13,.15),.4)
W=4.0
def box_(sx,sy,sz,loc,m,bv=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); q=o.modifiers.new('b','BEVEL'); q.width=bv; q.segments=3; o.data.materials.append(m); return o
def sph(r,loc,m,sc=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=32,ring_count=18,location=loc); o=bpy.context.object; o.scale=sc; o.data.materials.append(m); [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
def lathe(P,loc,m,n=48,flute=0,half=False):
    v=[];f=[]; k=len(P)
    for r,z in P:
        for j in range(n): a=2*PI*j/n; q=r*(1+flute*abs(math.sin(a*8))); v.append((loc[0]+q*math.cos(a),loc[1]+q*math.sin(a),loc[2]+z))
    for i in range(k-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    return mesh('l',v,f,m)
def cusp(w,sp,ah,x0=0,z0=0,foils=7,dep=.10,n=9):
    "a cusped arch: from the left foot, over the top, to the right foot"
    base=lambda t:(-w/2*math.cos(PI*t)*(1-.10*math.sin(PI*t)**6), sp+ah*(math.sin(PI*t)**.82)*(1+.10*(1-abs(2*t-1))**5)); pts=[(-w/2,0),(-w/2,sp*.5)]
    for i in range(foils):
        a,b=base(i/foils),base((i+1)/foils); d=(b[0]-a[0],b[1]-a[1]); L=math.hypot(*d); nx,nz=-d[1]/L,d[0]/L
        for j in range(n if i<foils-1 else n+1): t=j/n; h=math.sin(PI*t)**.7*L*.36; pts.append((a[0]+d[0]*t+nx*h,a[1]+d[1]*t+nz*h))
    pts+=[(w/2,sp*.5),(w/2,0)]; return [(x0+x,z0+z) for x,z in pts]
def plate(outer,holes,y,ex,m,bv=.018):
    c=bpy.data.curves.new('p','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ex; c.bevel_depth=bv; c.bevel_resolution=2
    for P in [outer]+holes:
        sp=c.splines.new('POLY'); sp.points.add(len(P)-1); [setattr(sp.points[i],'co',(x,z,0,1)) for i,(x,z) in enumerate(P)]; sp.use_cyclic_u=True
    o=bpy.data.objects.new('p',c); o.rotation_euler=(PI/2,0,0); o.location=(0,y,0); c.materials.append(m); s.collection.objects.link(o); return o
rect=lambda a,b,c,d:[(a,c),(b,c),(b,d),(a,d)]
Z0=2.05; WW,SP,AH=1.62,1.55,.95      # the sill, and the window
hole=cusp(WW,SP,AH,0,Z0)
plate(rect(-W/2-.02,W/2+.02,-1.2,7.6),[hole],0,.16,stone)
# a moulded frame round the opening, a carved spandrel panel
plate(rect(-1.16,1.16,Z0-.02,Z0+3.02),[cusp(WW+.02,SP,AH+.01,0,Z0)],-.22,.05,carve); 
for x in(-1.24,1.24): box_(.10,.14,3.16,(x,-.24,Z0+1.5),carve)
box_(2.62,.20,.10,(0,-.27,Z0+3.06),carve)
for x in(-.86,.86): sph(.15,(x,-.29,Z0+2.64),carve,(1,.35,1)); [sph(.055,(x+.17*math.cos(a),-.29,Z0+2.64+.17*math.sin(a)),carve,(1,.4,1)) for a in [2*PI*i/8 for i in range(8)]]
# the balcony
box_(2.55,.95,.14,(0,-.62,Z0-.07),carve,.03); box_(2.72,1.06,.07,(0,-.64,Z0-.17),carve,.03)
lathe([(1.16,-.21),(1.02,-.34),(.98,-.50),(.72,-.62),(.70,-.74),(.40,-.92),(.34,-1.06),(.13,-1.22),(.10,-1.32),(0,-1.42)],(0,-.30,Z0),carve,64,.05)
def jali(x0,x1,z0,z1,y,m,k=.17):
    nx=max(1,round((x1-x0)/k)); nz=max(1,round((z1-z0)/k)); H=[]; a=(x1-x0)/nx; b=(z1-z0)/nz
    for i in range(nx):
        for j in range(nz):
            cx=x0+(i+.5)*a; cz=z0+(j+.5)*b; H.append([(cx+a*.40*math.cos(t)*(1+.22*math.cos(4*t)),cz+b*.40*math.sin(t)*(1+.22*math.cos(4*t))) for t in [2*PI*q/16 for q in range(16)]])
    return plate(rect(x0-.03,x1+.03,z0-.03,z1+.03),H,y,.022,m,.006)
jali(-1.08,1.08,Z0+.05,Z0+.56,-1.02,carve); box_(2.42,.12,.08,(0,-1.02,Z0+.65),carve,.03)
for x in(-1.18,1.18): box_(.13,.13,.74,(x,-1.02,Z0+.33),carve,.03); sph(.085,(x,-1.02,Z0+.80),gold)
# slim columns and the curved roof, with a small dome
for x in(-1.18,1.18): lathe([(.10,0),(.10,.10),(.07,.16),(.085,.7),(.06,1.5),(.06,1.62),(.12,1.74),(.13,1.84),(.15,1.90),(.10,1.96),(.10,2.35)],(x,-1.02,Z0+.76),carve,24)
v=[];f=[];n=61
for i in range(n):
    u=2*i/(n-1)-1; z=Z0+2.92+.50*(1-abs(u)**2.2); x=u*1.62
    for y,dz in((-1.34,-.16),(-1.34,-.08),(-.72,.22),(-.10,.30),(-.10,.10)): v.append((x*(1 if y<-1 else .93),y,z+dz))
for i in range(n-1):
    for j in range(4): f.append((i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1))
o=mesh('roof',v,f,carve); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.05
for i in range(25): u=2*(i+.5)/25-1; sph(.034,(u*1.60,-1.36,Z0+2.92+.50*(1-abs(u)**2.2)-.20),gold)
lathe([(.62,0),(.64,.06),(.58,.10),(.62,.22),(.66,.40),(.60,.62),(.44,.82),(.22,.96),(.08,1.02),(.10,1.06),(.05,1.10),(.09,1.20),(.03,1.28),(.015,1.52),(0,1.54)],(0,-.55,Z0+3.60),carve,64,.045); sph(.05,(0,-.55,Z0+5.05),gold); sph(.075,(0,-.55,Z0+4.72),gold)
# cornice, small blind arches and the parapet above; a plinth with niches below
box_(W+.1,.40,.12,(0,-.12,6.02),carve); box_(W+.1,.28,.08,(0,-.12,5.88),carve)
for i in range(8):
    x=-W/2+(i+.5)*W/8
    if abs(x)>.75: plate(rect(x-.23,x+.23,6.14,6.92),[cusp(.32,.30,.24,x,6.20,5)],-.20,.03,carve,.008)
box_(W+.1,.34,.10,(0,-.14,6.98),carve)
for i in range(12): x=-W/2+(i+.5)*W/12; plate([(x-.14,7.03),(x+.14,7.03),(x+.14,7.22),(x+.09,7.32),(x,7.44),(x-.09,7.32),(x-.14,7.22)],[],-.16,.05,carve,.012)
for sx in(-1,1):   # half pilasters at the joins, so that the bays tile
    box_(.34,.22,8.2,(sx*W/2,-.16,2.2),carve,.03); box_(.46,.30,.16,(sx*W/2,-.18,5.72),carve,.03); box_(.46,.32,.22,(sx*W/2,-.18,.30),carve,.03)
    for k in range(9): sph(.05,(sx*(W/2-.0),-.29,1.0+k*.52),gold if k%3==1 else carve,(1,.4,1))
box_(W+.1,.34,.14,(0,-.14,.12),carve); box_(W+.1,.50,1.3,(0,-.10,-.62),stone)
for x in(-1.45,1.45): plate(rect(x-.36,x+.36,.40,1.62),[cusp(.48,.55,.34,x,.48,5)],-.20,.04,carve,.01); L=light('POINT',(x,-.34,.72),9,(1,.55,.22),.05); lathe([(.10,0),(.13,.06),(.05,.05),(.0,.03)],(x,-.22,.50),gold,20)
# lamps on the wall
for x in(-1.62,1.62):
    lathe([(.0,.0),(.05,.02),(.10,.10),(.10,.36),(.12,.38),(.07,.50),(.02,.56),(.02,.70)],(x,-.42,Z0+1.75),mat('glass',(1,.62,.28),.3,0,Emission_Color=(1,.52,.18,1),Emission_Strength=4.5),20); sph(.035,(x,-.42,Z0+2.46),gold); light('POINT',(x,-.62,Z0+2.0),26,(1,.60,.28),.12)
world((.20,.22,.50),.55); light('AREA',(-6,-7,8),620,(.62,.60,1),5,target=(0,0,3)); light('AREA',(5,-6,1),190,(1,.52,.42),4,target=(0,0,3)); light('AREA',(0,-.5,Z0+1.2),30,(1,.72,.42),1.2,target=(0,-3,Z0+1))
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; e=bpy.data.objects.new('c',c); e.rotation_euler=(PI/2-math.radians(3),0,0); s.collection.objects.link(e); s.camera=e; c.ortho_scale=W; e.location=(0,-12,3.55+12*math.tan(math.radians(3))*1.0)
if mode=='test': render(O+'t.png',400,860,20,alpha=True,exp=.12)
elif mode=='bay': render(O+'bay.png',1000,2150,110,alpha=True,exp=.12)
if mode in('leaf','all'):
    for o in list(bpy.data.objects):
        if o.type in('MESH','CURVE'): o.hide_render=True
    w,H=.86,2.62; box_(w,.08,H,(0,0,0),wood,.015)
    for z,h in((-.86,.66),(0,.78),(.86,.66)): plate(rect(-w/2+.09,w/2-.09,z-h/2,z+h/2),[rect(-w/2+.16,w/2-.16,z-h/2+.07,z+h/2-.07)],-.06,.02,wood,.01); box_(w-.40,.05,h-.24,(0,-.055,z),teal,.03); sph(.07,(0,-.09,z),gold,(1,.4,1)); [sph(.022,(.13*math.cos(a),-.085,z+.13*math.sin(a)),gold) for a in [2*PI*i/8 for i in range(8)]]
    for z in(-1.24,-.43,.43,1.24): [sph(.026,(x,-.05,z),gold,(1,.6,1)) for x in(-.36,-.18,0,.18,.36)]
    bpy.ops.mesh.primitive_torus_add(major_radius=.08,minor_radius=.014,location=(.33,-.10,.0),rotation=(PI/2,0,0)); bpy.context.object.data.materials.append(gold)
    light('AREA',(-2,-4,2),160,(1,.80,.66),1.5,target=(0,0,0)); c.ortho_scale=w; e.rotation_euler=(PI/2,0,0); e.location=(0,-9,0); render(O+'leaf.png',430,1310,80,alpha=True,exp=.45)
