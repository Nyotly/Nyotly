# the stone steps themselves, seen from above and in front, as a tile that repeats downward
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
s=reset(); R.seed(3)
def stone(name,a,b,c,sc):
    return ramp(mat(name,b,.85,bump=(5,.45)),[(.25,a),(.55,b),(.8,c)],sc=sc,detail=12)
M=[stone('a',(.42,.26,.15),(.56,.37,.22),(.66,.48,.31),.7),stone('b',(.46,.30,.18),(.60,.42,.27),(.70,.54,.37),1.1),stone('c',(.38,.22,.125),(.52,.33,.19),(.62,.44,.28),.9)]
run,rise=1.5,.42
for i in range(-3,8):
    x=-6+R.uniform(-1,0)*(1 if i%4 else 1); R.seed(20+i%4)
    while x<6:
        w=R.uniform(1.7,3.1); bpy.ops.mesh.primitive_cube_add(size=1,location=(x+w/2,-run*i+3,-rise*i-1)); o=bpy.context.object; o.scale=(w-.015,run+6.0,2.0); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(M[R.randrange(3)]); k=o.modifiers.new('b','BEVEL'); k.width=.035; k.segments=3; x+=w
world((.75,.55,.50),.55); d=bpy.data.lights.new('sun','SUN'); d.energy=3.6; d.color=(1,.66,.38); d.angle=.05; o=bpy.data.objects.new('sun',d); o.rotation_euler=(math.radians(52),0,math.radians(-58)); s.collection.objects.link(o)
c=bpy.data.cameras.new('c'); c.type='ORTHO'; th=math.radians(38); per=run*math.sin(th)+rise*math.cos(th); N=4; H=per*(N+.5); W=H*900/1400*1.0; c.ortho_scale=H; c.sensor_fit='VERTICAL'; o=bpy.data.objects.new('c',c); dr=Vector((0,-math.cos(th),math.sin(th))); o.location=Vector((0,-run*2,-rise*2))+dr*30; o.rotation_euler=(-dr).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(o); s.camera=o
render('/home/claude/r3d/ghat/steps.png',900,1400,40,exp=.1); print('period px',1400*N/(N+.5))
