import { celebrationSchema } from '../../library/celebration.js';
// Template: Pushpanjali (pushpanjali-puja-001) — ritual collection, Dec 2026.
// The guest threads a garland and it settles on a brass kalash. Below, everything is done with flowers: floated in a bowl of water, weighed on
// a flower seller's scales, plucked, planted, strung (own.js). Artwork: original NYOTLY drawings, in own.js.

export const config = {
  id: 'pushpanjali-puja-001',
  name: "Pushpanjali",
  occasion: 'puja',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'puja', titleSuffix: "Puja invitation",

  catalogue: {
    opening: 'petals', palette: 'jewel', style: "Traditional",
    cover: '/img/designs/pushpanjali',
    summary: "Guests thread a garland with a finger and it settles on a brass kalash. Then flowers are floated in a wide brass bowl, weighed on the flower seller’s scales and strung into one more garland at the end.",
    formats: ['Invitation website'],
    features: ["A garland guests thread by hand", "Flowers to float in a brass urli", "Letter in a bed of flowers", "Days in the heart of a sunflower", "The puja on a flower seller’s scales", "Photos inside a lotus", "A bee that finds the way", "Notes in seed packets", "Guest’s name in a ring of jasmine", "One last garland to string"],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/pushpanjali-puja-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Marcellus&family=Mukta:wght@400;500;600&family=Tiro+Devanagari+Hindi&display=swap'
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T09:00:00Z', first: '2026-12-25T21:08:00Z',
  live: true,
  opening: { type: 'own', kickerHi: '॥ श्री गणेशाय नमः ॥', sayKick: 'You are invited to', prompt: 'Draw the needle through the flowers', label: 'Invitation: thread a garland for the kalash' },
  music: { mood: 'devotional', volume: .32, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: {"countdown": "The puja begins in", "events": "The puja", "venue": "Where", "info": "Kindly note", "rsvp": "RSVP"},
  assets: { flowers: { src: '/assets/nyotly-birthday/32-family-moments/family-flowers-girl.webp', alt: 'A sample photograph of a child with flowers' }, mother: { src: '/assets/nyotly-birthday/32-family-moments/family-mother-hug.webp', alt: 'A sample photograph of a mother and child' } },

  schema: celebrationSchema({
    cover: { nameLabel: "Puja (e.g. Satyanarayan Katha)", subtitleLabel: "Line below (e.g. at the home of Vikas & Sunita)", dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: {"cover.heading": "With the blessings of the Lord", "countdown.title": "Until the katha", "events.title": "Order of the puja", "events.layout": "spotlight", "events.timer": "none", "venue.title": "Venue", "info.title": "Kindly note", "rsvp.title": "Will you join us?", "closing.title": "॥ शुभम् भवतु ॥", "invite.blessing": "॥ श्री गणेशाय नमः ॥"} }),

  demo: {
  "cover": {
    "partnerA": "Satyanarayan Katha",
    "partnerB": "",
    "subtitle": "at the home of Vikas & Sunita",
    "heading": "With the blessings of the Lord",
    "message": "Join us for the katha, aarti and prasad.",
    "date": "2027-01-31",
    "time": "10:00",
    "city": "Varanasi, Uttar Pradesh"
  },
  "invite": {
    "show": true,
    "blessing": "॥ श्री गणेशाय नमः ॥",
    "greeting": "Dear family & friends",
    "hosts": "Vikas & Sunita (demo)",
    "request": "humbly invite you to the Satyanarayan Katha at their home",
    "message": "Your presence is the greatest blessing."
  },
  "countdown": {
    "show": true,
    "title": "Until the katha",
    "style": "classic"
  },
  "events": {
    "show": true,
    "title": "Order of the puja",
    "layout": "spotlight",
    "timer": "none",
    "items": [
      {
        "name": "Ganesh Vandana & Kalash Sthapana",
        "date": "2027-01-31",
        "start": "10:00",
        "end": "",
        "venue": "The puja room (demo)",
        "description": "The kalash is set up and the puja begins.",
        "style": "classic",
        "tone": "auto",
        "dressCode": "Traditional"
      },
      {
        "name": "Satyanarayan Katha",
        "date": "2027-01-31",
        "start": "10:45",
        "end": "",
        "venue": "The puja room (demo)",
        "description": "Five chapters of the katha, read by Pandit ji.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      },
      {
        "name": "Aarti & Prasad",
        "date": "2027-01-31",
        "start": "12:30",
        "end": "14:00",
        "venue": "The courtyard (demo)",
        "description": "Aarti together, then prasad and lunch.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      }
    ]
  },
  "venue": {
    "show": true,
    "title": "Venue",
    "showMap": true,
    "locations": [
      {
        "label": "Home",
        "name": "Our home (demo)",
        "address": "Sigra, Varanasi, Uttar Pradesh",
        "landmark": "",
        "mapsUrl": ""
      }
    ],
    "parking": "",
    "note": "The venue in this demo is illustrative."
  },
  "family": {
    "show": false,
    "title": "",
    "blessing": "",
    "brideTitle": "",
    "brideFamily": "",
    "groomTitle": "",
    "groomFamily": "",
    "message": ""
  },
  "gallery": {
    "show": true,
    "title": "The flower team",
    "items": [
      { "photo": "asset:flowers", "caption": "She picked every one herself" },
      { "photo": "asset:mother", "caption": "Payment for the garland" }
    ]
  },
  "info": {
    "show": true,
    "title": "Kindly note",
    "intro": "",
    "items": [
      {
        "icon": "dress",
        "title": "Dress code",
        "text": "Traditional; please remove footwear before the puja room."
      },
      {
        "icon": "food",
        "title": "Prasad",
        "text": "Sattvic lunch is served after the aarti."
      },
      {
        "icon": "clock",
        "title": "Timing",
        "text": "The katha begins at 10:45. Please be seated by 10:30."
      }
    ]
  },
  "contacts": {
    "show": false,
    "title": "",
    "items": []
  },
  "faq": {
    "show": false,
    "title": "",
    "items": []
  },
  "custom": {
    "show": false,
    "items": []
  },
  "stay": {
    "show": false,
    "title": "Stay",
    "hotels": [],
    "shuttles": [],
    "contacts": []
  },
  "rsvp": {
    "show": true,
    "title": "Will you join us?",
    "note": "Please let us know a week before.",
    "deadline": "",
    "allowGuestCount": true,
    "maxGuests": 5
  },
  "closing": {
    "show": true,
    "title": "॥ शुभम् भवतु ॥",
    "message": "With folded hands, we await your presence and blessings.",
    "signature": "Vikas & Sunita"
  }
}
};

export default config;
