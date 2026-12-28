import sys,json; sys.path.insert(0,'/home/claude/r3d'); sys.path.insert(0,'/home/claude/r3d/box')
from scene import *
import scene
J={}
for kind in 'pw':
    HIT.clear(); s,hi,ke,W,D=build(kind); w,h=(640,1388) if kind=='p' else (1280,720); s.render.resolution_x=w; s.render.resolution_y=h; c=pose(kind,1,hi,ke,W,D); bpy.context.view_layer.update(); q=lambda x,y,z:(lambda p:[round(p.x,4),round(1-p.y,4)])(world_to_camera_view(s,c,Vector((x,y,z)))); o={}
    for k,(x,y,z,a,b) in HIT.items(): p,r=q(x-a/2,y+b/2,.35),q(x+a/2,y-b/2,.35); o[k]=[p[0],p[1],r[0],r[1]]
    x,y=HIT['couple'][:2]; o['oval']=[q(x-.215,y,.215),q(x+.215,y,.215),q(x-.215+.20,y+.295,.215)]; J[kind]=o
open('/home/claude/nyotly/public/engine/templates/heirloom-wedding-001/box.js','w').write('// Where each thing lies in the finished picture of the box (scripts/art/box3d/hits.py): left, top, right, bottom, as parts of the picture.\nexport const HIT = '+json.dumps(J)+';\n')
