import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
O='/home/claude/r3d/out/'
def mats():
    g=globals()
    g['mg']=ramp(mat('marig',(1,.35,.02),.6,Sheen_Weight=.15),[(0,(.92,.16,.005)),(.5,(1,.30,.01)),(1,(1,.48,.03))],rnd=True)
    g['iv']=mat('ivory',(.95,.88,.74),.5,Sheen_Weight=.2); g['bl']=ramp(mat('blush',(.9,.5,.4),.5,Sheen_Weight=.3),[(0,(.55,.03,.05)),(1,(.78,.10,.09))],rnd=True)
    g['lf']=ramp(mat('leaf',(.05,.13,.03),.38),[(0,(.02,.08,.018)),(1,(.09,.20,.04))],rnd=True)
    g['gold']=mat('gold',(.86,.56,.22),.22,1,bump=(60,.04)); g['brass']=mat('brass',(.82,.53,.20),.18,1,bump=(24,.05))
    g['vel']=mat('velvet',(.20,.006,.022),.75,Sheen_Weight=1.0,Sheen_Roughness=.35,bump=(260,.05)); g['vel'].node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value=(1,.25,.25,1)
    g['marb']=ramp(mat('marble',(.05,.03,.04),.16,Coat_Weight=.4),[(0,(.030,.014,.022)),(.47,(.045,.02,.03)),(.5,(.16,.10,.08)),(.53,(.045,.02,.03)),(1,(.02,.01,.018))],sc=1.6,detail=9)
    f=mat('fl',(0,0,0),1); g['fl']=f; b=f.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.45,.10,1); b.inputs['Emission Strength'].default_value=6
    g['MG']=[marigold(g['mg'],i) for i in range(3)]; g['RO']=[rose(g['iv'],i) for i in range(2)]; g['RB']=[rose(g['bl'],i+5) for i in range(2)]; g['JA']=[jasmine(g['iv'],i) for i in range(2)]; g['LF']=leaf(g['lf']); g['FLM']=flame(g['fl']); g['BALL']=spheremesh('ball',1,g['gold'],20,12)
    pv,pf=petal2(.095,.05,.55,.22,.10,10,10,1,peak=.6,base=.3); g['PT']=[mesh('pt%d'%i,pv,pf,m,link=False) for i,m in enumerate((g['bl'],g['mg'],g['iv']))]
def start(exp=0): reset(); R.seed(11); mats()
def plane(m,z=0,s=20): return mesh('fl',[(-s,-s,z),(s,-s,z),(s,s,z),(-s,s,z)],[(0,1,2,3)],m,False)
def cloth(m,s=6,n=260,amp=.09,z=0):
    v=[];f=[]
    for j in range(n+1):
        for i in range(n+1):
            x=(i/n*2-1)*s;y=(j/n*2-1)*s; w=noise.noise((x*.55,y*.55,3)); h=amp*(math.sin(x*1.3+y*2.1+w*5)*.5+noise.noise((x*1.1+w,y*.7,1))*1.4+.35*noise.noise((x*2.6,y*2.2+w*2,8))); v.append((x,y,z+h))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; f.append((a,a+1,a+n+2,a+n+1))
    return mesh('cloth',v,f,m)
def pile(cx,cy,r,n,sc,z=0,mix=(.45,.75,.92),leaves=.6):
    for _ in range(n):
        a=R.random()*2*PI;q=r*math.sqrt(R.random());c=R.random();d=MG[R.randrange(3)] if c<mix[0] else RO[R.randrange(2)] if c<mix[1] else RB[R.randrange(2)] if c<mix[2] else JA[0]
        inst(d,(cx+q*math.cos(a),cy+q*math.sin(a),z+.10*sc/.3+.22*sc*(1-q/r)*R.random()),(R.uniform(-.45,.45),R.uniform(-.45,.45),R.random()*6),sc*R.uniform(.75,1.15))
    for _ in range(int(n*leaves)):
        a=R.random()*2*PI; inst(LF,(cx+r*.75*math.cos(a),cy+r*.75*math.sin(a),z+.04),(R.uniform(-.05,.35),R.uniform(-.3,.3),a-PI/2),sc*2.1*R.uniform(.7,1.2))
