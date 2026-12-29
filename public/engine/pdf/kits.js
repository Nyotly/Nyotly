// NYOTLY PDF — one set of words, people, programme and notes for each occasion, so every invitation reads like a real card for that event.
// Art: a drawing from /engine/studio/art (a trailing ! = line art, drawn in the design's main colour).
import { LOOK } from '../studio/looks.js';

/* A calm design for prayer meetings: white, grey and a quiet lotus. Only the PDF maker offers it. */
LOOK.shanti ??= { id: 'shanti', n: 'Shanti', o: 'memorial', pal: ['#fbfaf7', '#ffffff', '#33302c', '#5f5a52', '#a39a8a'], pair: 'Classic', bg: { t: ['paper-ivory', .35] },
  art: [['lotus-line', 135, 40, 120, 70, { c: '@4' }], ['wreath-line', 95, 18, 200, 150, { b: true, c: '@4', o: .55 }]], room: [130, 190], st: { cards: 'plain', timer: 'minimal' } };

/* Notes guests look for. Each occasion chooses its own and words them its own way. */
export const NOTE = { dress: ['icon-dress!', 'Dress code'], food: ['icon-dine!', 'Food'], stay: ['icon-hotel!', 'Stay for guests'], park: ['icon-parking!', 'Parking'], gift: ['icon-gift!', 'Gifts'], note: ['icon-note!', 'Please note'], help: ['icon-phone!', 'For any help'] };
const SHLOKA = '॥ श्री गणेशाय नमः ॥', OM = '॥ ॐ श्री गणेशाय नमः ॥';
const ORD = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten'];
const JUBILEE = { 25: 'Silver Jubilee', 30: 'Pearl Jubilee', 40: 'Ruby Jubilee', 50: 'Golden Jubilee', 60: 'Diamond Jubilee' };
const host = d => d.ppl?.host ? `Hosted by ${d.ppl.host}` : '';

/**
 * id, n: name · occ: the Studio celebration (artwork, functions) · looks: the designs made for it
 * names: [key, label, example] · tops: lines above the names · lead: the line just above the names · sub(d): the line below them
 * ask: more about the event [key, label, example, chips] · people: { title, rows: [key, label, example, long?] }
 * fns: the programme [name, art, day offset] · multi: a page with a drawing for each function (several days)
 * notes: { key: example } · msg, msgTitle · reply: the WhatsApp message (null: no reply button) · sign: example sign-off
 */
