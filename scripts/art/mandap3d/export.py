import os,sys
from PIL import Image,ImageFilter,ImageEnhance
O='/home/claude/r3d/out/';A='/home/claude/nyotly/public/engine/templates/mandap-wedding-001/assets/'
def sv(im,n,q=80): im.save(A+n,'WEBP',quality=q,method=6); print(n,im.size,os.path.getsize(A+n)//1024,'KB')
def op(n): return Image.open(O+n+'.png')
def fin(im): return ImageEnhance.Contrast(im).enhance(1.04)
for n in sys.argv[1:]:
    if n=='flowers':
        im=op('sprites').resize((1022,292),Image.LANCZOS); im=ImageEnhance.Brightness(im).enhance(1.12); sv(im,'flowers.webp',84)
    elif n=='card':
        im=op('card').convert('RGB').point([min(255,round(255*min(1,(i/255)**.86*1.13))) for i in range(256)]+[min(255,round(255*min(1,(i/255)**.88*1.12))) for i in range(256)]+[min(255,round(255*min(1,(i/255)**.92*1.09))) for i in range(256)]); w,h=im.size; k=w/900; a,b=int(590*k),int(1380*k); sv(im.crop((0,0,w,a)),'card-1.webp',84); sv(im.crop((0,a,w,b)),'card-2.webp',80); sv(im.crop((0,b,w,h)),'card-3.webp',84)
    elif n=='mandap':
        im=fin(op('m_final').convert('RGB')); sv(im,'mandap.webp',76); sv(im.resize((108,234),Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2)),'mandap-soft.webp',70); im.resize((1024,2216)).crop((0,300,1024,1836)).save('/tmp/a/cov.jpg')
    elif n=='mandap-wide': sv(fin(op('m_finalwide').convert('RGB')),'mandap-wide.webp',78)
    elif n=='seal': sv(op('seal'),'seal.webp',84)
    elif n=='paper': sv(Image.open('/mnt/project-files/heirloom-artwork/heirloom-01-paper-texture.png').convert('RGB').resize((520,520),Image.LANCZOS),'paper.webp',72)
    else:
        im=op(n).convert('RGB')
        if n in ('mehendi','haldi','sangeet','pheras','garlands'): im=im.point([min(255,round(255*(i/255)**.74*1.08)) for i in range(256)]*3)
        sv(fin(im),n+'.webp',78)
