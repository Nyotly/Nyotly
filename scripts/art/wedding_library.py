"""NYOTLY master wedding artwork library: builds public/assets/nyotly-wedding/ from the untouched original sheets.
Run: python3 -I scripts/art/wedding_library.py [upload folder]   (needs numpy, scipy, Pillow; the folder is only needed to add new originals)
Every piece is saved at its real size (never enlarged): PNG = lossless cut-out, WebP = what web pages load.
The catalogue (asset-manifest.json) is written from the files themselves, so sizes and transparency are measured, not typed."""
import sys, json, hashlib, shutil, os
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
ROOT = Path(__file__).resolve().parents[2]
ORIG, OUT, REFS = ROOT/'design-library/originals/nyotly-wedding', ROOT/'public/assets/nyotly-wedding', ROOT/'design-library/nyotly-wedding/reference-pieces'
CATS = '''01-bride 02-groom 03-couple 04-ganesh-and-pooja 05-bride-family 06-groom-family 07-wedding-events 08-wedding-rituals 09-baraat-and-celebrations 10-palace-and-architecture 11-wedding-mandap 12-floral-elements 13-decorative-elements 14-opening-and-envelope 15-dress-code-fashion 16-guest-information 17-food-and-dining 18-gifts-and-blessings 19-invitation-stationery 20-photography-and-memories 21-guest-upload 22-timeline-and-countdown 23-travel-and-weather 24-family-moments 25-micro-decorations 26-backgrounds 27-animation-assets 28-colour-palettes-and-themes'''.split()
CAT = {c[3:]: c for c in CATS}
# key: (upload id, file name, title, how the background is removed, quality notes)
SHEETS = {
 'couple-a': ('e4a79587', 'sheet-01-bride-groom-couple-a', 'Bride, groom and couple, set A', 'alpha', 'Figures are about 300 px tall; busts and half-figures end at the frame edge.'),
 'couple-b': ('07727bab', 'sheet-02-bride-groom-couple-b', 'Bride, groom and couple, set B', 'alpha', 'Figures are about 300 px tall; faces differ from set A, so do not mix the two sets in one invitation.'),
 'pooja-a': ('cff9dfb8', 'sheet-03-ganesh-pooja-a', 'Ganesh ji and pooja elements, set A', 'alpha', 'Noisy semi-transparent background; soft pale shadows remain under some objects.'),
 'pooja-b': ('883d1aaa', 'sheet-04-ganesh-pooja-b', 'Ganesh ji and pooja elements, set B', 'alpha', 'Noisy semi-transparent background; soft pale shadows remain under some objects.'),
 'bride-fam': ('67c6cfd1', 'sheet-05-bride-family', "Bride's family", 'key', 'No real transparency: the checkerboard is painted into the picture, so edges are keyed and may show a thin pale line on dark colours.'),
 'groom-fam': ('cdcea4d9', 'sheet-06-groom-family', "Groom's family", 'alpha', 'Portraits touch each other on the sheet; neighbours are separated by a straight cut at the shoulder.'),
 'events': ('8109748b', 'sheet-07-wedding-events', 'Wedding events and celebrations', 'alpha', 'Several scenes run into rounded panels and end at the panel edge.'),
 'palace': ('c2d8f75c', 'sheet-08-palace-architecture', 'Royal palace, architecture and mandap', 'key', 'No real transparency: painted checkerboard; pale gaps can remain inside leaves and columns.'),
 'floral': ('da959102', 'sheet-09-florals-ornaments', 'Flowers, garlands and ornaments', 'alpha', 'Good transparency; finest threads are faint.'),
 'opening': ('e67e8d72', 'sheet-10-opening-animation-decor', 'Opening, animation and decorative elements', 'alpha', 'Envelope, wax seal and plaque carry an illustrative "N" that is not the NYOTLY logo.'),
 'dress-board': ('0532b3c2', 'sheet-11-dress-code-board', 'Dress code edition (inspiration board)', 'none', 'Finished collage with a redrawn NYOTLY logo and misspelt Hindi line: never publish the board itself.'),
 'dress-board-2': ('38687596', 'sheet-14-dress-code-complete-board', 'Dress code collection, complete wedding edition (inspiration board)', 'none', 'Finished collage with a redrawn NYOTLY logo and garbled Hindi: never publish the board itself.'),
 'dress-a': ('dcc325cc', 'sheet-12-dress-code-individual', 'Individual dress code inspiration', 'key', 'No real transparency (painted checkerboard); name labels cover the hems and shoes.'),
 'dress-b': ('fc3ad26a', 'sheet-13-dress-code-expanded', 'Expanded dress code collection', 'alpha', 'Real transparency; best source for the outfits. Neighbouring skirts touch and are separated along the hem.'),
 'guest-info': ('e97119b9', 'sheet-15-guest-information', 'Guest information collection', 'none', 'Finished board on a cream background with a redrawn NYOTLY logo and sample venue, dates and phone number: never publish the board itself. Cards are about 210 px wide.'),
 'food': ('e84b1e80', 'sheet-16-food-dining', 'Food and dining collection', 'none', 'Finished board on a cream background with a redrawn NYOTLY logo and garbled Hindi: never publish the board itself. Name labels cover the lowest edge of some dishes.'),
}
A, B, F = 'couple set A', 'couple set B', 'family set'
P = []   # (sheet, id, name, category, detected parts, box, tags, uses, options)
def p(sheet, id, name, cat, parts=(), box=None, tags='', uses='', **o): P.append((sheet, id, name, cat, parts, box, tags.split(), uses.split(), o))
def many(sheet, cat, tags, uses, rows, **o):
    for parts, id, name, extra, *r in rows: p(sheet, id, name, cat, parts, r[0] if r else None, f'{tags} {extra}', uses, **{**o, **(r[1] if len(r) > 1 else {})})
HB, HG, HC = 'homepage couple-introduction', 'homepage couple-introduction', 'homepage couple-introduction closing'
for S, who, rows in (('couple-a', A, [((2,),'bride-maroon-standing-a','Maroon bride, standing','full-body front'),((1,),'bride-maroon-bouquet-a','Maroon bride with lilies','three-quarter bouquet'),((3,),'bride-maroon-namaste-a','Maroon bride, namaste','half-body namaste welcome'),((4,),'bride-maroon-portrait-a','Maroon bride, portrait','portrait jewellery'),((5,),'bride-maroon-twirl-a','Maroon bride, twirl','full-body twirl'),((6,),'bride-maroon-profile-a','Maroon bride, profile','portrait profile'),((7,),'bride-maroon-seated-a','Maroon bride on a throne','full-body seated throne')]),
 ('couple-b', B, [((1,),'bride-floral-standing-b','Floral bride, standing','full-body front'),((2,),'bride-floral-bouquet-b','Floral bride with roses','full-body bouquet'),((3,),'bride-floral-namaste-b','Floral bride, namaste','full-body namaste welcome'),((4,),'bride-floral-twirl-b','Floral bride, twirl','full-body twirl'),((5,),'bride-floral-profile-b','Floral bride, profile','portrait profile'),((6,),'bride-floral-portrait-b','Floral bride, portrait','portrait jewellery'),((7,),'bride-floral-seated-b','Floral bride, seated','full-body seated')])):
    many(S, 'bride', 'bride maroon royal', HB, rows, who=who + ' · bride')
