# Every piece of the housewarming library. Read by housewarming_library.py; box() = cut-out, scene() = finished picture.
B.CATS.extend('01-keys-and-locks 02-moving-day 03-rooms-and-windows 04-families 05-first-milk 06-shoes-at-the-door 07-puja-and-lamps 08-entrance 09-plants-and-flowers'.split()); B.CAT.update({c[3:]: c for c in B.CATS})
Q = 'No real transparency: one flat picture. Cut with a saved mask.'
B.SHEETS.update({
 'chaabi': ('sheet-01-pehli-chaabi', 'Collection 1, Pehli Chaabi: the first key', 'mask', Q),
 'saamaan': ('sheet-02-saamaan', 'Collection 2, Saamaan: moving day', 'mask', Q),
 'khidki': ('sheet-03-khidki', 'Collection 3, Khidki: the window', 'mask', 'Two finished pictures of the same window, day and night, lined up with each other so one can fade into the other.'),
 'before-after': ('sheet-04-room-before-after', 'The same room, before and after', 'mask', 'Two finished pictures. The arrow painted across both was removed from the pieces; the original keeps it.'),
 'families': ('sheet-05-families', 'Collection 5, Families in their new home', 'mask', Q + ' Figures end where their picture ends.'),
 'barkat': ('sheet-06-barkat', 'Collection 6, Barkat: the first milk', 'mask', Q),
 'dehleez': ('sheet-07-dehleez', 'Collection 7, Dehleez: shoes at the door', 'mask', Q),
 'blessing': ('sheet-08-home-blessing', 'Collection 8, Home blessing', 'mask', Q),
 'entrance': ('sheet-09-grand-entrance', 'Grand entrance', 'mask', 'One finished picture of the whole entrance, 1536 x 1024.'),
})
KY, MV, RM, FM, MK, SH, PJ, EN, PL = [c[3:] for c in B.CATS]
# 1 Pehli Chaabi
box('chaabi', 'brass-lock-lotus', 'Brass lock with lotus and keyhole', KY, (160, 20, 566, 540), 'lock padlock brass lotus antique opening')
box('chaabi', 'keys-brass-four', 'Four brass keys on a ring', KY, (890, 40, 1475, 528), 'keys key ring brass antique')
box('chaabi', 'keychain-house-tassel', 'House keychain with burgundy tassel', KY, (1082, 600, 1532, 1000), 'keychain house charm tassel gold')
box('chaabi', 'hands-key-handover', 'Hands passing the first key', KY, (0, 560, 551, 1003), 'hands key handover first giving', drop=.01)
for i, (n, pts) in enumerate([('daisy', [(1262, 200), (1275, 183), (1290, 172), (1330, 165), (1395, 200), (1395, 270), (1475, 430), (1475, 480), (1350, 480), (1350, 400), (1375, 385), (1325, 290), (1280, 262), (1264, 240)])]):
    box('chaabi', f'key-brass-{n}', f'Single brass key with a {n} head', KY, (890, 160, 1475, 528), 'key single brass antique turning', only=pts)
scene('chaabi', 'scene-key-handover', 'The key is handed over', KY, (0, 556, 551, 1023), 'hands key handover first giving')
scene('chaabi', 'scene-unlocking-door', 'Unlocking the carved door', KY, (564, 556, 1019, 1023), 'door key unlocking keyhole hand wood')
# 2 Saamaan
box('saamaan', 'kitten-in-box', 'Curious kitten in a moving box', MV, (10, 105, 500, 530), 'kitten cat box moving paw cardboard')
box('saamaan', 'kitten-sleeping-box', 'Kitten asleep in a box of blankets', MV, (470, 222, 985, 540), 'kitten cat sleeping blanket box moving')
box('saamaan', 'belongings-boxes-plants', 'Boxes, plants, lamp and books', MV, (8, 540, 510, 1006), 'boxes plants lamp books basket belongings moving')
box('saamaan', 'moving-truck', 'Moving truck packed with furniture', MV, (525, 535, 955, 985), 'truck moving furniture boxes van', only=[(525, 556), (546, 552), (560, 549), (640, 546), (860, 540), (955, 610), (955, 985), (525, 985)])
scene('saamaan', 'room-empty-sunlight', 'Empty new flat in the sunlight', RM, (995, 178, 1511, 482), 'room empty apartment flat sunlight balcony')
scene('saamaan', 'living-room-unpacking', 'Living room while unpacking', RM, (957, 537, 1536, 1022), 'living room sofa boxes unpacking flowers plants', fade=1, clear=[(1316, 537, 1371, 724)], gaps=[(1371, 560, 1536, 722)])
# 3 Khidki: both pictures share one frame, 766 px apart
scene('khidki', 'window-day', 'The window by day', RM, (9, 247, 761, 972), 'window khidki day skyline sun cushions cup', 18)
scene('khidki', 'window-night', 'The window by night', RM, (775, 252, 1527, 977), 'window khidki night moon skyline lantern', 18)
box('khidki', 'lantern-brass-window', 'Glowing brass lantern', PJ, (1262, 638, 1376, 842), 'lantern brass glow light', only=[(1262, 638), (1345, 638), (1372, 712), (1371, 790), (1368, 842), (1262, 842)])
# 4 one room, before and after: the arrow across both is painted out
def no_arrow(c):
    f = Image.new('L', (c.shape[1], c.shape[0])); d = ImageDraw.Draw(f); d.polygon([(972, 374), (985, 346), (1005, 325), (1040, 309), (1082, 306), (1130, 322), (1138, 318), (1146, 317), (1152, 328), (1163, 364), (1158, 373), (1098, 368), (1096, 352), (1112, 347), (1080, 336), (1050, 338), (1022, 349), (990, 376)], fill=255)
    return smooth_fill(c, nd.binary_dilation(np.array(f) > 0, iterations=3))
