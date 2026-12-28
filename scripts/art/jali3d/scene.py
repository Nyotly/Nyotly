# The jali lantern of the sagai: a pierced brass onion that parts into two halves, and three photographs lit by it.
# python scene.py <lamp|left|right|wall|rings|arch> size samples
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; sz=int(sys.argv[2]); spp=int(sys.argv[3]); s=reset(); s.cycles.max_bounces=7; s.view_settings.look='AgX - Punchy'
brass=mat('brass',(.96,.60,.18),.22,1); inner=mat('inner',(1.,.74,.36),.5,.6); gold=mat('gold',(1.,.70,.28),.10,1); silver=mat('silver',(.93,.93,.92),.10,1)
def star(x,y,r): return min(max(abs(x),abs(y)),(abs(x)+abs(y))*.7071)-r
def body(side=0,nu=960,nv=520):
    PR=smoothprof([(.10,1.42),(.16,1.30),(.40,1.12),(.78,.80),(1.0,.30),(1.02,-.10),(.86,-.56),(.52,-.90),(.20,-1.08),(.10,-1.16)],24); L=[0]
    for a,b in zip(PR,PR[1:]): L.append(L[-1]+math.hypot(a[0]-b[0],a[1]-b[1]))
    T=L[-1]; j=0; P=[]
    for i in range(nv+1):
        d=T*i/nv
        while j<len(L)-2 and L[j+1]<d: j+=1
        t=(d-L[j])/max(1e-9,L[j+1]-L[j]); P.append((PR[j][0]+(PR[j+1][0]-PR[j][0])*t,PR[j][1]+(PR[j+1][1]-PR[j][1])*t,d))
    V=[(r*math.cos(2*PI*q/nu),r*math.sin(2*PI*q/nu),z) for r,z,_ in P for q in range(nu)]; F=[]; n=16; rows=10
    for i in range(nv):
        r=(P[i][0]+P[i+1][0])/2; d=(P[i][2]+P[i+1][2])/2; v=d/T*rows
        for q in range(nu):
            th=(q+.5)/nu*2*PI; c=math.cos(th)
            if side and c*side<0: continue
            u=th/(2*PI)*n; hole=False; sc=min(1,r*2*PI/n/(T/rows))
            if .8<v<rows-.8:
                x=(u%1)-.5; y=(v%1)-.5; hole=star(x*sc,y,.31*sc)<0 or abs(((u+.5)%1)-.5)*sc+abs(((v+.5)%1)-.5)<.13*sc
            if hole: continue
            a=i*nu+q; b=i*nu+(q+1)%nu; F.append((a,b,b+nu,a+nu))
    o=mesh('lamp',V,F,brass); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.028; m.offset=0; return o
def ring(R0,r0,z,m,rot=None,at=(0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R0,minor_radius=r0,major_segments=120,minor_segments=20,location=(at[0],at[1],z)); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if rot: o.rotation_euler=rot
    return o
def crown(): ring(.17,.035,1.32,brass); lathe('cap',smoothprof([(.0005,1.72),(.05,1.70),(.09,1.60),(.05,1.52),(.13,1.44),(.16,1.36)],8),brass,48); ring(.10,.022,1.80,brass,(PI/2,0,0)); [ring(.075,.019,1.95+q*.135,brass,(PI/2,0,PI/2*(q%2))) for q in range(14)]
def tail(): lathe('fin',smoothprof([(.12,-1.12),(.15,-1.18),(.06,-1.26),(.09,-1.36),(.03,-1.48),(.0005,-1.60)],8),brass,48)
def bulb(p=900,rad=.03): 
    d=bpy.data.lights.new('b','POINT'); d.energy=p; d.color=(1,.66,.30); d.shadow_soft_size=rad; o=bpy.data.objects.new('b',d); bpy.context.scene.collection.objects.link(o); return o
def plaster(col): m=mat('pl',col,.92,bump=(9,.12)); return m
O=f'/home/claude/r3d/jali/{k}.png'
if k in('lamp','left','right'):
    side={'lamp':0,'left':-1,'right':1}[k]; body(side); 
    if k=='lamp': crown(); tail()
    g=mat('fl',(1,.75,.4),.5); g.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.62,.24,1); g.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9
    if k=='lamp': bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=.46,location=(0,0,-.05)); bpy.context.object.data.materials.append(g)
    bulb(170,.3); light('AREA',(-3.4,-4,4),300,(1,.86,.66),1.6,target=(0,0,0)); light('AREA',(3.6,-3,1),130,(1,.45,.55),1.6,target=(0,0,0)); world((.50,.32,.40),.55)
    c=cam((0,-9,.35),(0,0,.42 if k=='lamp' else .12),60); c.data.type='ORTHO'; c.data.ortho_scale=4.6 if k=='lamp' else 2.9; render(O,int(sz*.60) if k=='lamp' else sz,sz,spp,alpha=True,exp=.25)
else:
    b=body(0,720,400); crown(); tail(); w=plaster((.80,.30,.24) if k!='arch' else (.30,.26,.60))
    if k=='wall':
        mesh('w',[(-9,1.7,-6),(9,1.7,-6),(9,1.7,8),(-9,1.7,8)],[(0,1,2,3)],w); bulb(420,.012); cam((-1.1,-6.4,.4),(-.35,1,.05),42); world((.10,.05,.14),.5)
    if k=='rings':
        for o in list(bpy.data.objects): o.location.z+=2.7
        l=bulb(620,.012); l.location=(0,0,2.65); mesh('f',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],plaster((.10,.34,.27))); ring(.62,.075,.075,gold,None,(-.35,-1.9)); q=ring(.52,.07,.44,silver,(1.05,.0,.5),(.34,-1.62)); cam((-.2,-6.2,3.0),(.0,-1.75,.2),70); world((.08,.12,.12),.6)
    if k=='arch':
        import bmesh; b.location=(0,0,.9); 
        for o in list(bpy.data.objects):
            if o is not b: o.location.z+=.9
        l=bulb(700,.012); l.location=(0,0,.9)
        for y in(1.6,4.4,7.2):
            n=40; A=[(-1.7+0*i,0) for i in range(1)]; arch=[(1.62*math.cos(PI*i/n)*1.0,.55+1.75*math.sin(PI*i/n)**.8+.20*max(0,1-abs(i-n/2)/3.5)) for i in range(n+1)]; pts=[(1.62,-3.0)]+arch+[(-1.62,-3.0)]; V=[];F=[]
            for d in(0,.55):
                for x,z in pts: V.append((x,y+d,z))
                for x,z in pts: V.append((x*3.2 if abs(x)>.1 or z<0 else x,y+d,max(z*2.6,z) if z>.4 else z))
            m=len(pts)
            for i in range(m-1): F.append((i,i+1,m+i+1,m+i)); F.append((2*m+i,2*m+i+1,i+1,i)); 
            mesh('ar',V,F,w)
        mesh('f',[(-9,-9,-2.6),(9,-9,-2.6),(9,12,-2.6),(-9,12,-2.6)],[(0,1,2,3)],plaster((.42,.34,.62))); mesh('e',[(-9,9.5,-6),(9,9.5,-6),(9,9.5,9),(-9,9.5,9)],[(0,1,2,3)],plaster((.75,.30,.30))); cam((-.5,-7.2,.1),(0,2,.35),40); world((.10,.08,.2),.6)
    render(O,sz,sz,spp,exp=.35)
