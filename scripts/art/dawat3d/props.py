# The things on the page: tandoor, naan, spice box, glass pot in layers, jar, pistachio, sherbet, plate
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; spp=int(sys.argv[2]); sc=float(sys.argv[3]) if len(sys.argv)>3 else 1; O='/home/claude/r3d/dawat/'
s=reset(); T='' if sc==1 else '-t'
bra=mat('brass',(.80,.55,.22),.22,1); ste=mat('steel',(.80,.80,.82),.20,1); whi=mat('china',(.93,.91,.86),.16,Coat_Weight=.6); gl=mat('glass',(1,1,1),.015,0,Transmission_Weight=1.,IOR=1.33)
nanm=mat('naan',(.8,.6,.35),.75,bump=(7,.4)); ramp(nanm,[(.30,(.16,.06,.02)),(.37,(.56,.28,.10)),(.46,(.82,.58,.30)),(.8,(.90,.73,.46))],sc=6.5)
def clear(m):
    n=m.node_tree; o=n.nodes['Material Output']; lp=n.nodes.new('ShaderNodeLightPath'); tr=n.nodes.new('ShaderNodeBsdfTransparent'); mx=n.nodes.new('ShaderNodeMixShader'); n.links.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); n.links.new(n.nodes['Principled BSDF'].outputs[0],mx.inputs[1]); n.links.new(tr.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o.inputs['Surface'])
clear(gl); s.cycles.film_transparent_glass=True; s.cycles.transparent_max_bounces=16; s.cycles.max_bounces=10; s.cycles.transmission_bounces=10
def top(z=9,l=60): cam((0,-.001,z),(0,0,0),l)
def lights(warm=1): world((.9,.85,.8),.35*warm); light('AREA',(-4,4,6),700,(1,.86,.68),2.4,target=(0,0,0)); light('AREA',(5,-3,5),220,(1,.92,.86),4,target=(0,0,0))
def naan(i,big=1):
    v,f=[],[]; nu=72; nr=16
    for q in range(nr):
        for j in range(nu):
            t=2*PI*j/nu; rr=q/(nr-1); w=1+.05*math.sin(3*t+i)+.03*math.sin(7*t+i*2); ed=min(1,(1-rr)*5); x=rr*w*(.80*math.cos(t)+.07*math.cos(2*t)); y=rr*w*.62*math.sin(t)*(1-.14*math.cos(t)); n_=noise.noise(Vector((x*4+i*5,y*4,1.3)))
            v.append((x*big,y*big,(.07*ed**.6+max(0,n_)*.07*ed)*big))
    for q in range(nr-1): f+=[(q*nu+j,q*nu+(j+1)%nu,(q+1)*nu+(j+1)%nu,(q+1)*nu+j) for j in range(nu)]
    return mesh('nn',v,f,nanm)
def grains(m,shape,n,R0,h,z=0,cx=0,cy=0,e=1):
    for i in range(n): r=R0*math.sqrt(R.random()); a=R.random()*2*PI; inst(shape,(cx+r*math.cos(a),cy+r*math.sin(a)*e,z+h*(1-(r/R0)**2)+R.uniform(0,.03)),(R.random()*6,R.random()*6,R.random()*6),R.uniform(.8,1.2))
