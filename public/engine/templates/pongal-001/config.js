import { design } from '../../kit.js';
// Pongal: the guest pours the milk. It climbs in the clay pot and boils over while the sun comes up between the sugarcanes (own.js; the former look is in was/): the moment when everyone calls "Pongalo Pongal!". Fresh turmeric is tied to the pot's neck.
// Art: scripts/art/d_pongal.py, puja_pieces.py. Thai Pongal 2027: Friday 15 January in India (Drik Panchang: Sankranti at 9:14 pm on 14 January;
// AstroSage agrees). Some civil lists and countries west of India keep 14 January. Bhogi 14, Mattu Pongal 16, Kaanum Pongal 17 January.
export const config = design({
  id: 'pongal-001', name: 'Pongi Varum Paal', occasion: 'festivals', for: ['pongal'], titleSuffix: 'Pongal invitation',
  words: { name: 'Family or village name', sub: 'Line below (e.g. invites you to our Pongal)', date: 'Pongal date', time: 'Time the pot is lit' },
  card: { opens: 'Pour the milk till it boils over', style: 'Traditional', palette: 'festive',
    summary: 'Guests pour the milk into a new clay pot and it boils over as everyone calls Pongalo Pongal. The page has a kolam that draws itself, a daily calendar to tear, a cow in her Mattu Pongal paint and lunch on a banana leaf.',
    features: ['Milk to pour, and a pot that boils over', 'A kolam that draws itself', 'A daily calendar to tear', 'A cow whose bell you ring', 'Athangudi tiles that turn into photographs', 'An egret over the paddy', 'Notes served on a banana leaf', 'A pot that grows with the family', 'Sugarcane that opens the way', 'Venue with Google Maps', 'RSVP with guest count'] },
  fonts: ['Arima:wght@600;700', 'Catamaran:wght@400;500;600;700'],
  palette: { paddy: '#F1F6DC', brick: '#9A3412', turmeric: '#FFC02E', cane: '#7A2546', leaf: '#2F6B2B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T12:24:00Z',
  live: true,
  opening: { kickerHi: 'பொங்கலோ பொங்கல்', kickerLang: 'ta', kicker: 'The milk is about to rise', sayKick: 'Pongalo Pongal! Come to', prompt: 'Press to pour the milk', label: 'Invitation: Pongal' },
  music: { mood: 'festive' },
  titles: { countdown: 'The pot is lit in', events: 'Two days at home', venue: 'Come to our veedu', info: 'Good to know', rsvp: 'Shall we cook for you too?' },
  demo: {
    cover: { partnerA: 'The Ponnusamy Family', subtitle: 'invites you to our Pongal', heading: 'Thai Pongal in the village', message: 'New rice, new pot, fresh sugarcane. Be here before the milk boils over.', date: '2027-01-15', time: '07:00', city: 'Karaikudi, Tamil Nadu' },
    invite: { blessing: 'இனிய பொங்கல் நல்வாழ்த்துகள்', greeting: 'Vanakkam', hosts: 'Meenakshi & Ponnusamy (demo)', request: 'invite you, with your children, to keep Pongal with', message: 'We cook the first rice of the harvest in the front yard and offer it to the sun. Then we eat, all together.' },
    events: [['Kolam', '05:30', '06:45', 'We draw the big kolam before sunrise. Extra hands are welcome.'], ['Surya Pongal', '07:00', '08:30', 'The pot goes on the fire. When it boils over, call out as loudly as you can.', 'Veshti, pavadai or saree'], ['Lunch on banana leaves', '12:30', '14:30', 'Sakkarai pongal, ven pongal, sambar, vadai and seven-vegetable kootu.'], ['Mattu Pongal', '08:00', '11:00', 'We bathe the cows, paint their horns and thank them.', '', '2027-01-16']],
    venue: ['Ponnusamy Veedu (demo)', 'Kanadukathan Road, near Karaikudi, Tamil Nadu', 'Opposite the village oorani (demo)'],
    info: [['food', 'Food', 'Everything is vegetarian, cooked at home.'], ['kids', 'Children', 'Uriyadi and sugarcane for all of them.'], ['stay', 'Overnight', 'We have mats and rooms. Tell us early.'], ['transport', 'By train', 'Karaikudi Junction. We can send a car.']],
    rsvp: 'Tell us how many are coming, so that we choose the right size of pot.', deadline: '2027-01-11', closing: ['Pongalo Pongal!', 'Thai pirandhaal vazhi pirakkum. When Thai is born, a way opens.', 'The Ponnusamy Family']
  }, blessingLang: 'ta'
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'From our front yard', items: [{ photo: 'asset:elders', caption: 'Appa and Amma, who choose the pot' }, { photo: 'asset:blessing', caption: 'A blessing first, then sugarcane' }, { photo: 'asset:kids', caption: 'The loudest callers in Karaikudi' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  elders: { src: `${LIB}06-seniors/couple-grandparents-a.webp`, alt: 'A sample photograph of grandparents' },
  blessing: { src: `${LIB}30-indian-traditions/blessing-grandparents.webp`, alt: 'A sample photograph of grandparents blessing a girl' },
  kids: { src: `${LIB}32-family-moments/family-siblings-hug.webp`, alt: 'A sample photograph of a brother and sister' }
};
export default config;
