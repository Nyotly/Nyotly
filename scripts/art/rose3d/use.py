import os,re; from PIL import Image, ImageFilter, ImageChops, ImageEnhance; import numpy as np
D='/home/claude/r3d/rose/'; T='/home/claude/nyotly/public/engine/templates/church-wedding-001/assets/'
def at(k):
    L=open(D+'run.log').read(); 
    for b in L.split('AT centre')[1:]:
        c=[float(x) for x in b.split('\n')[0].split()[:2]]; r=float(re.search(r'AT right (\S+)',b)[1]); W=r<.6
        if (k=='w')==W and b.count('AT ')>=6: o=(c[0],c[1],r-c[0])
    return o
def comp(k,l=1.):
    a=Image.open(f'{D}nave-{k}-dark.png').convert('RGBA'); b=Image.open(f'{D}nave-{k}-lit.png').convert('RGBA'); W,H=a.size; x,y,r=at(k); w=int(r*W/2.35*4.798); g=Image.open(D+'window.png').convert('RGBA').resize((w,w),1); o=Image.new('RGBA',(W,H),(255,243,214,255)); o.paste(g,(int(x*W-w/2),int(y*H-w/2)),g); o=Image.eval(o.convert('RGB'),lambda v:int(min(255,v*1.12))).convert('RGBA')
    o.alpha_composite(a); q=Image.blend(o.convert('RGB'),Image.composite(b.convert('RGB'),o.convert('RGB'),b.getchannel('A')),l); return q,(x,y,w/W)
if __name__=='__main__':
    for k in 'pw':
        if not (os.path.exists(f'{D}nave-{k}-dark.png') and os.path.exists(f'{D}nave-{k}-lit.png')): continue
        for m in('dark','lit'): i=Image.open(f'{D}nave-{k}-{m}.png').convert('RGBA'); al=i.getchannel('A'); i=ImageEnhance.Brightness(i.convert('RGB')).enhance(1.24 if k=='w' else 1.08) if m=='lit' else i.convert('RGB'); i.putalpha(al); n=m+('-w' if k=='w' else ''); i.save(T+n+'.webp',quality=80,method=6); print(n,os.path.getsize(T+n+'.webp')//1024)
        q,p=comp(k); print(k,p); q.save(f'/tmp/v/nave-{k}.png')
    if os.path.exists(D+'nave-a-lit.png'):
        i=Image.open(D+'nave-a-lit.png'); i.resize((720,1200),1).save(T+'arch.webp',quality=80,method=6); print('arch',os.path.getsize(T+'arch.webp')//1024)
    def two(i,n): i=i.convert('RGB').resize((1200,900),1); i.save(T+n+'.webp',quality=80,method=6); i.resize((800,600),1).save(T+n+'-800.webp',quality=78,method=6)
    if os.path.exists(D+'nave-f-lit.png'): i=Image.open(D+'nave-f-lit.png').convert('RGBA'); b=Image.new('RGBA',i.size,(60,46,50,255)); b.alpha_composite(i); two(ImageEnhance.Brightness(b.convert('RGB')).enhance(1.35),'photo-flowers')
    q,(x,y,w)=comp('p'); W,H=q.size; two(q.crop((0,int(H*.30),W,int(H*.30)+W*3//4)).filter(ImageFilter.UnsharpMask(1.2,40)),'photo-nave') if False else None
    h=int(W*.62*.75); cx=int(x*W); cy=int(y*H); s=int(W*.66); two(q.crop((cx-s//2,cy-s*3//8,cx+s//2,cy+s*3//8)),'photo-window')
    if os.path.exists('/tmp/v/nave-w.png'): q=Image.open('/tmp/v/nave-w.png'); W,H=q.size; two(ImageEnhance.Brightness(q.crop((W//2-480,130,W//2+480,850))).enhance(1.35),'photo-nave')
