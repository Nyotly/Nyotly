# Little rooms: a clay-and-paint flat in Hyderabad. python scene.py <balcony|balcony-night|kitchen|living> size samples
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; sz=int(sys.argv[2]); spp=int(sys.argv[3]); s=reset(); s.cycles.max_bounces=14; s.cycles.transmission_bounces=12; s.cycles.diffuse_bounces=4; s.view_settings.look='AgX - Medium High Contrast'; night=k.endswith('night') or k in('kitchen','living')
M=lambda n,c,r=.55,m=0,**q: mat(n,c,r,m,**q)
teal=M('teal',(.03,.26,.30)); blue=M('blue',(.05,.20,.62),.35); wall=M('wall',(.93,.62,.40)); lil=M('lil',(.55,.44,.82)); cream=M('cream',(.95,.86,.70)); white=M('white',(.94,.92,.88),.35); mari=M('mari',(.98,.50,.04)); pink=M('pink',(.95,.10,.32)); green=M('green',(.08,.32,.10)); green2=M('green2',(.22,.48,.12)); terra=M('terra',(.72,.22,.08),.8); wood=M('wood',(.52,.26,.10)); dark=M('dark',(.06,.04,.05)); brass=M('brass',(.95,.62,.22),.25,1); steel=M('steel',(.8,.8,.82),.2,1); chai=M('chai',(.66,.28,.09),.35,Emission_Color=(.66,.28,.09,1),Emission_Strength=.10); cat=M('cat',(.92,.42,.10),.9,Sheen_Weight=.5); catw=M('catw',(1,.88,.72),.9); glow=M('glow',(1,.8,.5),Emission_Color=(1,.62,.26,1),Emission_Strength=30 if night else 6); win=M('win',(1,.75,.4),Emission_Color=(1,.60,.24,1),Emission_Strength=4.5 if night else 1.4); glass=M('glass',(1,1,1),.02,0,Transmission_Weight=1,IOR=1.45); vinyl=M('vinyl',(.02,.02,.025),.25)
def box(at,size,m,b=.04,rot=(0,0,0),seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1,location=at,rotation=rot); o=bpy.context.object; o.scale=size; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if b: q=o.modifiers.new('b','BEVEL'); q.width=min(b,min(size)*.48); q.segments=seg
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cyl(at,r,h,m,rot=(0,0,0),r2=None,b=.02):
    bpy.ops.mesh.primitive_cone_add(vertices=48,radius1=r,radius2=r if r2 is None else r2,depth=h,location=at,rotation=rot); o=bpy.context.object
    if b: q=o.modifiers.new('b','BEVEL'); q.width=min(b,h*.4,r*.4); q.segments=3; q.limit_method='ANGLE'
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def ball(at,r,m,sc=(1,1,1),rot=(0,0,0)): bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r,location=at,rotation=rot); o=bpy.context.object; o.scale=sc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def tube(P,r,m):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; sp=c.splines.new('BEZIER'); sp.bezier_points.add(len(P)-1)
    for q,p in zip(sp.bezier_points,P): q.co=p; q.handle_left_type=q.handle_right_type='AUTO'
    o=bpy.data.objects.new('t',c); c.materials.append(m); bpy.context.scene.collection.objects.link(o); return o