scene('before-after', 'room-before', 'The room before: bare walls and paint', RM, (0, 0, 1080, 724), 'room before unfinished ladder paint buckets', repair=no_arrow)
scene('before-after', 'room-after', 'The room after: warm and furnished', RM, (1092, 0, 2172, 724), 'room after sofa living lamp plants furnished', repair=no_arrow)
# 5 Families: cut-outs end just above the leaves that cover the laps
CUT = {'couple-first-home': 476, 'grandparents-grandchildren': 498, 'parents-baby': 496, 'family-dog': 880, 'family-elders-blessing': 938}
for id, name, b, t in [('couple-first-home', 'Young couple with tea', (8, 169, 516, 576), 'couple husband wife tea saree'), ('grandparents-grandchildren', 'Grandparents with grandchildren', (530, 169, 1016, 576), 'grandparents grandchildren three generations'), ('parents-baby', 'Young parents with their baby', (1030, 169, 1528, 576), 'parents baby mother father'),
        ('family-dog', 'Family with their dog', (8, 589, 516, 1011), 'family daughter dog golden retriever'), ('children-box-house', 'Children in a box house', (530, 589, 1016, 1011), 'children boy girl box play house'), ('family-elders-blessing', 'Elders with the younger couple', (1030, 589, 1528, 1011), 'elders couple blessing grandparents')]:
    scene('families', 'scene-' + id, name, FM, b, t, 24); box('families', id, name + ', cut out', FM, (*b[:3], CUT.get(id, b[3])), t)
