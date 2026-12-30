// The look this design had until 2026-12-30T10:01:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Mundan (chudakarana) at a Ganga ghat. The guest draws a haldi-yellow cloth off a brass thali; the first curl, tied with mauli on a
// peepal leaf, floats out on the river, the sun comes up and the temple bell swings.
// Art: scripts/art/d_mundan.py. No fixed calendar day: the demo uses Wednesday 12 May 2027 (Vaishakh Shukla Saptami, Pushya
// star; also Ganga Saptami, so the ghats are busy) for a boy in his third year. Families confirm the muhurat with their pandit.
export const config = design({
  id: 'mundan-001', name: 'Pehli Lat', occasion: 'baby-shower', for: ['mundan'], titleSuffix: 'Mundan ceremony invitation',
  words: { name: 'Child’s name', sub: 'Line below (e.g. mundan sanskar)', date: 'Mundan date', time: 'Muhurat time' },
  card: { opens: 'Stroke the curls away', style: 'Traditional', palette: 'light',
    summary: 'A mundan invitation by the Ganga: a very small head, seen from behind. Your guest strokes it and the curls let go one by one into a yellow cloth, until the sun is up.',
    features: ['Curls that come away under a finger', 'Caps to try on a very small head', 'Letter tied in a yellow cloth', 'Days on a leaf in the river', 'A ghat umbrella for every hour', 'Photos through a coin telescope', 'A ropeway to the ghat', 'Monkeys who have your things', 'A sun cap with the guest’s name', 'Hair that grows back when watered'] },
  fonts: ['Yatra One', 'Hind:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { mist: '#EAF5F6', river: '#125A75', haldi: '#F2B01E', mauli: '#B8261F', ink: '#12323F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  opening: { kickerHi: 'मुंडन संस्कार', kicker: 'Two years of curls', sayKick: 'Come and bless', prompt: 'Stroke the curls away', label: 'Invitation: Mundan ceremony' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'His last few days of curls', events: 'By the river', venue: 'Meet us at the ghat', info: 'For your journey', rsvp: 'Will you be with us?' },
  demo: {
    cover: { partnerA: 'Rudransh', subtitle: 'Mundan sanskar', heading: 'A small head, a big day', message: 'Two years of curls, one brave little boy. Please come and bless him by the Ganga.', date: '2027-05-12', time: '08:15', city: 'Haridwar, Uttarakhand' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family and friends', hosts: 'Pooja & Deepak Rawat', request: 'invite you to the mundan of their son', message: 'With the blessings of his dada, dadi, nana and nani, Rudransh will give his first hair to Ganga ji.' },
    events: [['Puja and mundan', '08:15', '09:30', 'Ganesh puja first. His bua will hold the cloth for the curls.', 'Light cotton, yellow if you like'], ['Ganga snan and haldi', '09:30', '10:15', 'A gentle wash, then cool haldi and chandan on his head.'], ['Lunch together', '12:00', '14:00', 'Poori, aloo, kaddu, boondi raita and kheer. No onion or garlic.']],
    venue: ['Family ghat, Kankhal', 'Kankhal, Haridwar, Uttarakhand', 'Beside the old peepal tree'],
    info: [['stay', 'Rooms', 'We have kept rooms at a dharamshala nearby for the night of 11 May.'], ['transport', 'Getting there', 'E-rickshaws run from Haridwar Junction to Kankhal. It is Ganga Saptami, so the roads will be busy. Start early.'], ['essentials', 'Please bring', 'A cap, a towel and slippers that can get wet.'], ['kids', 'Near the water', 'Hold children’s hands on the steps. The river is fast.']],
    rsvp: 'Tell us your train or car timing in the message.', deadline: '2027-05-03', closing: ['See you by the river', 'The hair will grow back. The blessings will stay.', 'The Rawat family']
  }
});
config.demo.gallery = { show: true, title: 'While there was still hair', items: [{ photo: 'asset:mother', caption: 'Ma, who is not crying' }, { photo: 'asset:elder', caption: 'Dadi, who is' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }
};
export default config;