def rmat(name,cols,rough=.5): m=mat(name,cols[0],rough); return ramp(m,[(i/(len(cols)-1),c) for i,c in enumerate(cols)],rnd=True)
def rod(m,r,l): return lathe('rod',smoothprof([(.0005,-l),(r*.8,-l*.85),(r,0),(r*.8,l*.85),(.0005,l)],3),m,10,link=False)
if k=='naan': lights(); o=naan(1,1.25); o.location=(-.12,0,0); top(9,150); render(f'{O}naan{T}.png',int(1000*sc),int(700*sc),spp,alpha=True)
if k=='plate': lights(); lathe('p',smoothprof([(.0005,.05),(.95,.05),(1.08,.10),(1.42,.22),(1.50,.25),(1.51,.23),(1.40,.17),(1.05,.02),(.0005,.0)],6),whi,96); lathe('r',[(1.485+.022*math.cos(a),.248+.022*math.sin(a)) for a in[2*PI*i/10 for i in range(11)]],bra,96); lathe('r2',[(1.02+.012*math.cos(a),.075+.012*math.sin(a)) for a in[2*PI*i/8 for i in range(9)]],bra,96); top(9,95); render(f'{O}plate{T}.png',int(700*sc),int(700*sc),spp,alpha=True)
if k=='pista':
    lights(); sh=mat('shell',(.80,.66,.44),.5,bump=(14,.2)); ke=mat('ker',(.36,.50,.14),.5,bump=(16,.3)); prof=smoothprof([(.0005,-.50),(.22,-.40),(.32,-.05),(.26,.30),(.0005,.52)],7)
    v=lathe('k',[(r*.84,z*.93) for r,z in prof],ke,28); v.rotation_euler=(PI/2,0,.5)
    for sg in(0,1):
        n=len(prof); vv=[];ff=[]
        for j in range(19): a=PI*j/18; vv+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
        for j in range(18): ff+=[(j*n+i,(j+1)*n+i,(j+1)*n+i+1,j*n+i+1) for i in range(n-1)]
        o=mesh('s',vv,ff,sh); o.modifiers.new('t','SOLIDIFY').thickness=.045; e=empty((0,0,0)); e.rotation_euler=(PI/2,0,.5); o.parent=e; o.rotation_euler=(0,(.24 if sg else -.24),PI*sg-PI/2); o.location=((-.07 if sg else .07),0,0)
    top(9,260); render(f'{O}pista{T}.png',int(220*sc),int(220*sc),spp,alpha=True)
if k=='dabba':
    lights(.8); lathe('box',smoothprof([(.0005,.02),(2.40,.02),(2.48,.08),(2.50,.75),(2.56,.80),(2.60,.76),(2.56,0),(.0005,-.02)],5),ste,128)
    cols=[('haldi',[(.86,.46,.02),(.95,.58,.05)],0),('mirch',[(.60,.05,.01),(.75,.10,.02)],0),('dhania',[(.42,.30,.12),(.55,.42,.20)],0),('jeera',[(.30,.18,.07),(.42,.28,.12)],1),('laung',[(.13,.05,.025),(.20,.08,.04)],2),('elaichi',[(.42,.50,.18),(.56,.62,.28)],3),('kesar',[(.70,.10,.01),(.85,.24,.02)],4)]
    for i,(n,c,ty) in enumerate(cols):
        a=PI/2-PI/3*(i-1); x,y=(0,0) if i==0 else (1.58*math.cos(a),1.58*math.sin(a)); q=lathe('kt',smoothprof([(.0005,.06),(.55,.06),(.70,.22),(.735,.62),(.765,.66),(.785,.62),(.75,.20),(.58,.02),(.0005,.02)],5),ste,64); q.location=(x,y,0)
        if ty==0:
            m=mat(n,c[0],.95,bump=(40,.5)); ramp(m,[(.35,c[0]),(.65,c[1])],sc=5); v,f=[],[]
            for q_ in range(26):
                for j in range(64): r=.72*q_/25; t=2*PI*j/64; X,Y=r*math.cos(t),r*math.sin(t); v.append((x+X,y+Y,.42+.20*(1-(r/.72)**2)+.045*noise.noise(Vector((X*5+i,Y*5,i)))+.02*noise.noise(Vector((X*17,Y*17,i)))))
            for q_ in range(25): f+=[(q_*64+j,q_*64+(j+1)%64,(q_+1)*64+(j+1)%64,(q_+1)*64+j) for j in range(64)]
            mesh(n,v,f,m)
        else:
            m=rmat(n,c); lathe('bed',[(.0005,.50),(.70,.40)],mat(n+'b',c[0],.9),32).location=(x,y,0)
            shp={1:lambda:rod(m,.018,.075),2:lambda:lathe('lg',smoothprof([(.0005,-.10),(.018,-.09),(.022,.02),(.050,.05),(.055,.08),(.03,.11),(.0005,.12)],3),m,10,link=False),3:lambda:rod(m,.055,.115),4:lambda:rod(m,.008,.13)}[ty]()
            grains(m,shp,{1:1500,2:520,3:300,4:1500}[ty],.68,.17,.42,x,y)
    top(12,72); render(f'{O}dabba{T}.png',int(1100*sc),int(1100*sc),spp,alpha=True)
