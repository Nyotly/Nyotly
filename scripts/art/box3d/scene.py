# A walnut keepsake box with a brass lock. python box/scene.py test|run|obj [p|w]
import sys,os,json; sys.path.insert(0,'/home/claude/r3d'); from lib import *
from bpy_extras.object_utils import world_to_camera_view
A='/mnt/project-files/heirloom-artwork/heirloom-'; PH='/home/claude/nyotly/public/assets/nyotly-wedding/20-photography-and-memories/couple-photo-'
S=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
def tex(m,path,mix=None,sc=1):
    n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); u=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc,)*3; n.links.new(u.outputs['UV'],mp.inputs[0]); n.links.new(mp.outputs[0],t.inputs[0]); n.links.new(t.outputs[0],b.inputs['Base Color']); return m
def wood(name,a,b,sc=(1,9,9),rough=.34):
    m=mat(name,a,rough,Coat_Weight=.35,Coat_Roughness=.22); n=m.node_tree; p=n.nodes['Principled BSDF']; c=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=sc; t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=2.2; t.inputs['Detail'].default_value=9; t.inputs['Distortion'].default_value=1.4; f=n.nodes.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=26; f.inputs['Detail'].default_value=3
    r=n.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.34; e[0].color=(*a,1); e[1].position=.66; e[1].color=(*b,1); mx=n.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.35; n.links.new(c.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],t.inputs[0]); n.links.new(mp.outputs[0],f.inputs[0]); n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],mx.inputs[6]); n.links.new(f.outputs[0],mx.inputs[7]); n.links.new(mx.outputs[2],p.inputs['Base Color']); bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; n.links.new(f.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],p.inputs['Normal']); return m
