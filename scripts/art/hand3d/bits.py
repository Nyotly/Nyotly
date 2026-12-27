# the ring that moves from finger to finger, and the mehndi cone
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
O='/home/claude/r3d/hand/'; s=reset(); g=mat('gold',(.95,.62,.20),.16,1); red=mat('ruby',(.55,.01,.03),.05,0,Transmission_Weight=.5,IOR=1.7,Coat_Weight=1.0); dia=mat('dia',(1,1,1),.02,0,Transmission_Weight=.9,IOR=2.2)
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; e=bpy.data.objects.new('c',c); e.rotation_euler=(PI/2,0,0); s.collection.objects.link(e); s.camera=e; e.location=(0,-6,0)
world((1,.95,.86),.7); light('AREA',(-3,-4,4),420,(1,.94,.84),1.4,target=(0,0,0)); light('AREA',(4,-3,1),160,(1,.86,.70),1.5,target=(0,0,0)); light('AREA',(0,-5,-3),60,(1,.9,.8),1.5,target=(0,0,0))
def sph(r,loc,m,sc=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=24,ring_count=14,location=loc); o=bpy.context.object; o.scale=sc; o.data.materials.append(m); [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
# front half only: the finger hides the rest
n,k=60,18; v=[];f=[]
for i in range(n):
    a=PI+PI*i/(n-1); h=.075+.05*math.exp(-((a-1.5*PI)/.35)**2)
    for j in range(k): b=2*PI*j/k; v.append((math.cos(a)*(1+.05*math.cos(b)),math.sin(a)*(1+.05*math.cos(b)),h*math.sin(b)-.13*math.sin(a)*-1*1.0-.13))
for i in range(n-1):
    for j in range(k): f.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
R1=[mesh('ring',v,f,g)]; z0=-.26
R1.append(sph(.17,(0,-1.12,z0),red,(1,.6,1.0)))
for i in range(14): a=2*PI*i/14; R1.append(sph(.040,(.225*math.cos(a),-1.07,z0+.225*math.sin(a)),dia)); R1.append(sph(.026,(.275*math.cos(a+.22),-1.04,z0+.275*math.sin(a+.22)),g))
c.ortho_scale=2.3; e.location=(0,-6,-.22); render(O+'ring.png',300,120,120,alpha=True,exp=.2)
for o in R1: o.hide_render=True
# the cone: foil, point down
foil=mat('foil',(.05,.24,.08),.26,.75,bump=(7,.10)); L=2.6; v=[];f=[];n=64;k=30
for i in range(k):
    t=i/(k-1); r=.012+.40*t**1.04
    for j in range(n): a=2*PI*j/n; w=1+.035*math.sin(a*3+t*5)*t; v.append((r*w*math.cos(a),r*w*math.sin(a)*(1-.35*max(0,t-.7)/.3),t*L))
for i in range(k-1):
    for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
mesh('cone',v,f,foil)
for t0 in(.50,.80):   # gold bands and a row of flowers printed on the foil
    for q in(0,.028): bpy.ops.mesh.primitive_torus_add(major_radius=(.012+.40*(t0+q)**1.04)*1.012,minor_radius=.008,major_segments=64,minor_segments=8,location=(0,0,(t0+q)*L)); o=bpy.context.object; o.scale=(1,1-.35*max(0,t0+q-.7)/.3,1); o.data.materials.append(g)
for i in range(16):
    a=2*PI*i/16; r=(.012+.40*.67**1.04)*1.0
    for j in range(5): b=2*PI*j/5; sph(.024,(r*math.cos(a)*1.0+.0,r*math.sin(a),.67*L),g,(1,1,1)) if j==0 else sph(.017,(r*math.cos(a+math.cos(b)*.15)*1.0,r*math.sin(a+math.cos(b)*.15),.67*L+math.sin(b)*.055),g)
top=[(-.40,0,L),(.40,0,L),(.34,-.03,L+.20),(-.34,-.03,L+.20)]; mesh('fold',top,[(0,1,2,3)],foil); sph(.02,(0,0,-.0),mat('paste',(.03,.012,.004),.25))
c.ortho_scale=1.0; e.location=(0,-6,1.4); render(O+'cone.png',260,780,100,alpha=True,exp=.2)