if k=='tandoor':
    cl=mat('clay',(.40,.20,.11),.95,bump=(5,.6)); ramp(cl,[(.3,(.22,.10,.055)),(.7,(.50,.27,.15))],sc=2.2); world((.20,.12,.14),.4); light('AREA',(-5,3,6),260,(1,.78,.55),3,target=(0,0,0))
    lathe('t',smoothprof([(.9,-5.2),(2.2,-4.6),(2.35,-2.6),(1.95,-.7),(1.78,-.12),(1.85,.10),(2.10,.18),(2.36,.08),(2.44,-.2),(2.46,-.5)],8),cl,128); em=mat('coal',(.05,.02,.01),.8); b=em.node_tree.nodes['Principled BSDF']; n=em.node_tree; t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=2.4; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.46; r.color_ramp.elements[0].color=(0,0,0,1); r.color_ramp.elements[1].position=.70; r.color_ramp.elements[1].color=(1,.16,.012,1); n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.7
    cs=spheremesh('c',.21,em,9,7)
    for i in range(620): r_=2.25*math.sqrt(R.random()); a=R.random()*2*PI; inst(cs,(r_*math.cos(a),r_*math.sin(a),-4.75+R.random()*.35),(R.random()*6,R.random()*6,0),(R.uniform(.7,1.3),R.uniform(.7,1.2),R.uniform(.6,1)))
    light('POINT',(0,0,-3.0),260,(1,.36,.10),.6); g=mesh('ground',[(-12,-12,-.5),(12,-12,-.5),(12,12,-.5),(-12,12,-.5)],[(0,1,2,3)],cl,False); g.modifiers  # cut the hole
    bpy.data.objects.remove(g); lathe('gr',[(2.44,-.48),(3.2,-.50),(9,-.5)],cl,96); top(12,82); render(f'{O}tandoor{T}.png',int(1100*sc),int(1100*sc),spp)
if k.startswith('pot'):
    L=int(k[3]); world((.55,.42,.40),.6); light('AREA',(-4,-5,6),520,(1,.84,.62),2.2,target=(0,0,1.2)); light('AREA',(4,-3,3),180,(1,.72,.55),2.5,target=(0,0,1)); light('AREA',(0,5,4),260,(1,.8,.7),3,target=(0,0,1.4)); lathe('pot',smoothprof([(.0005,.0),(1.35,.0),(1.58,.16),(1.62,1.2),(1.62,2.9),(1.70,2.98),(1.72,3.02),(1.66,3.04),(1.57,2.94),(1.565,1.2),(1.53,.22),(1.32,.07),(.0005,.07)],4),gl,96)
    rc=rmat('rice',[(1,.90,.70),(1,.95,.80),(1,.92,.74)]); sa=rmat('saf',[(.95,.58,.08),(.93,.40,.03),(.96,.88,.70)]); me=mat('meat',(.3,.11,.04),.35,bump=(9,.4)); ma=mat('masala',(.42,.12,.03),.35,bump=(12,.6)); ramp(ma,[(.3,(.26,.07,.02)),(.7,(.62,.24,.05))],sc=4); hb=rmat('hb',[(.08,.24,.04),(.20,.42,.09)]); on=rmat('on',[(.36,.13,.03),(.55,.25,.06)])
    P=lambda m:mesh('g',[(x*.026,y*.026,z*.10) for x,y,z in[(-.6,-.6,-1),(.6,-.6,-1),(.6,.6,-1),(-.6,.6,-1),(-.6,-.6,1),(.6,-.6,1),(.6,.6,1),(-.6,.6,1)]],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,True,False)
    def lump(m_):
        d=spheremesh('m',.15,m_,22,14)
        for v in d.vertices: q=v.co.normalized(); v.co=v.co*(1+.55*noise.noise(q*1.6)+.22*noise.noise(q*5))
        return d
    def layer(z0,z1,core,shp,n,rs=1): 
        lathe('core',[(.0005,z0),(1.45,z0),(1.45,z1-.05),(.0005,z1+.02)],core,48)
        for i in range(n):
            if R.random()<.72: a=R.uniform(PI*.93,PI*2.07); r=1.485-R.random()*.05-(.13 if shp.name.startswith('m') else 0); z=R.uniform(z0+.04,z1-.02)
            else: a=R.random()*2*PI; r=1.5*math.sqrt(R.random()); z=z1+R.uniform(-.02,.05)
            inst(shp,(r*math.cos(a),r*math.sin(a),z),(R.random()*6,R.random()*6,R.random()*6),R.uniform(.8,1.2)*rs)
    if L>0: layer(.10,.80,ma,lump(ma),95); [inst(P(sa),(1.47*math.cos(a),1.47*math.sin(a),R.uniform(.12,.8)),(R.random()*6,)*3,.8) for a in[R.uniform(PI,2*PI) for i in range(40)]]
    if L>1: layer(.80,1.45,rc.copy() if 0 else rc,P(rc),4200)
    if L>2: layer(1.45,1.80,mat('hc',(.05,.12,.02),.8),leaf(hb,.17,.07),420); lo=mesh('ol',[(math.cos(a)*r,math.sin(a)*r*.5,.012*math.sin(a*3)) for a in[i*.4 for i in range(12)] for r in(.09,.12)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(11)],on,True,False); [inst(lo,(1.49*math.cos(a),1.49*math.sin(a),R.uniform(1.48,1.86)),(R.random()*6,R.random()*6,0),1.2) for a in[R.uniform(PI*.95,PI*2.05) for i in range(230)]]
    if L>3: layer(1.80,2.50,rc,P(sa),4600)
    cam((0,-11.5,3.6),(0,0,1.50),82); render(f'{O}pot{L}{T}.png',int(900*sc),int(860*sc),spp,alpha=True)