def box(x,y,z,a,b,c,m,bev=.02,parent=None,rot=0):
    v=[(sx*a/2,sy*b/2,sz*c/2) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; o=mesh('b',v,f,m,smooth=False); o.location=(x,y,z); o.rotation_euler=(0,0,rot)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3; o.data.polygons.foreach_set('use_smooth',[True]*6); o.modifiers.new('n','WEIGHTED_NORMAL')
    if parent: o.parent=parent
    return o
def sheet(x,y,z,w,h,m,rot=0,curl=.0,back=None,parent=None,tilt=0,crop=None):
    'a sheet of paper with its picture; a little life in it'
    N=14; v=[];f=[];uv=[]
    for j in range(N+1):
        for i in range(N+1):
            u,q=i/N,j/N; v.append(((u-.5)*w,(q-.5)*h,curl*((2*u-1)**4+(2*q-1)**4)*.5+curl*.25*math.sin(u*5+q*4))); uv.append((u,q))
    for j in range(N):
        for i in range(N): a=j*(N+1)+i; f.append((a,a+1,a+N+2,a+N+1))
    d=bpy.data.meshes.new('sheet'); d.from_pydata(v,[],f); l=d.uv_layers.new(); ax,ay,bx,by=crop or (0,0,1,1)
    for p in d.polygons:
        for k in p.loop_indices: g=uv[d.loops[k].vertex_index]; l.data[k].uv=(ax+g[0]*(bx-ax),ay+g[1]*(by-ay))
    d.polygons.foreach_set('use_smooth',[True]*len(d.polygons)); d.materials.append(m); o=bpy.data.objects.new('sheet',d); o.location=(x,y,z); o.rotation_euler=(tilt,0,rot); bpy.context.scene.collection.objects.link(o); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.006
    if parent: o.parent=parent
    return o
def tube(pts,r,m,close=False,parent=None):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.order_u=4; s.use_endpoint_u=True; s.use_cyclic_u=close
    for p,q in zip(s.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new('t',c); c.materials.append(m); bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
HIT={}
def build(kind):
    s=reset(); W,D=(2.44,4.02) if kind=='p' else (4.44,2.74); H=.62; T=.10; M={}
    wal=wood('walnut',(.235,.100,.038),(.47,.235,.100)); tab=wood('table',(.115,.066,.040),(.215,.135,.085),(.5,5,5),.78); brass=mat('brass',(.80,.52,.20),.24,1,bump=(60,.03)); dark=mat('dk',(.05,.03,.02),.6); vel=mat('vel',(.105,.145,.075),.85,Sheen_Weight=1,Sheen_Roughness=.35,bump=(260,.06)); vel.node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value=(.62,.74,.46,1)
    pap=tex(mat('pap',(1,1,1),.8),A+'01-paper-texture.png'); cre=mat('cre',(.80,.68,.50),.8,bump=(120,.05)); iv=mat('iv',(.90,.83,.70),.8,bump=(120,.04)); satin=mat('satin',(.52,.37,.20),.32,Sheen_Weight=.4); silk=mat('silk',(.90,.80,.66),.30,Sheen_Weight=.5,Coat_Weight=.15); 
    box(0,20,-.06,60,90,.1,tab,0)
    box(-W/2+T/2,0,H/2,T,D,H,wal); box(W/2-T/2,0,H/2,T,D,H,wal); box(0,-D/2+T/2-.004,H/2,W+.006,T,H,wal); box(0,D/2-T/2+.004,H/2,W+.006,T,H,wal); box(0,0,.05,W-T,D-T,.1,vel,0); iw,idp=W-2*T,D-2*T
    # velvet walls and wooden dividers
    for x in(-1,1): box(x*(iw/2-.012),0,.33,.024,idp,.5,vel,.008)
    for y in(-1,1): box(0,y*(idp/2-.012),.33,iw,.024,.5,vel,.008)
    cols,rows=(2,4) if kind=='p' else (4,2); cw,ch=iw/cols,idp/rows
    for i in range(1,cols): box(-iw/2+i*cw,0,.28,.045,idp,.40,wal,.012)
    for j in range(1,rows): box(0,-idp/2+j*ch,.28,iw,.045,.40,wal,.012)
    for x in(-1,1):   # brass corners
        for y in(-1,1): box(x*(W/2-.09),y*(D/2-.0),H*.5,.20,.014,.22,brass,.006); box(x*(W/2),y*(D/2-.09),H*.5,.014,.20,.22,brass,.006); box(x*(W/2-.075),y*(D/2-.075),H+.002,.16,.16,.012,brass,.005)
    cell=lambda k:(-iw/2+(k%cols+.5)*cw,idp/2-(k//cols+.5)*ch); order=['invite','couple','story','countdown','family','events','venue','rsvp'] ; Z=.105
    def spot(k,o=0): x,y=cell(order.index(k)); HIT[k]=(x,y,.35,cw,ch); return x,y
    # the invitation: the card with its wings folded and the gold seal
    x,y=spot('invite'); sheet(x,y,Z+.10,.80,.86,tex(mat('i1',(1,1,1),.8),A+'03-left-panel.png'),.05,.02,crop=(0,0,1,.78)); sheet(x+.02,y-.01,Z+.13,.80,.86,tex(mat('i2',(1,1,1),.8),A+'04-right-panel.png'),-.03,.02,crop=(0,0,1,.78)); se=tex(mat('se',(1,1,1),.30,.55),A+'07-wax-seal-blank.png')
    pr=[(.0005,.05),(.115,.05),(.125,.065),(.15,.07),(.168,.05),(.172,.015),(.165,0)]; q=lathe('seal',smoothprof(pr,4),mat('gw',(.72,.46,.20),.30,.75,bump=(14,.12)),40); q.location=(x,y-.02,Z+.14); q.scale=(1,.96,1); lf=tex(mat('lf',(1,1,1),.6),A+'08a-jasmine-flower.png')
    # two portraits in a brass case
    x,y=spot('couple'); 
    for sg,cr in((-1,(.475,.37,.645,.74)),(1,(.335,.55,.505,.92))):
        oval=[(sg*.215+.205*math.cos(a)+x,y+.30*math.sin(a),Z+.12) for a in[2*PI*i/24 for i in range(24)]]; tube(oval,.032,brass,True); v=[(x+sg*.215,y,Z+.10)]+[(x+sg*.215+.20*math.cos(2*PI*i/40),y+.295*math.sin(2*PI*i/40),Z+.10) for i in range(40)]; d=bpy.data.meshes.new('ov'); d.from_pydata(v,[],[(0,i+1,(i+1)%40+1) for i in range(40)]); l=d.uv_layers.new(); ax,ay,bx,by=cr
        for p in d.polygons:
            for k in p.loop_indices: c=v[d.loops[k].vertex_index]; l.data[k].uv=(ax+(bx-ax)*((c[0]-x-sg*.215)/.40+.5),ay+(by-ay)*((c[1]-y)/.59+.5))
        M['ph']=M.get('ph') or mat('ph',(.88,.81,.68),.35,Coat_Weight=.6,Coat_Roughness=.08); d.materials.append(M['ph']); bpy.context.scene.collection.objects.link(bpy.data.objects.new('ov',d))
    tube([(x-.02,y+.16,Z+.12),(x+.02,y+.16,Z+.12)],.03,brass); tube([(x-.02,y-.16,Z+.12),(x+.02,y-.16,Z+.12)],.03,brass)
    ch0=[(x+.42*math.cos(a*.9)*(.98+.06*math.sin(a*3)),y+.42*math.sin(a*.9),Z+.02) for a in[i/40*6.6 for i in range(41)]]
    for i in range(0,40): tube([ch0[i],tuple((ch0[i][j]+ch0[i+1][j])/2+(0,0,.016)[j] for j in range(3)),ch0[i+1]],.012,brass)
    # letters tied with a cord
    x,y=spot('story')
    for i in range(6): sheet(x+R.uniform(-.02,.02),y+R.uniform(-.02,.02),Z+.03+i*.032,.86,.60,[cre,iv,pap][i%3],R.uniform(-.07,.07),.014)
    for sg in(-1,1): tube([(x+sg*.45,y+.30,Z+.225),(x+sg*.02,y-.03,Z+.238),(x,y-.06,Z+.24)],.005,mat('ln',(.55,.42,.28),.8))
    tube([(x-.47,y+.02,Z),(x-.45,y+.02,Z+.23),(x,y+.02,Z+.245),(x+.45,y+.02,Z+.23),(x+.47,y+.02,Z)],.016,satin); tube([(x+.02,y-.34,Z),(x+.02,y-.31,Z+.23),(x+.02,y,Z+.245),(x+.02,y+.31,Z+.23),(x+.02,y+.34,Z)],.016,satin)
    for sg in(-1,1): tube([(x+.02,y+.02,Z+.26),(x+.02+sg*.10,y+.12,Z+.31),(x+.02+sg*.22,y+.10,Z+.27),(x+.02+sg*.14,y+.01,Z+.26),(x+.02,y+.02,Z+.26)],.014,satin); tube([(x+.02,y+.02,Z+.26),(x+.02+sg*.10,y-.10,Z+.26),(x+.02+sg*.13,y-.24,Z+.25)],.012,satin)
    # a pocket watch
    x,y=spot('countdown'); wt=lathe('w',smoothprof([(.0005,0),(.30,0),(.355,.03),(.37,.075),(.352,.115),(.325,.12),(.318,.10)],4),brass,64); wt.location=(x,y-.05,Z+.02); f=lathe('f',[(.318,.098),(.0005,.0985)],mat('face',(.92,.87,.76),.35,Coat_Weight=1,Coat_Roughness=.03),64); f.location=(x,y-.05,Z+.02)
    for i in range(12): a=i*PI/6; box(x+.262*math.sin(a),y-.05+.262*math.cos(a),Z+.122,.014,.062 if i%3 else .092,.004,dark,0,rot=-a)
    for a,l,w in((-.9,.15,.022),(.95,.225,.015)): box(x+l/2*math.sin(a),y-.05+l/2*math.cos(a),Z+.130,w,l,.005,dark,0,rot=-a)
    tube([(x+.055*math.cos(a),y+.40+.055*math.sin(a),Z+.08) for a in[2*PI*i/12 for i in range(12)]],.014,brass,True); cy=lathe('cr',[(.0005,0),(.034,0),(.034,.05),(.0005,.05)],brass,20); cy.rotation_euler=(-PI/2,0,0); cy.location=(x,y+.30,Z+.08)
    # the family album, closed
    x,y=spot('family'); lea=mat('lea',(.20,.045,.040),.5,bump=(90,.16)); box(x,y,Z+.10,.78,.74,.035,lea,.012); box(x+.01,y,Z+.06,.74,.70,.07,iv,.004); box(x,y,Z+.02,.78,.74,.03,lea,.012); [box(x+q[0],y+q[1],Z+.119,q[2],q[3],.006,brass,0) for q in((0,.29,.62,.012),(0,-.29,.62,.012),(.305,0,.012,.59),(-.305,0,.012,.59))]; o=lathe('md',smoothprof([(.0005,.02),(.10,.02),(.125,.03),(.14,.01),(.145,0)],4),brass,40); o.location=(x,y,Z+.117); pass
    for k in range(5): pass
    # index cards with tabs: the celebrations
    x,y=spot('events'); T5=[(.75,.52,.14),(.30,.42,.20),(.45,.20,.36),(.55,.10,.10),(.16,.22,.40)]
    for i,c in enumerate(T5): m=mat(f'tab{i}',tuple(q*.8+.1 for q in c),.75); box(x-.33+i*.165,y+.33-i*.0,Z+.05+i*.022,.15,.10,.012,m,.004); box(x,y-.02,Z+.045+i*.022,.84,.62,.012,iv if i%2 else pap,.004)
    # a folded map and a key ring; the reply card with a pencil
    x,y=spot('venue'); mp=mat('map',(.82,.72,.54),.8); 
    for i in range(4): o=box(x-.30+i*.20,y,Z+.055+(.018 if i%2 else 0),.205,.72,.010,mp,0); o.rotation_euler=(0,(.18 if i%2 else -.18),0)
    rd=mat('rd',(.50,.12,.10),.7); tube([(x-.34,y-.24,Z+.115),(x-.18,y-.02,Z+.115),(x-.02,y-.10,Z+.115),(x+.10,y+.12,Z+.115),(x+.28,y+.20,Z+.115)],.009,rd); pn=lathe('pin',smoothprof([(.0005,0),(.02,.05),(.06,.13),(.055,.18),(.0005,.20)],4),rd,20); pn.location=(x+.28,y+.20,Z+.10)
    x,y=spot('rsvp'); sheet(x-.02,y+.02,Z+.05,.82,.58,pap,.06,.016); sheet(x-.02,y+.02,Z+.063,.72,.48,mat('rc',(.93,.88,.78),.8),.06,.012); pc=mat('pc',(.30,.36,.18),.4)
    for i in range(3): tube([(x-.24,y+.10-i*.10,Z+.082),(x+.20,y+.125-i*.10,Z+.082)],.003,dark)
    pe=lathe('pen',[(.0005,0),(.022,.07),(.026,.08),(.026,.62),(.022,.66),(.0005,.67)],pc,12); pe.rotation_euler=(PI/2,0,PI/2); pe.location=(x-.34,y-.33,Z+.05)
    # sprigs of jasmine laid across
    for (px,py,sc,ro,n) in ([(-.05,.03,1.25,.5,'05-top-corner'),(.80,-1.58,.60,.3,'06-bottom-corner')] if kind=='p' else [(.05,.05,1.2,.4,'05-top-corner'),(1.78,-.96,.60,.3,'06-bottom-corner')]):
        m=tex(mat('sp'+n,(1,1,1),.6),A+n+'.png'); nn=m.node_tree; im=[q for q in nn.nodes if q.type=='TEX_IMAGE'][0]; rp=nn.nodes.new('ShaderNodeMath'); rp.operation='GREATER_THAN'; rp.inputs[1].default_value=.75; nn.links.new(im.outputs['Alpha'],rp.inputs[0]); nn.links.new(rp.outputs[0],nn.nodes['Principled BSDF'].inputs['Alpha']); sheet(px,py,.52,sc,sc,m,ro,.03)
    # the lid
    hinge=empty((0,D/2,H)); lid=[box(0,-D/2,.13,W,D,.08,wal,.03,hinge),box(-W/2+T/2,-D/2,.05,T,D,.12,wal,.012,hinge),box(W/2-T/2,-D/2,.05,T,D,.12,wal,.012,hinge),box(0,-T/2,.05,W+.004,T,.12,wal,.012,hinge),box(0,-D+T/2-.003,.05,W+.004,T,.12,wal,.012,hinge)]
    pn=sheet(0,-D/2,.082,W-2*T,D-2*T,tex(mat('ld',(1,1,1),.8),A+('03-left-panel.png' if kind=='p' else '02-top-panel.png')),0,0,parent=hinge); pn.rotation_euler=(PI,0,0)
    inl=[(sx*(W/2-.20),-D/2+sy*(D/2-.20),.176) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; 
    for i in range(4): a,b=inl[i],inl[(i+1)%4]; o=box((a[0]+b[0])/2,(a[1]+b[1])/2,.171,abs(a[0]-b[0])+.02 or .02,abs(a[1]-b[1])+.02 or .02,.006,brass,0,hinge)
    # jasmine laid into the lid like ivory, and a silk ribbon tied across it: a box for keepsakes and jewels
    def spray(px,py,sc,ro,n,z=.1745):
        m=tex(mat('ly'+n+str(px),(1,1,1),.45,Coat_Weight=.4),A+n+'.png'); nn=m.node_tree; im=[q for q in nn.nodes if q.type=='TEX_IMAGE'][0]; rp=nn.nodes.new('ShaderNodeMath'); rp.operation='GREATER_THAN'; rp.inputs[1].default_value=.6; nn.links.new(im.outputs['Alpha'],rp.inputs[0]); nn.links.new(rp.outputs[0],nn.nodes['Principled BSDF'].inputs['Alpha']); return sheet(px,-D/2+py,z,sc,sc,m,ro,0,parent=hinge)
    k=1.18; spray(-W/2+.24+k/2,D/2-.24-k/2,k,0,'05-top-corner'); spray(W/2-.24-k/2,-D/2+.24+k/2,k,PI,'05-top-corner')
    def strip(path,wd,m,th=.012):
        "a band of silk: path, and at every point the direction of its width"
        v=[];f=[]
        for (p,w) in path: p=Vector(p); w=Vector(w)*wd/2; v+=[tuple(p-w),tuple(p+w)]
        for i in range(len(path)-1): f.append((2*i,2*i+1,2*i+3,2*i+2))
        o=mesh('silk',v,f,m); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=th; q=o.modifiers.new('u','SUBSURF'); q.levels=2; q.render_levels=2; o.parent=hinge; return o
    yb=-D/2; zt=.182; wy=(0,1,0)
    strip([((-W/2-.012,yb,-.02),wy),((-W/2-.012,yb,.13),wy),((-W/2+.02,yb,zt),wy),((-W*.25,yb,zt),wy),((0,yb,zt+.01),wy),((W*.25,yb,zt),wy),((W/2-.02,yb,zt),wy),((W/2+.012,yb,.13),wy),((W/2+.012,yb,-.02),wy)],.27,silk)
    for sg in(-1,1):
        L=[(0,0,.03),(.16,.03,.17),(.36,.07,.24),(.54,.10,.20),(.60,.10,.12),(.50,.08,.05),(.30,.05,.035),(.08,.0,.03)]; strip([((sg*x,yb+y,zt+z),(sg*-.12*(x/.6),1-.35*max(0,1-x/.22),.10*(1 if i<4 else -1))) for i,(x,y,z) in enumerate(L)],.30,silk)
        T_=[(0,0,.05),(.10,-.12,.055),(.22,-.30,.03),(.33,-.46,.045),(.44,-.66,.012)]; strip([((sg*x,yb+y,zt+z),(.85,sg*.5,0)) for x,y,z in T_],.22,silk)
    o=lathe('kn',smoothprof([(.0005,.06),(.05,.055),(.085,.03),(.09,0)],4),silk,24); o.parent=hinge; o.location=(0,yb,zt+.03); o.scale=(.95,1.25,1.3)
    for (px,py,sc,ro,n) in((-.20,.17,.30,.4,'08a-jasmine-flower'),(.20,-.10,.24,2.0,'08a-jasmine-flower'),(.03,.24,.22,1.1,'08a-jasmine-flower')): spray(px,py,sc,ro,n,zt+.20)
    for x in(-W*.28,W*.28): tube([(x-.1,D/2+.02,H),(x+.1,D/2+.02,H)],.035,brass)
    # lock plate and key
    fy=-D/2-.006; box(0,fy,H*.58,.30,.02,.34,brass,.01); box(0,-D-.008,.07,.20,.02,.16,brass,.008,hinge); key=empty((0,fy-.01,H*.54)); cord=empty((0,fy-.01,H*.54)); st=lathe('ks',[(.022,0),(.022,.30),(.034,.31),(.034,.33),(.022,.34)],brass,16); st.rotation_euler=(PI/2,0,0); st.parent=key
    tube([(.105*math.cos(a),-.34-.02,.0+.105*math.sin(a)+0) for a in[2*PI*i/16 for i in range(16)]],.02,brass,True,key); 
    for sg in(-1,1): tube([(sg*.05+.045*math.cos(a),-.36,.04+.045*math.sin(a)) for a in[2*PI*i/12 for i in range(12)]],.010,brass,True,key)
    tube([(0,-.36,-.10),(.03,-.38,-.26),(-.02,-.37,-.42),(.01,-.36,-.50)],.012,satin,False,cord)
    world((.95,.93,1),.30); light('AREA',(-4.6,2.6,5.6),900,(1,.88,.70),2.0,target=(0,0,.3)); light('AREA',(4.5,-4,5),190,(.84,.90,1),4,target=(0,0,.2)); light('AREA',(0,-6,2.2),110,(1,.86,.7),3,target=(0,0,.4)); return s,hinge,key,W,D
PL=(52*2.24/2.44,64*2.24/2.44)
def pose(kind,t,hinge,key,W,D):
    key.rotation_euler=(0,-S(t/.16)*PI/2,0); a=S((t-.16)/.52); hinge.rotation_euler=(-a*112*PI/180,0,0); u=S((t-.42)/.58); c=bpy.context.scene.camera
    if c: bpy.data.objects.remove(c,do_unlink=True)
    if kind=='p': p0,p1,l0,l1,g0,g1=(0,-8.4,5.9),(0,-.62,9.6),PL[0],PL[1],(0,-.25,.35),(0,-.06,.2)
    else: p0,p1,l0,l1,g0,g1=(0,-8.6,4.6),(0,-.5,7.6),59,86,(0,-.1,.35),(0,-.02,.2)
    # an arc from the front of the box to above it
    e0=math.atan2(p0[2],-p0[1]); r0=math.hypot(p0[1],p0[2]); e1=math.atan2(p1[2],-p1[1]); r1=math.hypot(p1[1],p1[2]); e=e0+(e1-e0)*u; r=r0+(r1-r0)*u; g=tuple(g0[i]+(g1[i]-g0[i])*u for i in range(3)); return cam((0,-r*math.cos(e),r*math.sin(e)),g,l0+(l1-l0)*u)
if __name__=='__main__':
    mode,kind=sys.argv[1],(sys.argv[2] if len(sys.argv)>2 else 'p'); s,hi,ke,W,D=build(kind); w,h=(860,1388) if kind=='p' else (1280,720); N=30; O='/home/claude/r3d/box/'
    if mode=='test':
        for i,t in enumerate((0,.45,1)): pose(kind,t,hi,ke,W,D); render(f'{O}t{kind}{i}.png',w//2,h//2,16,exp=.1)
    else:
        os.makedirs(O+'f'+kind,exist_ok=True)
        for i in range(N):
            f=f'{O}f{kind}/{i:02d}.png'
            if not os.path.exists(f): pose(kind,i/(N-1),hi,ke,W,D); render(f,w,h,48,exp=.1)
        bpy.context.scene.render.resolution_x=w; bpy.context.scene.render.resolution_y=h; c=pose(kind,1,hi,ke,W,D); bpy.context.view_layer.update(); J={'k':0}; J.pop('k'); P0=lambda x,y,z:(lambda p:[round(p.x,4),round(1-p.y,4)])(world_to_camera_view(s,c,Vector((x,y,z)))); lx,ly=HIT['couple'][:2]; J['oval']=[P0(lx-.215,ly,.205),P0(lx+.215,ly,.205),P0(lx-.215+.20,ly+.295,.205)]
        for k,(x,y,z,a,b) in HIT.items(): P=[world_to_camera_view(s,c,Vector((x+q*a/2,y+r*b/2,z))) for q in(-1,1) for r in(-1,1)]; J[k]=[round(min(p.x for p in P),4),round(1-max(p.y for p in P),4),round(max(p.x for p in P),4),round(1-min(p.y for p in P),4)]
        json.dump(J,open(O+f'hit{kind}.json','w'))
