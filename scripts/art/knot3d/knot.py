# The gathbandhan: the bride's bandhani and the groom's silk, tied, with a gold medallion hanging from the knot
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
def cr(P,n):
    out=[]; Q=[P[0]]+P+[P[-1]]; m=len(P)-1
    for k in range(n):
        t=k/(n-1)*m; i=min(int(t),m-1); u=t-i; a,b,c,d=Q[i:i+4]; out.append(tuple(.5*(2*b[j]+(c[j]-a[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u*u+(3*b[j]-a[j]-3*c[j]+d[j])*u**3) for j in range(3)))
    return out
def cloth(P,R,ph,n=220,m=72):
    c=[Vector(q) for q in cr(P,n)]; v=[]; f=[]; up=Vector((0,-1,0)); L=len(R)-1
    for k,p in enumerate(c):
        t=(c[min(k+1,n-1)]-c[max(k-1,0)]).normalized(); a=t.cross(up).normalized(); b=a.cross(t).normalized(); q=k/(n-1)*L; i=min(int(q),L-1); w=R[i][0]*(1-q+i)+R[i+1][0]*(q-i); h=R[i][1]*(1-q+i)+R[i+1][1]*(q-i)
        for j in range(m):
            th=2*PI*j/m; r=1+.16*math.sin(5*th+ph+k*.018)+.09*math.sin(11*th-k*.03+ph)+.04*math.sin(k*.21+th*2); v.append(tuple(p+a*(math.cos(th)*w*r)+b*(math.sin(th)*h*r)))
    f=[(k*m+j,k*m+(j+1)%m,(k+1)*m+(j+1)%m,(k+1)*m+j) for k in range(n-1) for j in range(m)]; return v,f
def setuv(o,L,n=220,m=72):
    for p in o.data.polygons:
        q=[(o.data.loops[l].vertex_index//m,o.data.loops[l].vertex_index%m) for l in p.loop_indices]; wrap=max(b for a,b in q)-min(b for a,b in q)>m/2
        for l,(a,b) in zip(p.loop_indices,q): L[l].uv=(a/(n-1),(b+(m if wrap and b<m/2 else 0))/m)
s=reset(); s.view_settings.look='AgX - Medium High Contrast'
def silk(n,col,dc,gu,gv):
    m=mat(n,col,.34,Sheen_Weight=.5,Sheen_Roughness=.35,Specular_IOR_Level=.5); nt=m.node_tree; N=nt.nodes; K=nt.links.new; b=N['Principled BSDF']; uv=N.new('ShaderNodeUVMap'); sp=N.new('ShaderNodeSeparateXYZ'); K(uv.outputs[0],sp.inputs[0])
    def M(op,a,c=None,d=None):
        q=N.new('ShaderNodeMath'); q.operation=op
        for i,x in enumerate((a,c,d)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: K(x,q.inputs[i])
        return q.outputs[0]
    U=M('MULTIPLY',sp.outputs[0],gu); V=M('MULTIPLY',sp.outputs[1],gv); row=M('FLOORED_MODULO',M('FLOOR',U),2.0); V2=M('ADD',V,M('MULTIPLY',row,.5)); du=M('SUBTRACT',M('FRACT',U),.5); dv=M('SUBTRACT',M('FRACT',V2),.5); d=M('SQRT',M('ADD',M('MULTIPLY',du,du),M('MULTIPLY',dv,dv))); dot=M('MULTIPLY',M('LESS_THAN',d,.24),M('GREATER_THAN',d,.09))
    e=M('ABSOLUTE',M('COSINE',M('MULTIPLY',sp.outputs[1],2*PI))); hem=M('GREATER_THAN',e,.955); end=M('GREATER_THAN',M('ABSOLUTE',M('SUBTRACT',sp.outputs[0],.5)),.468); g=M('MAXIMUM',hem,end)
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*col,1); x.inputs[7].default_value=(*dc,1); K(dot,x.inputs[0]); y=N.new('ShaderNodeMix'); y.data_type='RGBA'; K(x.outputs[2],y.inputs[6]); y.inputs[7].default_value=(.80,.44,.10,1); K(g,y.inputs[0]); K(y.outputs[2],b.inputs['Base Color']); K(M('MULTIPLY',g,.75),b.inputs['Metallic']); return m
red=silk('red',(.40,.010,.03),(.97,.70,.40),70,26); iv=silk('ivory',(.84,.70,.46),(.50,.16,.03),52,18)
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
