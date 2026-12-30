// The look this design had until 2026-12-30T11:09:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Choroonu, the Kerala first rice. One touch lights the nilavilakku; the vilakkumadam (the lattice of tiny lamps round the shrine)
// lights row by row, and rice arcs from the uruli on to the banana leaf.
// Art: scripts/art/d_first_rice.py. No fixed calendar day: the demo uses Saturday 8 May 2027 (Medam, waxing moon, Rohini star; a plain demo day, not a listed muhurtham)
// for a baby in her sixth month. Families confirm the muhurtham and the temple slot. The temple in the demo is not a real one.
export const config = design({
  id: 'first-rice-001', name: 'Choroonu Lamp', occasion: 'baby-shower', for: ['first-rice'], titleSuffix: 'First Rice Ceremony invitation',
  words: { name: 'Baby’s name', sub: 'Line below (e.g. choroonu, first rice)', date: 'Ceremony date', time: 'Muhurtham time' },
  card: { opens: 'Tip the rice into the para', style: 'Traditional', palette: 'royal',
    summary: 'A Kerala choroonu invitation: a brass-bound para stands empty. Your guest tips the winnowing fan, rice runs down until it heaps over the rim, and the coconut flower opens on top.',
    features: ['A para to fill with rice', 'A coconut flower to shake', 'Letter on palm leaf', 'Days inside a split coconut', 'An elephant for every hour', 'Photos a young leaf uncurls from', 'The red bus through the paddy', 'Pappadams to snap', 'A counter slip with the guest’s name', 'One grain that grows'] },
  fonts: ['Baloo Chettan 2:wght@500;600;700', 'Manjari:wght@400;700'],
  palette: { mundu: '#F6F3E4', leaf: '#1D6B3C', forest: '#0E3A25', zari: '#C9992C', ink: '#16301F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  opening: { kickerHi: 'ചോറൂണ്', kickerLang: 'ml', kicker: 'The house is full first', sayKick: 'Bless the first rice of', prompt: 'Tip the rice in', label: 'Invitation: First Rice Ceremony' },
  blessingLang: 'ml',
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The first bite in', events: 'The morning', venue: 'Temple and lunch', info: 'Please note', rsvp: 'Will you come and bless her?' },
  demo: {
    cover: { partnerA: 'Nila', subtitle: 'Choroonu · first rice ceremony', heading: 'Rice, ghee and a doubtful face', message: 'Our little girl has watched us eat for months. Now it is her turn.', date: '2027-05-08', time: '08:30', city: 'Thrissur, Kerala' },
    invite: { blessing: 'സ്നേഹപൂർവ്വം ക്ഷണിക്കുന്നു', greeting: 'Dear family and friends', hosts: 'Athira & Vishnu Menon', request: 'invite you to the choroonu of their daughter', message: 'She will sit on her grandfather’s lap and taste rice from a banana leaf. Please come and bless her.' },
    events: [['Meet at the temple', '08:00', '08:25', 'Gather at the east entrance. Please leave footwear and phones at the counter.', 'Mundu, saree or set mundu'], ['Choroonu', '08:30', '09:00', 'Prayers first, then a little rice with ghee and payasam from the elders.'], ['Sadya', '11:30', '13:30', 'A vegetarian sadya on the leaf with two payasams, at the hall next door.']],
    venue: { show: true, title: 'Temple and lunch', showMap: true, note: 'The addresses shown here are illustrative.', locations: [{ label: 'Temple', name: 'Sree Krishna Temple', address: 'Ollur, Thrissur, Kerala', landmark: 'East entrance', mapsUrl: '' }, { label: 'Sadya', name: 'Nandanam Hall', address: 'Temple Road, Ollur, Thrissur, Kerala', landmark: 'Beside the temple tank', mapsUrl: '' }] },
    info: [['dress', 'Temple dress', 'Men: mundu, no shirt inside. Women: saree, set mundu or churidar.'], ['clock', 'Be early', 'The temple gives each family a short slot.'], ['camera', 'Photos', 'Not inside the temple. We will take many at the hall.'], ['info', 'New to this?', 'Choroonu is a baby’s first rice, usually in the sixth month.']],
    rsvp: 'Tell us how many leaves to lay for the sadya.', deadline: '2027-05-02', closing: ['Come with your blessings', 'One grain at a time, she will grow.', 'Athira, Vishnu & Nila']
  }
});
config.demo.gallery = { show: true, title: 'Before the first bite', items: [{ photo: 'asset:mother', caption: 'Amma and me' }, { photo: 'asset:elder', caption: 'Whose lap? They are still deciding' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }
};
export default config;