for S, who, rows in (('couple-a', A, [((9,),'groom-ivory-standing-a','Ivory groom, standing','full-body front'),((8,),'groom-ivory-portrait-a','Ivory groom, portrait','portrait garland'),((13,),'groom-ivory-namaste-a','Ivory groom, namaste','three-quarter namaste welcome'),((12,),'groom-ivory-talwar-a','Ivory groom with talwar','three-quarter sword'),((11,),'groom-ivory-safa-a','Ivory groom, touching the safa','half-body safa'),((14,),'groom-ivory-seated-a','Ivory groom on a throne','full-body seated throne'),((10,),'groom-ivory-walking-a','Ivory groom, walking','full-body walking')]),
 ('couple-b', B, [((10,),'groom-embroidered-standing-b','Embroidered groom, standing','full-body front'),((8,),'groom-embroidered-namaste-b','Embroidered groom, namaste','three-quarter namaste welcome'),((9,),'groom-embroidered-talwar-b','Embroidered groom with talwar','three-quarter sword'),((11,),'groom-embroidered-safa-b','Embroidered groom, touching the safa','half-body safa'),((14,),'groom-embroidered-seated-b','Embroidered groom on a throne','full-body seated throne'),((12,),'groom-embroidered-portrait-b','Embroidered groom, portrait','portrait'),((13,),'groom-embroidered-profile-b','Embroidered groom, profile','portrait profile')])):
    many(S, 'groom', 'groom ivory sherwani safa royal', HG, rows, who=who + ' · groom')
many('couple-a', 'couple', 'couple bride groom royal', HC, [((16,),'couple-together-a','Couple, standing together','full-body'),((17,),'couple-embrace-a','Couple, gentle embrace','half-body tender'),((18,),'couple-close-a','Couple, holding close','three-quarter tender',(440,640,672,985)),((18,),'couple-garland-a','Groom adjusting the garland','three-quarter jaimala garland',(672,640,915,985)),((19,),'couple-throne-a','Couple on a throne','full-body seated throne'),((15,),'couple-hand-in-hand-a','Couple, hand in hand','full-body walking')], who=A)
many('couple-b', 'couple', 'couple bride groom royal', HC, [((15,),'couple-together-b','Couple, standing together','full-body'),((19,),'couple-leading-b','Couple, bride leading','full-body walking'),((16,),'couple-hand-in-hand-b','Couple, hand in hand','full-body walking'),((18,),'couple-garlands-b','Couple with garlands','seated jaimala garland'),((23,),'couple-throne-b','Couple on a throne','full-body seated throne tender'),((21,),'couple-face-to-face-b','Couple, face to face','half-body tender'),((17,),'couple-namaste-b','Couple, namaste','full-body namaste welcome')], who=B)
GP = ('ganesh ganpati god blessing auspicious', 'opening homepage blessing')
many('pooja-a', 'ganesh-and-pooja', *GP, [((3,14),'ganesh-lotus-a','Ganesh ji on a lotus','seated lotus'),((1,),'ganesh-standing-a','Ganesh ji, standing','standing'),((5,),'ganesh-seated-a','Ganesh ji, seated','seated modak'),((2,),'ganesh-throne-a','Ganesh ji on a throne','throne'),((),'ganesh-line-a','Ganesh ji, gold line','line-art gold',(1086,58,1250,366)),((4,),'ganesh-portrait-a','Ganesh ji, portrait','portrait')])
many('pooja-b', 'ganesh-and-pooja', *GP, [((3,),'ganesh-lotus-b','Ganesh ji on a lotus with flowers','seated lotus'),((1,),'ganesh-standing-b','Ganesh ji, standing with modak','standing modak'),((5,),'ganesh-seated-b','Ganesh ji, seated with garland','seated lotus garland'),((2,),'ganesh-throne-b','Ganesh ji on a throne','throne'),((19,37),'ganesh-line-b','Ganesh ji, gold line with lotus','line-art gold',(1080,28,1280,382)),((6,),'ganesh-portrait-b','Ganesh ji, portrait with modak','portrait modak')])
PO = ('pooja ritual auspicious', 'blessing events section-heading')
many('pooja-a', 'ganesh-and-pooja', *PO, [((37,),'kalash-marigold','Kalash with marigolds','kalash coconut'),((38,),'samai-single','Brass lamp, single flame','diya lamp'),((40,),'havan-kund-roses','Havan kund with roses','havan fire'),((43,),'thali-pooja-a','Pooja thali with diya and roses','thali diya'),((44,),'akshat-bowl-large','Bowl of rice (akshat)','akshat rice'),((45,),'akshat-bowl-saffron','Bowl of saffron rice','akshat rice'),((53,),'mauli-coil','Sacred thread (mauli), coil','mauli kalava'),((52,),'lotus-pink-a','Pink lotus','lotus flower'),((54,),'shankh-gold-a','Conch with gold work','shankh conch'),((50,),'bells-temple-pair','Pair of temple bells','bell ghanti'),((51,),'rangoli-diya','Flower rangoli with diya','rangoli diya')])
many('pooja-b', 'ganesh-and-pooja', *PO, [((50,),'kalash-hibiscus','Kalash with hibiscus','kalash coconut'),((48,),'samai-five-flame','Brass lamp, five flames','diya lamp',(366,394,516,700)),((49,),'havan-kund-garland','Havan kund with garland','havan fire'),((52,),'thali-pooja-b','Pooja thali with haldi and kumkum','thali haldi kumkum'),((53,),'mauli-tassels','Sacred thread with tassels','mauli kalava'),((68,),'lotus-pink-b','Pink lotus with leaves','lotus flower'),((69,),'shankh-gold-b','Conch, open side','shankh conch'),((62,),'bells-floral-pair','Pair of bells with flowers','bell ghanti'),((65,),'rangoli-lotus','Flower rangoli, lotus','rangoli'),((63,),'diya-petals','Diya with petals','diya lamp')])
for S, side, colour, rows, groups in (
 ('bride-fam','bride','maroon',[((2,),'father','Father',(8,0,314,268)),((3,),'mother','Mother',(318,6,553,285)),((3,),'grandfather','Grandfather',(553,6,781,285)),((1,),'grandmother','Grandmother',(780,24,1033,285)),((1,),'brother','Brother',(1033,0,1262,278)),((4,),'sister','Sister',None)],
  [((2,),'parents','with parents',(8,275,512,572),[(8,268,148,287),(243,268,512,287)]),((6,),'grandparents','with grandparents',None,[]),((1,),'siblings','with brother and sister',(993,285,1536,572),[]),((7,),'portrait-large','large family portrait',None,[]),((8,),'standing-five','five standing together',None,[])]),
 ('groom-fam','groom','green',[((2,),'father','Father',None),((3,),'mother','Mother',(328,6,551,297)),((3,),'grandfather','Grandfather',(551,6,803,297)),((1,3),'grandmother','Grandmother',(803,20,1044,298)),((1,),'brother','Brother',(1044,0,1274,298)),((4,),'sister','Sister',None)],
  [((3,),'parents','with parents',(4,298,522,596),[]),((3,),'grandparents','with grandparents',(522,298,1030,596),[]),((5,),'siblings','with brother and sister',None,[]),((6,),'portrait-large','large family portrait',None,[]),((7,),'standing-five','five standing together',None,[])])):
    for parts, r, n, box in rows: p(S, f'{side}-{r}', f"{side.title()}'s {n.lower()}", f'{side}-family', parts, box, f'family {r} portrait {side}-side {colour}', 'family-introduction', who=f"{F} · {side}'s {n.lower()}")
    for parts, r, n, box, minus in groups: p(S, f'{side}-family-{r}', f'{side.title()} {n}', 'family-moments' if r in ('parents','grandparents','siblings') else f'{side}-family', parts, box, f'family group {r} {side}-side {colour}', 'family-introduction gallery', who=F, minus=minus, group=True)