R=random.Random(11)
def _p(): pass
def pot(at,sc=1,kind=0,pm=terra):
    x,y,z=at; inst(lathe('pt%f%f'%(x,y),smoothprof([(.0005,0),(.20,0),(.27,.34),(.31,.36),(.31,.44),(.26,.44),(.24,.38),(.0005,.38)],3),pm,40,link=False),at,sc=sc)
    if kind==0:
        for i in range(16): a=R.random()*6.28; inst(leaf(green if i%3 else green2,.62*R.uniform(.7,1.2),.17),(x,y,z+.36*sc),(R.uniform(.25,1.25),0,a),sc)
    if kind==1:
        for i in range(9): a=i*.7; h=.5+.09*i; tube([(x,y,z+.36*sc),(x+.05*math.cos(a),y+.05*math.sin(a),z+(.36+h*.5)*sc),(x+.22*math.cos(a)*sc,y+.22*math.sin(a)*sc,z+(.36+h)*sc)],.012*sc,green); bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=8,radius=.15*sc,location=(x+.25*math.cos(a)*sc,y+.25*math.sin(a)*sc,z+(.38+h)*sc),rotation=(R.uniform(.2,.9),0,a+PI/2)); o=bpy.context.object; o.scale=(1,1,.12); o.data.materials.append(green2 if i%2 else green); bpy.ops.object.shade_smooth()
    if kind==2:
        for i in range(12): a=R.random()*6.28; tube([(x,y,z+.36*sc),(x+.1*math.cos(a)*sc,y+.1*math.sin(a)*sc,z+.7*sc),(x+R.uniform(.05,.28)*math.cos(a)*sc,y+R.uniform(.05,.28)*math.sin(a)*sc,z+R.uniform(.85,1.3)*sc)],.022*sc,green2)
def bougain(P,n=300,spread=.30):
    d=[]; 
    for q in range(3): v,f=petal2(.13,.075,.5,.2,.1,5,5,q); d.append(mesh('bo%d'%q,v,f,pink,link=False))
    for i in range(n): p=P[R.randrange(len(P))]; g=[R.gauss(0,spread*.5) for _ in range(3)]; o=inst(d[i%3] if i%4 else leaf(green,.16,.06),(p[0]+g[0],p[1]+g[1]*.6,p[2]+g[2]),(R.random()*6,R.random()*6,R.random()*6),R.uniform(.8,1.4))
def catloaf(at,rz=0,sc=1):
    e=empty(at); e.rotation_euler=(0,0,rz); e.scale=(sc,)*3; L=[ball((0,0,.21),.30,cat,(1.35,.92,.74)),ball((.40,-.05,.42),.185,cat,(1,.96,.90)),ball((.565,-.07,.375),.062,catw,(.8,1.25,.8)),ball((.615,-.07,.40),.019,pink)]
    for q in(-1,1):
        c=cyl((.38,-.05+q*.115,.595),.075,.13,cat,(0,0,0),.012,0); L.append(c); L.append(tube([(.555,-.07+q*.045,.445),(.568,-.07+q*.075,.432),(.555,-.07+q*.105,.446)],.009,dark)); L.append(ball((.35,-.05+q*.12,.07),.075,catw,(1.3,.9,.8)))
    for i in range(3): L.append(tube([(-.16+i*.14,-.22,.36),(-.16+i*.14,-.05,.445),(-.16+i*.14,.14,.40)],.022,terra))
    L.append(tube([(-.36,.1,.12),(-.42,-.18,.09),(-.16,-.34,.085),(.10,-.35,.085)],.055,cat))
    for o in L: o.parent=e
    return e
def glasscup(at,sc=1): inst(lathe('gc%f'%at[0],[(.0005,0),(.075,0),(.095,.20),(.088,.20),(.070,.015),(.0005,.012)],glass,32,link=False),at,sc=sc); inst(lathe('gd%f'%at[0],[(.0005,.010),(.0735,.012),(.0900,.158),(.0005,.158)],chai,32,link=False),at,sc=sc)
def chair(at,rz,m=mari):
    e=empty(at); e.rotation_euler=(0,0,rz); L=[box((0,0,.52),(.68,.64,.09),m,.04)]
    for x in(-1,1):
        for y in(-1,1): L.append(cyl((x*.29,y*.26,.25),.028,.52,wood,(y*-.10,x*.10,0)))
        L.append(cyl((x*.30,.33,.86),.028,.66,wood,(-.16,0,0)))
    for i in range(4): L.append(box((0,.33+.022*i,.72+.14*i),(.62,.035,.085),m,.03,(-.16,0,0)))
    for o in L: o.parent=e
