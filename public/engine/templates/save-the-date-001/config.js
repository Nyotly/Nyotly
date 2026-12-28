import { design } from '../../kit.js';
// Save the date: a travel poster of the Shimla hills in four inks that the guest prints by hand (own.js; art: scripts/art/riso2d). The printed date is
// live text: the "Date in figures" field (cover.subtitle); it must be changed together with the calendar date. Kept short on purpose: no programme and
// no venue card yet, but both have a place if they are added. Demo date: Sunday 12 December 2027.
export const config = design({
  id: 'save-the-date-001', name: 'Hill Station Stamp', occasion: 'engagement', for: ['save-the-date'], titleSuffix: 'Save the date',
  words: { name: 'First name', sub: 'Date the stamp prints, like 12.12.27 (if you change the wedding date, change this too)', date: 'Wedding date (also change the stamp date above)', time: 'Start time (can change later)' },
  card: { opens: 'Print the poster yourself', style: 'Modern', palette: 'festive',
    summary: 'A save-the-date as a travel poster: guests pull the ink down three times to print it, and a little hill train climbs the page as they scroll.',
    features: ['Screen-print opening', 'Original four-ink poster', 'A hill train that moves as you scroll', 'Circle the day in red pencil', 'A ticket to punch', 'Early notes as postage stamps', 'Quick yes, no or maybe on a postcard', 'Add to calendar'] },
  fonts: ['Josefin Sans:wght@400;600;700', 'Karla:wght@400;500;700'],
  palette: { cream: '#FBEFD6', brick: '#BF4A2D', teal: '#1F6A6B', pine: '#0F4347', apricot: '#F0B67A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Pull the ink down', prompt: 'Drag from top to bottom', label: 'Save the date' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'info', 'events', 'gallery', 'couple', 'story', 'venue', 'stay', 'family', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Until we climb the hill', info: 'Plan ahead', rsvp: 'Can you keep it free?', closing: 'Invitation to follow' },
  demo: {
    cover: { partnerA: 'Ahana', partnerB: 'Rohan', subtitle: '12.12.27', heading: 'Save the date', message: 'We are getting married in the hills.', date: '2027-12-12', time: '16:00', city: 'Shimla, Himachal Pradesh' },
    info: [['transport', 'Trains', 'The Kalka to Shimla hill train fills early. Book as soon as dates open.'], ['stay', 'Rooms', 'We are holding rooms from 10 to 13 December.'], ['weather', 'Weather', 'Cold and clear, perhaps snow. Pack your best coat.']],
    rsvp: 'No promises yet. A yes, no or maybe helps us hold enough rooms.', deadline: '2027-08-31', closing: ['Invitation to follow', 'The full plan comes in September. For now, just circle the day.', 'Ahana & Rohan']
  }
});
export default config;