many('events', 'wedding-events', 'event scene', 'events timeline', [((1,),'event-roka-tilak','Roka and tilak','roka tilak'),((2,),'event-ring-ceremony','Ring ceremony','engagement sagai ring'),((3,),'event-haldi','Haldi','haldi yellow'),((4,),'event-mehendi','Mehendi','mehendi henna green'),((5,),'event-sangeet-dance','Sangeet dance','sangeet dance music'),((10,),'event-lounge-seating','Lantern lounge','cocktail lounge seating'),((25,),'event-reception','Reception couple','reception',None,dict(panel=1))], group=True)
many('events', 'wedding-rituals', 'ritual scene', 'events timeline', [((8,),'ritual-jaimala','Jaimala','jaimala varmala garland'),((9,),'ritual-bride-entry','Bride under the phoolon ki chadar','bride entry chadar'),((24,),'ritual-vivah-havan','Wedding rites at the fire','vivah pandit havan'),((20,),'ritual-pheras','Pheras','pheras seven-vows fire'),((21,),'ritual-sindoor','Sindoor daan','sindoor'),((22,),'ritual-vidaai','Vidaai','vidaai farewell',None,dict(panel=1)),((19,),'ritual-griha-pravesh','Griha pravesh','griha-pravesh welcome kalash',None,dict(panel=1))], group=True)
p('events','baraat-horse-dhol','Baraat with horse and dhol','baraat-and-celebrations',(7,),None,'baraat ghodi horse dhol band groom','events timeline',group=True)
many('palace', 'palace-and-architecture', 'architecture palace venue', 'homepage venue background', [((3,),'palace-front','Royal palace, front','facade',(0,0,650,398)),((2,),'palace-corridor','Arched corridor with bougainvillea','corridor arch lantern'),((32,),'palace-courtyard','Courtyard with lotus pool','courtyard pool'),((29,),'palace-gate','Grand floral gate','gate entrance arch opening'),((30,),'palace-chhatri','Domed chhatri','pavilion'),((31,),'palace-staircase','Floral staircase','stairs'),((39,),'palace-jharokha','Jharokha balcony','jharokha window'),((52,),'palace-jaali-window','Jaali window with flowers','jaali window')])
many('palace', 'wedding-mandap', 'mandap stage', 'venue events homepage', [((1,),'mandap-floral-chandelier','Floral mandap with chandelier','ceremony chandelier'),((43,),'mandap-bell-arch','Carved arch with bells','arch bell'),((49,),'mandap-rose-arch','Rose arch','arch roses frame'),((40,),'mandap-couple-stage','Couple stage with sofa','sofa reception drapes')])
FL = ('flower floral', 'homepage section-heading background')
many('floral', 'floral-elements', *FL, [((3,),'floral-corner-left','Floral corner, left','corner rose lily',(8,5,306,330),dict(minus=[(75,216,306,330)])),((2,),'floral-corner-right','Floral corner, right','corner rose lily',(1254,3,1536,276),dict(minus=[(1290,60,1318,276),(1358,160,1472,276)])),((1,85,88),'toran-rose-jasmine','Rose and jasmine toran','toran garland door',(310,2,898,246)),((108,),'bouquet-rose-lily','Rose and lily bouquet','bouquet',(44,222,286,428)),((105,118),'lotus-pink-bud','Pink lotus with bud','lotus',(292,245,486,416)),((110,),'roses-red-trio','Three red roses','rose red',(494,252,663,430)),((117,),'jasmine-cluster','Jasmine cluster','jasmine mogra'),((126,),'lily-pink','Pink lily','lily',(842,304,1026,430)),((123,),'hydrangea-white','White hydrangea','hydrangea'),((139,),'floral-arch-draped','Draped floral arch','arch frame',(8,435,290,726),dict(minus=[(92,690,205,726)])),((142,),'floral-curtain-strings','Hanging flower curtain','curtain jasmine'),((144,),'floral-urn','Flowers in a brass urn','urn vase'),((192,),'jasmine-sprig','Jasmine sprig','jasmine',(1042,655,1170,816)),((182,),'varmala-pair','Pair of wedding garlands','varmala garland jaimala'),((228,262),'jasmine-buds','Jasmine buds','bud',(430,726,580,836)),((241,),'leaf-mango','Leaf','leaf',(590,730,728,806)),((295,),'marigold-cluster','Marigolds','marigold genda haldi'),((),'sprig-pink-buds','Pink blossom sprig','sprig',(12,700,216,878)),((143,),'mango-leaf-toran','Mango leaves','mango toran auspicious',(1282,430,1368,612))])
many('floral', 'decorative-elements', 'ornament decor', 'section-heading homepage', [((12,55),'chandelier-floral','Floral chandelier','chandelier hanging',(862,2,1092,306),dict(minus=[(862,2,908,112),(1060,2,1092,112)])),((79,),'lantern-gold-a','Gold lantern on a chain','lantern light hanging',(1256,72,1352,390)),((89,),'lantern-gold-b','Gold lantern','lantern light hanging'),((133,),'umbrella-maroon-royal','Royal umbrella, maroon','umbrella chhatra rajasthani'),((138,),'umbrella-ivory-royal','Royal umbrella, ivory','umbrella chhatra rajasthani'),((134,156),'bells-bow-pair','Bells with maroon bow','bell',(752,430,886,618)),((217,),'rangoli-marigold-diya','Marigold rangoli with diya','rangoli diya'),((300,),'petal-bowl','Brass bowl of rose petals','petals bowl welcome')])
many('floral', 'micro-decorations', 'micro ornament', 'divider section-heading', [((20,),'jasmine-string-1','Jasmine string 1','string hanging'),((21,),'jasmine-string-2','Jasmine string 2','string hanging'),((14,),'jasmine-string-3','Jasmine string 3, long','string hanging'),((18,),'jasmine-string-4','Jasmine string 4','string hanging'),((147,),'ornament-diamond-drops','Diamond ornament with drops','jewel hanging',(893,430,1009,616),dict(allbox=1)),((178,196,197),'ornament-lotus-scroll','Lotus scroll ornament','divider gold',(306,612,686,720)),((181,),'divider-jewel-bar','Jewelled bar divider','divider gold',(688,632,1072,694)),((188,),'latkan-jasmine-large','Jasmine latkan, large','latkan hanging',(1357,628,1448,940)),((193,183,194),'latkan-jasmine-small','Jasmine latkan, small','latkan hanging',(1459,640,1533,908)),((299,),'ornament-lotus-crest','Lotus crest','crest gold'),((314,),'divider-vine-short','Vine divider, short','divider gold'),((312,),'divider-vine-wave','Vine divider, wave','divider gold'),((313,),'divider-vine-scallop','Vine divider, scalloped','divider gold'),((316,),'border-jewel-lace','Jewelled lace border','border lace gold')])
many('floral', 'animation-assets', 'petals falling particle', 'opening transition', [((236,239,263,267),'petals-red-pile','Red rose petals','rose red',(228,738,432,832)),((304,305,306),'petals-pink-pile','Pink rose petals','rose pink')])
many('opening', 'animation-assets', 'motion', 'opening transition closing', [((16,25,31,38),'petals-scatter','Scattered petals','petals falling particle',(14,350,372,490)),((),'light-trail-gold','Golden light trail','light trail glow',(616,370,892,470),dict(glow=1)),((),'sparkles-gold','Golden sparkles','sparkle glow particle',(950,340,1240,470),dict(glow=1)),((13,),'light-rays-gold','Golden light rays','light rays glow',None,dict(soft=1)),((48,54),'doves-pair','Pair of doves','dove bird closing'),((48,),'dove-left','Dove, left','dove bird closing'),((54,),'dove-right','Dove, right','dove bird closing'),((49,),'ribbon-maroon-flow','Flowing maroon ribbon','ribbon fabric'),((51,),'ribbon-ivory-flow','Flowing ivory ribbon','ribbon fabric'),((53,),'dupatta-maroon-flow','Flowing maroon dupatta','fabric drape')])
many('opening', 'invitation-stationery', 'stationery paper', 'opening rsvp invitation-text', [((4,),'card-mehrab-palace','Card with mehrab window and palace','card frame mehrab'),((2,6,7),'scroll-gold-tassels','Royal scroll with tassels','scroll farman',(1030,8,1298,322))])
many('opening', 'decorative-elements', 'ornament decor', 'homepage section-heading closing', [((56,61),'frame-floral-ring','Round floral frame','frame circle photo',(206,585,416,794)),((46,),'lantern-gold-c','Gold lantern, pointed','lantern light'),((52,),'peacock-floral','Peacock with flowers','peacock bird mor'),((83,),'medallion-sandstone','Carved gold medallion','medallion coin'),((72,),'umbrella-maroon-gold','Royal umbrella, maroon and gold','umbrella chhatra',(1068,736,1308,934),dict(minus=[(1212,872,1308,934),(1068,736,1116,764)])),((84,),'bow-maroon-ribbon','Maroon ribbon bow','bow ribbon gift'),((87,),'ribbon-maroon-band','Maroon ribbon band','ribbon divider')])
many('opening', 'micro-decorations', 'micro ornament', 'divider section-heading', [((63,),'ornament-lotus-line','Lotus with fine gold line','divider lotus',(1108,628,1484,742)),((81,),'ornament-acanthus-crest','Carved acanthus crest','crest gold'),((),'ornament-feather-scroll','Feather scroll','scroll gold',(734,916,876,1000)),((15,),'blossom-jasmine-1','Single jasmine blossom 1','jasmine flower'),((23,),'blossom-jasmine-2','Single jasmine blossom 2','jasmine flower'),((34,),'blossom-jasmine-3','Single jasmine blossom 3','jasmine flower')])
p('opening','floral-corner-pink','Pink floral corner','floral-elements',(73,),None,'flower corner pink','homepage section-heading')
many('opening', 'palace-and-architecture', 'architecture palace', 'opening homepage background', [((57,),'palace-in-clouds','Palace in the clouds','dream sky'),((64,),'arch-carved-bells','Carved arch with bells and flowers','arch bell'),((80,),'balcony-floral','Floral balcony','balcony railing')])
NL = 'Carries an illustrative "N" that is not the NYOTLY logo.'
many('opening', 'opening-and-envelope', 'envelope opening', 'reference-only', [((5,),'envelope-closed-n','Closed envelope with seal','seal'),((1,),'envelope-open-n','Open envelope','palace'),((3,),'wax-seal-n','Bronze wax seal','seal'),((8,),'plaque-n','Ivory plaque','plaque'),((10,),'monogram-n','Gold letter N','monogram',(1306,238,1416,338))], reference=NL)
W = [((0,306),(500,308)), ((0,560),(250,565),(370,580),(400,583),(440,600),(475,613),(500,604)), ((0,790),(200,788),(260,796),(300,801),(340,806),(380,818),(412,815),(432,808),(470,803),(500,812)), ((0,1095),(320,1104),(370,1088),(420,1075),(460,1062),(500,1084)), ((0,1340),(300,1350),(400,1366),(500,1370))]
M = [((490,332),(1000,330)), ((490,486),(640,483),(700,484),(760,489),(800,487),(900,484),(1000,490)), ((490,646),(700,645),(760,650),(880,655),(1000,655)), ((490,815),(700,813),(780,820),(845,827),(900,829),(1000,829))]
DU = 'dress-code events guest-information'
for i,(ev,n,t) in enumerate((('haldi','Haldi: yellow floral lehenga','yellow lehenga'),('mehendi','Mehendi: green lehenga','green lehenga'),('sangeet','Sangeet: lilac lehenga','lilac purple lehenga'),('wedding','Wedding: red bridal lehenga','red maroon bridal lehenga'),('reception','Reception: champagne lehenga','champagne beige lehenga'))):
    p('dress-b',f'outfit-women-{ev}',n,'dress-code-fashion',(1,),None,f'dress-code outfit women {ev} {t}',DU,left=W[i-1] if i else None,right=W[i],main=1)
