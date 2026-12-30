import { celebrationSchema } from '../../library/celebration.js';
// Template: Pehli Chaabi (pehli-chaabi-housewarming-001) — the first key. The guest puts it in the brass lock and turns it; inside, everything opens the way
// locks, drawers and bolts do. The former look stays in was/ for invitations already made.

export const config = {
  id: 'pehli-chaabi-housewarming-001',
  name: "Pehli Chaabi",
  occasion: 'housewarming',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'griha-pravesh', titleSuffix: "Griha Pravesh invitation",

  catalogue: {
    opening: 'key', opens: 'Turn the first key in the lock', palette: 'jewel', style: "Heritage",
    cover: '/img/designs/pehli-chaabi',
    summary: 'Put the first key in the brass lock and turn it. The levers lift, the shackle jumps and the light of the house comes through the keyhole. Inside, guests knock and somebody looks out, drawers unlock and the days stand on a combination lock.',
    formats: ['Invitation website'],
    features: ['Turn-the-key opening', 'A door knocker that gets an answer', 'An engraved brass plate', 'Drawers that unlock', 'A combination lock for the days', 'Photographs through keyholes', 'Keys on hooks for the way', 'Bolts that slide', 'A key cut for each guest', 'A bunch of keys to shake', 'Venue with Google Maps', 'Guest RSVP'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/pehli-chaabi-housewarming-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Bevan&family=Gothic+A1:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap'
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T23:22:00Z',
  live: true,
  opening: { type: 'own', kicker: 'You hold the first key', sayKick: 'Welcome to the home of', prompt: 'Put the key in the lock', label: 'Invitation: turn the key of our new home' },
  music: { mood: 'festive', volume: .32, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: {"countdown": "The door opens in", "events": "The day", "venue": "Our address", "info": "Good to know", "rsvp": "RSVP"},
  assets: { us: { src: '/assets/nyotly-housewarming/01-keys-and-locks/scene-key-handover.webp', alt: 'A sample picture of the keys being handed over' }, three: { src: '/assets/nyotly-birthday/32-family-moments/family-grandparents-blessing.webp', alt: 'A sample photograph of a family with grandparents' }, twins: { src: '/assets/nyotly-birthday/32-family-moments/family-twins.webp', alt: 'A sample photograph of twins' } },

  schema: celebrationSchema({
    cover: { nameLabel: "Your names or family name (e.g. Manoj & Babita)", subtitleLabel: "Line below (e.g. Our new home)", dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: {"cover.heading": "Griha Pravesh", "countdown.title": "Until the Griha Pravesh", "events.title": "The day", "events.layout": "spotlight", "events.timer": "none", "venue.title": "Our new address", "info.title": "Good to know", "rsvp.title": "Will you come home with us?", "closing.title": "Welcome home", "invite.blessing": ""} }),

  demo: {
  "cover": {
    "partnerA": "Manoj & Babita",
    "partnerB": "",
    "subtitle": "Our new home",
    "heading": "Griha Pravesh",
    "message": "Come and bless the house with us: puja, lunch and the first chai in the new kitchen.",
    "date": "2027-11-21",
    "time": "09:30",
    "city": "Indore, Madhya Pradesh"
  },
  "invite": {
    "show": true,
    "blessing": "",
    "greeting": "Dear family & friends",
    "hosts": "Manoj & Babita (demo)",
    "request": "invite you to the Griha Pravesh of their new home",
    "message": "Your blessings will make these walls a home."
  },
  "countdown": {
    "show": true,
    "title": "Until the Griha Pravesh",
    "style": "classic"
  },
  "events": {
    "show": true,
    "title": "The day",
    "layout": "spotlight",
    "timer": "none",
    "items": [
      {
        "name": "Griha Pravesh Puja",
        "date": "2027-11-21",
        "start": "09:30",
        "end": "",
        "venue": "Our new home (demo)",
        "description": "The kalash crosses the threshold; Pandit ji leads the puja.",
        "style": "classic",
        "tone": "auto",
        "dressCode": "Traditional"
      },
      {
        "name": "Havan",
        "date": "2027-11-21",
        "start": "11:00",
        "end": "",
        "venue": "The courtyard (demo)",
        "description": "Blessings for the house and everyone in it.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      },
      {
        "name": "Lunch",
        "date": "2027-11-21",
        "start": "12:30",
        "end": "15:00",
        "venue": "The terrace (demo)",
        "description": "Home-cooked lunch and the first chai from the new kitchen.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      }
    ]
  },
  "venue": {
    "show": true,
    "title": "Our new address",
    "showMap": true,
    "locations": [
      {
        "label": "Home",
        "name": "Our new home (demo)",
        "address": "Vijay Nagar, Indore, Madhya Pradesh",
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
    "title": "Look inside",
    "items": [{ "photo": "asset:us", "caption": "The moment they became ours" }, { "photo": "asset:three", "caption": "Everyone with a spare key" }, { "photo": "asset:twins", "caption": "Not to be given a key yet" }]
  },
  "info": {
    "show": true,
    "title": "Good to know",
    "intro": "",
    "items": [
      {
        "icon": "dress",
        "title": "Dress code",
        "text": "Traditional, and something comfortable for sitting at the puja."
      },
      {
        "icon": "parking",
        "title": "Parking",
        "text": "Visitor parking at Gate 2 of the society."
      },
      {
        "icon": "kids",
        "title": "Children",
        "text": "Little ones are very welcome; there is a play corner on the terrace."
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
    "title": "Will you come home with us?",
    "note": "Please let us know a week before.",
    "deadline": "2027-11-14",
    "allowGuestCount": true,
    "maxGuests": 5
  },
  "closing": {
    "show": true,
    "title": "Welcome home",
    "message": "The door is always open for you.",
    "signature": "Manoj & Babita"
  }
}
};

export default config;
