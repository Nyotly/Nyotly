import os; from PIL import Image
D='/home/claude/r3d/bodhi/'; T='/home/claude/nyotly/public/engine/templates/buddhist-wedding-001/assets/'; os.makedirs(T,exist_ok=True)
for n in('leafa','leafb'):
    a=Image.open(D+n+'.png').convert('RGBA'); print(n,a.size); a.resize((760,round(760*a.height/a.width)),1).save(T+n+'.webp',quality=84,method=6)
for n in('photo-leaf','photo-books','photo-lamps'):
    i=Image.open(D+n+'.png').convert('RGB'); print(n,i.size); i.resize((1200,900),1).save(T+n+'.webp',quality=82,method=6); i.resize((800,600),1).save(T+n+'-800.webp',quality=80,method=6)
S=Image.new('RGB',(1900,640),(244,236,220)); x=0
for n in('leafa','leafb'): a=Image.open(T+n+'.webp').convert('RGBA'); a=a.resize((390,round(390*a.height/a.width))); S.paste(a,(x,0),a); x+=370
for k,n in enumerate(('photo-leaf','photo-books','photo-lamps')): S.paste(Image.open(T+n+'.webp').resize((380,285)),(760+k*380,0))
S.paste(Image.open('/home/claude/nyotly/public/engine/templates/anand-karaj-001/assets/way-w.webp').convert('RGB').resize((600,338)),(760,295)); S.save('/tmp/v/x.png')
