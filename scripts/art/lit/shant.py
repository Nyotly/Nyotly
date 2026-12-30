from kit import *
WH=K('#5a6e7e','#b4c2ce','#eaf0f4','#ffffff','#fff'); GR=K('#0a1c18','#2a5046','#5a8a78','#a8ccbc','#f0fff8'); WX=K('#c4b89c','#ece2ca','#fdf8ec','#fff'); CR=K('#9aa8b4','#d4dee6','#f8fbfd','#fff'); SL=K('#1a262f','#34495a','#6a8294','#b8cad6','#f0f6fa'); YL=K('#7a5a10','#d0a848','#f4dc94','#fff8dc')
def phool():
    S=900; M=M_('0 0 300 300',S,S); g=blank(S,S) # one white gardenia, seen from above
    for p,a in ((0,24),(0,140),(0,262)): m=M(f'<path transform="translate(150 150) rotate({a})" d="M0 -60Q46 -96 20 -146Q0 -158 -20 -146Q-46 -96 0 -60Z"/>'); drop(g,m,2,5,6,.22); over(g,lit(m,17,GR,1,sp=.25)); ln=M(f'<path transform="translate(150 150) rotate({a})" d="M0 -60V-140"/>',1.8); g[...,:3]*=(1-.25*ln)[...,None]
    for n,r,w,o in ((6,122,40,0),(6,98,36,30),(5,72,30,10),(4,48,24,40),(3,28,15,0)):
        for i in range(n): a=o+i*360/n; m=M(f'<path transform="translate(150 150) rotate({a})" d="M0 0Q{-w*1.5:.0f} {-r*.55:.0f} {-w*.55:.0f} {-r*.94:.0f}Q0 {-r*1.08:.0f} {w*.55:.0f} {-r*.94:.0f}Q{w*1.5:.0f} {-r*.55:.0f} 0 0Z"/>'); drop(g,m,1,4,7,.20); over(g,lit(m,17,WH,1,sp=.05,lo=.3))
    save(g,O+'gandharaj.webp',(600,600),84)
    W,H=360,720; M=M_('0 0 120 240',W,H); g=blank(W,H); c,_,_=revolve([70,76,200,216],[25,27,27,26],60,W,H,WX,3.,.7,sm_=10); over(g,c); over(g,lit(M('<ellipse cx="60" cy="76" rx="26" ry="6"/>'),5,WX,.8)); over(g,lit(M('<path d="M60 74V58" />',3),2,SL,1)); c,_,_=revolve([208,214,222,234],[20,48,50,30],60,W,H,CR,3.,1,sm_=8); drop(g,c[...,3],0,-2,4,.2); over(g,c); save(g,O+'mombatti.webp',(240,480),84)
def cheez():
    W,H=780,540; M=M_('0 0 260 180',W,H); g=blank(W,H) # a book of songs
    m=M('<path d="M18 132L40 50Q90 34 130 54Q170 34 220 50L242 132Q180 118 130 138Q80 118 18 132Z"/>'); drop(g,m,2,7,9,.3); over(g,lit(m,6,SL,1)); m=M('<path d="M26 124L46 46Q92 32 130 52Q168 32 214 46L234 124Q180 110 130 130Q80 110 26 124Z"/>'); over(g,lit(m,14,WX,1,sp=0)); ln=M('<path d="M58 60Q90 50 118 62M54 74Q88 63 118 76M50 88Q86 77 116 90M46 102Q82 91 100 98M142 62Q170 50 202 60M142 76Q172 63 206 74M144 90Q174 77 210 88M146 104Q170 94 190 96"/>',2.2); g[...,:3]=g[...,:3]*(1-.5*ln[...,None])+.5*ln[...,None]*hexc('#34495a'); over(g,lit(M('<path d="M130 52L137 152L130 146L123 152Z"/>'),3,K('#5a6e7e','#8fa6b4','#c4d4de','#fff'),1)); save(g,O+'geet.webp',(520,360),84)
    g=blank(W,H) # tea, for whoever stays
    c,_,_=revolve([140,146,158,164],[60,84,78,40],122,W,H,CR,3.,.9,sm_=10); drop(g,c[...,3],2,6,8,.28); over(g,c); over(g,lit(M('<path d="M168 80Q206 74 202 102Q194 126 160 122" />',8),6,CR,1,sp=.3)); c,_,_=revolve([62,68,112,140,150],[52,53,45,30,24],122,W,H,CR,3.,.9,sm_=14); over(g,c); over(g,lit(M('<ellipse cx="122" cy="67" rx="47" ry="10"/>'),6,K('#5a3414','#a8743c','#d8a870','#f8e4c8'),.8)); save(g,O+'chai.webp',(520,360),84)
    g=blank(W,H) # silence: one candle and one flower
    im=np.asarray(Image.open(O+'mombatti.webp').convert('RGBA').resize((240,480)),float)/255; over(g,im,150,40); 
    fl=np.asarray(Image.open(O+'gandharaj.webp').convert('RGBA').resize((300,300)),float)/255; k=fl.copy(); k[...,:3]=.1; k[...,3]=blur(k[...,3],7)*.28; over(g,k,392,226); over(g,fl,388,214); m=M('<path d="M90 20Q104 42 90 55Q76 42 90 20Z"/>'); a=lit(m,9,K('#e89a30','#ffd880','#fff4cc','#fff'),.7,sp=0); over(g,a); save(g,O+'maun.webp',(520,360),84)
def patthar():
    W,H=420,330; M=M_('0 0 140 110',W,H)
    for i,(p,cl) in enumerate((('<path d="M12 62Q10 26 58 18Q118 14 130 54Q132 92 78 98Q18 98 12 62Z"/>',SL),('<path d="M10 58Q18 18 74 16Q130 24 130 62Q120 98 66 96Q14 94 10 58Z"/>',CR),('<path d="M14 66Q4 34 48 20Q104 8 126 44Q138 82 94 96Q30 104 14 66Z"/>',K('#3a4a56','#8096a4','#b8c8d2','#eef4f8','#fff')),('<path d="M10 56Q16 26 66 20Q124 20 132 58Q128 94 78 98Q12 96 10 56Z"/>',K('#6a5e50','#b0a490','#ddd4c4','#fbf8f0','#fff')))): g=blank(W,H); m=M(p); over(g,lit(m,40,cl,1,.05,i,sp=.3)); save(g,O+f'patthar{i}.webp',(280,220),84)
if __name__=='__main__': {'phool':phool,'cheez':cheez,'patthar':patthar}[sys.argv[1]]()
