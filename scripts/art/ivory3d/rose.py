# warm paper white, lifted; edges kept
from PIL import Image; import numpy as np,os,glob
O='/home/claude/nyotly/public/engine/templates/ivory-floral-wedding-001/assets/rose/'; os.makedirs(O,exist_ok=True); t=0
for f in sorted(glob.glob('/home/claude/r3d/ivory/f/*.png')):
    a=np.asarray(Image.open(f).convert('RGBA')).astype(float)/255; c=a[...,:3]
    g=np.clip((c[...,1:2]/np.maximum(c[...,0:1],.02)-.99)*14,0,1); w=np.clip((c**.92)*np.array([1.06,1.035,.985]),0,1); w=w**1.06; l=np.clip(c**.96,0,1); o=w*(1-g)+l*g; im=Image.fromarray((np.dstack([o,a[...,3]])*255).astype('uint8')); n=O+os.path.basename(f)[:-3]+'webp'; im.save(n,quality=68,method=6,alpha_quality=80); t+=os.path.getsize(n)
print(t//1024,'KB')
s=Image.new('RGB',(1520,517),(248,243,233))
for i,k in enumerate((4,14,24,39)): m=Image.open(O+f'{k:02d}.webp').resize((380,517)); s.paste(m,(i*380,0),m)
s.save('/tmp/b.png')
