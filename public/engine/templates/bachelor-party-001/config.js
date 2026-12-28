import { design } from '../../kit.js';
// Bachelor party: a weekend road trip to Jaisalmer. The guest clips the seat belt in and the road runs behind the whole page (own.js, road.js). Belts on, sober drivers, daylight driving.
// Demo dates: Friday 5 to Sunday 7 February 2027, cool desert weather and before Ramzan begins (a bachelor trip has no fixed calendar date).
export const config = design({
  id: 'bachelor-party-001', name: 'Desert Highway', occasion: 'engagement', for: ['bachelor-party'], titleSuffix: 'Bachelor party invitation',
  words: { name: 'Groom’s first name', sub: 'Line below the name', date: 'Trip start date', time: 'Start time' },
  card: { opens: 'Clip in the seat belt', style: 'Playful', palette: 'festive',
    summary: 'A road trip bachelor party invitation: guests clip in the seat belt, hold the pedal and drive from first light to a camp fire under the stars.',
    features: ['A seat belt that starts the engine', 'Hold the pedal to drive', 'Morning turns to night as you scroll', 'The plan on highway signs', 'Photographs in the rear-view mirror', 'Notes on a radio you tune', 'An odometer that counts down', 'A sat-nav for the way there', 'A seat in the jeep for every yes', 'Upbeat music'] },
  fonts: ['Bowlby One', 'Overpass:wght@600;700;800;900'],
  palette: { sand: '#FFF4E0', sign: '#0B6B45', tangerine: '#FF8E46', rust: '#C2401F', night: '#2A1720' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Buckle up, boys', prompt: 'Clip in the seat belt', label: 'Invitation: a bachelor road trip' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'events', 'couple', 'countdown', 'gallery', 'info', 'story', 'venue', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Engine starts in', events: 'The road plan', venue: 'Where we meet', info: 'Before we leave', rsvp: 'Are you in the car?', closing: 'Keep the aux ready' },
  demo: {
    cover: { partnerA: 'Dhruv', subtitle: 'gets one last road trip before the wedding', heading: 'Jodhpur to Jaisalmer, two jeeps', message: 'Three days of desert, dhabas and very loud singing. He knows the dates. He does not know the plan.', date: '2027-02-05', time: '07:30', city: 'Jodhpur, Rajasthan' },
    invite: { greeting: 'To the usual gang', hosts: 'Samar, Imran & Joel, who are driving', request: 'are taking a passenger, and it is', message: 'We have shared a hostel room, a cricket kit and one good shirt with this man. Come and help us return him well fed and on time.' },
    events: { show: true, title: 'The road plan', layout: 'spotlight', timer: 'none', items: [
      ['Tea & roll out', '2027-02-05', '07:30', '17:30', 'Clock Tower, Jodhpur', 'Kachori at the clock tower, then west on the desert highway. Lunch at the neon dhaba, in camp before sunset.', 'Comfortable, with a cap'],
      ['Dunes at Sam', '2027-02-06', '15:30', '21:30', 'Our camp near Sam', 'Jeep safari with a trained local driver, sunset, Manganiyar folk music and a bonfire dinner.', ''],
      ['Fort breakfast & home', '2027-02-07', '08:30', '18:00', 'Jaisalmer Fort', 'One slow walk through the golden fort, then the drive home in daylight.', '']
    ].map(([name, date, start, end, venue, description, dressCode]) => ({ name, date, start, end, venue, description, style: 'classic', tone: 'auto', dressCode })) },
    venue: ['Clock Tower parking', 'Sardar Market, Jodhpur, Rajasthan', 'Look for two orange jeeps'],
    info: [['transport', 'Driving', 'Three rested, sober drivers take turns, by daylight only. Seatbelts on, always.'], ['essentials', 'Pack', 'One small bag, sunscreen, a warm jacket for desert nights.'], ['stay', 'Stay', 'Two nights in a tented camp. Four to a tent, choose wisely.'], ['info', 'Cost', 'We split it equally. Samar has the sheet.']],
    rsvp: 'There are ten seats, each with a seatbelt. Tell us by the 20th so we can book the camp.', deadline: '2027-01-20', closing: ['Keep the aux ready', 'No speeches, no matching T-shirts. Only the road and the right people.', 'Samar, Imran & Joel']
  }
});
Object.assign(config.demo, {
  couple: { show: true, title: 'The passenger', nameA: 'Dhruv', bioA: 'Not allowed to drive, pay or choose the music.', nicknameA: 'Captain', hobbiesA: 'Falling asleep before the first toll' },
  gallery: { show: true, title: 'Behind us now', items: [{ photo: 'asset:photo-dawn', caption: 'Scouting trip, ten past six' }, { photo: 'asset:photo-dusk', caption: 'Forty minutes from camp' }, { photo: 'asset:photo-stars', caption: 'Nobody checked a phone' }] },
  faq: { title: 'Before you ask', search: false, items: [{ category: '', q: 'Do I have to drink?', a: 'No. Half of us do not. There is lassi, and there is Joel’s ginger soda.' }, { category: '', q: 'Can I come for one night?', a: 'Yes. The train back from Jaisalmer leaves in the evening.' }] },
  contacts: { show: true, title: 'Call the front seat', items: [{ name: 'Samar', role: 'Camp and seats', phone: '+91 98765 43210' }] }
});
config.assets = { 'photo-dawn': { alt: 'An empty desert highway at first light', w: 1200, h: 750 }, 'photo-dusk': { alt: 'The desert highway at sunset', w: 1200, h: 750 }, 'photo-stars': { alt: 'The desert highway under stars', w: 1200, h: 750 } };
export default config;