def bulbs(P,n,drop=.09):
    c=tube(P,.012,dark); 
    for i in range(n):
        t=(i+.5)/n*(len(P)-1); a=int(t); f=t-a; f2=f*f*(3-2*f) if 0 else f; p=[P[a][q]*(1-f)+P[a+1][q]*f for q in range(3)]; cyl((p[0],p[1],p[2]-.05),.028,.07,dark); ball((p[0],p[1],p[2]-.05-drop),.062,glow,(1,1,1.2))
def door(x,y,z,w=1.15,h=2.35):
    box((x,y,z+h/2),(w+.24,.16,h+.24),cream,.03); box((x,y-.07,z+h/2),(w,.10,h),blue,.03)
    for i in range(2):
        for j in range(3): box((x+(i-.5)*w*.46,y-.12,z+h*(.20+.29*j)),(w*.36,.05,h*.22),blue,.03)
    ball((x+w*.40,y-.17,z+h*.48),.05,brass)
if k in('front','leaf','shoes','mat'):
    c=cam((0,-11.5,1.75),(0,0,1.62),84) if k in('front','leaf') else cam((0,-5.2,5.2),(0,-.78,.0),92); W,H=(int(sz*.72),sz) if k in('front','leaf') else (sz,int(sz*.8)); w0,h0=1.30,2.62
    light('AREA',(-3.4,-4.5,5.2),420,(1,.84,.62),1.1,target=(0,0,1.2)); light('AREA',(4,-5,2),110,(.72,.68,1),3,target=(0,0,1.2)); world((.80,.66,.80),.62)
    if k=='front':
        for a,b2 in(((-w0/2-1.5,.15,2.2),(3.0,.3,4.8)),((w0/2+1.5,.15,2.2),(3.0,.3,4.8)),((0,.15,h0+1.2),(w0+.02,.3,2.4))): box(a,b2,lil,0); bpy.ops.object.shade_flat()
        for x in(-1,1): box((x*(w0/2+.08),-.06,h0/2),(.18,.16,h0+.16),cream,.03)
        box((0,-.06,h0+.08),(w0+.34,.16,.18),cream,.03); box((0,-1.2,-.1),(8,2.7,.2),terra,.01); [box((-3+.6*i,-1.2,.004),(.02,2.7,.01),cream,0) for i in range(11)]
        box((0,-.62,.03),(1.35,.62,.05),mari,.03); [box((0,-.62+.23*q,.058),(1.2,.03,.01),pink,0) for q in(-1,1)]
        box((1.10,-.03,1.42),(.20,.07,.34),brass,.03); cyl((1.10,-.08,1.47),.055,.05,white,(PI/2,0,0)); box((1.10,-.05,1.90),(.46,.05,.26),wood,.04); cyl((-1.12,-.16,2.35),.05,.24,brass,(PI/2,0,0)); ball((-1.12,-.34,2.35),.15,glow if 0 else M('gl2',(1,.86,.6),Emission_Color=(1,.72,.40,1),Emission_Strength=5)); light('POINT',(-1.12,-.62,2.35),14,(1,.70,.38),.1)
        pot((-1.32,-.55,0),1.05,1,teal); pot((1.42,-.55,0),1.1,2,mari); pot((1.86,-.95,0),.72,0,pink); [inst(leaf(green if i%2 else green2,.34,.13),(R.uniform(-.95,.95),-.12,h0+.26+R.uniform(-.05,.10)),(R.uniform(.6,2.2),R.uniform(-1,1),R.random()*6)) for i in range(46)]; bougain([(-.95+.21*i,-.14,h0+.30) for i in range(10)],150,.16)
    if k=='mat':
        box((0,-1.2,-.1),(9,5.5,.2),terra,.01); [box((-3+.6*i,-1.2,.004),(.02,5.5,.01),cream,0) for i in range(11)]; [box((0,-3.2+.6*i,.004),(8,.02,.01),cream,0) for i in range(6)]; box((0,-.78,.03),(1.75,1.0,.05),mari,.03); [box((0,-.78+.40*q,.058),(1.62,.04,.012),pink,0) for q in(-1,1)]; [cyl((-.90,-1.24+.092*i,.03),.018,.12,cream,(0,PI/2,0),b=0) for i in range(11)]; [cyl((.90,-1.24+.092*i,.03),.018,.12,cream,(0,PI/2,0),b=0) for i in range(11)]
    if k=='leaf':
        box((0,.02,h0/2),(w0,.10,h0),blue,.02)
        for i in range(2):
            for j in range(3): box(((i-.5)*w0*.46,-.045,h0*(.20+.29*j)),(w0*.36,.05,h0*.22),blue,.03); box(((i-.5)*w0*.46,-.062,h0*(.20+.29*j)),(w0*.27,.05,h0*.165),blue,.03)
        ball((w0*.41,-.13,h0*.46),.062,brass); cyl((w0*.41,-.07,h0*.46),.045,.08,brass,(PI/2,0,0)); cyl((0,-.09,h0*.64),.022,.05,brass,(PI/2,0,0)); inst(lathe('rg',[(.10,-.02),(.12,0),(.10,.02),(.08,0),(.10,-.02)],brass,40,link=False),(0,-.10,h0*.585),(PI/2,0,0))
    if k=='shoes':
        sole=M('sole',(.60,.30,.13),.6); st=M('strap',(.80,.10,.16),.5)
        for q in(-1,1):
            x=q*.21; y=-.78; z=.06; a=q*-.07
            for d,h2,m2 in((0,.035,dark),(.03,.045,sole)):
                V=[(.135*(1.05 if t<PI else .82)*math.cos(t)*(1+.0*0),.36*math.sin(t)) for t in [2*PI*i/40 for i in range(40)]]; n=len(V); vv=[(p[0]*1.12,p[1],0) for p in V]+[(p[0]*1.12,p[1],h2) for p in V]; o=mesh('s%d%f'%(q,d),vv,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m2,False); o.location=(x,y,z+d); o.rotation_euler=(0,0,a)
            t=z+.075; tube([(x-.145,y+.02,t),(x-.07,y+.09,t+.10),(x+.02,y+.10,t+.11),(x+.145,y+.02,t)],.030,st); tube([(x-.145,y-.04,t),(x-.06,y+.03,t+.10),(x+.03,y+.04,t+.11),(x+.145,y-.04,t)],.022,mari); tube([(x-.02,y+.30,t),(x-.01,y+.20,t+.07),(x+.0,y+.10,t+.12)],.022,st); tube([(x+.06,y+.29,t),(x-.03,y+.34,t+.05),(x-.09,y+.25,t)],.020,st); ball((x,y+.09,t+.135),.035,brass)
    render(f'/home/claude/r3d/home/{k}.png',W,H,spp,True,exp=.35); sys.exit()
