# The lane to the haveli: house fronts and the gate, one picture each, that stand side by side
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
k=sys.argv[1]; spp=int(sys.argv[2]); sc=float(sys.argv[3]) if len(sys.argv)>3 else 1; O='/home/claude/r3d/dawat/'; s=reset(); W,H=7.,9.
G=k=='g'; i=3 if G or k=='l' else int(k); wallc=[(.52,.30,.25),(.36,.42,.44),(.56,.46,.28),(.66,.58,.46)][i]
pl=mat('plaster',wallc,.9,bump=(3,.25)); ramp(pl,[(.25,tuple(c*.55 for c in wallc)),(.55,wallc),(.8,tuple(min(1,c*1.2) for c in wallc))],sc=1.1,detail=9); st=mat('stone',(.62,.52,.40),.8,bump=(8,.3)); ramp(st,[(.3,(.42,.33,.24)),(.7,(.72,.62,.48))],sc=2.5); wo=mat('wood',(.20,.09,.05),.6,bump=(14,.3)); wo2=mat('paint',[(.10,.28,.26),(.42,.12,.12),(.14,.20,.36),(.16,.30,.22)][i],.6,bump=(14,.3)); bra=mat('brass',(.80,.55,.22),.25,1); dark=mat('dark',(.02,.012,.02),.9); glow=mat('glow',(1,.7,.35),.5); b=glow.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.55,.20,1); b.inputs['Emission Strength'].default_value=1.0; n=glow.node_tree; g_=n.nodes.new('ShaderNodeTexNoise'); g_.inputs['Scale'].default_value=.9; r_=n.nodes.new('ShaderNodeValToRGB'); r_.color_ramp.elements[0].position=.32; r_.color_ramp.elements[0].color=(.42,.11,.025,1); r_.color_ramp.elements[1].position=.68; r_.color_ramp.elements[1].color=(1,.52,.17,1); n.links.new(g_.outputs[0],r_.inputs[0]); n.links.new(r_.outputs[0],b.inputs['Emission Color']); b.inputs['Base Color'].default_value=(0,0,0,1)
def box(x0,x1,y0,y1,z0,z1,m): return mesh('b',[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False)
def arch(cx,z0,w,h,foils=7,n=90):
    'cusped arch outline, from the left foot over the top to the right foot'
    r=w/2; zs=z0+h-r*1.15; P=[(cx-r,z0)]
    for j in range(n+1): a=PI-PI*j/n; q=1-.11*(1-abs(math.sin((a-PI/2)*foils/2+PI/2)))**.8*1.5 if foils else 1; X=r*q*math.cos(a); Z=r*1.15*q*math.sin(a)+max(0,(math.sin(a)-.9))*r*.9; P.append((cx+X,zs+Z))
    return P+[(cx+r,z0)]
def band(P,Q,y,m,d=.12):
    n=min(len(P),len(Q)); v=[(x,y,z) for x,z in P[:n]]+[(x,y,z) for x,z in Q[:n]]+[(x,y+d,z) for x,z in P[:n]]; return mesh('band',v,[(a,a+1,n+a+1,n+a) for a in range(n-1)]+[(a,2*n+a,2*n+a+1,a+1) for a in range(n-1)],m,False)
def fillp(P,y,m): n=len(P); return mesh('f',[(x,y,z) for x,z in P],[tuple(range(n))],m,False)
def opening(cx,z0,w,h,kind,frame=st):
    P=arch(cx,z0,w,h); rr=[(cx+(x-cx)*(1+.34/w)+(-.0),z0+(z-z0)*(1+.24/h)) for x,z in arch(cx,z0,w,h,0)]; top=z0+h+.45; bx=w/2+.34
    fillp(P,-.02,glow if kind!='door' else dark); band(P,rr,-.16,frame,.15)
    for sg in(-1,1): lathe('col',smoothprof([(.13,0),(.13,.12),(.07,.18),(.075,h*.5),(.07,h-.62-w*.2),(.12,h-.54-w*.2),(.12,h-.44-w*.2)],4),frame,20).location=(cx+sg*(w/2+.10),-.20,z0)
    box(cx-bx,cx+bx,-.26,0,top-.10,top+.04,frame)
    if kind=='door':
        for sg in(-1,1):
            box(cx+(0.02 if sg>0 else -w/2),cx+(w/2 if sg>0 else -.02),-.06,-.03,z0,z0+h*.66,wo2)
            for a in range(4):
                for c in range(2): xx=cx+sg*w*(.14+.20*c); zz=z0+h*(.09+.16*a); box(xx-w*.075,xx+w*.075,-.09,-.05,zz-h*.055,zz+h*.055,wo2); inst(spheremesh('st',.03,bra,8,6),(xx,-.10,zz))
        box(cx-w/2,cx+w/2,-.08,-.03,z0+h*.66,z0+h*.69,frame)
    else:
        for a in range(-2,3): box(cx+a*w*.18-.02,cx+a*w*.18+.02,-.06,-.03,z0,z0+h*.96 if abs(a)<2 else z0+h*.7,wo)
        for a in range(1,5): box(cx-w/2,cx+w/2,-.06,-.03,z0+a*h*.17-.02,z0+a*h*.17+.02,wo)
        box(cx-bx,cx+bx,-.40,0,z0-.16,z0-.02,frame)
def jhar(cx,z0,w,h):
    box(cx-w/2-.1,cx+w/2+.1,-.95,0,z0-.14,z0,st); [box(cx+sg*(w/2-.1)-.08,cx+sg*(w/2-.1)+.08,-.55,0,z0-.55,z0-.14,st) for sg in(-1,1)]; box(cx-w/2,cx+w/2,-.88,-.80,z0,z0+.55,wo2); [box(cx-w/2+a*w/8+.03,cx-w/2+(a+1)*w/8-.03,-.92,-.86,z0+.1,z0+.45,wo2) for a in range(8)]
    for a in range(4): x=cx-w/2+.06+a*(w-.12)/3; box(x-.05,x+.05,-.88,-.78,z0+.5,z0+h,wo2)
    for a in range(3): x=cx-w/2+.06+(a+.5)*(w-.12)/3; q=(w-.12)/3; A=arch(x,z0+.55,q-.10,h-.75,5,40); band(A,[(X if abs(X-x)<q/2 else x+math.copysign(q/2,X-x),z0+h) for X,Z in A],-.84,wo2,.05)
    fillp([(cx-w/2,z0),(cx-w/2,z0+h),(cx+w/2,z0+h),(cx+w/2,z0)],-.03,glow); box(cx-w/2-.3,cx+w/2+.3,-1.15,0,z0+h,z0+h+.10,st); v=[]; dn=lathe('dm',smoothprof([(w*.52,0),(w*.50,.18),(w*.36,.50),(w*.12,.74),(.05,.84),(.08,.92),(.0005,1.08)],6),st,40); dn.scale=(1,.62,1); dn.location=(cx,-.45,z0+h+.10)
def lantern(x,z,y=-.9,q=1.):
    e=empty((x,y,z)); e.scale=(q,)*3
    for pr in([(.0005,0),(.16,0),(.18,.03),(.13,.07),(.12,.09)],[(.13,.44),(.17,.48),(.13,.54),(.06,.64),(.02,.70),(.0005,.74)]): lathe('lp',smoothprof(pr,4),bra,8).parent=e
    for a in range(8): o=lathe('r',[(.008,.08),(.008,.46)],bra,6); o.location=(.13*math.cos(a*PI/4),.13*math.sin(a*PI/4),0); o.parent=e
    f=lathe('fl',smoothprof([(.0005,.12),(.04,.17),(.045,.22),(.02,.32),(.0005,.40)],4),glow,12); f.parent=e; o=lathe('ch',[(.008,.7),(.008,2.2)],bra,6); o.parent=e; light('POINT',(x,y,z+.25),60*q,(1,.56,.24),.08)
box(-W/2-.2,W/2+.2,0,.4,0,H+2,pl); box(-W/2-.2,W/2+.2,-.14,0,0,.55,st); (None if G else box(-W/2-.2,W/2+.2,-.22,0,4.75,4.95,st)); gr=mat('gr',(.30,.24,.22),.85,bump=(5,.4)); box(-W/2-.2,W/2+.2,-8,0,-.2,0,gr)
for a in range(7): 
    for c in range(4): box(-W/2+a*1.02+(.5 if c%2 else 0)-.03,-W/2+a*1.02+(.5 if c%2 else 0)+.93,-.55-c*.62,-.03-c*.62-.03,0,.03,st)
if k=='l':
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    lantern(0,0,0,1.); world((.3,.2,.25),.8); light('AREA',(-3,-4,4),160,(1,.8,.6),2,target=(0,0,.4)); s.cycles.max_bounces=6; cam((0,-9,1.4),(0,0,.42),150); render(f'{O}lantern.png',360,640,60,alpha=True); sys.exit()
if i==0: opening(-1.55,.0,1.7,3.5,'door'); opening(1.6,1.3,1.35,2.3,'win'); jhar(-1.4,5.5,2.4,1.9); opening(1.7,5.6,1.3,2.2,'win'); lantern(.15,2.6)
if i==1: opening(1.5,.0,1.8,3.7,'door'); opening(-1.75,1.3,1.5,2.3,'win'); opening(-2.35,5.6,1.0,2.2,'win'); opening(-.35,5.6,1.0,2.2,'win'); jhar(2.1,5.5,1.9,1.9); lantern(-.3,2.7)
if i==2: opening(0,.0,2.1,3.8,'door'); opening(-2.45,1.3,1.1,2.2,'win'); opening(2.45,1.3,1.1,2.2,'win'); jhar(0,5.5,3.2,1.9); opening(-2.6,5.6,.9,2.1,'win'); opening(2.6,5.6,.9,2.1,'win'); lantern(-1.55,2.6); lantern(1.55,2.6)
if G:
    P=arch(0,0,3.6,5.6,9); fillp(P,-.02,glow); [band(arch(x,0,w_,h_,7),[(x+(X-x)*1.12,Z*1.05) for X,Z in arch(x,0,w_,h_,0)],-.12,st,.09) for x,w_,h_ in((0,1.5,3.3),(-1.22,.62,2.3),(1.22,.62,2.3))]; band(P,[(x*1.16,z*1.09) for x,z in arch(0,0,3.6,5.6,0)],-.5,st,.5); band([(x*1.22,z*1.12) for x,z in arch(0,0,3.6,5.6,0)],[(x*1.32,z*1.17) for x,z in arch(0,0,3.6,5.6,0)],-.6,st,.3)
    for sg in(-1,1): box(sg*2.85-.42,sg*2.85+.42,-.6,0,0,7.2,st); opening(sg*2.85,1.0,.5,1.5,'win'); d=lathe('dm',smoothprof([(.50,0),(.54,.20),(.42,.60),(.16,.90),(.05,1.0),(.07,1.1),(.0005,1.3)],6),st,40); d.location=(sg*2.85,-.3,7.5); lathe('nk',[(.5,0),(.5,.3)],st,24).location=(sg*2.85,-.3,7.2)
    box(-3.4,3.4,-.7,0,6.9,7.15,st); [opening(-1.75+a*1.75,7.45,.8,.95,'win') for a in range(3)]; [lantern(x,z,-1.,1.3) for x,z in((-1.05,3.2),(0,3.6),(1.05,3.2))]
world((.16,.13,.30),1.1); light('AREA',(-6,-9,11),520,(.72,.72,1),6,target=(0,0,4)); light('AREA',(3,-8,2.5),420,(1,.62,.36),4,target=(0,0,3.2))
c=cam((0,-30,4.2),(0,0,4.2),85); c=bpy.context.scene.camera; c.data.type='ORTHO'; c.data.ortho_scale=H; render(f'{O}house{k}{"" if sc==1 else "-t"}.png',int(700*sc),int(900*sc),spp,exp=.35)
