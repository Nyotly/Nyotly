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
box('saamaan', 'moving-truck', 'Moving truck packed with furniture', MV, (525, 535, 955, 985), 'truck moving furniture boxes van', only=[(525, 556), (546, 552), (560, 549), (640, 549), (860, 543), (955, 610), (955, 985), (525, 985)])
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
box('barkat', 'milk-pots-jasmine', 'Brass milk pot and cup with jasmine', MK, (862, 355, 1452, 850), 'milk pot cup brass fresh jasmine petals offering', drop=.004)
box('barkat', 'milk-cup-brass', 'Small brass cup of milk', MK, (1245, 590, 1452, 820), 'milk cup brass offering', only=[(1259, 625), (1265, 612), (1300, 602), (1350, 597), (1410, 597), (1446, 614), (1447, 640), (1427, 665), (1434, 690), (1449, 740), (1438, 790), (1402, 813), (1350, 816), (1305, 812), (1285, 801), (1265, 778), (1256, 740), (1266, 700), (1277, 668), (1263, 648)])
scene('barkat', 'scene-milk-boiling', 'Milk boiling over on the stove', MK, (0, 345, 790, 1012), 'milk pot stove flame kitchen lamp barkat')
scene('barkat', 'scene-milk-offering', 'Milk pot and cup on a woven mat', MK, (893, 345, 1536, 1012), 'milk pot cup mat jasmine offering')
# 7 Dehleez
box('dehleez', 'shoe-rack-plant-lantern', 'Shoe rack with plant and lantern', SH, (1020, 200, 1532, 940), 'shoe rack shoes plant lantern wood')
box('dehleez', 'juttis-burgundy', 'Embroidered burgundy juttis', SH, (150, 705, 475, 910), 'juttis mojari shoes embroidered burgundy')
box('dehleez', 'sandals-leather', 'Brown leather sandals', SH, (680, 725, 975, 895), 'sandals chappal leather brown')
scene('dehleez', 'scene-doorstep-shoes', 'Shoes, rangoli and diya at the open door', SH, (0, 296, 1004, 1023), 'door shoes rangoli diya threshold dehleez')
# 8 Home blessing
box('blessing', 'puja-thali-kalash', 'Puja thali with kalash and diya', PJ, (0, 340, 586, 905), 'puja thali kalash diya coconut kumkum rice incense')
box('blessing', 'woman-aarti', 'Woman carrying the aarti thali', PJ, (790, 405, 1202, 1024), 'woman aarti saree thali first')
box('blessing', 'lamp-brass-standing', 'Standing brass lamp', PJ, (1430, 735, 1536, 995), 'lamp samai brass standing diya')
box('blessing', 'temple-arch-ganesha', 'Ganesh ji in a carved arch', PJ, (1350, 412, 1536, 735), 'ganesha temple mandir arch diya', note='The right edge of the arch is cut by the edge of the supplied sheet.')
scene('blessing', 'scene-puja-thali', 'The puja thali', PJ, (0, 296, 584, 1023), 'puja thali kalash diya')
scene('blessing', 'scene-first-aarti', 'The first aarti in the new home', PJ, (596, 296, 1536, 1023), 'aarti woman home door garland ganesha')
# 9 Grand entrance
scene('entrance', 'scene-grand-entrance', 'Grand carved entrance with toran', EN, (0, 0, 1536, 1024), 'entrance door carved toran lamps urli rangoli plants opening')
box('entrance', 'toran-marigold-mango', 'Marigold, jasmine and mango-leaf toran', EN, (400, 90, 1140, 562), 'toran marigold jasmine mango garland door', drop=.0008)
box('entrance', 'lamp-brass-tall', 'Tall brass lamp, lit', PJ, (1085, 540, 1202, 858), 'lamp samai brass standing diya')
box('entrance', 'urli-lotus', 'Brass urli with floating lotus', PJ, (645, 795, 905, 908), 'urli lotus brass flowers water')
box('entrance', 'urli-small-lotus', 'Small brass bowl with lotus and flame', PJ, (1225, 785, 1355, 880), 'urli lotus diya brass small')
box('entrance', 'planter-brass-leafy', 'Leafy plant in a brass pot', PL, (150, 605, 388, 895), 'plant planter brass pot leaves')
# flowers from the corners of the sheets
for s, id, b, name in [('saamaan', 'jasmine-corner-left-a', (5, 0, 275, 175), 'left'), ('saamaan', 'jasmine-corner-right-a', (960, 0, 1236, 142), 'right'), ('khidki', 'jasmine-corner-left-b', (0, 0, 350, 243), 'left'), ('khidki', 'jasmine-corner-right-b', (1045, 0, 1536, 215), 'right'), ('dehleez', 'jasmine-corner-left-c', (0, 0, 355, 230), 'left'), ('dehleez', 'jasmine-corner-right-c', (1205, 0, 1536, 192), 'right'), ('blessing', 'jasmine-corner-left-d', (0, 0, 280, 240), 'left'), ('blessing', 'jasmine-corner-right-d', (1255, 0, 1536, 176), 'right')]:
    box(s, id, f'Jasmine spray for a top {name} corner', PL, b, 'jasmine flowers corner leaves white', drop=.004)