if k.startswith('balcony'):
    for i in range(12):
        for j in range(8): box((-2.75+i*.5,-1.6+j*.5,-.05),(.485,.485,.1),cream if (i+j)%2 else teal,.015)
    box((0,2.05,2.2),(6.4,.3,5),wall,.02); door(-1.05,1.9,0); box((1.35,1.9,1.72),(1.75,.12,1.55),cream,.03); box((1.35,1.86,1.72),(1.5,.10,1.3),win,.02)
    for x in(.98,1.72): box((x,1.80,1.72),(.05,.05,1.32),cream,.01)
    box((1.35,1.80,1.72),(1.5,.05,.05),cream,.01); box((1.35,1.70,.90),(1.95,.42,.10),cream,.03); pot((.82,1.62,.95),.62,1,white); pot((1.88,1.62,.95),.62,2,mari)
    for q in range(3): box((1.35,1.72-.10*q,2.72-.055*q),(2.05,.17,.05),pink if q%2 else white,.02,(.45,0,0))
    chair((-.95,-.10,0),-.55); chair((1.0,-.15,0),.55,pink); cyl((.02,-.35,.55),.42,.06,white,b=.02); cyl((.02,-.35,.28),.035,.54,dark); cyl((.02,-.35,.03),.24,.05,dark); glasscup((-.12,-.42,.58),1.15); glasscup((.16,-.36,.58),1.15); cyl((.03,-.18,.60),.14,.03,mari); [cyl((.03+.07*math.cos(i*2.1),-.18+.07*math.sin(i*2.1),.63),.05,.03,wood) for i in range(3)]
    box((1.02,-1.18,.10),(1.0,.72,.18),lil,.09); catloaf((.98,-1.16,.18),PI+.45,.92); pot((-2.25,.9,0),1.5,1); pot((-2.35,-.35,0),1.05,0,mari); pot((2.35,.75,0),1.45,0); pot((2.38,-.5,0),.95,2,white); pot((-1.75,1.35,0),.9,2,lil)
    bougain([(-2.95+.1*i,1.75-.03*i,2.4+.22*i) for i in range(12)]+[(-2.6+.35*i,1.62,4.35+.10*math.sin(i)) for i in range(9)],620,.34); bulbs([(-3.0,.5,3.55),(-1.5,.35,2.98),(0,.3,3.25),(1.5,.35,2.95),(3.0,.5,3.6)],17)
    W,H=int(sz*.72),sz; c=cam((0,-11.2,4.7),(0,.2,1.62),58,3.2)
    if night: world((.05,.06,.20),.60); light('AREA',(2.6,-4.6,3.2),70,(1,.74,.46),1.2,target=(.9,-1.1,.3)); light('AREA',(-5,-5,8),190,(.45,.52,1),4,target=(0,0,1)); light('AREA',(1.35,1.2,1.8),40,(1,.6,.28),1.2,target=(1,-2,0)); [light('POINT',(x,.1,2.75),34,(1,.62,.28),.12) for x in(-2.2,-.75,.75,2.2)]
    else: world((.86,.56,.62),.75); light('AREA',(-7,-5,4.6),1150,(1,.62,.36),1.4,target=(0,0,1)); light('AREA',(5,-6,7),260,(.7,.6,1),4,target=(0,0,1))
