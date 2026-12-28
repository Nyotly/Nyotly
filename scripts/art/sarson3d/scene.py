# Mustard fields at dawn, for the Anand Karaj: the way to the gurdwara, stalks to part, a field seen from above with four round paths
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; spp=int(sys.argv[2]); sc=float(sys.argv[3]) if len(sys.argv)>3 else 1; O='/home/claude/r3d/sarson/'+k+('' if sc==1 else '-t')+'.png'; s=reset(); s.cycles.max_bounces=5; s.view_settings.look='AgX - Punchy'
yel=mat('yel',(1.,.80,.0),.55,Subsurface_Weight=.18,Sheen_Weight=.2); ramp(yel,[(0,(.96,.62,.0)),(.45,(1.,.80,.0)),(1,(1.,.92,.04))],rnd=False,sc=9); ste=mat('ste',(.20,.34,.07),.6); lea=mat('lea',(.13,.27,.05),.55); bud=mat('bud',(.55,.60,.10),.5)
class Bag:   # one mesh out of many pieces, with its materials
    def __init__(z): z.v=[];z.f=[];z.m=[]
    def add(z,v,f,mi,M=None): b=len(z.v); z.v+=[tuple(M@Vector(p)) if M else p for p in v]; z.f+=[tuple(b+q for q in g) for g in f]; z.m+=[mi]*len(f)
    def mesh(z,name,mats):
        d=bpy.data.meshes.new(name); d.from_pydata(z.v,[],z.f); [d.materials.append(m) for m in mats]; d.polygons.foreach_set('material_index',z.m); d.polygons.foreach_set('use_smooth',[True]*len(z.f)); d.update(); return d
def tube(P,r0,r1,n=5):
    v=[];f=[];m=len(P)
    for i,p in enumerate(P):
        p=Vector(p); d=(Vector(P[min(m-1,i+1)])-Vector(P[max(0,i-1)])).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); r=r0+(r1-r0)*i/(m-1)
        for j in range(n): a=2*PI*j/n; v.append(tuple(p+(u*math.cos(a)+w*math.sin(a))*r))
    for i in range(m-1):
        for j in range(n): a=i*n+j; b=i*n+(j+1)%n; f.append((a,b,b+n,a+n))
    return v,f
def blossom(B,M,r,big):
    for i in range(4):
        v,f=petal2(.062,.034,.35,-.06,.2,5 if big else 3,5 if big else 3,r.random(),.68,.18); B.add(v,f,1,M@Matrix.Rotation(i*PI/2+PI/4+r.uniform(-.12,.12),4,'Z')@Matrix.Translation((0,.006,0))@Matrix.Rotation(r.uniform(.05,.42),4,'X'))
    v,f=tube([(0,0,-.03),(0,0,.022)],.010,.006,4); B.add(v,f,3,M)
def stalk(seed,H=1.5,big=False):
    r=random.Random(seed); B=Bag(); bend=r.uniform(-.10,.10); ph=r.random()*6; at=lambda t:Vector((bend*t*t+.03*math.sin(t*4+ph),.04*math.sin(t*3+ph*2),H*t)); v,f=tube([at(i/14) for i in range(15)],.016,.006,6 if big else 4); B.add(v,f,0)
    def head(p,d,size,n):   # a raceme: open flowers round the top, buds in the middle, pods below
        q=d.to_track_quat('Z','Y').to_matrix().to_4x4(); base=Matrix.Translation(p)@q
        for i in range(n):
            t=i/n; a=i*2.4+r.random()*.4; z=-.02+size*(t-.55)*1.0; rad=size*(.52-.34*t); e=Vector((math.cos(a)*rad,math.sin(a)*rad,z+rad*.5)); v,f=tube([(0,0,z-.02),tuple(e)],.0035,.003,3); B.add(v,f,0,base); d2=(e-Vector((0,0,z-.10))).normalized(); blossom(B,base@Matrix.Translation(e)@d2.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(r.random()*6,4,'Z')@Matrix.Scale(r.uniform(.9,1.25),4),r,big)
        for i in range(9): a=i*2.4; rad=.020*math.sqrt(i); v,f=tube([(math.cos(a)*rad,math.sin(a)*rad,size*.42),(math.cos(a)*rad*1.3,math.sin(a)*rad*1.3,size*.42+.035)],.011,.004,4); B.add(v,f,3,base)
        for i in range(int(n*.5)): a=i*2.1; z=-size*(.75+.16*i); e=Vector((math.cos(a)*.10,math.sin(a)*.10,z+.075)); v,f=tube([(0,0,z),tuple(e*.0+Vector((math.cos(a)*.05,math.sin(a)*.05,z+.03))),tuple(e)],.004,.006,3); B.add(v,f,0,base)
    head(at(1),(at(1)-at(.9)).normalized(),r.uniform(.20,.27),r.randint(16,22))
    for i in range(r.randint(3,5)):
        t=.50+.11*i+r.uniform(-.03,.03); a=r.random()*6.28; p=at(t); L=H*(1-t)*r.uniform(.62,.92)+.10; e=p+Vector((math.cos(a)*L*.42,math.sin(a)*L*.42,L*.86)); m=p+Vector((math.cos(a)*L*.30,math.sin(a)*L*.30,L*.34)); v,f=tube([tuple(p),tuple(m),tuple(e)],.009,.004,4); B.add(v,f,0); head(e,(e-m).normalized(),r.uniform(.13,.19),r.randint(9,14))
    for i in range(r.randint(6,9)):
        t=.06+.085*i; a=i*2.4+r.random(); p=at(t); l=H*(.30-.24*t)*r.uniform(.8,1.2); v,f=petal2(l,l*.23,.35,-.55,.35,6,8,r.random(),.62,.20); B.add(v,f,2,Matrix.Translation(p)@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(r.uniform(.35,.85),4,'X'))
    return B.mesh('stalk%d'%seed,[ste,yel,lea,bud])
