# Mustard fields at dawn, for the Anand Karaj: the way to the gurdwara, stalks to part, a field seen from above with four round paths
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; spp=int(sys.argv[2]); sc=float(sys.argv[3]) if len(sys.argv)>3 else 1; O='/home/claude/r3d/sarson/'+k+('' if sc==1 else '-t')+'.png'; s=reset(); s.cycles.max_bounces=5; s.view_settings.look='AgX - Punchy'
def leafy(name,cols,tr,mix,sc,bmp):   # thin living stuff: light comes through it
    m=mat(name,cols[0][1],.5,bump=bmp); ramp(m,cols,rnd=False,sc=sc); n=m.node_tree; bs=n.nodes['Principled BSDF']; bs.inputs['Specular IOR Level'].default_value=.25; t=n.nodes.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=(*tr,1); x=n.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=mix; o=[q for q in n.nodes if q.type=='OUTPUT_MATERIAL'][0]; n.links.new(bs.outputs[0],x.inputs[1]); n.links.new(t.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],o.inputs[0]); return m
yel=leafy('yel',[(.25,(1.,.76,.002)),(.55,(1.,.88,.008)),(.8,(1.,.95,.05))],(1.,.86,.01),.45,14,(160,.10)); lea=leafy('lea',[(.3,(.07,.17,.05)),(.55,(.12,.25,.08)),(.8,(.20,.33,.11))],(.30,.48,.06),.35,9,(60,.16)); ste=mat('ste',(.23,.36,.12),.55); bud=mat('bud',(.50,.62,.12),.5); bu2=mat('bu2',(.80,.72,.06),.5); ant=mat('ant',(.95,.62,.05),.7)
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
def petal_m(big,seed):   # one mustard petal: a thin claw, then a round, slightly crinkled blade
    r=random.Random(seed); ph=r.random()*6; nu,nv=(11,14) if big else (5,6); L,W=.064,.027; v=[];f=[]
    for i in range(nv):
        t=i/(nv-1); q=max(0,(t-.20)/.80); w=W*(.13+.87*math.sin(min(1,q*1.02)*PI*.5)**.75*(1 if q<.58 else math.sqrt(max(0,1-((q-.58)/.425)**2.3))))
        for j in range(nu):
            u=j/(nu-1)*2-1; y=L*t*(1-.10*u*u*max(0,q-.3)); z=.020*q*(1-q)*2-.018*q*q+ .0050*u*u*q+ .0016*math.sin(u*5+ph)*q*q+.0007*math.sin(u*19+ph)*q+(-.0022*math.exp(-(u*5)**2))*(1-q*.5); v.append((u*w,y+.004,z))
    for i in range(nv-1):
        for j in range(nu-1): c=i*nu+j; f.append((c,c+1,c+nu+1,c+nu))
    return v,f
def blossom(B,M,r,big):
    op=r.uniform(-.02,.40)
    for i in range(4): v,f=petal_m(big,r.random()); B.add(v,f,1,M@Matrix.Rotation(i*PI/2+r.uniform(-.10,.10)+(.10 if i%2 else -.10),4,'Z')@Matrix.Rotation(op+r.uniform(-.10,.10),4,'X')@Matrix.Scale(r.uniform(.92,1.08),4))
    if big:
        for i in range(6): a=i*PI/3+.4; q=.0085; h=.026 if i%3 else .020; v,f=tube([(0,0,0),(math.cos(a)*q*.8,math.sin(a)*q*.8,h*.7),(math.cos(a)*q*1.3,math.sin(a)*q*1.3,h)],.0010,.0008,4); B.add(v,f,3,M); v,f=ell(.0024,.0024,.0052); B.add(v,f,4,M@Matrix.Translation((math.cos(a)*q*1.35,math.sin(a)*q*1.35,h+.002)))
        v,f=tube([(0,0,-.012),(0,0,.018),(0,0,.030)],.0028,.0016,6); B.add(v,f,3,M)
    v,f=tube([(0,0,-.018),(0,0,.004)],.0032,.0046,5); B.add(v,f,3,M)
def ell(a,b,c,n=8,m=6):
    v=[(a*math.sin(PI*i/m)*math.cos(2*PI*j/n),b*math.sin(PI*i/m)*math.sin(2*PI*j/n),c*math.cos(PI*i/m)) for i in range(m+1) for j in range(n)]; return v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m) for j in range(n)]
def leaf_m(l,w,big,seed):   # a soft clasping leaf: folded along its vein, waved at the edge
    r=random.Random(seed); ph=r.random()*6; nu,nv=(13,22) if big else (5,7); v=[];f=[]; dr=r.uniform(.45,.80)
    for i in range(nv):
        t=i/(nv-1); ww=w*(math.sin(PI*min(1,.10+t*.93))**.8)*(1-.35*t)+.002; ang=.55-dr*2.1*t; 
        y=l*(math.sin(.55)-math.sin(ang))/(dr*2.1)*0+l*t*(1-.18*t); zc=l*(.42*t-.62*dr*t*t*1.5)
        for j in range(nu): u=j/(nu-1)*2-1; v.append((u*ww,y,zc+ww*.55*abs(u)**1.3+ww*.16*math.sin(t*15+ph+(u>0)*1.7)*u*u+ww*.05*math.sin(abs(u)*6-t*26)))
    for i in range(nv-1):
        for j in range(nu-1): c=i*nu+j; f.append((c,c+1,c+nu+1,c+nu))
    return v,f
