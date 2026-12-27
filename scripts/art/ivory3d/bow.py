# A satin bow in pieces (loop, tail, knot), so it can be untied on the page
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
def strip(fn,nu=60,nv=24):
    v=[fn(i/(nu-1),j/(nv-1)*2-1) for i in range(nu) for j in range(nv)]; return v,[(i*nv+j,i*nv+j+1,(i+1)*nv+j+1,(i+1)*nv+j) for i in range(nu-1) for j in range(nv-1)]
def loop(s,v):
    k=math.sin(PI*s)**.62; w=.13+.36*k; x=.05+1.55*(1-math.cos(2*PI*s))/2+.07*v*k; d=.40*math.sin(2*PI*s)*(.4+.6*k); pin=(1-k)**1.3
    y=v*w+.10*math.cos(PI*s*2-.4)*k-.13*math.sin(2*PI*s)*k+.05*math.sin(x*3); return (-x,d*.9+pin*.05*math.sin(v*9+s*3)+.03*k*math.sin(v*5+x*5)+.10*k*v*v,y)
def tail(s,v):
    w=.11+.23*min(1,s*2.2)**.8; x=.08+.95*s+.22*math.sin(s*4.2); y=-.05-2.3*s+.0*v; a=.45+.55*math.sin(s*5+.4); L=1-(.13*(1-abs(v)) if s>.98 else 0); pin=max(0,1-s*3)
    return (-(x*1+v*w*math.cos(a*.5)),.12+.20*math.sin(s*7.0)+v*w*math.sin(a)*.8+pin*.05*math.sin(v*9),y*L-v*w*.32)
def knot(s,v):
    a=2*PI*s; return (-.17*math.cos(a)-.02*v,.17*math.sin(a)+.05+.02*math.sin(v*8),v*.24*(1+.12*math.cos(a*2))+.03*math.sin(a*3))
s=reset(); m=mat('satin',(.50,.27,.10),.27,Specular_IOR_Level=.6,Sheen_Weight=.35,Sheen_Roughness=.3,Anisotropic=.75,Subsurface_Weight=.06,bump=(300,.02)); s.view_settings.look='AgX - Medium High Contrast'
world((1,.95,.88),.5); light('AREA',(-2.4,3.4,3.4),300,(1,.94,.84),1.4,target=(0,0,0)); light('AREA',(3,3,-.5),60,(1,.9,.84),2,target=(0,0,0)); light('AREA',(0,1,4),70,(1,1,1),1,target=(0,0,0))
P={'loop':(loop,(-.85,0,-.08),1.9,1.56),'tail':(tail,(-.62,0,-1.25),1.75,2.85),'knot':(knot,(0,0,0),.6,.72)}
for n,(fn,c,w,h) in P.items():
    v,f=strip(fn); o=mesh(n,v,f,m); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.012; u=o.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=1
    k=bpy.data.cameras.new(n); k.type='ORTHO'; k.sensor_fit='HORIZONTAL'; k.ortho_scale=w; e=bpy.data.objects.new(n+'c',k); e.location=(c[0],6,c[2]); e.rotation_euler=(PI/2,0,PI); s.collection.objects.link(e); s.camera=e
    render(f'/home/claude/r3d/ivory/bow-{n}.png',int(w*300),int(h*300),60,alpha=True,exp=.35); bpy.data.objects.remove(o,do_unlink=True)