def lathe_disc(r): return [(0,0,0)]+[(r*math.cos(2*PI*i/40),r*math.sin(2*PI*i/40),0) for i in range(40)],[(0,i+1,(i+1)%40+1) for i in range(40)]
def dawn(sun=4.2):
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; n=w.node_tree; g=n.nodes.new('ShaderNodeTexGradient'); c=n.nodes.new('ShaderNodeTexCoord'); m=n.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,PI/2,0); r=n.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; sx=n.nodes.new('ShaderNodeSeparateXYZ'); n.links.new(c.outputs['Generated'],sx.inputs[0]); n.links.new(sx.outputs['Z'],r.inputs[0])
    cols=[(0,(1.,.50,.18)),(.035,(1.,.52,.22)),(.12,(1.,.50,.36)),(.27,(.62,.50,.76)),(.6,(.16,.34,.80)),(1,(.10,.26,.70))]
    for i,(p,q) in enumerate(cols): x=e[i] if i<2 else e.new(p); x.position=p; x.color=(*q,1)
    n.links.new(r.outputs[0],n.nodes['Background'].inputs[0]); n.nodes['Background'].inputs[1].default_value=1.35; o=light('SUN',(0,0,9),sun*1.5,(1,.86,.66),.02,rot=(math.radians(66),0,math.radians(-52))); return o
