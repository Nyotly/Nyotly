# Royal Burgundy: a suite of rooms by candlelight. The camera walks forward through the doorways.
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
L=7.0; T=.5; ENDS=6; HW=1.12; SP=2.55; AH=1.05
def pic(m,path,sx,sz,rough=(.75,.30),cols=((.13,.004,.016),(.30,.016,.045))):
    "wall cloth: velvet motif on satin, mapped by object space"
    n=m.node_tree; b=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeCombineXYZ'); sp=n.nodes.new('ShaderNodeSeparateXYZ'); ad=n.nodes.new('ShaderNodeMath'); n.links.new(tc.outputs['Object'],sp.inputs[0]); n.links.new(sp.outputs['X'],ad.inputs[0]); n.links.new(sp.outputs['Y'],ad.inputs[1])
    a=n.nodes.new('ShaderNodeMath'); a.operation='DIVIDE'; a.inputs[1].default_value=sx; c=n.nodes.new('ShaderNodeMath'); c.operation='DIVIDE'; c.inputs[1].default_value=sz; n.links.new(ad.outputs[0],a.inputs[0]); n.links.new(sp.outputs['Z'],c.inputs[0]); n.links.new(a.outputs[0],mp.inputs[0]); n.links.new(c.outputs[0],mp.inputs[1])
    t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); t.image.colorspace_settings.name='Non-Color'; n.links.new(mp.outputs[0],t.inputs[0])
    r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*cols[1],1); r.color_ramp.elements[1].color=(*cols[0],1); n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color'])
    q=n.nodes.new('ShaderNodeMapRange'); q.inputs[3].default_value=rough[1]; q.inputs[4].default_value=rough[0]; n.links.new(t.outputs[0],q.inputs[0]); n.links.new(q.outputs[0],b.inputs['Roughness'])
    bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.01; n.links.new(t.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal']); return m
def build(fast=False):
    s=reset(); world((.012,.008,.02),1); R.seed(3); out={}
    gold=mat('gold',(.83,.54,.20),.26,1,bump=(50,.06)); leafg=mat('gold2',(.95,.66,.28),.34,1); cream=mat('cream',(.72,.60,.44),.45,bump=(80,.05),Coat_Weight=.2); deep=mat('deep',(.055,.006,.014),.42,Coat_Weight=.35,bump=(30,.03))
    wall=pic(mat('damask',(.2,.01,.03),.5,Sheen_Weight=.55,Sheen_Roughness=.4),'/home/claude/r3d/ball/damask.png',1.25,1.875)
    def cloth(name,dark,lite,sheen=(1,.6,.5)):
        m=pic(mat(name,dark,.5,Sheen_Weight=.55,Sheen_Roughness=.4),'/home/claude/r3d/ball/damask.png',1.25,1.875,cols=(dark,lite)); m.node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value=(*sheen,1); return m
    def velvet(name,c,t): m=mat(name,c,.72,Sheen_Weight=1.0,Sheen_Roughness=.33,bump=(240,.05)); m.node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value=(*t,1); return m
    wall=cloth('w0',(.090,.003,.024),(.215,.011,.060)); plum=cloth('w1',(.075,.010,.085),(.17,.035,.17),(.9,.6,1)); champ=cloth('w2',(.34,.20,.075),(.56,.38,.18),(1,.9,.7)); night=cloth('w4',(.012,.020,.085),(.035,.055,.17),(.6,.7,1))
    vel=velvet('v0',(.165,.004,.040),(1,.30,.42)); vplum=velvet('v1',(.16,.02,.18),(.9,.5,1)); vnight=velvet('v4',(.02,.035,.16),(.5,.6,1))
    CL=[wall,wall,plum,champ,wall,night]; VL=[vel,vel,vplum,vel,vel,vnight]
    wax=mat('wax',(.93,.82,.62),.45,Subsurface_Weight=.0); crys=mat('crystal',(1,.95,.86),.05,0,Coat_Weight=1.0,Transmission_Weight=.55,IOR=1.45); crys.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.72,.42,1); crys.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.5
    fl=mat('flame',(0,0,0),1); b=fl.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.52,.15,1); b.inputs['Emission Strength'].default_value=11
    red=ramp(mat('rose',(.3,.01,.03),.55,Sheen_Weight=.4),[(0,(.22,.004,.014)),(1,(.50,.02,.045))],rnd=True); bl=ramp(mat('blush',(.8,.4,.35),.5,Sheen_Weight=.3),[(0,(.78,.34,.30)),(1,(.92,.62,.50))],rnd=True); iv=mat('ivo',(.93,.84,.70),.5,Sheen_Weight=.2); lf=ramp(mat('leaf',(.03,.08,.02),.42),[(0,(.015,.045,.012)),(1,(.05,.11,.03))],rnd=True)
    # floor: marble squares set on the diagonal, polished
    fm=mat('floor',(.5,.4,.3),.09,Coat_Weight=.6,Coat_Roughness=.04); n=fm.node_tree; bb=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); mp=n.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,PI/4); ck=n.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value=1.55; n.links.new(tc.outputs['Object'],mp.inputs[0]); n.links.new(mp.outputs[0],ck.inputs[0])
    nz=n.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=10; nz.inputs['Distortion'].default_value=1.6; n.links.new(tc.outputs['Object'],nz.inputs[0])
    def rp(cols):
        r=n.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
        for i,(p,c) in enumerate(cols): q=e[i] if i<2 else e.new(p); q.position=p; q.color=(*c,1)
        n.links.new(nz.outputs[0],r.inputs[0]); return r
    A=rp([(0,(.05,.006,.012)),(.488,(.075,.008,.018)),(.5,(.17,.045,.04)),(.512,(.07,.008,.016)),(1,(.04,.004,.010))]); B=rp([(0,(.60,.50,.38)),(.485,(.66,.56,.43)),(.5,(.40,.27,.18)),(.515,(.64,.54,.41)),(1,(.52,.42,.31))]); n.links.new(A.outputs[0],ck.inputs[1]); n.links.new(B.outputs[0],ck.inputs[2]); n.links.new(ck.outputs[0],bb.inputs['Base Color'])
    def box(x,y,z,a,b,c,m,bev=.015):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(a,b,c); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
        if bev: k=o.modifiers.new('b','BEVEL'); k.width=bev; k.segments=2
        return o
    def tube(pts,r,m,close=False,fr=None):
        c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; sp=c.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=close
        for i,p in enumerate(pts): sp.points[i].co=(*p,1)
        c.materials.append(m); o=bpy.data.objects.new('t',c); s.collection.objects.link(o); return o
    BALL=spheremesh('ball',1,gold); CB=spheremesh('cb',1,crys,8,6); FLM=flame(fl); RO=[rose(red,i) for i in range(3)]; RB=[rose(bl,i+5) for i in range(2)]; RI=[rose(iv,8)]; LF=leaf(lf)
    ends=ENDS; ln=L*ends
    mesh('floor',[(-6,-6,0),(6,-6,0),(6,ln+3.2,0),(-6,ln+3.2,0)],[(0,1,2,3)],fm,False)
    def arch(hw,sp,ah,k=28): return [(-hw,0)]+[(-hw,sp*i/4) for i in range(1,4)]+[(hw*math.cos(PI-PI*i/k),sp+ah*math.sin(PI*i/k)) for i in range(k+1)]+[(hw,sp*i/4) for i in (3,2,1)]+[(hw,0)]
    ar=arch(HW,SP,AH)
    def doorwall(y,W,H,m,m2):
        "a wall across with an arched way through"
        v=[];f=[];n=len(ar); P=[]
        for i,(x,z) in enumerate(ar):
            if z<=0: P.append((math.copysign(W,x),0))
            elif abs(x)>=HW-.001 and z<SP: P.append((math.copysign(W,x),H*z/SP*.55))
            else:
                a=math.atan2((z-SP)/AH,x/HW); t=1-a/PI; per=2*(H-.55*H)+2*W; q=t*per
                P.append((-W,.55*H+q) if q<.45*H else (-W+q-.45*H,H) if q<.45*H+2*W else (W,H-(q-.45*H-2*W)))
        for yy in (y-T/2,y+T/2): v+=[(x,yy,z) for x,z in ar]+[(x,yy,z) for x,z in P]
        for i in range(n-1): f+=[(n+i,n+i+1,i+1,i),(2*n+i,2*n+i+1,3*n+i+1,3*n+i),(i,i+1,2*n+i+1,2*n+i)]
        o=mesh('dw',v,f,m,False); o.data.materials.append(m2); o.data.materials.append(cream)
        for k,p in enumerate(o.data.polygons): p.material_index=(0,1,2)[k%3]
    def rim(y,off,r,m,z0=0): tube([(x*(1+off/HW),y,max(z0,z+(off if z>=SP else 0))) for x,z in ar],r,m)
    def drape(y,sgn,vel,front=-1):
        "one velvet curtain, gathered at the rail and tied to the side"
        v=[];f=[];nx=120;nz=70; HH=SP+AH+.35
        for j in range(nz+1):
            t=j/nz; pin=math.exp(-((t-.36)/.15)**2); w=1.30*(1-.70*pin)*(.80 if t<.36 else .80+.42*((t-.36)/.64)**1.3); x0=HW+.42
            for i in range(nx+1):
                u=i/nx; x=sgn*(x0-w*u+(.10*pin)); fold=.075*(1-.45*pin)*math.sin(u*44+1.2*math.sin(t*3+u*2))+.022*math.sin(u*97+t*5); v.append((x,y+front*(.27+fold*(.8+.4*u)),.03+t*HH))
        for j in range(nz):
            for i in range(nx): a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1))
        mesh('dr',v,f,vel); z=.03+.36*HH; xx=sgn*(HW+.42-.22)
        tube([(xx+.26*math.cos(a)*1.0,y+front*(.27+.14*math.sin(a)),z+.03*math.cos(a*1+1)) for a in [2*PI*k/20 for k in range(20)]],.026,leafg,True)
        for k in range(14): inst(BALL,(xx-sgn*.18+R.uniform(-.03,.03),y+front*.46,z-.10-.022*k),sc=(.018+.0025*k,)*3)
    def candle(p,h,r=.035,e=3,lit=True):
        o=lathe('c',[(r*1.0,0),(r,h),(r*.75,h+.004),(.0005,h-.004)],wax,14); o.location=p; inst(FLM,(p[0],p[1],p[2]+h+.006),sc=.15)
        if lit: light('POINT',(p[0],p[1],p[2]+h+.09),e,(1,.55,.23),.035)
    hold=lathe('hold',smoothprof([(.0005,0),(.19,0),(.2,.03),(.10,.07),(.04,.14),(.055,.22),(.03,.30),(.026,1.05),(.05,1.10),(.03,1.16),(.026,1.42),(.06,1.48),(.09,1.52),(.0005,1.52)],4),gold,28,link=False)
    cup=lathe('cup',smoothprof([(.0005,-.05),(.03,-.03),(.055,.0),(.06,.02),(.05,.025),(.0005,.02)],3),gold,20,link=False); cs=lathe('cs',[(.021,0),(.021,.2),(.016,.204),(.0005,.2)],wax,12,link=False)
    def stand(x,y,e=16,k=1.0):
        inst(hold,(x,y,0),sc=k); z=1.52*k
        for a in range(5):
            q=2*PI*a/5+.4; r=.26*k; tube([(x,y,z-.12),(x+r*.55*math.cos(q),y+r*.55*math.sin(q),z-.20),(x+r*math.cos(q),y+r*math.sin(q),z-.02)],.011,gold); inst(cup,(x+r*math.cos(q),y+r*math.sin(q),z)); inst(cs,(x+r*math.cos(q),y+r*math.sin(q),z+.02)); inst(FLM,(x+r*math.cos(q),y+r*math.sin(q),z+.225),sc=.125)
        inst(cup,(x,y,z+.02)); inst(cs,(x,y,z+.04),sc=(1,1,1.5)); inst(FLM,(x,y,z+.345),sc=.14); light('POINT',(x,y,z+.42),e,(1,.55,.24),.14)
    urn=lathe('urn',smoothprof([(.0005,0),(.17,0),(.18,.04),(.08,.10),(.06,.18),(.17,.30),(.27,.46),(.29,.60),(.24,.70),(.30,.76),(.28,.77),(.0005,.70)],5),gold,40,flute=0,link=False)
    def bouquet(x,y,z,r,n,mix=(.5,.3,.2)):
        for _ in range(int(n*1.3)):
            a=R.random()*2*PI; e=R.uniform(-.2,1.3); inst(LF,(x+r*.7*math.cos(a)*math.cos(e),y+r*.7*math.sin(a)*math.cos(e),z+r*.7*math.sin(e)),(R.uniform(.2,1.2),0,a-PI/2),.38*r*R.uniform(1.4,2.4))
        for k in range(n):
            h=1-(k+.5)/n*1.28; a=k*2.39996; q=math.sqrt(max(0,1-h*h)); d=Vector((q*math.cos(a),q*math.sin(a),h)); c=R.random(); m=RO[k%3] if c<mix[0] else RB[k%2] if c<mix[0]+mix[1] else RI[0]
            o=inst(m,Vector((x,y,z))+d*r*R.uniform(.88,1.06),(0,0,0),r*.36*R.uniform(.85,1.15)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y')@Matrix.Rotation(R.random()*6,4,'Z').to_quaternion()
    def chand(x,y,z,k=1.0,arms=10,e=60):
        "a crystal chandelier: two tiers of candles, swags of drops"
        st=lathe('st',smoothprof([(.0005,-.55),(.05,-.5),(.09,-.42),(.04,-.34),(.03,-.25),(.13,-.12),(.16,0),(.10,.12),(.04,.2),(.07,.32),(.03,.42),(.05,.62),(.10,.70),(.04,.78),(.018,.85),(.018,3.2)],4),gold,28); st.location=(x,y,z); st.scale=(k,)*3
        for tier,(ra,h,nn) in enumerate(((.78,0,arms),(.44,.46,arms//2+1))):
            pts=[]
            for a in range(nn):
                q=2*PI*a/nn+tier*.3; c,si=math.cos(q),math.sin(q); f=lambda r,zz:(x+k*r*c,y+k*r*si,z+k*(h+zz)); tube([f(.08,.05),f(ra*.35,-.14),f(ra*.7,-.17),f(ra*.95,-.08),f(ra,.02)],.014*k,gold); p=f(ra,.04); pts.append((q,p)); inst(cup,p,sc=k*1.1); inst(cs,(p[0],p[1],p[2]+.02*k),sc=k); inst(FLM,(p[0],p[1],p[2]+.23*k),sc=.13*k)
                for j in range(5): inst(CB,(p[0],p[1],p[2]-k*(.07+.045*j)),sc=k*(.018 if j<4 else .030))
            for a in range(nn):
                q0,q1=pts[a][0],pts[a][0]+2*PI/nn
                for j in range(1,12): t=j/12; q=q0+(q1-q0)*t; sag=.20*4*t*(1-t); inst(CB,(x+k*ra*math.cos(q),y+k*ra*math.sin(q),z+k*(h+.02-sag)),sc=k*.0155)
                for j in range(1,14): t=j/14; r=ra*(1-t)+.09*t; inst(CB,(x+k*r*math.cos(q0),y+k*r*math.sin(q0),z+k*(h+.03+(.40)*t**1.7-.10*math.sin(PI*t))),sc=k*.014)
        for j in range(3): light('POINT',(x+.5*k*math.cos(2.1*j),y+.5*k*math.sin(2.1*j),z+.32*k),e/3,(1,.60,.29),.22*k)
    def panel(x,y0,y1,z0,z1,r=.022):
        sg=1 if x<0 else -1; p=[(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)]; tube(p,r,gold,True); q=.10; tube([(x,y0+q,z0+q),(x,y1-q,z0+q),(x,y1-q,z1-q),(x,y0+q,z1-q)],r*.45,leafg,True)
    def room(i,W,H,wall):
        y0=i*L+T/2; y1=(i+1)*L-T/2
        for sg in (-1,1):
            x=sg*W; mesh('w',[(x,y0,.0),(x,y1,.0),(x,y1,H),(x,y0,H)],[(0,1,2,3)],wall,False)
            box(x-sg*.05,(y0+y1)/2,.55,.10,y1-y0,1.10,deep,.01); box(x-sg*.09,(y0+y1)/2,1.11,.14,y1-y0,.07,gold,.02); box(x-sg*.09,(y0+y1)/2,.09,.16,y1-y0,.18,deep,.02); box(x-sg*.10,(y0+y1)/2,.19,.12,y1-y0,.03,gold,.01)
            for k in range(3): a=y0+.35+k*(y1-y0-.4)/3; b=a+(y1-y0-.4)/3-.3; panel(x-sg*.012,a,b,1.38,H-.75); panel(x-sg*.105,a,b,.34,.95,.013)
            box(x-sg*.16,(y0+y1)/2,H-.12,.32,y1-y0,.24,cream,.05); box(x-sg*.10,(y0+y1)/2,H-.33,.20,y1-y0,.10,gold,.03)
            for k in range(int((y1-y0)/.22)): box(x-sg*.26,y0+.1+k*.22,H-.27,.10,.10,.09,gold,.01)
        mesh('ceil',[(-W,y0,H),(W,y0,H),(W,y1,H),(-W,y1,H)],[(0,1,2,3)],deep,False)
        for k in range(1,3): box(0,y0+k*(y1-y0)/3,H-.06,2*W,.14,.12,gold,.03)
    WS=[(3.1,5.4),(3.1,5.4),(3.1,5.4),(4.6,6.6),(3.4,5.4),(3.3,5.4)]
    for i,(W,H) in enumerate(WS): room(i,W,H,CL[i])
    for i in range(1,ends+1):
        W=max(WS[i-1][0],WS[min(i,ends-1)][0]); H=max(WS[i-1][1],WS[min(i,ends-1)][1]); y=i*L; doorwall(y,W,H,CL[i-1],CL[min(i,ends-1)]); V=VL[i-1]
        for sd in (-1,1):
            yy=y+sd*T/2; rim(yy+sd*.02,.05,.055,gold); rim(yy+sd*.02,.16,.03,leafg); rim(yy+sd*.012,.105,.035,deep)
        yy=y-T/2
        for x in (-1,1):
            WW=WS[i-1][0]; a=(HW+.5+WW)/2; box(x*a,yy-.05,.55,WW-HW-.5+.3,.10,1.10,deep,.01); box(x*a,yy-.09,1.11,WW-HW-.5+.3,.14,.07,gold,.02)
            drape(yy,x,V) if i>1 else None
        WW,HH=WS[i-1]; box(0,yy-.16,HH-.12,2*WW,.32,.24,cream,.05); box(0,yy-.10,HH-.33,2*WW,.20,.10,gold,.03)
        for k in range(int(2*WW/.22)): box(-WW+.11+k*.22,yy-.26,HH-.27,.10,.10,.09,gold,.01)
        # pelmet of swagged velvet and a rose crown on the keystone
        tube([(x,yy-.36,SP+AH+.40) for x in (-1.75,1.75)],.04,gold)
        for x in (-1.75,1.75): inst(BALL,(x,yy-.36,SP+AH+.40),sc=.075)
        for k in range(3):
            v=[];f=[];nx=40;nz=14; x0=-1.7+k*1.133
            for j in range(nz+1):
                for q in range(nx+1): u=q/nx; t=j/nz; d=.36*4*u*(1-u); v.append((x0+1.133*u,yy-.44-.05*math.sin(t*12+u*2)-.05*t,SP+AH+.40-t*(.10+d)))
            for j in range(nz):
                for q in range(nx): a=j*(nx+1)+q; f.append((a,a+1,a+nx+2,a+nx+1))
            mesh('sw',v,f,V)
        for k in range(26 if not fast else 12):
            u=R.gauss(0,.34); inst([RO[k%3],RB[k%2],RI[0]][R.choice((0,0,1,2))],(u,yy-.58-R.random()*.06,SP+AH+.36-.25*abs(u)+R.uniform(-.09,.09)),(PI/2+R.uniform(-.4,.4),R.uniform(-.4,.4),R.random()*6),.13*R.uniform(.8,1.15),face=True)
        for k in range(20): a=R.uniform(-1,1); inst(LF,(a*.65,yy-.54,SP+AH+.34-.2*abs(a)),(PI/2+R.uniform(-.4,.4),0,R.uniform(-1,1)-math.copysign(1.4,a)),.26)
    # things in the rooms
    def flank(y,x=1.95,k=1.0):
        for sg in (-1,1): inst(urn,(sg*x,y,0),sc=k); bouquet(sg*x,y,.98*k,.42*k,54 if not fast else 24)
    LG=[]
    def frame(sg,W,y,z,w,h,m):
        "a gilded mirror or picture on the side wall"
        x=sg*(W-.05); box(x,y,z,.04,w,h,m,0); 
        for q,rr in ((0,.055),(.07,.03),(-.06,.02)): tube([(x-sg*.05,y-w/2-q,z-h/2-q),(x-sg*.05,y+w/2+q,z-h/2-q),(x-sg*.05,y+w/2+q,z+h/2+q),(x-sg*.05,y-w/2-q,z+h/2+q)],rr,gold,True)
        for k in range(9): inst(RO[k%3],(x-sg*.12,y+(k-4)*.09,z+h/2+.10-.012*(k-4)**2),(0,-sg*PI/2,k),.10)
    mir=mat('mirror',(.95,.9,.85),.03,1)
    def table(sg,x,y0,y1):
        box(sg*x,(y0+y1)/2,.76,.86,y1-y0,.04,iv,.01); v=[];f=[];nx=150;nz=10; P=[]
        per=[(-.43,y0),(.43,y0),(.43,y1),(-.43,y1)]
        for k in range(4):
            (ax,ay),(bx,by)=per[k],per[(k+1)%4]; m=70 if k%2 else 16
            for j in range(m): t=j/m; P.append((ax+(bx-ax)*t,ay+(by-ay)*t,(0,-1) if k==0 else (1,0) if k==1 else (0,1) if k==2 else (-1,0)))
        n=len(P)
        for j in range(nz+1):
            z=.78*(1-j/nz)
            for k,(px,py,nn) in enumerate(P): d=(.02+.05*j/nz)*(1+math.sin(k*1.35)); v.append((sg*x+px+nn[0]*d,py+nn[1]*d,z))
        for j in range(nz):
            for k in range(n): f.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
        mesh('cloth',v,f,VL[4])
        c=y0+.5
        while c<y1-.3:
            inst(urn,(sg*x,c,.78),sc=.30); bouquet(sg*x,c,1.10,.20,30); 
            for dy in (-.30,.30): candle((sg*x+R.uniform(-.1,.1),c+dy,.78),R.uniform(.16,.34),.022,1.6,True)
            for px in (-.27,.27):
                pl=lathe('pl',[(.0005,.012),(.09,.012),(.13,.022),(.13,.016),(.08,.0),(.0005,0)],gold,28); pl.location=(sg*x+px,c+.02,.785); gl=lathe('gl',[(.0005,0),(.032,.002),(.004,.01),(.004,.09),(.03,.12),(.034,.19),(.032,.19),(.028,.125),(.0005,.10)],crys,16); gl.location=(sg*x+px*.55,c+.16,.785)
            c+=1.0
    def sofa(sg,W,y):
        x=sg*(W-.55); 
        for (dx,dy,z,a,b,c,m) in ((0,0,.42,.62,1.7,.22,VL[2]),(sg*.30,0,.78,.16,1.7,.62,VL[2]),(0,-.84,.60,.62,.14,.36,VL[2]),(0,.84,.60,.62,.14,.36,VL[2]),(0,0,.27,.66,1.86,.09,gold)): o=box(x+dx,y+dy,z,a,b,c,m,min(a,b,c)*.4); o.modifiers['b'].segments=5
        for dx in (-.26,.26):
            for dy in (-.85,.85): box(x+dx,y+dy,.12,.06,.06,.24,gold,.02)
    for i in range(ends):
        W,H=WS[i]; y=i*L; n0=len(bpy.data.lights)
        if i==4:
            for sg in (-1,1): table(sg,2.35,y+1.2,y+L-1.2)
        else:
            for sg in (-1,1): stand(sg*(W-.75),y+1.6,20); stand(sg*(W-.75),y+4.9,20)
        if i in (0,1,5): [frame(sg,W,y+3.3,2.75,1.3,1.9,mir) for sg in (-1,1)]
        if i==2: [(frame(sg,W,y+3.3,2.95,1.5,1.7,mir),sofa(sg,W,y+3.3)) for sg in (-1,1)]
        flank(y+L-1.05,2.0 if i!=3 else 2.2)
        if i==3:
            chand(0,y+3.5,3.95,1.6,12,230); chand(-2.9,y+4.9,4.1,.9,8,70); chand(2.9,y+4.9,4.1,.9,8,70)
        else: chand(0,y+3.4,3.6,1.05,10,150 if i!=5 else 90)
        if i!=4:
            for k in range(7):
                for sg in (-1,1): candle((sg*(1.42+.10*math.sin(k*3+i)),y+1.0+k*.72,0),R.choice((.14,.2,.28)),.045,1.1,k%2==0)
        light('AREA',(0,y+3.4,H-.5),34 if i!=3 else 90,(1,.72,.52),2.6,target=(0,y+3.5,0)); light('AREA',(0,y+.6,2.2),16,(1,.62,.42),1.8,target=(0,y+7,2.0))
    # the great doors, hung in the first wall
    y=L-T/2-.02; DR=[]
    for sg in (-1,1):
        e=empty((sg*(HW+.02),y,0)); DR.append((sg,e)); half=[(0,0)]+[(0,z) for z in (.8,1.6,SP)]+[(HW-HW*math.cos(PI/2*k/14),SP+AH*math.sin(PI/2*k/14)) for k in range(1,15)]+[(HW,0)]
        half=[(-sg*min(px,HW-.006),pz) for px,pz in half]; n=len(half); v=[(px,-.04,pz) for px,pz in half]+[(px,.04,pz) for px,pz in half]; f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]
        lac=bpy.data.materials.get('lac') or cloth('lac',(.066,.002,.017),(.145,.008,.040)); o=mesh('door',v,f,lac,False); o.parent=e
        def pn(z0,z1,top=False,q=.13):
            p=[(q,z0),(HW-q*.8,z0),(HW-q*.8,z1)]; p+= [(q,z1)] if not top else [(HW-(HW-q)*math.cos(a)*1.0 if False else q+(HW-q*1.8)*(1-math.sin(a)),z1-(AH-.12)+(AH-.12)*math.cos(a)) if False else (HW-(HW-q)*math.cos(PI/2*(1-k/12)),SP+(AH-.17)*math.sin(PI/2*(1-k/12))) for k,a in ((k,0) for k in range(13))]
            if top: p=[(q,z0),(HW-q*.8,z0)]+[(min(a,HW-q*.8),b) for a,b in p[3:]]
            for off,rr in ((0,.026),(.07,.012)):
                cx=sum(a for a,_ in p)/len(p); cz=sum(b for _,b in p)/len(p); pts=[(-sg*(a+(cx-a)*off*1.3),-.055,b+(cz-b)*off*.7) for a,b in p]; t=tube(pts,rr,gold,True); t.parent=e
        pn(.22,.95); pn(1.12,2.05); pn(2.22,0,True)
        t=tube([(-sg*(HW-.02),-.05,z) for z in (.02,1,2,3,SP+AH-.05)],.022,gold); t.parent=e
        for z in (.585,1.585): 
            o=inst(RO[0],(-sg*.60,-.075,z),(PI/2,0,0),.0001); 
        ro=lathe('ros',smoothprof([(.0005,.05),(.05,.045),(.07,.02),(.13,.03),(.16,.01),(.16,0)],4),gold,48,12,.0); ro.parent=e; ro.location=(-sg*.60,-.05,1.585); ro.rotation_euler=(PI/2,0,0)
        rg=tube([(.10*math.cos(2*PI*k/24),0,.10*math.sin(2*PI*k/24)) for k in range(24)],.016,leafg,True); rg.parent=e; rg.location=(-sg*(HW-.24),-.11,1.42); b=inst(BALL,(-sg*(HW-.24),-.075,1.52),sc=.04,parent=e)
    out['doors']=DR
    pv,pf=petal2(.075,.045,.55,.22,.10,8,8,1,peak=.6,base=.3); PT=[mesh('pt%d'%i,pv,pf,m,link=False) for i,m in enumerate((red,bl))]
    for _ in range(700 if not fast else 250):
        y=R.uniform(-2,ln-.5); inst(PT[R.choice((0,0,0,1))],(R.gauss(0,.75),y,.012),(R.uniform(-.5,.5),R.uniform(-.5,.5),R.random()*6),R.uniform(.7,1.3))
    # beyond the last door: a terrace, the moon, the city's lamps
    y=ln+T/2
    for k in range(13): x=-3+k*.5; o=lathe('bal',smoothprof([(.06,0),(.06,.05),(.035,.1),(.075,.28),(.04,.5),(.055,.6),(.055,.65)],4),cream,16); o.location=(x,y+2.6,.12)
    box(0,y+2.6,.06,7,.28,.12,cream); box(0,y+2.6,.82,7,.32,.12,cream)
    out.update(ln=ln); light('AREA',(2,y+6,7),260,(.45,.55,1),4,target=(0,y,1))
    sk=mat('sky',(0,0,0),1); n=sk.node_tree; t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('/home/claude/r3d/ball/lake.png'); n.links.new(t.outputs[0],n.nodes['Principled BSDF'].inputs['Emission Color']); n.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.62; n.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
    o=mesh('sky',[(-33.25,y+26,-13.44),(33.25,y+26,-13.44),(33.25,y+26,34.06),(-33.25,y+26,34.06)],[(0,1,2,3)],sk,False); uv=o.data.uv_layers.new(); [setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; o.visible_shadow=False
    for x in (-2.75,2.75): inst(urn,(x,y+1.9,0),sc=1.0); bouquet(x*.98,y+1.9,.98,.42,50)
    for k in range(5): 
        for sg in (-1,1): candle((sg*(1.35+.22*k),y+1.1+.2*k,0),R.choice((.16,.24,.32)),.05,1.6)
    return out
def doors(o,t):
    for sg,e in o['doors']: e.rotation_euler=(0,0,-sg*math.radians(98)*t)
def shot(y,w,h,path,spp,wide=False,exp=.55):
    for o in [o for o in bpy.data.objects if o.type=='CAMERA']: bpy.data.objects.remove(o)
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=o.location.y<y-8 or o.location.y>y+24
    z,look,lens=(1.55,2.05,36) if wide else (1.6,1.95,21); cam((0,y,z),(0,y+6,look),lens); render(path,w,h,spp,exp=exp)
def frames():
    F=[(3.0,k/7) for k in range(8)]; y=3.0
    while y<41.9: y+=.6; F.append((round(y,3),1))
    return F
if __name__=='__main__' and sys.argv[1]=='run':
    wide=sys.argv[2]=='w'; o=build(False); D='/home/claude/r3d/ball/f'+sys.argv[2]; os.makedirs(D,exist_ok=True)
    for i,(y,t) in enumerate(frames()):
        p=f'{D}/{i:03d}.png'
        if os.path.exists(p): continue
        q=time.time(); doors(o,t*t*(3-2*t)); shot(y,*((1280,720) if wide else (640,1388)),p,22,wide); print(i,y,round(time.time()-q),flush=True)
elif __name__=='__main__':
    t=time.time(); A=sys.argv[1:]; o=build('fast' in A); print('built',time.time()-t)
    for q in [a for a in A if a[0].isdigit()]:
        t=time.time(); wide='w' in q; y=float(q.strip('wd')); doors(o,1 if y>3.4 or 'd' in q else 0); shot(y,*((640,360) if wide else (300,650)),f'/home/claude/r3d/ball/t{q}.png',30,wide); print(q,time.time()-t)
