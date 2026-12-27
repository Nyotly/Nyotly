# Marble & Rose: a Mughal garden from above. A star pool covered with rose petals, the channel that leaves it, and the petals one by one
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
mode=sys.argv[1]; O='/home/claude/r3d/bagh/'
def tx(m,path,sc=(1,1,1),rot=0):
    n=m.node_tree; t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path,check_existing=True); g=n.nodes.new('ShaderNodeTexCoord'); p=n.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value=sc; p.inputs['Rotation'].default_value=(0,0,rot); n.links.new(g.outputs['Object'],p.inputs[0]); n.links.new(p.outputs[0],t.inputs[0]); n.links.new(t.outputs[0],n.nodes['Principled BSDF'].inputs['Base Color']); return m
s=reset(); s.cycles.transparent_max_bounces=8
rosem=mat('rose',(.72,.10,.20),.42,Subsurface_Weight=.12,Sheen_Weight=.5); ramp(rosem,[(0,(.50,.03,.09)),(.4,(.78,.12,.22)),(.75,(.90,.36,.40)),(1,(.95,.66,.62))],rnd=True)
def sun(p=1): 
    world((.70,.72,.86),.50); q=light('SUN',(0,0,5),4.2*p,(1,.84,.62)); q.data.angle=.03; q.rotation_euler=(-.62,.72,0); return q
def one_petal(seed,m,fold):
    'a rose petal: broad and round above, narrowing to its foot, cupped, with its upper lip rolled back'
    r=random.Random(seed*13+5); nr,na=16,64; V=[(0,.52,0)]; F=[]; ph=r.random()*6; wd=.50+r.uniform(-.05,.06); cup=r.uniform(.20,.42); roll=r.uniform(.10,.30); lean=r.uniform(-.12,.12)
    for i in range(1,nr+1):
        q=i/nr
        for j in range(na):
            t=2*PI*j/na; c,sn=math.cos(t),math.sin(t); y=.52+q*sn*(.44 if sn>0 else .52)*(1+.035*math.sin(3*t+ph)*q-.07*q*max(0,1-abs(c)*4)*(1 if sn>0 else 0)); k=1-(max(0,-sn)**1.35)*.55*q; x=q*c*wd*k*(1+.03*math.sin(5*t+ph)*q); up=max(0,sn)**.7*max(0,q-.62)/.38
            V.append((x+lean*(y-.5)**2,y,cup*q*q*(.35+.65*c*c)+.10*q*q*max(0,-sn)-roll*up*up+.018*math.sin(6*t+ph)*q**3))
    for j in range(na): F.append((0,1+j,1+(j+1)%na))
    for i in range(nr-1):
        for j in range(na): a=1+i*na; F.append((a+j,a+na+j,a+na+(j+1)%na,a+(j+1)%na))
    o=mesh('p%d'%seed,V,F,m,link=False); return o
if mode=='petals':
    sun(.9); light('AREA',(-3,2,4),90,(1,.95,.9),3,target=(0,0,0)); c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=1.5; o=bpy.data.objects.new('c',c); o.location=(0,.5,6); s.collection.objects.link(o); s.camera=o
    for i in range(8):
        cols=[(.70,.05,.14),(.86,.22,.30),(.93,.48,.50),(.62,.03,.10),(.95,.70,.66),(.80,.14,.24),(.90,.34,.38),(.96,.86,.80)][i]; m=mat('q%d'%i,cols,.42,Subsurface_Weight=.15,Sheen_Weight=.5); d=one_petal(i,m,0); a=inst(d,(0,0,0),(.10*(i%3-1),.12*(i%2),0)); render(f'{O}petal{i}.png',260,260,70,alpha=True,exp=-.45); bpy.data.objects.remove(a,do_unlink=True)
