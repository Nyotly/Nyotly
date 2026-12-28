"""Sample photo wall for Royal Mirror Garden, composed only from the owner's library: garden layers behind, couple B in front."""
import sys,os; sys.path.insert(0,os.environ.get('UP','/home/claude/up')); os.chdir(sys.path[0]); from apply import up,R,A
import numpy as np; from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
H=R+'/library/royal-mirror-garden/hero/'; OUT=R+'/engine/templates/royal-mirror-garden-wedding-001/assets/'; os.makedirs(OUT,exist_ok=True)
def lay(p,w): im=Image.open(H+p+'-v1.webp').convert('RGBA'); return im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
def piece(id,h): im=up(Image.open(R+A[id]['path'])); s=h/im.height; return im.resize((round(im.width*s),h),Image.LANCZOS)
def put(c,im,cx,bottom,shadow=True):
    x=round(cx-im.width/2); y=round(bottom-im.height)
    if shadow:
        g=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse((x+im.width*.06,bottom-22,x+im.width*.94,bottom+20),fill=(70,30,30,130)); c.alpha_composite(g.filter(ImageFilter.GaussianBlur(12)))
    c.alpha_composite(im,(x,y)) if x>=0 and y>=0 else c.alpha_composite(im.crop((max(0,-x),max(0,-y),im.width,im.height)),(max(0,x),max(0,y)))
def floor(c,top):   # pale marble laid in perspective, a gold line between the slabs
    W,Ht=c.size; t=Image.open(R+'/library/royal-mirror-garden/textures/rmg-033-texture-marble-f-v1.webp').convert('RGB').resize((250,250)); N=2000; g=Image.new('RGB',(N,N)); d=ImageDraw.Draw(g)
    for y in range(0,N,250):
        for x in range(0,N,250): g.paste(t.rotate(90*((x//250+y//250)%4)),(x,y)); d.rectangle((x,y,x+250,y+250),outline='#c9a25e',width=4)
    h=Ht-top; a=np.array([[0,0,1,0,0,0,-300*0,0],[W,0,1,0,0,0,-1700*W,0],[-W*1.1,h,1,0,0,0,0*W,0],[W*2.1,h,1,0,0,0,-2000*W*2.1,-2000*h],[0,0,0,0,0,1,0,0],[0,0,0,W,0,1,0,0],[0,0,0,-W*1.1,h,1,2000*W*1.1,-2000*h],[0,0,0,W*2.1,h,1,-2000*W*2.1,-2000*h]],float); b=np.array([300,1700,0,2000,0,0,2000,2000],float); k=np.linalg.solve(a,b)
    f=g.transform((W,h),Image.PERSPECTIVE,k,Image.BICUBIC).filter(ImageFilter.GaussianBlur(.8)); warm=Image.new('RGB',f.size,'#f2c9a4'); f=Image.blend(f,warm,.28).convert('RGBA'); sh=Image.linear_gradient('L').resize(f.size); dark=Image.new('RGBA',f.size,(120,70,60,0)); dark.putalpha(sh.point(lambda v:max(0,90-v))); f.alpha_composite(dark); c.alpha_composite(f,(0,top))
def garden(W,Ht,blur,mandap=0,dx=0,tone=None,arch=1.0):
    c=Image.new('RGBA',(W,Ht),'#F3D2C4'); s=lay('rmg-011-sky',round(max(W,Ht*1.8))); c.alpha_composite(s.crop(((s.width-W)//2,max(0,s.height-Ht),(s.width-W)//2+W,max(0,s.height-Ht)+Ht)))
    base=round(Ht*.84)
    for p,k,b in (('rmg-013-palace-wall',1.7,base-40),('rmg-014-arches-cypress',1.9*arch,base)):
        im=lay(p,round(W*k)); put(c,im,W/2+dx,b,False)
    if mandap: put(c,lay('rmg-015-mandap',round(W*mandap)),W/2,base+50,False)
    c=c.filter(ImageFilter.GaussianBlur(blur)); floor(c,base-34)
    if tone: c=Image.blend(c,Image.new('RGBA',c.size,tone[0]),tone[1])
    return c
def light(c,f=1.04): return ImageEnhance.Color(c.convert('RGB')).enhance(f)
def save(n,c): c=light(c); c.save(OUT+n+'.webp',quality=82,method=6); c.resize((560,round(c.height*560/c.width)),Image.LANCZOS).save(OUT+n+'-800.webp',quality=80,method=6)
c=garden(900,1160,2.2,1.25); put(c,piece('couple-face-to-face-b',800),450,1160,False); save('evening',c)
c=garden(1000,820,2.5); put(c,piece('jhoola-floral',690),500,800); save('swing',c)
c=garden(900,1160,2.2,1.5); put(c,piece('couple-throne-b',690),450,1110); save('throne',c)
c=garden(900,1160,2.6,0,180,('#f6b7c0',.12)); put(c,piece('bride-floral-twirl-b',800),450,1100); save('twirl',c)
c=garden(1000,820,3); put(c,piece('couple-hand-in-hand-b',700),500,796); save('walk',c)
c=garden(1000,820,1.5); im=piece('palace-courtyard',760); put(c,im,500,812,False); save('courtyard',c)
sh=Image.new('RGB',(1900,420)); x=0
for n in 'evening swing throne twirl walk courtyard'.split(): i=Image.open(OUT+n+'.webp'); i.thumbnail((400,420)); sh.paste(i,(x,0)); x+=i.width+6
sh.save('/tmp/g.jpg')