def gurdwara(at,sc):
    e=empty(at); e.scale=(sc,)*3; wh=mat('wh',(.93,.90,.86),.42,bump=(3,.03)); sh=mat('shade',(.42,.44,.56),.6); go=mat('go',(.95,.62,.20),.25,1); lit=mat('lit',(1,.8,.5),.5,Emission_Color=(1,.62,.26,1),Emission_Strength=2.2); bas=mat('bas',(.98,.60,.03),.6)
    def box(x,y,z,w,d,h,m=wh): o=mesh('b',[(x+a*w/2,y+b*d/2,z+c*h) for a in(-1,1) for b in(-1,1) for c in(0,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False); o.parent=e; return o
    def arch(x,y,z,w,h,m,t=.05):   # a pointed, cusped arch as a flat face
        P=[(-w/2,0)]+[(-w/2,h*.55)]+[(w/2*math.cos(PI-a)*(1-.10*abs(math.sin(a*3))),h*.55+h*.45*math.sin(a)**.8*(1-.06*abs(math.sin(a*3)))) for a in [PI/2*i/12 for i in range(1,12)]]; P+=[(0,h*1.04)]+[(-p,q) for p,q in P[::-1]]; o=mesh('a',[(x+p,y,z+q) for p,q in P],[tuple(range(len(P)))],m,False); o.parent=e
    def dome(x,y,z,r):
        ribs=lathe('dome',[(q*r,z+h*r) for q,h in smoothprof([(.72,0),(.80,.05),(.74,.10),(.86,.22),(1.02,.55),(.98,.92),(.74,1.30),(.36,1.56),(.10,1.70),(.0005,1.72)],6)],wh,48); ribs.location=(x,y,0); ribs.parent=e
        for i in range(16): a=2*PI*i/16; v,f=petal(.34*r,.12*r,.3,.2,0,5,6,1); o=mesh('lp',v,f,wh); o.parent=e; o.location=(x+math.cos(a)*.74*r,y+math.sin(a)*.74*r,z+.02*r); o.rotation_euler=(1.15,0,a-PI/2)
        k=lathe('kal',[(q*r,z+h*r) for q,h in smoothprof([(.24,1.62),(.30,1.68),(.10,1.74),(.16,1.84),(.05,1.94),(.09,2.02),(.02,2.12),(.0005,2.34)],5)],go,20); k.location=(x,y,0); k.parent=e
    box(0,0,-.4,11,8,.7); box(0,0,.3,9,6,3.4); box(0,-.02,3.6,9.5,6.5,.22); box(0,0,3.8,6.2,4.6,2.0); box(0,0,5.7,6.7,5.0,.2)
    for i in range(5): x=-3.4+i*1.7; arch(x,-3.02,.5,1.28 if i!=2 else 1.5,2.5 if i!=2 else 2.9,sh); arch(x,-3.05,.5,1.0 if i!=2 else 1.2,2.1 if i!=2 else 2.5,lit)
    for i in range(5): arch(-2.2+i*1.1,-2.33,4.1,.72,1.3,sh); arch(-2.2+i*1.1,-2.36,4.1,.54,1.08,lit)
    for i in range(28): x=-4.6+i*9.2/27; o=box(x,-3.1,3.82,.13,.10,.34)
    for x in(-4.2,4.2):
        for y in(-2.7,2.7):
            box(x,y,3.8,1.3,1.3,.15); [box(x+a*.48,y+b*.48,3.9,.13,.13,.95) for a in(-1,1) for b in(-1,1)]; box(x,y,4.85,1.5,1.5,.12); dome(x,y,4.95,.62)
    dome(0,0,5.9,1.95)
    for x in(-2.75,2.75):
        for y in(-1.9,1.9): dome(x,y,5.9,.44)
    # Nishan Sahib: a pole dressed in basanti, with a basanti pennant
    p=lathe('pole',[(.0005,0),(.10,0),(.075,12.4),(.0005,12.4)],bas,12); p.location=(-7.4,-2.4,0); p.parent=e; kn=lathe('kh',[(.0005,12.3),(.13,12.42),(.05,12.56),(.0005,13.0)],mat('steel',(.8,.82,.86),.2,1),12); kn.location=(-7.4,-2.4,0); kn.parent=e
    v=[];f=[]; n,m=22,8
    for i in range(n):
        t=i/(n-1); h=1.75*(1-t)+.03
        for j in range(m): u=j/(m-1); v.append((-7.35+t*3.1,-2.4+.20*math.sin(t*7+u)*t,12.1-u*h-.30*t))
    for i in range(n-1):
        for j in range(m-1): a=i*m+j; f.append((a,a+1,a+m+1,a+m))
    fl=mesh('flag',v,f,bas); fl.parent=e; return e
def field(paths,x0,x1,y0,y1,step,ST,near=None,H=1.):
    n=0; y=y0
    while y<y1:
        st=step*(1+max(0,y-y0)*.020); x=x0(y)
        while x<x1(y):
            px,py=x+R.uniform(-.5,.5)*st,y+R.uniform(-.5,.5)*st; g=paths(px,py)
            if g>0: q=R.uniform(.80,1.12)*H*min(1,.55+g); inst(R.choice(ST),(px,py,-.05),(R.uniform(-.07,.07),R.uniform(-.07,.07),R.random()*6.28),q); n+=1
            x+=st
        y+=st
    print('stalks',n)
def ground(col=(.20,.15,.08)): g=mat('soil',col,.95,bump=(6,.5)); ramp(g,[(.3,(.50,.34,.18)),(.7,(.66,.48,.28))],sc=1.6); return mesh('g',[(-400,-60,0),(400,-60,0),(400,700,0),(-400,700,0)],[(0,1,2,3)],g)
if k in('way-p','way-w'):
    wide=k=='way-w'; dawn(); ground(); ST=[stalk(i,1.5) for i in range(6)]; far=mat('farf',(.86,.60,.07),.9,bump=(3,.6)); ramp(far,[(.3,(.55,.46,.09)),(.6,(.93,.64,.05))],sc=.35,detail=9)
    path=lambda x,y:(abs(x-(.55*math.sin(y*.09)+0))-(.62+.0*y))*2.2   # a footpath
    field(path,lambda y:-(2.4+y*(.95 if wide else .42)),lambda y:2.4+y*(.95 if wide else .42),3.0,46,.27,ST); mesh('ff',[(-300,44,.98),(300,44,.98),(300,420,1.2),(-300,420,1.2)],[(0,1,2,3)],far); gurdwara((0,66,.6),1.42); sd=mesh('sd',*lathe_disc(3.4),mat('sun',(1,.7,.4),.5,Emission_Color=(1,.62,.28,1),Emission_Strength=9.)); sd.location=(-26 if wide else -9.5,210,17); sd.rotation_euler=(PI/2,0,0)
    tr=mat('tr',(.16,.24,.13),.9,bump=(2,.9)); 
    ramp(tr,[(0,(.10,.19,.06)),(.5,(.20,.32,.09)),(1,(.34,.44,.13))],rnd=True); CL=[]
    for q in range(3):
        B=Bag()
        for z in range(46): v,f=petal2(.62,.17,.2,.1,.1,3,4,z,.6,.3); B.add(v,f,0,Matrix.Rotation(R.random()*6.28,4,'Z')@Matrix.Rotation(R.uniform(-1.4,1.4),4,'X'))
        CL.append(B.mesh('cl%d'%q,[tr]))
    for i in range(46):
        x=R.uniform(-130,130); y=R.uniform(100,170)
        if abs(x)<14: continue
        h=R.uniform(7,13); w=h*R.uniform(.34,.5); lathe('trunk',[(.35,0),(.22,h*.5)],mat('bark',(.18,.12,.08),.9),8).location=(x,y,0)
        for q in range(260):
            a=R.random()*6.28; z=R.uniform(-1,1); rr=math.sqrt(1-z*z)*R.uniform(.72,1.04)*(1+.22*math.sin(a*3+i)); inst(R.choice(CL),(x+math.cos(a)*rr*w,y+math.sin(a)*rr*w,h*.60+z*h*.40),(R.random()*6,R.random()*6,R.random()*6),R.uniform(.7,1.25))
    v=bpy.data.materials.new('mist'); v.use_nodes=True; n=v.node_tree; n.nodes.clear(); vs=n.nodes.new('ShaderNodeVolumeScatter'); vs.inputs['Color'].default_value=(1,.86,.76,1); vs.inputs['Density'].default_value=.0030; vs.inputs['Anisotropy'].default_value=.35; ou=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(vs.outputs[0],ou.inputs['Volume']); mesh('mist',[(x,y,z) for x in(-250,250) for y in(20,300) for z in(.0,16)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],v,False)
    cam((0,-1.2,2.35),(0,40,3.1 if not wide else 4.0),44 if not wide else 40); render(O,int((900 if not wide else 1600)*sc),int((1700 if not wide else 900)*sc),spp,exp=.30)
elif k.startswith('stalk'):
    i=int(k[5:]); dawn(3.2); o=inst(stalk(20+i,1.9,True),(0,0,0)); light('AREA',(-2,-3,2.4),70,(1,.86,.66),1.5,target=(0,0,1.4)); cam((0,-9,1.05),(0,0,1.05),0+138); render(O,int(420*sc),int(1300*sc),spp,alpha=True,exp=.15)
elif k=='top':
    dawn(5.4).rotation_euler=(math.radians(40),0,math.radians(-50)); ground((.3,.2,.1)); ST=[stalk(i,1.25) for i in range(6)]
    def path(x,y):
        r=math.hypot(x,y); g=9.
        for q in(2.3,3.7,5.1,6.5): g=min(g,(abs(r-q)-.30)*3)
        g=min(g,(r-1.25)*3); 
        if y<0: g=min(g,(abs(x)-.30)*3)
        return g
    field(path,lambda y:-9.5,lambda y:9.5,-9.5,9.5,.20,ST); c=cam((0,-1.5,40),(0,0,0),50); c.data.type='ORTHO'; c.data.ortho_scale=17; render(O,int(1200*sc),int(1200*sc),spp,exp=.35)
print('DONE',k)
