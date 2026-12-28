# Dastarkhwan: the feast of the walima by lantern light. The deg with its biryani, and its lid by itself so that the guest can lift it
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
from PIL import Image, ImageDraw; import numpy as np
mode=sys.argv[1]; k=sys.argv[2]; spp=int(sys.argv[3]); sc=float(sys.argv[4]) if len(sys.argv)>4 else 1; O='/home/claude/r3d/dawat/'
def cloth_tex():
    S=2048; r=np.random.default_rng(3); im=Image.new('RGB',(S,S),(66,20,62)); d=ImageDraw.Draw(im); g=(222,170,88); rs=(196,70,104); pi=(150,176,104)
    for j in range(9):
        for i in range(9):
            x,y=i*256+(128 if j%2 else 0),j*256
            for a in range(8): t=a*PI/4; d.ellipse([x+math.cos(t)*44-19,y+math.sin(t)*44-19,x+math.cos(t)*44+19,y+math.sin(t)*44+19],fill=rs if a%2 else g)
            d.ellipse([x-17,y-17,x+17,y+17],fill=(246,232,200))
            for a in range(4): t=a*PI/2+PI/4; X,Y=x+math.cos(t)*98,y+math.sin(t)*98; d.polygon([(X+26*math.cos(t),Y+26*math.sin(t)),(X+10*math.cos(t+PI/2),Y+10*math.sin(t+PI/2)),(X-26*math.cos(t),Y-26*math.sin(t)),(X-10*math.cos(t+PI/2),Y-10*math.sin(t+PI/2))],fill=pi)
    a=np.asarray(im).astype(float); a*= (1+.05*np.sin(np.arange(S)*1.57))[None,:,None]*(1+.05*np.sin(np.arange(S)*1.57))[:,None,None]; Image.fromarray(a.clip(0,255).astype('uint8')).save(O+'cloth.png')
if not os.path.exists(O+'cloth.png'): cloth_tex()
s=reset(); cop=mat('copper',(.72,.33,.17),.24,1,bump=(9,.06)); bra=mat('brass',(.80,.55,.22),.22,1); tin=mat('tin',(.80,.78,.74),.30,1); whi=mat('china',(.93,.91,.86),.16,Coat_Weight=.6)
clo=mat('cloth',(.2,.05,.2),.85,Sheen_Weight=.5); n=clo.node_tree; t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(O+'cloth.png'); g=n.nodes.new('ShaderNodeTexCoord'); p=n.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value=(.42,.42,1); n.links.new(g.outputs['Object'],p.inputs[0]); n.links.new(p.outputs[0],t.inputs[0]); n.links.new(t.outputs[0],n.nodes['Principled BSDF'].inputs['Base Color'])
def food(name,cols,rough=.5): m=mat(name,cols[0],rough,Subsurface_Weight=.08); ramp(m,[(i/(len(cols)-1),c) for i,c in enumerate(cols)],rnd=True); return m
rice=food('rice',[(.93,.86,.70),(.95,.90,.78),(.93,.62,.12),(.90,.42,.05)]); meat=food('meat',[(.26,.10,.04),(.40,.17,.06),(.20,.07,.03)],.35); herb=food('herb',[(.08,.22,.04),(.18,.36,.08)]); onion=food('onion',[(.38,.15,.04),(.52,.24,.07)],.35); nan=food('naan',[(.86,.66,.38),(.80,.56,.28)],.7); red=food('pom',[(.50,.01,.03),(.72,.04,.08)],.12); dat=food('date',[(.16,.05,.02),(.26,.09,.03)],.25)
GR=mesh('grain',*(lambda P:([(x*.030,y*.030,z*.105) for x,y,z in P],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]))([(-.6,-.6,-1),(.6,-.6,-1),(.6,.6,-1),(-.6,.6,-1),(-.6,-.6,1),(.6,-.6,1),(.6,.6,1),(-.6,.6,1)]),rice,True,False)
kbm=mat('kebab',(.24,.09,.035),.42,bump=(26,.55)); ramp(kbm,[(.30,(.055,.018,.008)),(.52,(.23,.085,.032)),(.72,(.36,.15,.055))],sc=7)
nan=mat('naan2',(.8,.6,.35),.75,bump=(7,.35)); ramp(nan,[(.30,(.30,.12,.035)),(.40,(.66,.38,.15)),(.52,(.84,.62,.34)),(.8,(.90,.74,.48))],sc=5.5)
MT=spheremesh('m',.16,meat,14,9); HB=leaf(herb,.14,.05); ON=mesh('on',[(math.cos(a)*r,math.sin(a)*r*.5,.01*math.sin(a*3)) for a in[i*.4 for i in range(12)] for r in(.10,.125)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(11)],onion,True,False); PM=spheremesh('p',.030,red,8,6); DT=lathe('dt',smoothprof([(.0005,-.12),(.045,-.08),(.055,0),(.045,.08),(.0005,.12)],4),dat,12,link=False)
def heap(x,y,z,R0,h,nr=2600,nm=9,nh=40,no=26,np_=26,e=1.):
    base=mesh('hb',[(x+R0*q/6*math.cos(a*PI/12)*.96,y+R0*q/6*math.sin(a*PI/12)*.96*e,z+h*(1-(q/6)**2)*.90-.04) for q in range(7) for a in range(24)],[(q*24+a,q*24+(a+1)%24,(q+1)*24+(a+1)%24,(q+1)*24+a) for q in range(6) for a in range(24)],rice)
    def pt(): r=R0*math.sqrt(R.random()); a=R.random()*2*PI; return x+r*math.cos(a),y+r*math.sin(a)*e,z+h*(1-(r/R0)**2)
    for i in range(nr): X,Y,Z=pt(); inst(GR,(X,Y,Z+R.uniform(-.01,.035)),(R.uniform(.9,2.2),R.uniform(-.5,.5),R.uniform(0,6.3)),R.uniform(.8,1.15))
    for i in range(nm): X,Y,Z=pt(); inst(MT,(X,Y,Z+.02),(R.random()*6,R.random()*6,0),(R.uniform(.8,1.3),R.uniform(.7,1.),R.uniform(.6,.9)))
    for i in range(nh): X,Y,Z=pt(); inst(HB,(X,Y,Z+.07),(R.uniform(-.7,.7),R.uniform(-.7,.7),R.random()*6),R.uniform(.8,1.4))
    for i in range(no): X,Y,Z=pt(); inst(ON,(X,Y,Z+.07),(R.uniform(-.8,.8),R.uniform(-.8,.8),R.random()*6),R.uniform(.8,1.3))
    for i in range(np_): X,Y,Z=pt(); inst(PM,(X,Y,Z+.05),(0,0,0),1)
