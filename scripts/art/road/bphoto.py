import sys; sys.path.insert(0,'/tmp/s'); from road import frame; from PIL import Image,ImageEnhance
O='/home/claude/nyotly/public/engine/templates/bachelor-party-001/assets/'
S=Image.new('RGB',(1200,750*3//2))
for k,(n,d,z) in enumerate((('dawn',.03,21),('dusk',.64,77),('stars',.99,133))):
    im=frame(1800,1125,d,z,.44).resize((1200,750),Image.LANCZOS); im.save(O+f'photo-{n}.webp',quality=82,method=6); S.paste(im.resize((400,250)),(k*400,0))
S.crop((0,0,1200,250)).save('/tmp/s/a.png')