# 10 Indigo block print
B.CATS.append('10-indigo-block-print'); B.CAT['indigo-block-print'] = B.CATS[-1]; IN = 'indigo-block-print'
B.SHEETS['indigo'] = ('sheet-10-indigo-block-print', 'Indigo block print', 'mask', Q + ' Objects that overlap each other are separated along the edge between them.')
box('indigo', 'textiles-cushion-stack', 'Block-print cushion on folded indigo cloth', IN, (0, 30, 640, 895), 'textile cushion fabric stack indigo', only=[(30, 64), (60, 63), (130, 80), (230, 85), (330, 70), (405, 37), (430, 35), (437, 50), (422, 120), (417, 200), (427, 290), (442, 340), (464, 402), (455, 414), (560, 438), (608, 474), (613, 510), (608, 530), (585, 545), (618, 566), (622, 600), (612, 628), (594, 648), (590, 690), (590, 722), (556, 726), (520, 768), (300, 822), (200, 846), (100, 846), (0, 835), (0, 410), (62, 424), (76, 340), (72, 250), (55, 150), (33, 90)])
box('indigo', 'cushion-indigo', 'Indigo block-print cushion', IN, (0, 30, 640, 895), 'cushion pillow textile indigo', only=[(30, 64), (60, 63), (130, 80), (230, 85), (330, 70), (405, 37), (430, 35), (437, 50), (422, 120), (417, 200), (427, 290), (442, 340), (464, 402), (455, 411), (380, 403), (260, 402), (150, 409), (68, 425), (62, 418), (76, 340), (72, 250), (55, 150), (33, 90)])
box('indigo', 'bell-ceramic-hanging', 'Blue and white hanging bell', IN, (815, 0, 1010, 275), 'bell ceramic hanging blue pottery')
box('indigo', 'vase-jasmine-blue', 'Blue and white pot with jasmine', IN, (915, 175, 1225, 505), 'vase pot jasmine ceramic blue pottery', only=[(915, 175), (1225, 175), (1225, 350), (1195, 400), (1165, 400), (1163, 505), (970, 505), (970, 385), (915, 350)])
box('indigo', 'jar-ceramic-lidded', 'Blue and white lidded jar', IN, (725, 312, 955, 558), 'jar ceramic lid blue pottery', only=[(822, 335), (828, 320), (842, 317), (856, 322), (863, 338), (856, 350), (890, 357), (916, 370), (926, 380), (919, 393), (917, 400), (936, 418), (946, 450), (944, 500), (932, 536), (900, 552), (850, 556), (790, 550), (749, 532), (734, 500), (733, 450), (741, 425), (764, 403), (767, 395), (755, 383), (759, 369), (790, 356), (822, 349)])
box('indigo', 'print-block-paisley', 'Paisley printing block', IN, (585, 495, 812, 822), 'block print wood paisley', only=[(655, 499), (690, 498), (716, 511), (746, 534), (765, 566), (784, 597), (801, 632), (806, 660), (799, 693), (794, 713), (768, 754), (762, 773), (763, 789), (749, 798), (730, 810), (710, 818), (695, 817), (680, 797), (675, 772), (660, 764), (645, 755), (620, 735), (602, 715), (593, 690), (591, 655), (599, 630), (624, 605), (640, 590), (634, 578), (632, 560), (644, 520)])
box('indigo', 'print-block-flower', 'Square flower printing block', IN, (765, 650, 1012, 875), 'block print wood flower square', only=[(848, 656), (905, 670), (960, 691), (1003, 699), (1006, 760), (1004, 783), (988, 802), (948, 852), (938, 862), (925, 868), (860, 853), (776, 836), (770, 824), (769, 777), (774, 761), (799, 725), (824, 690), (837, 665)])
box('indigo', 'print-block-leaf', 'Leaf printing block', IN, (515, 720, 682, 898), 'block print wood leaf', only=[(562, 724), (600, 729), (630, 742), (647, 754), (670, 768), (680, 790), (678, 860), (669, 886), (650, 895), (610, 888), (570, 888), (540, 868), (519, 846), (518, 800), (526, 770), (545, 740)])
box('indigo', 'dye-powder-bowl', 'Wooden bowl of indigo powder', IN, (282, 805, 542, 982), 'dye powder bowl indigo wood')
box('indigo', 'cotton-branch', 'Cotton flowers on a branch', IN, (0, 838, 295, 1024), 'cotton flowers branch leaves', only=[(98, 880), (124, 849), (160, 841), (203, 854), (214, 878), (260, 878), (290, 930), (295, 1024), (0, 1024), (0, 985), (40, 895), (96, 925)])
box('indigo', 'fabric-drape-indigo', 'Draped indigo block-print cloth', IN, (612, 0, 1536, 1024), 'fabric drape textile curtain border', only=[(1305, 0), (1301, 40), (1290, 72), (1275, 120), (1262, 165), (1250, 205), (1238, 250), (1228, 300), (1218, 345), (1210, 390), (1203, 430), (1198, 480), (1194, 530), (1195, 585), (1191, 614), (1181, 642), (1166, 670), (1141, 701), (1111, 733), (1086, 761), (1061, 790), (1041, 812), (1021, 827), (1000, 842), (960, 856), (920, 873), (880, 886), (860, 890), (830, 884), (800, 886), (760, 899), (720, 921), (680, 946), (650, 966), (626, 985), (616, 1000), (626, 1015), (640, 1024), (738, 1024), (757, 1010), (770, 985), (785, 965), (805, 953), (825, 955), (840, 972), (855, 1000), (872, 1024), (1536, 1024), (1536, 0)])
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