def petals(n,x,y,z=.01,only=(0,0,1,1,2),sc=1.6):
    for _ in range(n): inst(PT[R.choice(only)],(R.uniform(*x),R.uniform(*y),z),(R.uniform(-.5,.5),R.uniform(-.5,.5),R.random()*6),sc*R.uniform(.7,1.3))
diyap=smoothprof([(.0005,0),(.07,.0),(.075,.015),(.05,.03),(.08,.05),(.13,.09),(.15,.115),(.14,.12),(.09,.085),(.0005,.075)],3)
def diya(x,y,z=0,sc=1,e=5):
    o=lathe('diya',diyap,brass,40); o.location=(x,y,z); o.scale=(sc,)*3; inst(FLM,(x,y-.03*sc,z+.095*sc),(0,0,0),.2*sc); light('POINT',(x,y-.03*sc,z+.2*sc),e*sc*sc,(1,.52,.2),.03)
def key(t=(0,0,0),k=1,d=1):
    light('AREA',(-3*d,-2.5*d,4.5*d),190*k*d*d,(1,.74,.48),1.2*d,target=t); light('AREA',(3.5*d,2.5*d,3*d),70*k*d*d,(1,.55,.4),2*d,target=t).visible_glossy=False; light('AREA',(1*d,4*d,3.5*d),60*k*d*d,(.5,.6,1),1.5*d,target=t).visible_glossy=False
def top(x=0,y=0,w=2,f=None):
    'orthographic camera straight down; w = full height seen'
    d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=w; d.sensor_fit='VERTICAL'; o=bpy.data.objects.new('c',d); o.location=(x,y,9); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; return o
J={}
def job(f): J[f.__name__]=f; return f
@job
def sprites():
    # single flowers for the live curtain
    start(); world((.10,.08,.09),1); light('AREA',(-2,-3,3),230,(1,.80,.58),1.2,target=(0,0,0)); light('AREA',(2.5,-.5,1),60,(1,.5,.3),1.5,target=(0,0,0)); light('AREA',(0,3,2),90,(.6,.65,1),1.5,target=(0,0,0))
    X=[]
    for i in range(5): X.append((MG[i%3],(PI/2*[.45,.8,.3,1.0,.62][i],R.uniform(-.4,.4),R.random()*6),1.06))
    for i in range(3): X.append((JA[i%2],(PI/2*(.6+.2*i),R.uniform(-.4,.4),R.random()*6),1.25))
    X.append((RO[0],(PI/2-.3,.1,0),.95)); X.append((RB[0],(PI/2-.3,-.1,1),.95)); X+= [(PT[0],(.9,.2,.4),6.5),(PT[1],(.7,-.4,2.),6.5),(PT[2],(1.0,.3,1.2),6.5)]
    X+=[(LF,(PI/2,.3,0),.9)]
    for i,(d,rot,sc) in enumerate(X): inst(d,((i%7)*1.4,0,-(i//7)*1.4-(.4 if d is LF else 0)),rot,sc,face=True)
    for l in list(bpy.context.scene.objects):
        if l.type=='LIGHT': 
            l.data.energy*=14; l.location=Vector(l.location)*3.6+Vector((4.2,0,-.7)); l.data.size*=3.6
    d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=9.8; o=bpy.data.objects.new('c',d); o.location=(4.2,-12,-.7); o.rotation_euler=(PI/2,0,0); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o
    render(O+'sprites.png',1792,512,96,True)
@job
def card():
    # the invitation: heavy ivory card with a gold bevel on velvet, flowers over two corners; cut in three to stretch
    start(); world((.05,.03,.04),1); cloth(vel,5,300,.055,-.10)
    pap=mat('paper',(1,.95,.83),.8,bump=(55,.12)); W,H=1.88,4.1
    def slab(w,h,z,t,m,b):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,z)); o=bpy.context.object; o.scale=(w,h,t); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); k=o.modifiers.new('b','BEVEL'); k.width=b; k.segments=3; bpy.ops.object.shade_smooth()
    slab(W+.07,H+.07,.05,.05,gold,.02); slab(W,H,.085,.05,pap,.01)
    for a,b,w,h in ((0,H/2-.085,W-.17,.011),(0,-H/2+.085,W-.17,.011),(W/2-.085,0,.011,H-.17),(-W/2+.085,0,.011,H-.17)):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(a,b,.112)); o=bpy.context.object; o.scale=(w,h,.012); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(gold); k=o.modifiers.new('b','BEVEL'); k.width=.004; k.segments=2
    pile(-.84,1.96,.34,38,.17,.10); pile(-.46,2.06,.2,11,.13,.10); pile(-.95,1.54,.15,8,.12,.06)
    pile(.84,-1.96,.36,40,.17,.10); pile(.46,-2.07,.2,11,.13,.10); pile(.95,-1.50,.15,8,.12,.06)
    petals(26,(-.95,-.2),(1.0,1.5),.12,sc=.7); petals(20,(.1,.95),(-1.6,-1.0),.12,sc=.7)
    light('AREA',(-3.4,3.2,3.6),300,(1,.80,.56),.8,target=(0,0,0)); light('AREA',(3,-2,4),60,(1,.62,.45),2.5,target=(0,0,0)); light('AREA',(0,0,7),150,(1,.90,.76),4,target=(0,0,0))
    top(0,0,4.62); render(O+'card.png',900,1950*1,110)
