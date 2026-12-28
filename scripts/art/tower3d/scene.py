# The coupe tower of the cocktail evening: twenty glasses in four storeys, empty and full, and three photographs. python scene.py <empty|full|pour|bar|cherry> size samples
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; sz=int(sys.argv[2]); spp=int(sys.argv[3]); s=reset(); s.cycles.max_bounces=14; s.cycles.transmission_bounces=14; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.view_settings.look='AgX - Punchy'
glass=mat('glass',(1,1,1),0,0,Transmission_Weight=1,IOR=1.42); drink=mat('drink',(1.,.40,.05),0,0,Transmission_Weight=.92,IOR=1.33); drink2=mat('drink2',(.95,.12,.10),0,0,Transmission_Weight=.88,IOR=1.33); foam=mat('foam',(1.,.86,.62),.4,Subsurface_Weight=.4); brass=mat('brass',(.98,.66,.24),.16,1); marble=mat('marble',(.92,.90,.84),.14,Coat_Weight=.5); ramp(marble,[(.40,(.93,.91,.86)),(.52,(.60,.62,.58)),(.56,(.94,.92,.87))],sc=1.6,detail=10); velvet=mat('velvet',(.004,.075,.055),.8,Sheen_Weight=.7); cherry=mat('cherry',(.55,.003,.02),.06,Coat_Weight=1); stem=mat('stem',(.16,.26,.03),.5)
prof=[(.0005,.0),(.39,.0),(.41,.004),(.415,.012),(.41,.020),(.39,.024),(.30,.030),(.18,.038),(.10,.05),(.040,.12),(.032,.55),(.045,.76),(.10,.82),(.42,.92),(.56,1.005),(.66,1.10),(.703,1.20),(.7185,1.300),(.7195,1.316),(.7175,1.3205),(.7095,1.3205),(.7075,1.316),(.7062,1.300),(.690,1.205),(.647,1.11),(.55,1.02),(.41,.94),(.09,.845),(.0005,.84)]
G=lathe('g',prof,glass,96); D=lathe('d',[(.0005,.846),(.088,.851),(.408,.946),(.548,1.026),(.645,1.116),(.688,1.211),(.700,1.270),(.699,1.288),(.692,1.293),(.0005,1.292)],drink,96); F=lathe('f',smoothprof([(.60,1.292),(.655,1.306),(.697,1.292)],4),foam,96)
import bmesh
for o in(G,D):
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b,verts=b.verts,dist=2e-3); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free()
def put(o,at,sc=1,rz=0): q=o.copy(); q.location=at; q.scale=(sc,sc,sc); q.rotation_euler=(0,0,rz); bpy.context.scene.collection.objects.link(q); return q
for o in(G,D,F): o.location=(0,0,-60)
R=random.Random(4); a=1.46; H=1.325
def tower(full,floors=4):
    for f in range(floors):
        n=floors-f
        for i in range(n):
            for j in range(n-i):
                x=(i+j*.5-(n-1)*.5)*a; y=(j-(n-1)/3)*a*.866; z=f*H; r=R.random()*6; put(G,(x,y,z),1,r)
                if full: put(D,(x,y,z),1,r); put(F,(x,y,z),1,r)
def ball(at,r,m): bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=r,location=at); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def bokeh(y=16,n=150,z0=-3,z1=10):
    for i in range(n):
        c=R.choice(((1,.62,.22),(1,.78,.42),(.30,1,.72),(1,.45,.20),(.9,.95,1))); m=mat('b%d'%i,c,.5); q=m.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=(*c,1); q.inputs['Emission Strength'].default_value=R.uniform(6,34); ball((R.uniform(-13,13),y+R.uniform(0,7),z0+(z1-z0)*R.random()**1.8),R.uniform(.03,.075),m)
def base(): lathe('t',smoothprof([(.0005,-.02),(3.1,-.02),(3.2,-.05),(3.2,-.22),(3.1,-.26),(.0005,-.26)],4),marble,160); lathe('r',smoothprof([(3.19,-.05),(3.27,-.07),(3.27,-.20),(3.19,-.22)],4),brass,160)
light('AREA',(-4.6,-3.4,7),560,(1,.88,.66),1.6,target=(0,0,2.4)); light('AREA',(5,-2.6,4),300,(.55,1.,.82),1.4,target=(0,0,2)); light('AREA',(0,5,7),520,(1,.72,.40),2.6,target=(0,0,2.6)); light('AREA',(0,-6,1.0),90,(1,.85,.6),3,target=(0,0,1.5)); world((.012,.055,.045),1.0); O=f'/home/claude/r3d/tower/{k}.png'
if k in('empty','full'):
    base(); tower(k=='full'); bokeh(); c=cam((0,-15.5,4.2),(0,0,2.42),62,.42); c.data.dof.focus_distance=15.0; render(O,int(sz*.72),sz,spp,exp=.75)
if k=='cherry':
    base(); put(G,(0,0,0)); put(D,(0,0,0)); put(F,(0,0,0)); ball((.10,-.25,1.27),.12,cherry); put(G,(1.55,.9,0)); q=put(D,(1.55,.9,0)); q.data=q.data.copy(); q.data.materials[0]=drink2; put(G,(-1.5,1.3,0)); put(D,(-1.5,1.3,0)); bokeh(12,120,-1,7); c=cam((-.3,-6.4,2.35),(.12,.1,.86),70,.55); c.data.dof.focus_distance=6.3; render(O,sz,sz,spp,exp=.75)
if k=='pour':
    base(); tower(True,3); bokeh(12,120,-1,9); lathe('st',smoothprof([(.035,9),(.030,5.2),(.045,4.1),(.09,3.95)],6),drink,32); c=cam((-1.4,-8.4,5.2),(.05,0,3.0),66,.55); c.data.dof.focus_distance=8.6; render(O,sz,sz,spp,exp=.75)
if k=='bar':
    base(); 
    for i in range(5): p=put(G,(-2.0+i*1.0,.5-.18*abs(i-2),0),.68); q=put(D,p.location,.68); q.data=q.data.copy(); q.data.materials[0]=(drink,drink2)[i%2]; put(F,p.location,.68); ball((p.location.x+.05,p.location.y-.16,.875),.075,cherry)
    bokeh(12,140,-1,7); c=cam((.2,-7.2,2.7),(0,.3,.46),58,.55); c.data.dof.focus_distance=7.2; render(O,sz,sz,spp,exp=.75)