# 6 Barkat
box('barkat', 'milk-pot-overflowing', 'Brass pot with milk boiling over', MK, (180, 345, 745, 818), 'milk pot overflow boiling brass barkat griha pravesh', only=[(180, 345), (745, 345), (745, 700), (690, 770), (628, 792), (622, 818), (588, 818), (586, 800), (520, 804), (400, 804), (300, 790), (180, 700)])
box('barkat', 'milk-pot-brass', 'Brass pot of fresh milk', MK, (905, 355, 1352, 750), 'milk pot brass fresh', only=[(905, 355), (1352, 355), (1352, 600), (1300, 602), (1262, 618), (1257, 650), (1262, 700), (1250, 712), (1220, 712), (1140, 708), (1130, 745), (905, 750)])
box('barkat', 'milk-cup-brass', 'Small brass cup of milk', MK, (1245, 590, 1452, 820), 'milk cup brass offering')
scene('barkat', 'scene-milk-boiling', 'Milk boiling over on the stove', MK, (0, 345, 790, 1012), 'milk pot stove flame kitchen lamp barkat')
scene('barkat', 'scene-milk-offering', 'Milk pot and cup on a woven mat', MK, (812, 345, 1536, 1012), 'milk pot cup mat jasmine offering')
# 7 Dehleez
box('dehleez', 'shoe-rack-plant-lantern', 'Shoe rack with plant and lantern', SH, (1020, 200, 1532, 940), 'shoe rack shoes plant lantern wood')
box('dehleez', 'juttis-burgundy', 'Embroidered burgundy juttis', SH, (150, 705, 475, 910), 'juttis mojari shoes embroidered burgundy')
box('dehleez', 'sandals-leather', 'Brown leather sandals', SH, (680, 725, 975, 895), 'sandals chappal leather brown')
box('dehleez', 'planter-brass-peace-lily', 'Leafy plant in a carved brass pot', PL, (0, 260, 300, 775), 'plant planter brass pot leaves')
scene('dehleez', 'scene-doorstep-shoes', 'Shoes, rangoli and diya at the open door', SH, (0, 296, 1004, 1023), 'door shoes rangoli diya threshold dehleez')
# 8 Home blessing
box('blessing', 'puja-thali-kalash', 'Puja thali with kalash and diya', PJ, (0, 340, 586, 905), 'puja thali kalash diya coconut kumkum rice incense')
box('blessing', 'woman-aarti', 'Woman carrying the aarti thali', PJ, (790, 405, 1202, 1024), 'woman aarti saree thali first')
box('blessing', 'lamp-brass-standing', 'Standing brass lamp', PJ, (1430, 735, 1536, 995), 'lamp samai brass standing diya')
box('blessing', 'temple-shelf-ganesha', 'Ganesh ji on a carved shelf', PJ, (1350, 412, 1536, 735), 'ganesha temple mandir shelf diya')
scene('blessing', 'scene-puja-thali', 'The puja thali', PJ, (0, 296, 584, 1023), 'puja thali kalash diya')
scene('blessing', 'scene-first-aarti', 'The first aarti in the new home', PJ, (596, 296, 1536, 1023), 'aarti woman home door garland ganesha')
# 9 Grand entrance
scene('entrance', 'scene-grand-entrance', 'Grand carved entrance with toran', EN, (0, 0, 1536, 1024), 'entrance door carved toran lamps urli rangoli plants opening')
box('entrance', 'toran-marigold-mango', 'Marigold, jasmine and mango-leaf toran', EN, (400, 90, 1140, 562), 'toran marigold jasmine mango garland door')
box('entrance', 'lamp-brass-tall', 'Tall brass lamp, lit', PJ, (1085, 540, 1202, 858), 'lamp samai brass standing diya')
box('entrance', 'urli-lotus', 'Brass urli with floating lotus', PJ, (645, 795, 905, 908), 'urli lotus brass flowers water')
box('entrance', 'urli-small-lotus', 'Small brass bowl with lotus and flame', PJ, (1225, 785, 1355, 880), 'urli lotus diya brass small')
box('entrance', 'planter-brass-leafy', 'Leafy plant in a brass pot', PL, (150, 605, 388, 895), 'plant planter brass pot leaves')
# flowers from the corners of the sheets
for s, id, b, name in [('saamaan', 'jasmine-corner-left-a', (5, 0, 275, 175), 'left'), ('saamaan', 'jasmine-corner-right-a', (960, 0, 1236, 142), 'right'), ('khidki', 'jasmine-corner-left-b', (0, 0, 350, 243), 'left'), ('khidki', 'jasmine-corner-right-b', (1045, 0, 1536, 215), 'right'), ('dehleez', 'jasmine-corner-left-c', (0, 0, 355, 230), 'left'), ('dehleez', 'jasmine-corner-right-c', (1205, 0, 1536, 192), 'right'), ('blessing', 'jasmine-corner-left-d', (0, 0, 280, 240), 'left'), ('blessing', 'jasmine-corner-right-d', (1255, 0, 1536, 196), 'right')]:
    box(s, id, f'Jasmine spray for a top {name} corner', PL, b, 'jasmine flowers corner leaves white', drop=.004)