export const KITS = [
  { id: 'wedding', n: 'Wedding', occ: 'wedding', looks: ['rajwada', 'burgundy-raat', 'mithila', 'genda-subah', 'chandni', 'phoolwari', 'mehendi-raat', 'art-deco'],
    names: [['a', 'Bride', 'Aditi'], ['b', 'Groom', 'Rohan']], tops: [SHLOKA, '॥ शुभ विवाह ॥', 'Together with their families', ''], lead: 'request the honour of your presence at the wedding of', sub: () => '',
    people: { title: 'The Families', rows: [['aOf', 'Daughter of', 'Mrs. Sunita & Mr. Rajesh Sharma'], ['bOf', 'Son of', 'Mrs. Kavita & Mr. Anil Mehra'], ['bless', 'With the blessings of', 'Smt. Kamla Devi & Late Shri Ram Prasad Sharma', 1], ['await', 'Eagerly awaiting you', 'Neha, Karan, Pooja, Arjun & the entire Sharma parivar', 1], ['kids', 'A little note from the children', 'Mere didi ki shaadi mein zaroor aana!']] },
    multi: true, fns: [['Haldi', 'bouquet-marigold', -1], ['Mehendi', 'peacock-feathers', -1], ['Sangeet', 'dhol', -1], ['Baraat & Phere', 'doli', 0], ['Reception', 'shehnai', 1]],
    chips: ['Tilak', 'Roka', 'Haldi', 'Mehendi', 'Sangeet', 'Cocktail', 'Baraat', 'Phere', 'Vidaai', 'Reception'],
    notes: { dress: 'Haldi: yellow · Mehendi: green · Wedding: traditional', stay: 'Rooms are booked for outstation guests at Hotel Lake View', gift: 'Your blessings are the only gift we wish for', help: 'Karan Sharma · 98765 43210' },
    msgTitle: 'Shubh Vivah', msg: 'With the blessings of the Almighty and our elders, we invite you and your family to join us in celebrating the wedding of our children, and to bless the couple as they begin their life together.',
    reply: 'Namaste! We have received the wedding invitation of {names}. We will be there to bless the couple.', sign: 'With warm regards, the Sharma & Mehra families' },

  { id: 'engagement', n: 'Engagement', occ: 'wedding', looks: ['phoolwari', 'art-deco', 'chandni', 'neel', 'burgundy-raat', 'rajwada'],
    names: [['a', 'Bride-to-be', 'Aditi'], ['b', 'Groom-to-be', 'Rohan']], tops: ['With the blessings of our families', SHLOKA, ''], lead: 'invite you to the engagement of',
    ask: [['kind', 'Ceremony', 'Ring Ceremony', ['Ring Ceremony', 'Sagai', 'Roka', 'Engagement']]], sub: d => d.x?.kind || 'Ring Ceremony',
    people: { title: 'The Families', rows: [['aOf', 'Daughter of', 'Mrs. Sunita & Mr. Rajesh Sharma'], ['bOf', 'Son of', 'Mrs. Kavita & Mr. Anil Mehra'], ['bless', 'With the blessings of', 'Our grandparents', 1]] },
    fns: [['Welcome & refreshments', 'icon-glass!'], ['Ring exchange', 'rings!'], ['Blessings & photographs', 'icon-camera!'], ['Dinner', 'icon-dine!']],
    notes: { dress: 'Indo-western · pastels', gift: 'Your blessings are enough', help: 'Neha Sharma · 98765 43210' },
    msgTitle: 'Two families, one promise', msg: 'Two hearts and two families are coming together. We would love you to be there as they exchange rings and begin a new chapter.',
    reply: 'Hello! We have received the engagement invitation of {names}. We will be there!', sign: 'The Sharma & Mehra families' },

  { id: 'nikah', n: 'Nikah', occ: 'wedding', looks: ['mor', 'chandni', 'art-deco', 'neel', 'phoolwari'],
    names: [['a', 'Bride', 'Ayesha'], ['b', 'Groom', 'Faizan']], tops: ['بسم الله الرحمن الرحيم', 'In the name of Allah, the Most Gracious, the Most Merciful', ''], lead: 'request the pleasure of your company at the Nikah of', sub: () => '',
    people: { title: 'The Families', rows: [['aOf', 'Daughter of', 'Mrs. Rukhsana & Mr. Imran Qureshi'], ['bOf', 'Son of', 'Mrs. Nasreen & Mr. Salim Ansari'], ['bless', 'With the duas of', 'Our grandparents and elders', 1], ['await', 'Awaiting your presence', 'Sana, Arif, Zoya & the entire Qureshi family', 1]] },
    multi: true, fns: [['Mehndi', 'peacock-feathers', -1], ['Nikah', 'crescent-star!', 0], ['Rukhsati', 'doli', 0], ['Walima', 'icon-dine!', 1]],
    chips: ['Manjha', 'Mehndi', 'Sangeet', 'Nikah', 'Rukhsati', 'Walima'],
    notes: { dress: 'Mehndi: green & yellow · Nikah: traditional', stay: 'Rooms are booked for guests from out of town', help: 'Arif Qureshi · 98765 43210' },
    msgTitle: 'With the blessings of Allah', msg: 'By the grace of Allah and with the duas of our elders, we request the pleasure of your company at the Nikah of our children. Your presence and duas will be our greatest gift.',
    reply: 'Assalamu alaikum! We have received the Nikah invitation of {names}. Insha’Allah, we will be there.', sign: 'The Qureshi & Ansari families' },

  { id: 'birthday', n: 'Birthday', occ: 'birthday', looks: ['gubbare', 'aasman', 'neon-party', 'lori', 'teddy'],
    names: [['a', 'Birthday star', 'Vihaan']], tops: ['Come, celebrate with us', 'Join us for a party', ''], lead: 'Join us to celebrate',
    ask: [['age', 'Turning (age)', '1', null, 3]], sub: d => { const n = +d.x?.age; return !n ? '' : n === 1 ? 'First Birthday' : `turns ${ORD[n] || n}`; },
    people: { title: 'With love from', rows: [['parents', 'Proud parents', 'Priya & Amit Malhotra'], ['grand', 'Grandparents', 'Dadi & Dadu, Nani & Nanu', 1], ['sib', 'Big sister', 'Anaya']] },
    fns: [['Welcome & snacks', 'balloons'], ['Cake cutting', 'cake'], ['Games & magic show', 'party-hat!'], ['Dinner', 'icon-dine!']],
    notes: { dress: 'Theme: Jungle Safari · come in green!', gift: 'Your presence is the best present', note: 'A play area and a nanny corner are ready for the little ones', help: 'Priya · 98765 43210' },
    msgTitle: 'Let’s celebrate!', msg: 'Our little one is turning a year older, and the party is not complete without you. Come for cake, games and lots of laughter.',
    reply: 'Hello! We got the birthday invitation for {names}. We are coming!', sign: 'Love, Priya & Amit' },

  { id: 'griha-pravesh', n: 'Griha Pravesh', occ: 'housewarming', looks: ['naya-ghar', 'mandir', 'genda-subah', 'baagh', 'mithila'],
    names: [['a', 'Family name', 'The Sharma Family']], tops: [SHLOKA, 'Please bless our new home', ''], lead: 'warmly invite you to the Griha Pravesh of our new home',
    ask: [['home', 'Name of the home (optional)', 'Shanti Kunj']], sub: d => d.x?.home ? `“${d.x.home}”` : 'Griha Pravesh',
    people: { title: 'Your hosts', rows: [['host', 'With love', 'Mrs. Meena & Mr. Suresh Sharma'], ['bless', 'With the blessings of', 'Smt. Savitri Devi', 1], ['await', 'Awaiting you', 'Rahul, Sneha & little Aarav', 1]] },
    fns: [['Ganesh Puja', 'om!'], ['Griha Pravesh muhurat', 'kalash'], ['Vastu Shanti & Havan', 'diya'], ['Satyanarayan Katha', 'conch!'], ['Bhojan Prasad', 'icon-dine!']],
    notes: { food: 'Bhojan Prasad from 1:00 PM', park: 'Visitor parking near Gate 2 of the society', note: 'Please carry a photo ID for the society gate', help: 'Rahul Sharma · 98765 43210' },
    msgTitle: 'Our new home', msg: 'With the blessings of Lord Ganesha, we are stepping into our new home. Please come with your family and bless us on this auspicious day.',
    reply: 'Namaste! We received your Griha Pravesh invitation. We will be there to bless the new home.', sign: 'The Sharma Family', where: 'Our new home' },

  { id: 'puja', n: 'Puja & Katha', occ: 'puja', looks: ['mandir', 'genda-subah', 'diya-raat', 'mithila', 'naya-ghar'],
    names: [['a', 'Name of the puja', 'Shri Satyanarayan Katha']], chipsFor: 'a', chipList: ['Shri Satyanarayan Katha', 'Sundarkand Path', 'Mata ki Chowki', 'Jagran', 'Ganesh Puja', 'Lakshmi Puja', 'Rudrabhishek', 'Akhand Ramayan Path', 'Havan'],
    tops: [OM, '॥ जय श्री राम ॥', '॥ जय माता दी ॥', ''], lead: 'cordially invite you and your family to', sub: host,
    people: { title: 'Your hosts', rows: [['host', 'Hosted by', 'the Gupta family'], ['pandit', 'Puja by', 'Pandit Ramesh Shastri ji']] },
    fns: [['Puja aarambh', 'om!'], ['Katha', 'conch!'], ['Havan', 'diya'], ['Aarti', 'temple-bell!'], ['Prasad & Bhojan', 'icon-dine!']],
    notes: { dress: 'Traditional attire', food: 'Prasad and bhojan after the aarti', help: 'Vikas Gupta · 98765 43210' },
    msgTitle: 'Seek the blessings', msg: 'Please join us with your family for the puja and the aarti, and take prasad with us. Your presence will make the occasion complete.',
    reply: 'Jai Shri Krishna! We received your puja invitation. We will be there.', sign: 'Gupta Parivar' },

  { id: 'ganesh-chaturthi', n: 'Ganesh Chaturthi', occ: 'puja', looks: ['genda-subah', 'mandir', 'diya-raat', 'mithila', 'naya-ghar'],
    names: [['a', 'Family or mandal name', 'The Patil Family']], tops: ['॥ गणपति बप्पा मोरया ॥', SHLOKA, 'Ganpati Bappa Morya!', ''], lead: 'Bappa is coming home! Come for darshan and aarti with',
    ask: [['days', 'Bappa stays for', '1½ days', ['1½ days', '3 days', '5 days', '7 days', '10 days']]], sub: d => `Ganesh Chaturthi${d.x?.days ? ` · ${d.x.days}` : ''}`,
    people: { title: 'Your hosts', art: 'kalash', rows: [['host', 'Hosted by', 'Mrs. Sneha & Mr. Sunil Patil'], ['await', 'Awaiting you', 'Aai, Baba, Rohit, Pooja & little Isha', 1]] },
    multi: true, fns: [['Ganpati Sthapana', 'om!', 0], ['Aarti, morning & evening', 'temple-bell!', 0], ['Mahaprasad', 'icon-dine!', 0], ['Ganesh Visarjan', 'lotus-pond-marigold', 1]],
    chips: ['Ganpati Aagman', 'Satyanarayan Puja', 'Gauri Puja', 'Bhajan Sandhya', 'Atharvashirsha Path', 'Uttar Puja'],
    notes: { food: 'Mahaprasad from 1:00 PM on every day', note: 'Darshan open from 7 AM to 10 PM', park: 'Parking in the society compound', help: 'Rohit Patil · 98765 43210' },
    msgTitle: 'Ganpati Bappa Morya!', msg: 'Bappa is coming home! We warmly invite you and your family for darshan, aarti and mahaprasad, and to seek his blessings with us.',
    reply: 'Ganpati Bappa Morya! We received your invitation. We will come for darshan.', sign: 'The Patil Family', when: 'Ganpati Sthapana', where: 'Darshan at' },

  { id: 'naamkaran', n: 'Naamkaran', occ: 'baby', looks: ['lori', 'teddy', 'aasman', 'phoolwari', 'baagh'],
    names: [['a', 'Baby’s name (or Baby of …)', 'Baby Ira']], tops: [SHLOKA, 'Our little blessing', ''],
    ask: [['kind', 'Ceremony', 'Naamkaran Sanskar', ['Naamkaran Sanskar', 'Annaprashan', 'Barsa', 'Chhathi', 'Cradle ceremony']]], lead: 'invite you to bless our little one at the', leadAfter: true, sub: d => d.x?.kind || 'Naamkaran Sanskar',
    people: { title: 'With love from', rows: [['parents', 'Proud parents', 'Priya & Amit Malhotra'], ['grand', 'Proud grandparents', 'Dadi-Dadu & Nani-Nanu', 1], ['sib', 'Big brother', 'Kabir']] },
    fns: [['Havan', 'diya'], ['Naamkaran — the name is revealed', 'icon-baby!'], ['Blessings for the baby', 'rattle'], ['Lunch', 'icon-dine!']],
    notes: { dress: 'Traditional · pastel colours', gift: 'Your blessings for the baby are enough', help: 'Amit · 98765 43210' },
    msgTitle: 'A name to cherish', msg: 'Our little one will receive a name with the blessings of our elders. Please come and shower your love on our baby.',
    reply: 'Hello! We received the invitation for {names}. We will be there to bless the baby.', sign: 'Priya & Amit' },

  { id: 'mundan', n: 'Mundan', occ: 'baby', looks: ['mandir', 'aasman', 'teddy', 'genda-subah'],
    names: [['a', 'Child’s name', 'Aarav']], tops: [OM, 'Please bless our little one', ''], lead: 'invite you to the Mundan Sanskar of', sub: () => 'Mundan Sanskar',
    people: { title: 'With love from', rows: [['parents', 'Proud parents', 'Neha & Rakesh Verma'], ['grand', 'Grandparents', 'Dadi-Dadu & Nani-Nanu', 1]] },
    fns: [['Puja', 'om!'], ['Mundan', 'temple-bell!'], ['Blessings & Bhojan', 'icon-dine!']],
    notes: { note: 'The Mundan will be at the temple. Lunch will be served at home.', food: 'Lunch at home from 1:00 PM', help: 'Rakesh · 98765 43210' },
    msgTitle: 'A first milestone', msg: 'Our little one’s Mundan Sanskar will be held with the blessings of our family deity. Please join us and bless him.',
    reply: 'Namaste! We received the Mundan invitation of {names}. We will be there.', sign: 'The Verma Family' },

  { id: 'godh-bharai', n: 'Godh Bharai', occ: 'baby', looks: ['phoolwari', 'baagh', 'genda-subah', 'teddy', 'lori'],
    names: [['a', 'Mother-to-be', 'Sneha']], tops: ['A little one is on the way', SHLOKA, ''],
    ask: [['kind', 'Ceremony', 'Godh Bharai', ['Godh Bharai', 'Seemantham', 'Valaikappu', 'Dohale Jevan', 'Saad', 'Baby Shower']]], lead: 'Join us for the', leadAfter: true, sub: d => `${d.x?.kind || 'Godh Bharai'} of`, subFirst: true,
    people: { title: 'Hosted with love', rows: [['host', 'Your hosts', 'Mrs. Usha Agarwal & family'], ['grand', 'With love from', 'Both the families', 1]] },
    fns: [['Welcome', 'bouquet-blush'], ['Godh Bharai rasam', 'icon-baby!'], ['Games & fun', 'gift'], ['Lunch', 'icon-dine!']],
    notes: { dress: 'Shades of pink and green', note: 'A ladies’ function', gift: 'Your blessings for the mother and baby', help: 'Usha Agarwal · 98765 43210' },
    msgTitle: 'Blessings for the mother', msg: 'We are filling the lap of our dear daughter-in-law with love, fruits and blessings. Please come and bless the mother and the little one on the way.',
    reply: 'Hello! We received the invitation for the Godh Bharai of {names}. We will be there.', sign: 'With love, the Agarwal family' },

  { id: 'anniversary', n: 'Anniversary', occ: 'wedding', looks: ['rajwada', 'art-deco', 'burgundy-raat', 'chandni', 'phoolwari'],
    names: [['a', 'First name', 'Kamla'], ['b', 'Second name', 'Suresh']], tops: ['Together, and still counting', ''], lead: 'Join us to celebrate the wedding anniversary of',
    ask: [['years', 'Years together', '25', null, 3]], sub: d => { const n = +d.x?.years; return n ? `${n} years together${JUBILEE[n] ? ` · ${JUBILEE[n]}` : ''}` : ''; },
    people: { title: 'With love from', rows: [['host', 'Hosted by their children', 'Ritu & Manish, Ankit & Pooja'], ['grand', 'And their grandchildren', 'Aarav, Myra & Kabir', 1]] },
    fns: [['Welcome', 'bouquet-blush'], ['Varmala once again', 'rings!'], ['Cake & a toast', 'cake'], ['Dinner', 'icon-dine!']],
    notes: { dress: 'Ivory and gold', gift: 'Your presence is the only gift they wish for', help: 'Ankit · 98765 43210' },
    msgTitle: 'Years of love', msg: 'Our parents are celebrating many beautiful years together. Please come and share the evening with them, and add your wishes to their story.',
    reply: 'Hello! We received the anniversary invitation of {names}. We will be there!', sign: 'With love, their children' },

  { id: 'diwali', n: 'Diwali', occ: 'festivals', looks: ['diya-raat', 'genda-subah', 'mithila', 'chandni'],
    names: [['a', 'Name of the evening', 'Diwali Milan']], chipsFor: 'a', chipList: ['Diwali Milan', 'Diwali Party', 'Lakshmi Puja', 'Deepotsav'],
    tops: ['॥ शुभ दीपावली ॥', 'Happy Diwali', ''], lead: 'warmly invite you to', sub: host,
    people: { title: 'Your hosts', rows: [['host', 'Hosted by', 'the Kapoor family'], ['await', 'Awaiting you', 'Rina, Vikram, Tara & Dev', 1]] },
    fns: [['Lakshmi Puja', 'diya'], ['Diyas & rangoli', 'lotus-marigold'], ['Taash & games', 'gift'], ['Dinner', 'icon-dine!']],
    notes: { dress: 'Festive ethnic', note: 'A green Diwali: diyas, no crackers', help: 'Vikram · 98765 43210' },
    msgTitle: 'Festival of lights', msg: 'Diwali is brighter with the people we love. Come for the puja, sweets, games and a warm dinner with us.',
    reply: 'Happy Diwali! We received your invitation. We will be there!', sign: 'The Kapoor Family' },

  { id: 'opening', n: 'Shop opening', occ: 'corporate', looks: ['mandir', 'genda-subah', 'skyline', 'gala', 'seedha'],
    names: [['a', 'Name of the shop or business', 'Sharma Sweets']], tops: [SHLOKA, 'Shubh Aarambh', ''], lead: 'cordially invite you to the opening of',
    ask: [['kind', 'Occasion', 'Grand Opening', ['Grand Opening', 'Shubh Aarambh', 'Udghatan', 'Office Inauguration', 'Showroom Launch']]], sub: d => d.x?.kind || 'Grand Opening',
    people: { title: 'With you', rows: [['by', 'Inauguration by', 'Shri Mahesh Jain, MLA'], ['host', 'Proprietors', 'Mr. Dinesh Sharma & Mrs. Rekha Sharma'], ['await', 'Awaiting you', 'The Sharma family and our team', 1]] },
    fns: [['Ganesh Puja', 'om!'], ['Ribbon cutting', 'marigold-toran'], ['High tea', 'icon-glass!']],
    notes: { note: 'Opening day offer for every guest', park: 'Parking in the complex basement', help: 'Dinesh Sharma · 98765 43210' },
    msgTitle: 'A new beginning', msg: 'With the blessings of Lord Ganesha we are opening our doors. Your presence on the first day will mean the world to us.',
    reply: 'Congratulations! We received your opening invitation. We will be there.', sign: 'Dinesh & Rekha Sharma' },

  { id: 'prayer', n: 'Prayer meeting', occ: 'other', looks: ['shanti', 'seedha', 'neel'], quiet: true,
    names: [['a', 'Name of your loved one', 'Shri Ram Prasad Sharma']], tops: ['ॐ शान्ति', 'In loving memory', ''], lead: 'In loving memory of',
    ask: [['years', 'Years (optional)', '1948 – 2026', null, 20], ['kind', 'Gathering', 'Prayer Meeting', ['Prayer Meeting', 'Shraddhanjali Sabha', 'Uthamna', 'Chautha', 'Terahvi', 'Rasam Pagdi']]], sub: d => [d.x?.years, d.x?.kind || 'Prayer Meeting'].filter(Boolean).join('\n'),
    people: { title: 'In loving memory', photo: true, rows: [['family', 'Grieving family', 'Sushila Devi (wife), Rajesh & Mukesh (sons), daughters-in-law and grandchildren', 1]] },
    fns: [['Bhajan & prayers', 'lotus-line!'], ['Shraddhanjali', 'diya']],
    notes: { note: 'Please wear white or light colours', help: 'Rajesh Sharma · 98765 43210' },
    msgTitle: 'With heavy hearts', msg: 'Our beloved father left for his heavenly abode. We request you to join us in prayer for the peace of the departed soul.',
    reply: null, sign: 'The Sharma family', when: 'Prayer meeting' },

  /* any other celebration: only for details that come from an invitation website, so it is not in the list of occasions */
  { id: 'celebration', n: 'Invitation', occ: 'other', looks: ['seedha', 'genda-subah', 'phoolwari', 'chandni', 'baagh', 'art-deco', 'gubbare', 'neon-party', 'school', 'chalk', 'skyline', 'gala', 'pine', 'lori', 'teddy', 'aasman', 'diya-raat', 'mandir', 'neel'], any: true, rest: 'plain',
    names: [['a', 'Name', 'Our celebration']], tops: ['With joy, we invite you', ''], lead: 'You are warmly invited', sub: () => '',
    people: { title: 'Your hosts', art: 'bouquet-blush', rows: [['host', 'Hosted by', 'The Sharma family'], ['await', 'Awaiting you', 'Our family and friends', 1]] },
    fns: [['Welcome', 'bouquet-blush'], ['Dinner', 'icon-dine!']],
    notes: { dress: 'Come as you like', food: 'Dinner will be served', park: 'Parking at the venue', note: 'Please come a little early', help: 'Rahul · 98765 43210' },
    msgTitle: 'You are invited', msg: 'Your presence will make the day special. We look forward to celebrating with you.',
    reply: 'Hello! We received your invitation. We will be there!', sign: 'With love' }
];
export const KIT = Object.fromEntries(KITS.map(k => [k.id, k]));
/** Old links (?occasion=festivals…) still open the nearest occasion. */
export const kitFor = id => KIT[id] || KIT[{ housewarming: 'griha-pravesh', baby: 'naamkaran', festivals: 'diwali', corporate: 'opening', parties: 'birthday', education: 'birthday', other: 'birthday', memorial: 'prayer' }[id]] || KIT.wedding;
/** The day of a function: the main date moved by `days`. */
export const shift = (date, days) => { if (!date || !days) return date || ''; const t = new Date(`${date}T12:00:00Z`); if (isNaN(t)) return date; t.setUTCDate(t.getUTCDate() + days); return t.toISOString().slice(0, 10); };
