#!/usr/bin/env python3
"""Five ritual designs (Dec 2026) so every occasion has at least three designs:
Make a Wish (birthday), Pehli Chaabi (housewarming), Pushpanjali (puja), Kangan (godh bharai) and Nanhe Kadam (naamkaran).

Writes public/engine/templates/<id>/config.js and theme.css. Openings: openings/ritual.js (one mode per design).
Run: python3 scripts/ritual_designs.py
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from festive_themes import base   # shared component layer, coloured per palette

ROOT = Path(__file__).resolve().parent.parent / 'public/engine/templates'
A = lambda id, f: f'/engine/templates/{id}/assets/{f}'

D = []

# ─────────────── 1. Make a Wish — birthday ───────────────
D.append(dict(
 id='make-a-wish-birthday-001', name='Make a Wish', occ='birthday', slugWord='birthday', suffix='Birthday invitation',
 img='make-a-wish', style='Playful', palette='pastel', mood='cheerful',
 summary='Make a wish and tap: five candles go out one by one, smoke curls up and paper streamers burst — a sweet, joyful birthday invitation in peach, mint and butter.',
 features=['Blow-out-the-candles opening', 'Illustrated three-tier cake', 'Paper bunting & streamers', 'Countdown', 'Party programme', 'Venue with Google Maps', 'Good to know', 'Guest RSVP', 'Background music'],
 fonts='family=Chewy&family=Nunito:wght@400;500;600;700;800',
 opening=dict(mode='wish', art='cake.svg', kicker='Make a wish', kickerSub='then blow out the candles', prompt='Tap to blow out the candles', label='Invitation: blow out the birthday candles'),
 cd='flap', ev='timeline',
 cover=dict(partnerA='Janaki turns 30', subtitle='a birthday party hosted by Amit', heading='You’re invited to', message='Cake, music, silly games and everyone she loves in one room.', date='2027-02-14', time='19:30', city='Pune, Maharashtra'),
 events=[('Welcome drinks', '2027-02-14', '19:30', '', 'The garden (demo)', 'Mocktails, music and a photo wall.', 'Pastels'),
         ('Games & toasts', '2027-02-14', '20:30', '', 'The garden (demo)', 'Silly games, sweet speeches.', ''),
         ('Cake & dinner', '2027-02-14', '21:30', '23:30', 'The garden (demo)', 'Thirty candles, one big wish, then dinner.', '')],
 venue=('Party', 'The Frangipani Garden (demo venue)', 'Koregaon Park, Pune, Maharashtra'),
 info=[('dress', 'Dress code', 'Anything pastel — peach, mint or butter yellow.'), ('gift', 'Gifts', 'Your company is the gift. If you insist — books!'), ('parking', 'Parking', 'Street parking along the lane; valet from 7 pm.')],
 eyebrows=dict(countdown='The candles are lit in', events='The party', venue='Where', info='Good to know', rsvp='RSVP'),
 titles=dict(countdown='Until the party', events='How the evening goes', venue='Find the party', info='Good to know', rsvp='Will you be there?', closing='Thank you for coming!'),
 invite=('Hello, lovely people', 'Amit (demo)', 'is throwing a surprise-not-surprise party for Janaki’s 30th', 'Bring your best wishes and your dancing shoes.'),
 closing=('Thank you for coming!', 'Here’s to another trip around the sun.', 'Amit & Janaki'),
 nameLabel='Who’s celebrating (e.g. Janaki turns 30)', subLabel='Line below (e.g. a birthday party hosted by Amit)'))

# ─────────────── 2. Pehli Chaabi — housewarming ───────────────
D.append(dict(
 id='pehli-chaabi-housewarming-001', name='Pehli Chaabi', occ='housewarming', slugWord='griha-pravesh', suffix='Griha Pravesh invitation',
 img='pehli-chaabi', style='Heritage', palette='jewel', mood='festive',
 summary='Tap to turn the first key: the brass lock springs open and you step through the keyhole into a teal-and-brass Griha Pravesh invitation.',
 features=['Turn-the-key opening', 'Carved brass lock & key artwork', 'Painted teal door panels', 'Countdown rings', 'Puja & lunch programme', 'Venue with Google Maps', 'Good to know', 'Guest RSVP', 'Background music'],
 fonts='family=Yeseva+One&family=Hind:wght@400;500;600&family=Tiro+Devanagari+Hindi',
 opening=dict(mode='key', art='lock.svg', kicker='A new door opens', kickerSub='and you hold the first key', prompt='Tap to turn the key', label='Invitation: turn the key of our new home', plate='शुभ गृह प्रवेश'),
 cd='rings', ev='spotlight',
 cover=dict(partnerA='Our New Home', subtitle='Griha Pravesh · Amit & Janaki', heading='With joy we open the door to', message='Come and bless the house with us — puja, lunch and the first chai in the new kitchen.', date='2027-01-24', time='09:30', city='Indore, Madhya Pradesh'),
 events=[('Griha Pravesh Puja', '2027-01-24', '09:30', '', 'Our new home (demo)', 'The kalash crosses the threshold; Pandit ji leads the puja.', 'Traditional'),
         ('Havan', '2027-01-24', '11:00', '', 'The courtyard (demo)', 'Blessings for the house and everyone in it.', ''),
         ('Lunch', '2027-01-24', '12:30', '15:00', 'The terrace (demo)', 'Home-cooked lunch and the first chai from the new kitchen.', '')],
 venue=('Home', 'Our new home (demo)', 'Vijay Nagar, Indore, Madhya Pradesh'),
 info=[('dress', 'Dress code', 'Traditional — something comfortable for sitting at the puja.'), ('parking', 'Parking', 'Visitor parking at Gate 2 of the society.'), ('kids', 'Children', 'Little ones are very welcome; there is a play corner on the terrace.')],
 eyebrows=dict(countdown='The door opens in', events='The day', venue='Our address', info='Good to know', rsvp='RSVP'),
 titles=dict(countdown='Until the Griha Pravesh', events='The day', venue='Our new address', info='Good to know', rsvp='Will you come home with us?', closing='Welcome home'),
 invite=('Dear family & friends', 'Amit & Janaki (demo)', 'invite you to the Griha Pravesh of their new home', 'Your blessings will make these walls a home.'),
 closing=('Welcome home', 'The door is always open for you.', 'Amit & Janaki'),
 nameLabel='Home or title (e.g. Our New Home)', subLabel='Line below (e.g. Griha Pravesh · Amit & Janaki)'))

# ─────────────── 3. Pushpanjali — puja ───────────────
D.append(dict(
 id='pushpanjali-puja-001', name='Pushpanjali', occ='puja', slugWord='puja', suffix='Puja invitation',
 img='pushpanjali', style='Traditional', palette='jewel', mood='devotional',
 summary='Tap to offer flowers: marigold and rose petals shower over a brass kalash, which begins to glow — a devotional invitation in deep maroon and marigold.',
 features=['Flower-offering opening', 'Brass kalash & marigold artwork', 'Petal shower', 'Countdown', 'Puja programme', 'Venue with Google Maps', 'Good to know', 'Guest RSVP', 'Devotional music'],
 fonts='family=Marcellus&family=Mukta:wght@400;500;600&family=Tiro+Devanagari+Hindi',
 opening=dict(mode='petals', art='kalash.svg', kicker='॥ श्री गणेशाय नमः ॥', kickerSub='An offering of flowers', prompt='Tap to offer flowers', label='Invitation: offer flowers to the kalash'),
 cd='minimal', ev='timeline',
 cover=dict(partnerA='Satyanarayan Katha', subtitle='at the home of Amit & Janaki', heading='With the blessings of the Lord', message='Join us for the katha, aarti and prasad.', date='2027-01-31', time='10:00', city='Varanasi, Uttar Pradesh'),
 events=[('Ganesh Vandana & Kalash Sthapana', '2027-01-31', '10:00', '', 'The puja room (demo)', 'The kalash is set up and the puja begins.', 'Traditional'),
         ('Satyanarayan Katha', '2027-01-31', '10:45', '', 'The puja room (demo)', 'Five chapters of the katha, read by Pandit ji.', ''),
         ('Aarti & Prasad', '2027-01-31', '12:30', '14:00', 'The courtyard (demo)', 'Aarti together, then prasad and lunch.', '')],
 venue=('Home', 'Our home (demo)', 'Sigra, Varanasi, Uttar Pradesh'),
 info=[('dress', 'Dress code', 'Traditional; please remove footwear before the puja room.'), ('food', 'Prasad', 'Sattvic lunch is served after the aarti.'), ('clock', 'Timing', 'The katha begins at 10:45 — please be seated by 10:30.')],
 eyebrows=dict(countdown='The puja begins in', events='The puja', venue='Where', info='Kindly note', rsvp='RSVP'),
 titles=dict(countdown='Until the katha', events='Order of the puja', venue='Venue', info='Kindly note', rsvp='Will you join us?', closing='॥ शुभम् भवतु ॥'),
 invite=('Dear family & friends', 'Amit & Janaki (demo)', 'humbly invite you to the Satyanarayan Katha at their home', 'Your presence is the greatest blessing.'),
 blessing='॥ श्री गणेशाय नमः ॥',
 closing=('॥ शुभम् भवतु ॥', 'With folded hands, we await your presence and blessings.', 'Amit & Janaki'),
 nameLabel='Puja (e.g. Satyanarayan Katha)', subLabel='Line below (e.g. at the home of Amit & Janaki)'))

# ─────────────── 4. Kangan — godh bharai / baby shower ───────────────
D.append(dict(
 id='kangan-baby-001', name='Kangan', occ='baby-shower', slugWord='godh-bharai', suffix='Godh Bharai invitation',
 img='kangan', style='Festive', palette='jewel', mood='cheerful',
 summary='Tap and the scattered glass bangles slide onto one stack, chiming and shining — a joyful Godh Bharai and baby shower invitation in rose, emerald and gold.',
 features=['Stacking-bangles opening', 'Glass & gold bangle artwork', 'Rose satin backdrop', 'Countdown', 'Ceremony programme', 'Venue with Google Maps', 'Good to know', 'Guest RSVP', 'Background music'],
 fonts='family=Rozha+One&family=Poppins:wght@400;500;600&family=Tiro+Devanagari+Hindi',
 opening=dict(mode='bangles', art='bangles.svg', kicker='Godh Bharai', kickerSub='a celebration of the mother-to-be', prompt='Tap to stack the bangles', label='Invitation: stack the bangles'),
 cd='flip', ev='spotlight',
 cover=dict(partnerA='Janaki’s Godh Bharai', subtitle='with love from Amit & both families', heading='Come fill her lap with blessings', message='Bangles, songs, sweets and a very happy mother-to-be.', date='2027-03-07', time='11:00', city='Jaipur, Rajasthan'),
 events=[('Godh Bharai ceremony', '2027-03-07', '11:00', '', 'The haveli courtyard (demo)', 'Her lap is filled with fruit, sweets and blessings; the bangles go on, one by one.', 'Green & pink'),
         ('Songs & games', '2027-03-07', '12:30', '', 'The haveli courtyard (demo)', 'Dholak songs and baby-guessing games.', ''),
         ('Lunch', '2027-03-07', '13:30', '15:30', 'The dining hall (demo)', 'A festive lunch with all her favourites.', '')],
 venue=('Ceremony', 'Rose Haveli (demo venue)', 'C-Scheme, Jaipur, Rajasthan'),
 info=[('dress', 'Dress code', 'Green or pink — the colours of bangles.'), ('gift', 'Gifts', 'Blessings above all; bangles are always welcome.'), ('accessible', 'Comfort', 'Seating is arranged indoors; the courtyard is step-free.')],
 eyebrows=dict(countdown='Counting the days', events='The celebration', venue='Where', info='Good to know', rsvp='RSVP'),
 titles=dict(countdown='Until the Godh Bharai', events='The celebration', venue='Rose Haveli', info='Good to know', rsvp='Will you bless her?', closing='With love and blessings'),
 invite=('Dear family & friends', 'Amit & both families (demo)', 'invite you to Janaki’s Godh Bharai', 'Come shower the mother-to-be with love and blessings.'),
 closing=('With love and blessings', 'For a healthy, happy little one.', 'Amit & Janaki'),
 nameLabel='Celebration (e.g. Janaki’s Godh Bharai)', subLabel='Line below (e.g. with love from Amit & both families)'))

# ─────────────── 5. Nanhe Kadam — naamkaran / baby welcome ───────────────
D.append(dict(
 id='nanhe-kadam-baby-001', name='Nanhe Kadam', occ='baby-shower', slugWord='celebration', suffix='Baby celebration invitation',
 img='nanhe-kadam', style='Minimal', palette='pastel', mood='cheerful',
 summary='Tap and tiny alta footprints walk up the page — a gentle, minimal invitation in cream, sage and alta pink for a Naamkaran, Annaprashan or first birthday.',
 features=['Little-footsteps opening', 'Alta footprint artwork', 'Soft paper texture', 'Countdown', 'Celebration programme', 'Venue with Google Maps', 'Good to know', 'Guest RSVP', 'Background music'],
 fonts='family=Gloock&family=Figtree:wght@400;500;600&family=Tiro+Devanagari+Hindi',
 opening=dict(mode='steps', art='foot.svg', kicker='Little footsteps', kickerSub='are on their way to you', prompt='Tap to follow the footsteps', label='Invitation: follow the little footsteps'),
 cd='classic', ev='timeline',
 cover=dict(partnerA='Baby Ira', subtitle='Naamkaran · Naming ceremony', heading='Her first little steps into the world', message='Janaki & Amit invite you to bless their daughter.', date='2027-04-11', time='11:00', city='Bhopal, Madhya Pradesh'),
 events=[('Naamkaran Puja', '2027-04-11', '11:00', '', 'Our home (demo)', 'Pandit ji whispers her name into her ear for the first time.', 'Pastels'),
         ('Her first blessings', '2027-04-11', '12:00', '', 'Our home (demo)', 'Grandparents, aunts and uncles meet Ira.', ''),
         ('Lunch', '2027-04-11', '13:00', '15:00', 'Our home (demo)', 'Lunch, laughter and many cuddles.', '')],
 venue=('Home', 'Our home (demo)', 'Arera Colony, Bhopal, Madhya Pradesh'),
 info=[('clock', 'Timing', 'The puja begins at 11 am; please arrive a little early.'), ('kids', 'Little guests', 'There is a quiet room for feeding and naps.'), ('gift', 'Gifts', 'Your blessings are the only gift we wish for.')],
 eyebrows=dict(countdown='Counting little steps', events='The celebration', venue='Where', info='Good to know', rsvp='RSVP'),
 titles=dict(countdown='Until we meet', events='The celebration', venue='Venue', info='Good to know', rsvp='Will you bless her?', closing='Thank you for your blessings'),
 invite=('Dear family & friends', 'Janaki & Amit (demo)', 'joyfully invite you to the naming ceremony of their daughter', 'Come and shower her with your love and blessings.'),
 blessing='॥ श्री गणेशाय नमः ॥',
 closing=('Thank you for your blessings', 'Her first steps, and you were there.', 'Janaki & Amit'),
 nameLabel='Little one’s name (e.g. Baby Ira)', subLabel='The celebration (e.g. Naamkaran)'))


def config_js(d):
    op = dict(type='ritual', **d['opening']); op['art'] = A(d['id'], op['art'])
    t = d['titles']; c = d['cover']; inv = d['invite']; cl = d['closing']
    events = [dict(name=n, date=dt, start=s, end=e, venue=v, description=ds, style='classic', tone='auto', dressCode=dc) for (n, dt, s, e, v, ds, dc) in d['events']]
    demo = dict(
      cover=dict(partnerA=c['partnerA'], partnerB='', subtitle=c['subtitle'], heading=c['heading'], message=c['message'], date=c['date'], time=c['time'], city=c['city']),
      invite=dict(show=True, blessing=d.get('blessing', ''), greeting=inv[0], hosts=inv[1], request=inv[2], message=inv[3]),
      countdown=dict(show=True, title=t['countdown'], style=d['cd']),
      events=dict(show=True, title=t['events'], layout=d['ev'], timer='none', items=events),
      venue=dict(show=True, title=t['venue'], showMap=True, locations=[dict(label=d['venue'][0], name=d['venue'][1], address=d['venue'][2], landmark='', mapsUrl='')], parking='', note='The venue in this demo is illustrative.'),
      family=dict(show=False, title='', blessing='', brideTitle='', brideFamily='', groomTitle='', groomFamily='', message=''),
      gallery=dict(show=False, title='Moments', items=[]),
      info=dict(show=True, title=t['info'], intro='', items=[dict(icon=i, title=a, text=b) for i, a, b in d['info']]),
      contacts=dict(show=False, title='', items=[]), faq=dict(show=False, title='', items=[]), custom=dict(show=False, items=[]),
      stay=dict(show=False, title='Stay', hotels=[], shuttles=[], contacts=[]),
      rsvp=dict(show=True, title=t['rsvp'], note='Please let us know a week before.', deadline='', allowGuestCount=True, maxGuests=5),
      closing=dict(show=True, title=cl[0], message=cl[1], signature=cl[2]))
    defaults = {'cover.heading': c['heading'], 'countdown.title': t['countdown'], 'events.title': t['events'], 'events.layout': d['ev'], 'events.timer': 'none',
                'venue.title': t['venue'], 'info.title': t['info'], 'rsvp.title': t['rsvp'], 'closing.title': t['closing'], 'invite.blessing': d.get('blessing', '')}
    J = lambda x: json.dumps(x, ensure_ascii=False)
    return f"""import {{ celebrationSchema }} from '../../library/celebration.js';
