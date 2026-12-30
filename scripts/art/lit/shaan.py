# lit pieces for awards night: the lantern on its plinth
from kit import *
from kala import mk,WD,BR,STL,IV,RD,YL,BK,GR,CR,BL,PK
def lalten():
    M,g,L=mk(600,960,200,320); GD=BR; GLW=K('#e8a030','#ffd468','#fff0b0','#fffbe4','#fff')
    L('<path d="M66 60Q66 14 100 14T134 60"/>',5,GD,1.1,.5,7)
    L('<path d="M54 82H146V222H54Z"/>',50,GLW,.9,.1)
    L('<path d="M100 104L111 136L145 137L118 157L128 190L100 170L72 190L82 157L55 137L89 136Z"/>',9,GD,1.1,.45,0,0,.3,4)
    for x in (52,96.5,141): L(f'<path d="M{x} 78h7v148h-7z"/>',4,GD,1.1,.5) if x!=96.5 else None
    L('<path d="M44 86L70 54H130L156 86Z"/>',10,GD,1.1,.5); L('<path d="M78 58L86 42H114L122 58Z"/>',7,GD,1.1,.5)
    L('<path d="M42 82H158V92H42Z"/>',5,GD,1.1,.5); L('<path d="M42 216H158V228H42Z"/>',5,GD,1.1,.5); L('<path d="M58 228H142L134 246H66Z"/>',7,GD,1.1,.5)
    L('<path d="M50 246H150V306Q150 310 146 310H54Q50 310 50 306Z"/>',9,BK,1,.4); L('<path d="M66 262H134V292H66Z"/>',4,GD,1.1,.45,0,0,.2,1)
    save(g,O+'lalten-sona.webp',(400,640),88)
if __name__=='__main__': lalten()