p('dress-b','outfit-women-guest','Guest: pink silk saree','dress-code-fashion',(2,),None,'dress-code outfit women guest pink saree',DU)
p('dress-a','outfit-women-family','Family: olive and gold silk saree','dress-code-fashion',(2,),(1100,4,1256,366),'dress-code outfit women family olive green saree',DU,note='The hem is trimmed because a label covered it on the sheet.')
p('dress-b','outfit-men-haldi','Haldi: yellow kurta','dress-code-fashion',(4,),None,'dress-code outfit men haldi yellow kurta',DU)
for i,(ev,n,t) in enumerate((('mehendi','Mehendi: green floral Nehru jacket','green nehru-jacket kurta'),('sangeet','Sangeet: navy embroidered sherwani','navy blue sherwani'),('wedding','Wedding: ivory sherwani with safa','ivory maroon sherwani safa'),('reception','Reception: black embroidered sherwani','black gold sherwani'),('guest','Guest: pastel floral Nehru jacket','pastel pink nehru-jacket kurta'))):
    p('dress-b',f'outfit-men-{ev}',n,'dress-code-fashion',(3,),None,f'dress-code outfit men {ev} {t}',DU,left=M[i-1] if i else None,right=M[i] if i<4 else None,main=1)
p('dress-b','outfit-men-family','Family: olive bandhgala','dress-code-fashion',(5,),None,'dress-code outfit men family olive green bandhgala',DU)
p('dress-b','outfit-kids-group','Children: four festive outfits','dress-code-fashion',(6,),None,'dress-code outfit kids children group',DU,group=True)
for id,n,t,box in (('accessory-juttis','Embroidered juttis','footwear mojari women',(1276,406,1406,510)),('accessory-heels','Embroidered heels','footwear women',(1402,402,1524,504)),('accessory-necklace','Polki necklace with emerald drops','jewellery necklace',(1278,582,1414,664)),('accessory-jhumkas','Jhumka earrings','jewellery earrings',(1428,580,1514,660)),('accessory-clutch','Embroidered clutch','bag clutch',(1282,668,1405,752)),('accessory-potli','Embroidered potli bag','bag potli',(1402,662,1528,792)),('accessory-safa','Safa with kalgi','turban safa men',(1270,752,1412,972)),('accessory-pocket-square','Maroon pocket square','pocket-square men',(1420,800,1522,886)),('accessory-sunglasses','Sunglasses','sunglasses',(1368,900,1520,962))):
    p('dress-a',id,n,'dress-code-fashion',(),box,f'dress-code accessory {t}',DU,panel_key=1)