// Template: {d['name']} ({d['id']}) — ritual collection, Dec 2026.
// Opening: ritual '{d['opening']['mode']}'. Artwork: original NYOTLY drawings in ./assets. Generated by scripts/ritual_designs.py — edit there.

export const config = {{
  id: '{d['id']}',
  name: {J(d['name'])},
  occasion: '{d['occ']}',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: '{d['slugWord']}', titleSuffix: {J(d['suffix'])},

  catalogue: {{
    opening: '{d['opening']['mode']}', palette: '{d['palette']}', style: {J(d['style'])},
    cover: '/img/designs/{d['img']}',
    summary: {J(d['summary'])},
    formats: ['Invitation website'],
    features: {J(d['features'])},
    price: 499
  }},

  theme: {{
    stylesheet: '/engine/templates/{d['id']}/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?{d['fonts']}&display=swap'
  }},

  opening: {J(op)},
  music: {{ mood: '{d['mood']}', volume: .32, fadeInMs: 2500 }},

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'venue', 'family', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: {J(d['eyebrows'])},
  assets: {{}},

  schema: celebrationSchema({{
    cover: {{ nameLabel: {J(d['nameLabel'])}, subtitleLabel: {J(d['subLabel'])}, dateLabel: 'Date', timeLabel: 'Start time' }},
    defaults: {J(defaults)} }}),

  demo: {json.dumps(demo, ensure_ascii=False, indent=2)}
}};