# 10 Indigo block print
B.CATS.append('10-indigo-block-print'); B.CAT['indigo-block-print'] = B.CATS[-1]; IN = 'indigo-block-print'
B.SHEETS['indigo'] = ('sheet-10-indigo-block-print', 'Indigo block print', 'mask', Q + ' Objects that overlap each other are separated along the edge between them.')
box('indigo', 'textiles-cushion-stack', 'Block-print cushion on folded indigo cloth', IN, (0, 30, 640, 895), 'textile cushion fabric stack indigo', only=[(0, 30), (430, 30), (440, 60), (437, 150), (425, 200), (424, 300), (440, 345), (462, 400), (470, 408), (560, 440), (612, 480), (612, 535), (622, 570), (620, 620), (596, 650), (594, 720), (560, 760), (300, 822), (190, 850), (105, 880), (0, 850)])
box('indigo', 'bell-ceramic-hanging', 'Blue and white hanging bell', IN, (815, 0, 1010, 275), 'bell ceramic hanging blue pottery')
box('indigo', 'vase-jasmine-blue', 'Blue and white pot with jasmine', IN, (915, 175, 1225, 505), 'vase pot jasmine ceramic blue pottery', only=[(915, 175), (1225, 175), (1225, 350), (1195, 400), (1165, 400), (1163, 505), (970, 505), (970, 385), (915, 350)])
box('indigo', 'jar-ceramic-lidded', 'Blue and white lidded jar', IN, (725, 312, 955, 558), 'jar ceramic lid blue pottery', only=[(790, 312), (900, 312), (928, 380), (950, 420), (950, 558), (730, 558), (732, 420), (755, 375)])
box('indigo', 'dye-bowl-indigo', 'Bowl of indigo dye with a wooden brush', IN, (880, 435, 1205, 760), 'dye bowl indigo brush', only=[(880, 530), (1080, 530), (1165, 435), (1205, 435), (1196, 480), (1150, 545), (1194, 562), (1192, 625), (1140, 706), (1110, 745), (1062, 762), (1035, 748), (1008, 740), (1010, 695), (900, 655), (884, 600)])
box('indigo', 'print-block-paisley', 'Paisley printing block', IN, (585, 495, 812, 822), 'block print wood paisley', only=[(585, 495), (812, 495), (812, 670), (772, 760), (772, 822), (680, 822), (676, 780), (590, 725), (588, 640)])
box('indigo', 'print-block-flower', 'Square flower printing block', IN, (765, 650, 1012, 875), 'block print wood flower square')
box('indigo', 'print-block-leaf', 'Leaf printing block', IN, (515, 720, 682, 898), 'block print wood leaf', only=[(515, 720), (600, 720), (640, 740), (682, 780), (682, 898), (515, 898)])
box('indigo', 'dye-powder-bowl', 'Wooden bowl of indigo powder', IN, (282, 805, 542, 982), 'dye powder bowl indigo wood')
box('indigo', 'cotton-branch', 'Cotton flowers on a branch', IN, (0, 838, 295, 1024), 'cotton flowers branch leaves')
box('indigo', 'fabric-drape-indigo', 'Draped indigo block-print cloth', IN, (610, 0, 1536, 1024), 'fabric drape textile curtain border', only=[(1300, 0), (1536, 0), (1536, 1024), (610, 1024), (610, 960), (820, 872), (1000, 838), (1100, 745), (1190, 615), (1198, 430), (1240, 210)])
scene('indigo', 'scene-indigo-craft', 'Indigo craft still life', IN, (0, 0, 1536, 1024), 'indigo block print textile ceramic background')
# 11 and 12 The four metal keys and the engraved lock
B.SHEETS['keys'] = ('sheet-11-four-keys', 'Four keys in four metals', 'mask', 'No real transparency: a faint checkerboard is painted into the picture. Cut with a saved mask. Large, upright and separate, so each key can turn.')
B.SHEETS['lock'] = ('sheet-12-brass-lock', 'Engraved brass lock', 'mask', 'No real transparency: a checkerboard is painted into the picture. Cut with a saved mask. The largest single object in the library.')
for id, name, x0, x1, t in [('key-brass-scroll', 'Brass key with a scrollwork head', 21, 466, 'brass scroll flower'), ('key-copper-heart', 'Copper key with a heart head', 564, 999, 'copper heart'), ('key-steel-ring', 'Steel key with a round head', 1172, 1542, 'steel silver ring'), ('key-bronze-star', 'Dark bronze key with a star head', 1694, 2128, 'bronze star')]:
    box('keys', id, name, KY, (x0, 0, x1, 724), 'key single antique turning opening ' + t)
box('lock', 'brass-lock-engraved', 'Engraved brass lock with lotus and flowers', KY, (0, 0, 1297, 1212), 'lock padlock brass lotus engraved antique opening large')
# 13 The ginger cat: one cat, two moods, and the room it moves into
B.SHEETS['ginger'] = ('sheet-13-ginger-cat', 'Ginger cat and empty room', 'alpha', 'Real, clean transparency, whiskers included. The room is a finished picture.')
box('ginger', 'cat-ginger-peeking', 'Ginger cat peeking out of a box', MV, (0, 0, 680, 724), 'cat kitten ginger tabby box peeking awake moving', own=True)
box('ginger', 'cat-ginger-asleep', 'The same ginger cat asleep in a box', MV, (655, 0, 1342, 724), 'cat kitten ginger tabby box sleeping blanket moving', own=True)
scene('ginger', 'room-empty-boxes', 'Sunlit empty room with moving boxes', RM, (1348, 0, 2172, 724), 'room empty apartment balcony boxes sunlight')
