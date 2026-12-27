import bpy, math, random, time, os
from mathutils import Vector, Matrix, Euler, noise
R=random.Random(7); PI=math.pi
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=4; c.transmission_bounces=4; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6
    s.render.use_persistent_data=True; s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    return s
def mat(name,col,rough=.5,metal=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for a,v in k.items():
        if a=='bump': continue
        b.inputs[a.replace('_',' ')].default_value=v if not isinstance(v,tuple) or len(v)==4 else (*v,1) if len(v)==3 and 'Color' in a else v
    if 'bump' in k:
        sc,st=k['bump']; t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=6; bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; n.links.new(t.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
def ramp(m,cols,sc=3,to='Base Color',rnd=False,detail=5):
    'colour variation: noise or per-object random through a colour ramp'
    n=m.node_tree; b=n.nodes['Principled BSDF']; r=n.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    for i,(p,c) in enumerate(cols):
        q=e[i] if i<2 else e.new(p); q.position=p; q.color=(*c,1)
    if rnd: t=n.nodes.new('ShaderNodeObjectInfo'); n.links.new(t.outputs['Random'],r.inputs[0])
    else: t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=detail; n.links.new(t.outputs[0],r.inputs[0])
    n.links.new(r.outputs[0],b.inputs[to]); return m
def mesh(name,v,f,m=None,smooth=True,link=True):
    d=bpy.data.meshes.new(name); d.from_pydata(v,[],f); d.update()
    if smooth: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    if m: d.materials.append(m)
    if not link: return d
    o=bpy.data.objects.new(name,d); bpy.context.scene.collection.objects.link(o); return o
def inst(d,loc,rot=(0,0,0),sc=1,parent=None,face=False):
    o=bpy.data.objects.new(d.name,d); o.location=loc; o.rotation_mode='ZYX' if face else 'XYZ'; o.rotation_euler=rot; o.scale=(sc,)*3 if not isinstance(sc,(tuple,list)) else sc
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
def empty(loc=(0,0,0),parent=None):
    o=bpy.data.objects.new('e',None); o.location=loc; bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
def lathe(name,prof,m,seg=48,flute=0,fd=0,link=True):
    v=[];f=[];n=len(prof)
    for j in range(seg):
        a=2*PI*j/seg
        for (r,z,*q) in prof:
            k=1-(fd*(.5+.5*math.cos(a*flute)) if flute and q and q[0] else 0); v.append((r*k*math.cos(a),r*k*math.sin(a),z))
    for j in range(seg):
        for i in range(n-1): a=j*n+i;b=((j+1)%seg)*n+i; f.append((a,b,b+1,a+1))
    return mesh(name,v,f,m,link=link)
def smoothprof(p,k=6):
    'catmull-rom through profile points'
    o=[]
    for i in range(len(p)-1):
        a=p[max(0,i-1)];b=p[i];c=p[i+1];d=p[min(len(p)-1,i+2)]
        for j in range(k):
            t=j/k; o.append(tuple(.5*((2*b[q])+(-a[q]+c[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(-a[q]+3*b[q]-3*c[q]+d[q])*t**3) for q in (0,1)))
    o.append(p[-1][:2]); return o
def petal(l,w,cup,curl,ruf=0,nu=6,nv=7,seed=0,tip=.55):
    'one petal along +Y from the origin; returns verts, faces'
    r=random.Random(seed); ph=r.random()*6; v=[];f=[]
    for i in range(nv):
        t=i/(nv-1); ww=w*(math.sin(PI*min(1,t**tip))**.75*.96+.04 if t<1 else .06)
        for j in range(nu):
            u=j/(nu-1)*2-1; x=u*ww; y=l*t*(1-.1*u*u*t); z=cup*(u*u)*ww*1.2+curl*l*t*t+ruf*w*math.sin(u*7+ph)*t*t
            v.append((x,y,z))
    for i in range(nv-1):
        for j in range(nu-1): a=i*nu+j; f.append((a,a+1,a+nu+1,a+nu))
    return v,f
def flower(name,rings,m,seed=1,mi=None):
    'rings: (count, radius offset, height, length, width, tilt from flat, cup, curl, ruffle)'
    r=random.Random(seed); V=[];F=[]
    for k,(n,ro,h,l,w,tilt,cup,curl,ruf) in enumerate(rings):
        for i in range(n):
            a=2*PI*(i+.5*(k%2)+r.random()*.35)/n; q=l*(1+r.uniform(-.12,.12)); v,f=petal(q,w*(1+r.uniform(-.1,.1)),cup,curl,ruf,seed=r.random())
            M=Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,ro,h))@Matrix.Rotation(tilt+r.uniform(-.12,.12),4,'X')@Matrix.Rotation(r.uniform(-.2,.2),4,'Y')
            b=len(V); V+=[tuple(M@Vector(p)) for p in v]; F+=[tuple(b+z for z in g) for g in f]
    return mesh(name,V,F,m,link=False)
def marigold(m,seed=1):
    return flower('marigold%d'%seed,[(16,.12,-.10,.42,.13,-.35,.5,.25,.28),(17,.14,-.02,.42,.13,.05,.5,.25,.3),(16,.12,.05,.38,.12,.42,.5,.2,.32),(14,.09,.1,.33,.115,.75,.5,.1,.34),(12,.06,.13,.29,.10,1.02,.5,.0,.36),(9,.03,.15,.25,.09,1.25,.5,-.1,.38),(6,.0,.16,.22,.08,1.45,.5,-.2,.4)],m,seed)
def light(kind,loc,e,col=(1,1,1),size=1,rot=None,target=None,parent=None):
    d=bpy.data.lights.new(kind,kind); d.energy=e; d.color=col
    if kind=='AREA': d.size=size
    elif kind in('POINT','SPOT'): d.shadow_soft_size=size
    o=bpy.data.objects.new(kind,d); o.location=loc
    if target is not None: o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    elif rot: o.rotation_euler=rot
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
def cam(loc,target,lens=50,f=None,focus=None):
    d=bpy.data.cameras.new('c'); d.lens=lens; d.sensor_fit='VERTICAL'; d.sensor_height=36; o=bpy.data.objects.new('c',d); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o
    if f: d.dof.use_dof=True; d.dof.aperture_fstop=f; d.dof.focus_distance=focus or (Vector(target)-Vector(loc)).length
    return o
def world(col,st=1):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=st
def render(path,w,h,spp=64,alpha=False,exp=0):
    s=bpy.context.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=spp; s.render.film_transparent=alpha; s.view_settings.exposure=exp; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if alpha else 'RGB'; s.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDERED',path,round(time.time()-t,1),flush=True)
def petal2(l,w,cup,curl,ruf=0,nu=7,nv=7,seed=0,peak=.7,base=.22):
    'obovate petal: broad near the tip, frilled edge'
    r=random.Random(seed); ph=r.random()*6; v=[];f=[]
    for i in range(nv):
        t=i/(nv-1); s=min(1,t/peak); ww=w*(base+(1-base)*s*s*(3-2*s))*(1 if t<=peak else math.sqrt(max(.0,1-((t-peak)/(1.001-peak))**2.6))*.93+.07)
        for j in range(nu):
            u=j/(nu-1)*2-1; x=u*ww; y=l*t*(1-.05*u*u*t)+ruf*l*.12*math.sin(u*9+ph)*t**4; z=cup*(u*u)*ww+curl*l*t*t+ruf*w*(math.sin(u*8+ph)*.8+math.sin(u*4.3+ph*2)*.6)*t**2.2
            v.append((x,y,z))
    for i in range(nv-1):
        for j in range(nu-1): a=i*nu+j; f.append((a,a+1,a+nu+1,a+nu))
    return v,f
def flower2(name,rings,m,seed=1,peak=.7,base=.22,nu=7,nv=7):
    r=random.Random(seed); V=[];F=[]
    for k,(n,ro,h,l,w,tilt,cup,curl,ruf) in enumerate(rings):
        for i in range(n):
            a=2*PI*(i+.5*(k%2)+r.random()*.4)/n; q=l*(1+r.uniform(-.1,.1)); v,f=petal2(q,w*(1+r.uniform(-.1,.12)),cup,curl,ruf,nu,nv,r.random(),peak,base)
            M=Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,ro,h))@Matrix.Rotation(tilt+r.uniform(-.1,.1),4,'X')@Matrix.Rotation(r.uniform(-.25,.25),4,'Y')
            b=len(V); V+=[tuple(M@Vector(p)) for p in v]; F+=[tuple(b+z for z in g) for g in f]
    return mesh(name,V,F,m,link=False)