for ev,x0,x1 in (('haldi',32,305),('mehendi',326,601),('sangeet',622,912),('wedding',932,1211),('reception',1230,1502)):
    p('dress-board',f'dress-scene-{ev}',f'{ev.title()} dress code scene, arched','dress-code-fashion',(),(x0,210 if ev=='sangeet' else 200,x1,512),f'dress-code scene arch {ev} couple',DU,arch=1,group=True,note='Arched picture with its painted background; the lower edge is trimmed above the label.')
for ev,n,x0,x1 in (('pooja','Pooja',1107,1301),('brunch','Family brunch',1317,1518)):
    p('dress-board-2',f'dress-scene-{ev}',f'{n} dress code scene, arched','dress-code-fashion',(),(x0,108,x1,414),f'dress-code scene arch {ev} couple',DU,arch=1,group=True,note='Arched picture with its painted background; the lower edge is trimmed above the label.')
for id,n,t,box in (('accessory-bangles','Gold bangles','jewellery bangles chooda',(494,934,582,1008)),('accessory-maang-tikka','Emerald maang tikka','jewellery tikka',(730,848,784,936)),('accessory-juttis-maroon','Maroon embroidered juttis','footwear mojari',(982,862,1140,938)),('accessory-shoes-brown','Brown leather shoes','footwear men shoes',(980,940,1140,1011))):
    p('dress-board-2',id,n,'dress-code-fashion',(),box,f'dress-code accessory {t}',DU,panel_key=1,tone=26)
for i,(ev,n) in enumerate((('haldi','yellow brocade'),('mehendi','green embroidery'),('sangeet','lilac embroidery'),('wedding','red bridal embroidery'),('reception','champagne sequins'),('pooja','cream zari'))):
    x=(34,107,179,250,323,396)[i]; p('dress-board-2',f'fabric-{ev}',f'{ev.title()} fabric swatch: {n}','colour-palettes-and-themes',(),(x,874,x+59,978),f'fabric swatch texture dress-code {ev}','dress-code guest-information',rect=1)

GI = 'guest-information venue-page'
def niche(id, name, cat, cx, half, top, bottom, tags, **o): p('guest-info', id, name, cat, (), (cx - half, top, cx + half, bottom), f'guest-information {tags}', GI, niche=1, **o)
COL = [(123, 105), (341, 93), (556, 105), (777, 102), (995, 95), (1208, 94), (1421, 94)]
def thing(id, name, cat, col, row, tags, **o): cx, half = COL[col]; t, b = ((249, 400), (460, 597), (657, 801))[row]; p('guest-info', id, name, cat, (), (cx - half + 3, t + 3, cx + half - 3, b), f'guest-information {tags}', GI, niche=1, cream=1, **o)
niche('info-venue', 'Venue: palace entrance', 'guest-information', 123, 105, 249, 400, 'venue palace entrance')
thing('info-map', 'Folded map with location pin', 'guest-information', 1, 0, 'location map pin directions')
niche('info-parking', 'Parking pavilion with car', 'guest-information', 554, 102, 249, 400, 'parking car')
niche('info-hotel', 'Hotel with palms', 'guest-information', 779, 106, 249, 400, 'hotel stay accommodation')
niche('info-airport', 'Airport with plane and tower', 'travel-and-weather', 1000, 98, 249, 400, 'airport plane flight travel')
niche('info-railway', 'Railway station with train', 'travel-and-weather', 1213, 98, 249, 400, 'railway train station travel')
niche('info-bus', 'Guest coach', 'travel-and-weather', 1421, 94, 249, 400, 'bus coach shuttle transport travel')
niche('info-pickup-car', 'Pickup car with flowers', 'travel-and-weather', 123, 105, 460, 597, 'pickup drop car flowers travel')
niche('info-valet', 'Valet attendant with sign', 'guest-information', 342, 98, 460, 597, 'valet parking welcome namaste')
thing('info-dining-thali', 'Festive thali with drinks', 'food-and-dining', 2, 1, 'food dining thali drinks', note='One glass is trimmed by the card edge; food-indian-thali is larger and complete.')
thing('info-restrooms', 'Restroom sign with flowers', 'guest-information', 3, 1, 'restroom washroom sign')
thing('info-first-aid', 'First aid case with flowers', 'guest-information', 4, 1, 'first-aid medical help', note='Shows a red cross on white, an emblem protected by law. Use a plain green or white cross on published invitations.')
thing('info-wheelchair', 'Wheelchair under a flower arch', 'guest-information', 5, 1, 'wheelchair accessibility access', holes=9)
thing('info-help-desk', 'Check-in bell with key', 'guest-information', 6, 1, 'check-in help-desk bell key')
thing('info-weather', 'Sun and rain cloud', 'travel-and-weather', 0, 2, 'weather sun rain cloud')
niche('info-dress-code', 'Sherwani and saree on hangers', 'dress-code-fashion', 342, 98, 657, 801, 'dress-code sherwani saree hanger')
thing('info-entry-pass', 'Event pass with flowers', 'guest-information', 2, 2, 'entry pass ticket qr', note='The QR pattern is only a drawing and does not scan. Never show it as a real pass.')
thing('info-gift', 'Gift box with golden bow', 'gifts-and-blessings', 3, 2, 'gift box bow blessings')
thing('info-phone', 'Phone with call button', 'guest-information', 4, 2, 'contact phone call')
thing('info-coordinator', 'Checklist and pen', 'guest-information', 5, 2, 'coordinator checklist planner schedule')
thing('info-wifi', 'Wi-Fi sign with flowers', 'guest-information', 6, 2, 'wifi internet sign')
for id, name, box, tags in (('food-indian-thali','Indian thali',(326,226,628,376),'thali vegetarian rice puri'),('food-mithila-thali','Mithila cuisine thali',(640,232,922,376),'thali mithila regional rice banana-leaf'),('food-vegetarian','Vegetarian dishes in brass',(930,240,1228,374),'vegetarian paneer dal curry'),
  ('food-chaat','Chaat counter plates',(10,420,320,560),'chaat golgappa street-food snacks'),('food-live-counter','Live counter wok',(334,416,604,560),'live-counter wok fire'),('food-buffet','Buffet in brass chafing dishes',(594,432,986,560),'buffet'),('food-salad','Salad bowl',(992,438,1206,558),'salad healthy vegetarian'),
  ('food-mithai','Mithai platter',(1208,418,1524,562),'mithai sweets laddu'),('food-desserts','Desserts and ice cream',(14,614,364,746),'dessert ice-cream gulab-jamun kheer'),('food-wedding-cake','Wedding cake with flowers',(382,604,590,746),'cake'),('food-dining-table','Dining table setting',(616,604,942,746),'dining table seating'),('food-serveware','Traditional brass serveware',(950,606,1262,746),'brass serveware kheer banana-leaf'),
  ('food-kids-plate',"Children's plate",(1268,608,1522,745),'children kids'),('food-handi-flowers','Covered brass handi with flowers',(1216,796,1532,1006),'handi brass flowers')): p('food', id, name, 'food-and-dining', (), box, f'food dining feast {tags}', 'guest-information events reception', cream=1, **({'main': 1} if id in ('food-live-counter', 'food-buffet', 'food-indian-thali') else {}), **({'holes': 9} if id in ('food-serveware', 'food-live-counter') else {}))
