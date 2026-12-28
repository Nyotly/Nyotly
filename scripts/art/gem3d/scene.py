# Solitaire: the ring and its photographs. python scene.py <setting|bands|box|solo> size samples
import bpy, math, sys, random, bmesh
from mathutils import Vector, noise, Matrix
what,size,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=bpy.context.collection
def lin(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return [x/12.92 if x<.04045 else((x+.055)/1.055)**2.4 for x in c]+[1]
def mat(n,c,r=.4,m=0,t=0,sheen=0,coat=0,ior=1.45):
    k=bpy.data.materials.new(n); k.use_nodes=True; I=k.node_tree.nodes['Principled BSDF'].inputs; I['Base Color'].default_value=lin(c); I['Roughness'].default_value=r; I['Metallic'].default_value=m; I['Transmission Weight'].default_value=t; I['IOR'].default_value=ior; I['Coat Weight'].default_value=coat; I['Sheen Weight'].default_value=sheen; I['Sheen Roughness'].default_value=.35; I['Sheen Tint'].default_value=lin('#9FE0D8'); return k
def mesh(n,V,F,m,smooth=True):
    d=bpy.data.meshes.new(n); d.from_pydata(V,[],F); d.update(); o=bpy.data.objects.new(n,d); C.objects.link(o); d.materials.append(m)
    if smooth:
        for p in d.polygons: p.use_smooth=True
    return o
gold=mat('gold','#F3CF96',.10,1); plat=mat('plat','#ECEBEE',.09,1); dia=mat('dia','#FFFFFF',0,t=1,ior=2.42); velvet=mat('velvet','#0C3A3A',.95,sheen=1)
def band(R,r,w,m,at,rot):
    A,B=256,40; V=[]
    for i in range(A):
        a=i/A*math.tau
        for j in range(B): b=j/B*math.tau; c,s=math.cos(b),math.sin(b); x=R+r*(abs(c)**.8*(1 if c>0 else -.55)); z=w*(abs(s)**.75*(1 if s>0 else -1)); V.append((x*math.cos(a),x*math.sin(a),z))
    o=mesh('band',V,[(i*B+j,i*B+(j+1)%B,((i+1)%A)*B+(j+1)%B,((i+1)%A)*B+j) for i in range(A) for j in range(B)],m); o.location=at; o.rotation_euler=rot; return o
def brilliant(s,M):
    rad=math.radians; g=.02; T=.56; zt=g+(1-T)*math.tan(rad(34.5)); P=[]
    def add(t,a,d,k=1): P.append((Vector((math.sin(rad(t))*math.cos(rad(a)),math.sin(rad(t))*math.sin(rad(a)),k*math.cos(rad(t)))),d))
    P.append((Vector((0,0,1)),zt))
    for k in range(8): a=k*45; add(34.5,a,math.sin(rad(34.5))+math.cos(rad(34.5))*g); add(22,a+22.5,math.sin(rad(22))*T*math.cos(rad(22.5))+math.cos(rad(22))*zt); add(40.8,a,math.sin(rad(40.8))+math.cos(rad(40.8))*g,-1)
    for k in range(16): a=11.25+k*22.5; add(41,a,math.sin(rad(41))+math.cos(rad(41))*g); add(42.3,a,math.sin(rad(42.3))+math.cos(rad(42.3))*g,-1); P.append((Vector((math.cos(rad(a)),math.sin(rad(a)),0)),1.))
    b=bmesh.new(); bmesh.ops.create_cube(b,size=4)
    for n,d in P: bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=n*d,plane_no=n,clear_outer=True); e=[x for x in b.edges if x.is_boundary]; e and bmesh.ops.holes_fill(b,edges=e)
    bmesh.ops.recalc_face_normals(b,faces=b.faces); d=bpy.data.meshes.new('gem'); b.to_mesh(d); o=bpy.data.objects.new('gem',d); C.objects.link(o); d.materials.append(dia); o.matrix_world=M@Matrix.Scale(s,4); return o
def prongs(s,M,m,n=6):
    for k in range(n):
        a=(k+.5)/n*math.tau; cu=bpy.data.curves.new('p','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.062*s; cu.bevel_resolution=6; cu.use_fill_caps=True; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(3)
        for q,(r,z) in zip(sp.bezier_points,((.16,-1.30),(.62,-.55),(1.05,.02),(.90,.17))): q.co=(r*s*math.cos(a),r*s*math.sin(a),z*s); q.handle_left_type=q.handle_right_type='AUTO'
        o=bpy.data.objects.new('p',cu); C.objects.link(o); cu.materials.append(m); o.matrix_world=M
    for z,r in((-.72,.52),(-.30,.80)): bpy.ops.mesh.primitive_torus_add(major_radius=r*s,minor_radius=.045*s,major_segments=96); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); o.matrix_world=M@Matrix.Translation((0,0,z*s))
