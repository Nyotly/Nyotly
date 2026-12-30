from PIL import Image,ImageDraw,ImageFilter,ImageEnhance,ImageChops
import random,math
random.seed(4); W=2800;H=2000; hz=1410
im=Image.new('RGB',(1,H)); p=im.load()
for y in range(H): t=min(1,y/hz); p[0,y]=(int(8+44*t**2.2),int(12+30*t**2),int(38+62*t**1.4)) if y<hz else (14,16,44)
im=im.resize((W,H)); d=ImageDraw.Draw(im)
for _ in range(2000):
    x,y=random.random()*W,random.random()**1.2*hz*.88; b=random.randint(80,235); r=random.choice((.6,.8,1,1.6)); d.ellipse([x-r,y-r,x+r,y+r],fill=(b,b,min(255,b+20)))
cx,cy=1630,730; g=Image.new('L',(W,H),0); ImageDraw.Draw(g).ellipse([cx-150,cy-150,cx+150,cy+150],fill=120); g=g.filter(ImageFilter.GaussianBlur(70)); im=Image.composite(Image.new('RGB',(W,H),(150,160,210)),im,g)
d=ImageDraw.Draw(im); d.ellipse([cx-52,cy-52,cx+52,cy+52],fill=(250,244,222))
d.polygon([(0,hz)]+[(x,hz-70-46*math.sin(x/210+1)-26*math.sin(x/83)) for x in range(0,W+20,20)]+[(W,hz)],fill=(20,18,46))
for _ in range(150): x=random.random()*W; y=hz-random.random()*46; d.ellipse([x-1.5,y-1.5,x+1.5,y+1.5],fill=(255,190,100))
a=Image.open('/home/claude/nyotly/public/assets/nyotly-wedding/10-palace-and-architecture/palace-front.webp').convert('RGBA'); a=a.resize((820,int(820*a.height/a.width)),Image.LANCZOS); al=a.getchannel('A'); rgb=a.convert('RGB')
night=ImageChops.multiply(rgb,Image.new('RGB',a.size,(138,100,118))); px=rgb.load(); lit=Image.new('L',a.size,0); l=lit.load()
for y in range(a.height):
    for x in range(a.width):
        r,g_,b=px[x,y]; l[x,y]=max(0,min(255,int((r-190)*2.6))) if r-b>112 else 0
night=Image.composite(ImageEnhance.Brightness(rgb).enhance(1.08),night,lit.filter(ImageFilter.GaussianBlur(1.5)))
P=(990,hz-a.height+16); im.paste(night,P,al)
glow=Image.new('RGB',(W,H)); glow.paste(night,P,Image.composite(al,Image.new('L',a.size,0),lit.point(lambda v:255 if v>60 else 0))); im=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(26)))
r=im.crop((0,hz-590,W,hz)).transpose(Image.FLIP_TOP_BOTTOM); r=ImageEnhance.Brightness(r).enhance(.62); q=Image.new('RGB',r.size)
for y in range(r.height): dx=int((1.5+y*.030)*math.sin(y*.55+math.sin(y*.13)*2)); q.paste(r.crop((0,y,W,y+1)),(dx,y))
im.paste(q.filter(ImageFilter.GaussianBlur(1.2)),(0,hz)); d=ImageDraw.Draw(im)
for _ in range(200):
    x=random.random()*W; y=hz+8+random.random()**2*380; k=1+(y-hz)/120; d.ellipse([x-1.6*k,y-.9*k,x+1.6*k,y+.9*k],fill=(255,196,110))
im.save('lake.png')
