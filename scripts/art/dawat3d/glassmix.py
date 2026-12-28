# lays the new sherbet glasses over the feast, with soft edges
import numpy as np, glob, re; from PIL import Image, ImageFilter
T='/home/claude/nyotly/public/engine/templates/walima-001/assets/'; B={}
k='p'
for l in open('glass.log'):
    m=re.match(r'BOX (\d) \((.*)\)',l)
    if m: B.setdefault(k,[]).append((int(m[1]),[float(x) for x in m[2].split(',')]))
    if 'glass-w' in l: k='w'
    elif 'glass-p' in l: k='p' if len(B['p'])<3 else 'w'
S=[]
for k in 'pw':
    f=Image.open(f'feast-{k}.png').convert('RGB'); W,H=f.size; w=Image.open(T+f'feast-{k}.webp').convert('RGB'); d=(np.asarray(w).astype(float)-np.asarray(f)); print(k,w.size,d.mean((0,1)),d.std())
    a=np.asarray(f).astype(float)
    for i,b in B[k]:
        g=np.asarray(Image.open(f'glass-{k}{i}.png').convert('RGB')).astype(float); x0,x1,y0,y1=b[0]*W,b[1]*W,(1-b[3])*H,(1-b[2])*H; e=9
        X=np.arange(W)[None]; Y=np.arange(H)[:,None]; m=np.clip((X-x0-2)/e,0,1)*np.clip((x1-2-X)/e,0,1)*np.clip((Y-y0-2)/e,0,1)*np.clip((y1-2-Y)/e,0,1); a=a*(1-m[...,None])+g*m[...,None]
    o=Image.fromarray(a.clip(0,255).astype('u1')); o.save(f'feast2-{k}.png'); S.append(o)
    if abs(d.mean())<1.5: o.save(T+f'feast-{k}.webp',quality=82,method=6)
    else: print('graded: copy the grade')
c=Image.new('RGB',(1700,1100)); c.paste(S[0].resize((583,1100)),(0,0)); c.paste(S[1].resize((1100,619)),(595,0)); c.paste(S[0].crop((360,1120,520,1360)).resize((320,480)),(595,620)); c.paste(S[1].crop((60,540,260,720)).resize((533,480)),(925,620)); c.save('/tmp/v/a.png')