export default config;
"""


# ─────────────── themes: palette + signature block per design ('S ' = the design's selector) ───────────────
T = {}
T['make-a-wish-birthday-001'] = (dict(
    title='Make a Wish', concept='a peach party room: bunting, a three-tier cake, flap-card countdown and candles down the programme',
    typenote='Chewy (titles) + Nunito (text)',
    bg='#FFF4EC', card='#FFFFFF', ink='#4A2A25', muted='#8A5A50', title_c='#C9533F', accent='#F28C7A', accent_ink='#B4472F', soft='#FFE5DA',
    display='"Chewy",system-ui,sans-serif', body='"Nunito",system-ui,sans-serif', ui='"Nunito",system-ui,sans-serif', fs='1.04rem',
    inv_bg='radial-gradient(circle,rgba(242,140,122,.18) 0 2px,transparent 2.5px) 0 0/34px 34px,radial-gradient(circle,rgba(143,201,185,.2) 0 2px,transparent 2.5px) 17px 17px/34px 34px,#FFF4EC',
    badge='rgba(74,42,37,.82)', badge_ink='#FFF4EC', card_shadow='0 0 0 2px #FFE0D3,0 16px 30px -22px rgba(180,71,47,.5)',
    field='#FFF8F3', field_ink='#4A2A25', line='rgba(180,71,47,.25)', btn='#E0705C', btn_ink='#FFFFFF', radius='22px'),
r"""
S .eyebrow{letter-spacing:.16em;color:#3F9A84}
S .sec-title{letter-spacing:.01em}
/* cover: bunting across the top, the cake under the name */
S .sec-cover{min-height:100svh;padding:clamp(70px,11svh,96px) 0 24px;overflow:hidden;background:linear-gradient(180deg,#FFE6DB,#FFF4EC 60%,#FFEFD9)}
S .sec-cover::before{content:"";position:absolute;left:-2%;right:-2%;top:0;height:58px;pointer-events:none;
  background:conic-gradient(from 150deg at 50% 0,#F28C7A 0 60deg,transparent 0) 0 0/52px 46px repeat-x,conic-gradient(from 150deg at 50% 0,#F6C26B 0 60deg,transparent 0) 17px 0/52px 46px repeat-x;
  border-top:3px solid #E7B9A6;animation:mwSway 6s ease-in-out infinite;transform-origin:50% 0}
@keyframes mwSway{50%{transform:rotate(.6deg)}}
S .cover-inner{position:relative;z-index:1;padding:0 24px}
S .cover-content{display:flex;flex-direction:column;align-items:center;gap:2px;padding-bottom:calc(min(40svh,300px) + 6px)}
S .cover-content::after{content:"";position:absolute;left:50%;bottom:0;height:min(40svh,300px);aspect-ratio:400/520;transform:translateX(-50%);
  background:url(/engine/templates/make-a-wish-birthday-001/assets/cake.svg) center bottom/contain no-repeat}
S .cover-heading{margin:0;font-family:var(--ui-font);font-weight:800;font-size:.78rem;letter-spacing:.24em;text-transform:uppercase;color:#3F9A84}
S .cover-names{margin:4px 0 0;font-family:var(--serif);--nm:clamp(3rem,14vw,4.6rem);font-size:var(--nm);line-height:.98;color:#C9533F;text-shadow:3px 3px 0 #FFD9C9;text-wrap:balance}
S .cover-sub{margin:6px 0 0;font-weight:700;font-size:1.05rem;color:#8A5A50}
S .cover-content .orn{display:none}
S .cover-msg{margin:6px 0 0;max-width:30ch;color:#4A2A25}
S .cover-date{margin:10px 0 0;padding:7px 16px;border-radius:12px;background:#8FC9B9;color:#173F36;font-weight:800;font-size:.84rem;letter-spacing:.06em;transform:rotate(-2deg)}
S :is(.cover-time,.cover-city){margin:2px 0 0;font-weight:600;font-size:.9rem;color:#8A5A50}
S .sec-cover .cal-links,S .sec-cover .scroll-cue{display:none}
/* invitation: a party card with a scalloped top */
S .invite-card{border-radius:22px;-webkit-mask:radial-gradient(circle 10px at 50% 0,#0000 98%,#000) -10px 0/30px 100% repeat-x;mask:radial-gradient(circle 10px at 50% 0,#0000 98%,#000) -10px 0/30px 100% repeat-x}
S .invite-greeting{font-family:var(--ui-font);font-style:normal;font-weight:700;color:#3F9A84}
S .invite-hosts{font-family:var(--serif)}
/* countdown: chunky flap cards in party colours */
S .cd-flap .cd-cell{background:#fff;border-radius:16px;padding:12px 4px;box-shadow:0 0 0 2px #FFE0D3}
S .cd-flap .cd-cell:nth-child(2){box-shadow:0 0 0 2px #CFEDE4}S .cd-flap .cd-cell:nth-child(3){box-shadow:0 0 0 2px #FCE7BD}
S .cd-flap b{font-family:var(--serif);color:#C9533F}
/* programme: a candle for each moment */
S .ev-mark .rose{display:none}
S .ev-mark::before{content:"";width:10px;height:30px;margin-top:-6px;border-radius:3px;background:repeating-linear-gradient(-35deg,#FFF8EE 0 5px,#F28C7A 5px 9px);
  box-shadow:0 -14px 0 -2px #fff0,0 0 0 2px #fff}
S .ev-mark::after{content:"";position:absolute;left:50%;top:-14px;width:9px;height:13px;margin-left:-4.5px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:radial-gradient(circle at 50% 70%,#FFF3C4,#FFB347 60%,#F2643A);
  animation:mwFlame 1s ease-in-out infinite alternate;transform-origin:50% 100%}
@keyframes mwFlame{to{transform:scale(.88,1.1) skewX(4deg)}}
S .ev-mark{position:relative}
S .ev-list::before{border-left:2px dashed #F6C26B}
/* notes: sticky notes, slightly tilted */
S .info-item{border-radius:6px 6px 18px 6px;background:#FFFBEA;transform:rotate(-1deg)}
S .info-item:nth-child(2n){transform:rotate(1.2deg);background:#EEF9F5}
S .info-ico{background:#fff;color:#C9533F}
/* reply: a balloon */
S .rsvp-seal{position:relative;width:132px;height:150px;border-radius:50% 50% 48% 48%/55% 55% 45% 45%;background:radial-gradient(circle at 34% 28%,#FFD6CC,#F28C7A 45%,#D9604A);box-shadow:inset -10px -12px 20px rgba(0,0,0,.08)}
S .rsvp-seal::after{content:"";position:absolute;left:50%;bottom:-20px;width:1px;height:24px;background:#B4472F}
S .rsvp-seal span{color:#fff}
/* closing: confetti on mint */
S .sec-closing{max-width:none;background:radial-gradient(circle,#F28C7A 0 3px,transparent 3.5px) 0 0/48px 48px,radial-gradient(circle,#F6C26B 0 3px,transparent 3.5px) 24px 24px/48px 48px,#DDF2EB}
S .sec-closing .closing-title{color:#C9533F}
@media (prefers-reduced-motion:reduce){S .sec-cover::before,S .ev-mark::after{animation:none}}
@media (min-width:900px) and (min-aspect-ratio:1/1){S .sec-cover{max-width:none}S .cover-inner{max-width:680px;margin:0 auto}}
""")

T['pehli-chaabi-housewarming-001'] = (dict(
    title='Pehli Chaabi', concept='a teal painted door with brass fittings: nameplate cover, brass-ring countdown, door-panel programme cards',
    typenote='Yeseva One (titles) + Hind (text) + Tiro Devanagari (Hindi)',
    bg='#FBF3E6', card='#FFFDF8', ink='#24302F', muted='#5B6866', title_c='#1E5457', accent='#C99A45', accent_ink='#8A5C1C', soft='#F3E6CC',
    display='"Yeseva One",Georgia,serif', body='"Hind",system-ui,sans-serif', ui='"Hind",system-ui,sans-serif', fs='1.06rem',
    inv_bg='linear-gradient(90deg,rgba(30,84,87,.04) 50%,transparent 0) 0 0/64px 100%,#FBF3E6',
    badge='rgba(30,84,87,.88)', badge_ink='#FBF3E6', card_shadow='0 0 0 1px rgba(201,154,69,.45),0 14px 28px -22px rgba(30,84,87,.6)',
    field='#FFFFFF', field_ink='#24302F', line='rgba(30,84,87,.25)', btn='linear-gradient(180deg,#2A6E70,#1E5457)', btn_ink='#FBF3E6', radius='8px'),
r"""
S .eyebrow{color:#C0643B}
/* cover: the door itself — teal panels, brass nameplate, the lock beneath */
S .sec-cover{min-height:100svh;padding:22px 16px;background:linear-gradient(90deg,#174447,#21605F 50%,#174447)}
S .cover-inner{position:relative;min-height:calc(100svh - 44px);display:block;max-width:none;padding:clamp(40px,7svh,64px) 20px calc(min(30svh,220px) + 30px);border-radius:10px;
  background:repeating-linear-gradient(90deg,rgba(0,0,0,.07) 0 2px,transparent 2px 40px),linear-gradient(180deg,#256A69,#1C5556);
  box-shadow:inset 0 0 0 10px rgba(0,0,0,.08),inset 0 0 0 12px rgba(233,196,110,.35),inset 0 0 60px rgba(0,0,0,.25)}
S .cover-inner::after{content:"";position:absolute;left:50%;bottom:22px;height:min(30svh,220px);aspect-ratio:300/440;transform:translateX(-50%);
  background:url(/engine/templates/pehli-chaabi-housewarming-001/assets/lock.svg) center/contain no-repeat;filter:drop-shadow(0 12px 14px rgba(0,0,0,.4))}
S .cover-content{display:flex;flex-direction:column;align-items:center;gap:4px;width:100%}
S .cover-heading{margin:0;max-width:26ch;font-size:.95rem;color:rgba(251,243,230,.85);text-wrap:balance}
S .cover-names{margin:10px 0 6px;padding:12px 22px 10px;border-radius:10px;font-family:var(--serif);--nm:clamp(2.2rem,10vw,3.4rem);font-size:var(--nm);line-height:1.05;color:#4A2F0A;
  background:linear-gradient(180deg,#F6DE97,#D9B15E 60%,#C99A45);box-shadow:0 10px 18px -8px rgba(0,0,0,.55),inset 0 0 0 2px rgba(255,255,255,.35),inset 0 0 0 5px rgba(138,92,28,.35);text-wrap:balance}
S .cover-sub{margin:0;font-weight:600;letter-spacing:.14em;text-transform:uppercase;font-size:.82rem;color:#F3D58C}
S .cover-content .orn{display:none}
S .cover-msg{margin:8px 0 0;max-width:30ch;color:#FBF3E6}
S .cover-date{margin:10px 0 0;font-family:var(--serif);font-size:1.25rem;color:#FBF3E6}
S :is(.cover-time,.cover-city){margin:0;font-size:.92rem;color:rgba(251,243,230,.8)}
S .sec-cover .cal-links,S .sec-cover .scroll-cue{display:none}
/* invitation: brass corner fittings */
S .invite-card{background:linear-gradient(135deg,#C99A45 0 14px,transparent 14px) top left/40px 40px no-repeat,linear-gradient(225deg,#C99A45 0 14px,transparent 14px) top right/40px 40px no-repeat,
  linear-gradient(45deg,#C99A45 0 14px,transparent 14px) bottom left/40px 40px no-repeat,linear-gradient(315deg,#C99A45 0 14px,transparent 14px) bottom right/40px 40px no-repeat,#FFFDF8}
S .invite-greeting{font-family:var(--ui-font);font-style:normal;color:#C0643B}
/* countdown: brass rings */
S .cd-ring-track{stroke:rgba(30,84,87,.15)}
S .cd-ring-fill{stroke:#C99A45}
S .cd-rings b{color:#1E5457}
/* day: each moment is a carved door panel */
S .evs{border-radius:8px;background:linear-gradient(180deg,#256A69,#1C5556);color:#FBF3E6;box-shadow:inset 0 0 0 8px rgba(0,0,0,.08),inset 0 0 0 10px rgba(233,196,110,.35)}
S .evs :is(.evs-name){color:#F6DE97}
S .evs :is(.evs-desc,.evs-venue){color:rgba(251,243,230,.86)}
S .evs :is(.evs-when,.evs-time){color:#F3D58C}
S .evs :is(.btn-line,.cal-links,.evs-link){color:#F6DE97}
S .evs-dress{background:rgba(246,222,151,.16);color:#F6DE97;box-shadow:inset 0 0 0 1px rgba(246,222,151,.45)}
S .evs-dress *{color:inherit}
/* notes: key tags */
S .info-item{border-radius:8px 30px 30px 8px;border-left:6px solid #C99A45;position:relative}
S .info-item::after{content:"";position:absolute;right:16px;top:16px;width:12px;height:12px;border-radius:50%;box-shadow:inset 0 0 0 2px #C99A45}
S .info-ico{background:#E6F0EF;color:#1E5457}
/* reply: a key ring */
S .rsvp-seal{width:138px;height:138px;border-radius:50%;background:transparent;box-shadow:inset 0 0 0 12px #C99A45,inset 0 0 0 14px #8A5C1C,0 8px 16px -8px rgba(0,0,0,.4)}
S .rsvp-seal span{color:#1E5457}
/* closing: the door, open */
S .sec-closing{max-width:none;background:radial-gradient(60% 70% at 50% 100%,rgba(255,226,160,.45),transparent 70%),linear-gradient(90deg,#174447,#21605F 50%,#174447);color:#FBF3E6}
S .sec-closing .closing-title{color:#F6DE97}
S .sec-closing :is(.closing-msg,.made-with){color:rgba(251,243,230,.85)}
S .sec-closing .closing-sig{color:#F3D58C}
S .sec-closing .btn-line{color:#FBF3E6;box-shadow:inset 0 0 0 1px #E9C46E}
S .sec-closing :is(.btn-gold,.btn-burgundy){background:linear-gradient(180deg,#F6DE97,#C99A45);color:#1E3B3C}
S .sec-closing .made-with b,S .sec-closing .made-with strong{color:#F3D58C}
@media (min-width:900px) and (min-aspect-ratio:1/1){S .sec-cover{max-width:none}S .cover-inner{max-width:760px;margin:0 auto}}
""")

T['pushpanjali-puja-001'] = (dict(
    title='Pushpanjali', concept='a temple-maroon offering: kalash cover, marigold garlands, a quiet line countdown and a marigold string down the puja order',
    typenote='Marcellus (titles) + Mukta (text) + Tiro Devanagari (Sanskrit/Hindi)',
    bg='#FFF6E6', card='#FFFCF4', ink='#3A1A14', muted='#7A4E3C', title_c='#7A1E26', accent='#E8781C', accent_ink='#A3420F', soft='#FDE7C4',
    display='"Marcellus",Georgia,serif', body='"Mukta",system-ui,sans-serif', ui='"Mukta",system-ui,sans-serif', fs='1.08rem',
    inv_bg='radial-gradient(circle at 50% 0,rgba(243,154,30,.12),transparent 40%),#FFF6E6',
    badge='rgba(94,20,28,.88)', badge_ink='#FFF6E6', card_shadow='0 0 0 1px rgba(232,120,28,.35),0 16px 30px -24px rgba(94,20,28,.6)',
    field='#FFFFFF', field_ink='#3A1A14', line='rgba(122,30,38,.25)', btn='linear-gradient(180deg,#8E2430,#5E141C)', btn_ink='#FFF6E6', radius='6px'),
r"""
S .eyebrow{color:#A3420F}
S .orn svg{display:none}
S .orn::before{content:"✿";display:block;font-size:1.2rem;color:#E8781C}
/* cover: maroon temple, marigold strings, the kalash */
S .sec-cover{min-height:100svh;padding:clamp(56px,9svh,80px) 0 22px;overflow:hidden;color:#FCE9C8;
  background:radial-gradient(55% 35% at 50% 78%,#8A2430,transparent 75%),linear-gradient(180deg,#4A0E15,#5E141C 60%,#3A0A10)}
S .sec-cover::before,S .sec-cover::after{content:"";position:absolute;top:0;width:16px;height:52%;pointer-events:none;
  background:radial-gradient(circle at 50% 50%,#F7B733 0 5px,#E8781C 5.5px 7.5px,transparent 8px) 0 0/16px 17px repeat-y;-webkit-mask:linear-gradient(180deg,#000 75%,transparent);mask:linear-gradient(180deg,#000 75%,transparent)}
S .sec-cover::before{left:2.5%}S .sec-cover::after{right:2.5%}
S .cover-inner{position:relative;z-index:1;padding:0 40px}
S .cover-content{display:flex;flex-direction:column;align-items:center;gap:3px;padding-bottom:calc(min(36svh,280px) + 6px)}
S .cover-content::after{content:"";position:absolute;left:50%;bottom:0;height:min(36svh,280px);aspect-ratio:320/440;transform:translateX(-50%);
  background:url(/engine/templates/pushpanjali-puja-001/assets/kalash.svg) center bottom/contain no-repeat;animation:ppGlow 5s ease-in-out infinite}
@keyframes ppGlow{0%,100%{filter:drop-shadow(0 0 6px rgba(255,200,110,.3))}50%{filter:drop-shadow(0 0 22px rgba(255,200,110,.7))}}
S .cover-heading{margin:0;font-size:.95rem;letter-spacing:.06em;color:#F7B733}
S .cover-names{margin:4px 0;font-family:var(--serif);--nm:clamp(2.4rem,11vw,3.8rem);font-size:var(--nm);line-height:1.05;color:#FFF1D6;text-wrap:balance}
S .cover-sub{margin:0;font-size:1.05rem;color:rgba(252,233,200,.85)}
S .cover-content .orn{display:none}
S .cover-msg{margin:6px 0 0;max-width:30ch;color:rgba(252,233,200,.9)}
S .cover-date{margin:10px 0 0;padding:6px 18px;border-top:1px solid rgba(247,183,51,.6);border-bottom:1px solid rgba(247,183,51,.6);font-family:var(--serif);font-size:1.15rem;color:#FCE9C8}
S :is(.cover-time,.cover-city){margin:2px 0 0;font-size:.92rem;color:rgba(252,233,200,.92)}
S .sec-cover .cal-links,S .sec-cover .scroll-cue{display:none}
/* invitation: the blessing line in kumkum */
S .invite-card{border-top:4px solid #E8781C;border-bottom:4px solid #E8781C}
S .invite-blessing{font-family:"Tiro Devanagari Hindi",serif;color:#B5202E;font-size:1.15rem}
S .invite-greeting{font-family:var(--ui-font);font-style:normal;color:#A3420F}
/* countdown: a quiet line */
S .cd-minimal{border-top:1px solid rgba(232,120,28,.5);border-bottom:1px solid rgba(232,120,28,.5);padding:14px 0}
S .cd-minimal .cd-cell+.cd-cell{border-left:1px solid rgba(232,120,28,.35)}
S .cd-minimal b{color:#7A1E26!important}
/* order of the puja: a marigold string runs down the side */
S .ev-list::before{border-left:0;width:14px;margin-left:-6px;background:radial-gradient(circle at 50% 50%,#F7B733 0 4px,#E8781C 4.5px 6px,transparent 6.5px) 0 0/14px 14px repeat-y}
S .ev-mark .rose{display:none}
S .ev-mark::before{content:"";width:22px;height:22px;border-radius:50%;background:radial-gradient(circle,#B5202E 0 4px,#F7B733 4.5px 7px,#E8781C 7.5px);box-shadow:0 0 0 3px #FFF6E6}
/* notes: thali-round cards */
S .info-item{border-radius:6px;border-left:4px solid #B5202E}
S .info-ico{background:#FDE7C4;color:#7A1E26}
/* reply: a diya-shaped seal */
S .rsvp-seal{position:relative;margin-top:60px;width:140px;height:104px;border-radius:0 0 70px 70px;background:linear-gradient(180deg,#F6DE97,#C99A45);box-shadow:0 8px 18px -8px rgba(94,20,28,.5)}
S .rsvp-seal::before{content:"";position:absolute;left:50%;top:-34px;width:20px;height:34px;margin-left:-10px;border-radius:50% 50% 50% 50%/65% 65% 35% 35%;background:radial-gradient(circle at 50% 75%,#FFF3C4,#FFB347 55%,#E8781C);animation:ppFlame 1.2s ease-in-out infinite alternate;transform-origin:50% 100%}
@keyframes ppFlame{to{transform:scale(.9,1.08)}}
S .rsvp-seal span{color:#5E141C;margin-top:-10px}
/* closing: back in the temple */
S .sec-closing{max-width:none;color:#FCE9C8;background:radial-gradient(50% 50% at 50% 100%,rgba(243,154,30,.3),transparent 70%),linear-gradient(180deg,#5E141C,#3A0A10)}
S .sec-closing .closing-title{font-family:"Tiro Devanagari Hindi",var(--serif);color:#F7B733}
S .sec-closing :is(.closing-msg,.made-with){color:rgba(252,233,200,.85)}
S .sec-closing .closing-sig{color:#FBD36B}
S .sec-closing .btn-line{color:#FCE9C8;box-shadow:inset 0 0 0 1px #F7B733}
S .sec-closing :is(.btn-gold,.btn-burgundy){background:linear-gradient(180deg,#FBD36B,#E8781C);color:#3A0A10}
S .sec-closing .made-with b,S .sec-closing .made-with strong{color:#FBD36B}
@media (prefers-reduced-motion:reduce){S .cover-content::after,S .rsvp-seal::before{animation:none}}
@media (min-width:900px) and (min-aspect-ratio:1/1){S .sec-cover{max-width:none}S .cover-inner{max-width:680px;margin:0 auto}}
""")

T['kangan-baby-001'] = (dict(
    title='Kangan', concept='rose satin and glass bangles: bangle-stack cover, flip-card countdown, jewel-box programme cards',
    typenote='Rozha One (titles) + Poppins (text)',
    bg='#FCEEF0', card='#FFFFFF', ink='#3B1424', muted='#7E4A5E', title_c='#8E1D3E', accent='#1F7A4C', accent_ink='#16603B', soft='#E3F3EA',
    display='"Rozha One",Georgia,serif', body='"Poppins",system-ui,sans-serif', ui='"Poppins",system-ui,sans-serif', fs='1rem',
    inv_bg='repeating-linear-gradient(115deg,rgba(255,255,255,.35) 0 14px,transparent 14px 46px),#FCEEF0',
    badge='rgba(142,29,62,.86)', badge_ink='#FFFFFF', card_shadow='0 0 0 1px rgba(212,168,69,.55),0 16px 30px -22px rgba(142,29,62,.5)',
    field='#FFFFFF', field_ink='#3B1424', line='rgba(142,29,62,.25)', btn='linear-gradient(180deg,#C2335A,#8E1D3E)', btn_ink='#FFFFFF', radius='16px'),
r"""
S .eyebrow{color:#16603B}
/* cover: satin, the bangle stack, gold sparkles */
S .sec-cover{min-height:100svh;padding:clamp(60px,10svh,86px) 0 24px;overflow:hidden;
  background:radial-gradient(70% 50% at 30% 15%,rgba(255,255,255,.75),transparent 60%),repeating-linear-gradient(115deg,rgba(255,255,255,.18) 0 14px,transparent 14px 46px),linear-gradient(160deg,#FBE3E7,#F3C3CD 60%,#EFB5C2)}
S .cover-inner{position:relative;z-index:1;padding:0 24px}
S .cover-content{display:flex;flex-direction:column;align-items:center;gap:3px;padding-bottom:calc(min(34svh,270px) + 4px)}
S .cover-content::after{content:"";position:absolute;left:50%;bottom:0;height:min(34svh,270px);aspect-ratio:1;transform:translateX(-50%);
  background:url(/engine/templates/kangan-baby-001/assets/bangles.svg) center/contain no-repeat;animation:kgFloat 6s ease-in-out infinite;filter:drop-shadow(0 14px 16px rgba(142,29,62,.25))}
@keyframes kgFloat{50%{transform:translate(-50%,-8px) rotate(-2deg)}}
S .cover-heading{margin:0;font-size:.9rem;font-weight:500;color:#7E4A5E}
S .cover-names{margin:4px 0;font-family:var(--serif);--nm:clamp(2.4rem,11vw,3.8rem);font-size:var(--nm);line-height:1.05;color:#8E1D3E;text-wrap:balance}
S .cover-sub{margin:0;font-size:.95rem;color:#16603B;font-weight:500}
S .cover-content .orn{display:none}
S .cover-msg{margin:6px 0 0;max-width:30ch;color:#3B1424}
S .cover-date{margin:10px 0 0;padding:6px 18px;border-radius:999px;background:#1F7A4C;color:#fff;font-weight:600;font-size:.82rem;letter-spacing:.1em;text-transform:uppercase;box-shadow:0 0 0 3px #D4A845}
S :is(.cover-time,.cover-city){margin:2px 0 0;font-size:.9rem;color:#7E4A5E}
S .sec-cover .cal-links,S .sec-cover .scroll-cue{display:none}
/* invitation: a gold-rimmed card with a bangle above */
S .invite-card{border-radius:18px}
S .invite-card::before{content:"";position:absolute;left:50%;top:-18px;width:92px;height:32px;margin-left:-46px;border-radius:50%;border:7px solid #1F7A4C;box-shadow:inset 0 2px 0 1px #5FC48D,0 0 0 3px #D4A845}
S .invite-greeting{font-family:var(--ui-font);font-style:normal;color:#16603B}
/* countdown: flip cards in emerald, ruby, gold */
S .cd-flip .cd-card{background:#1F7A4C;color:#fff;border-radius:12px;box-shadow:0 0 0 2px #D4A845}
S .cd-flip .cd-cell:nth-child(2) .cd-card{background:#B8264A}S .cd-flip .cd-cell:nth-child(3) .cd-card{background:#D4A845}
S .cd-flip .cd-card b{color:inherit}
/* celebration: jewel-box cards */
S .evs{border-radius:18px;border:2px solid #D4A845;background:linear-gradient(180deg,#FFFFFF,#FFF4F6)}
S .evs:nth-child(2n){border-color:#1F7A4C}
S .evs-name{color:#8E1D3E}
/* notes */
S .info-item{border-radius:16px;box-shadow:inset 0 4px 0 #B8264A,0 0 0 1px rgba(212,168,69,.45)}
S .info-item:nth-child(2n){box-shadow:inset 0 4px 0 #1F7A4C,0 0 0 1px rgba(212,168,69,.45)}
S .info-ico{background:#FCE3E8;color:#8E1D3E}
/* reply: a single bangle */
S .rsvp-seal{width:140px;height:140px;border-radius:50%;background:transparent;box-shadow:inset 0 0 0 14px #B8264A,inset 0 0 0 17px #D4A845,inset 0 3px 0 15px #F27C9A,0 10px 18px -10px rgba(142,29,62,.5)}
S .rsvp-seal span{color:#8E1D3E}
/* closing */
S .sec-closing{max-width:none;background:radial-gradient(circle,rgba(212,168,69,.5) 0 1.5px,transparent 2px) 0 0/30px 30px,linear-gradient(180deg,#1F7A4C,#155C39);color:#F2FBF5}
S .sec-closing .closing-title{color:#FFFFFF}
S .sec-closing :is(.closing-msg,.made-with){color:rgba(242,251,245,.86)}
S .sec-closing .closing-sig{color:#F7E1A0}
S .sec-closing .btn-line{color:#fff;box-shadow:inset 0 0 0 1px #F7E1A0}
S .sec-closing :is(.btn-gold,.btn-burgundy){background:linear-gradient(180deg,#F7E1A0,#D4A845);color:#3B1424}
S .sec-closing .made-with b,S .sec-closing .made-with strong{color:#F7E1A0}
@media (prefers-reduced-motion:reduce){S .cover-content::after{animation:none}}
@media (min-width:900px) and (min-aspect-ratio:1/1){S .sec-cover{max-width:none}S .cover-inner{max-width:680px;margin:0 auto}}
""")

T['nanhe-kadam-baby-001'] = (dict(
    title='Nanhe Kadam', concept='cream handmade paper and alta footprints: a path of prints on the cover, step-numbered countdown, footprints down the programme',
    typenote='Gloock (titles) + Figtree (text)',
    bg='#FBF4EA', card='#FFFDF9', ink='#4B3B2E', muted='#7C6A5A', title_c='#4B3B2E', accent='#D9485F', accent_ink='#B23149', soft='#EEF3EC',
    display='"Gloock",Georgia,serif', body='"Figtree",system-ui,sans-serif', ui='"Figtree",system-ui,sans-serif', fs='1.04rem',
    inv_bg='radial-gradient(circle,rgba(143,170,140,.25) 0 1.4px,transparent 2px) 0 0/26px 26px,#FBF4EA',
    badge='rgba(75,59,46,.85)', badge_ink='#FBF4EA', card_shadow='0 0 0 1px rgba(143,170,140,.45),0 14px 26px -22px rgba(75,59,46,.5)',
    field='#FFFFFF', field_ink='#4B3B2E', line='rgba(75,59,46,.22)', btn='#D9485F', btn_ink='#FFFFFF', radius='12px'),
r"""
S .eyebrow{color:#6E8F6B}
/* cover: a little path of footprints climbing toward the name */
S .sec-cover{min-height:100svh;padding:clamp(60px,10svh,90px) 0 24px;overflow:hidden;background:radial-gradient(circle,rgba(143,170,140,.28) 0 1.4px,transparent 2px) 0 0/26px 26px,radial-gradient(80% 45% at 50% 100%,#F4E6D6,transparent 70%),#FBF4EA}
S .cover-inner{position:relative;z-index:1;padding:0 26px}
S .cover-content{display:flex;flex-direction:column;align-items:center;gap:3px;padding-bottom:calc(min(30svh,230px) + 6px)}
S .cover-content::after{content:"";position:absolute;left:50%;bottom:0;width:150px;height:min(30svh,230px);transform:translateX(-50%);background:#D9485F;opacity:.88;
  -webkit-mask:url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) 30% 100%/26px 44px no-repeat,url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) 68% 72%/26px 44px no-repeat,url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) 34% 44%/26px 44px no-repeat,url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) 64% 14%/26px 44px no-repeat;
  mask:url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) 30% 100%/26px 44px no-repeat,url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) 68% 72%/26px 44px no-repeat,url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) 34% 44%/26px 44px no-repeat,url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) 64% 14%/26px 44px no-repeat}
S .cover-heading{margin:0;max-width:24ch;font-size:.9rem;color:#7C6A5A;text-wrap:balance}
S .cover-names{margin:6px 0 2px;font-family:var(--serif);--nm:clamp(3rem,14vw,4.6rem);font-size:var(--nm);line-height:1;color:#4B3B2E}
S .cover-sub{margin:0;font-size:.82rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#D9485F}
S .cover-content .orn{display:none}
S .cover-msg{margin:8px 0 0;max-width:28ch;color:#4B3B2E}
S .cover-date{margin:10px 0 0;font-family:var(--serif);font-size:1.2rem;color:#4B3B2E}
S :is(.cover-time,.cover-city){margin:0;font-size:.9rem;color:#7C6A5A}
S .sec-cover .cal-links,S .sec-cover .scroll-cue{display:none}
/* invitation: deckle-edged paper */
S .invite-card{border-radius:3px;-webkit-mask:radial-gradient(4px at 4px 50%,#0000 97%,#000) -4px 0/100% 9px;mask:radial-gradient(4px at 4px 50%,#0000 97%,#000) -4px 0/100% 9px}
S .invite-blessing{font-family:"Tiro Devanagari Hindi",serif;color:#B23149}
S .invite-greeting{font-family:var(--ui-font);font-style:normal;color:#6E8F6B}
/* countdown: four steps, numbered like a growth chart */
S .cd-classic{gap:10px}
S .cd-classic .cd-cell{position:relative;padding:14px 4px 10px;border-radius:12px;background:#fff;box-shadow:0 0 0 1px rgba(143,170,140,.45)}
S .cd-classic .cd-cell:nth-child(1){transform:translateY(18px)}S .cd-classic .cd-cell:nth-child(2){transform:translateY(12px)}S .cd-classic .cd-cell:nth-child(3){transform:translateY(6px)}
S .cd-classic b{color:#D9485F}
/* programme: a footprint marks each moment */
S .ev-mark .rose{display:none}
S .ev-mark::before{content:"";width:16px;height:26px;background:#D9485F;-webkit-mask:url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) center/contain no-repeat;mask:url(/engine/templates/nanhe-kadam-baby-001/assets/foot.svg) center/contain no-repeat}
S .ev:nth-child(2n) .ev-mark::before{transform:scaleX(-1)}
S .ev-list::before{border-left:1.5px dotted #8FAA8C}
/* notes: sage paper */
S .info-item{background:#EEF3EC;box-shadow:none;border-radius:12px}
S .info-ico{background:#fff;color:#B23149}
/* reply: a round alta stamp */
S .rsvp-seal{width:132px;height:132px;border-radius:50%;background:#D9485F;box-shadow:0 0 0 6px #FBF4EA,0 0 0 7px rgba(217,72,95,.5)}
S .rsvp-seal span{color:#fff}
/* closing */
S .sec-closing{max-width:none;background:radial-gradient(circle,rgba(217,72,95,.18) 0 1.6px,transparent 2.2px) 0 0/26px 26px,#F4E6D6}
@media (min-width:900px) and (min-aspect-ratio:1/1){S .sec-cover{max-width:none}S .cover-inner{max-width:680px;margin:0 auto}}
""")


def main():
    for d in D:
        if 'upgrade_batch' in ((ROOT / d['id'] / 'theme.css').read_text() if (ROOT / d['id'] / 'theme.css').exists() else ''): print('kept (upgraded by hand)', d['id']); continue
        (ROOT / d['id'] / 'config.js').write_text(config_js(d))
        pal, sig = T[d['id']]
        S = f'[data-theme="{d["id"]}"]'
        css = base(d['id'], pal).replace('festive_themes.py', 'ritual_designs.py') + sig.replace('S ', S + ' ').replace('S{', S + '{')
        (ROOT / d['id'] / 'theme.css').write_text(css)
        print(d['id'], len(css))


if __name__ == '__main__':
    main()