@job
def urli():
    # brass bowl of dark water, petals and floating lamps, from above
    start(); world((.03,.02,.03),1); plane(marb)
    lathe('urli',smoothprof([(.0005,.02),(1.0,.02),(1.35,.12),(1.52,.34),(1.62,.40),(1.72,.42),(1.76,.38),(1.70,.33),(1.60,.30),(1.5,.0),(1.2,-.05)],6),brass,96)
    for k in range(48): a=2*PI*k/48; inst(BALL,(1.67*math.cos(a),1.67*math.sin(a),.425),sc=.035)
    wat=mat('water',(.012,.004,.010),.03,bump=(3,.02),Coat_Weight=1.0); lathe('w',[(.0005,.27),(1.5,.27)],wat,64)
    for _ in range(170):
        a=R.random()*2*PI;q=R.uniform(1.0,1.42); inst(PT[R.choice((0,0,1,2))],(q*math.cos(a),q*math.sin(a),.285),(R.uniform(-.2,.2),R.uniform(-.2,.2),R.random()*6),R.uniform(1.4,2.4))
    for k in range(13):
        a=2*PI*k/13+R.uniform(-.1,.1);q=R.uniform(1.12,1.33); d=R.choice(MG+RO+[JA[0]]); inst(d,(q*math.cos(a),q*math.sin(a),.34),(R.uniform(-.2,.2),R.uniform(-.2,.2),R.random()*6),.24 if d not in JA else .2)
    for k in range(5): a=2*PI*k/5+.5; diya(1.18*math.cos(a),1.18*math.sin(a),.27,.95,2.2)
    for k in range(60): a=R.random()*2*PI;q=R.uniform(1.85,2.7); inst(PT[R.choice((0,1,2))],(q*math.cos(a),q*math.sin(a),.012),(R.uniform(-.4,.4),R.uniform(-.4,.4),R.random()*6),R.uniform(1.3,2.2))
    key((0,0,0),.8); top(0,0,4.3); render(O+'urli.png',1000,1000,110)
