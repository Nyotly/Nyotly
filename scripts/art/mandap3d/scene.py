import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
def build(fast=False):
    s=reset(); world((.006,.007,.022),1); R.seed(7)
    mg=ramp(mat('marig',(1,.35,.02),.6,Sheen_Weight=.15),[(0,(.92,.16,.005)),(.5,(1,.30,.01)),(1,(1,.48,.03))],rnd=True)
    iv=mat('ivory',(.95,.88,.74),.5,Subsurface_Weight=0.0,Sheen_Weight=.2); bl=ramp(mat('blush',(.9,.5,.4),.5,Sheen_Weight=.3),[(0,(.62,.05,.07)),(1,(.80,.13,.10))],rnd=True)
    lf=ramp(mat('leaf',(.05,.13,.03),.38),[(0,(.02,.07,.018)),(1,(.08,.17,.04))],rnd=True)
    gold=mat('gold',(.86,.56,.22),.24,1,bump=(60,.05)); brass=mat('brass',(.80,.52,.20),.2,1,bump=(30,.06)); cream=mat('cream',(.80,.68,.50),.42,bump=(90,.08),Coat_Weight=.25)
    vel=mat('velvet',(.20,.006,.022),.75,Sheen_Weight=1.0,Sheen_Roughness=.35,bump=(220,.05)); vel.node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value=(1,.25,.25,1)
    marb=ramp(mat('marble',(.05,.03,.04),.13,Coat_Weight=.4),[(0,(.030,.014,.022)),(.47,(.045,.02,.03)),(.5,(.16,.10,.08)),(.53,(.045,.02,.03)),(1,(.02,.01,.018))],sc=1.3,detail=9)
    def em(n,c,e): m=mat(n,c,1); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=e; b.inputs['Base Color'].default_value=(0,0,0,1); return m
    fl=em('flame',(1,.50,.12),1)
    nt=fl.node_tree; bb=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); nt.links.new(sx.outputs['Z'],cr.inputs[0]); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.35,.10,.02,1); e[1].position=.75; e[1].color=(1,.16,.01,1); q=e.new(.16); q.color=(1,.62,.22,1); q=e.new(.42); q.color=(1,.42,.08,1); nt.links.new(cr.outputs[0],bb.inputs['Emission Color']); bb.inputs['Emission Strength'].default_value=5; fairy=em('fairy',(1,.46,.14),7)
    MG=[marigold(mg,i) for i in range(3)]; RO=[rose(iv,i) for i in range(2)]; RB=[rose(bl,i+5) for i in range(2)]; JA=[jasmine(iv,i) for i in range(2)]; LF=leaf(lf); FLM=flame(fl); BALL=spheremesh('ball',1,gold); BALL2=spheremesh('ball2',1,em('coal2',(1,.20,.02),4),6,4)
    # floor and steps
    mesh('floor',[(-14,-14,0),(14,-14,0),(14,14,0),(-14,14,0)],[(0,1,2,3)],marb,False)
    def box(x,y,z,a,b,c,m,bev=.02):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(a,b,c); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); k=o.modifiers.new('b','BEVEL'); k.width=bev; k.segments=3; bpy.ops.object.shade_smooth(); return o
    box(0,1.6,.09,3.9,4.4,.18,cream,.03); box(0,1.75,.27,3.5,4.1,.18,cream,.03); box(0,-.55,.12,3.92,.02,.03,gold,.004); box(0,-.255,.30,3.52,.02,.03,gold,.004)
    F=.36
    # pillars
    P=[(.30,0),(.30,.10),(.26,.12),(.27,.20),(.20,.28),(.23,.36),(.25,.42),(.17,.52),(.145,.56)]
    prof=[(*q,0) for q in smoothprof(P,4)]+[(.14,.58+.05*i,1) for i in range(0,38)]+[(.15,2.50,0),(.18,2.53,0),(.18,2.58,0),(.15,2.61,0),(.16,2.68,0),(.21,2.78,0),(.29,2.88,0),(.30,2.90,0),(.30,3.0,0),(.24,3.01,0)]
    pil=lathe('pillar',prof,cream,64,16,.12,link=False)
    ring=lambda r,z,h,x,y:(lathe('ring',smoothprof([(r,z),(r+.035,z+h*.5),(r,z+h)],4),gold,40).__setattr__('location',(x,y,F)))
    for x in (-1.36,1.36):
        for y in (0,2.4):
            inst(pil,(x,y,F))
            for r,z,h in ((.25,.10,.05),(.16,.53,.05),(.15,1.5,.06),(.15,2.46,.07),(.28,2.88,.07)): ring(r,z,h,x,y)
            if y==0:
                for k in range(26): a=2*PI*k/26; inst(BALL,(x+.155*math.cos(a),y+.155*math.sin(a),F+1.62),sc=.018)
    # cusped arch panel
    def arch(n=9,w=1.18,h=1.05,z0=0):
        pts=[]
        for k in range(n):
            a0=PI-PI*k/n;a1=PI-PI*(k+1)/n; A=Vector((w*math.cos(a0),h*math.sin(a0)**.9 if math.sin(a0)>0 else 0));B=Vector((w*math.cos(a1),h*max(0,math.sin(a1))**.9)); m=(A+B)/2; d=(B-A).length/2; nrm=Vector((m.x/w,m.y/h)); nrm=nrm.normalized() if nrm.length else Vector((0,1)); ax=(B-A).normalized()
            for j in range(10): t=PI*j/10; pts.append(m-ax*math.cos(t)*d+nrm*math.sin(t)*d*.75)
        pts.append(Vector((w,0))); return [(p.x,p.y+z0) for p in pts]
    AP=arch(); zt=1.72; Z=F+2.98
    for y,d in ((0,.16),(2.4,.12)):
        out=[]; n=len(AP)
        for i,(x,z) in enumerate(AP):
            t=i/(n-1); L=3.12/2; peri=t*(2*zt+2*L); 
            if peri<zt: q=(-L,peri)
            elif peri<zt+2*L: q=(-L+peri-zt,zt)
            else: q=(L,zt-(peri-zt-2*L))
            out.append(q)
        v=[];f=[]
        for yy in (-d/2,d/2):
            v+=[(a,y+yy,Z+b) for a,b in AP]; v+=[(a,y+yy,Z+b) for a,b in out]
        for i in range(n-1): f+=[(i,i+1,n+i+1,n+i),(2*n+i+1,2*n+i,3*n+i,3*n+i+1),(i+1,i,2*n+i,2*n+i+1),(n+i,n+i+1,3*n+i+1,3*n+i)]
        mesh('arch',v,f,cream,False)
        if y==0:
            c=bpy.data.curves.new('rim','CURVE'); c.dimensions='3D'; c.bevel_depth=.022; c.bevel_resolution=3; sp=c.splines.new('POLY'); sp.points.add(n-1)
            for i,(a,b) in enumerate(AP): sp.points[i].co=(a,-d/2-.005,Z+b,1)
            c.materials.append(gold); o=bpy.data.objects.new('rim',c); s.collection.objects.link(o)
    box(0,0,Z+zt+.05,3.34,.36,.10,gold,.02); box(0,0,Z+zt+.20,3.24,.30,.20,cream,.02); box(0,0,Z+zt+.34,3.42,.40,.08,gold,.02)
    # carved relief: a vine of buds and lotuses on the spandrels, lotus row on the frieze
    vp=petal(.16,.05,-.6,-.1,0,5,7,1)[0:2]; RP=mesh('rel',*vp,gold,link=False)
    def lotus(x,z,sc,y=-.095):
        for a in (-1.15,-.75,-.38,0,.38,.75,1.15): inst(RP,(x,y-.01*math.cos(a),z),(PI/2,0,0),sc).rotation_euler=(PI/2,a,0)
    for sgn in (-1,1):
        lotus(sgn*1.16,Z+1.18,1.7); 
        for k in range(26):
            t=k/25; a=t*7.2; q=.05+.30*t; x=sgn*(1.10+q*math.cos(a)*.8); z=Z+1.28+q*math.sin(a)
            if abs(x)<1.5 and z<Z+1.66 and (x/1.18)**2+((z-Z)/1.2)**2>1.12: inst(RP,(x,-.09,z),(PI/2,0,0),.6).rotation_euler=(PI/2,-sgn*(a+PI/2)*1,0); inst(BALL,(x,-.09,z),sc=.014)
        for k in range(5): lotus(sgn*(.28+k*.30),Z+1.50-.0*k,.85) if .28+k*.30<1.0 else None
    for k in range(13): lotus(-1.44+k*.24,Z+zt+.13,.8,-.165)
    # domes
    dome=lathe('dome',smoothprof([(.0005,1.02),(.02,.92),(.05,.86),(.03,.80),(.06,.74),(.18,.66),(.36,.52),(.46,.32),(.46,.14),(.40,.02),(.44,0)],5),gold,96,link=False)
    for w in dome.vertices:
        a=math.atan2(w.co.y,w.co.x); g=1-.075*abs(math.sin(a*8))**.7*min(1,max(0,(w.co.z-.03)*5)); w.co.x*=g; w.co.y*=g
    inst(dome,(0,0,Z+zt+.38),sc=1.5)
    for x in (-1.36,1.36): inst(dome,(x,0,Z+zt+.38),sc=.72)
    # velvet backdrop, pleated and tied
    v=[];f=[];nx=260;nz=46
    for j in range(nz+1):
        tz=j/nz
        for i in range(nx+1):
            u=i/nx*2-1; pl=.055*math.sin(u*46+.9*math.sin(tz*3+u*5))+.02*math.sin(u*101+tz*4); v.append((u*2.0,2.75+pl*(.35+.65*(1-tz))+.12*u*u,F+tz*4.6))
    for j in range(nz):
        for i in range(nx): a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1))
    mesh('drape',v,f,vel)
    # side curtains swept to the pillars
    for sgn in (-1,1):
        v=[];f=[];nx=90;nz=60
        for j in range(nz+1):
            t=j/nz; pinch=math.exp(-((t-.42)/.16)**2); wd=.62*(1-.72*pinch)+.05; cx=1.25*sgn+.02
            for i in range(nx+1):
                u=i/nx; x=cx-sgn*wd*u*(1 if t>.42 else .8); y=.30+(.045*(1-.4*pinch))*math.sin(u*34+t*2.5); v.append((x,y,F+t*3.55))
        for j in range(nz):
            for i in range(nx): a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1))
        mesh('swag',v,f,vel); inst(BALL,(1.25*sgn-.09*sgn,.2,F+3.55*.42),sc=(.17,.1,.05))
    # flowers along the arch and over the capitals
    def cluster(p,r,n,sc,front=-1):
        for _ in range(n):
            a=R.random()*2*PI; q=r*math.sqrt(R.random()); c=R.random(); d=MG[R.randrange(3)] if c<.42 else RO[R.randrange(2)] if c<.72 else RB[R.randrange(2)] if c<.9 else JA[0]
            inst(d,(p[0]+q*math.cos(a),p[1]+front*(.05+.10*(1-q/r)*R.random()),p[2]+q*math.sin(a)),(PI/2+R.uniform(-.55,.35),R.uniform(-.45,.45)+math.cos(a)*.35,R.random()*6),sc*R.uniform(.8,1.15),face=True)
        for _ in range(int(n*.7)):
            a=R.random()*2*PI; inst(LF,(p[0]+r*.8*math.cos(a),p[1]+front*.03,p[2]+r*.8*math.sin(a)),(R.uniform(-.4,.3),PI/2*0+R.uniform(-.3,.3),0),.26*R.uniform(.7,1.2)).rotation_euler=(PI/2+R.uniform(-.4,.4),a-PI/2 if False else R.uniform(-.4,.4),a-PI/2)
    path=[(1.36*math.cos(PI-PI*t/44)*1.0,Z+1.18*max(0,math.sin(PI*t/44))**.85+.10) for t in range(45)]
    for i,(x,z) in enumerate(path): cluster((x,-.10,z),.19+.05*math.sin(i*1.7),12 if not fast else 5,.15)
    for x in (-1.36,1.36): cluster((x,-.22,Z-.02),.36,30,.17); cluster((x*1.02,-.26,F+.2),.34,20,.16)
    # strings: marigold strands with jasmine between them
    def strand(x,y,z,n,sc,step,m=None,par=None,sway=0):
        for k in range(n):
            d=(MG[R.randrange(3)] if m is None else m[R.randrange(len(m))]); inst(d,(x+R.uniform(-.006,.006),y+R.uniform(-.006,.006),z-k*step),(R.uniform(-.25,.25)+(PI if k%2 else 0),R.uniform(-.25,.25),R.random()*6),sc*R.uniform(.92,1.06),par)
    for x in (-1.72,1.72): strand(x,-.12,Z+1.6,44,.115,.092); 
    for x in (-1.58,1.58): strand(x,-.16,Z+1.6,58,.05,.05,JA)
    for i in range(15):
        t=(i+1)/16; k=t*44; a=PI-PI*k/44; x=1.10*math.cos(a); z=Z+.98*math.sin(a)**.9-.05; n=5+int(6*abs(math.cos(a))**1.5); strand(x,-.02,z,n*2,.036,.036,JA); inst(MG[i%3],(x,-.02,z-n*2*.036-.02),(PI,0,R.random()*6),.07)
    # seat
    box(0,1.55,F+.17,1.75,.8,.34,gold,.04); 
    def cushion(x,y,z,a,b,c,m):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(a,b,c); bpy.ops.object.transform_apply(scale=True); k=o.modifiers.new('b','BEVEL'); k.width=c*.42; k.segments=6; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
    cushion(0,1.5,F+.42,1.66,.74,.2,vel)
    ivs=mat('silk',(.85,.70,.45),.38,Sheen_Weight=.5,bump=(140,.06))
    for x in (-.42,.42): cushion(x,1.82,F+.72,.62,.2,.46,ivs)
    for x in (-.86,.86):
        o=lathe('bol',smoothprof([(.0005,-.3),(.07,-.3),(.12,-.27),(.135,-.15),(.135,.15),(.12,.27),(.07,.3),(.0005,.3)],4),ivs,32); o.location=(x,1.45,F+.63); o.rotation_euler=(PI/2,0,0)
    # havan kund
    hk=lathe('kund',[(.16,0),(.20,.05),(.24,.16),(.33,.26),(.35,.28),(.33,.30),(.28,.26),(.0005,.2)],brass,4); hk.location=(0,.42,F); hk.rotation_euler=(0,0,PI/4)
    fire=[]
    coal=em('coal',(1,.22,.03),5)
    for i in range(40): inst(BALL2,(R.uniform(-.2,.2),.42+R.uniform(-.2,.2),F+.24+R.uniform(0,.04)),sc=R.uniform(.02,.045))
    light('POINT',(0,.42,F+.6),70,(1,.48,.16),.12)
    # diyas on the steps and floor
    dy=lathe('diya',smoothprof([(.0005,0),(.07,.0),(.075,.015),(.05,.03),(.08,.05),(.13,.09),(.15,.115),(.14,.12),(.09,.085),(.0005,.075)],3),brass,28,link=False)
    D=[]
    def diya(x,y,z,sc=1,e=5): inst(dy,(x,y,z),sc=sc); D.append((inst(FLM,(x,y-.03*sc,z+.095*sc),(0,0,0),.2*sc),light('POINT',(x,y-.03*sc,z+.2*sc),e*sc*sc,(1,.52,.2),.03)))
    for i in range(7): diya(-1.35+i*.45,-.40,.18,.8,4)
    for i in range(6): diya((-1 if i%2 else 1)*(1.0+.25*(i//2)),-1.0-.62*(i//2),0,1.05,6)
    # hanging brass lamps
    lamp=lathe('lamp',smoothprof([(.0005,-.30),(.02,-.28),(.035,-.22),(.02,-.18),(.05,-.13),(.17,-.04),(.20,.0),(.19,.01),(.10,-.04),(.02,-.05),(.012,.3),(.03,.34),(.012,.38),(.012,1.6)],4),brass,36,link=False)
    for x,z in ():
        inst(lamp,(x,.9,z))
        for k in range(5): a=2*PI*k/5+.3; inst(FLM,(x+.16*math.cos(a),.9+.16*math.sin(a),z-.01),sc=.13)
        light('POINT',(x,.86,z+.12),16,(1,.55,.22),.08)
    # petals on the floor
    pv,pf=petal2(.095,.05,.55,.22,.10,10,10,1,peak=.6,base=.3); PT=[mesh('pt%d'%i,pv,pf,m,link=False) for i,m in enumerate((bl,mg,iv))]
    for _ in range(250 if not fast else 160):
        y=R.uniform(-5.2,-.6); x=R.gauss(0,1.0+abs(y)*.12); inst(PT[R.choice((0,0,1,1,2))],(x,y,.012),(R.uniform(-.5,.5),R.uniform(-.5,.5),R.random()*6),R.uniform(.7,1.3))
    for _ in range(90): inst(PT[R.choice((0,1,2))],(R.uniform(-1.5,1.5),R.uniform(-.15,1.0),F+.012),(R.uniform(-.4,.4),R.uniform(-.4,.4),R.random()*6),R.uniform(.7,1.2))
    # fairy lights and garden far behind
    fb=spheremesh('fb',.03,fairy,8,6)
    for k in range(9):
        y=7+k*.9; z0=5.2+R.uniform(-1.6,2.6)
        for i in range(34): u=i/33*2-1; inst(fb,(u*9+R.uniform(-.1,.1),y,z0-.9*(1-(2*((u*2.5+k*.3)%1)-1)**2)),sc=R.uniform(.7,1.3))
    def bush(x,y,z,rx,rz,n,sc=.42):
        for _ in range(n):
            a=R.random()*2*PI; q=R.random()**.4; p=(x+rx*q*math.cos(a),y+R.uniform(-.7,.7)-.5*(1-q),z+rz*q*math.sin(a)); inst(LF,p,(R.uniform(-1,1.4),R.uniform(-.8,.8),R.random()*6),sc*R.uniform(.6,1.2))
    for sg in (-1,1):
        for x,y,z,rx,rz,n in ((2.9,3.4,.7,1.1,1.0,420),(4.6,4.2,1.1,1.5,1.5,620),(6.6,4.0,.9,1.6,1.3,520),(3.7,5.6,3.4,1.5,1.5,520),(6.2,6.0,3.9,2.0,1.9,700),(8.8,5.4,2.2,1.8,2.4,600)): bush(sg*x,y,z,rx,rz,n if not fast else n//2)
        for x in (2.9,5.0,7.4): light('POINT',(sg*x,2.3,.25),34,(1,.56,.24),.15)
        for _ in range(60): inst(fb,(sg*R.uniform(2.2,9),R.uniform(3,5),R.uniform(.4,5)),sc=R.uniform(.35,.6))
    for _ in range(160): inst(fb,(R.choice((-1,1))*R.uniform(2.2,9),R.uniform(5,12),R.uniform(.3,3.2)),sc=R.uniform(.5,1.2))
    # light: warm key from the front left, cool moon from behind, soft fill
    light('AREA',(-3.2,-5.5,5.2),240,(1,.68,.42),1.4,target=(0,0,2.6)); light('AREA',(3.6,-4.5,3.0),55,(1,.58,.40),2.2,target=(0,0,2.2)); light('AREA',(2.5,4.6,7.5),420,(.42,.52,1),2.4,target=(0,.5,3.6)); light('AREA',(0,1.2,F+3.6),26,(1,.55,.30),1.2,target=(0,2.7,2.0))
    light('AREA',(-1.5,-7,8.5),260,(1,.74,.5),3.0,target=(0,0,6.2))
    return dict(MG=MG,JA=JA,RO=RO,fire=fire,D=D,F=F,Z=Z,strand=strand,FLM=FLM)
if __name__=='__main__':
    q=sys.argv[1]; dr=q.startswith('draft'); build(dr)
    if 'wide' in q: cam((-1.1,-15.2,2.3),(-2.35,0,3.15),62,1.6,15.1); a=(960,540,32) if dr else (2000,1125,110)
    else: cam((0,-14.4,2.5),(0,0,3.12),62,1.6,14.2); a=(390,844,40) if dr else (1080,2338,110)
    render('/home/claude/r3d/out/m_%s.png'%q,*a)
