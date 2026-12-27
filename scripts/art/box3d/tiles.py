import sys; sys.argv=['x']; sys.path.insert(0,'/home/claude/r3d'); sys.path.insert(0,'/home/claude/r3d/box')
from scene import *
s=reset(); o='/home/claude/r3d/box/'
def tile(n,m,e):
    p=mesh('p',[(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],[(0,1,2,3)],m,False); cam((0,0,9),(0,0,0),50); light('AREA',(-5,4,6),e,(1,.92,.8),3,target=(0,0,0)); world((1,.96,.9),.5); k=bpy.context.scene.camera.data; k.type='ORTHO'; k.ortho_scale=2.6; render(o+n+'.png',700,700,40); bpy.data.objects.remove(p,do_unlink=True)
tile('wood',wood('t',(.045,.026,.016),(.125,.070,.040),(.5,5,5),.6),900)
import json
for kind in 'pw':
    s,hi,ke,W,D=build(kind); w,h=(640,1388) if kind=='p' else (1280,720); s.render.resolution_x=w; s.render.resolution_y=h; R2={}
    for i in range(12,20):
        c=pose(kind,i/29,hi,ke,W,D); bpy.context.view_layer.update(); mw=hi.matrix_world; P=[world_to_camera_view(s,c,mw@Vector(q)) for q in((-W/2+.1,-D+.1,.08),(W/2-.1,-D+.1,.08),(W/2-.1,-.1,.08),(-W/2+.1,-.1,.08))]; R2[i]=[[round(p.x,4),round(1-p.y,4)] for p in P]
    json.dump(R2,open(f'{o}lid{kind}.json','w')); print(kind,R2)
