# Generates the six Christmas / New Year's Eve design configs (public/engine/templates/<id>/config.js).
# Each design: its own opening moment, fonts, countdown and programme layout; demo hosts Amit & Janaki.
import json
X=[
 dict(id='enchanted-christmas-001',name='The Enchanted Christmas',occ='christmas',style='Winter wonderland',
  img='enchanted-christmas',mood='festive',
  summary='Light the tree to open: an evergreen dressed in champagne-gold ornaments under soft snow, in ivory and deep green.',
  features=['Light-the-tree opening','Snowfall','Illustrated evergreen & gold garlands','Countdown to the evening','Programme','Venue with Google Maps','Dress code & good to know','Guest RSVP','Background music'],
  fonts='family=Gilda+Display&family=Jost:wght@300;400;500;600',
  opening=dict(mode='tree',art='tree.svg',kicker='You are invited',kickerSub='to a Christmas evening',prompt='Tap to light the tree',label='Invitation: light the Christmas tree'),
  cd='classic',ev='timeline',
  cover=dict(partnerA='Christmas Eve',subtitle='with Amit & Janaki',heading='Join us for',message='An evening of carols, candlelight and a long table by the tree.',date='2026-12-24',time='19:00',city='Mussoorie, Uttarakhand'),
  events=[('Carols by the tree','2026-12-24','19:00','','The drawing room (demo)','Mulled cider, carols and the lighting of the last candles.','Winter whites'),
          ('Christmas Eve dinner','2026-12-24','20:30','','The long table (demo)','Roast, plum cake and stories from every year.',''),
          ('Midnight gifts','2026-12-24','23:45','00:30','By the fire (demo)','We open one present each as the clock strikes twelve.','')],
  venue=('Home','Pinecrest Cottage (demo)','Landour, Mussoorie, Uttarakhand'),
  info=[('dress','Dress code','Winter whites, velvet and something that sparkles.'),('gift','Gifts','Bring one small wrapped gift for the exchange (under ₹1,000).'),('clock','Timing','Please arrive by 7 pm — the carols begin at quarter past.')],
  eyebrows=dict(countdown='Until the evening',events='The evening',venue='Where',info='Good to know',rsvp='RSVP'),
  titles=dict(invite='',countdown='The tree is lit in',events='The evening',venue='Find your way',info='Good to know',rsvp='Will you join us?',closing='Merry Christmas'),
  invite=('Dear friends & family','Amit & Janaki (demo)','would love you to join them on Christmas Eve','Come in from the cold — there is a seat for you by the fire.'),
  closing=('Merry Christmas','Thank you for making our Christmas brighter.','Amit & Janaki'),
  nameLabel='Celebration (e.g. Christmas Eve)',subLabel='Line below (e.g. with Amit & Janaki)'),
 dict(id='manor-christmas-001',name='Christmas at the Manor',occ='christmas',style='Traditional',
  img='manor-christmas',mood='elegant',
  summary='Untie the green satin ribbon on a burgundy gift to open: a lit country manor, a holly wreath and old-world stationery.',
  features=['Untie-the-ribbon opening','Illustrated manor with lit windows','Holly wreath & ribbon details','Countdown','Menu-card programme','Venue with Google Maps','Dress code & good to know','Guest RSVP','Background music'],
  fonts='family=IM+Fell+English:ital@0;1&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400',
  opening=dict(mode='ribbon',art='bow.svg',kicker='With the compliments of the season',prompt='Tap to untie the ribbon',label='Invitation: untie the ribbon on the gift',tag='An invitation'),
  cd='minimal',ev='spotlight',
  cover=dict(partnerA='Christmas Day Luncheon',subtitle='hosted by Amit & Janaki',heading='The pleasure of your company is requested at',message='Roast, crackers, carols and the Queen of puddings.',date='2026-12-25',time='13:00',city='Shimla, Himachal Pradesh'),
  events=[('Arrival & mulled wine','2026-12-25','13:00','','The hall (demo)','Coats off, glasses up, crackers on every plate.','Festive formal'),
          ('Christmas luncheon','2026-12-25','14:00','','The dining room (demo)','Three courses and a flaming pudding.',''),
          ('Carols in the library','2026-12-25','16:30','18:00','The library (demo)','Song sheets by the fire; tea and mince pies.','')],
  venue=('The manor','Wildflower House (demo)','Chharabra, Shimla, Himachal Pradesh'),
  info=[('dress','Dress code','Festive formal — velvet, tweed, a touch of tartan.'),('transport','Getting there','The drive is 20 minutes from the Mall Road; parking at the house.'),('kids','Children','Little ones are most welcome; there is a table just for them.')],
  eyebrows=dict(countdown='Counting down',events='The day',venue='Where',info='Kindly note',rsvp='Répondez s’il vous plaît'),
  titles=dict(invite='',countdown='Until Christmas Day',events='Order of the day',venue='The manor',info='Kindly note',rsvp='Kindly reply',closing='With warmest wishes'),
  invite=('Dear friends','Amit & Janaki (demo)','request the pleasure of your company at Christmas luncheon','The fires are lit and there is a place laid for you.'),
  closing=('With warmest wishes','For a merry Christmas and a bright New Year.','Amit & Janaki'),
  nameLabel='Celebration (e.g. Christmas Day Luncheon)',subLabel='Line below (e.g. hosted by Amit & Janaki)'),
 dict(id='soiree-christmas-001',name='The Golden Christmas Soirée',occ='christmas',style='Contemporary',
  img='soiree-christmas',mood='festive',
  summary='Tap the emerald bauble and fall into its gold: a contemporary Christmas party in deep emerald and champagne.',
  features=['Bauble opening','Hanging-ornament artwork','Editorial typography','Countdown','Programme','Venue with Google Maps','Dress code & good to know','Guest RSVP','Background music'],
  fonts='family=Italiana&family=Outfit:wght@300;400;500;600',
  opening=dict(mode='bauble',art='bauble.svg',kicker='A Christmas soirée',prompt='Tap the bauble',label='Invitation: tap the golden bauble'),
  cd='flip',ev='timeline',
  cover=dict(partnerA='The Christmas Soirée',subtitle='Amit & Janaki invite you',heading='Champagne · Dinner · Dancing',message='An evening in emerald and gold — dress to shine.',date='2026-12-26',time='20:00',city='Bandra, Mumbai'),
  events=[('Champagne reception','2026-12-26','20:00','','The terrace (demo)','Bubbles, canapés and a string quartet.','Emerald & gold'),
          ('Dinner','2026-12-26','21:00','','The salon (demo)','A long table under a canopy of ornaments.',''),
          ('Dancing','2026-12-26','22:30','01:00','The salon (demo)','The band plays until one.','')],
  venue=('Party','The Emerald Room (demo venue)','Bandstand, Bandra West, Mumbai'),
  info=[('dress','Dress code','Cocktail — emerald, gold or black.'),('parking','Valet','Valet parking at the entrance.'),('gift','Gifts','Your company is the gift.')],
  eyebrows=dict(countdown='Doors open in',events='The evening',venue='The venue',info='Good to know',rsvp='RSVP'),
  titles=dict(invite='',countdown='Until the soirée',events='The evening',venue='The Emerald Room',info='Good to know',rsvp='Will you join us?',closing='Here’s to the season'),
  invite=('Darling friends','Amit & Janaki (demo)','invite you to a Christmas soirée','Champagne, dinner and dancing — dress in emerald and gold.'),
  closing=('Here’s to the season','See you under the ornaments.','Amit & Janaki'),
  nameLabel='Party title (e.g. The Christmas Soirée)',subLabel='Line below (e.g. Amit & Janaki invite you)'),
 dict(id='midnight-gold-nye-001',name='Midnight in Gold',occ='new-years-eve',style='Black & gold',
  img='midnight-gold-nye',mood='elegant',
  summary='Tap the clock and watch the hands sweep to midnight: a black-and-gold New Year’s Eve invitation with an art-deco clock.',
  features=['Clock-strikes-midnight opening','Art-deco clock artwork','Countdown rings','Programme','Venue with Google Maps','Dress code & good to know','Guest RSVP','Background music'],
  fonts='family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;0,6..96,500;0,6..96,700;1,6..96,400&family=Albert+Sans:wght@300;400;500;600',
  opening=dict(mode='clock',art='clock.svg',kicker='Three minutes to midnight',prompt='Tap the clock',label='Invitation: the clock strikes midnight'),
  cd='rings',ev='timeline',
  cover=dict(partnerA='New Year’s Eve',subtitle='with Amit & Janaki',heading='Ring in the new year',message='Black tie, gold bubbles and the last twelve chimes of the year.',date='2026-12-31',time='21:00',city='Gurugram, Haryana'),
  events=[('Cocktails','2026-12-31','21:00','','The bar (demo)','Gold martinis and a jazz trio.','Black tie'),
          ('Dinner','2026-12-31','22:00','','The dining room (demo)','A five-course dinner.',''),
          ('The countdown','2026-12-31','23:55','01:30','The rooftop (demo)','Champagne in hand, ten-nine-eight… and dancing till late.','')],
  venue=('Party','The Gilded Room (demo venue)','Golf Course Road, Gurugram, Haryana'),
  info=[('dress','Dress code','Black tie — black, gold or anything that catches the light.'),('transport','Getting home','Cabs will be waiting from 12:30 am.'),('clock','Arrive by','9:30 pm, so you don’t miss the toast.')],
  eyebrows=dict(countdown='Until midnight',events='The night',venue='Where',info='Good to know',rsvp='RSVP'),
  titles=dict(invite='',countdown='The countdown',events='The night',venue='The Gilded Room',info='Good to know',rsvp='Will you be there at midnight?',closing='Happy New Year'),
  invite=('Dear friends','Amit & Janaki (demo)','invite you to see in the new year','Black tie and gold bubbles — the last night of the year, together.'),
  closing=('Happy New Year','Here’s to everything the new year brings.','Amit & Janaki'),
  nameLabel='Party title (e.g. New Year’s Eve)',subLabel='Line below (e.g. with Amit & Janaki)'),
 dict(id='midnight-gala-nye-001',name='The Midnight Gala',occ='new-years-eve',style='Formal',
  img='midnight-gala-nye',mood='elegant',
  summary='Tap to light the crystal chandelier: a formal New Year’s Eve gala in midnight blue and champagne gold, art-deco to the last detail.',
  features=['Light-the-chandelier opening','Art-deco ballroom artwork','Formal editorial typography','Countdown','Programme cards','Venue with Google Maps','Dress code & good to know','Guest RSVP','Background music'],
  fonts='family=Poiret+One&family=Libre+Baskerville:ital,wght@0,400;0,700;1,400',
  opening=dict(mode='chandelier',art='chandelier.svg',kicker='The ballroom awaits',prompt='Tap to light the chandelier',label='Invitation: light the chandelier'),
  cd='classic',ev='spotlight',
  cover=dict(partnerA='The New Year’s Eve Gala',subtitle='hosted by Amit & Janaki',heading='You are cordially invited to',message='Dinner, dancing and the stroke of midnight beneath the chandeliers.',date='2026-12-31',time='20:30',city='Jaipur, Rajasthan'),
  events=[('Reception','2026-12-31','20:30','','The grand foyer (demo)','Champagne and a string quartet.','Black tie'),
          ('Gala dinner','2026-12-31','21:30','','The ballroom (demo)','Dinner beneath the chandeliers.',''),
          ('Midnight & dancing','2026-12-31','23:50','02:00','The ballroom (demo)','The orchestra counts us in — then the dance floor opens.','')],
  venue=('Gala','The Crystal Ballroom (demo venue)','Civil Lines, Jaipur, Rajasthan'),
  info=[('dress','Dress code','Black tie. Gowns and tuxedos encouraged.'),('stay','Stay','Rooms are held at the hotel — mention the gala.'),('parking','Valet','Valet at the porte-cochère from 8 pm.')],
  eyebrows=dict(countdown='The final hours',events='Programme',venue='The venue',info='Please note',rsvp='RSVP'),
  titles=dict(invite='',countdown='Until the stroke of midnight',events='Programme of the evening',venue='The Crystal Ballroom',info='Please note',rsvp='The favour of a reply',closing='A very happy New Year'),
  invite=('Ladies & gentlemen','Amit & Janaki (demo)','request the pleasure of your company at the New Year’s Eve Gala','Black tie · Dinner · Dancing until two'),
  closing=('A very happy New Year','We look forward to welcoming you.','Amit & Janaki'),
  nameLabel='Event title (e.g. The New Year’s Eve Gala)',subLabel='Line below (e.g. hosted by Amit & Janaki)'),
 dict(id='sparkle-nye-001',name='A Night of Sparkle',occ='new-years-eve',style='Contemporary',
  img='sparkle-nye',mood='festive',
  summary='Tap the night sky for fireworks over the city and a shower of metallic confetti — a bold, contemporary New Year’s Eve party.',
  features=['Fireworks opening','City-skyline artwork','Metallic confetti','Expressive typography','Countdown','Programme','Venue with Google Maps','Guest RSVP','Background music'],
  fonts='family=Syne:wght@500;600;700;800&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600',
  opening=dict(mode='fireworks',art='skyline.svg',kicker='31 · 12',kickerSub='Midnight is coming',prompt='Tap the sky',label='Invitation: fireworks over the city'),
  cd='flip',ev='timeline',
  cover=dict(partnerA='Into the New Year',subtitle='a rooftop party with Amit & Janaki',heading='New Year’s Eve',message='Music, fireworks over the sea and a very big countdown.',date='2026-12-31',time='21:30',city='Worli, Mumbai'),
  events=[('Doors open','2026-12-31','21:30','','The rooftop (demo)','DJ, sparklers and a view of the whole city.','Sparkle'),
          ('Countdown','2026-12-31','23:58','','The rooftop (demo)','Ten, nine, eight…',''),
          ('Fireworks & after-party','2027-01-01','00:00','02:30','The rooftop (demo)','Fireworks over the sea, then we dance.','')],
  venue=('Party','Skyline Rooftop (demo venue)','Annie Besant Road, Worli, Mumbai'),
  info=[('dress','Dress code','Sequins, metallics, sparkle — the shinier the better.'),('parking','Parking','Valet at the lobby; the lift goes straight to the roof.'),('gift','Bring','Just your best dance moves.')],
  eyebrows=dict(countdown='T-minus',events='The night',venue='Where',info='Good to know',rsvp='RSVP'),
  titles=dict(invite='',countdown='Until the year turns',events='The night',venue='Skyline Rooftop',info='Good to know',rsvp='Are you in?',closing='Happy New Year!'),
  invite=('Hey you','Amit & Janaki (demo)','are throwing a New Year’s Eve party','Rooftop · DJ · fireworks over the sea'),
  closing=('Happy New Year!','See you on the rooftop.','Amit & Janaki'),
  nameLabel='Party title (e.g. Into the New Year)',subLabel='Line below (e.g. a rooftop party with Amit & Janaki)'),
]
for d in X:
    A=f"/engine/templates/{d['id']}/assets/"
    op=dict(type='festive',**d['opening']); op['art']=A+op['art']
    t=d['titles']; c=d['cover']; inv=d['invite']; cl=d['closing']
    events=[dict(name=n,date=dt,start=s,end=e,venue=v,description=ds,style='classic',tone='auto',dressCode=dc) for (n,dt,s,e,v,ds,dc) in d['events']]
    demo=dict(
      cover=dict(partnerA=c['partnerA'],partnerB='',subtitle=c['subtitle'],heading=c['heading'],message=c['message'],date=c['date'],time=c['time'],city=c['city']),
      invite=dict(show=True,blessing='',greeting=inv[0],hosts=inv[1],request=inv[2],message=inv[3]),
      countdown=dict(show=True,title=t['countdown'],style=d['cd']),
      events=dict(show=True,title=t['events'],layout=d['ev'],timer='none',items=events),
      venue=dict(show=True,title=t['venue'],showMap=True,locations=[dict(label=d['venue'][0],name=d['venue'][1],address=d['venue'][2],landmark='',mapsUrl='')],parking='',note='The venue in this demo is illustrative.'),
      family=dict(show=False,title='',blessing='',brideTitle='',brideFamily='',groomTitle='',groomFamily='',message=''),
      gallery=dict(show=False,title='Moments',items=[]),
      info=dict(show=True,title=t['info'],intro='',items=[dict(icon=i,title=a,text=b) for i,a,b in d['info']]),
      contacts=dict(show=False,title='',items=[]),faq=dict(show=False,title='',items=[]),custom=dict(show=False,items=[]),
      stay=dict(show=False,title='Stay',hotels=[],shuttles=[],contacts=[]),
      rsvp=dict(show=True,title=t['rsvp'],note='Please let us know by 20 December.',deadline='2026-12-20',allowGuestCount=True,maxGuests=4),
      closing=dict(show=True,title=cl[0],message=cl[1],signature=cl[2]))
    defaults={'cover.heading':c['heading'],'countdown.title':t['countdown'],'events.title':t['events'],'events.layout':d['ev'],'events.timer':'none','venue.title':t['venue'],'info.title':t['info'],'rsvp.title':t['rsvp'],'closing.title':t['closing'],'invite.blessing':''}
    js=f"""import {{ celebrationSchema }} from '../../library/celebration.js';
// Template: {d['name']} ({d['id']}) — {'Christmas' if d['occ']=='christmas' else 'New Year’s Eve'} collection, Dec 2026.
// Opening: festive '{d['opening']['mode']}'. Artwork: original NYOTLY drawings in ./assets. Generated by scripts/festive_configs.py.

export const config = {{
  id: '{d['id']}',
  name: {json.dumps(d['name'],ensure_ascii=False)},
  occasion: '{d['occ']}',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: '{'christmas' if d['occ']=='christmas' else 'new-years-eve'}', titleSuffix: '{'Christmas invitation' if d['occ']=='christmas' else 'New Year’s Eve invitation'}',

  catalogue: {{
    opening: '{d['opening']['mode']}', palette: 'festive', style: {json.dumps(d['style'])},
    cover: '/img/designs/{d['img']}',
    summary: {json.dumps(d['summary'],ensure_ascii=False)},
    formats: ['Invitation website'],
    features: {json.dumps(d['features'],ensure_ascii=False)},
    price: 499
  }},

  theme: {{
    stylesheet: '/engine/templates/{d['id']}/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?{d['fonts']}&display=swap'
  }},

  opening: {json.dumps(op,ensure_ascii=False)},
  music: {{ mood: '{d['mood']}', volume: .35, fadeInMs: 2500 }},

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'venue', 'family', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: {json.dumps(d['eyebrows'],ensure_ascii=False)},
  assets: {{}},

  schema: celebrationSchema({{
    cover: {{ nameLabel: {json.dumps(d['nameLabel'],ensure_ascii=False)}, subtitleLabel: {json.dumps(d['subLabel'],ensure_ascii=False)}, dateLabel: 'Date', timeLabel: 'Start time' }},
    defaults: {json.dumps(defaults,ensure_ascii=False)} }}),

  demo: {json.dumps(demo,ensure_ascii=False,indent=2)}
}};

export default config;
"""
    if 'upgrade_batch' in open(f"public/engine/templates/{d['id']}/theme.css").read(): print('kept (upgraded by hand)', d['id']); continue
    open(f"public/engine/templates/{d['id']}/config.js",'w').write(js)
print('ok')