def still(name,build,look=(0,0,.35),frm=(0,-5.2,2.3),lens=70):
    def f():
        start(); world((.012,.008,.016),1); plane(marb); cl=cloth(vel,7,220,.25); cl.rotation_euler=(PI/2,0,0); cl.location=(0,2.6,2)
        build(); key((0,0,.2),1.0); cam(frm,look,lens,2.4,None); light('AREA',(0,1.9,2.6),26,(1,.5,.25),1,target=(0,2.6,1)).visible_glossy=False
        for _ in range(26): inst(FLM,(R.uniform(-2.6,2.6),R.uniform(1.0,2.2),R.uniform(1.0,2.6)),sc=.05)
        render(O+name+'.png',1000,760,96)
    J[name]=f
def bowl(x,y,s,fill,h=.36,bump=.0):
    o=lathe('bowl',smoothprof([(.0005,.03),(.22,.03),(.24,.0),(.26,.03),(.24,.07),(.42,.17),(.56,.36),(.60,.46),(.63,.47),(.61,.49),(.57,.47),(.52,.36),(.0005,.2)],5),brass,72); o.location=(x,y,0); o.scale=(s,)*3
    for k in range(40): a=2*PI*k/40; inst(BALL,(x+s*.612*math.cos(a),y+s*.612*math.sin(a),s*.475),sc=.02*s)
    n=40; v=[(0,0,0)];f=[]
    v=[];
    for j in range(16):
        for i in range(n):
            a=2*PI*i/n;q=.545*j/15; v.append((q*math.cos(a),q*math.sin(a),h+.10*(1-(q/.55)**2)+.03*noise.noise((q*math.cos(a)*5,q*math.sin(a)*5,s))+.02*math.sin(q*30-a*2)*(q/.55)))
    for j in range(15):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    m=mesh('fill',v,f,fill); m.location=(x,y,0); m.scale=(s,)*3
def mehendi():
    bowl(-.28,0,1.05,mat('meh',(.055,.075,.012),.5,bump=(14,.25)))
    cone=mat('cone',(.55,.34,.10),.25,.7); 
    for x,y,a in ((.78,-.42,.5),(1.02,-.18,.8)):
        o=lathe('cone',[(.0005,-.62),(.012,-.62),(.12,.1),(.10,.17),(.03,.22),(.05,.3)],cone,28); o.location=(x,y,.13); o.rotation_euler=(PI/2+.1,0,a)
    pile(1.0,.55,.42,16,.30); pile(-1.25,.35,.35,12,.28); petals(46,(-1.7,1.7),(-1.2,.3)); diya(-1.15,-.55,0,1.3,7); diya(.3,-.95,0,1.1,6)
def haldi():
    bowl(0,0,1.15,mat('hal',(.85,.36,.012),.55,bump=(12,.25))); inst(MG[0],(.18,-.12,.62),(.5,.2,0),.26); inst(MG[2],(-.12,.05,.63),(.2,-.3,2),.22)
    pile(1.15,.35,.42,18,.30,mix=(.8,.95,.96)); pile(-1.2,.3,.42,16,.30,mix=(.8,.95,.96)); petals(60,(-1.8,1.8),(-1.3,.2),only=(1,1,1,2)); diya(-.95,-.62,0,1.2,7); diya(1.0,-.7,0,1.2,7)
