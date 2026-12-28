# Pink Mirrorball: the photographs in the booth. python scene.py <ball|specs|coupe|cake|hearts|lips> <size> <samples>
import bpy, math, sys, random
from mathutils import Vector, noise
what,size,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=bpy.context.collection
def lin(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return [x/12.92 if x<.04045 else((x+.055)/1.055)**2.4 for x in c]+[1]
def mat(n,c,r=.4,m=0,t=0,sheen=0,coat=0,em=0,ior=1.45,sss=0):
    k=bpy.data.materials.new(n); k.use_nodes=True; b=k.node_tree.nodes['Principled BSDF']; I=b.inputs; I['Base Color'].default_value=lin(c); I['Roughness'].default_value=r; I['Metallic'].default_value=m; I['Transmission Weight'].default_value=t; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat; I['Sheen Weight'].default_value=sheen; I['Subsurface Weight'].default_value=sss; I['Emission Color'].default_value=lin(c); I['Emission Strength'].default_value=em; return k
def mesh(n,V,F,m,smooth=True):
    d=bpy.data.meshes.new(n); d.from_pydata(V,[],F); d.update(); o=bpy.data.objects.new(n,d); C.objects.link(o); d.materials.append(m)
    if n in 'gd': import bmesh; b=bmesh.new(); b.from_mesh(d); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(d); b.free()
    if smooth:
        for p in d.polygons: p.use_smooth=True
    return o
def lathe(n,P,m,seg=96,at=(0,0,0),smooth=True):
    V=[(at[0]+r*math.cos(j/seg*math.tau),at[1]+r*math.sin(j/seg*math.tau),at[2]+z) for r,z in P for j in range(seg)]; F=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(len(P)-1) for j in range(seg)]; return mesh(n,V,F,m,smooth)
def sph(n,r,at,m,s=48): bpy.ops.mesh.primitive_uv_sphere_add(segments=s,ring_count=s//2,radius=r,location=at); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def satin(col='#E8468F',back=True):
    N=260; V=[]; m=mat('satin',col,.30,sheen=.3,coat=.25)
    for j in range(N+1):
        for i in range(N+1):
            x=(i/N-.5)*9; y=(j/N-.5)*9+1; f=noise.noise(Vector((x*.55+3,y*.30,1)))*1.4; a=x*1.5+y*.7+f*3.4; z=.16*math.sin(a)+.07*math.sin(a*2.1+f*4)+.10*noise.noise(Vector((x*.8,y*.8,5))); d=math.hypot(x,y); z*=min(1,max(.12,(d-.5)/1.3)); 
            if back and y>1.6: q=y-1.6; z+=q*q*.55; y=1.6+q*.75
            V.append((x,y,z-.02))
    mesh('satin',V,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(N) for i in range(N)],m)
def hp(t): return (16*math.sin(t)**3/17, (13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)+2.4)/17)
def heart(n,s,at,m,depth=.42,rot=(math.pi/2,0,0)):
    A,B=120,28; V=[]
    for i in range(B+1):
        ph=(i/B-.5)*math.pi; c=math.cos(ph)**.62; z=math.sin(ph)*depth
        for j in range(A): x,y=hp(j/A*math.tau); w=1+.012*math.sin(j*1.9)*math.cos(ph)**6*4*0; V.append((x*c*w,y*c*w,z))
    o=mesh(n,V,[(i*A+j,i*A+(j+1)%A,(i+1)*A+(j+1)%A,(i+1)*A+j) for i in range(B) for j in range(A)],m); o.scale=(s,s,s); o.location=at; o.rotation_euler=rot; return o
def light(at,to,e,s,c='#FFFFFF'):
    d=bpy.data.lights.new('a','AREA'); d.energy=e; d.size=s; d.color=lin(c)[:3]; o=bpy.data.objects.new('a',d); C.objects.link(o); o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler()
def cam(at,to,mm=60,f=3.2):
    d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); C.objects.link(o); o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler(); d.lens=mm; d.dof.use_dof=True; d.dof.aperture_fstop=f; d.dof.focus_distance=(Vector(to)-Vector(at)).length; S.camera=o