for id, name, box, tags in (('food-welcome-drinks','Welcome drinks',(20,164,318,376),'drinks mocktail juice welcome'),('food-non-vegetarian','Non-vegetarian curry in brass',(1230,224,1510,375),'non-vegetarian chicken curry')): p('food', id, name, 'food-and-dining', (), box, f'food dining feast {tags}', 'guest-information events reception', niche=1)
for (id, name, t), x in zip((('vegetarian','Vegetarian','leaf'),('non-vegetarian','Non-vegetarian',''),('jain','Jain meals','leaf'),('gluten-free','Gluten-free',''),('lactose-free','Lactose-free','dairy-free'),('nut-free','Nut-free','')), (540, 658, 777, 895, 1014, 1133)): p('food', f'diet-{id}', f'{name} symbol', 'food-and-dining', (), (x - 38, 839, x + 39, 916), f'food dietary diet icon {id} {t}', 'guest-information rsvp', disc=1)

def load(key):
    up, fn, _, mode, _ = SHEETS[key]; im = Image.open(ORIG/f'{fn}.png')
    a = np.array(im.convert('RGBA'))
    if mode == 'alpha': raw = a.copy(); a[..., 3] = np.clip((a[..., 3].astype(int) - 165) * 255 // 75, 0, 255); return a, raw
    if mode == 'none': a[..., 3] = 255; return a, a
    c = a[..., :3].astype(int); mx, mn = c.max(2), c.min(2); cand = (mn > 222) & (mx - mn < 10); lab, n = nd.label(cand); sz = nd.sum(cand, lab, range(n + 1))
    bg = np.isin(lab, np.where(sz > 900)[0]) & (lab > 0); a[..., 3] = nd.gaussian_filter((~nd.binary_dilation(bg)).astype(float), .7) * 255; return a, a
def parts_of(a, ero=2, mina=700):   # separate objects; numbering is stable because the originals never change
    core = nd.binary_erosion(a[..., 3] > 120, iterations=ero); lab, n = nd.label(core, np.ones((3, 3))); sz = nd.sum(core, lab, range(n + 1))
    keep = [i for i in range(1, n + 1) if sz[i] > mina]; d, (iy, ix) = nd.distance_transform_edt(~np.isin(lab, keep), return_indices=True)
    return np.where(d <= ero + 3, lab[iy, ix], 0)
def window(w, h):   # palace-window outline
    s, hw = 4, w / 2; half = [(0, 0), (.12, 7), (.3, 16), (.5, 23), (.56, 31), (.7, 34), (.8, 41), (.83, 48), (.93, 52), (.99, 60), (1, 70), (1, h - 12), (.965, h - 3), (.9, h)]
    im = Image.new('L', (w * s, h * s)); ImageDraw.Draw(im).polygon([((hw + u * hw) * s, v * s) for u, v in half] + [((hw - u * hw) * s, v * s) for u, v in half[::-1]], fill=255); return np.array(im.resize((w, h), Image.LANCZOS))
def cut(a, raw, L, parts, box, o):
    H, W_ = L.shape; yy, xx = np.mgrid[:H, :W_]; m = np.isin(L, parts) if parts else np.zeros_like(L, bool)
    inb = np.ones_like(m)
    if box: inb = (xx >= box[0]) & (xx < box[2]) & (yy >= box[1]) & (yy < box[3]); m = inb if o.get('allbox') else (m | (L == 0)) & inb
    for r in o.get('minus', []): m &= ~((xx >= r[0]) & (xx < r[2]) & (yy >= r[1]) & (yy < r[3]))
    for side in ('left', 'right'):
        if o.get(side): line = np.interp(np.arange(H), *zip(*o[side]))[:, None]; m &= (xx >= line) if side == 'left' else (xx < line)
    a = (raw if o.get('soft') else a).copy()
    if o.get('glow'): b = raw.astype(int); l = b[..., :3].max(2) * b[..., 3] // 255; w = b[..., 2] * b[..., 3] // 255; k = np.clip((l - 190) * 3 + (w - 90), 0, 255); a[..., 3] = k; a[..., :3] = np.where(k[..., None] > 0, np.maximum(a[..., :3], [235, 190, 100]), 0); m = inb
    if o.get('panel_key'):
        x0, y0, x1, y1 = box; c = raw[y0:y1, x0:x1, :3].astype(int); mx, mn = c.max(2), c.min(2); near = (mn > 214) & (mx - mn < 34); near = nd.binary_opening(near) | (near & (mn > 236))
        if o.get('tone'): e = np.concatenate([c[0], c[-1], c[:, 0], c[:, -1]]); near = np.abs(c - np.median(e, 0)).max(2) < o['tone']
        lab, n = nd.label(near); sz = nd.sum(near, lab, range(n + 1)); bg = np.isin(lab, np.where(sz > 45)[0]) & (lab > 0); fg = nd.binary_opening(~nd.binary_dilation(bg)); lab, n = nd.label(fg, np.ones((3, 3))); sz = nd.sum(fg, lab, range(n + 1)); fg = np.isin(lab, np.where(sz > max(sz[1:]) * .12)[0]) & (lab > 0)
        a[..., 3] = 0; a[y0:y1, x0:x1, 3] = np.clip(nd.gaussian_filter(fg.astype(float), .8) * 1.3 - .15, 0, 1) * 255; m = inb
    if o.get('cream'):   # solid object on a softly shaded cream board: the board's own colour is rebuilt under the object, then compared
        x0, y0, x1, y1 = box; c = raw[y0:y1, x0:x1, :3].astype(float); g = c.mean(2); flat = nd.generic_gradient_magnitude(nd.gaussian_filter(g, 1.6), nd.sobel) < 16; pale = (c[..., 0] > 232) & (c[..., 2] > 178) & (c[..., 0] - c[..., 2] < 62)
        seed = nd.binary_erosion(flat & pale, border_value=1); lab, n = nd.label(seed); sz = nd.sum(seed, lab, range(n + 1)); edge = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]))) - {0}; seed = np.isin(lab, [i for i in edge if sz[i] > 60])
        if o.get('niche'): W = window(x1 - x0, y1 - y0) > 200; ring = nd.binary_erosion(W, iterations=5, border_value=1) & ~nd.binary_erosion(W, iterations=9, border_value=1); seed = np.isin(lab, [i for i in np.unique(lab[ring]) if i and sz[i] > 60])
        w = nd.gaussian_filter(seed.astype(float), 14) + 1e-6; base = np.stack([nd.gaussian_filter(c[..., k] * seed, 14) / w for k in range(3)], 2); d = np.abs(c - base).max(2); near = nd.binary_opening((d < o.get("tol", 15)) & (c[..., 0] > 205)) | seed
        lab, n = nd.label(near); fg = ~np.isin(lab, [i for i in np.unique(lab[seed]) if i])
        if o.get('holes'): gap = nd.binary_opening((d < o['holes']) & flat & pale, iterations=2); lab, n = nd.label(gap); sz = nd.sum(gap, lab, range(n + 1)); fg &= ~nd.binary_dilation(np.isin(lab, np.where(sz > 60)[0]) & (lab > 0), iterations=2)
        fg = nd.binary_opening(fg, np.ones((3, 3)))
        if o.get('niche'): fg &= nd.binary_erosion(W, iterations=2, border_value=1)
        lab, n = nd.label(fg, np.ones((3, 3))); sz = nd.sum(fg, lab, range(n + 1)); fg = np.isin(lab, np.where(sz > 30)[0]) & (lab > 0)
        if not o.get('niche'): fg &= ~np.isin(lab, [i for i in np.unique(lab[0]) if i and sz[i] < 2500])   # scraps of the backdrop at the top edge
        a[..., 3] = 0; a[y0:y1, x0:x1, 3] = np.clip(nd.gaussian_filter(fg.astype(float), .8) * 1.5 - .35, 0, 1) * 255; m = inb
    if o.get('disc'): x0, y0, x1, y1 = box; yy, xx = np.mgrid[y0:y1, x0:x1]; a[..., 3] = 0; a[y0:y1, x0:x1, 3] = np.clip((x1 - x0) / 2 - np.hypot(xx - (x0 + x1 - 1) / 2, yy - (y0 + y1 - 1) / 2), 0, 1) * 255; m = inb
    if o.get('niche'):   # the card's own palace-window shape, just inside its gold line
        x0, y0, x1, y1 = box; w = window(x1 - x0, y1 - y0); k = a[y0:y1, x0:x1, 3].copy() if o.get('cream') else 255; a[..., 3] = 0; a[y0:y1, x0:x1, 3] = np.minimum(w, k); m = inb
    if o.get('soft'): f = np.clip((nd.gaussian_filter((L == parts[0]).astype(float), 13) - .35) / .6, 0, 1); a[..., 3] = (raw[..., 3] / 255 * f * np.clip((raw[..., 2].astype(float) - 60) / 150, .25, 1) * 255).astype(np.uint8)
    if o.get('arch'):
        x0, y0, x1, y1 = box; s = 4; im = Image.new('L', ((x1 - x0) * s, (y1 - y0) * s)); d = ImageDraw.Draw(im); w, sp = (x1 - x0) / 2, 78; pts = [(w - w * np.sin(t) , 8 + sp * (1 - np.cos(t))) for t in np.linspace(np.pi / 2, 0, 60)]
        pts = [(4 + (px / w) * (w - 4), py) for px, py in pts]; pts += [(2 * w - x, y) for x, y in pts[::-1]]; d.polygon([(x * s, y * s) for x, y in pts + [(2 * w - 4, y1 - y0), (4, y1 - y0)]], fill=255); a[..., 3] = 0; a[y0:y1, x0:x1, 3] = np.array(im.resize((x1 - x0, y1 - y0), Image.LANCZOS)); m = inb
    if o.get('rect'): m = inb
    a[..., 3] = np.where(m, a[..., 3], 0)
    if not (o.get('glow') or o.get('soft')):   # loose specks go; real small pieces stay
        lab, n = nd.label(a[..., 3] > 40, np.ones((3, 3))); sz = nd.sum(a[..., 3] > 40, lab, range(n + 1)); bad = np.isin(lab, np.where(sz < (6 if box and not parts else 14))[0]); a[bad, 3] = 0
        a[lab == 0, 3] = np.where(nd.binary_dilation(lab > 0, iterations=2)[lab == 0], a[lab == 0, 3], 0)
    if o.get('main'): lab, n = nd.label(a[..., 3] > 60, np.ones((3, 3))); sz = nd.sum(a[..., 3] > 60, lab, range(n + 1)); a[~nd.binary_dilation(lab == (np.argmax(sz[1:]) + 1), iterations=2), 3] = 0
    a[a[..., 3] == 0] = 0; ys, xs = np.where(a[..., 3] > 8); return Image.fromarray(a[max(ys.min() - 2, 0):ys.max() + 3, max(xs.min() - 2, 0):xs.max() + 3])
sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()
def build(sheet):
    a, raw = load(sheet); L = parts_of(a) if SHEETS[sheet][3] != 'none' else np.zeros(a.shape[:2], int); n = 0
    for s, id, name, cat, parts, box, tags, uses, o in P:
        if s != sheet: continue
        im = cut(a, raw, L, parts, box, o); d = REFS if o.get('reference') else OUT/CAT[cat]; d.mkdir(parents=True, exist_ok=True); im.save(d/f'{id}.png', optimize=True); n += 1
        if not o.get('reference'): im.save(d/f'{id}.webp', quality=88, alpha_quality=95, method=5)
    print(sheet, n)

# ── the catalogue ──
LEGACY = {'mithila-wedding': 'Mithila Wedding', 'royal-mirror-garden': 'Royal Mirror Garden', 'ivory-floral-wedding': 'Ivory Floral Wedding'}
def legacy_cat(a):   # earlier libraries stay where they are; each piece only gets a place in the new categories
    n, k = a['name'].lower(), a['category_key']; has = lambda *w: any(x in n for x in w)
    if has('concept-'): return 'animation-assets'
    if k == 'bride-groom': return 'bride' if n.endswith('bride') else 'groom' if n.endswith('groom') else 'couple'
    if k == 'icons': return 'wedding-events' if n.startswith('ivory') else 'travel-and-weather' if has('weather', 'travel', 'hotel', 'parking') else 'timeline-and-countdown' if has('calendar', 'clock') else 'food-and-dining' if has('food') else 'gifts-and-blessings' if has('gift') else 'photography-and-memories' if has('camera') else 'dress-code-fashion' if has('dress') else 'guest-information'
    if k == 'rituals': return 'food-and-dining' if has('sweets') else 'baraat-and-celebrations' if has('baraat', 'doli') else 'ganesh-and-pooja' if has('kalash', 'thali') else 'wedding-rituals'
    if k in ('textures', 'section-backgrounds', 'paper') or has('texture', 'panorama', 'sky', 'jali-panel'): return 'backgrounds'
    if has('mandap'): return 'wedding-mandap'
    if has('petal', 'cloud'): return 'animation-assets'
    if has('envelope', 'flap', 'card-front', 'card-inside', 'gate', 'seal', 'entrance') and not has('thank'): return 'opening-and-envelope'
    if has('rsvp', 'scroll', 'roller', 'cartouche', 'plaque', 'paper', 'thank', 'cover'): return 'invitation-stationery'
    if has('palace', 'arches', 'pool', 'arch-opt'): return 'palace-and-architecture'
    if has('spray', 'corner', 'bougainvillea', 'jasmine-string', 'toran', 'lotus') and not has('divider', 'medallion', 'diya', 'frame', 'bell', 'lantern', 'texture'): return 'floral-elements'
    if has('divider', 'string', 'tassel'): return 'micro-decorations'
    return 'decorative-elements'
def measure(f):
    im = Image.open(f); al = 'A' in im.getbands() and im.getchannel('A').getextrema()[0] < 250; return im.width, im.height, bool(al)
