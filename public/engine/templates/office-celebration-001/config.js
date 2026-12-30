import { design } from '../../kit.js';
// Office celebration at a small shipping company: parcel number ten thousand, still in its bubble wrap. The guest pops the bubbles and the wrap comes away (own.js). For any reason to stop work
// for an hour. Artwork: lit pieces made by scripts/art/lit/office.py. Demo date: Friday 16 April 2027 (free choice; a company milestone, not an observance).
export const config = design({
  id: 'office-celebration-001', name: 'Print the Party', occasion: 'corporate', for: ['office-celebration'], titleSuffix: 'Office celebration invitation',
  words: { name: 'Celebration or company name', sub: 'Line below (what we celebrate)', date: 'Date', time: 'Start time' },
  card: { opens: 'Pop the bubble wrap', style: 'Playful', palette: 'pastel',
    summary: 'An office celebration invitation: a parcel still in its bubble wrap. Your guest pops the bubbles, nobody can stop at one, and the wrap comes away.',
    features: ['Bubble wrap to pop', 'Parcels full of cake', 'Letter in a string-tied envelope', 'Days on sticky notes', 'A scanner for every item', 'Photos on the notice board', 'A paper plane down the corridor', 'Large keys for your notes', 'A punch card with the guest’s name', 'A laptop to close'] },
  fonts: ['Lilita One', 'Outfit:wght@400;500;600;700'],
  palette: { sky: '#BFE6FB', peach: '#FFC7A3', plum: '#5B2A86', coral: '#FF6F59', mint: '#4CC9A7' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Handle with care', sayKick: 'Now open', prompt: 'Pop every bubble', label: 'Invitation to an office celebration' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Cake in', events: 'Agenda, for once a good one', venue: 'Follow the streamers', info: 'Reply all', rsvp: 'Shall we print one for you?' },
  demo: {
    cover: { partnerA: 'Order No. 10,000', subtitle: 'went out this morning. We are having cake.', heading: 'Office celebration', message: 'Six years ago the first parcel was packed on a dining table. Close your laptop at four and come to the big desk.', date: '2027-04-16', time: '16:00', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '', greeting: 'Hello everyone', hosts: 'Mehr, Tanishq and Shweta, Gulmohar Post (demo)', request: 'invite the whole office to stop work for two hours and celebrate', message: 'Packing team, night shift and new joiners too. If your name is on the attendance sheet, there is a cupcake for you.' },
    events: [['Laptops closed', '16:00', '16:15', 'The bell at the packing table will tell you.'], ['Cake and thank-yous', '16:15', '17:00', 'The packer of parcel number one cuts the cake.', 'One bright thing, any colour'], ['Pyaaz kachori and paper planes', '17:00', '18:00', 'Hot kachoris, masala chai and a paper plane contest down the corridor.']],
    venue: ['Second floor, Gulmohar Post (demo)', 'Malviya Nagar, Jaipur, Rajasthan', 'Take the stairs by the notice board (demo)'],
    info: [['food', 'Eggless cake', 'All the cakes are eggless.'], ['contact', 'Phones covered', 'Customer calls are taken in turns.'], ['kids', 'Little ones', 'Children may come from half past four.'], ['transport', 'Home on time', 'The office van leaves at 6:15.']],
    rsvp: 'We need a cupcake count by Tuesday.', deadline: '2027-04-13', closing: ['Thank you, all of you', 'Ten thousand parcels, and somebody here touched every one of them.', 'Mehr, Tanishq and Shweta']
  }
});
config.demo.gallery = { show: true, title: 'On the notice board', items: [{ photo: 'asset:mehr', caption: 'Mehr, who packed number one' }, { photo: 'asset:tanishq', caption: 'Tanishq, who lost number seven' }] };
config.assets = {
  mehr: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  tanishq: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