def ring(M,s=.34,stone=True,m=gold):
    o=band(1,.055,.062,m,(0,0,0),(0,0,0)); o.matrix_world=M@Matrix.Rotation(math.pi/2,4,'X'); T=M@Matrix.Translation((0,0,1.04+1.28*s)); prongs(s,T,m)
    if stone: brilliant(s,T)
def cloth():
    N=300; V=[]
    for j in range(N+1):
        for i in range(N+1):
            x=(i/N-.5)*18; y=(j/N-.5)*14+3; f=noise.noise(Vector((x*.3,y*.3,2))); z=.10*math.sin(x*1.1+y*.8+f*5)+.10*noise.noise(Vector((x*.9,y*.9,4))); z*=min(1,max(0,(math.hypot(x,y)-1.4)/2)); q=max(0,y-3.2); V.append((x,y-q*.55,z+q*q*.20))
    mesh('cloth',V,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(N) for i in range(N)],velvet)
def light(at,to,e,s,c='#FFFFFF'):
    d=bpy.data.lights.new('a','AREA'); d.energy=e; d.size=s; d.color=lin(c)[:3]; o=bpy.data.objects.new('a',d); C.objects.link(o); o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler()
def cam(at,to,mm=70,f=2.6):
    d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); C.objects.link(o); o.location=at; o.rotation_euler=(Vector(to)-Vector(at)).to_track_quat('-Z','Y').to_euler(); d.lens=mm; d.dof.use_dof=f<16; d.dof.aperture_fstop=f; d.dof.focus_distance=(Vector(to)-Vector(at)).length; S.camera=o
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); vo=nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=2.2; rp=nt.nodes.new('ShaderNodeValToRGB'); E=rp.color_ramp.elements; E[0].color=(5,4.4,3.6,1); E[0].position=.10; E[1].color=(.05,.085,.09,1); E[1].position=.36; nt.links.new(tc.outputs['Generated'],vo.inputs[0]); nt.links.new(vo.outputs['Distance'],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.8
light((-3,-2,4.5),(0,0,.7),260,2.2,'#FFE9CC'); light((3.5,-1.5,3),(0,0,.7),170,1.5,'#CFE8FF'); light((.5,4,3.5),(0,0,.8),130,1.0,'#FFD9A8')
R=S.render; w=h=size
if what=='setting': ring(Matrix.Translation((0,0,1.05)),.42,False); cam((0,-9,2.1),(0,0,1.42),90,99); R.film_transparent=True
if what=='solo':
    cloth(); ring(Matrix.Translation((0,0,.40))@Matrix.Rotation(-1.02,4,'X')@Matrix.Rotation(.10,4,'Y')@Matrix.Translation((0,0,.0)),.40); cam((1.1,-5.0,3.7),(0,.72,.92),82,2.4)
if what=='bands':
    cloth(); band(1,.07,.13,gold,(-.52,.0,.14),(0,0,0)); band(.90,.07,.11,plat,(.62,.10,.66),(.30,-.62,0)); cam((.2,-6.4,3.9),(0,.05,.2),76,3)
if what=='box':
    cloth(); lea=mat('leather','#0F4A47',.38,coat=.3); ins=mat('ins','#F3E8D2',.9,sheen=.4)
    def box(M,o):
        bpy.ops.mesh.primitive_cube_add(size=1); q=bpy.context.object; q.scale=o; bpy.ops.object.transform_apply(scale=True); b=q.modifiers.new('b','BEVEL'); b.width=.10; b.segments=6; q.data.materials.append(lea); bpy.ops.object.shade_smooth(); q.matrix_world=M
    H=Matrix.Translation((0,1.0,.86))@Matrix.Rotation(-1.86,4,'X'); box(Matrix.Translation((0,0,.43)),(2.1,2.0,.86)); box(H@Matrix.Translation((0,-1.0,.30)),(2.1,2.0,.60))
    for M,o in((Matrix.Translation((0,0,.80)),(1.84,1.74,.16)),(H@Matrix.Translation((0,-1.0,.04)),(1.84,1.74,.10))): bpy.ops.mesh.primitive_cube_add(size=1); q=bpy.context.object; q.scale=o; bpy.ops.object.transform_apply(scale=True); b=q.modifiers.new('b','BEVEL'); b.width=.05; b.segments=4; q.data.materials.append(ins); q.matrix_world=M
    bpy.ops.mesh.primitive_cube_add(size=1); q=bpy.context.object; q.scale=(1.9,.07,.05); q.location=(0,1.0,.87); q.data.materials.append(gold); ring(Matrix.Translation((0,-.05,.62))@Matrix.Rotation(-.10,4,'X')@Matrix.Scale(.62,4),.42); cam((1.5,-6.8,3.9),(0,.15,.98),70,3)
R.engine='CYCLES'; R.resolution_x=w; R.resolution_y=h; S.cycles.samples=spp; S.cycles.use_denoising=True; S.cycles.max_bounces=20; S.cycles.transmission_bounces=16; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=.5; R.filepath=f'/home/claude/r3d/gem/{what}.png'; bpy.ops.render.render(write_still=True)