if k=='kitchen':
    box((0,1.6,1.6),(6,.2,4.4),M('kw',(.10,.42,.40)),.01); box((0,0,-.1),(6,3.6,.2),wood,.05)
    for i in range(14):
        for j in range(4): box((-2.8+i*.43,1.48,.24+j*.43),(.41,.05,.41),white if (i+j)%2 else mari,.02)
    box((-1.25,.55,.18),(1.9,1.2,.34),steel,.05); cyl((-1.25,.5,.38),.36,.05,dark); [box((-1.25+.30*math.cos(i*PI/2),.5+.30*math.sin(i*PI/2),.43),(.28 if i%2==0 else .05,.05 if i%2==0 else .28,.05),dark,.01) for i in range(4)]
    inst(lathe('ket',smoothprof([(.0005,0),(.42,0),(.47,.08),(.44,.40),(.28,.62),(.20,.64),(.20,.67),(.0005,.70)],5),blue,64,link=False),(-1.25,.5,.46)); ball((-1.25,.5,1.20),.055,mari); tube([(-1.62,.5,.98),(-1.66,.5,1.42),(-1.25,.5,1.60),(-.84,.5,1.42),(-.88,.5,.98)],.035,dark); tube([(-.86,.45,.78),(-.66,.42,.86),(-.52,.40,1.08)],.055,blue)
    for i in range(3): glasscup((.12+.30*i,-.35+.10*(i%2),0),1.55)
    cyl((1.35,-.05,.03),.55,.05,white); [cyl((1.35+.30*math.cos(i*1.05)*(i<6),-.05+.30*math.sin(i*1.05)*(i<6),.09+.05*(i%2)),.15,.055,M('bis',(.86,.52,.20),.8),b=.02) for i in range(8)]; box((1.9,1.0,.45),(.5,.4,.9),cream,.08); cyl((1.9,1.0,.94),.18,.08,pink); pot((2.55,.55,0),.75,0); box((-2.55,.7,.32),(.45,.45,.64),pink,.10); cyl((-2.55,.7,.68),.19,.08,white); box((.4,1.35,2.15),(2.6,.42,.08),wood,.02); [cyl((-.55+.42*i,1.30,2.36),.14,.34,(mari,lil,white,pink,teal)[i],b=.03) for i in range(5)]
    W=H=sz; c=cam((0,-7.2,2.7),(0,.3,.86),62,3); world((1,.72,.5),.55); light('AREA',(-3,-3,5),420,(1,.80,.56),1.5,target=(0,.3,.4)); light('AREA',(4,-3,2),90,(.6,.7,1),3,target=(0,.3,.4))