def catalogue():
    assets, refs = [], []; web = lambda f: '/' + str(Path(f).relative_to(ROOT/'public'))
    for s, id, name, cat, parts, box, tags, uses, o in P:
        d = REFS if o.get('reference') else OUT/CAT[cat]; f = d/f'{id}.png'; w, h, al = measure(f)
        if o.get('reference'): refs.append(dict(id=id, name=name, file=str(f.relative_to(ROOT)), width=w, height=h, transparent=al, why=o['reference'], source=SHEETS[s][1])); continue
        a = dict(id=id, name=name, category=cat, folder=CAT[cat], path=web(f), webPath=web(f.with_suffix('.webp')), format='png', width=w, height=h, transparent=al, kind='scene' if o.get('group') else 'individual',
            tags=list(dict.fromkeys(tags)), recommendedUsage=uses, animationReady=bool(al and not o.get('rect') and (not o.get('niche') or o.get('cream')) and not o.get('arch') and not o.get('panel')), status='ready', sharpUpTo=dict(width=w // 2, height=h // 2), needsLargerVersion=max(w, h) < 2400,
            collection='Royal painted wedding', source=SHEETS[s][1], provenance='Artwork supplied by the NYOTLY owner on 27 December 2026; licence documents not supplied.')
        if o.get('who'): a['character'] = o['who']
        n = ' '.join(x for x in (o.get('note'), 'Ends in a rounded panel; use it as a framed picture.' if o.get('panel') else 'A picture in a palace-window shape; the scene keeps its cream background.' if o.get('niche') and not o.get('cream') else 'Keeps a soft cream shadow at its base; made for light backgrounds.' if o.get('cream') else '') if x)
        if n: a['notes'] = n
        assets.append(a)
    for key, title in LEGACY.items():
        for x in json.load(open(ROOT/f'public/library/{key}/catalogue.json'))['assets']:
            f = ROOT/'public'/x['delivery'][0].lstrip('/'); w, h, al = measure(f); cat = legacy_cat(x); st = 'ready' if x['approval_status'] == 'approved' else x['approval_status']
            if 'concept-' in x['name']: st = 'concept'
            words = [t for t in x['name'].replace('rmg-', '').split('-') if len(t) > 2 and t not in ('icon', 'opt')]
            assets.append(dict(id=x['id'], name=x['name'].replace('rmg-', '').replace('-', ' ').capitalize(), category=cat, folder=None, path=x['delivery'][0], webPath=x['delivery'][0], format='webp', width=w, height=h, transparent=al, kind='individual', tags=list(dict.fromkeys(words + [cat.split('-')[0]])),
                recommendedUsage=[x['usage']] if x.get('usage') else [], animationReady=al and st == 'ready', status=st, sharpUpTo=dict(width=w // 2, height=h // 2), needsLargerVersion=max(w, h) < 2400, collection=title, source=f'design-library/{key}/', provenance=f'See design-library/{key}/ and docs/.', **({'notes': x['notes']} if x.get('notes') else {})))
    ids = [a['id'] for a in assets]; assert len(ids) == len(set(ids)), 'two assets share an id'
    sheets = [dict(id=k, name=t, file=str((ORIG/f'{fn}.png').relative_to(ROOT)), kind='reference sheet', format='png', width=Image.open(ORIG/f'{fn}.png').width, height=Image.open(ORIG/f'{fn}.png').height, realTransparency=m == 'alpha', quality=q, pieces=[x[1] for x in P if x[0] == k], sha256=sha(ORIG/f'{fn}.png')) for k, (u, fn, t, m, q) in SHEETS.items()]
    pal = palettes(); (OUT/CAT['colour-palettes-and-themes']/'event-palettes.json').write_text(json.dumps(pal, indent=1, ensure_ascii=False))
    man = dict(library='NYOTLY wedding artwork', generatedBy='scripts/art/wedding_library.py', note='Sizes and transparency are measured from the files. "sharpUpTo" is the largest size, in screen points, that stays crisp on a modern phone.', categories=[dict(key=c[3:], folder=c, count=sum(a['category'] == c[3:] for a in assets)) for c in CATS], assets=assets, referencePieces=refs, referenceSheets=sheets)
    (OUT/'asset-manifest.json').write_text(json.dumps(man, indent=1, ensure_ascii=False))
    keys = [c[3:] for c in CATS]; rows = [[a['id'], keys.index(a['category']), a['webPath'], a['width'], a['height'], a['transparent'] * 1 + a['animationReady'] * 2 + (a['kind'] == 'scene') * 4 + (a['status'] != 'ready') * 8, a['name'], ' '.join(a['tags'])] for a in assets]
    js = '// Made by scripts/art/wedding_library.py from asset-manifest.json. Do not edit by hand.\n// [id, category, web file, width, height, flags (1 transparent, 2 can animate, 4 group scene, 8 not ready), name, tags]\n'
    js += 'export const CATEGORIES = ' + json.dumps(keys) + ';\nexport const PALETTES = ' + json.dumps(pal['events'], ensure_ascii=False) + ';\nexport const ROWS = [\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n];\n'
    (ROOT/'public/engine/wedding-assets/data.js').parent.mkdir(exist_ok=True); (ROOT/'public/engine/wedding-assets/data.js').write_text(js)
    print(len(assets), 'assets,', len(refs), 'reference pieces,', len(sheets), 'sheets'); return man
def palettes():   # colours are read from the swatches the owner supplied
    def pick(sheet, pts): a = np.array(Image.open(ORIG/f'{SHEETS[sheet][1]}.png').convert('RGB')); return ['#%02X%02X%02X' % tuple(int(v) for v in np.median(a[y - 6:y + 7, x - 6:x + 7].reshape(-1, 3), 0)) for x, y in pts]
    ev = {}
    for k, y in (('haldi', 94), ('mehendi', 149), ('sangeet', 203), ('wedding', 257), ('reception', 310)): ev[k] = dict(colours=pick('dress-a', [(x, y) for x in (1382, 1420, 1458, 1496)]))
    for k, xs in (('pooja', (1153, 1187, 1221, 1255)), ('brunch', (1365, 1400, 1434, 1468))): ev[k] = dict(colours=pick('dress-board-2', [(x, 498) for x in xs]))
    for k, t in dict(haldi='Bright, cheerful and comfortable', mehendi='Vibrant greens and earthy tones', sangeet='Glamorous, stylish and festive', wedding='Traditional, elegant and royal', reception='Sophisticated and celebratory', pooja='Traditional, graceful and spiritual', brunch='Light, elegant and day-festive').items(): ev[k]['mood'] = t
    return dict(events=ev, wear=['Traditional and festive attire', 'Follow the colour theme of each event', 'Choose comfortable, season-friendly fabrics', 'Go for traditional or fusion looks', 'Accessorise to complete the look'], avoid=['Casual T-shirts and denims', 'Very dark colours for Haldi', 'Overly heavy outfits for day events', 'Sports shoes or casual footwear'], source='Dress code sheets supplied by the NYOTLY owner, 27 December 2026')
if __name__ == '__main__':
    if len(sys.argv) > 1:
        ORIG.mkdir(parents=True, exist_ok=True)
        for up, fn, *_ in SHEETS.values():
            f = Path(sys.argv[1])/f'{up}-image.png'
            if f.exists() and not (ORIG/f'{fn}.png').exists(): shutil.copyfile(f, ORIG/f'{fn}.png')
    for c in CATS: (OUT/c).mkdir(parents=True, exist_ok=True)
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: list(ex.map(build, os.environ.get('ONLY', '').split() or list(SHEETS)))   # ONLY='guest-info' cuts one sheet; the catalogue is always complete
    catalogue()
