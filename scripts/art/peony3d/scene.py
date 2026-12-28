# A peony that opens. python scene.py bloom <size> <samples> <from> <to> <count>: transparent frames, bud to full flower
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; sz=int(sys.argv[2]); spp=int(sys.argv[3])
def stage():
    s=reset(); s.cycles.max_bounces=8; s.cycles.transmission_bounces=4; s.view_settings.look='AgX - Punchy'; return s
def petalmat(name,inner,outer,edge):
    m=mat(name,outer,.52,Subsurface_Weight=.35,Sheen_Weight=.25); n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Subsurface Radius'].default_value=(.25,.10,.08); a=n.nodes.new('ShaderNodeAttribute'); a.attribute_name='t'; r=n.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=(*inner,1); e[1].position=1; e[1].color=(*edge,1); q=e.new(.55); q.color=(*outer,1); w=n.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=7; w.inputs['Detail'].default_value=2
    mx=n.nodes.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.10; n.links.new(a.outputs['Fac'],r.inputs[0]); n.links.new(r.outputs[0],mx.inputs[1]); n.links.new(w.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],b.inputs['Base Color'])
    t=n.nodes.new('ShaderNodeBsdfTranslucent'); n.links.new(mx.outputs[0],t.inputs[0]); ms=n.nodes.new('ShaderNodeMixShader'); ms.inputs[0].default_value=.26; o=n.nodes['Material Output']; n.links.new(b.outputs[0],ms.inputs[1]); n.links.new(t.outputs[0],ms.inputs[2]); n.links.new(ms.outputs[0],o.inputs[0]); return m