DEG=[(.0005,0),(.9,.0),(1.22,.22),(1.40,.62),(1.34,1.02),(1.10,1.30),(1.00,1.42),(1.06,1.52),(1.22,1.58),(1.24,1.62),(1.18,1.63),(1.00,1.56),(.94,1.42),(1.02,1.30),(1.24,1.0),(1.28,.6)]
def lid():
    e=empty((0,0,0)); lathe('lid',smoothprof([(1.21,1.60),(1.22,1.66),(1.10,1.74),(.80,1.88),(.42,2.00),(.16,2.05),(.12,2.12),(.17,2.20),(.13,2.29),(.0005,2.32)],6),cop,72).parent=e; lathe('lidr',smoothprof([(1.16,1.62),(1.26,1.64),(1.27,1.69),(1.17,1.71)],4),bra,72).parent=e; lathe('lk',smoothprof([(.0005,2.34),(.10,2.31),(.17,2.21),(.13,2.12),(.17,2.07)],5),bra,32).parent=e; return e
def rig(show_all=True):
    world((.055,.03,.085),.45); q=light('AREA',(-3.6,-1.4,5.2),420,(1,.68,.36),1.3,target=(0,0,.8)); light('AREA',(3.8,2.6,4.6),260,(1,.60,.34),1.4,target=(0,0,.8)); light('AREA',(0,-7,4),110,(.62,.60,1),4,target=(0,0,1))
