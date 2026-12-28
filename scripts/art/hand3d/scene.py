import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
import numpy as np, math
O='/home/claude/r3d/hand/'; mode=sys.argv[1] if len(sys.argv)>1 else 'test'
s=reset(); d=np.load(O+'mesh.npz'); v,t=d['v'],d['t']
m=bpy.data.meshes.new('hand'); m.from_pydata(v.tolist(),[],t.tolist()); m.polygons.foreach_set('use_smooth',[True]*len(m.polygons)); hand=bpy.data.objects.new('hand',m); s.collection.objects.link(hand)
sm=hand.modifiers.new('s','SMOOTH'); sm.factor=.5; sm.iterations=4
sk=mat('skin',(.62,.33,.20),.46,0,Subsurface_Weight=.22,Subsurface_Radius=(.9,.35,.2),Subsurface_Scale=.08,Specular_IOR_Level=.35)
m.materials.append(sk); n=sk.node_tree; b=n.nodes['Principled BSDF']
# colour: warmer where the skin is thin and in the lines; paler on the pads
g=n.nodes.new('ShaderNodeNewGeometry'); r=n.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.40; e[0].color=(.36,.115,.065,1); e[1].position=.56; e[1].color=(.62,.33,.20,1); q=e.new(.49); q.color=(.53,.255,.15,1); n.links.new(g.outputs['Pointiness'],r.inputs[0])
no=n.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=3.2; no.inputs['Detail'].default_value=4; mr=n.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.86; mr.inputs[4].default_value=1.12; n.links.new(no.outputs[0],mr.inputs[0])
mx=n.nodes.new('ShaderNodeVectorMath'); mx.operation='SCALE'; n.links.new(r.outputs[0],mx.inputs[0]); n.links.new(mr.outputs[0],mx.inputs['Scale']); n.links.new(mx.outputs[0],b.inputs['Base Color'])
f=n.nodes.new('ShaderNodeTexVoronoi'); f.inputs['Scale'].default_value=95; bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.045; bp.inputs['Distance'].default_value=.02; n.links.new(f.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs[0],b.inputs['Normal'])
world((1,.95,.88),.38); light('AREA',(-3.2,-3.6,3.6),330,(1,.92,.80),1.3,target=(0,0,.6)); light('AREA',(3.6,-2.4,.2),70,(1,.82,.70),2,target=(0,0,.6)); light('AREA',(1.5,3,3),240,(1,.86,.66),1.2,target=(0,0,.8))
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; e=bpy.data.objects.new('c',c); e.rotation_euler=(PI/2,0,0); s.collection.objects.link(e); s.camera=e; c.ortho_scale=2.0; e.location=(.14,-6,.46)
if mode=='test': render(O+'t.png',400,680,24,alpha=True,exp=.1)
else: render(O+'hand.png',1000,1700,140,alpha=True,exp=.05)
