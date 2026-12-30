# the housing society: two balcony fronts, the water tank on the roof, and a plate of pav bhaji
from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
from natak import over_
CON=K('#6a6e86','#aeb4c8','#e4e8f2','#ffffff'); CO=K('#7a2410','#d85430','#f88a5a','#ffd0b0'); TQ=K('#0a4a54','#1a96a0','#5accc8','#d0fff4'); GN=K('#0c4a1e','#2a9a3e','#64ca5a','#c0f09a'); TER=K('#5a1e08','#b85024','#e88a54','#ffd8b8'); BLK=K('#050608','#1c2028','#3c4452','#8a96a8','#e8f0f8')
def pot(L,x,y,s,fl):
    for a in (-34,-16,2,20,38): L(f'<path transform="translate({x} {y}) scale({s}) rotate({a})" d="M0 0Q-9 -20 0 -40Q9 -20 0 0Z"/>',4,GN,.8,.14,0,.05,.25,2)
    for dx,dy in ((-14,-32),(4,-42),(18,-28)): L(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{6.5*s}"/>',4,fl,.9,.2,0,.04,.25,2)
    L(f'<path transform="translate({x} {y}) scale({s})" d="M-15 -4H15L11 22H-11ZM-17 -9H17V0H-17Z"/>',5,TER,.9,.18,0,.05,.3,2)
def balcony(f,rail,fl,wash):
    M,g,L=mk(900,540,300,180)
    if wash:
        L('<path d="M8 14Q150 34 292 14"/>',1.5,IV,.5,.1,2.5,0,.2,2)
        for x,y,c in ((40,18,TQ),(96,23,YL),(196,23,PK),(246,18,CO)): L(f'<path transform="translate({x} {y})" d="M-16 0L-4 -2Q0 3 4 -2L16 0L23 13L15 18L13 13V44H-13V13L-15 18L-23 13Z"/>',5,c,.8,.12,0,.05,.28,3)
    for i in range(17): L(f'<path d="M{14+i*16.8} 88h6v66h-6z"/>',3,rail,1,.3,0,.03,.25,2)
    for i in range(4): L(f'<circle cx="{50+i*67}" cy="122" r="17"/>',3,rail,1,.3,5,.03,.25,2)
    L('<path d="M4 80H296V91H4Z"/>',5,rail,1,.35,0,.03,.35,3); L('<path d="M0 152H300V174Q300 178 296 178H4Q0 178 0 174Z"/>',5,CON,.8,.12,0,.1,.3,3)
    if not wash: pot(L,46,66,1.05,fl); pot(L,252,66,.95,YL)
    else: pot(L,150,68,.9,fl)
    save(g,O+f,(750,450),88)
def tank():
    M,g,L=mk(720,780,240,260); L('<path d="M22 238H218V252H22Z"/>',3,CON,.8,.12,0,.1,.3,3)
    R,_,_=revolve([18,24,40,52,64,70,104,108,112,146,150,154,188,192,196,232,238],[30,34,56,92,100,102,102,98,102,102,98,102,102,98,102,102,98],120,720,780,BLK,3,1.0,sm_=2); g[:]=over_(g,R)
    L('<path d="M88 22H152V8Q152 4 148 4H92Q88 4 88 8Z"/>',5,BLK,1.1,.5,0,0,.3,3); L('<path d="M208 214H232V228H226V222H208Z"/>',3,BR,1,.4,0,0,.3,2); save(g,O+'tanki.webp',(554,600),88)
def pavbhaji():
    M,g,L=mk(840,560,300,200); L('<ellipse cx="150" cy="128" rx="144" ry="62"/>',9,STL,1,.4,0,0,.35,5); L('<ellipse cx="150" cy="122" rx="122" ry="48"/>',4,STL,.7,.2,0,0,.1,1)
    BH=K('#6a1604','#c4400e','#ee7424','#ffc070'); L('<ellipse cx="96" cy="112" rx="66" ry="35"/>',10,STL,1,.4,0,0,.35,4); L('<path d="M40 106Q50 78 96 78T152 106Q148 130 96 130T40 106Z"/>',12,BH,.9,.24,0,.28,.2,2)
    r=np.random.default_rng(3)
    for i in range(16): x,y=r.uniform(58,134),r.uniform(88,120); L(f'<path transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(0,360):.0f})" d="M0 -6Q6 0 0 6Q-6 0 0 -6Z"/>',2,GN,.8,.12,0,0,.2,1)
    L('<path d="M84 88L108 84L114 98L90 103Z"/>',5,YL,.9,.4,0,.03,.3,2); BUN=K('#5a2404','#c0701e','#eeae58','#ffe8b8')
    for x,y in ((196,86),(240,94),(204,120)): L(f'<path transform="translate({x} {y})" d="M-31 13Q-35 -25 0 -27Q35 -25 31 13Q0 23 -31 13Z"/>',14,BUN,1,.34,0,.1,.35,4)
    L('<path d="M150 146A22 22 0 0 1 192 154Q170 160 150 146Z"/>',4,YL,.8,.3,0,.04,.3,2); L('<circle cx="122" cy="152" r="13"/>',3,PK,.8,.3,5,0,.25,2); save(g,O+'pav-bhaji.webp',(750,500),88)
def samai():
    M,g,L=mk(540,900,180,300); R,_,_=revolve([118,124,132,150,160,166,220,226,232,238,262,276,290,296],[70,74,60,18,9,9,9,16,16,9,12,50,68,70],90,540,900,BR,3,1.02,sm_=2); g[:]=over_(g,R)
    R,_,_=revolve([26,40,58,72,90,104,118],[2,8,3,11,5,9,12],90,540,900,BR,3,1.02,sm_=1); g[:]=over_(g,R)
    for x in (22,54,126,158): L(f'<path transform="translate({x} 116)" d="M0 4Q-14 -10 0 -38Q14 -10 0 4Z"/>',6,K('#ff8a00','#ffc83a','#fff0a0','#fffef0'),.6,.1,0,0,0,0)
    L('<path d="M14 112Q90 100 166 112Q160 134 90 136T14 112Z"/>',9,BR,1.1,.5,0,0,.3,3); save(g,O+'samai.webp',(420,700),88)
import sys
if __name__=='__main__':
    for q in sys.argv[1:] or 'abcde': {'a':lambda:balcony('chhajja-gamle.webp',CO,PK,0),'b':lambda:balcony('chhajja-kapde.webp',TQ,RD,1),'c':tank,'d':pavbhaji,'e':samai}[q]()
