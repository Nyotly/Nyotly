# four festival players, put together from the lit peg people and the lit instruments
import sys; from PIL import Image, ImageDraw, ImageFilter
import numpy as np
I='/tmp/lit/'
def op(n): return Image.open(I+n+'.webp').convert('RGBA')
def crop(im): return im.crop(im.getbbox())
def hand(c,S=44):
    y,x=np.mgrid[0:S*2,0:S*2]/S-1.; r=np.hypot(x,y); z=np.sqrt(np.clip(1-r*r,0,1)); l=np.clip(.62+.62*(-.4*x-.55*y+.7*z),0,1.22); a=np.clip((1-r)*S/2,0,1)
    o=np.dstack([np.clip(l*k,0,255) for k in c]+[a*255]).astype('uint8'); return Image.fromarray(o).resize((S,S),Image.LANCZOS)
def put(b,im,cx,cy,h=None,rot=0):
    im=crop(im)
    if h: im=im.resize((int(im.width*h/im.height),int(h)),Image.LANCZOS)
    if rot: im=im.rotate(rot,Image.BICUBIC,expand=True)
    sh=Image.new('RGBA',im.size,(40,5,30,0)); sh.putalpha(im.getchannel('A').point(lambda v:int(v*.4))); sh=sh.filter(ImageFilter.GaussianBlur(5)); b.alpha_composite(sh,(max(0,int(cx-im.width/2+3)),max(0,int(cy-im.height/2+9)))); b.alpha_composite(im,(max(0,int(cx-im.width/2)),max(0,int(cy-im.height/2))))
SK=[(190,130,85),(150,98,62),(215,160,115)]
def make(i,who,f):
    b=Image.new('RGBA',(480,540),(0,0,0,0)); put(b,op(who),240,290,470); f(b); b.save(I+f'kalakar{i}.webp',quality=88); print(i,b.getbbox())
def g(b): put(b,op('guitar'),250,365,370,-62); b.alpha_composite(hand(SK[2],52),(150,330)); b.alpha_composite(hand(SK[2],52),(330,292))
def d(b): put(b,op('dhol'),240,400,190); b.alpha_composite(hand(SK[1],54),(92,352)); b.alpha_composite(hand(SK[1],54),(334,352))
def t(b): put(b,op('santra'),243,382,138); im=crop(op('saaz2')); im=im.crop((0,0,im.width,int(im.height*.56))); put(b,im,312,212,120,6); b.alpha_composite(hand(SK[0],50),(262,214)); b.alpha_composite(hand(SK[0],50),(306,226))
def m(b): put(b,op('santra'),240,384,138); im=crop(op('mike')); im=im.crop((0,0,im.width,int(im.height*.45))); put(b,im,262,268,104,-24); b.alpha_composite(hand(SK[2],52),(252,292))
make(0,'dost4',g); make(1,'dost0',d); make(2,'dost2',t); make(3,'dost1',m)
