// The look this design had until 2026-12-30T10:01:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Annaprashan as a Bengali mukhe bhaat. The red oxide floor of an old Bengal house: the guest touches the four things of the tray
// game (book, pen, soil, silver coin) and a white alpona blooms under each; then the silver spoon lifts the first payesh.
// Art: scripts/art/d_annaprashan.py. No fixed calendar day: the demo uses Sunday 18 April 2027 (Baisakh, waxing moon,
// Uttara Phalguni star; a plain demo day, not a listed muhurat), when the baby is six months old. Families confirm the lagna with their purohit.
export const config = design({
  id: 'annaprashan-001', name: 'Lal Alpona', occasion: 'baby-shower', for: ['annaprashan'], titleSuffix: 'Annaprashan invitation',
  words: { name: 'Baby’s name', sub: 'Line below (e.g. mukhe bhaat, first rice)', date: 'Annaprashan date', time: 'Muhurat time' },
  card: { opens: 'Bring the first spoon up', style: 'Traditional', palette: 'festive',
    summary: 'A Bengali annaprashan invitation: a very small person in a pith crown waits. Your guest brings up a silver spoon of payesh, two eyes follow it, and the mouth opens.',
    features: ['A first spoon the guest gives', 'The tray game, played again and again', 'Letter with a border that draws itself', 'Days in a silver bowl to stir', 'A rohu to tickle for every hour', 'Photos inside pith flowers', 'A cat that knows the way', 'Sandesh under wooden moulds', 'Mishti doi with the guest’s name', 'One more spoon, and one more'] },
  fonts: ['Atma:wght@400;500;600;700', 'Hind Siliguri:wght@400;600;700'],
  palette: { alta: '#B5121B', shola: '#FBFAF8', silver: '#C6CCD5', slate: '#4C525C', ink: '#2A1416' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  opening: { kickerHi: 'মুখে ভাত', kickerLang: 'bn', kicker: 'Very hungry, and very ready', sayKick: 'Come and bless', prompt: 'Bring the spoon up', label: 'Invitation: Annaprashan' },
  blessingLang: 'bn',
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'First payesh in', events: 'The day', venue: 'Our home', info: 'Good to know', rsvp: 'Will you eat with us?' },
  demo: {
    cover: { partnerA: 'Arko', subtitle: 'Annaprashan · mukhe bhaat', heading: 'His first rice', message: 'Six months old, two teeth, and very ready for payesh.', date: '2027-04-18', time: '10:15', city: 'Chandannagar, West Bengal' },
    invite: { blessing: 'শুভ অন্নপ্রাশন', greeting: 'Dear family and friends', hosts: 'Moumita & Sayantan Dutta', request: 'invite you to the annaprashan of their son', message: 'His mama will feed him the first spoon of payesh. Then we all wait to see what he picks from the tray.' },
    events: [['Puja and first payesh', '10:15', '11:15', 'Arko wears his little topor. Mama feeds him first, then the grandparents.', 'Saree, dhuti or panjabi'], ['The tray game', '11:30', '12:00', 'Book, pen, soil or silver coin: guess what he will reach for. Mama stays beside him.'], ['Dupurer bhoj', '12:30', '15:00', 'Luchi, shukto, bhetki paturi, kosha mangsho, chutney and mishti doi. A full vegetarian meal too.']],
    venue: ['Dutta Bari', 'Bagbazar, Chandannagar, West Bengal', 'Near the riverside Strand'],
    info: [['gift', 'Blessings', 'Dhan and durba are kept ready for the elders to bless him.'], ['camera', 'Photos', 'Please keep the flash off while he eats.'], ['transport', 'By train', 'Chandannagar station is ten minutes away by toto.'], ['kids', 'Little guests', 'A shaded play corner is open all day.']],
    rsvp: 'Tell us how many of you will join the bhoj.', deadline: '2027-04-12', closing: ['Come hungry', 'One small spoon for him, a full plate for you.', 'The Dutta family']
  }
});
config.demo.gallery = { show: true, title: 'Before the first bite', items: [{ photo: 'asset:mother', caption: 'Ma, and someone very interested' }, { photo: 'asset:elder', caption: 'Dadu and Dida, bowls ready' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }
};
export default config;