def mirrorball(r,at,n=28):
    m=mat('mirror','#F4EEF6',.03,1); g=mat('grout','#3A1028',.6); sph('core',r*.985,at,g); V=[];F=[]
    for i in range(n):
        la=(i+.5)/n*math.pi-math.pi/2; k=max(3,int(math.cos(la)*n*2)); h=math.pi/n*.46*r
        for j in range(k):
            lo=(j+(i%2)*.5)/k*math.tau; N=Vector((math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la))); q=(N+Vector([random.uniform(-.03,.03) for _ in range(3)])).normalized(); u=Vector((-math.sin(lo),math.cos(lo),0)); u=(u-q*u.dot(q)).normalized(); v=q.cross(u); w=math.pi*math.cos(la)*r/k*.92; c=Vector(at)+N*r; b=len(V); V+=[tuple(c+u*a*w+v*e*h) for a,e in((-1,-1),(1,-1),(1,1),(-1,1))]; F.append((b,b+1,b+2,b+3))
    mesh('tiles',V,F,m,False)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); wv=nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value=.32 if what=='hearts' else .9; wv.inputs['Distortion'].default_value=5; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(.5,.4,.3); rp=nt.nodes.new('ShaderNodeValToRGB'); E=rp.color_ramp.elements; E[0].color=lin('#5A0A36'); E[0].position=.12; E[1].color=lin('#FFE9F2'); E[1].position=.92; q=E.new(.5); q.color=lin('#F0579C'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],wv.inputs[0]); nt.links.new(wv.outputs[1],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.62
gold=mat('gold','#F2B45C',.16,1); chrome=mat('foil','#FF5FA6',.13,1); rose=mat('foil2','#FFB3D3',.12,1); red=mat('foil3','#E01058',.13,1)
light((-3,-2.5,4.5),(0,0,.5),230,1.6); light((3.6,-1,2.6),(0,0,.5),190,.8,'#FFB0D4'); light((0,3.4,4.6),(0,.4,.6),260,1.4,'#FFD9B8')
if what=='ball': satin(); mirrorball(.95,(0,.1,.90)); [mirrorball(r,p,n) for r,p,n in((.30,(-1.15,-.75,.30),14),(.20,(.95,-.95,.22),11))]; cam((.6,-6.4,2.5),(0,0,.80),62)
if what=='specs':
    satin('#F285B4'); fr=mat('frame','#D6106A',.12,coat=1); ln=mat('lens','#33051E',.04,coat=1)
    for sx in(-1,1):
        P=[hp(t/90*math.tau) for t in range(90)]; cu=bpy.data.curves.new('h','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.075; cu.bevel_resolution=6; sp=cu.splines.new('POLY'); sp.points.add(89); sp.use_cyclic_u=True
        for p,(x,y) in zip(sp.points,P): p.co=(x*.62,0,y*.60,1)
        o=bpy.data.objects.new('h',cu); C.objects.link(o); cu.materials.append(fr); o.location=(sx*.76,-.1,.68); o.rotation_euler=(-.16,0,sx*.06); l=heart('l',.60,(sx*.76,-.1,.68),ln,.05,(math.pi/2-.16,0,sx*.06))
        bpy.ops.mesh.primitive_cylinder_add(radius=.045,depth=1.9,location=(sx*1.33,.84,.86),rotation=(math.pi/2+.12,0,0)); bpy.context.object.data.materials.append(fr)
    bpy.ops.mesh.primitive_torus_add(major_radius=.17,minor_radius=.055,location=(0,-.10,.86),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(fr); mirrorball(.34,(1.55,.9,.4),15); cam((-1.2,-5.4,2.3),(0,0,.62),62)
if what=='coupe':
    satin('#D92C7C'); gl=mat('glass','#FFFFFF',0,t=1); dr=mat('drink','#FF6E9E',.0,t=.86,ior=1.34); 
    def coupe(x,y,k=1):
        P=[(0,.0),(.42,.0),(.44,.02),(.10,.06),(.045,.14),(.036,.60),(.05,.82),(.10,.88),(.42,.98),(.66,1.16),(.72,1.38),(.705,1.38),(.645,1.17),(.41,1.0),(.09,.905),(0,.90)]; lathe('g',[(r*k,z*k) for r,z in P],gl,96,(x,y,.04)); lathe('d',[(r*k,z*k) for r,z in[(0,.906),(.088,.911),(.408,1.006),(.640,1.174),(.690,1.345),(0,1.345)]],dr,96,(x,y,.04))
        ch=mat('cherry','#C00830',.08,coat=1); sph('c',.13*k,(x+.12*k,y-.22*k,1.32*k),ch); cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.010; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(1); a,b=sp.bezier_points; a.co=(x+.12*k,y-.22*k,1.44*k); b.co=(x+.42*k,y-.1*k,1.86*k); a.handle_left_type=a.handle_right_type=b.handle_left_type=b.handle_right_type='AUTO'; o=bpy.data.objects.new('s',cu); C.objects.link(o); cu.materials.append(mat('stem','#5A7A1E',.5))
    coupe(-.62,0); coupe(.80,.55,.95); mirrorball(.26,(.25,-.95,.28),13); cam((.1,-6.6,2.35),(.05,0,.90),66)
if what=='cake':
    satin('#F285B4'); pk=mat('icing','#FF9CC4',.42,sss=.15); wh=mat('cream','#FFF3EE',.45,sss=.2); hot=mat('drip','#E0186C',.14,coat=1); lathe('stand',[(0,0),(.5,0),(.52,.04),(.10,.12),(.09,.34),(1.18,.42),(1.22,.47),(0,.47)],gold)
    lathe('cake',[(0,.47),(1.0,.47),(1.02,.52),(1.02,1.36),(.97,1.42),(0,1.42)],pk); seg=192; V=[];F=[]; prof=[(.0,1.440),(.95,1.440),(1.02,1.40),(1.046,1.32)]
    for r,z in prof: V+=[(r*math.cos(j/seg*math.tau),r*math.sin(j/seg*math.tau),z) for j in range(seg)]
    for q in(.5,1): V+=[(1.050*math.cos(j/seg*math.tau),1.050*math.sin(j/seg*math.tau),1.32-q*(.08+.34*max(0,math.sin(j/seg*math.tau*11+math.sin(j*.13)*.9))**2.2)) for j in range(seg)]
    V+=[(1.018*math.cos(j/seg*math.tau),1.018*math.sin(j/seg*math.tau),V[5*seg+j][2]-.02) for j in range(seg)]
    mesh('drip',V,[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(6) for j in range(seg)],hot)
    for j in range(14):
        a=j/14*math.tau; x,y=.80*math.cos(a),.80*math.sin(a)
        for r,z in((.135,1.49),(.10,1.58),(.055,1.66)): sph('w',r,(x,y,z),wh,24)
    for j in range(26): a=j/26*math.tau; sph('b',.085,(1.05*math.cos(a),1.05*math.sin(a),.53),wh,20)
    fl=mat('flame','#FFB347',.5,em=26); st=mat('candle','#FFFFFF',.4)
    for j in range(7):
        a=j/7*math.tau+.2; x,y=.42*math.cos(a),.42*math.sin(a); bpy.ops.mesh.primitive_cylinder_add(radius=.028,depth=.56,location=(x,y,1.70)); bpy.context.object.data.materials.append([gold,st][j%2]); o=sph('f',.040,(x,y,2.06),fl,16); o.scale=(1,1,1.9)
    cam((.3,-7.2,3.1),(0,0,1.10),64)
if what=='hearts':
    bg.inputs[1].default_value=.8; satin('#C2246E')
    for s,p,m,t in((.86,(-.55,.2,2.05),chrome,.12),(.70,(.86,.55,2.55),rose,-.16),(.62,(.55,-.35,1.25),red,-.1),(.5,(-1.35,.8,3.1),rose,.2),(.44,(-1.2,-.3,.95),rose,.25)):
        heart('b',s,p,m,.46,(math.pi/2,t,random.uniform(-.4,.4))); sph('k',.05*s,(p[0]+math.sin(t)*.9*s*0,p[1],p[2]-s*.90),m,16); cu=bpy.data.curves.new('r','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.008; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(2)
        for q,b in enumerate(sp.bezier_points): b.co=(p[0]*(1-q*.4)+.06*math.sin(q*3),p[1],(p[2]-s*.9)*(1-q/2)); b.handle_left_type=b.handle_right_type='AUTO'
        o=bpy.data.objects.new('r',cu); C.objects.link(o); cu.materials.append(gold)
    cam((0,-8.4,2.2),(-.1,0,1.82),62)
if what=='lips':
    satin('#F59CC3'); cs=['#C4083E','#F0378C','#7E1248']
    for i,(x,y,h) in enumerate(((-.62,.1,.62),(.08,-.25,.80),(.78,.25,.50))):
        lathe('b',[(0,0),(.27,0),(.28,.02),(.28,.72),(.26,.74),(.22,.74),(.22,.98),(.20,1.0),(0,1.0)],gold,96,(x,y,.02)); m=mat(f'l{i}',cs[i],.24,coat=.4,sss=.1); seg=64; V=[];F=[]; R=26
        for r in range(R+1):
            t=r/R
            for j in range(seg):
                a=j/seg*math.tau; rr=.185*(1 if t<.8 else max(0,1-((t-.8)/.2)**2)**.5); cx=rr*math.cos(a); z=.95+h*min(1,t/.8*1)+ (0 if t<.8 else .10*math.sin((t-.8)/.2*1.57)); z-=max(0,(cx/.185+1)*.17)*min(1,t*1.4); V.append((x+cx,y+rr*math.sin(a),z))
        mesh('s',V,[(i2*seg+j,i2*seg+(j+1)%seg,(i2+1)*seg+(j+1)%seg,(i2+1)*seg+j) for i2 in range(R) for j in range(seg)],m)
    bpy.ops.mesh.primitive_cylinder_add(radius=.29,depth=.95,location=(-1.0,-.85,.30),rotation=(0,math.pi/2,.5)); bpy.context.object.data.materials.append(gold); mirrorball(.24,(1.25,-.75,.26),12); cam((.2,-6.4,2.2),(0,0,.78),64)
R=S.render; R.engine='CYCLES'; R.resolution_x=R.resolution_y=size; S.cycles.samples=spp; S.cycles.use_denoising=True; S.cycles.max_bounces=16; S.cycles.transmission_bounces=16; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=-.12; R.filepath=f'/home/claude/r3d/disco/{what}.png'; bpy.ops.render.render(write_still=True)