else:
    marb=tx(mat('field',(1,1,1),.22,Coat_Weight=.35),O+'field.png',(.17,.17,1)); plain=mat('marble',(.93,.915,.885),.25,Coat_Weight=.3); ramp(plain,[(0,(.80,.79,.77)),(.45,(.93,.92,.89)),(1,(.97,.96,.94))],1.3)
    water=mat('water',(.010,.085,.080),.03,0,Coat_Weight=1.,bump=(2.2,.05)); grass=mat('grass',(.10,.22,.05),.8,bump=(60,1.)); ramp(grass,[(0,(.03,.09,.02)),(.45,(.09,.19,.04)),(1,(.24,.34,.09))],34,detail=9); hedge=mat('hedge',(.03,.11,.04),.6); ramp(hedge,[(0,(.015,.07,.02)),(1,(.10,.24,.07))],rnd=True)
    def ring(P,w,z,h,m,bev=.03):   # a kerb along a closed outline
        n=len(P); c=Vector((sum(p[0] for p in P)/n,sum(p[1] for p in P)/n)); out=[]
        for i in range(n):
            a=Vector(P[i-1]);b=Vector(P[i]);d=Vector(P[(i+1)%n]); e1=(b-a).normalized();e2=(d-b).normalized(); n1=Vector((e1.y,-e1.x));n2=Vector((e2.y,-e2.x)); q=(n1+n2).normalized(); out.append(b+q*w/max(.35,q.dot(n1)))
        V=[(p[0],p[1],z+h) for p in P]+[(p.x,p.y,z+h) for p in out]+[(p[0],p[1],z-.6) for p in P]+[(p.x,p.y,z-.05) for p in out]; F=[]
        for i in range(n): j=(i+1)%n; F+=[(i,j,n+j,n+i),(2*n+i,2*n+j,j,i),(n+i,n+j,3*n+j,3*n+i)]
        o=mesh('kerb',V,F,m,smooth=False); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'; return o
    def poly(P,z,m): return mesh('poly',[(p[0],p[1],z) for p in P],[tuple(range(len(P)))],m,False)
    star=[((2.45 if i%2==0 else 1.88)*math.cos(PI*i/8+PI/2),(2.45 if i%2==0 else 1.88)*math.sin(PI*i/8+PI/2)) for i in range(16)]
    lf=mat('leafm',(.05,.17,.05),.45); ramp(lf,[(0,(.02,.09,.03)),(1,(.16,.32,.09))],rnd=True); LV=leaf(lf,.30,.085); RS=[rose(rosem,i) for i in range(4)]
    def bed(x0,x1,y0,y1,den=9,ros=2.6):
        n=int((x1-x0)*(y1-y0)*den*6)
        for i in range(n): inst(LV,(R.uniform(x0,x1),R.uniform(y0,y1),R.uniform(.05,.26)),(R.uniform(-.7,.7),R.uniform(-.7,.7),R.uniform(0,6.3)),R.uniform(.7,1.25))
        for i in range(int((x1-x0)*(y1-y0)*ros)): inst(R.choice(RS),(R.uniform(x0+.08,x1-.08),R.uniform(y0+.08,y1-.08),R.uniform(.24,.36)),(R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(0,6.3)),R.uniform(.30,.46))
    sun()
    kind=sys.argv[2]; spp=int(sys.argv[3]); sc=float(sys.argv[4]) if len(sys.argv)>4 else 1
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o
    if kind[0]=='s':   # the pool
        poly([(-9,-7),(9,-7),(9,7),(-9,7)],0,marb); 
        # the pool is sunk: water below the pavement, seen through a dark well
        mesh('well',[(p[0]*.999,p[1]*.999,.012) for p in star],[tuple(range(16))],water,False); ring(star,.26,0,.16,plain); ring([(p[0]*1.18,p[1]*1.18) for p in star],.05,0,.02,mat('emer',(.02,.16,.11),.15,Coat_Weight=.6),.005)
        for sg in(-1,1):
            bed(-9,9,sg*4.6-.9 if sg>0 else -5.6,sg*4.6+1 if sg>0 else -3.7,8); bed(3.95 if sg>0 else -5.9,5.9 if sg>0 else -3.95,-3.4,3.4,8)
        for (x,y) in((3.62,3.38),(-3.62,3.38),(3.62,-3.38),(-3.62,-3.38)): 
            lathe('urn',smoothprof([(.0005,.5),(.20,.5),(.30,.52),(.33,.44),(.24,.2),(.16,.06),(.24,0)],5),plain,40).location=(x,y,0)
            for k in range(26): inst(LV,(x+R.uniform(-.2,.2),y+R.uniform(-.2,.2),R.uniform(.5,.7)),(R.uniform(-.8,.8),R.uniform(-.8,.8),R.uniform(0,6.3)),1.1)
            for k in range(7): inst(R.choice(RS),(x+R.uniform(-.22,.22),y+R.uniform(-.22,.22),.72),(R.uniform(-.3,.3),R.uniform(-.3,.3),R.random()*6),.46)
        c.lens=60; o.location=(0,-.0,17.6 if kind=='sp' else 13.5); c.sensor_fit='VERTICAL'; c.sensor_height=36; w,h=(900,1600) if kind=='sp' else (1600,900)
    else:   # one length of the garden; it repeats from top to bottom
        L=12.; W=6.75; poly([(-9,-9),(9,-9),(9,9),(-9,9)],-.02,grass)
        poly([(-1.05,-9),(1.05,-9),(1.05,9),(-1.05,9)],.01,tx(mat('b',(1,1,1),.22,Coat_Weight=.35),O+'field.png',(.7,.7,1)))
        for sg in(-1,1): box=mesh('k',[(sg*.42,-9,.10),(sg*.54,-9,.10),(sg*.54,9,.10),(sg*.42,9,.10),(sg*.42,-9,-.2),(sg*.54,-9,-.0),(sg*.54,9,-.0),(sg*.42,9,-.2)],[(0,1,2,3),(0,3,7,4),(1,5,6,2)],plain,False)
        poly([(-.44,-9),(.44,-9),(.44,9),(-.44,9)],.018,water); st=R.getstate()
        for sg in(-1,1):
            for q in(-1,0,1):   # the same bed again above and below, so the picture joins itself
                R.setstate(st) if sg<0 else R.seed(77); y=q*L
                bed(*sorted((sg*1.22,sg*2.05)),y-6,y+6,7,2.4)
                for k in range(3): cy=y-4+k*4; [inst(LV,(sg*2.75+R.gauss(0,.24),cy+R.gauss(0,.24),R.uniform(.1,1.5)),(R.uniform(-1.2,1.2),R.uniform(-1.2,1.2),R.uniform(0,6.3)),.95) for z in range(420)]
        c.type='ORTHO'; c.ortho_scale=L; o.location=(0,0,14); c.sensor_fit='VERTICAL'; w,h=900,1600
    render(f'{O}{kind}{"" if sc==1 else "-t"}.png',int(w*sc),int(h*sc),spp,exp=.55)