if k=='jar':
    world((.55,.42,.40),.5); light('AREA',(-4,-5,6),420,(1,.84,.62),2.2,target=(0,0,1.2)); light('AREA',(4,3,3),220,(1,.72,.55),2.5,target=(0,0,1)); lathe('j',smoothprof([(.0005,.0),(1.4,.0),(1.62,.18),(1.66,1.2),(1.66,3.4),(1.40,3.9),(1.36,4.1),(1.44,4.16),(1.30,4.16),(1.30,3.9),(1.61,3.36),(1.61,1.2),(1.57,.24),(1.36,.08),(.0005,.08)],4),gl,96); cam((0,-13,3.0),(0,0,2.08),82); render(f'{O}jar{T}.png',int(840*sc),int(1000*sc),spp,alpha=True)
if k[:3]=='sip':
    c={'0':None,'1':(.80,.10,.26),'2':(.94,.48,.06)}[k[3]]; world((.55,.42,.40),.6); light('AREA',(-3,-4,5),300,(1,.86,.68),1.6,target=(0,0,1)); light('AREA',(3,3,3),200,(1,.8,.7),2,target=(0,0,1)); light('AREA',(2.6,-4,-.6),170,(1,.8,.7),2,target=(0,0,.8)); lathe('g',smoothprof([(.0005,.0),(.52,.0),(.58,.06),(.66,1.0),(.76,2.30),(.735,2.32),(.71,2.30),(.61,1.0),(.53,.16),(.0005,.14)],5),gl,72); lathe('b',[(.752+.016*math.cos(a),2.30+.016*math.sin(a)) for a in[2*PI*i/8 for i in range(9)]],bra,72)
    if c: m=mat('s',c,.05,0,Transmission_Weight=.35,IOR=1.33,Subsurface_Weight=.9,Subsurface_Radius=(.6,.2,.2)); lathe('l',[(.0005,.145),(.525,.165),(.60,1.0),(.682,1.98),(.0005,1.98)],m,72); pt=mat('pt',(.75,.14,.28),.5); [mesh('pp',[(x+q*.028*math.cos(t),y+q*.02*math.sin(t),1.995+.004*q) for q in(0,1,2,3) for t in[2*PI*j/10 for j in range(10)]],[(q*10+j,q*10+(j+1)%10,(q+1)*10+(j+1)%10,(q+1)*10+j) for q in range(3) for j in range(10)],pt) for x,y in[(R.uniform(-.4,.4),R.uniform(-.4,.4)) for i in range(9)]]
    cam((0,-10,3.4),(0,0,1.12),110); render(f'{O}{k}{T}.png',int(520*sc),int(840*sc),spp,alpha=True)