def stalk(seed,H=1.5,big=False):
    r=random.Random(seed); B=Bag(); bend=r.uniform(-.10,.10); ph=r.random()*6; at=lambda t:Vector((bend*t*t+.02*math.sin(t*4+ph),.03*math.sin(t*3+ph*2),H*t)); v,f=tube([at(i/20) for i in range(21)],.013,.0055,8 if big else 4); B.add(v,f,0); fs=1.0 if big else 1.25
    def head(p,d,n):   # a raceme: tight buds on top, a dome of open flowers under them, young pods below
        base=Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); R0=.030+.0052*n
        for i in range(n):
            t=(i+.5)/n; a=i*2.39996+r.uniform(-.2,.2); th=.42+1.10*t**.85; rad=R0*math.sin(th)*r.uniform(.94,1.06); z=R0*(.86*math.cos(th))-.05*max(0,t-.6)*2-.012; e=Vector((math.cos(a)*rad,math.sin(a)*rad,z)); o=Vector((0,0,z-.05-.03*t)); m=o.lerp(e,.6)+Vector((0,0,-.006)); v,f=tube([tuple(o),tuple(m),tuple(e)],.0022,.0020,4); B.add(v,f,0,base)
            d2=(Vector((math.cos(a)*math.sin(th),math.sin(a)*math.sin(th),math.cos(th)+.35))).normalized(); blossom(B,base@Matrix.Translation(e)@d2.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(r.random()*6,4,'Z')@Matrix.Scale(r.uniform(.86,1.10)*fs,4),r,big)
        for i in range(16 if big else 7): a=i*2.4; q=.0066*math.sqrt(i); v,f=ell(.0052,.0052,.0108,8 if big else 4,6 if big else 3); B.add(v,f,5 if i>9 else 3,base@Matrix.Translation((math.cos(a)*q,math.sin(a)*q,R0*.86+.016-q*.55))@Matrix.Rotation(q*16,4,Vector((-math.sin(a),math.cos(a),0)))); v,f=tube([(0,0,R0*.4),(math.cos(a)*q,math.sin(a)*q,R0*.86+.008-q*.55)],.0014,.0014,3); B.add(v,f,3,base)
        for i in range(int(n*.45)):
            a=i*2.4+1; z=-.075-.018*i-R0*.3; e=.050+.012*r.random(); c,s_=math.cos(a),math.sin(a); v,f=tube([(0,0,z),(c*e*.5,s_*e*.5,z+.012),(c*e*.86,s_*e*.86,z+.034),(c*e,s_*e,z+.075)],.0020,.0027,5); B.add(v,f,0,base)
    head(at(1),(at(1)-at(.93)).normalized(),r.randint(24,30))
    m=r.randint(5,6)
    for i in range(m):
        t=.56+.36*i/m+r.uniform(-.02,.02); a=i*2.4+r.random()*.8; p=at(t); top=H*r.uniform(.80,.99); hh=top-p.z; out=.10+.17*(1-t)*2*r.uniform(.8,1.2); e=p+Vector((math.cos(a)*out,math.sin(a)*out,hh)); mm=[p.lerp(e,q)+Vector((math.cos(a),math.sin(a),0))*(.045*math.sin(PI*q)) for q in[k_/8 for k_ in range(9)]]; v,f=tube([tuple(q) for q in mm],.0062,.0040,6 if big else 3); B.add(v,f,0); head(e,(mm[-1]-mm[-3]).normalized(),r.randint(14,21))
        v,f=leaf_m(.15*r.uniform(.8,1.2),.020,big,r.random()); B.add(v,f,2,Matrix.Translation(p)@Matrix.Rotation(a-PI/2,4,'Z'))
    for i in range(r.randint(6,8)):
        t=.05+.075*i; a=i*2.4+r.random(); p=at(t); l=H*(.21-.16*t)*r.uniform(.85,1.2); v,f=leaf_m(l,l*.21,big,r.random()); B.add(v,f,2,Matrix.Translation(p)@Matrix.Rotation(a,4,'Z'))
    return B.mesh('stalk%d'%seed,[ste,yel,lea,bud,ant,bu2])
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
def ground(col=(.20,.15,.08)): g=mat('soil',col,.95,bump=(6,.5)); ramp(g,[(.3,(.62,.33,.15)),(.7,(.82,.52,.28))],sc=1.6); return mesh('g',[(-400,-60,0),(400,-60,0),(400,700,0),(-400,700,0)],[(0,1,2,3)],g)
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
    i=int(k[5:]); dawn(3.2).data.color=(1,.95,.84); s.view_settings.view_transform='Standard'; s.view_settings.look='None'; n=s.world.node_tree; n.links.remove(n.nodes['Background'].inputs[0].links[0]); n.nodes['Background'].inputs[0].default_value=(.80,.84,1,1); n.nodes['Background'].inputs[1].default_value=.75; s.cycles.max_bounces=8; o=inst(stalk(20+i,1.9,True),(0,0,0)); light('AREA',(-2,-3,2.4),70,(1,.86,.66),1.5,target=(0,0,1.4)); cam((0,-9,1.47),(0,0,1.47),0+250); render(O,int(620*sc),int(1000*sc),spp,alpha=True,exp=-.25)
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
