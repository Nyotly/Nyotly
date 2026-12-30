import { design } from '../../kit.js';
// Akhand Ramayan Path: the Ramcharitmanas read aloud for 24 hours without a break. The picture is a page of an old red and black
// manuscript: the guest runs a finger under one chaupai (Balkand, "mangal bhavan amangal haari") and the letters turn vermilion
// (own.js). The wheel of 24 hours holds the days; the lamp beside the book burns from the first moment to the last.
// Art: scripts/art/d_akhand_ramayan_path.py and puja_pieces.py. Demo: noon on Wednesday 14 April to noon on Ram Navami, Thursday 15 April 2027
// (Ram Navami: drikpanchang.com, publicholidays.in).
export const config = design({
  id: 'akhand-ramayan-path-001', name: 'Twenty-Four Hours', occasion: 'puja', for: ['akhand-ramayan-path'], titleSuffix: 'Akhand Ramayan Path invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Akhand Ramayan Path)', date: 'Date the path begins', time: 'Time the path begins' },
  card: { opens: 'Read one line with your finger', style: 'Traditional', palette: 'royal',
    summary: 'An Akhand Ramayan Path invitation: your guest runs a finger under an old chaupai of the Manas, and each letter turns from pale ink to vermilion. One line, and the path has begun.',
    features: ['A chaupai the guest reads', 'Seven kands to turn', 'Letter on a manuscript page', 'Days in the wheel of 24 hours', 'Programme on loose leaves', 'Photos in painted frames', 'A lantern through the dark lanes', 'Guest’s hour in the register', 'Tulsi for the book'] },
  fonts: ['Eczar:wght@500;600;700', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { straw: '#EED9A6', vermilion: '#A8261A', ink: '#1E1410', ochre: '#D98B22', night: '#22305E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: '॥ श्री गणेशाय नमः ॥', kicker: 'One day, one night, one book', sayKick: 'Akhand Ramayan Path', prompt: 'Run your finger under the line', label: 'Invitation: Akhand Ramayan Path' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the first doha', events: 'From noon to noon', venue: 'Where we read', info: 'Kindly note', rsvp: 'Will you read with us?' },
  demo: {
    cover: { partnerA: 'The Dwivedi Family', subtitle: 'invites you to the Akhand Path', heading: 'जय श्री राम', message: 'From noon on Wednesday to noon on Ram Navami, the Manas will be read in our home without a pause.', date: '2027-04-14', time: '12:00', city: 'Prayagraj, Uttar Pradesh' },
    invite: { blessing: '॥ श्री सीतारामाभ्यां नमः ॥', greeting: 'Dear family, neighbours & mandali', hosts: 'Smt. Shakuntala & Shri Rameshwar Dwivedi (demo)', request: 'invite you to the Akhand Path of Shri Ramcharitmanas', message: 'Come at any hour, even at three in the night. Read one doha or ten pages. There is always tea for the reader and a place beside them.' },
    events: [['Kalash sthapana & sankalp', '10:30', '11:45', 'Ganesh puja, the lamp is lit and the Manas is placed on the chowki.'], ['The path begins', '12:00', '', 'Balkand first. Readers change every hour, the voice never stops.'], ['Night reading', '22:00', '04:00', 'The mandali sits with dholak and manjira. Blankets and tea are ready.'], ['Completion, havan & aarti', '12:00', '13:30', 'The last lines of Uttarkand, then the Ram Janm aarti.', '', '2027-04-15'], ['Bhandara', '13:30', '16:00', 'Puri, kaddu, chana, kheer and panjiri for everyone.', '', '2027-04-15']],
    venue: ['Dwivedi Niwas (demo)', 'Daraganj, Prayagraj, Uttar Pradesh', 'Second lane from the Ganga ghat (demo)'],
    info: [['info', 'Your reading hour', 'Write the hour you like in your reply.'], ['gift', 'Your own Manas', 'Bring your copy if you have one. We have twelve.'], ['food', 'Food', 'Satvik, no onion or garlic, day and night.'], ['stay', 'Rest', 'Two rooms upstairs for elders and children.']],
    rsvp: 'Tell us when you will come, and the hour you would like to read.', deadline: '2027-04-10', closing: ['सियावर रामचन्द्र की जय', 'May the sound of these words stay in your home long after the last page.', 'The Dwivedi family']
  }
});
config.demo.gallery = { show: true, title: 'From the last path', items: [{ photo: 'asset:elder', caption: 'Dadi read the first doha' }, { photo: 'asset:photo', caption: 'At six in the morning' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
