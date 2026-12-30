"""Mithila: each painting at twice its size with its paper made clear, and beside it a map of when each spot is painted: ink first, growing from
the ground up, then every shape filled from its middle outward."""
import sys,os,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
import torch; torch.set_num_threads(2)
from apply import net
L='/home/claude/nyotly/design-library/mithila-wedding/'; O='/home/claude/nyotly/public/engine/templates/mithila-wedding-001/assets/wall/'; os.makedirs(O,exist_ok=True)
J=dict(cover=('main-artwork/mithila-wedding-cover-v1',(.5,1)),couple=('bride-groom/mithila-couple-v1',(.5,1)),bride=('bride-groom/mithila-bride-v1',(.5,0)),groom=('bride-groom/mithila-groom-v1',(.5,0)),kohbar=('bride-groom/mithila-kohbar-scene-v1',(.5,1)),mandap=('main-artwork/mithila-wedding-mandap-v1',(.5,1)),
 baraat=('rituals/mithila-baraat-v1',(0,1)),doli=('rituals/mithila-doli-v1',(0,1)),havan=('rituals/mithila-havan-pheras-v1',(.5,1)),mehendi=('rituals/mithila-mehendi-hands-v1',(.5,1)),haldi=('rituals/mithila-haldi-bowl-v1',(.5,1)),kalash=('rituals/mithila-kalash-v1',(.5,1)),thali=('rituals/mithila-thali-v1',(.5,1)),sweets=('rituals/mithila-sweets-v1',(.5,1)),room=('rituals/mithila-kohbar-icon-v1',(.5,1)),
 peacock=('motifs/mithila-peacock-v1',(.2,1)),fish=('motifs/mithila-fish-pair-v1',(.5,.5)),lotus=('motifs/mithila-lotus-v1',(.5,1)),sun=('motifs/mithila-sun-moon-v1',(.4,.5)),parrot=('motifs/mithila-parrot-v1',(0,1)),turtle=('motifs/mithila-turtle-v1',(0,1)),elephant=('motifs/mithila-elephant-v1',(1,1)),bamboo=('motifs/mithila-bamboo-v1',(.5,1)),village=('section-backgrounds/mithila-venue-background-v1',(0,1)),arch=('borders-frames/mithila-arch-v1',(.5,0)),border=('borders-frames/mithila-wedding-border-v1',(.5,1)))
def up(im):
    a=np.array(im.convert('RGBA')).astype('float32'); al=a[...,3]; i=nd.distance_transform_edt(al<70,return_distances=False,return_indices=True); rgb=a[...,:3][i[0],i[1]]
    with torch.no_grad(): o=net(torch.from_numpy(rgb.copy()).permute(2,0,1)[None]/255)[0].clamp(0,1).permute(1,2,0).numpy()*255
    A=np.array(Image.fromarray(al.astype('uint8')).resize((im.width*2,im.height*2),Image.LANCZOS)).astype('float32'); return o,np.clip((A-128)*1.25+128,0,255)
def run(k):
    src,seed=J[k]; im=Image.open(L+src+'.png'); keyed=im.mode!='RGBA' or np.array(im.convert('RGBA'))[...,3].min()>250; o,A=up(im)
    if keyed:   # the painted paper becomes clear; the page has its own
        s=o.reshape(-1,3); lum=s.mean(1); q=s[(lum>205)]; paper=np.median(q,0); bl=np.stack([nd.gaussian_filter(np.where((o.mean(2)>205),o[...,c],paper[c]),24) for c in range(3)],2); d=np.sqrt((((o-bl)*np.array([1,1,.62]))**2).sum(2)); A=np.clip((d-17)/34,0,1); A=A*255; f=(A/255)[...,None]; o=np.clip((o-bl*(1-f))/np.maximum(f,.12),0,255)*(f>.02)+o*(f<=.02)
    h,w=A.shape; sm=lambda a:a[::2,::2]; lum=sm(o.mean(2)); al=sm(A)>60; H,W=lum.shape; yy,xx=np.mgrid[0:H,0:W]; D=np.hypot(xx-seed[0]*W,yy-seed[1]*H); D/=D.max(); rng=np.random.default_rng(5); no=nd.gaussian_filter(rng.random((H,W)),14); no=(no-no.min())/np.ptp(no); D=np.clip(D*.86+no*.14,0,1)
    ink=(lum<92)&al; T=np.ones((H,W)); T[ink]=D[ink]*.52; q=(sm(o)/52).astype(int); key=q[...,0]*36+q[...,1]*6+q[...,2]; fill=al&~ink; lab,n=nd.label(nd.binary_opening(fill,iterations=1)); idx=np.arange(1,n+1)
    if n:
        dt=nd.distance_transform_edt(lab>0); mx=nd.maximum(dt,lab,idx); md=nd.mean(D,lab,idx); r=rng.random(n)*.10; m=np.r_[1,mx]; t0=np.r_[1,.26+np.array(md)*.50+r]; T2=t0[lab]+.13*(1-dt/m[lab]); sel=lab>0; T[sel]=T2[sel]
        rest=fill&~sel; i=nd.distance_transform_edt(~sel,return_distances=False,return_indices=True); T[rest]=T[i[0],i[1]][rest]
    e=nd.distance_transform_edt(~al,return_distances=False,return_indices=True); T=np.clip(T[e[0],e[1]],0,.985)
    g=nd.binary_dilation(A>6,iterations=5); o[~g]=(238,214,170); A[A<7]=0
    Image.fromarray(np.dstack([o,A]).round().astype('uint8'),'RGBA').save(O+k+'.webp',quality=72,method=6,alpha_quality=80); Image.fromarray((T*255).astype('uint8')).save(O+k+'-t.webp',quality=55,method=6); print(k,(w,h),keyed,os.path.getsize(O+k+'.webp')//1024,os.path.getsize(O+k+'-t.webp')//1024,flush=True)
for k in sys.argv[1:] or J: run(k)
