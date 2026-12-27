# Orchid Palace: a crystal chandelier with white orchids, rendered once in moonlight and once for every ring of lamps; the page adds the lights together
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
mode=sys.argv[1] if len(sys.argv)>1 else 'test'; O='/home/claude/r3d/chan/'
s=reset(); s.cycles.max_bounces=9; s.cycles.transmission_bounces=8; s.cycles.glossy_bounces=5; s.cycles.sample_clamp_indirect=4
sil=mat('silver',(.86,.88,.94),.13,1); gla=mat('glass',(.93,.96,1),.02,0,Transmission_Weight=1.,IOR=1.5); dro=mat('drop',(.95,.97,1),.01,0,Transmission_Weight=.92,IOR=1.62,Coat_Weight=1.); wax=mat('wax',(.95,.93,.88),.5); 
T=[]   # one flame material per ring
for i in range(3): m=mat('fl%d'%i,(1,.8,.5),.5,0); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.66,.32,1); b.inputs['Emission Strength'].default_value=0; T.append(m)
orch=mat('orchid',(.96,.94,.98),.42,Subsurface_Weight=.15,Sheen_Weight=.3); lip=mat('lip',(.46,.16,.62),.4); grn=mat('stem',(.16,.30,.12),.5)
def facet(name,r,h,seg=8,m=dro):   # an almond drop, cut
    p=[(.0005,-h),(r*.62,-h*.72),(r,-h*.34),(r*.72,0),(r*.30,h*.42),(.0005,h*.5)]; o=lathe(name,p,m,seg,link=False); o.polygons.foreach_set('use_smooth',[False]*len(o.polygons)); return o
D1=facet('d1',.062,.17); D2=facet('d2',.10,.28); BE=spheremesh('bead',.030,dro,8,6); BE.polygons.foreach_set('use_smooth',[False]*len(BE.polygons)); FL=[flame(m) for m in T]
cup=lathe('cup',smoothprof([(.02,-.05),(.09,-.03),(.16,.03),(.13,.05),(.05,.04),(.045,.06)],4),sil,20,link=False); can=lathe('can',[(.0005,.06),(.042,.06),(.040,.40),(.0005,.40)],wax,14,link=False)
def tube(P,r,m,seg=8):
    V=[];F=[];n=len(P)
    for i,p in enumerate(P):
        a=Vector(P[max(0,i-1)]); b=Vector(P[min(n-1,i+1)]); d=(b-a).normalized(); u=d.cross(Vector((0,0,1)) if abs(d.z)<.95 else Vector((1,0,0))).normalized(); w=d.cross(u); rr=r(i/(n-1)) if callable(r) else r
        for k in range(seg): t=2*PI*k/seg; V.append(tuple(Vector(p)+(u*math.cos(t)+w*math.sin(t))*rr))
    for i in range(n-1):
        for k in range(seg): a=i*seg+k; b=i*seg+(k+1)%seg; F.append((a,b,b+seg,a+seg))
    return mesh('tube',V,F,m)
def bez(a,b,c,d,n=18): return [tuple(Vector(a)*(1-t)**3+3*Vector(b)*t*(1-t)**2+3*Vector(c)*t*t*(1-t)+Vector(d)*t**3) for t in [i/(n-1) for i in range(n)]]
def swag(a,b,sag,n,end=None):
    a=Vector(a); b=Vector(b)
    for i in range(n+1):
        t=i/n; p=a.lerp(b,t); p.z-=sag*4*t*(1-t); inst(BE,p,(R.random(),R.random(),0),1)
    p=a.lerp(b,.5); p.z-=sag; inst(D1,(p.x,p.y,p.z-.10),(0,0,R.random()*3))