def sangeet():
    skin=mat('skin',(.78,.62,.42),.6,bump=(20,.1)); wood=ramp(mat('wood',(.30,.05,.02),.25,Coat_Weight=.7),[(0,(.16,.015,.012)),(1,(.34,.04,.02))],sc=4); rope=mat('rope',(.85,.72,.48),.7)
    g=empty((0,.1,.56)); g.rotation_euler=(0,0,.42)
    def ad(o,rot=(0,PI/2,0)): o.parent=g; o.rotation_euler=rot
    ad(lathe('body',smoothprof([(.36,-.85),(.46,-.6),(.53,-.2),(.54,.1),(.50,.5),(.42,.85)],6),wood,64)); ad(lathe('s1',smoothprof([(.0005,-.875),(.34,-.875),(.395,-.86),(.40,-.80),(.37,-.78)],4),skin,64)); ad(lathe('s2',smoothprof([(.0005,.875),(.40,.875),(.455,.86),(.46,.80),(.43,.78)],4),skin,64)); ad(lathe('syahi',[(.0005,-.881),(.17,-.881),(.18,-.877)],mat('sy',(.01,.008,.01),.4),40))
    for r,z in ((.405,-.80),(.465,.80)): ad(lathe('rg',smoothprof([(r,z-.03),(r+.03,z),(r,z+.03)],4),gold,64))
    c=bpy.data.curves.new('rope','CURVE'); c.dimensions='3D'; c.bevel_depth=.012; sp=c.splines.new('POLY'); n=28; sp.points.add(n)
    def rad(x): return .55-.13*abs(x)**1.6 if x<0 else .55-.09*abs(x)**1.6
    P=[]
    for i in range(n+1): a=2*PI*i/n; e=-.78 if i%2 else .78; P.append((e,a))
    sp.points.add((n)*7-0)
    k=0
    for i in range(n):
        for j in range(8):
            t=j/8; x=P[i][0]*(1-t)+P[i+1][0]*t; a=P[i][1]*(1-t)+P[i+1][1]*t; q=rad(x)+.005; sp.points[k].co=(x,q*math.cos(a),q*math.sin(a),1); k+=1
    for j in range(k,len(sp.points)): sp.points[j].co=sp.points[k-1].co
    c.materials.append(rope); o=bpy.data.objects.new('rope',c); bpy.context.scene.collection.objects.link(o); o.parent=g
    pile(-1.25,-.25,.36,14,.28); pile(1.3,.4,.4,14,.28); petals(46,(-1.7,1.7),(-1.3,-.3)); diya(.75,-.95,0,1.2,7); diya(-.55,-1.05,0,1.1,6)
def pheras():
    o=lathe('kalash',smoothprof([(.0005,0),(.26,0),(.28,.03),(.20,.08),(.36,.18),(.50,.40),(.48,.62),(.30,.80),(.25,.88),(.33,.98),(.36,1.0),(.33,1.01),(.0005,.95)],6),brass,72)
    for z,r in ((.40,.505),(.62,.485)): 
        for k in range(44): a=2*PI*k/44; inst(BALL,(r*math.cos(a),r*math.sin(a),z),sc=.018)
    red=mat('red',(.55,.01,.02),.5); lathe('mauli',smoothprof([(.262,.82),(.285,.85),(.262,.89)],4),red,48)
    for k in range(9): a=2*PI*k/9; inst(LF,(.24*math.cos(a),.24*math.sin(a),.98),(.75,0,a-PI/2),.62)
    coco=ramp(mat('coco',(.30,.14,.06),.8,bump=(26,.6)),[(0,(.16,.07,.03)),(1,(.42,.22,.10))],sc=9); c=lathe('coco',smoothprof([(.0005,-.26),(.17,-.2),(.27,0),(.23,.2),(.09,.36),(.0005,.42)],6),coco,48); c.location=(0,0,1.22)
    pile(1.0,.25,.42,18,.30); pile(-1.0,.3,.42,18,.30); petals(56,(-1.7,1.7),(-1.3,0)); diya(-.75,-.7,0,1.3,8); diya(.8,-.75,0,1.3,8); diya(0,-1.0,0,1.1,6)
def varmala():
    # two garlands laid through each other on dark marble
    for cx,rot,sd in ((-.52,.25,1),(.52,-.25,2)):
        n=46
        for i in range(n):
            a=2*PI*i/n; x=cx+(.80+.05*math.cos(2*a))*math.cos(a)*1.0; y=.95*math.sin(a); z=.16+(.10*math.sin(a+(0 if sd==1 else PI)) if abs(x)<.35 else 0)
            d=MG[i%3] if i%4 else RB[i%2]; inst(d if sd==1 else (RO[i%2] if i%5 else MG[0]),(x,y,max(.13,z)),(R.uniform(-.4,.4),R.uniform(-.4,.4),R.random()*6),.21*R.uniform(.9,1.1))
        for i in range(60): a=R.random()*6.3; inst(JA[0],(cx+.8*math.cos(a)+R.uniform(-.1,.1),.95*math.sin(a)+R.uniform(-.1,.1),.10),(R.uniform(-.6,.6),R.uniform(-.6,.6),0),.13)
    petals(70,(-2.4,2.4),(-1.6,1.6)); 
