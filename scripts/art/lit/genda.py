# one lit marigold
from kit import *
from kala import mk
W=H=480; M,g,L=mk(W,H,160,160); col=K('#5a1a00','#c85a00','#f48a10','#ffc040','#fff0b0'); rng=np.random.default_rng(3)
for r,n,s in ((60,20,17),(50,18,16),(39,15,15),(28,12,13),(17,8,11),(6,4,9)):
    for i in range(n):
        a=360/n*i+r*3.1; L(f'<path transform="rotate({a:.1f} 80 80) translate(80 {80-r})" d="M{-s*.62:.1f} 8Q{-s*.9:.1f} {-s*.7:.1f} {-s*.3:.1f} {-s*.92:.1f}Q0 {-s*.6:.1f} {s*.3:.1f} {-s*.92:.1f}Q{s*.9:.1f} {-s*.7:.1f} {s*.62:.1f} 8Z"/>',6,col,1.1,.05,0,.04,.3,3)
save(g,O+'genda.webp',(200,200),86)
