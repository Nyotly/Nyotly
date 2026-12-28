# An ivory garden rose that opens: 40 pictures from bud to full bloom, on a clear background. python bloom.py test|run
import sys,os; sys.path.insert(0,'/home/claude/r3d'); from lib import *
W=760
# every petal lies on its own bell: it leaves the heart, rises and leans in while closed, and falls outward once open; its right edge tucks over its neighbour
RINGS=[ # count, length, half width, base radius, height, opens at | lean at base/middle/tip when open (degrees from flat)
 (5,1.06,.66,.10,-.10,.00,34,8,-34),(6,1.02,.60,.10,-.08,.05,46,22,-20),(6,.96,.52,.095,-.05,.11,56,36,-6),(6,.90,.47,.09,-.03,.18,64,48,8),(6,.82,.42,.08,.00,.26,71,58,22),(6,.74,.37,.07,.02,.34,77,68,38),(5,.66,.32,.055,.04,.42,82,77,55),(5,.58,.27,.045,.05,.49,86,85,72),(4,.50,.22,.03,.06,.55,89,92,88),(3,.42,.17,.02,.07,.60,91,97,100)]
S=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
def bell(l,r0,z0,e,o,k,j,nu,nv,w,sd):
    r=random.Random(sd); ph=r.random()*6; q=k/9; shut=(62-8*q+24*q,94,120-14*q); D=[(shut[i]+(o[i]-shut[i])*e+j*(i/2)*e)*PI/180 for i in range(3)]; R=[];Z=[]; x,z=r0,z0; v=[]; T=[1-(1-i/(nv-1))**1.9 for i in range(nv)]
    for i in range(nv):
        t=T[i]; st=l*((T[i+1] if i<nv-1 else 1)-t); g=D[0]*(1-t)**2+2*D[1]*t*(1-t)+D[2]*t*t; R.append(max(.012,x)); Z.append(z); x+=math.cos(g)*st; z+=math.sin(g)*st
        s=min(1,t/.62); ww=w*((.30+.70*s*s*(3-2*s))*(1 if t<=.62 else math.sqrt(max(0,1-((t-.62)/.3801)**2.15))*.97+.03)); tip=max(0,(t-.55)/.45); rr=R[-1]; span=min(2.1,ww/max(.05,rr))
        for m in range(nu):
            u=m/(nu-1)*2-1; th=u*span; g2=u*ww/w; fr=math.sin(g2*7.5+ph)*.6+math.sin(g2*3.7+ph*2)*.5; roll=tip*tip*(.05+.09*e)*(abs(g2)**2.2*1.2+.45); lift=.016*u+roll*(1-.5*q)+fr*.014*tip*(.4+e)
            flat=max(0,1-span/1.4)*e; c=rr+lift; X=c*math.sin(th); Y=c*math.cos(th); Y+=flat*(rr*(1-math.cos(th)))*.55
            v.append((X,Y,Z[-1]+roll*.10-abs(g2)**2*.05*tip*e*(1-q)+fr*.018*tip*e))
    f=[(i*nu+m,i*nu+m+1,(i+1)*nu+m+1,(i+1)*nu+m) for i in range(nv-1) for m in range(nu-1)]; return v,f
def flowerat(b,m):
    r=random.Random(11); V=[];F=[]
    for k,(n,l,w,ro,h,st,*o) in enumerate(RINGS):
        for i in range(n):
            a=2*PI*(i+r.uniform(-.09,.09))/n+k*2.4; d=r.uniform(-.05,.05); e=S((b-st*.8-d)/.52); v,f=bell(l*(1+r.uniform(-.06,.06))*(.84+.16*e),ro*(.6+.4*e),h,e,o,k,r.uniform(-9,9),21,24,w*(1+r.uniform(-.06,.08))*(.94+.06*e),r.random())
            M=Matrix.Rotation(a,4,'Z'); g=len(V); V+=[tuple(M@Vector(p)) for p in v]; F+=[tuple(g+z for z in q) for q in f]
    o=mesh('rose',V,F,m); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.006; s.offset=0; u=o.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=1; return o
def green():
    m=mat('sepal',(.10,.17,.06),.55,Subsurface_Weight=.15,Subsurface_Scale=.05); ramp(m,[(0,(.05,.10,.03)),(1,(.17,.25,.09))],4); return m
def calyx(b,m):
    V=[];F=[]
    for i in range(5):
        v,f=bell(.62,.09,-.13,S(b/.3),(10,-28,-60),0,0,9,14,.16,i); M=Matrix.Rotation(2*PI*(i+.5)/5,4,'Z')@Matrix.Scale(1.03,4); g=len(V); V+=[tuple(M@Vector(p)) for p in v]; F+=[tuple(g+z for z in q) for q in f]
    o=mesh('sep',V,F,m); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.012
    st=lathe('stem',[(.10,-.10),(.12,-.16),(.10,-.22),(.045,-.27),(.038,-.8),(.036,-3)],m,14); L=[]
    for z,a,l in ((-.75,.6,.95),(-1.15,3.6,1.05)):
        d=leaf(m,l,.30); q=inst(d,(0,0,z),(.75,.25,a)); u=q.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=2; L.append(q)
    return [o,st]+L
def scene():
    s=reset(); s.view_settings.look='AgX - Medium High Contrast'; m=mat('ivory',(.93,.86,.76),.52,Subsurface_Weight=.42,Subsurface_Scale=.16,Sheen_Weight=.25,Sheen_Roughness=.4)
    n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Subsurface Radius'].default_value=(1,.62,.42)
    # warmer and a breath of blush towards the heart
    geo=n.nodes.new('ShaderNodeNewGeometry'); ln=n.nodes.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; n.links.new(geo.outputs['Position'],ln.inputs[0]); rp=n.nodes.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=.08; e[0].color=(.93,.52,.36,1); e[1].position=.75; e[1].color=(.97,.86,.70,1); n.links.new(ln.outputs['Value'],rp.inputs[0]); n.links.new(rp.outputs[0],b.inputs['Base Color'])
    vein=n.nodes.new('ShaderNodeTexNoise'); vein.inputs['Scale'].default_value=26; bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; n.links.new(vein.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal'])
    world((1,.94,.86),.62); light('AREA',(-3.2,2.2,3.4),520,(1,.91,.76),1.0,target=(0,0,.2)); light('AREA',(3.4,-1.5,2.2),50,(.95,.94,1),3,target=(0,0,.2)); light('AREA',(.5,3.6,.6),60,(1,.86,.76),2,target=(0,0,.2)); return s,m
def shot(b,path,w,spp):
    global O
    for q in O or []: bpy.data.objects.remove(q,do_unlink=True)
    O=[flowerat(b,M)]+calyx(b,GR); el=.55+.72*S(b*1.05); d=5.2; z=.34-.18*S(b); z+=.12; c=bpy.context.scene.camera
    if c: bpy.data.objects.remove(c,do_unlink=True)
    cam((0,-d*math.cos(el),z+d*math.sin(el)),(0,0,z),58).data.shift_y=-.12; render(path,w,round(w*1.36),spp,alpha=True,exp=.55)
O=None; s,M=scene(); GR=green(); N=40
if sys.argv[1]=='test':
    for i,b in enumerate((0,.35,.65,1)): shot(b,f'/home/claude/r3d/ivory/t{i}.png',420,24)
else:
    for i in range(N):
        p=f'/home/claude/r3d/ivory/f/{i:02d}.png'
        if not os.path.exists(p): shot(i/(N-1),p,W,72)