@job
def garlands():
    start(); world((.03,.02,.03),1); plane(marb); varmala(); key((0,0,0),.9); diya(-1.75,-.8,0,1.1,3); diya(1.75,.8,0,1.1,3); top(0,0,2.75); render(O+'garlands.png',1200,760,96)
@job
def seal():
    start(); world((.05,.04,.05),1)
    lathe('plate',smoothprof([(.0005,.06),(.78,.06),(.84,.09),(.90,.16),(.98,.18),(1.0,.14),(1.0,.0)],6),brass,128); lathe('r',smoothprof([(.70,.06),(.72,.085),(.74,.06)],4),gold,128)
    for k in range(64): a=2*PI*k/64; inst(BALL,(.94*math.cos(a),.94*math.sin(a),.175),sc=.026)
    for k in range(28):
        a=2*PI*k/28; 
        inst(MG[k%3] if k%3 else RO[k%2],(1.08*math.cos(a),1.08*math.sin(a),.08),(R.uniform(-.3,.3),R.uniform(-.3,.3),R.random()*6),.17*R.uniform(.9,1.1)); inst(LF,(1.1*math.cos(a+.1),1.1*math.sin(a+.1),.02),(.1,0,a-PI/2+R.uniform(-.4,.4)),.26)
    light('AREA',(-2.4,2.6,3),150,(1,.8,.55),1,target=(0,0,0)); light('AREA',(2.5,-1.5,2.4),50,(1,.55,.4),1.6,target=(0,0,0)); light('AREA',(0,.6,5),36,(1,.9,.75),1.2,target=(0,0,0)); top(0,0,2.75); render(O+'seal.png',760,760,96,True)
@job
def lamps():
    # low over the polished floor: a row of lamps with the garden lights behind
    start(); world((.006,.007,.02),1); plane(marb); fa=mat('fa',(0,0,0),1); b=fa.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.46,.14,1); b.inputs['Emission Strength'].default_value=9; fb=spheremesh('fb',.035,fa,8,6)
    for i in range(9): diya((i-4)*.62+R.uniform(-.06,.06),R.uniform(-.2,.2)+.10*abs(i-4),0,1.35,8)
    for i in range(12): diya(R.uniform(-3.4,3.4),R.uniform(1.0,4.2),0,1.3,6)
    petals(170,(-2.6,2.6),(-2.6,1.4),sc=1.7); pile(-1.9,-.35,.4,20,.30); pile(1.9,-.3,.4,20,.30)
    for _ in range(240): inst(fb,(R.uniform(-7,7),R.uniform(7,13),R.uniform(.6,7.5)),sc=R.uniform(.6,1.3))
    light('AREA',(-3,-3,3),60,(1,.7,.45),1.5,target=(0,0,0)); light('AREA',(2,5,4),80,(.45,.55,1),2,target=(0,0,0)).visible_glossy=False
    cam((0,-5.6,1.15),(0,0,1.05),50,1.4,5.55); render(O+'lamps.png',1080,1200,110)
for n,b in (('mehendi',mehendi),('haldi',haldi),('sangeet',sangeet),('pheras',pheras)): still(n,b)
if __name__=='__main__':
    K=float(os.environ.get('K','1')); _r=render
    if K<1:
        def render(p,w,h,spp,alpha=False,exp=0): _r(p.replace('.png','_d.png'),int(w*K),int(h*K),24,alpha,exp)
    for n in sys.argv[1:]: J[n]()