if k=='living':
    box((0,2.2,1.8),(8,.2,5),lil,.01); box((0,0,-.1),(8,5,.2),wood,.01); cyl((.1,-.4,.015),1.9,.03,cream,b=.01); cyl((.1,-.4,.02),1.5,.04,mari,b=.01); cyl((.1,-.4,.025),1.1,.05,pink,b=.01)
    box((-.9,1.3,.42),(3.0,1.0,.50),teal,.16); box((-.9,1.72,.95),(3.0,.38,1.0),teal,.18); [box((-.9+q*1.45,1.3,.70),(.40,1.05,.55),teal,.18) for q in(-1,1)]; [box((-1.45+q*1.1,1.38,.84),(.62,.24,.58),(mari,pink)[q],.12,(-.25,0,.15-.3*q)) for q in(0,1)]; catloaf((-.35,1.18,.66),-.3,.95)
    box((1.85,1.15,.42),(1.35,.85,.78),wood,.05); box((1.85,1.10,.90),(1.05,.78,.18),cream,.05); cyl((1.75,1.08,1.01),.36,.03,vinyl,b=.005); cyl((1.75,1.08,1.03),.12,.02,pink,b=0); tube([(2.22,1.34,1.05),(2.22,1.20,1.10),(2.02,.92,1.05)],.02,steel); [box((1.42+.105*i,.74,.42),(.085,.06,.60),(pink,mari,teal,white,lil,blue,mari,pink,green)[i],.01) for i in range(9)]
    cyl((3.05,1.4,1.0),.03,2.0,brass); cyl((3.05,1.4,.02),.28,.05,brass); cyl((3.05,1.4,2.15),.42,.48,glow if 0 else M('shade',(1,.8,.5),Emission_Color=(1,.62,.28,1),Emission_Strength=3.4),r2=.26,b=.02); pot((-3.0,1.3,0),1.55,1,white)
    for i,(x,z,w,h2) in enumerate(((-2.0,2.55,.62,.78),(-1.15,2.7,.72,.56),(-.25,2.52,.56,.72),(.55,2.72,.62,.5))): box((x,2.08,z),(w,.06,h2),(cream,white,wood,cream)[i],.02); box((x,2.04,z),(w-.14,.05,h2-.14),(pink,teal,mari,blue)[i],.01); cyl((x,2.0,z-.06),.12,.03,(mari,cream,pink,white)[i],(PI/2,0,0))
    cyl((.15,-.5,.36),.55,.08,white); [cyl((.15+.34*math.cos(i*2.09),-.5+.34*math.sin(i*2.09),.17),.03,.34,wood) for i in range(3)]; cyl((.15,-.5,.52),.10,.10,brass); inst(lathe('tro',smoothprof([(.05,0),(.05,.12),(.14,.20),(.17,.40),(.15,.40),(.11,.22),(.0005,.18)],4),brass,40,link=False),(.15,-.5,.56)); [tube([(.15+q*.15,-.5,.90),(.15+q*.27,-.5,.86),(.15+q*.13,-.5,.74)],.017,brass) for q in(-1,1)]
    W=H=sz; c=cam((0,-9.4,3.5),(0,.6,1.18),58,3); world((.50,.36,.72),.45); light('AREA',(-4,-4,6),300,(1,.78,.56),2,target=(0,.6,.6)); light('POINT',(3.05,.9,2.0),60,(1,.62,.30),.2); light('AREA',(5,-4,3),110,(.6,.6,1),3,target=(0,.6,.6))
render(f'/home/claude/r3d/home/{k}.png',W,H,spp,exp=.35)