def marigold(m,seed=1):
    return flower2('marigold%d'%seed,[(14,.10,-.13,.38,.16,-.5,.35,.1,.34),(16,.11,-.05,.41,.16,-.08,.35,.1,.40),(16,.10,.03,.40,.155,.30,.35,.05,.42),(15,.08,.09,.37,.145,.62,.35,.0,.45),(13,.05,.13,.33,.135,.90,.35,-.1,.48),(11,.03,.16,.29,.12,1.14,.35,-.2,.5),(8,.01,.17,.25,.11,1.34,.35,-.3,.5),(5,.0,.17,.21,.09,1.5,.3,-.4,.5)],m,seed,nu=12,nv=8,peak=.72)
def rose(m,seed=1):
    return flower2('rose%d'%seed,[(6,.10,-.06,.58,.38,.10,.45,.10,.05),(6,.08,-.01,.54,.36,.42,.6,.02,.045),(6,.06,.02,.50,.33,.78,.8,-.08,.04),(5,.045,.03,.46,.29,1.05,1.0,-.18,.035),(5,.03,.04,.42,.24,1.25,1.3,-.25,.03),(4,.015,.05,.38,.18,1.42,1.6,-.30,.02),(3,.0,.05,.34,.13,1.52,2.0,-.3,.01)],m,seed,peak=.55,base=.34,nu=11,nv=11)
def jasmine(m,seed=1):
    return flower2('jas%d'%seed,[(5,.03,0,.42,.16,.2,.25,-.18,.06),(5,.02,.03,.36,.14,.5,.3,-.15,.03)],m,seed,peak=.5,base=.2,nu=9,nv=10)
def leaf(m,l=1,w=.2):
    v,f=petal(l,w,-.25,-.25,.12,5,9,3,tip=.8); return mesh('leaf',v,f,m,link=False)
def flame(m):
    return lathe('flame',[(0.0005,0),(.10,.06),(.15,.18),(.13,.34),(.07,.52),(.02,.68),(.0005,.76)],m,16,link=False)
def spheremesh(name,r,m,seg=12,ring=8):
    return lathe(name,[(max(1e-4,r*math.sin(PI*i/ring)),-r*math.cos(PI*i/ring)) for i in range(ring+1)],m,seg,link=False)
