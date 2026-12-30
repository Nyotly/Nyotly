# a temple bell on its chain, and a wooden river boat seen from the side; both on nothing, for the page
import sys; sys.path.insert(0,'/home/claude/r3d'); from lib import *
W=sys.argv[1]; s=reset(); R.seed(2)
brass=mat('brass',(.88,.58,.22),.24,1,bump=(30,.05)); dk=mat('dk',(.30,.16,.05),.45,1)
if W=='bell':
    P=smoothprof([(.0005,1.72),(.10,1.70),(.13,1.62),(.10,1.55),(.20,1.50),(.42,1.40),(.52,1.20),(.56,.95),(.61,.60),(.70,.32),(.86,.12),(.98,.02),(.99,-.03),(.95,-.05),(.80,.05),(.60,.30),(.0005,1.2)],6); lathe('b',P,brass,96)
    for z,r,q in ((1.33,.475,.018),(1.27,.50,.010),(.66,.60,.020),(.60,.612,.010),(.26,.735,.020),(.10,.88,.014)): lathe('r',[(r-.02,z-q),(r+q,z-q*.6),(r+q*1.3,z),(r+q,z+q*.6),(r-.02,z+q)],brass,96)
    ball=spheremesh('ball',1,brass,12,8)
    for k in range(40): a=2*PI*k/40; inst(ball,(.585*math.cos(a),.585*math.sin(a),.78),sc=.022)
    for k in range(16):
        a=2*PI*k/16
        for j in range(7): t=j/6; inst(ball,((.560+.0*t)*math.cos(a+.16*math.sin(t*PI)),(.560)*math.sin(a+.16*math.sin(t*PI)),.88+.30*t),sc=.017); inst(ball,((.560)*math.cos(a-.16*math.sin(t*PI)),(.560)*math.sin(a-.16*math.sin(t*PI)),.88+.30*t),sc=.017)
    lathe('cl',smoothprof([(.0005,-.32),(.09,-.28),(.12,-.18),(.09,-.08),(.04,-.02),(.035,.9),(.0005,.9)],4),dk,24)
    for k in range(9):
        c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=.032; c.bevel_resolution=3; sp=c.splines.new('POLY'); n=28; sp.points.add(n-1); sp.use_cyclic_u=True
        for i in range(n):
            a=2*PI*i/n; x=.075*math.cos(a); z=.12*math.sin(a)+(.055 if math.sin(a)>0 else -.055); sp.points[i].co=(x if k%2 else 0,0 if k%2 else x,1.86+k*.255+z,1)
        c.materials.append(brass); s.collection.objects.link(bpy.data.objects.new('t',c))
    world((.10,.07,.06),1); light('AREA',(-3,-4,3.5),320,(1,.80,.55),2.2,target=(0,0,.8)); light('AREA',(3.5,-2,1.5),130,(.55,.65,1),1.6,target=(0,0,.8)); light('AREA',(0,3,3),240,(1,.6,.3),2,target=(0,0,1)); light('AREA',(0,-4,-1),60,(1,.5,.2),1,target=(0,0,.5)); cam((0,-14,1.72),(0,0,1.72),93); render('/home/claude/r3d/ghat/bell.png',620,1240,64,True,.35)
else:
    wood=ramp(mat('w',(.2,.1,.05),.5,bump=(14,.25)),[(.2,(.14,.05,.02)),(.55,(.27,.11,.045)),(.85,(.40,.19,.08))],sc=2.2,detail=10); red=mat('red',(.42,.03,.03),.5); go=mat('go',(.92,.60,.20),.35,.6)
    def hull(k,z0,z1,m,o=0):
        v=[];f=[];n=80;q=10
        for i in range(n+1):
            u=i/n*2-1; w=.78*(1-abs(u)**2.8)**.8+.01; sh=.62+.95*abs(u)**3.2; dp=-.42+.95*abs(u)**3.4
            for j in range(q+1): t=z0+(z1-z0)*j/q; v.append(((3.4+.12*t)*u,-(w*(.35+.65*math.sin(t*PI/2))+o),dp+(sh-dp)*t))
        for i in range(n):
            for j in range(q): a=i*(q+1)+j; f.append((a,a+q+1,a+q+2,a+1))
        return mesh(k,v,f,m)
    hull('h',0,1,wood)
    for z in (.30,.52,.74): hull('pl',z,z+.016,mat('l%s'%z,(.05,.02,.01),.9),.012)
    hull('band',.84,.95,red,.02); hull('g1',.80,.835,go,.03); hull('g2',.955,1.0,go,.035)
    mg=ramp(mat('mg',(1,.35,.02),.6),[(0,(.95,.20,.005)),(1,(1,.52,.03))],rnd=True); M=[marigold(mg,i) for i in range(3)]
    for k in range(9):
        a,b=-.86+k*.191,-.86+(k+1)*.191
        for i in range(12): t=i/12; u=a+(b-a)*t; w=.78*(1-abs(u)**2.8)**.8+.05; inst(M[i%3],(3.5*u,-w-.05,.62+.95*abs(u)**3.2-.05-.62*t*(1-t)),(PI/2+R.uniform(-.4,.4),R.uniform(-.4,.4),R.random()*6),.105)
    world((.55,.42,.40),.8); light('AREA',(-5,-5,4),900,(1,.72,.42),2.5,target=(0,0,.3)); light('AREA',(4,-4,1),160,(.7,.7,1),2,target=(0,0,.3)); cam((0,-30,.55),(0,0,.52),335); render('/home/claude/r3d/ghat/boat.png',1400,520,48,True,.2)
