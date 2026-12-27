# The gathbandhan: the bride's bandhani and the groom's silk, tied, with a gold medallion hanging from the knot
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
def cr(P,n):
    out=[]; Q=[P[0]]+P+[P[-1]]; m=len(P)-1
    for k in range(n):
        t=k/(n-1)*m; i=min(int(t),m-1); u=t-i; a,b,c,d=Q[i:i+4]; out.append(tuple(.5*(2*b[j]+(c[j]-a[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u*u+(3*b[j]-a[j]-3*c[j]+d[j])*u**3) for j in range(3)))
    return out
def cloth(P,R,ph,n=240,m=180):
    c=[Vector(q) for q in cr(P,n)]; v=[]; f=[]; up=Vector((0,-1,0)); L=len(R)-1
    for k,p in enumerate(c):
        t=(c[min(k+1,n-1)]-c[max(k-1,0)]).normalized(); a=t.cross(up).normalized(); b=a.cross(t).normalized(); q=k/(n-1)*L; i=min(int(q),L-1); w=R[i][0]*(1-q+i)+R[i+1][0]*(q-i); h=R[i][1]*(1-q+i)+R[i+1][1]*(q-i)
        for j in range(m):
            th=2*PI*j/m; x=math.cos(th); z=math.sin(th); dr=.55*math.sin(k*.031+ph)+.25*math.sin(k*.083+ph*2)
            # gathers: across the width the cloth goes up and down in sharp folds that wander along its length
            g1=abs(math.sin(4.1*x*PI*.5+ph+dr)); g2=abs(math.sin(7.3*x*PI*.5+ph*1.7-dr*1.6)); d=(.62*g1+.38*g2-.62)
            r=1+.05*math.sin(3*th+ph+k*.05); o=(z*h*1.05*r)+(d*h*1.15*(1 if z>=0 else .55)*(1-abs(x)**6)); v.append(tuple(p+a*(x*w*r*(1+.05*math.sin(k*.13+ph)))+b*o))
    f=[(k*m+j,k*m+(j+1)%m,(k+1)*m+(j+1)%m,(k+1)*m+j) for k in range(n-1) for j in range(m)]; return v,f
def setuv(o,L,n=240,m=180):
    for p in o.data.polygons:
        q=[(o.data.loops[l].vertex_index//m,o.data.loops[l].vertex_index%m) for l in p.loop_indices]; wrap=max(b for a,b in q)-min(b for a,b in q)>m/2
        for l,(a,b) in zip(p.loop_indices,q): L[l].uv=(a/(n-1),(b+(m if wrap and b<m/2 else 0))/m)
s=reset(); s.view_settings.look='AgX - Medium High Contrast'
from PIL import Image as PI_, ImageDraw
def tile(path,kind,S=1024):
    im=PI_.new('RGB',(S,S),(158,14,34) if kind=='red' else (236,222,190)); D=ImageDraw.Draw(im); C=(255,222,170) if kind=='red' else (168,98,20)
    def dot(x,y,r,c=C):
        for ox in(-S,0,S):
            for oy in(-S,0,S): D.ellipse((x+ox-r,y+oy-r,x+ox+r,y+oy+r),c)
    if kind=='red':   # tied dots in fours, a trellis, and a flower in every window
        for i in range(8):
            for j in range(8):
                for a,b in((-1,-1),(1,-1),(-1,1),(1,1)): dot((i+.5)*S/8+a*9+(j%2)*S/16,(j+.5)*S/8+b*9,5.5)
        for cx,cy in((0,0),(S/2,S/2)):
            D2=D
            for k in range(12): t=k/12*2*PI; dot(cx+46*math.cos(t),cy+46*math.sin(t),7,(255,206,120)); 
            for k in range(8): t=k/8*2*PI; dot(cx+74*math.cos(t),cy+74*math.sin(t),10); dot(cx+24*math.cos(t),cy+24*math.sin(t),6)
    else:             # a woven sprig in gold thread
        for cx,cy in((S/4,S/4),(S*3/4,S*3/4)):
            for t in(-.9,-.45,0,.45,.9): l=170-abs(t)*50; D.polygon([(cx,cy+90),(cx+math.sin(t-.13)*l*.6,cy+90-math.cos(t-.13)*l*.6),(cx+math.sin(t)*l,cy+90-math.cos(t)*l),(cx+math.sin(t+.13)*l*.6,cy+90-math.cos(t+.13)*l*.6)],C)
            D.line((cx,cy+90,cx,cy+165),C,13); D.ellipse((cx-15,cy+70,cx+15,cy+100),(140,24,34))
        for i in range(16):
            for j in range(16): D.rectangle((i*S/16-2,j*S/16-2,i*S/16+2,j*S/16+2),(214,190,140))
    im.save(path)
def silk(n,kind,ru,rv):
    path='/home/claude/r3d/knot/'+kind+'-tile.png'; tile(path,kind); m=mat(n,(1,1,1),.46,Sheen_Weight=.35,Sheen_Roughness=.3,Specular_IOR_Level=.38); nt=m.node_tree; N=nt.nodes; K=nt.links.new; b=N['Principled BSDF']; uv=N.new('ShaderNodeUVMap'); sp=N.new('ShaderNodeSeparateXYZ'); K(uv.outputs[0],sp.inputs[0])
    def M(op,a,c=None):
        q=N.new('ShaderNodeMath'); q.operation=op
        for i,x in enumerate((a,c)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: K(x,q.inputs[i])
        return q.outputs[0]
    mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(ru,rv,1); K(uv.outputs[0],mp.inputs[0]); T=N.new('ShaderNodeTexImage'); T.image=bpy.data.images.load(path); K(mp.outputs[0],T.inputs[0])
    e=M('ABSOLUTE',M('COSINE',M('MULTIPLY',sp.outputs[1],2*PI))); hem=M('GREATER_THAN',e,.985); en=M('ABSOLUTE',M('SUBTRACT',sp.outputs[0],.5)); band=M('MULTIPLY',M('GREATER_THAN',en,.452),M('LESS_THAN',en,.470)); g=M('MAXIMUM',M('MAXIMUM',hem,band),M('GREATER_THAN',en,.482))
    y=N.new('ShaderNodeMix'); y.data_type='RGBA'; K(T.outputs[0],y.inputs[6]); y.inputs[7].default_value=(.78,.42,.10,1); K(g,y.inputs[0]); K(y.outputs[2],b.inputs['Base Color']); K(M('MULTIPLY',g,.7),b.inputs['Metallic'])
    w=N.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=130; wm=N.new('ShaderNodeMapping'); K(uv.outputs[0],wm.inputs[0]); K(wm.outputs[0],w.inputs[0]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; bp.inputs['Distance'].default_value=.01; K(w.outputs[0],bp.inputs['Height']); K(bp.outputs[0],b.inputs['Normal']); return m
red=silk('red','red',9,3); iv=silk('ivory','ivory',8,3)
A=[(-3.2,0,.62),(-2.1,-.02,.46),(-1.15,-.16,.34),(-.45,-.36,.28),(.25,-.10,.30),(.72,.16,.02),(.25,-.10,-.30),(-.45,-.36,-.26),(-1.05,-.28,-.48),(-1.75,-.15,-1.05),(-2.35,-.05,-2.05),(-3.1,0,-2.75)]
B=[(3.2,0,.70),(2.1,-.02,.52),(1.15,-.10,.32),(.45,-.36,.16),(-.25,-.10,.20),(-.74,.18,0),(-.25,-.10,-.20),(.40,-.40,-.22),(.86,-.36,-.62),(.92,-.22,-1.35),(.50,-.12,-2.25),(.62,0,-3.25)]
R=[(.62,.10),(.52,.12),(.32,.15),(.20,.17),(.19,.17),(.19,.17),(.19,.17),(.21,.17),(.30,.15),(.44,.12),(.58,.10),(.66,.09)]
g=mat('gold',(.86,.50,.13),.22,metal=1)
for r,y,z,d in((.40,-.86,-.04,.07),): 
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,vertices=96,location=(0,y,z),rotation=(PI/2,0,0)); o=bpy.context.object; o.data.materials.append(g); q=o.modifiers.new('b','BEVEL'); q.width=.03; q.segments=4
    bpy.ops.mesh.primitive_torus_add(major_radius=r-.05,minor_radius=.035,major_segments=96,location=(0,y-.045,z),rotation=(PI/2,0,0)); bpy.context.object.data.materials.append(g)
    for k in range(28): a=2*PI*k/28; bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,segments=14,ring_count=8,location=((r+.035)*math.cos(a),y,z+(r+.035)*math.sin(a))); bpy.context.object.data.materials.append(g)
world((1,.94,.86),.42); light('AREA',(-3,-4,4),420,(1,.93,.82),1.6,target=(0,0,0)); light('AREA',(4,-3,1),120,(1,.86,.74),2,target=(0,0,0)); light('AREA',(0,3,3),160,(1,.8,.6),1.5,target=(0,0,0))
MED=[o for o in bpy.data.objects if o.type=='MESH']
k=bpy.data.cameras.new('c'); k.type='ORTHO'; k.sensor_fit='HORIZONTAL'; e=bpy.data.objects.new('c',k); e.rotation_euler=(PI/2,0,0); s.collection.objects.link(e); s.camera=e
def view(w,x,z): k.ortho_scale=w; e.location=(x,-9,z)
def loose(P,q,sgn):   # q 1 = tied, 0 = two open loops lying in one another
    o=[]; u=1-q
    for n,(x,y,z) in enumerate(P):
        w=[0,.12,.45,.9,1.3,1.5,1.3,.9,.5,.2,.06,0][n]*u; o.append((x*(1+.75*w)+sgn*.20*w,y-.30*w*(1 if n in(3,7) else -.4),z*(1+(2.1 if sgn>0 else .7)*w)+(.10*w if n<5 else -.16*w)))
    return o
def tie(q,only=None):
    out=[]
    for n,P,m,ph,sg in(('a',A,red,.3,1),('b',B,iv,2.1,-1)):
        if only and n!=only: continue
        RR=[(w*(1+.9*(1-q)*max(0,1-abs(i-5)/5)),h) for i,(w,h) in enumerate(R)]; v,f=cloth(loose(P,q,sg),RR,ph+(1-q)*.8); o=mesh(n,v,f,m); setuv(o,o.data.uv_layers.new(name='UVMap').data); out.append(o)
    return out
O='/home/claude/r3d/knot/'; mode=sys.argv[1] if len(sys.argv)>1 else 'run'
def drop(L): [bpy.data.objects.remove(o,do_unlink=True) for o in L]
if mode=='test':
    for o in MED: o.hide_render=True
    view(4.2,0,-.9)
    for q in(0,.5): L=tie(q); render(f'{O}t{int(q*10)}.png',300,454,16,alpha=True,exp=.2); drop(L)
else:
    os.makedirs(O+'f',exist_ok=True)
    for o in MED: o.hide_render=True
    N=26; view(4.2,0,-.9)
    for i in range(N):
        p=f'{O}f/{i:02d}.png'
        if not os.path.exists(p): L=tie(i/(N-1)); render(p,780,1180,48,alpha=True,exp=.2); drop(L)
    for o in MED: o.hide_render=False
    view(1.1,0,-.04); render(O+'medal.png',420,420,90,alpha=True,exp=.2)
    for o in MED: o.hide_render=True
    # loose lengths for the page: one of each, thrown across it
    for n,m,ph,P in(('red',red,.4,[(-4.6,0,.5),(-3.2,-.2,-.1),(-1.7,.1,.45),(-.2,-.25,-.30),(1.3,.1,.30),(2.9,-.2,-.35),(4.6,0,.2)]),('ivory',iv,1.7,[(-4.6,0,-.3),(-3,-.2,.35),(-1.5,.1,-.25),(.1,-.25,.35),(1.6,.1,-.20),(3.1,-.2,.30),(4.6,0,-.3)])):
        v,f=cloth(P,[(.50,.08),(.40,.12),(.52,.09),(.34,.13),(.50,.09),(.40,.12),(.52,.08)],ph,360); o=mesh(n,v,f,m); setuv(o,o.data.uv_layers.new(name='UVMap').data,360); view(8.4,0,0); render(f'{O}{n}.png',1500,340,60,alpha=True,exp=.2); drop([o])