# rings from the outside in: count, radius, height, length, width, open tilt, cup, curl, ruffle, when it starts to open
RING=[(7,.10,-.10,1.02,.62,.02,.34,.16,.05,.00),(8,.10,-.05,.98,.56,.26,.42,.12,.07,.05),(9,.10,.00,.90,.50,.50,.50,.04,.10,.12),(10,.09,.03,.80,.42,.74,.55,-.04,.16,.20),(11,.08,.05,.70,.35,.95,.6,-.10,.22,.28),(12,.06,.07,.60,.30,1.13,.6,-.16,.28,.36),(11,.04,.09,.52,.26,1.29,.6,-.2,.32,.42),(8,.02,.10,.46,.22,1.43,.6,-.2,.34,.46)]
def peony(b,m,seed=3,sc=1,at=(0,0,0),rot=(0,0,0)):
    V=[];F=[];T=[]; r=random.Random(seed); nu,nv=17,15
    for j,(n,ro,h,l,w,tilt,cup,curl,ruf,t0) in enumerate(RING):
        g=max(0,min(1,(b-t0)/(1-t0)*1.05)); g=g*g*(3-2*g); cl=1.60+.01*j
        for i in range(n):
            a=2*PI*(i+.5*(j%2)+r.random()*.4)/n; q=l*(1+r.uniform(-.08,.08)); sd=r.random(); dt,dy=r.uniform(-.10,.10),r.uniform(-.22,.22); ww=w*(1+r.uniform(-.1,.12)); lag=r.uniform(-.10,.10)*g*(1-g)*4
            gg=max(0,min(1,g+lag)); v,f=pet(q,ww,cup,curl+(.10+.05*j if j>2 else .04),ruf*(.25+.75*gg),nu,nv,sd)
            M=Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,ro,h))@Matrix.Rotation(tilt+dt,4,'X')@Matrix.Rotation(dy,4,'Y'); O=[M@Vector(p) for p in v]; RB=.40-.036*j+.01*(i%2); Q=[]
            for z,p in enumerate(v): th=(z//nu)/(nv-1); th=(1-(1-th)**1.5)*PI*(.90+.08*sd); az=a+PI/2-p[0]/max(.05,ww)*(.62 if j<3 else .5)*(1-.35*th/PI); Q.append(Vector((RB*math.sin(th)*math.cos(az),RB*math.sin(th)*math.sin(az),.22-RB*1.22*math.cos(th))))
            v=[c.lerp(o,gg)+(c-Vector((0,0,.2))).normalized()*(.16*gg*(1-gg)) for c,o in zip(Q,O)]; M=Matrix.Identity(4); B=len(V); V+=[tuple(M@Vector(p)) for p in v]; F+=[tuple(B+z for z in q2) for q2 in f]; T+=[(z//nu)/(nv-1)*(1-.045*j) for z in range(nu*nv)]
    me=mesh('peony%d'%seed,V,F,m); d=me.data if hasattr(me,'data') else me; at2=d.attributes.new('t','FLOAT','POINT'); at2.data.foreach_set('value',T); o=me; o.location=at; o.scale=(sc,)*3; o.rotation_euler=rot; s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1; so=o.modifiers.new('k','SOLIDIFY'); so.thickness=.006; return o
def pet(l,w,cup,curl,ruf,nu,nv,seed):
    'broad, round-shouldered petal with a soft notch and a frilled lip'
    r=random.Random(seed); ph=r.random()*6; no=r.uniform(.02,.09); v=[];f=[]
    for i in range(nv):
        t=1-(1-i/(nv-1))**1.5; ww=w*(.30+.70*min(1,t/.62)**1.2*(1 if t<.62 else 1))*(1 if t<.66 else max(.0,1-((t-.66)/.345)**3.2)**.5)
        for j in range(nu):
            u=math.sin((j/(nu-1)*2-1)*PI/2*.96)/math.sin(PI/2*.96); x=u*ww; y=l*t*(1-.10*u*u*t)-l*no*math.exp(-(u/.22)**2)*t**6+ruf*l*.10*math.sin(u*8+ph)*t**4; z=cup*(u*u)*ww+curl*l*t*t+ruf*w*(math.sin(u*7+ph)*.7+math.sin(u*3.7+ph*2)*.6)*t**2.4; v.append((x,y,z))
    for i in range(nv-1):
        for j in range(nu-1): a=i*nu+j; f.append((a,a+1,a+nu+1,a+nu))
    return v,f
def leaves(m,n=5,seed=2,z=-.16,R=.25,sc=1.15):
    r=random.Random(seed)
    for i in range(n): a=2*PI*(i+r.random()*.5)/n; o=inst(leaf(m,sc*r.uniform(.8,1.1),.26),(R*math.cos(a),R*math.sin(a),z),(r.uniform(-.35,-.05),0,a-PI/2))
if k=='bloom':
    A,B,N=int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
    for i in range(A,B):
        p=f'/home/claude/r3d/peony/f{i:02d}.png' if N>5 else f'/home/claude/r3d/peony/t{i}.png'
        if N>5 and os.path.exists(p): continue
        stage(); m=petalmat('pet',(.78,.05,.20),(.98,.36,.48),(1.,.76,.78)); g=mat('green',(.10,.22,.07),.5,Subsurface_Weight=.1); b=i/(N-1); peony(b,m); leaves(g)
        light('AREA',(-3,-1.5,4),300,(1,.95,.88),2,target=(0,0,.2)); light('AREA',(3.5,.5,2.6),130,(1,.80,.84),2,target=(0,0,.2)); light('AREA',(0,3.6,1.4),120,(1,.9,.8),1.5,target=(0,0,.3)); world((1.,.80,.80),.30); cam((0,-3.0,5.2),(0,.04,.20),80); render(p,sz,sz,spp,True,exp=.62)
def room(sz2):
    s=stage(); s.view_settings.look='AgX - Medium High Contrast'; global lace
    light('AREA',(-4,-1.5,5),420,(1,.95,.86),1.2,target=(0,0,.2)); light('AREA',(4,1,3),120,(1,.84,.86),3,target=(0,0,.2)); world((1.,.84,.82),.55)
    cloth=mat('cloth',(.93,.62,.63),.9,Sheen_Weight=.3); bpy.ops.mesh.primitive_plane_add(size=40); p=bpy.context.object; p.data.materials.append(cloth); return s
def cupset(at,liquid,china,gold):
    x,y,z=at; e=empty(at); parts=[lathe('sau',smoothprof([(.0005,.02),(.55,.02),(.62,.05),(.98,.16),(1.02,.19),(1.0,.20),(.95,.185),(.60,.085),(.50,.06),(.0005,.06)],4),china,96,link=False),lathe('cup',smoothprof([(.0005,.10),(.34,.09),(.36,.12),(.33,.16),(.52,.32),(.68,.56),(.76,.86),(.77,.885),(.745,.88),(.66,.58),(.50,.35),(.28,.20),(.0005,.19)],5),china,96,link=False),lathe('li',[(.0005,.72),(.69,.72),(.705,.735)],liquid,64,link=False),lathe('rg',[(.752,.878),(.762,.893),(.774,.888),(.770,.872)],gold,96,link=False),lathe('rs',[(1.0,.188),(1.012,.204),(1.026,.196),(1.018,.182)],gold,96,link=False)]
    for d in parts: inst(d,(0,0,0),parent=e)
    c=bpy.data.curves.new('h','CURVE'); c.dimensions='3D'; c.bevel_depth=.045; c.bevel_resolution=6; sp=c.splines.new('BEZIER'); P=[(.72,0,.74),(1.06,0,.72),(1.0,0,.42),(.60,0,.42)]; sp.bezier_points.add(3)
    for q,pp in zip(sp.bezier_points,P): q.co=pp; q.handle_left_type=q.handle_right_type='AUTO'
    o=bpy.data.objects.new('h',c); c.materials.append(china); o.parent=e; bpy.context.scene.collection.objects.link(o); return e
def macaron(at,m1,m2,rot=(0,0,0),sc=.24):
    e=empty(at); e.rotation_euler=rot; top=lathe('mt',smoothprof([(.0005,.62),(.5,.58),(.85,.42),(1.,.22),(.99,.14)],5),m1,48,link=False); foot=lathe('mf',[(.97,.14),(1.03,.10),(1.02,.05),(.96,.03)],m1,48,flute=26,fd=.02,link=False); cr=lathe('mc',[(.9,.04),(.94,0),(.9,-.04)],m2,48,link=False)
    for d,f in((top,1),(foot,1),(cr,1)): inst(d,(0,0,0),sc=sc,parent=e); 
    for d in(top,foot): o=inst(d,(0,0,0),rot=(PI,0,0),sc=sc,parent=e)
def mats(): return mat('china',(.96,.93,.90),.12,Coat_Weight=.6),mat('gold',(.95,.62,.28),.18,1),petalmat('pet',(.78,.05,.20),(.98,.36,.48),(1.,.76,.78)),petalmat('pet2',(.98,.52,.46),(1.,.88,.82),(1.,.98,.95)),mat('green',(.10,.22,.07),.5)
if k in('cup','cake','jar'):
    room(sz); china,gold,p1,p2,g=mats(); O=f'/home/claude/r3d/peony/{k}.png'
    if k=='cup':
        cupset((0,0,0),mat('tea',(.62,.13,.05),.03,Transmission_Weight=.35,Coat_Weight=1),china,gold).rotation_euler=(0,0,-.5); peony(.95,p1,4,.62,(-1.35,.85,.22),(.15,-.3,0)); peony(.55,p2,6,.55,(1.35,1.15,.22),(0,.35,0)); r=random.Random(3)
        for a,b2 in((.12,.10),(-.22,-.12)): v,f=pet(.24,.13,.5,.2,.1,11,9,int(a*100)+30); o=mesh('fl%f'%a,v,f,p1); o.location=(a,b2,.745); o.rotation_euler=(.05,.05,a*9)
        for i in range(7): v,f=pet(.42,.24,.6,.25,.12,11,9,i); o=mesh('lo%d'%i,v,f,p1 if i%2 else p2); o.location=(r.uniform(-1.7,1.7),-1.05+r.uniform(-.3,.25),.03); o.rotation_euler=(r.uniform(-.2,.1),r.uniform(-.3,.3),r.random()*6)
        c=cam((.2,-3.6,4.4),(0,.12,.35),62,2.2)
    if k=='cake':
        for z,R in((.02,0),(.95,1.25),(1.95,.88)): 
            if R: inst(lathe('pl%f'%z,smoothprof([(.0005,z),(R*.9,z+.01),(R,z+.06),(R+.03,z+.09),(R,z+.10),(R*.88,z+.045),(.0005,z+.04)],4),china,96,link=False),(0,0,0)); inst(lathe('gr%f'%z,[(R+.005,z+.085),(R+.035,z+.10),(R+.03,z+.075)],gold,96,link=False),(0,0,0))
        inst(lathe('rod',smoothprof([(.0005,0),(.62,0),(.62,.05),(.18,.12),(.06,.3),(.05,2.6),(.10,2.7),(.03,2.8),(.12,2.95),(.0005,3.05)],4),gold,48,link=False),(0,0,0)); C=[mat('ma',(.96,.36,.44),.6),mat('mb',(.98,.80,.72),.6),mat('mc',(.55,.72,.42),.6),mat('md',(.98,.92,.84),.6)]; cr=mat('cr',(1,.95,.90),.5); r=random.Random(5)
        for i in range(11): a=2*PI*i/11; macaron((.95*math.cos(a),.95*math.sin(a),1.16),C[i%3],cr,(r.uniform(-.06,.06),0,0),.21)
        for i in range(7): a=2*PI*i/7+.2; macaron((.58*math.cos(a),.58*math.sin(a),2.16),C[(i+1)%3],cr,(0,0,0),.20)
        peony(.9,p1,4,.55,(-1.5,.2,.26),(.1,-.4,0)); peony(.65,p2,6,.55,(1.5,.0,.26),(.1,.4,0)); peony(1,p2,8,.42,(-1.0,-.75,.2),(.4,-.1,0)); c=cam((0,-7.2,2.7),(0,0,1.45),66,2.4)
    if k=='jar':
        inst(lathe('jar',smoothprof([(.0005,0),(.62,0),(.72,.08),(.66,.55),(.50,1.0),(.52,1.18),(.60,1.26),(.56,1.27),(.46,1.16),(.0005,1.1)],5),china,96,link=False),(0,0,0)); inst(lathe('jr',[(.555,1.255),(.60,1.285),(.615,1.25)],gold,96,link=False),(0,0,0))
        for q in((1.,p1,4,.78,(0,-.42,1.62),(.75,0,0)),(.85,p2,6,.72,(-.72,-.05,1.72),(.35,-.55,0)),(.95,p1,8,.72,(.76,.02,1.78),(.35,.55,0)),(.6,p2,9,.7,(.1,.35,2.15),(-.05,.05,0)),(.35,p1,11,.6,(-.5,.5,2.25),(0,-.2,0))): peony(q[0],q[1],q[2],q[3],q[4],q[5])
        for i in range(12): a=2*PI*i/12; inst(leaf(g,.8,.2),(.4*math.cos(a),.4*math.sin(a),1.25),(.15,0,a-PI/2))
        c=cam((0,-7.4,3.1),(0,0,1.42),70,2.4)
    render(O,sz,sz,spp,exp=.42)