W=k=='w'; 
if W: cam((0,-10.6,7.6),(0,.05,.95),58)
else: cam((0,-11.2,9.0),(0,.55,1.05),50)
size=(1600,900) if W else (900,1700)
if mode=='lid': rig(); lid(); render(f'{O}lid-{k}{"" if sc==1 else "-t"}.png',int(size[0]*sc),int(size[1]*sc),spp,alpha=True,exp=.25)
else:
    rig(); fl=mesh('floor',[(-14,-12,0),(14,-12,0),(14,14,0),(-14,14,0)],[(0,1,2,3)],clo,False)
    lathe('deg',smoothprof(DEG,5),cop,96); lathe('degr',smoothprof([(1.02,1.555),(1.25,1.58),(1.27,1.63),(1.18,1.655)],4),bra,96)
    for sg in(-1,1): 
        for i in range(1): o=lathe('ring',[(.20+.035*math.cos(a),.035*math.sin(a)) for a in[2*PI*i/10 for i in range(11)]],bra,28); o.location=(sg*1.42,-.25,.95); o.rotation_euler=(PI/2,.2,.3*sg)
    heap(0,0,1.32,.97,.26,5200,12,70,46,46)
    def plate(x,y,r,m=whi,rim=bra): 
        lathe('pl',smoothprof([(.0005,.06),(r*.62,.06),(r*.80,.10),(r,.20),(r*1.01,.215),(r*.97,.20),(r*.6,.02),(.0005,.02)],5),m,64).location=(x,y,0); o=lathe('rm',[(r*.985+.02*math.cos(a),.212+.02*math.sin(a)) for a in[2*PI*i/8 for i in range(9)]],rim,64); o.location=(x,y,0)
    def kebabs(x,y,r):
        plate(x,y,r,cop); 
        for i in range(7): a=-.5+.17*i; o=lathe('kb',[(r_*(1+.10*math.sin(z_*21+i*2)+.05*math.sin(z_*47+i)),z_) for r_,z_ in smoothprof([(.0005,-.60),(.085,-.57),(.118,-.40),(.124,0),(.118,.40),(.085,.57),(.0005,.60)],9)],kbm,22); o.rotation_euler=(PI/2,0,a*.5); o.location=(x+(i-3)*.26,y,.24)
        for i in range(24): inst(HB,(x+R.uniform(-.9,.9)*r*.8,y+R.uniform(-.7,.7)*r*.8,.38),(R.uniform(-.6,.6),R.uniform(-.6,.6),R.random()*6),1.6)
    def naans(x,y):
        lathe('bk',smoothprof([(.0005,.04),(.9,.04),(1.08,.22),(1.14,.34),(1.10,.36),(1.0,.2),(.0005,.10)],5),bra,48).location=(x,y,0)
        for i in range(6):
            a=R.random()*6; v,f=[],[]; nu=48
            for q in range(10):
                for j in range(nu): t=2*PI*j/nu; rr=q/9; w=1+.05*math.sin(3*t+i)+.03*math.sin(7*t+i*2); ed=min(1,(1-rr)*5); v.append((rr*w*(.80*math.cos(t)+.16*math.cos(2*t)),rr*w*.60*math.sin(t)*(1-.20*math.cos(t)),.10*ed**.6+.045*math.sin(rr*9+i)*math.cos(t*4+i*1.7)*ed+.02*math.sin(t*5+i)))
            for q in range(9): f+=[(q*nu+j,q*nu+(j+1)%nu,(q+1)*nu+(j+1)%nu,(q+1)*nu+j) for j in range(nu)]
            o=mesh('nn',v,f,nan); o.location=(x+R.uniform(-.12,.12),y+R.uniform(-.12,.12),.24+i*.085); o.rotation_euler=(R.uniform(-.08,.08),R.uniform(-.08,.08),a)
    def dates(x,y): plate(x,y,.72,whi); [inst(DT,(x+R.gauss(0,.24),y+R.gauss(0,.24),.16+R.random()*.20),(PI/2+R.uniform(-.3,.3),0,R.random()*6),1.25) for i in range(46)]
    def glass(x,y,c):
        # sherbet, not wine: a footed glass with a milky pastel drink, petals or pistachio on top
        gm=mat('gl',(1,1,1),.02,0,Transmission_Weight=1.,IOR=1.10,Coat_Weight=.5); lm=mat('sh'+str(c),c,.35,0,Subsurface_Weight=.3); b=lm.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=.22
        lathe('g',smoothprof([(.0005,.17),(.10,.175),(.15,.20),(.205,.42),(.245,.92),(.232,.92),(.192,.42),(.14,.23),(.0005,.21)],4),gm,32).location=(x,y,0); lathe('ft',smoothprof([(.0005,.0),(.19,.0),(.18,.03),(.06,.06),(.055,.13),(.12,.18),(.0005,.185)],4),bra,32).location=(x,y,0); lathe('gr',[(.236,.905),(.250,.905),(.250,.925),(.236,.925)],bra,32).location=(x,y,0)
        lathe('l',smoothprof([(.0005,.215),(.138,.235),(.188,.42),(.222,.80),(.0005,.80)],4),lm,32).location=(x,y,0); tm=mat('tp'+str(c),(.86,.16,.34) if c[1]<.4 else (.36,.52,.16) if c[1]>.7 and c[0]<.8 else (.80,.26,.05),.5)
        for i in range(7): a=i*2.4; q=.05+.018*i; o=mesh('tp',[(-.034,-.014,0),(.034,-.014,.006),(.040,.012,.01),(-.030,.016,.004)],[(0,1,2,3)],tm); o.location=(x+q*math.cos(a),y+q*math.sin(a),.808+.002*i); o.rotation_euler=(.2,0,a*1.7)
    def lamp(x,y,h=0,sc_=1.):
        e=empty((x,y,h)); e.scale=(sc_,)*3; fm=mat('fire',(1,.8,.4),.5); b=fm.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.60,.22,1); b.inputs['Emission Strength'].default_value=22
        for pr in([(.0005,0),(.36,0),(.40,.06),(.30,.14),(.28,.18)],[(.30,.92),(.36,.98),(.30,1.08),(.14,1.30),(.05,1.42),(.07,1.50),(.0005,1.56)]): lathe('lp',smoothprof(pr,5),bra,8).parent=e
        for i in range(8): a=2*PI*i/8; o=lathe('br',[(.018,.16),(.018,.94)],bra,8); o.location=(.30*math.cos(a),.30*math.sin(a),0); o.parent=e
        o=lathe('fl',smoothprof([(.0005,.30),(.075,.36),(.085,.45),(.05,.60),(.018,.74),(.0005,.80)],5),fm,16); o.parent=e; light('POINT',(x,y,h+.62*sc_),75*sc_*sc_,(1,.58,.24),.16)
    if W: P=dict(k=(-3.1,-1.3,1.05),n=(3.2,-1.35),k2=(-3.4,1.9,.95),d=(1.95,-2.5),d2=(-1.6,-2.75)); LP=((-5.0,.4),(5.0,.6),(-1.9,2.9),(2.2,2.8)); GL=((1.9,.35),(2.45,.05),(-1.95,.35),(-5.1,-1.9),(5.3,-1.8))
    else: P=dict(k=(-1.45,-2.6,1.0),n=(1.4,-2.75),k2=(1.5,2.55,.95),d=(-1.7,2.35),d2=(0,-4.35)); LP=((-1.35,4.6),(1.35,4.8),(-2.2,.2),(2.25,.35),(-1.7,-5.1),(1.75,-5.3)); GL=((-.1,-2.2),(.2,2.6),(-.35,3.3))
    kebabs(*P['k']); naans(*P['n']); plate(P['k2'][0],P['k2'][1],P['k2'][2],whi); heap(P['k2'][0],P['k2'][1],.10,P['k2'][2]*.74,.34,1500,5,30,18,30); dates(*P['d']); dates(*P['d2'])
    for a in LP: lamp(*a)
    for i,(x,y) in enumerate(GL): glass(x,y,[(1.,.23,.27),(1.,.55,.12),(.60,.80,.25)][i%3])
    PT=mat('ptl',(.72,.10,.24),.5,Subsurface_Weight=.15)
    for i in range(70):
        x,y=(R.uniform(-6,6),R.uniform(-3.8,5)) if W else (R.uniform(-2.9,2.9),R.uniform(-5.6,6.5)); a=R.random()*6; c=mesh('pt',[(q*.05*math.cos(t),q*.036*math.sin(t),.012+.012*(q*math.sin(t*2+a))) for q in(0,1,2,3) for t in[2*PI*j/12 for j in range(12)]],[(q*12+j,q*12+(j+1)%12,(q+1)*12+(j+1)%12,(q+1)*12+j) for q in range(3) for j in range(12)],PT); c.location=(x,y,.01); c.rotation_euler=(R.uniform(-.2,.2),R.uniform(-.2,.2),a)
    from bpy_extras.object_utils import world_to_camera_view as wv
    from mathutils import Vector
    s.render.resolution_x,s.render.resolution_y=size; bpy.context.view_layer.update(); cam=s.camera; B=[]
    for x,y in GL:
        q=[wv(s,cam,Vector((x+dx,y+dy,z))) for dx in(-.33,.33) for dy in(-.33,.33) for z in(0,1.0)]; B.append((max(0,min(v.x for v in q)-.012),min(1,max(v.x for v in q)+.012),max(0,min(v.y for v in q)-.012),min(1,max(v.y for v in q)+.012)))
    for i,bx in enumerate(B):
        if bx[0]>=bx[1]: continue
        r_=s.render; r_.use_border=True; r_.use_crop_to_border=False; r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=bx; print('BOX',i,bx,flush=True)
        render(f'{O}glass-{k}{i}.png',int(size[0]*sc),int(size[1]*sc),spp,exp=.25)
