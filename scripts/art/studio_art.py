# NYOTLY Studio artwork: draws every original picture, frame, divider, icon and texture and writes the library list.
# Run: python3 scripts/art/studio_art.py            Output: public/engine/studio/{art,tex}/ and library.json
# Add a picture: one more call to add(). Nothing in the editor needs to change; it reads library.json.
import json, math, os, random, glob
from math import cos, sin, pi
import numpy as np
from PIL import Image, ImageFilter
R='public/engine/studio/'; A=R+'art/'; T=R+'tex/'; os.makedirs(A,exist_ok=True); os.makedirs(T,exist_ok=True)
for f in glob.glob(A+'*'): os.remove(f)
LIB=[]
def add(id,name,cat,w,h,body,tags='',occ='',mono=False,defs=''):
    open(f'{A}{id}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{("<defs>"+defs+"</defs>") if defs else ""}{body}</svg>')
    LIB.append(dict(s=f'/engine/studio/art/{id}.svg',n=name,c=cat,w=w,h=h,t=tags,o=occ,**({'m':1} if mono else {})))
F=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def g(x,y,body,r=0,s=1): return f'<g transform="translate({F(x)} {F(y)}){f" rotate({F(r)})" if r else ""}{f" scale({s:.3g})" if s!=1 else ""}">{body}</g>'
def ring(n,fn,off=0): return ''.join(fn(i,off+360/n*i) for i in range(n))
def rot(a,b): return f'<g transform="rotate({F(a)})">{b}</g>'
def path(d,fill='none',st=None,sw=1,x=''): return f'<path d="{d}" fill="{fill}"'+(f' stroke="{st}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if st else '')+f'{x}/>'
def circ(x,y,r,c,x2=''): return f'<circle cx="{F(x)}" cy="{F(y)}" r="{F(r)}" fill="{c}"{x2}/>'
K='#000'
# ───── flowers (centre 0,0; about 100 across) in colourways
WAYS={'blush':dict(n='Blush',p=['#F6D9D3','#EDBDB5','#D98F8B'],c='#C9A24B',l=['#A9B79A','#7F9276']),
 'burgundy':dict(n='Burgundy',p=['#A83A50','#8D233D','#5F1228'],c='#D9A94E',l=['#7C8F6B','#51684A']),
 'ivory':dict(n='Ivory',p=['#FFFDF6','#F3EAD6','#D9C7A2'],c='#C9A24B',l=['#B7C0A0','#8C9A78']),
 'marigold':dict(n='Marigold',p=['#FBC34A','#F0972A','#CF6A17'],c='#8C3B12',l=['#7FA05A','#55793C']),
 'blue':dict(n='Dusty blue',p=['#D3DFEA','#A3BACF','#6D8AA6'],c='#E3C988',l=['#A7B8AC','#76897E']),
 'lilac':dict(n='Lilac',p=['#E9DDF3','#C9B1E0','#9A7ABF'],c='#E9C46A',l=['#A9BD98','#7D9670'])}
def rose(w):
    p=w['p']; b=''
    for n,r,c in((7,46,p[0]),(6,36,p[1])):
        b+=ring(n,lambda i,a:rot(a,path(f'M0 0C{-r*.62:.0f} {-r*.35:.0f} {-r*.55:.0f} {-r*1.05:.0f} 0 {-r}C{r*.55:.0f} {-r*1.05:.0f} {r*.62:.0f} {-r*.35:.0f} 0 0z',c,p[2],.8)),n*7)
    return b+circ(0,0,19,p[1])+path('M-13 2C-12-14 12-15 13 1 12 14-9 14-9 2-8-8 8-8 8 2 7 8-4 8-4 2','none',p[2],2.2)
def peony(w):
    p=w['p']; b=''
    for n,r,c,o in((9,48,p[1],0),(8,40,p[0],20),(7,30,p[1],5),(6,20,p[0],30)):
        b+=ring(n,lambda i,a:rot(a,path(f'M0 0C{-r*.45:.0f} {-r*.4:.0f} {-r*.42:.0f} {-r*.98:.0f} {-r*.12:.0f} {-r*.96:.0f}Q0 {-r*.82:.0f} {r*.12:.0f} {-r*.96:.0f}C{r*.42:.0f} {-r*.98:.0f} {r*.45:.0f} {-r*.4:.0f} 0 0z',c,p[2],.7)),o)
    return b+ring(9,lambda i,a:rot(a,circ(0,-7,2,w['c'])))+circ(0,0,4,w['c'])
def daisy(w,n=12):
    p=w['p']; return ring(n,lambda i,a:rot(a,path('M0 0C-11-14-10-44 0-47 10-44 11-14 0 0z',p[i%2],p[2],.7)+path('M0-14V-36','none',p[2],.7)))+circ(0,0,11,w['c'])+ring(8,lambda i,a:rot(a,circ(0,-7,1.6,p[2])))
def merry(w):
    p=w['p']; b=''
    for n,r in((16,46),(14,38),(12,29),(10,20),(7,11)): b+=ring(n,lambda i,a:rot(a,path(f'M0 {-r*.5:.0f}C{-r*.26:.0f} {-r*.7:.0f} {-r*.24:.0f} {-r:.0f} 0 {-r*.94:.0f}C{r*.24:.0f} {-r:.0f} {r*.26:.0f} {-r*.7:.0f} 0 {-r*.5:.0f}z',p[(n//2+i)%2],p[2],.6)),n*5)
    return circ(0,0,38,p[1])+b+circ(0,0,5,p[2])
def jasmine(w):
    p=w['p']; return ring(5,lambda i,a:rot(a,path('M0 0C-20-12-18-40 0-46 18-40 20-12 0 0z',p[0],p[2],.9)+path('M0-6V-30','none',p[1],1.4)))+circ(0,0,6,w['c'])
def lotus(w,s=1):
    p=w['p']; b=''
    for a,c,l in((-68,p[2],48),(68,p[2],48),(-46,p[1],54),(46,p[1],54),(-24,p[0],58),(24,p[0],58),(0,p[1],62)): b+=rot(a,path(f'M0 0C-17-14-15-{l-14} 0-{l} 15-{l-14} 17-14 0 0z',c,p[2],.9))
    return g(0,24,b+path('M-34 2Q0 16 34 2Q18 14 0 14T-34 2z',w['l'][1]))
FL={'rose':rose,'peony':peony,'daisy':daisy,'marigold':merry,'jasmine':jasmine,'lotus':lotus}
def leaf(w,l=60,k=0): return path(f'M0 0C{-l*.3:.0f} {-l*.3:.0f} {-l*.22:.0f} {-l*.8:.0f} 0 {-l}C{l*.22:.0f} {-l*.8:.0f} {l*.3:.0f} {-l*.3:.0f} 0 0z',w['l'][k])+path(f'M0 0V{-l*.85:.0f}','none',w['l'][1-k] if k==0 else '#ffffff55',1)
def sprig(w,n=6,l=120,s=1):
    b=path(f'M0 0Q8 {-l/2:.0f} 0 {-l}','none',w['l'][1],1.8)
    for i in range(n):
        y=-l*(i+1)/(n+.6); 
        for sd in(-1,1): b+=g(sin(pi*-y/l)*4,y,leaf(w,30-i*2,(i+(sd>0))%2),sd*(58-i*3))
    return b+g(0,-l,leaf(w,24,0))
def bud(w): return path('M0 0V26','none',w['l'][1],2)+path('M0 4C-12 0-9-20 0-24 9-20 12 0 0 4z',w['p'][1],w['p'][2],.8)+path('M-7 3Q0-8 7 3Q0 8-7 3z',w['l'][1])
for k,w in WAYS.items():
    N=w['n']; o='wedding birthday baby' if k!='marigold' else 'wedding puja festivals'
    for fk,fn in FL.items():
        if (k,fk) in(('blue','marigold'),('ivory','marigold'),('lilac','marigold'),('blush','marigold'),('marigold','jasmine'),('burgundy','jasmine'),('marigold','peony')): continue
        add(f'{fk}-{k}',f'{fk.title()} · {N}','florals',108,108,g(54,54,fn(w)),f'flower {fk} bloom {k}',o)
    a,b_,c=(merry,jasmine,daisy) if k=='marigold' else (rose,peony,jasmine)
    corner=''.join(g(x,y,sprig(w,6,130),r) for x,y,r in((70,60,95),(60,70,172),(60,60,135),(40,90,195),(90,40,70)))+g(170,34,bud(w),75)+g(36,176,bud(w),190)+g(66,66,b_(w),0,1.15)+g(128,50,a(w),12,.78)+g(50,128,a(w),-20,.78)+g(100,102,c(w),0,.5)+g(172,58,c(w),10,.42)+g(24,170,c(w),30,.42)
    add(f'corner-{k}',f'Corner bouquet · {N}','florals',250,250,corner,f'corner bouquet flowers {k}',o)
    top=''.join(g(190+dx,56,sprig(w,7,150),r) for dx,r in((-10,-92),(10,92),(-30,-112),(30,112),(-20,-70),(20,70)))+g(190,62,b_(w),0,1.1)+g(130,58,a(w),-10,.8)+g(250,58,a(w),10,.8)+g(92,46,c(w),0,.46)+g(288,46,c(w),20,.46)+g(160,96,c(w),0,.42)+g(220,96,c(w),30,.42)
    add(f'swag-{k}',f'Flower swag · {N}','florals',380,140,top,f'swag garland header top flowers {k}',o)
    wr=ring(22,lambda i,a:rot(a,g(0,-138,leaf(w,44,i%2),78 if i%2 else 102)))+ring(6,lambda i,a:rot(a,g(0,-138,(a_:=[rose,jasmine,peony] if k!='marigold' else [merry,jasmine,daisy])[i%3](w),-a,.52 if i%2==0 else .42)),20)
    add(f'wreath-{k}',f'Wreath · {N}','florals',340,340,g(170,170,wr),f'wreath circle ring frame flowers {k}',o)
    bq=''.join(g(100,190,sprig(w,6,150),r) for r in(-38,-18,0,18,38))+g(100,96,b_(w),0,1.05)+g(56,116,a(w),-10,.72)+g(146,114,a(w),10,.72)+g(82,58,c(w),0,.5)+g(126,52,c(w),0,.46)+path('M84 176Q100 186 116 176L122 236Q100 244 78 236z',w['p'][0],w['p'][2],1)+path('M80 190Q100 202 120 190','none',w['c'],4)
    add(f'bouquet-{k}',f'Bouquet · {N}','florals',200,250,bq,f'bouquet posy flowers {k}',o)
    add(f'sprig-{k}',f'Leaf sprig · {N}','botanicals',90,160,g(45,152,sprig(w,7,140)),f'leaf branch greenery {k}',o)
# ───── botanicals (one colour: any colour can be chosen)
def m_sprig(n,l,kind):
    b=path(f'M0 0Q{l*.06:.0f} {-l/2:.0f} 0 {-l}','none',K,2)
    for i in range(n):
        y=-l*(i+.8)/(n+.2); s=1-.5*i/n
        for sd in(-1,1):
            q={'olive':path('M0 0C-6-8-5-24 0-30 5-24 6-8 0 0z',K),'round':circ(0,-13,10,K),'fern':path('M0 0Q-4-20 0-40 4-20 0 0z',K),'line':path('M0 0C-9-9-8-25 0-32 8-25 9-9 0 0zM0 0V-22','none',K,1.4),'berry':path('M0 0V-18','none',K,1.4)+circ(0,-22,5,K)}[kind]
            b+=g(sin(-y/l*pi)*l*.03,y,q,sd*(62 if kind!='fern' else 74),s)
    return b
for kd,nm,n in(('olive','Olive branch',7),('round','Eucalyptus',7),('fern','Fern',14),('line','Line leaves',7),('berry','Berry branch',8)):
    add(f'leaf-{kd}',nm,'botanicals',100,200,g(50,194,m_sprig(n,180,kd)),'leaf branch greenery outline','wedding baby',True)
    v=g(200,20,g(0,0,m_sprig(n,180,kd),-86)+g(0,0,m_sprig(n,180,kd),86))
    add(f'garland-{kd}',f'{nm} divider','dividers',400,60,g(0,10,v),'leaf divider garland','wedding baby',True)
    wr=ring(26 if kd!='fern' else 40,lambda i,a:rot(a,g(0,-130,{'olive':path('M0 0C-6-8-5-24 0-30 5-24 6-8 0 0z',K),'round':circ(0,-11,8,K),'fern':path('M0 0Q-4-20 0-36 4-20 0 0z',K),'line':path('M0 0C-9-9-8-25 0-32 8-25 9-9 0 0z','none',K,1.4),'berry':path('M0 0V-16','none',K,1.4)+circ(0,-20,4.5,K)}[kd],40 if i%2 else 130)))+f'<circle r="130" fill="none" stroke="{K}" stroke-width="1.6"/>'
    add(f'wreath-{kd}',f'{nm} wreath','frames',330,330,g(165,165,wr),'wreath circle frame leaves','wedding baby',True)
bl='M0 0C-46-40-40-150 0-190C40-150 46-40 0 0z'
add('banana-leaf','Banana leaf','botanicals',110,210,g(55,204,path(bl,'#5E8C46')+path('M0 0V-180','none','#CFE0A6',3)+''.join(path(f'M0 {-20-i*13}Q{s*20} {-32-i*13} {s*34} {-44-i*13}','none','#7FAE5E',1.4) for i in range(10) for s in(-1,1))),'south indian leaf kerala tamil','wedding puja housewarming')
add('mango-toran','Mango leaf toran','botanicals',400,90,path('M0 8Q100 26 200 8T400 8','none','#B78A42',3)+''.join(g(16+i*26.300,10+6*sin(i*pi/3.8),path('M0 0C-11 12-9 50 0 66 9 50 11 12 0 0z','#4F7F3A' if i%2 else '#6B9A4C')+path('M0 4V56','none','#CFE0A6',1)+circ(0,0,7,'#F0972A')+circ(0,0,3.500,'#FBC34A')) for i in range(15)),'toran bandanwar door mango leaves marigold','wedding puja housewarming festivals')
add('marigold-toran','Marigold toran','florals',400,130,''.join(''.join(g(20+i*60+0,8+j*13,circ(0,0,8,['#F0972A','#FBC34A','#E8781E'][j%3])+circ(-2,-2,3,'#FFE7A6')) for j in range([4,7,9,8,9,7,4][i])) for i in range(7))+''.join(circ(x,6+7*abs(sin((x-20)/60*pi)),6.500,'#F0972A' if (x//10)%2 else '#FBC34A') for x in range(4,400,10)),'toran garland marigold genda haldi','wedding puja housewarming festivals')
add('tulsi','Tulsi','botanicals',120,150,path('M36 108h48l-6 36H42z','#B4552A')+path('M32 102h56v9H32z','#C96A3A')+''.join(g(60,104,sprig(WAYS['marigold'],5,h),r) for r,h in((-30,70),(-12,86),(0,94),(14,84),(32,68))),'plant pot tulsi vrindavan','puja housewarming')
# ───── mandalas
def mandala(seed,layers):
    rnd=random.Random(seed); b=''; r=150; 
    for q in layers:
        n,kind,r2=q; h=r-r2
        S={'petal':f'M0 {-r2}C{-h*.62:.0f} {-r2-h*.3:.0f} {-h*.4:.0f} {-r+h*.2:.0f} 0 {-r}C{h*.4:.0f} {-r+h*.2:.0f} {h*.62:.0f} {-r2-h*.3:.0f} 0 {-r2}z','loop':f'M{-r2*sin(pi/n):.1f} {-r2*cos(pi/n):.1f}Q0 {-r*1.06:.0f} {r2*sin(pi/n):.1f} {-r2*cos(pi/n):.1f}','leaf':f'M0 {-r2}Q{-h*.34:.0f} {-(r+r2)/2:.0f} 0 {-r}Q{h*.34:.0f} {-(r+r2)/2:.0f} 0 {-r2}z','tri':f'M{-r2*sin(pi/n):.1f} {-r2*cos(pi/n):.1f}L0 {-r}L{r2*sin(pi/n):.1f} {-r2*cos(pi/n):.1f}'}
        if kind=='dot': b+=ring(n,lambda i,a:rot(a,circ(0,-(r+r2)/2,min(h*.34,pi*r/n*.55),K)))
        elif kind=='line': b+=f'<circle r="{r-2}" fill="none" stroke="{K}" stroke-width="1.6"/><circle r="{r2+2}" fill="none" stroke="{K}" stroke-width="1"/>'
        else:
            b+=ring(n,lambda i,a:rot(a,path(S[kind],'none',K,1.7)+(circ(0,-(r2+h*.45),h*.09+.8,K) if kind in('petal','loop') else '')+(path(f'M0 {-r2-h*.18:.0f}V{-r+h*.3:.0f}','none',K,1.1) if kind=='petal' else '')))
        r=r2
    return b+circ(0,0,max(3,r*.4),K)
MS=[('Lotus mandala',[(24,'dot',142),(16,'petal',100),(16,'line',92),(16,'loop',64),(8,'petal',26),(8,'dot',14)]),('Lace mandala',[(32,'loop',130),(32,'dot',122),(32,'line',116),(24,'leaf',84),(12,'petal',44),(12,'loop',22)]),('Sun mandala',[(36,'tri',122),(36,'line',114),(18,'petal',72),(18,'dot',62),(9,'petal',20)]),('Kolam mandala',[(8,'petal',86),(16,'dot',78),(8,'loop',50),(8,'leaf',16)]),('Peacock mandala',[(20,'petal',104),(40,'dot',96),(20,'line',90),(10,'petal',46),(20,'loop',30),(10,'leaf',10)]),('Fine mandala',[(48,'leaf',126),(48,'line',120),(24,'loop',98),(24,'petal',62),(12,'loop',40),(12,'leaf',12)]),('Star mandala',[(12,'tri',104),(12,'petal',66),(24,'dot',58),(12,'tri',30),(6,'petal',8)]),('Jasmine mandala',[(10,'petal',92),(10,'loop',74),(30,'dot',66),(10,'petal',30),(10,'dot',18)])]
for i,(n,l) in enumerate(MS):
    m=mandala(i,l); add(f'mandala-{i+1}',n,'mandalas',310,310,g(155,155,m),'mandala round rangoli henna mehendi','wedding puja festivals',True)
    if i in(0,1,4,5): add(f'mandala-half-{i+1}',f'{n}, half','mandalas',310,157,f'<g clip-path="url(#h)">{g(155,155,m)}</g>','half mandala top bottom edge','wedding puja festivals',True,'<clipPath id="h"><path d="M0 0h310v157H0z"/></clipPath>')
    if i in(1,5): add(f'mandala-corner-{i+1}',f'{n}, corner','mandalas',157,157,f'<g clip-path="url(#h)">{g(0,0,m)}</g>','corner mandala','wedding puja festivals',True,'<clipPath id="h"><path d="M0 0h157v157H0z"/></clipPath>')
# ───── Indian motifs
pz='M50 150C10 150-6 110 8 78 20 48 58 40 62 12 90 40 96 78 90 106 84 134 72 150 50 150z'
add('paisley-1','Paisley, line','motifs',100,160,path(pz,'none',K,2.6)+g(9,17,path(pz,'none',K,2,' transform="scale(.8)"'))+g(19,36,path(pz,'none',K,2.600,' transform="scale(.58)"'))+g(48,112,ring(8,lambda i,a:rot(a,path('M0 0Q-5-9 0-16 5-9 0 0z',K))))+''.join(circ(x,y,2.600,K) for x,y in((56,62),(62,50),(65,38),(46,74))),'paisley ambi kairi mango','wedding puja',True)
add('paisley-2','Paisley, solid','motifs',100,160,f'<path fill-rule="evenodd" d="{pz}M50 138C22 138 8 108 20 84 28 66 54 58 62 40 78 60 82 84 78 104 74 126 66 138 50 138z" fill="{K}"/>'+g(48,106,ring(10,lambda i,a:rot(a,path('M0-6Q-6-14 0-24 6-14 0-6z',K)))+circ(0,0,4,K)),'paisley ambi kairi mango','wedding puja',True)
def feather(s=1): return path('M0 0Q6-50 0-96','none',"#3F6B4C",2)+path('M0-60C-26-70-28-120 0-140 28-120 26-70 0-60z','#3E8F7A')+path('M0-72C-18-80-18-114 0-128 18-114 18-80 0-72z','#C9A24B')+path('M0-78C-13-84-13-108 0-118 13-108 13-84 0-78z','#1F6F8B')+path('M0-84Q-9-92 0-104 9-92 0-84z','#1B2F5B')+''.join(path(f'M0 {-10-i*8}Q{sd*12} {-18-i*8} {sd*20} {-34-i*7}','none','#6DA57F',1.2) for i in range(7) for sd in(-1,1))
add('peacock-feather','Peacock feather','peacocks',80,160,g(40,152,feather()),'peacock mor pankh feather krishna','wedding puja festivals')
add('peacock-feathers','Peacock feather fan','peacocks',260,180,''.join(g(130,172,feather(),r) for r in(-60,-40,-20,60,40,20,0)),'peacock mor pankh feathers','wedding puja festivals')
pk=path('M88 150C60 146 56 116 74 98 88 84 84 66 78 52 74 40 84 28 96 32 106 36 106 48 100 60 96 76 112 88 122 104 134 126 118 152 88 150z','#1F6F8B')+path('M78 46L64 52 78 54z','#C9A24B')+circ(88,42,2.6,'#fff')+circ(88,42,1.3,K)+''.join(path(f'M{92+i*3} 32Q{92+i*7} 18 {90+i*9} 10','none','#1F6F8B',1.4)+circ(90+i*9,9,3,'#C9A24B') for i in(-1,0,1))+path('M84 108Q104 106 112 128 96 140 82 126z','#C9A24B')+path('M88 114Q102 112 106 126 96 132 88 124z','#8D233D')+path('M88 150v16M98 150v16M80 168h12M92 168h12','none','#8C6424',2.4)
tail=''.join(g(118,128,g(0,0,feather(),0,1.02),r) for r in(60,72,84,96,108,120))
add('peacock','Peacock','peacocks',280,190,g(0,0,tail)+pk,'peacock mor bird','wedding puja festivals')
add('peacock-line','Peacock, line','peacocks',240,200,path('M80 160C50 154 48 122 66 104 82 88 76 70 70 56 66 42 78 30 90 36 98 42 98 54 92 64 88 80 102 92 112 108','none',K,2.6)+path('M70 50L56 56 70 58','none',K,2)+circ(80,46,2.4,K)+''.join(path(f'M100 130Q{150+i*6} {150-i*26} {206-i*12} {150-i*28}','none',K,1.8)+g(212-i*12,148-i*28,f'<ellipse rx="11" ry="8" fill="none" stroke="{K}" stroke-width="1.800"/><circle r="3" fill="{K}"/>') for i in range(5))+path('M80 160Q120 170 100 130','none',K,2.4)+path('M80 160v20M92 158v22','none',K,2)+''.join(path(f'M{84+i*4} 36L{84+i*10} 16','none',K,1.4)+circ(84+i*10,14,2.6,K) for i in(-1,0,1)),'peacock mor bird outline','wedding puja',True)
lo='M0 0C-15-14-14-40 0-54 14-40 15-14 0 0z'
add('lotus-line','Lotus, line','lotus',160,100,g(80,84,''.join(rot(a,path(lo.replace('54',str(l)),'none',K,2.2)) for a,l in((-74,58),(74,58),(-50,62),(50,62),(-25,68),(25,68),(0,72)))+path('M-50 6Q0 18 50 6','none',K,2.2)),'lotus kamal flower outline','puja wedding',True)
add('lotus-solid','Lotus, solid','lotus',160,100,g(80,82,''.join(rot(a,path(lo.replace('54',str(l)),K)) for a,l in((-76,54),(76,54),(-48,60),(48,60),(0,70)))+''.join(rot(a,path(f'M0-8V-{l}','none','#fff',0)) for a,l in((0,1),))+path('M-46 8Q0 22 46 8Q0 14-46 8z',K)),'lotus kamal flower','puja wedding',True)
for k in('blush','lilac','marigold'):
    w=WAYS[k]; add(f'lotus-pond-{k}',f'Lotus pond · {w["n"]}','lotus',380,130,''.join(g(x,y,f'<ellipse rx="{r}" ry="{r*.26:.0f}" fill="{w["l"][i%2]}"/>'+path(f'M0 0L{r*.9:.0f} {r*.1:.0f}','none',w['l'][1],1.4)) for i,(x,y,r) in enumerate(((60,112,56),(330,114,48),(190,118,70),(130,104,34),(262,102,40))))+g(190,62,lotus(w),0,1.2)+g(84,78,lotus(w),-6,.8)+g(300,80,lotus(w),6,.76)+path('M250 100V74','none',w['l'][1],2)+g(250,66,bud(w),0,.8),'lotus pond water lily header footer','puja wedding festivals')
# ───── wedding ornaments & sacred
G1='<linearGradient id="g" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#F6DFA4"/><stop offset=".5" stop-color="#C99A48"/><stop offset="1" stop-color="#8C6424"/></linearGradient>'; GO='url(#g)'
def gold(id,name,cat,w,h,b,t,o): add(id,name,cat,w,h,b,t,o,False,G1)
flame='<path d="M0 0C-10-8-8-22 0-36 8-22 10-8 0 0z" fill="#F4B740"/><path d="M0-3C-5-8-4-15 0-22 4-15 5-8 0-3z" fill="#FFF3C4"/>'
gold('diya','Diya','religious',130,96,g(65,56,f'<ellipse cx="0" cy="-16" rx="26" ry="28" fill="#F9D98A" opacity=".35"/>'+flame)+path('M8 52h114c0 22-24 38-57 38S8 74 8 52z','#B4552A')+path('M8 52h114','none',GO,6)+''.join(circ(24+i*16.4,68+6*sin(i/5*pi),3,'#F6DFA4') for i in range(6)),'diya lamp deepak diwali light','puja festivals housewarming')
gold('kalash','Kalash','religious',120,170,''.join(g(60,66,path('M0 0C-12-16-10-46 0-58 10-46 12-16 0 0z','#5E8C46' if a%36 else '#7FAE5E')+path('M0-4V-48','none','#CFE0A6',1),a) for a in(-64,-36,36,64,0))+f'<ellipse cx="60" cy="46" rx="20" ry="25" fill="#8A5A34"/>'+path('M54 24Q60 14 66 24','none','#6B4224',3)+path('M36 66h48l-5 14c20 8 27 26 23 44-4 20-20 34-42 34s-38-14-42-34c-4-18 3-36 23-44z',GO)+path('M20 108Q60 126 100 108','none','#8D233D',5)+path('M60 104v30M46 112q14 14 28 0','none','#8D233D',2)+path('M36 66h48','none','#8C6424',4)+path('M40 158h40l6 8H34z','#8C6424'),'kalash pot coconut auspicious','puja wedding housewarming')
gold('temple-bell','Temple bell','religious',90,130,path('M45 4v18','none',GO,4)+circ(45,24,7,GO)+path('M18 94C28 80 22 34 45 30 68 34 62 80 72 94z',GO)+path('M12 94h66','none','#8C6424',7)+circ(45,106,8,'#8C6424')+path('M28 76h34M31 58h28','none','#8C6424',2),'bell ghanti temple','puja')
gold('hanging-bells','Hanging bells','ornaments',200,150,path('M0 6H200','none',GO,4)+''.join(g(20+i*40,6,path(f'M0 0V{[60,88,104,88,60][i]}','none',GO,1.8)+g(0,[60,88,104,88,60][i],path('M-12 24C-6 16-9 2 0 0 9 2 6 16 12 24z',GO)+circ(0,28,4,'#8C6424'))) for i in range(5)),'bells hanging door','puja wedding housewarming')
gold('rings','Wedding rings','ornaments',150,100,f'<circle cx="56" cy="60" r="32" fill="none" stroke="{GO}" stroke-width="7"/><circle cx="94" cy="60" r="32" fill="none" stroke="{GO}" stroke-width="7"/>'+path('M44 20h24l8 9-20 18-20-18z','#E8F2F8','#9FB8C8',1.2)+path('M36 29h40M44 20l6 9 6 18 6-18 6-9','none','#9FB8C8',1),'rings engagement sagai ring ceremony','wedding')
gold('shehnai','Shehnai','ornaments',180,110,path('M10 92 L132 34 140 50 18 98z','#6B3A1F')+path('M132 34C146 22 160 12 172 10 176 34 168 56 156 72 150 60 146 52 140 50z',GO)+''.join(circ(36+i*16,83-i*7.600,2.800,'#F6DFA4') for i in range(6))+path('M10 92L2 98','none',GO,4)+path('M92 56q4 26-4 44M96 54q12 24 8 44','none','#8D233D',2.400),'shehnai music baraat','wedding')
gold('dhol','Dhol','ornaments',150,110,f'<g transform="rotate(-14 75 55)">'+path('M28 24Q75 8 122 24V86Q75 102 28 86z','#A33B2A')+''.join(path(f'M28 {30+i*14}L122 {44+i*14}M28 {44+i*14}L122 {30+i*14}','none','#F6DFA4',1.5) for i in range(4))+f'<ellipse cx="28" cy="55" rx="12" ry="31" fill="#FBEFD9" stroke="{GO}" stroke-width="5"/><ellipse cx="122" cy="55" rx="12" ry="31" fill="#FBEFD9" stroke="{GO}" stroke-width="5"/></g>'+path('M4 24 34 46M146 8 120 34','none','#8C6424',4),'dhol drum sangeet baraat','wedding festivals')
gold('elephant','Festive elephant','ornaments',200,170,path('M46 70C50 40 86 28 122 32 160 36 178 62 176 96V150H150V120Q126 128 104 120V150H78V112C62 112 52 104 48 96 44 112 40 130 24 134 16 136 12 128 18 124 32 118 34 96 46 70z','#8C8FA3')+path('M80 50C62 54 58 92 76 100 94 100 98 60 80 50z','#A5A8BA')+circ(56,72,3,K)+path('M40 92Q34 104 24 104','none','#FFF6E2',5)+path('M100 34H156V92Q128 104 100 92z','#8D233D')+path('M100 34H156V92Q128 104 100 92z','none',GO,4)+g(128,62,ring(8,lambda i,a:rot(a,path('M0-4Q-5-11 0-18 5-11 0-4z','#F6DFA4'))))+path('M44 62Q56 44 76 44L72 56Q58 58 50 72z',GO)+path('M176 90q12 20 4 40','none','#8C8FA3',5)+''.join(path(f'M{x} 146h22','none',GO,4) for x in(80,152)),'elephant hathi baraat royal','wedding')
gold('doli','Palki','ornaments',220,150,path('M4 50Q110 20 216 50','none','#6B3A1F',6)+path('M60 52Q110 6 160 52z','#A33B2A')+path('M60 52Q110 6 160 52','none',GO,4)+path('M66 52h88v70H66z','#8D233D')+path('M78 60h64v54H78z','#FBEFD9')+path('M78 60q32 26 0 54M142 60q-32 26 0 54','#D9435A')+path('M60 122h100','none',GO,7)+circ(110,18,6,GO)+''.join(circ(66+i*11,56,3.500,'#FBC34A') for i in range(9)),'doli palki bride vidaai','wedding')
gold('lantern','Hanging lantern','ornaments',80,190,path('M40 0V50','none',GO,2)+path('M28 50h24l10 18H18z',GO)+path('M20 68h40l6 56H14z','#FBE3A8')+path('M20 68h40l6 56H14zM40 68v56M30 68l-3 56M50 68l3 56','none',GO,3)+g(40,116,flame)+path('M14 124h52l-10 14H24z',GO)+path('M40 138v14','none',GO,2)+path('M34 152h12l3 34H31z','#8D233D'),'lantern lamp hanging fanoos','wedding festivals puja')
from fontTools.ttLib import TTFont
def glyph(ch):
    import subprocess
    for f in subprocess.run(['fc-list',f':charset={ord(ch):x}','file'],capture_output=True,text=True).stdout.split('\n'):
        f=f.strip().rstrip(':')
        if not f.endswith(('.ttf','.otf')): continue
        from fontTools.pens.svgPathPen import SVGPathPen; from fontTools.pens.boundsPen import BoundsPen
        t=TTFont(f); gs=t.getGlyphSet(); n=t.getBestCmap().get(ord(ch))
        if not n: continue
        p=SVGPathPen(gs); gs[n].draw(p); b=BoundsPen(gs); gs[n].draw(b)
        if b.bounds: print(ch,'from',f); return p.getCommands(),b.bounds
GL=[]
for ch,i,n,t,o in(('ॐ','om','Om','om aum hindu','puja'),('☪','crescent-star','Crescent & star','islamic nikah eid moon','wedding festivals'),('☬','khanda','Khanda','sikh anand karaj gurpurab','wedding puja'),('✝','cross','Cross','christian church baptism','wedding baby'),('☸','dharma-wheel','Dharma wheel','buddhist','puja wedding')):
    q=glyph(ch)
    if q:
        d,(x0,y0,x1,y1)=q; s=140/max(x1-x0,y1-y0); w,h=(x1-x0)*s+12,(y1-y0)*s+12
        add(i,n,'religious',round(w),round(h),f'<path transform="translate({6-x0*s:.2f} {6+y1*s:.2f}) scale({s:.5f} {-s:.5f})" d="{d}" fill="{K}"/>',t,o,True)
add('temple','Temple','religious',150,170,path('M75 6v14M75 8l16 6-16 5','none',K,2)+path('M75 20C66 44 52 56 48 92H102C98 56 84 44 75 20z',K)+path('M36 96h78v10H36zM42 110h66v44H42zM28 158h94v8H28z',K)+path('M64 154v-26a11 11 0 0 1 22 0v26z','#fff',None,1,' fill-opacity="0"'),'temple mandir','puja',True)
add('mosque','Mosque','religious',200,150,path('M100 4v14',"none",K,2)+path('M100 20C70 40 62 54 62 74H138C138 54 130 40 100 20zM40 78h120v62H40zM16 46h12v94H16zM172 46h12v94h-12zM14 40l8-22 8 22zM170 40l8-22 8 22z',K),'mosque masjid nikah eid','wedding festivals',True)
add('church','Church','religious',150,160,path('M75 2v26M66 11h18','none',K,4)+path('M75 28 98 58V84L134 104V154H88V126a13 13 0 0 0-26 0V154H16V104L52 84V58z',K),'church chapel','wedding baby',True)
add('conch','Shankh','religious',130,100,path('M10 56C22 30 54 16 86 24 112 30 124 48 118 60 108 80 66 88 40 78 26 74 14 68 10 56zM10 56Q2 54 2 48M44 30q-8 24 4 48M62 24q-10 28 4 58M82 24q-10 28 2 54M100 30q-6 22 0 40','none',K,2.600),'shankh conch vishnu satyanarayan','puja',True)
# ───── dividers (one colour)
D=[('Line & diamond',path('M10 20H176M224 20H390','none',K,1.5)+path('M200 8 212 20 200 32 188 20z',K)+circ(180,20,2.500,K)+circ(220,20,2.500,K)),('Dots',''.join(circ(20+i*18.900,20,4.500-abs(i-9.500)*.36,K) for i in range(20))),('Scroll',path('M200 20C180 4 164 6 166 18 168 28 182 24 178 16M200 20C220 4 236 6 234 18 232 28 218 24 222 16M166 20C130 34 90 8 20 20M234 20C270 34 310 8 380 20','none',K,1.900)+circ(200,20,4,K)),('Lotus line',path('M10 26H164M236 26H390','none',K,1.500)+g(200,30,''.join(rot(a,path('M0 0C-6-6-6-18 0-24 6-18 6-6 0 0z','none',K,1.700)) for a in(-72,-36,0,36,72)))),('Double line',path('M20 16H380','none',K,2.400)+path('M60 24H340','none',K,1)),('Beads',path('M10 20H390','none',K,1)+''.join(circ(110+i*20,20,3+(i%3==0)*3,K) for i in range(10))),('Arrow flourish',path('M200 20H40M200 20H360M40 20l12-8M40 20l12 8M360 20l-12-8M360 20l-12 8','none',K,1.700)+''.join(path(f'M{200+s*(24+i*20)} 20l{s*8}-9M{200+s*(24+i*20)} 20l{s*8} 9','none',K,1.400) for i in range(4) for s in(-1,1))+circ(200,20,5,K)),('Waves',path('M20 20'+'q10-14 20 0t20 0'*9,'none',K,1.900)),('Hearts',path('M20 20H168M232 20H380','none',K,1.300)+path('M200 32C184 21 183 14 187 10S198 8 200 14C202 8 209 6 213 10S216 21 200 32z',K)),('Stars',path('M20 20H164M236 20H380','none',K,1.200)+''.join(g(x,20,ring(4,lambda i,a:rot(a,path(f'M0 0L-{r*.2:.1f}-{r*.2:.1f} 0-{r} {r*.2:.1f}-{r*.2:.1f}z',K)))) for x,r in((200,15),(178,7),(222,7)))),('Temple border',''.join(path(f'M{10+i*20} 34h20l-10-24z',K) for i in range(19))),('Paisley row',path('M20 36H380','none',K,1.200)+''.join(g(44+i*39,8,path(pz,K,None,1,' transform="scale(.17)"')) for i in range(8))),('Greek key',path('M10 32'+'v-22h22v14h-10'*0+''.join(f'M{10+i*32} 32V8H{34+i*32}V24H{20+i*32}V16' for i in range(12)),'none',K,2)),('Ribbon curl',path('M20 20C80-6 120 46 200 20S320-6 380 20','none',K,2.600)+path('M20 24C80-2 120 50 200 24S320-2 380 24','none',K,1))]
for i,(n,b) in enumerate(D): add(f'divider-{i+1}',n,'dividers',400,40,b,'divider line separator ornament','',True)
# ───── frames & corners (one colour)
def fr(id,n,b,w=300,h=420,t='',o=''): add('frame-'+id,n,'frames',w,h,b,'frame border '+t,o,True)
def rc(x,y,w,h,r=0,s=1.6): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{K}" stroke-width="{s}"/>'
def four(c,w=300,h=420): return c+f'<g transform="translate({w} 0) scale(-1 1)">{c}</g><g transform="translate(0 {h}) scale(1 -1)">{c}</g><g transform="translate({w} {h}) scale(-1 -1)">{c}</g>'
fr('double','Double line',rc(6,6,288,408,0,3)+rc(15,15,270,390,0,1))
fr('round','Rounded',rc(6,6,288,408,26,2.4)+rc(14,14,272,392,20,1))
fr('deco','Art deco',rc(18,18,264,384,0,1.4)+four(path('M6 70V6H70M6 54H54V6M6 38H38V6','none',K,1.800)),t='deco')
fr('notch','Notched corners',path('M34 6H266A28 28 0 0 0 294 34V386A28 28 0 0 0 266 414H34A28 28 0 0 0 6 386V34A28 28 0 0 0 34 6z','none',K,2.200)+path('M42 14H258A28 28 0 0 0 286 42V378A28 28 0 0 0 258 406H42A28 28 0 0 0 14 378V42A28 28 0 0 0 42 14z','none',K,1))
fr('scallop','Scalloped',path('M12 12'+'a10.6 10.600 0 0 1 21.230 0'*13+'a11 11 0 0 1 0 22'*18+'a10.600 10.600 0 0 1-21.230 0'*13+'a11 11 0 0 1 0-22'*18+'z','none',K,1.900),300,420,'lace')
fr('corners','Fine corners',four(path('M8 80V8H80','none',K,2)+path('M16 60V16H60M16 34C28 34 34 28 34 16','none',K,1.200)+circ(16,16,3.500,K)))
fr('leafy','Leaf corners',rc(14,14,272,392,0,1.200)+four(g(14,14,g(0,0,m_sprig(6,90,'olive'),92,.95)+g(0,0,m_sprig(6,90,'olive'),178,.95)+circ(0,0,6,K))),t='leaf botanical',o='wedding baby')
fr('henna','Henna border',rc(8,8,284,404,0,2)+rc(26,26,248,368,0,1.200)+''.join(circ(17,30+i*18,3.400,K)+circ(283,30+i*18,3.400,K) for i in range(21))+''.join(circ(30+i*17.140,17,3.400,K)+circ(30+i*17.140,403,3.400,K) for i in range(15)),t='mehendi dots',o='wedding')
fr('jaali','Jaali border',rc(5,5,290,410,0,2)+rc(33,33,234,354,0,2)+''.join(g(x,y,path('M0-13 13 0 0 13-13 0z','none',K,1.400)+circ(0,0,3,K)) for x,y in[(19+i*26.200,19) for i in range(11)]+[(19+i*26.200,401) for i in range(11)]+[(19,45.500+i*27.300) for i in range(13)]+[(281,45.500+i*27.300) for i in range(13)]),t='lattice jali',o='wedding festivals')
# taller versions for full-page covers
def tall(id,n,b,w=300,h=420,t='',o=''): add('frame-'+id+'-tall',n+', tall','frames',300,600,b,'frame border page tall '+t,o,True)
_fr,_four=fr,four; fr=tall; four=lambda c:_four(c,300,600)
fr('double','Double line',rc(6,6,288,588,0,3)+rc(15,15,270,570,0,1))
fr('round','Rounded',rc(6,6,288,588,26,2.4)+rc(14,14,272,572,20,1))
fr('deco','Art deco',rc(18,18,264,564,0,1.4)+four(path('M6 70V6H70M6 54H54V6M6 38H38V6','none',K,1.800)),t='deco')
fr('notch','Notched corners',path('M34 6H266A28 28 0 0 0 294 34V566A28 28 0 0 0 266 594H34A28 28 0 0 0 6 566V34A28 28 0 0 0 34 6z','none',K,2.200)+path('M42 14H258A28 28 0 0 0 286 42V558A28 28 0 0 0 258 586H42A28 28 0 0 0 14 558V42A28 28 0 0 0 42 14z','none',K,1))
fr('corners','Fine corners',four(path('M8 80V8H80','none',K,2)+path('M16 60V16H60M16 34C28 34 34 28 34 16','none',K,1.200)+circ(16,16,3.500,K)))
fr('leafy','Leaf corners',rc(14,14,272,572,0,1.200)+four(g(14,14,g(0,0,m_sprig(6,90,'olive'),92,.95)+g(0,0,m_sprig(6,90,'olive'),178,.95)+circ(0,0,6,K))),t='leaf botanical',o='wedding baby')
fr,four=_fr,_four
arches=[('arch-simple','Simple arch','M10 414V150a140 140 0 0 1 280 0V414z'),('arch-mughal','Mughal arch','M10 414V176C10 128 40 122 50 96 62 62 116 70 150 8 184 70 238 62 250 96 260 122 290 128 290 176V414z'),('arch-pointed','Pointed arch','M10 414V200C10 110 90 70 150 8 210 70 290 110 290 200V414z'),('arch-scallop','Scalloped arch','M10 414V170q0-26 26-26 -4-30 26-32 2-30 34-28 4-30 32-26Q132 24 150 10 168 24 172 58q28-4 32 26 32-2 34 28 30 2 26 32 26 0 26 26V414z')]
for i,n,d in arches: fr(i,n,path(d,'none',K,2.600)+f'<g transform="translate(15 20) scale(.9 .935)">{path(d,"none",K,1.200)}</g>',t='arch mehrab jharokha window',o='wedding festivals housewarming')
for i,n,d in arches: add('frame-'+i+'-tall',n+', tall','frames',300,600,path(d.replace('414','594'),'none',K,2.600)+f'<g transform="translate(15 20) scale(.9 .955)">{path(d.replace("414","594"),"none",K,1.200)}</g>','frame arch mehrab jharokha window tall page','wedding festivals housewarming',True)
fr('circle','Circle',''.join(f'<circle cx="150" cy="150" r="{r}" fill="none" stroke="{K}" stroke-width="{s}"/>' for r,s in((142,2.400),(132,1))),300,300,'round')
fr('oval','Oval',f'<ellipse cx="150" cy="200" rx="140" ry="190" fill="none" stroke="{K}" stroke-width="2.400"/><ellipse cx="150" cy="200" rx="130" ry="180" fill="none" stroke="{K}" stroke-width="1"/>',300,400,'round')
fr('sunburst','Sunburst ring',g(150,150,ring(72,lambda i,a:rot(a,path(f'M0-104V-{142 if i%2 else 124}','none',K,1.600)))+f'<circle r="98" fill="none" stroke="{K}" stroke-width="2"/>'),300,300,'rays round')
fr('hexagon','Hexagon',path('M150 6 276 78V222L150 294 24 222V78z','none',K,2.400)+path('M150 18 266 84V216L150 282 34 216V84z','none',K,1),300,300)
fr('polaroid','Photo corners',four(path('M4 60V4H60z',K)),t='photo')
for i,(n,c) in enumerate((('Scroll corner',path('M4 150C4 60 60 4 150 4M4 118C20 70 70 20 118 4M20 150C22 126 40 124 40 138 40 150 26 148 28 140M150 20C126 22 124 40 138 40 150 40 148 26 140 28','none',K,2)+circ(30,30,6,K)),('Line corner',path('M4 150V4H150M14 120V14H120M24 90V24H90','none',K,1.700)),('Lotus corner',path('M4 150V4H150','none',K,2)+g(20,20,''.join(rot(a,path('M0 0C-13-14-11-52 0-68 11-52 13-14 0 0z','none',K,1.900)) for a in(100,118,135,152,170)))),('Temple corner',path('M4 150V4H150','none',K,2.400)+''.join(path(f'M8 {12+i*17}l11 8-11 8z',K)+path(f'M{12+i*17} 8l8 11 8-11z',K) for i in range(8))),('Star corner',path('M4 150V4H150','none',K,1.400)+''.join(g(x,y,ring(4,lambda i,a:rot(a,path(f'M0 0L-{r*.200:.1f}-{r*.200:.1f} 0-{r} {r*.200:.1f}-{r*.200:.1f}z',K)))) for x,y,r in((34,34,24),(80,26,11),(26,80,11),(116,20,7),(20,116,7)))))): add(f'corner-line-{i+1}',n,'frames',154,154,c,'corner frame','',True)
# ───── geometric & abstract
def poly(n,r,o=0): return 'M'+'L'.join(f'{F(r*sin(2*pi*i/n+o))} {F(-r*cos(2*pi*i/n+o))}' for i in range(n))+'z'
def starp(n,r,k,o=0): return 'M'+'L'.join(f'{F((r if i%2==0 else r*k)*sin(pi*i/n+o))} {F(-(r if i%2==0 else r*k)*cos(pi*i/n+o))}' for i in range(2*n))+'z'
for i,n,b in(('star8','Eight-point star',path(starp(8,92,.7),'none',K,3)+path(starp(8,70,.7),'none',K,1.600)+path(starp(8,36,.7),K)),('jaali-star','Jaali star',path(starp(12,92,.76),'none',K,2.400)+ring(12,lambda i,a:rot(a,path('M0-66 12-36 0-12-12-36z','none',K,1.600)))+circ(0,0,8,K)),('rays','Rays',ring(36,lambda i,a:rot(a,path(f'M-2.400-40 0-{94 if i%2 else 72} 2.400-40z',K)))),('rings-geo','Rings',''.join(f'<circle r="{r}" fill="none" stroke="{K}" stroke-width="{s}"/>' for r,s in((92,1.500),(76,5),(58,1.500),(40,1.500),(22,8)))),('grid-dots','Dot grid',''.join(circ(-84+x*21,-84+y*21,3.400,K) for x in range(9) for y in range(9))),('half-tone','Halftone',''.join(circ(-84+x*21,-84+y*21,9-y*.950,K) for x in range(9) for y in range(9))),('triangles','Triangles',''.join(path(f'M{-90+x*36} {-54+y*36}h36l-18-32z','none' if (x+y)%2 else K,K,1.500) for x in range(5) for y in range(5))),('hex-tile','Honeycomb',''.join(g(-70+x*35+(y%2)*17.500,-66+y*30.300,path(poly(6,20),'none',K,2)) for x in range(5) for y in range(5)))):
    add(f'geo-{i}',n,'geometric',200,200,g(100,100,b),'geometric pattern shape','corporate parties festivals',True)
rnd=random.Random(4)
def blob(r,n=7,j=.22):
    p=[(r*(1+rnd.uniform(-j,j))*cos(2*pi*i/n),r*(1+rnd.uniform(-j,j))*sin(2*pi*i/n)) for i in range(n)]; d=''
    for i in range(n):
        a,b=p[i],p[(i+1)%n]; m=((a[0]+b[0])/2,(a[1]+b[1])/2); d+=('M'+F((p[-1][0]+a[0])/2)+' '+F((p[-1][1]+a[1])/2) if i==0 else '')+f'Q{F(a[0])} {F(a[1])} {F(m[0])} {F(m[1])}'
    return d+'z'
for i in range(5): add(f'blob-{i+1}',f'Soft shape {i+1}','abstract',220,220,g(110,110,path(blob(88,[5,6,7,8,6][i]),K)),'blob organic shape','birthday baby corporate parties',True)
def brush(w,h,s):
    q=random.Random(s); t=[(x,h*.5-h*.36*(1-abs(x/w-.5)**6*40*.02)+q.uniform(-h*.07,h*.07)) for x in range(8,w-4,9)]; b=[(x+q.uniform(-4,4),h*.5+h*.34+q.uniform(-h*.09,h*.09)) for x in range(w-6,4,-9)]
    return 'M'+'L'.join(f'{F(x)} {F(y)}' for x,y in t+b)+'z'
for i in range(3): add(f'brush-{i+1}',f'Brush stroke {i+1}','abstract',360,[70,96,54][i],path(brush(360,[70,96,54][i],i+3),K)+''.join(path(f'M{rnd.randint(0,30)} {rnd.randint(10,50)}H{rnd.randint(330,358)}','none',K,rnd.uniform(1,3)) for _ in range(7)),'brush paint stroke banner','parties personal',True)
add('waves-abstract','Flowing lines','abstract',390,160,''.join(path(f'M0 {20+i*9}C100 {-20+i*16} 200 {120+i*4} 390 {30+i*8}','none',K,1.300) for i in range(12)),'waves lines flow','corporate parties',True)
add('arc-stack','Rainbow arcs','abstract',240,130,''.join(path(f'M{12+i*20} 126a{108-i*20} {108-i*20} 0 0 1 {216-i*40} 0','none',c,14) for i,c in enumerate(('#E07A5F','#F2B880','#F4D9A8','#A9C5A0','#7FA8B8'))),'rainbow boho arcs','baby birthday')
add('confetti','Confetti','abstract',390,240,''.join(g(rnd.randint(8,382),rnd.randint(8,232),[f'<rect x="-3" y="-6" width="6" height="12" fill="{c}"/>',circ(0,0,4,c),path('M-7 0q3.500-7 7 0t7 0','none',c,2.400)][i%3],rnd.randint(0,180)) for i in range(70) for c in[['#E86A86','#F4B740','#5FA9CC','#8D6FC9','#6BB28A'][i%5]]),'confetti party celebration','birthday parties')
add('gold-splash','Gold flecks','abstract',390,240,''.join(circ(rnd.gauss(195,95),rnd.gauss(120,56),abs(rnd.gauss(0,3))+.7,rnd.choice(('#E4C98E','#C99A48','#B78A42','#F6DFA4'))) for _ in range(170)),'gold dust sparkle flecks','wedding parties corporate')
# ───── birthday, baby, school, work
B5=['#E86A86','#F4B740','#5FA9CC','#8D6FC9','#6BB28A']
def ball(x,y,c,s=1): return g(x,y,path('M0 34C-24 20-28-32 0-34 28-32 24 20 0 34z',c)+path('M-12-18Q-15-8-12 0','none','#ffffff99',4)+path('M-4 40L0 33 4 40z',c),0,s)
add('balloons','Balloons','birthday',200,250,''.join(path(f'M{x} {y+36*s:.0f}Q{(x+100)/2} {y+90} 100 244','none','#B9A78A',1.300) for x,y,s in((60,70,1.200),(140,60,1.200),(100,46,1.300),(40,120,1),(160,116,1)))+ball(40,120,B5[3])+ball(160,116,B5[4])+ball(60,70,B5[0],1.200)+ball(140,60,B5[2],1.200)+ball(100,46,B5[1],1.300),'balloons party','birthday baby parties')
add('balloon-gold','Balloons, gold & ivory','birthday',200,250,''.join(path(f'M{x} {y+36*s:.0f}Q{(x+100)/2} {y+90} 100 244','none','#B9A78A',1.300) for x,y,s in((60,70,1.200),(140,60,1.200),(100,46,1.300)))+ball(60,70,'#F3EAD6',1.200)+ball(140,60,'#C99A48',1.200)+ball(100,46,'#E4C98E',1.300),'balloons elegant party','birthday parties wedding')
add('cake','Birthday cake','birthday',180,190,path('M20 172h140v8H20z','#C99A48')+path('M32 112h116v60H32z','#FFF1F4')+path('M32 112h116v14q-10 16-19 0-10 16-19 0-10 16-19 0-10 16-20 0-10 16-20 0-9 16-19 0z','#E86A86')+path('M52 70h76v42H52z','#FFF9EE')+path('M52 70h76v10q-9 14-19 0-10 14-19 0-10 14-19 0-9 14-19 0z','#F3B0BE')+''.join(g(68+i*22,70,path('M-3 0V-28H3V0z',B5[i+1])+g(0,-30,flame,0,.500)) for i in range(3))+''.join(circ(46+i*22,154,4,B5[i%5]) for i in range(5)),'cake candles','birthday')
add('gift','Gift box','birthday',150,150,path('M20 62h110v80H20z','#8D6FC9')+path('M12 44h126v24H12z','#A98AE0')+path('M64 44h22v98H64z','#F4B740')+path('M75 44C50 40 40 12 56 10 70 10 74 30 75 44 76 30 80 10 94 10 110 12 100 40 75 44z','none','#F4B740',7),'gift present box','birthday parties')
add('bunting','Bunting','birthday',400,80,path('M0 8Q200 50 400 8','none','#8C6424',2)+''.join(g(14+i*41.300,10+38*(1-((14+i*41.300-200)/200)**2)*.55,path('M-17 0H17L0 38z',B5[i%5]),(i-4.500)*-2.200) for i in range(10)),'bunting flags banner','birthday baby parties')
add('party-hat','Party hat','birthday',110,140,path('M55 18 96 126Q55 142 14 126z','#5FA9CC')+path('M42 52 78 78M30 84 90 106M22 106 70 131','none','#F4B740',7)+g(55,18,ring(9,lambda i,a:rot(a,path('M0 0V-13','none','#E86A86',4)))),'hat party','birthday')
add('stars-string','Hanging stars','baby',300,150,''.join(path(f'M{30+i*48} 0V{h}','none','#C9B68A',1.200)+g(30+i*48,h+14,path(starp(5,15,.48),c)) for i,(h,c) in enumerate(((60,'#F4D28A'),(100,'#F6C9CF'),(44,'#BFD9E8'),(88,'#F4D28A'),(56,'#C9B1E0'),(106,'#BFD9E8')))),'stars hanging mobile night','baby birthday')
add('moon-cloud','Sleepy moon','baby',200,160,path('M118 14A62 62 0 1 0 158 118 70 70 0 0 1 118 14z','#F9DE9C')+path('M72 78q7 7 14 0M100 96q5 6 11 1','none','#A9793A',2.400)+circ(74,96,6,'#F3B0A0')+path('M30 146a18 18 0 0 1 6-35 26 26 0 0 1 48-6 22 22 0 0 1 36 12 15 15 0 0 1 4 29z','#fff','#D6E2EC',1.500)+g(170,34,path(starp(5,11,.46),'#F4C64E'))+g(24,40,path(starp(5,8,.46),'#F4C64E')),'moon cloud sleep night','baby')
add('teddy','Teddy bear','baby',150,170,circ(42,34,18,'#B98552')+circ(108,34,18,'#B98552')+circ(42,34,9,'#E9C9A0')+circ(108,34,9,'#E9C9A0')+f'<ellipse cx="75" cy="120" rx="44" ry="44" fill="#B98552"/><ellipse cx="75" cy="124" rx="26" ry="28" fill="#E9C9A0"/>'+circ(75,60,42,'#C69361')+f'<ellipse cx="75" cy="74" rx="19" ry="15" fill="#F0D9B8"/>'+circ(60,54,4,K)+circ(90,54,4,K)+path('M69 68h12l-6 7z','#6B3A1F')+path('M75 75v5q-6 6-11 1M75 80q6 6 11 1','none','#6B3A1F',1.800)+circ(32,112,14,'#C69361')+circ(118,112,14,'#C69361')+circ(48,158,15,'#C69361')+circ(102,158,15,'#C69361')+path('M75 100 54 91v19zM75 100 96 91v19z','#E86A86')+circ(75,100,5,'#C2304A'),'teddy bear toy','baby birthday')
add('feet','Little feet','baby',130,110,''.join(g(x,58,f'<ellipse cx="0" cy="18" rx="17" ry="27" fill="{K}"/>'+''.join(circ(s*(-15+i*8),-16-[4,9,9,6,0][i],[7,5.200,4.600,4.200,3.700][i],K) for i in range(5)),s*8) for x,s in((38,-1),(92,1))),'baby feet footprints steps','baby',True)
add('rattle','Rattle','baby',100,160,circ(50,40,34,'#BFD9E8')+path('M18 32h64v16H18z','#fff')+''.join(path(f'M{28+i*14.500} 35l0 10','none','#E86A86',4) for i in range(4))+path('M46 72h8v44h-8z','#F4D28A')+f'<circle cx="50" cy="134" r="16" fill="none" stroke="#E9A9B4" stroke-width="9"/>','rattle toy','baby')
add('stork','Hot-air balloon','baby',140,190,path('M70 6C26 6 10 40 16 70 22 96 48 116 56 132H84C92 116 118 96 124 70 130 40 114 6 70 6z','#F6C9CF')+path('M70 6C52 20 48 90 62 132H78C92 90 88 20 70 6z','#fff')+path('M44 14C22 40 34 100 56 132M96 14C118 40 106 100 84 132','none','#E9A9B4',2)+path('M56 132l4 22M84 132l-4 22','none','#A9793A',2)+path('M56 154h28l-4 26H60z','#C99A48')+path('M58 162h24M59 171h22','none','#8C6424',1.500),'hot air balloon sky travel','baby birthday')
add('grad-cap','Graduation cap','school',180,120,path('M90 10 174 44 90 78 6 44z','#2B3A67')+path('M46 62V92Q90 114 134 92V62L90 80z','#3E5190')+path('M90 44 156 54V86','none','#E8A93A',3)+path('M150 86h12l4 22h-20z','#E8A93A'),'graduation convocation degree','education achievements')
add('books','Stack of books','school',160,120,''.join(path(f'M{x} {y}h{w}v24h-{w}z',c)+path(f'M{x+8} {y+5}h{w-8}v14h-{w-8}z','#FFF6E2') for x,y,w,c in((16,90,128,'#2E7F86'),(26,64,112,'#C2513A'),(20,38,118,'#E8A93A')))+path('M50 36q26-20 52 0v-24q-26-18-52 0z','#fff','#7C93B8',2)+path('M76 28V6','none','#7C93B8',2),'books study library','education')
add('pencil','Pencil','school',200,44,path('M24 8h120v28H24z','#F4C64E')+path('M24 17h120M24 27h120','none','#D9A52E',1.500)+path('M144 8 190 22 144 36z','#F6DEB8')+path('M174 17l16 5-16 5z','#2B2426')+path('M10 8h14v28H10a6 6 0 0 1-6-6V14a6 6 0 0 1 6-6z','#E86A86')+path('M24 8h8v28h-8z','#B9C3CC'),'pencil write school','education')
add('trophy','Trophy','school',140,170,path('M30 24H8C8 56 22 72 46 76M110 24h22C132 56 118 72 94 76','none','#D29A35',7)+path('M28 10h84c0 56-12 84-42 90-30-6-42-34-42-90z','#EFC25A')+g(70,48,path(starp(5,20,.45),'#FFF8E2'))+path('M62 98h16v26H62z','#C08A2E')+path('M44 124h52v12H44z','#EFC25A')+path('M36 136h68v26H36z','#5A2A3A'),'trophy winner award','education achievements corporate')
add('skyline','Skyline','corporate',390,130,path('M0 130V80h30V54h34v30h20V30h40v44h16V44h26v-26h20v26h16v50h20V60h40v24h16V38h36v48h22V66h32v18h22v46z',K),'city buildings skyline','corporate',True)
add('mic','Microphone','corporate',110,180,f'<rect x="32" y="6" width="46" height="90" rx="23" fill="{K}"/>'+path('M14 70v12a41 41 0 0 0 82 0V70M55 124v42M28 170h54','none',K,6),'microphone speaker conference stage','corporate entertainment',True)
add('chart-lines','Rising line','corporate',260,140,path('M10 130H250M10 130V10','none',K,2)+path('M20 112 70 84 112 96 160 50 196 62 244 16','none',K,5)+path('M222 14h24v24','none',K,5),'growth chart business','corporate',True)
add('network','Network','corporate',260,180,(lambda P:''.join(path(f'M{a[0]} {a[1]}L{b[0]} {b[1]}','none',K,1.200) for i,a in enumerate(P) for b in P[i+1:] if math.dist(a,b)<92)+''.join(circ(x,y,5 if i%3 else 9,K) for i,(x,y) in enumerate(P)))([(24,40),(80,20),(66,92),(130,64),(124,130),(188,30),(192,104),(240,66),(236,150),(28,142),(176,162)]),'network technology connect','corporate',True)
# ───── icons (one colour, 64)
IC={'calendar':('Calendar','M10 16h44v38H10zM10 27h44M21 10v11M43 10v11M20 36h6M30 36h6M40 36h4M20 45h6M30 45h6'),'pin':('Location','M32 56C18 40 14 32 14 25a18 18 0 0 1 36 0c0 7-4 15-18 31zM32 18a7 7 0 1 1 0 14 7 7 0 0 1 0-14z'),'clock':('Clock','M32 8a24 24 0 1 1 0 48 24 24 0 0 1 0-48zM32 18v15l10 6'),'phone':('Phone','M20 8h24v48H20zM29 49h6'),'heart':('Heart','M32 54C12 40 8 30 10 22s16-12 22 0c6-12 20-8 22 0s-2 18-22 32z'),'mail':('Envelope','M8 16h48v34H8zM8 17l24 19 24-19'),'camera':('Camera','M8 20h12l4-7h16l4 7h12v32H8zM32 26a10 10 0 1 1 0 20 10 10 0 0 1 0-20z'),'note':('Music','M24 46V14l26-5v32M24 46a7 6 0 1 1-1-3M50 41a7 6 0 1 1-1-3M24 23l26-5'),'dine':('Dinner','M20 8v18a7 7 0 0 1-14 0V8M13 8v48M46 8c-8 4-10 16-8 26h8zM46 8v48'),'car':('Car','M8 42V32l6-3 6-12h24l6 12 6 3v10zM14 42v7h8v-7M42 42v7h8v-7M14 29h36M18 36h2M44 36h2'),'plane':('Aeroplane','M30 8c4-2 6 2 6 8v8l20 12v6l-20-6v10l6 5v4l-9-3-9 3v-4l6-5V36L10 42v-6l20-12V16c0-4 0-6 0-8z'),'hotel':('Stay','M8 52V14M8 40h48v12M56 40V32a6 6 0 0 0-6-6H24v14M12 33a4.500 4.500 0 1 0 9 0 4.500 4.500 0 0 0-9 0'),'dress':('Dress code','M26 8c0 6 12 6 12 0l8 6-6 14 10 28H14l10-28-6-14zM24 28h16'),'gift':('Gift','M10 26h44v30H10zM8 18h48v8H8zM32 18v38M32 18C24 18 18 14 22 10s9 2 10 8c1-6 6-12 10-8s-2 8-10 8z'),'glass':('Toast','M18 8h12l-2 20a5 5 0 0 1-8 0zM24 32v20M17 54h14M40 14l12 3-6 18a5 5 0 0 1-8-2zM42 38l-6 18M30 54l12 3'),'ring':('Ring','M32 26a15 15 0 1 1 0 30 15 15 0 0 1 0-30zM24 8h16l6 7-14 12-14-12zM18 15h28'),'baby':('Pram','M8 26h40a20 20 0 0 1-40 0zM28 26V6a20 20 0 0 1 20 20M48 26l6-10h4M18 52a4 4 0 1 0 0-.100M40 52a4 4 0 1 0 0-.100M20 44l-1 5M38 44l1 5'),'home':('Home','M8 32 32 10l24 22M14 28v26h36V28M27 54V38h10v16'),'star':('Star',starp(5,24,.45).replace('M','M').replace('z','z')),'family':('Guests','M22 12a7 7 0 1 1 0 14 7 7 0 0 1 0-14zM42 16a6 6 0 1 1 0 12 6 6 0 0 1 0-12zM8 54c0-14 4-22 14-22s14 8 14 22M36 36c10-6 20 0 20 18'),'whatsapp':('Chat','M12 52l3-10a22 22 0 1 1 8 8zM24 24c0 10 8 18 18 18l2-5-7-4-3 3c-3-1-5-4-6-6l3-3-3-6z'),'parking':('Parking','M12 8h40v48H12zM26 46V18h9a8 8 0 0 1 0 17h-9'),'weather':('Sun','M32 20a12 12 0 1 1 0 24 12 12 0 0 1 0-24zM32 6v7M32 51v7M6 32h7M51 32h7M14 14l5 5M45 45l5 5M50 14l-5 5M19 45l-5 5'),'video':('Video','M8 18h34v28H8zM42 28l14-8v24l-14-8z')}
for k,(n,d) in IC.items(): add('icon-'+k,n,'icons',64,64,g(32,32,path(d,'none',K,2.400)) if k=='star' else path(d,'none',K,2.400),'icon symbol '+n.lower(),'',True)
for k,c,o in(('wedding','Wedding mandap','wedding'),('birthday','Little cake','birthday'),('housewarming','New home','housewarming'),('puja','Little diya','puja'),('baby','Rocking horse','baby'),('christmas','Christmas tree','christmas'),('new-years-eve','Midnight','parties'),('festivals','Kite & diya','festivals'),('education','Cap & books','education'),('corporate','Office','corporate'),('parties','Disco ball','parties'),('entertainment','On stage','entertainment'),('achievements','Gold cup','achievements'),('community','Giving hands','community'),('seasonal','Little globe','seasonal'),('religions-international','Arch window','wedding'),('personal','Love letter','personal')):
    LIB.append(dict(s=f'/img/occasions/motif/{k}.svg',n=c,c='stickers',w=96,h=96,t='sticker small picture',o=o))
# ───── painted artwork already made for NYOTLY's own designs (design-library/): Mithila and Royal Mirror Garden
def pic(path,name,cat,tags,occ):
    im=Image.open('public'+path); w,h=im.size; s=300/max(w,h); LIB.append(dict(s=path,n=name,c=cat,w=round(w*s),h=round(h*s),t=tags,o=occ))
ML='/library/mithila-wedding/'
for f,n in(('motifs/mithila-peacock','Mithila peacock'),('motifs/mithila-elephant','Mithila elephant'),('motifs/mithila-fish-pair','Mithila fish pair'),('motifs/mithila-lotus','Mithila lotus'),('motifs/mithila-parrot','Mithila parrot'),('motifs/mithila-sun-moon','Mithila sun & moon'),('motifs/mithila-turtle','Mithila turtle'),('motifs/mithila-bamboo','Mithila bamboo'),('borders-frames/mithila-arch','Mithila arch'),('borders-frames/mithila-corner','Mithila corner'),('borders-frames/mithila-wedding-border','Mithila border'),('borders-frames/mithila-wedding-divider','Mithila divider'),('bride-groom/mithila-bride','Mithila bride'),('bride-groom/mithila-groom','Mithila groom'),('bride-groom/mithila-couple','Mithila couple'),('rituals/mithila-baraat','Baraat'),('rituals/mithila-doli','Doli'),('rituals/mithila-haldi-bowl','Haldi bowl'),('rituals/mithila-havan-pheras','Havan'),('rituals/mithila-kalash','Mithila kalash'),('rituals/mithila-mehendi-hands','Mehendi hands'),('rituals/mithila-thali','Puja thali'),('rituals/mithila-sweets','Sweets')):
    if os.path.exists(f'public{ML}{f}-v1.webp'): pic(f'{ML}{f}-v1.webp',n,'mithila','mithila madhubani painting folk bihar','wedding puja')
RM='/library/royal-mirror-garden/'
for f in sorted(glob.glob('public'+RM+'*/*-v1.webp')):
    b=os.path.basename(f)[:-8]; n=' '.join(b.split('-')[2:]).capitalize(); im=Image.open(f)
    if im.mode!='RGBA' or im.getchannel('A').getextrema()[0]>0: continue       # only cut-out pictures
    cat='frames' if any(k in b for k in('frame','arch','cartouche','corner','plaque','panel')) else 'dividers' if 'divider' in b else 'florals' if any(k in b for k in('jasmine','bougain','floral','spray','rose','toran','flower','vine')) else 'peacocks' if 'peacock' in b else 'ornaments'
    pic(f[6:],n,cat,'royal gold painted '+n.lower(),'wedding')
CATS=[['florals','Flowers'],['botanicals','Leaves'],['frames','Frames & corners'],['dividers','Dividers'],['mandalas','Mandalas'],['motifs','Paisley'],['lotus','Lotus'],['peacocks','Peacocks'],['mithila','Mithila art'],['ornaments','Wedding ornaments'],['religious','Sacred'],['birthday','Birthday'],['baby','Baby'],['school','School'],['corporate','Work'],['geometric','Geometric'],['abstract','Abstract'],['stickers','Stickers'],['icons','Icons']]
# ───── textures: seamless tiles
N=640; gen=np.random.default_rng(7)
def noise(scales,seed=0):       # tileable smooth noise in 0…1
    r=np.random.default_rng(seed); out=np.zeros((N,N)); fx=np.fft.fftfreq(N)[:,None]; fy=np.fft.fftfreq(N)[None,:]; k=np.hypot(fx,fy)*N; k[0,0]=1
    z=np.fft.fft2(r.normal(size=(N,N)))
    for s,w in scales: q=np.real(np.fft.ifft2(z*np.exp(-(k/s)**2))); q=(q-q.mean())/q.std(); out+=q*w
    out=(out-out.min())/(out.max()-out.min()); return out
def ramp(v,stops):
    xs=[s[0] for s in stops]; cs=np.array([[int(s[1][i:i+2],16) for i in(1,3,5)] for s in stops],float); return np.stack([np.interp(v,xs,cs[:,i]) for i in range(3)],-1)
def aniso(sx,sy,seed):
    r=np.random.default_rng(seed); z=np.fft.fft2(r.normal(size=(N,N))); fx=np.fft.fftfreq(N)[:,None]*N; fy=np.fft.fftfreq(N)[None,:]*N; q=np.real(np.fft.ifft2(z*np.exp(-(fx/sy)**2-(fy/sx)**2))); return (q-q.mean())/q.std()
TX=[]
def tex(id,name,group,a,q=62):
    Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((512,512),Image.LANCZOS).save(f'{T}{id}.webp',quality=q,method=6); TX.append([id,name,group])
grain=lambda s,seed:gen.normal(size=(N,N))*s
def flat(c,v): return np.array([int(c[i:i+2],16) for i in(1,3,5)],float)[None,None,:]+v[...,None]
tex('paper-ivory','Ivory paper','Paper',flat('#F8F1E3',(noise([(6,1),(30,.6),(90,.4)],1)-.5)*14+grain(2.2,1)))
tex('paper-white','White cotton paper','Paper',flat('#FBFAF7',(noise([(20,1),(80,.9)],2)-.5)*13+grain(2,2)))
tex('paper-kraft','Kraft paper','Paper',flat('#C9A57A',(noise([(8,.8),(60,1)],3)-.5)*30+aniso(12,120,4)*4+grain(4,3)))
tex('paper-blush','Blush paper','Paper',flat('#F4DDD6',(noise([(6,1),(70,.7)],5)-.5)*14+grain(2.2,4)))
tex('paper-midnight','Midnight paper','Paper',flat('#1C2440',(noise([(6,1),(70,.7)],6)-.5)*16+grain(3,5)))
tex('watercolour-blush','Watercolour, blush','Paper',ramp(noise([(3,1),(7,.6),(20,.25)],8),[(0,'#FFF8F4'),(.45,'#F9E1DA'),(.7,'#EFC4BC'),(1,'#DE9E9A')])+grain(2,6)[...,None])
tex('watercolour-sage','Watercolour, sage','Paper',ramp(noise([(3,1),(7,.6),(20,.25)],9),[(0,'#FBFBF3'),(.45,'#E2E9D8'),(.7,'#BFCDB2'),(1,'#94A98A')])+grain(2,7)[...,None])
tex('watercolour-blue','Watercolour, blue','Paper',ramp(noise([(3,1),(7,.6),(20,.25)],10),[(0,'#F8FBFD'),(.45,'#D9E7F1'),(.7,'#ABC6DC'),(1,'#7DA2C0')])+grain(2,8)[...,None])
def marble(seed,base,vein,vein2):
    a=noise([(3,1),(8,.5),(22,.24),(60,.1)],seed); b=noise([(4,1),(12,.5),(40,.2)],seed+50); v=np.exp(-(np.abs(a-.5)/.017)**1.0); v2=np.exp(-(np.abs(b-.46)/.010)**1.0)
    o=ramp(noise([(3,1),(10,.4)],seed+9),base); 
    for m,c,k in((v,vein,.62),(v2,vein2,.55)): cc=np.array([int(c[i:i+2],16) for i in(1,3,5)],float); o=o*(1-m[...,None]*k)+cc*m[...,None]*k
    return o+grain(1.2,seed)[...,None]
tex('marble-white','White marble','Marble',marble(20,[(0,'#EDEBE8'),(.5,'#F8F7F5'),(1,'#FFFFFF')],'#A7A5A6','#D6C08C'))
tex('marble-green','Green marble','Marble',marble(22,[(0,'#0F3329'),(.5,'#17493A'),(1,'#22604C')],'#CFE0D2','#D6B25E'))
tex('marble-black','Black marble','Marble',marble(24,[(0,'#111114'),(.5,'#1B1B20'),(1,'#2A2A30')],'#D8D4CC','#C99A48'))
tex('marble-rose','Rose marble','Marble',marble(26,[(0,'#EBC9C4'),(.5,'#F5DDD8'),(1,'#FBEDE9')],'#B98080','#D6B25E'))
wv=lambda a,b:(np.sin(np.arange(N)[:,None]*2*pi*a/N)*np.sin(np.arange(N)[None,:]*2*pi*b/N))
tex('linen','Linen','Fabric',flat('#EADFCB',wv(160,160)*6+aniso(8,200,31)*3.500+aniso(200,8,32)*3.500))
tex('raw-silk-gold','Raw silk, gold','Fabric',flat('#D9B56A',aniso(6,150,33)*9+(noise([(4,1)],34)-.5)*30+grain(3,9)))
tex('raw-silk-red','Raw silk, red','Fabric',flat('#8E1B2E',aniso(6,150,35)*8+(noise([(4,1)],36)-.5)*30+grain(3,10)))
tex('velvet-burgundy','Velvet, burgundy','Fabric',ramp(noise([(3,1),(7,.5)],37),[(0,'#2E0612'),(.5,'#5F1228'),(1,'#8D233D')])+grain(5,11)[...,None])
tex('velvet-emerald','Velvet, emerald','Fabric',ramp(noise([(3,1),(7,.5)],38),[(0,'#04231A'),(.5,'#0E4636'),(1,'#1D6A52')])+grain(5,12)[...,None])
tex('satin-ivory','Satin, ivory','Fabric',ramp(np.sin(noise([(3,1),(5,.6)],39)*16)*.5+.5,[(0,'#E2D3BA'),(.5,'#F3E9D8'),(1,'#FFFBF3')]))
tex('satin-blush','Satin, blush','Fabric',ramp(np.sin(noise([(3,1),(5,.6)],40)*16)*.5+.5,[(0,'#DDB0AC'),(.5,'#F0CFCB'),(1,'#FCEBE8')]))
foil=lambda seed,st:ramp(np.clip(noise([(4,1),(12,.7),(50,.6),(140,.35)],seed),0,1),st)+grain(4,seed)[...,None]
tex('foil-gold','Gold foil','Metallic',foil(41,[(0,'#7A5418'),(.35,'#B8862F'),(.55,'#E4C070'),(.75,'#FBE9B4'),(1,'#FFF9E0')]))
tex('foil-rose','Rose gold foil','Metallic',foil(42,[(0,'#8A4A3C'),(.35,'#C27C69'),(.55,'#E8B4A2'),(.75,'#FBE0D6'),(1,'#FFF6F2')]))
tex('foil-silver','Silver foil','Metallic',foil(43,[(0,'#5E6368'),(.35,'#9AA0A6'),(.55,'#C9CED2'),(.75,'#EDF0F2'),(1,'#FFFFFF')]))
tex('brushed-copper','Brushed copper','Metallic',flat('#B87350',aniso(3,260,44)*13+(noise([(3,1)],45)-.5)*36))
tex('plaster','Lime plaster','Stone',flat('#E7DCCB',(noise([(4,1),(10,.6),(40,.35)],46)-.5)*34+grain(2,13)))
tex('terracotta','Terracotta','Stone',flat('#B9633F',(noise([(6,1),(24,.6),(120,.4)],47)-.5)*36+grain(4,14)))
tex('night-sky','Night sky','Sky',ramp(noise([(2,1),(5,.5)],48),[(0,'#0B1030'),(.5,'#141B47'),(1,'#2C2B66')])+(gen.random((N,N))>.9992)[...,None]*210)
tex('soft-clouds','Soft clouds','Sky',ramp(noise([(3,1),(7,.6),(18,.3)],49),[(0,'#A9CBE4'),(.5,'#CFE3F1'),(.72,'#F4F9FC'),(1,'#FFFFFF')]),70)
# ───── patterns: seamless one-colour tiles (the colour is chosen in the editor)
PT=[]
def pat(id,name,w,h,b): open(f'{T}p-{id}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'); PT.append([id,name,round(w/h,3)])
def tiled(w,h,pts,fn): return ''.join(g(x+dx,y+dy,fn) for x,y in pts for dx in((-w,0,w) if x<20 or x>w-20 else (0,)) for dy in((-h,0,h) if y<20 or y>h-20 else (0,)))
S4=[(0,0),(40,40)]
pat('dots','Polka dots',80,80,tiled(80,80,S4,circ(0,0,7,K))); pat('pin','Pin dots',40,40,tiled(40,40,[(0,0),(20,20)],circ(0,0,2,K)))
pat('stripes','Stripes',40,40,path('M0 0h16v40H0z',K)); pat('pinstripe','Pinstripe',24,24,path('M0 0h1.500v24H0z',K)); pat('diagonal','Diagonal',40,40,path('M-10 10 10-10M0 40 40 0M30 50 50 30','none',K,5))
pat('check','Checks',60,60,path('M0 0h30v30H0zM30 30h30v30H30z',K)); pat('gingham','Gingham',60,60,f'<path d="M0 0h30v60H0z" fill="{K}" opacity=".5"/><path d="M0 0h60v30H0z" fill="{K}" opacity=".5"/>'); pat('chevron','Chevron',60,40,path('M0 30 30 10 60 30','none',K,7)); pat('grid','Fine grid',40,40,path('M0 .5H40M.5 0V40','none',K,1))
pat('buti','Buti',80,80,tiled(80,80,S4,''.join(rot(a,path('M0-2C-6-8-5-15 0-18 5-15 6-8 0-2z',K)) for a in(-50,0,50))+path('M0 0V12M0 8q-6-2-8-7M0 8q6-2 8-7','none',K,1.600)))
pat('jaali','Jaali',80,80,path(starp(8,34,.72),'none',K,2.200).join(('<g transform="translate(40 40)">','</g>'))+path('M0 14V0H14M66 0H80V14M80 66V80H66M14 80H0V66M0 40H7M73 40H80M40 0V7M40 73V80','none',K,2.200)+g(40,40,path(starp(8,15,.7),K)))
pat('lattice','Diamond lattice',60,60,path('M0 30 30 0 60 30 30 60z','none',K,1.600)+g(30,30,ring(4,lambda i,a:rot(a,path('M0-1Q-4-6 0-11 4-6 0-1z',K))))+''.join(circ(x,y,2.500,K) for x,y in((0,30),(60,30),(30,0),(30,60))))
pat('paisley','Paisley',120,120,''.join(g(x+dx,y+dy,path(pz,'none',K,5,' transform="scale(.36) translate(-50 -80)"')+circ(0,14,3.500,K),r) for x,y,r in((30,30,0),(90,90,180)) for dx in(0,) for dy in(0,))+tiled(120,120,[(90,30),(30,90)],ring(6,lambda i,a:rot(a,path('M0-2Q-4-8 0-13 4-8 0-2z',K)))))
pat('scales','Fish scale',60,60,''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width="1.800"/>' for x,y in((30,0),(0,30),(60,30),(30,60)) for r in(29,20,11)) if 0 else ''.join(path(f'M{x-30} {y}a30 30 0 0 0 60 0M{x-18} {y}a18 18 0 0 0 36 0','none',K,1.800) for x,y in((30,0),(0,30),(60,30))))
pat('arches','Arches',60,70,path('M4 70V32C4 16 22 14 30 3 38 14 56 16 56 32V70M14 70V36C14 26 26 24 30 17 34 24 46 26 46 36V70','none',K,1.700))
pat('bandhani','Bandhani',80,80,tiled(80,80,S4,ring(12,lambda i,a:rot(a,circ(0,-24,2.400,K)))+ring(8,lambda i,a:rot(a,circ(0,-14,2.400,K)))+circ(0,0,4,K)))
pat('leheriya','Leheriya',80,60,''.join(path(f'M-20 {y}q10-16 20 0t20 0 20 0 20 0 20 0 20 0','none',K,w) for y,w in((8,5),(20,1.600),(38,5),(50,1.600),(68,5),(-10,1.600))))
pat('ikat','Ikat',80,100,''.join(path(d,K) for d in('M40 6 52 30 64 50 52 70 40 94 28 70 16 50 28 30z',))+path('M40 30 50 50 40 70 30 50z','#fff',None,1,' style="mix-blend-mode:destination-out" fill-opacity="0"')+path('M0 26 10 50 0 74M80 26 70 50 80 74','none',K,5))
pat('leaves','Little leaves',90,90,tiled(90,90,[(20,20),(65,65),(65,20),(20,65)],'').replace('<g','<g')+''.join(g(x,y,path('M0 0C-7-8-6-22 0-28 6-22 7-8 0 0z',K)+path('M0 0V10','none',K,1.600),r) for x,y,r in((22,36,20),(64,36,-40),(22,80,-30),(68,80,35))))
pat('ditsy','Small flowers',90,90,''.join(g(x,y,ring(5,lambda i,a:rot(a,f'<ellipse cx="0" cy="{-s*.62}" rx="{s*.36}" ry="{s*.5}" fill="{K}"/>'))) for x,y,s in((24,24,13),(68,18,8),(60,62,14),(18,70,9)))+''.join(circ(x,y,1.800,K) for x,y in((44,44),(84,42),(40,84),(6,46))))
pat('stars','Stars',90,90,''.join(g(x,y,path(starp(5,s,.45),K),r) for x,y,s,r in((22,24,10,0),(66,16,6,20),(58,60,12,-12),(18,70,7,30),(80,84,4,0)))); pat('twinkle','Twinkles',90,90,''.join(g(x,y,path(starp(4,s,.22),K)) for x,y,s in((22,24,13),(66,18,7),(60,64,14),(18,70,8))))
pat('waves','Waves',80,30,path('M0 15q20-20 40 0t40 0','none',K,2)); pat('confetti','Confetti',100,100,''.join(g(x,y,f'<rect x="-2" y="-5" width="4" height="10" rx="1" fill="{K}"/>' if i%2 else circ(0,0,3,K),i*47) for i,(x,y) in enumerate(((14,18),(48,12),(82,24),(30,46),(64,50),(90,66),(14,76),(46,82),(74,88)))))
pat('hearts','Hearts',80,80,''.join(g(x,y,path('M0 10C-14 1-13-6-9-8S-1-8 0-3C1-8 5-10 9-8S14 1 0 10z',K)) for x,y in((20,20),(60,60)))); pat('mithila','Mithila leaf',90,90,path('M0 4H90M0 10H90M0 80H90M0 86H90','none',K,1.600)+''.join(path(f'M{x} 45C{x+4} 24 {x+26} 24 {x+30} 45 {x+26} 66 {x+4} 66 {x} 45zM{x} 45H{x+30}'+''.join(f'M{x+6+i*6} 45l4-10M{x+6+i*6} 45l4 10' for i in range(4)),'none',K,1.500) for x in(0,30,60)))
json.dump({'cats':CATS,'art':LIB,'tex':TX,'pat':PT},open(R+'library.json','w'),separators=(',',':'),ensure_ascii=False)
from collections import Counter
print(len(LIB),'pictures',Counter(x['c'] for x in LIB),len(TX),'textures',len(PT),'patterns')
