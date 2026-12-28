import numpy as np, os; from PIL import Image; from scipy.ndimage import gaussian_filter as g
D='/home/claude/r3d/sarson/'; T='/home/claude/nyotly/public/engine/templates/anand-karaj-001/assets/'
def grade(i,sat=1.32,gm=.86):
    a=np.asarray(i.convert('RGB')).astype(float)/255; m=a.mean(2,keepdims=True); a=m+(a-m)*sat; a=np.clip(a,0,1)**gm; a=a+.10*(a-.5)*(1-abs(2*a-1)); return Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
def sv(i,n,q=80): i.save(T+n+'.webp',quality=q,method=6); print(n,i.size,os.path.getsize(T+n+'.webp'))
def earth(i,top):   # the path between the stalks: brown earth, not slate
    a=np.asarray(i.convert('RGB')).astype(float)/255; r,gg,b=a[...,0],a[...,1],a[...,2]; mx=a.max(2); m=np.clip((b-.84*r)/.10,0,1)*np.clip((b-.80*gg)/.12,0,1)*np.clip((.62-mx)/.12,0,1); m[:int(a.shape[0]*top)]=0; m=g(m,1.1)[...,None]; l=a.mean(2,keepdims=True); return Image.fromarray((np.clip(a*(1-m)+l*np.array([1.42,1.02,.68])*1.15*m,0,1)*255).astype('u1'))
G0=grade
sv(earth(grade(Image.open(D+'way-p.png')),.56),'way-p',78)
top=earth(grade(Image.open(D+'top.png'),1.35,.80),0); sv(top,'top',76)
c=top.crop((0,0,340,340)) ; base=np.asarray(top).astype(float)/255
def crop(x,y,s=300): return base[y:y+s,x:x+s]
def tint(a,hue):   # keep light and shade, change the crop
    l=a.mean(2,keepdims=True); l=l/l.mean(); return np.clip(np.array(hue)[None,None]*l**1.25,0,1)
w=crop(985,15,200); w=np.repeat(np.repeat(w,2,0),2,1)[:300,:300]*0+np.asarray(Image.fromarray((w*255).astype('u1')).resize((300,300),3)).astype(float)/255; out={'crop0':crop(15,15,200),'crop1':tint(w,(.36,.58,.20))}
y,x=np.mgrid[:300,:300]; r=np.random.default_rng(2); n=g(r.normal(size=(300,300)),(1,5)); n/=n.std(); f=.5+.5*np.sin((x*.35+y*.94)*2*np.pi/25); out['crop2']=np.clip(np.array([.55,.36,.22])*(.55+.55*f+.10*n)[...,None],0,1)
z=tint(np.asarray(Image.fromarray((crop(15,985,200)*255).astype('u1')).resize((300,300),3)).astype(float)/255,(.24,.46,.24)); s=.72+.42*(np.sin((x*.92-y*.4)*2*np.pi/20)>-.1); out['crop3']=np.clip(z*g(s.astype(float),1.2)[...,None],0,1)
for k,a in out.items(): sv(Image.fromarray((a*255).astype('u1')).resize((420,420),1),k,72)
for i in range(6):
    a=Image.open(f'{D}stalk{i}.png').convert('RGBA'); al=a.getchannel('A'); q=grade(a,1.25,.88).convert('RGBA'); q.putalpha(al); sv(q.resize((272,842),1),f'stalk{i}',78)
def two(i,n): sv(i,n,80); j=i.resize((800,round(800*i.height/i.width)),1); sv(j,n+'-800',78)
two(top.crop((0,150,1200,1050)),'photo-above')
p=earth(grade(Image.open(D+'way-p.png')),.56); two(p.crop((0,880,900,1555)).resize((1200,900),1),'photo-bloom')
if os.path.exists(D+'way-w.png'): i=earth(grade(Image.open(D+'way-w.png')),.58); sv(i,'way-w',78); two(i,'photo-dawn')
S=Image.new('RGB',(1500,700),(200,190,210)); S.paste(p.resize((360,680)),(0,0)); S.paste(top.resize((500,500)),(370,0)); S.paste(p.crop((0,880,900,1555)).resize((400,300)),(880,0))
for k in range(4): S.paste(Image.open(T+f'crop{k}.webp').resize((180,180)),(370+k*190,510))
for k in range(6): a=Image.open(T+f'stalk{k}.webp').resize((64,198)); S.paste(a,(890+k*66,305),a)
S.save('/tmp/v/x.png')
