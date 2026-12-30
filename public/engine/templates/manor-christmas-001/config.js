import { celebrationSchema } from '../../library/celebration.js';
// Template: Christmas at the Manor (manor-christmas-001) — Christmas collection, Dec 2026.
// Opening: a cracker on a white tablecloth; the guest pulls until it goes off and a paper crown lands on the plate (own.js). Artwork: lit pieces made by scripts/art/lit.

export const config = {
  id: 'manor-christmas-001',
  name: "Christmas at the Manor",
  occasion: 'christmas',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'christmas', titleSuffix: 'Christmas invitation',

  catalogue: {
    opening: 'moment', opens: 'Pull the cracker', palette: 'festive', style: "Traditional",
    cover: '/img/designs/manor-christmas',
    summary: "A Christmas luncheon in burgundy and bottle green: one cracker on a white tablecloth. Your guest pulls, it stretches, it creaks, and it goes off with a paper crown in the air.",
    formats: ['Invitation website'],
    features: ["A cracker to pull", "A house that wakes up when you knock", "Letter in a tartan border", "A silver coin in the pudding", "A copper pot, a set place and a library", "Portraits in paper hats", "A motor car up the drive", "Nutcrackers for your notes", "A paper crown with the guest’s name", "Another log for the fire"],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/manor-christmas-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap'
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  decor: { cover: [] }, own: true, since: '2026-12-25T20:50:00Z',   // own.js: the opening and the page
  opening: { type: 'own', kicker: 'One each, no swapping', sayKick: 'You are invited to', prompt: 'Pull one end of the cracker', label: 'Invitation: pull the Christmas cracker' },
  music: { mood: 'elegant', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  eyebrows: {"countdown": "Counting down", "events": "The day", "venue": "Where", "info": "Kindly note", "rsvp": "Répondez s’il vous plaît"},
  assets: {
    sara: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a saree' },
    rahul: { src: '/assets/nyotly-birthday/04-adults/man-navy-waistcoat-d.webp', alt: 'A sample photograph of a man smiling' }
  },

  schema: celebrationSchema({
    cover: { nameLabel: "Celebration (e.g. Christmas Day Luncheon)", subtitleLabel: "Line below (e.g. hosted by Rahul & Sara)", dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: {"cover.heading": "The pleasure of your company is requested at", "countdown.title": "Until Christmas Day", "events.title": "Order of the day", "events.layout": "spotlight", "events.timer": "none", "venue.title": "The manor", "info.title": "Kindly note", "rsvp.title": "Kindly reply", "closing.title": "With warmest wishes", "invite.blessing": ""} }),

  demo: {
  "cover": {
    "partnerA": "Christmas Day Luncheon",
    "partnerB": "",
    "subtitle": "hosted by Rahul & Sara",
    "heading": "The pleasure of your company is requested at",
    "message": "Roast, crackers, carols and a pudding on fire.",
    "date": "2027-12-25",
    "time": "13:00",
    "city": "Shimla, Himachal Pradesh"
  },
  "invite": {
    "show": true,
    "blessing": "",
    "greeting": "Dear friends",
    "hosts": "Rahul & Sara",
    "request": "request the pleasure of your company at Christmas luncheon",
    "message": "The fires are lit and there is a place laid for you."
  },
  "countdown": {
    "show": true,
    "title": "Until Christmas Day",
    "style": "classic"
  },
  "events": {
    "show": true,
    "title": "Order of the day",
    "layout": "spotlight",
    "timer": "none",
    "items": [
      {
        "name": "Arrival & mulled wine",
        "date": "2027-12-25",
        "start": "13:00",
        "end": "",
        "venue": "The hall",
        "description": "Coats off, glasses up, crackers on every plate.",
        "style": "classic",
        "tone": "auto",
        "dressCode": "Festive formal"
      },
      {
        "name": "Christmas luncheon",
        "date": "2027-12-25",
        "start": "14:00",
        "end": "",
        "venue": "The dining room",
        "description": "Three courses and a flaming pudding.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      },
      {
        "name": "Carols in the library",
        "date": "2027-12-25",
        "start": "16:30",
        "end": "18:00",
        "venue": "The library",
        "description": "Song sheets by the fire; tea and mince pies.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      }
    ]
  },
  "venue": {
    "show": true,
    "title": "The manor",
    "showMap": true,
    "locations": [
      {
        "label": "The manor",
        "name": "Wildflower House",
        "address": "Chharabra, Shimla, Himachal Pradesh",
        "landmark": "",
        "mapsUrl": ""
      }
    ],
    "parking": "",
    "note": "The venue shown here is illustrative."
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
  "gallery": { "show": true, "title": "Hats on, please", "items": [{ "photo": "asset:sara", "caption": "Sara, who will not take it off" }, { "photo": "asset:rahul", "caption": "Rahul, who carves" }] },
  "info": {
    "show": true,
    "title": "Kindly note",
    "intro": "",
    "items": [
      {
        "icon": "dress",
        "title": "Dress code",
        "text": "Festive formal: velvet, tweed, a touch of tartan."
      },
      {
        "icon": "transport",
        "title": "Getting there",
        "text": "The drive is 20 minutes from the Mall Road; parking at the house."
      },
      {
        "icon": "kids",
        "title": "Children",
        "text": "Little ones are most welcome; there is a table just for them."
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
    "title": "Kindly reply",
    "note": "Please let us know by 20 December.",
    "deadline": "2027-12-20",
    "allowGuestCount": true,
    "maxGuests": 4
  },
  "closing": {
    "show": true,
    "title": "With warmest wishes",
    "message": "For a merry Christmas and a bright New Year.",
    "signature": "Rahul & Sara"
  }
}
};

export default config;