# the stem: glass balls and silver collars
prof=[(.0005,2.95),(.05,2.9),(.05,2.62),(.16,2.55),(.20,2.42),(.09,2.30),(.07,2.18),(.22,2.02),(.27,1.80),(.12,1.62),(.10,1.46),(.26,1.30),(.33,1.02),(.15,.80),(.12,.62),(.30,.44),(.38,.14),(.18,-.08),(.12,-.24),(.24,-.40),(.26,-.58),(.10,-.76),(.0005,-.80)]
lathe('stem',smoothprof(prof,5),gla,40); lathe('core',[(.0005,2.95),(.028,2.95),(.028,-.75),(.0005,-.75)],sil,10); lathe('chain',[(.0005,6),(.022,6),(.022,2.9),(.0005,2.9)],sil,8)
for z,r in((2.60,.12),(2.24,.11),(1.56,.14),(.72,.17),(-.16,.15),(-.70,.13)): lathe('col',smoothprof([(.02,z-.04),(r,z-.02),(r*1.12,z),(r,z+.02),(.02,z+.04)],3),sil,28)
o=inst(D2,(0,0,-1.12),(0,0,0),1.5)
RINGS=((2.10,.10,16,0),(1.46,1.02,10,1),(.86,1.92,6,2))
for (rad,z,n,k) in RINGS:
    P=[]
    for i in range(n):
        a=2*PI*(i+.5*(k%2))/n; c,sn=math.cos(a),math.sin(a); at=lambda r,h:(r*c,r*sn,h); end=at(rad,z+.30); P.append(end)
        tube(bez(at(.12,z+.24),at(rad*.42,z-.62),at(rad*1.02,z-.52),end),lambda t:.034-.010*t,gla); inst(cup,end); inst(can,end); inst(FL[k],(end[0],end[1],end[2]+.40),(0,0,a),.40); swag((end[0],end[1],end[2]-.03),(end[0]*.98,end[1]*.98,end[2]-.03),0,1); inst(D2,at(rad,z+.02),(0,0,a),.8)
        light('POINT',at(rad,z+.86),0,(1,.72,.42),.05).name=f'L{k}'
    for i in range(n): a,b=P[i],P[(i+1)%n]; swag((a[0],a[1],a[2]-.02),(b[0],b[1],b[2]-.02),.26 if k==0 else .24,11)
    # strings from the collar above down to the ring: the tent of light
    for i in range(n*2):
        a=2*PI*i/(n*2); c,sn=math.cos(a),math.sin(a); top=(.13*c,.13*sn,z+1.05); bot=(rad*.97*c,rad*.97*sn,z+.22)
        for q in range(1,15): t=q/15; p=Vector(top).lerp(Vector(bot),t); p.z-=.34*4*t*(1-t)*.8; inst(BE,p,(R.random(),0,R.random()),.62+.2*(q%3==0))
for k,(z,r) in enumerate(((-.35,.0),(.75,.0),(1.75,.0))):
    for a in range(5): light('POINT',(.62*math.cos(a*1.257),.62*math.sin(a*1.257),z),0,(1,.80,.55),.12).name=f'L{k}'
# a basket of drops underneath
for j in range(6):
    r=1.02-j*.17; z=-.22-j*.13; m=max(5,int(r*22))
    for i in range(m): a=2*PI*(i+.5*(j%2))/m; inst(D1,(r*math.cos(a),r*math.sin(a),z),(0,0,a),1.05)
# white orchids climbing the stem
def orchid(p,rot,sc):
    e=empty(p); e.rotation_euler=rot; e.scale=(sc,)*3
    for (ang,l,w) in((PI/2,.50,.21),(PI/2+2.15,.48,.20),(PI/2-2.15,.48,.20)): v,f=petal2(l,w,.12,-.10,.10,9,9,R.random(),.55,.25); o=mesh('sep',v,f,orch); o.parent=e; o.rotation_euler=(0,0,ang-PI/2); o.location=(0,0,-.02)
    for sg in(-1,1): v,f=petal2(.50,.34,.10,-.12,.16,11,9,R.random(),.58,.18); o=mesh('pet',v,f,orch); o.parent=e; o.rotation_euler=(.06,0,-sg*1.32); o.location=(0,0,.02)
    v,f=petal2(.26,.13,.9,.55,.3,7,7,R.random(),.5,.4); o=mesh('lip',v,f,lip); o.parent=e; o.rotation_euler=(.25,0,PI); o.location=(0,0,.05); o=inst(spheremesh('col',.045,orch),(0,.01,.09)); o.parent=e
for k,(th,z,r) in enumerate([(t*.92-2.6,-.05+t*.33,.52-.02*t) for t in range(8)]): 
    p=(r*math.cos(th),r*math.sin(th),z); orchid(p,(1.25+R.uniform(-.2,.2),0,th+PI/2),.62+R.uniform(-.06,.08))
for th in(-1.95,-1.18,-.75,-2.4): orchid((.42*math.cos(th),.42*math.sin(th),2.62+R.uniform(-.1,.14)),(1.2,0,th+PI/2),.6)
world((.10,.17,.42),.12); keys=[light('AREA',(-5,-5,5),260,(.62,.76,1),3.4,target=(0,0,.8)),light('AREA',(5.5,2,3),340,(.42,.56,1),2.6,target=(0,0,.8)),light('AREA',(0,-6,-3),50,(.7,.8,1),4,target=(0,0,.6))]
cam((0,-12.5,-1.15),(0,0,1.18),62)
def go(name,on,spp,w,h):
    for i,m in enumerate(T): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=60 if i in on else 0
    for o in bpy.data.objects:
        if o.name[0]=='L' and o.type=='LIGHT': o.data.energy=46 if int(o.name[1]) in on else 0
    base=not on or len(on)==3 and name.endswith('all')
    for k,e in zip(keys,(260,340,50)): k.data.energy=e if base else 0
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.12 if base else 0
    render(O+name+'.png',w,h,spp,alpha=not on)
if mode=='test': go('t-all',(0,1,2),40,360,480)
else:
    for n,on in(('base',()),('l0',(0,)),('l1',(1,)),('l2',(2,))):
        if not os.path.exists(O+n+'.png'): go(n,on,110,1200,1600)
