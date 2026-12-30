// Event-planning guides: what to do, a running order, a checklist and wording, for people planning a celebration.
// Served under /guides like the others (src/guides.ts). Practical advice only: no invented statistics, prices or claims.
// `occ` names occasions; the matching live designs are drawn below the article from the catalogue.
import type { Guide } from './guides';

const D = '2026-12-23';
const table = (head: string[], rows: string[][]) => `<div class="gd-table"><table><thead><tr>${head.map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.map(([a, ...r]) => `<tr><th scope="row">${a}</th>${r.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
const ul = (...x: string[]) => `<ul>${x.map(i => `<li>${i}</li>`).join('')}</ul>`;
const check = (...x: string[]) => `<ul class="gd-check">${x.map(i => `<li>${i}</li>`).join('')}</ul>`;
const say = (t: string, hi = false) => `<blockquote class="gd-ex"${hi ? ' lang="hi"' : ''}>“${t}”</blockquote>`;
const qa = (...x: [string, string][]) => `<h2>Common questions</h2>${x.map(([q, a]) => `<h3>${q}</h3><p>${a}</p>`).join('')}`;

export const PLANS: Guide[] = [
  {
    slug: 'preschool-annual-day-ideas', topic: 'School & preschool', occ: ['school-annual-day', 'kindergarten-graduation', 'fancy-dress'],
    title: 'Preschool Annual Day Ideas: Themes, Plan, Invitation · NYOTLY',
    h1: 'Preschool Annual Day: Themes, Programme and Invitation',
    description: 'Plan a preschool annual day: ten themes that suit ages 2 to 6, a 75-minute running order, a six-week checklist and invitation wording for parents.',
    lede: 'Keep a preschool annual day to about 75 minutes, give every child one short item with their own class, and tell parents two times: when to drop the child and when to take their seats.',
    published: D,
    body: `<h2>Which themes work for ages 2 to 6?</h2><p>Choose a theme children can wear and move to. If a costume needs explaining, it is too hard. One theme for the whole school lets each class be one part of the same story.</p>
${table(['Theme', 'What each class can be', 'Easy costume'], [['Under the sea', 'Fish, crabs, jellyfish, waves', 'Coloured cape and headband'], ['A day in the jungle', 'Lions, monkeys, birds, rain', 'Ears and a painted nose'], ['Festivals of India', 'Diwali, Holi, Onam, Lohri, Christmas', 'Clothes from home'], ['The five senses', 'One sense for each class', 'Plain T-shirt with one big picture'], ['Seasons', 'Summer, monsoon, autumn, winter, spring', 'One colour for each season'], ['Rhyme time', 'One nursery rhyme for each class', 'One prop: star, sheep or bus'], ['People who help us', 'Doctor, farmer, postman, chef', 'A hat and one tool'], ['Space', 'Planets, stars, astronauts', 'Silver paper and black clothes'], ['My grandparents’ stories', 'One folk tale in small scenes', 'Dupattas and paper crowns'], ['Colours', 'One colour for each class', 'Clothes from home']])}
<h2>A 75-minute running order</h2><p>Put the youngest first, because they tire first. Leave three minutes between items to move children on and off the stage.</p>
${table(['Minutes', 'Item', 'Who'], [['0 to 5', 'Lamp lighting and a short welcome', 'Head of school'], ['5 to 20', 'Playgroup and nursery items', 'Teachers dance in front, facing the children'], ['20 to 45', 'LKG and UKG items', 'One song for each class'], ['45 to 55', 'A small gift for every child', 'Class teachers'], ['55 to 65', 'A few words and thanks', 'Chief guest or principal'], ['65 to 75', 'All together on stage, then class photographs', 'Everyone']])}
<h2>Six-week checklist</h2>
${check('Week 6: fix the date, book the hall and choose the theme', 'Week 5: choose one song of two to three minutes for each class', 'Week 4: send parents the costume note, with a picture and a last date', 'Week 3: send the invitation and ask how many people are coming', 'Week 2: practise walking on and off, not only the dance', 'Week 1: rehearse once in the real hall, in costume, with the music system', 'The day: name badges, water, spare clothes, a quiet room and a list of who may collect each child')}
<h2>Invitation wording for parents</h2>
${say('Our little ones have a big evening planned. Please join us for our Annual Day, “Under the Sea”, on Saturday, 20 February. Drop your child at the green room by 4:00 PM; the show begins at 5:00 PM.')}
${say('हमारे नन्हे कलाकार मंच पर आने को तैयार हैं। वार्षिक उत्सव में आप सपरिवार सादर आमंत्रित हैं।', true)}
<p>Add the hall on Google Maps, where to park, how many family members may come, the rule on photographs and who collects the child afterwards. An online invitation can hold all of this in one link for the class group, and count replies so you know how many chairs to set.</p>
${qa(['How long should a preschool annual day be?', 'About 60 to 90 minutes. Children under six wait badly, and parents of the first class often leave if the show runs much longer.'], ['Does every child have to dance?', 'No. A child can hold a prop, shake a bell, stand with a friend or sit with the teacher at the side. Tell parents beforehand that all of these are fine.'], ['When should the invitation go out?', 'Three weeks before is comfortable for working parents, with a reminder two days before that repeats only the drop-off time and the venue.'])}`,
    links: [['/occasions/education/school-annual-day', 'School annual day invitation designs'], ['/occasions/education/kindergarten-graduation', 'Kindergarten graduation invitations'], ['/guides/school-annual-day-planning-checklist', 'Annual day checklist for bigger schools']]
  },
  {
    slug: 'school-annual-day-planning-checklist', topic: 'School & preschool', occ: ['school-annual-day', 'prize-distribution', 'cultural-fest'],
    title: 'School Annual Day Checklist, Programme & Invitation · NYOTLY',
    h1: 'School Annual Day: Checklist, Programme and Invitation',
    description: 'A planning guide for a school annual day: an eight-week checklist, a two-and-a-half-hour programme, who does what, anchoring lines and invitation wording.',
    lede: 'Start eight weeks before, limit the evening to about two and a half hours, and give one teacher charge of each of five jobs: stage, students, guests, sound and parents.',
    published: D,
    body: `<h2>What is the usual order of an annual day programme?</h2><p>Begin with the short formal part while everyone is fresh, put the long performances in the middle, and give prizes in two small groups so that nobody sits through thirty minutes of names.</p>
${table(['Time', 'Item', 'Note'], [['3:30 PM', 'Students report', 'Classes sit together with their teacher'], ['4:45 PM', 'Gates open for parents', 'Show the parking and entry gate on the invitation'], ['5:15 PM', 'Lamp lighting, welcome song', 'Chief guest seated by 5:10'], ['5:25 PM', 'Principal’s annual report', 'Seven minutes, with photographs'], ['5:35 PM', 'Primary performances', 'Youngest first'], ['6:15 PM', 'Prizes, part one, and the chief guest’s words', 'Academics'], ['6:35 PM', 'Senior performances and the play', 'The longest item goes here'], ['7:20 PM', 'Prizes, part two', 'Sports and arts'], ['7:35 PM', 'Vote of thanks and national anthem', 'Then students leave class by class']])}
<h2>Eight-week checklist</h2>
${check('Week 8: date, budget, hall or ground, and the five teachers in charge', 'Week 7: theme and one item for each class; invite the chief guest in writing', 'Week 6: auditions, music tracks and costume list', 'Week 5: sound, lights, chairs and any local permission for loudspeakers', 'Week 4: final prize list, checked by class teachers', 'Week 3: send the invitation to parents and ask for numbers', 'Week 2: full run without costumes; time every item', 'Week 1: full run in costume; send reporting times class by class', 'The day: first-aid box, water, printed running order for every teacher, a dismissal plan')}
<h2>Simple anchoring lines</h2>
${say('Good evening. For eight weeks our corridors have sounded like a music room. Tonight you will find out why.')}
${say('अगली प्रस्तुति उन बच्चों की है जिन्होंने अभ्यास में सबसे ज़्यादा हँसाया। आइए, स्वागत करें कक्षा दो का।', true)}
<h2>Invitation wording</h2>
${say('The Principal, staff and students request the pleasure of your company at our Annual Day on Friday, 17 December at 5:15 PM. Gates open at 4:45 PM. Kindly be seated by 5:10 PM.')}
<p>Show the student reporting time and the parent entry time as two separate items. That one change prevents most of the calls to the school office. Add the name and post of the chief guest, the number of family members allowed and the gate to use.</p>
${qa(['How many chairs should we plan?', 'Ask. A reply form with a headcount gives a far better number than guessing from the student roll. Keep a few extra rows for grandparents who decide late.'], ['How do we tell parents about a change on the day?', 'With a printed card you cannot. With an online invitation you change the time once and the same link shows the new time; then post one line in the class group.'])}`,
    links: [['/occasions/education/school-annual-day', 'School annual day invitation designs'], ['/occasions/education', 'All school and college invitations'], ['/online-rsvp', 'How online RSVP counts your guests']]
  },
  {
    slug: 'school-farewell-party-ideas', topic: 'School & preschool', occ: ['school-farewell', 'college-farewell', 'freshers-party'],
    title: 'School Farewell Party Ideas: Themes, Games & Invitation · NYOTLY',
    h1: 'School Farewell Party: Ideas, Programme and Invitation',
    description: 'Ideas for a Class 10, Class 12 or college farewell: themes, games that include quiet students, titles that are kind, a three-hour programme and invitation wording.',
    lede: 'A good farewell needs three things: time for seniors to talk, one shared activity everyone joins, and something to take home. The dance floor comes last.',
    published: D,
    body: `<h2>Farewell themes that are easy to dress for</h2>
${ul('<b>Retro Bollywood:</b> polka dots, scarves, old film posters with teachers’ faces', '<b>Black and gold:</b> formal, simple, looks good in photographs', '<b>Indian evening:</b> sarees, kurtas, marigolds and fairy lights', '<b>Airport departures:</b> boarding-pass invitations, a “gates” board for future plans', '<b>First day, last day:</b> a photograph from the first year beside one from today', '<b>Our old classroom:</b> school bags, chalk, tiffin and the class timetable')}
<h2>A three-hour programme</h2>
${table(['Time', 'What happens'], [['First 20 minutes', 'Welcome drink, photo corner, seniors sign a shirt or a wall'], ['Next 10 minutes', 'Welcome by juniors and a few words from the principal'], ['Next 40 minutes', 'Two songs, one skit about school life, one teacher’s performance'], ['Next 30 minutes', 'Games in mixed teams'], ['Next 20 minutes', 'Memories: a slideshow and three seniors who speak for two minutes each'], ['Next 15 minutes', 'Titles and small gifts'], ['Last 45 minutes', 'Dinner and dancing']])}
<h2>Games that include quiet students</h2>
${ul('<b>Whose baby photo?</b> Guess the senior from a childhood picture', '<b>Teacher’s favourite line:</b> match the sentence to the teacher', '<b>Letter to myself:</b> everyone writes one, and the school posts them a year later', '<b>One-minute challenge:</b> pack a school bag, tie a tie, find a page')}
<h2>How do you write farewell titles that nobody regrets?</h2><p>Praise a habit, never a body, a marks record or a relationship. “Always has a spare pen” is better than anything that needs explaining to a parent. Let one teacher read the whole list first.</p>
<h2>Invitation wording</h2>
${say('You taught us where to sit, whom to ask and which samosas to buy. Before you go, give us one evening. Class 11 invites Class 12 to their farewell on Saturday, 6 February, 5 PM, in the school hall. Dress: retro.')}
${say('यह विदाई नहीं, एक नई शुरुआत है। कक्षा ग्यारह की ओर से आप सभी को स्नेहपूर्वक आमंत्रण।', true)}
${qa(['What should the invitation say?', 'Date, start and finish time (parents ask about the finish), venue, theme, whether phones are allowed, and a last date to reply so that food can be ordered.'], ['What is a good low-cost gift?', 'A class photograph with everyone’s signature on the back. It costs little and it is kept.'])}`,
    links: [['/occasions/education/school-farewell', 'School farewell invitation designs'], ['/occasions/education/college-farewell', 'College farewell invitations'], ['/create-your-own-invitation', 'Design your own farewell invitation']]
  },
  {
    slug: 'office-annual-function-planning', topic: 'Office & business', occ: ['annual-function', 'awards-night', 'corporate-party'],
    title: 'Office Annual Function: Ideas, Agenda and Invitation · NYOTLY',
    h1: 'Office Annual Function: Ideas, Agenda and Invitation',
    description: 'Plan an office annual function or awards night: a four-hour agenda, ideas beyond speeches, an owner for each job, invitation wording and what to ask in the RSVP.',
    lede: 'Keep speeches under thirty minutes in total, serve food before people are hungry, and collect three answers in the RSVP: coming or not, food preference, and transport.',
    published: D,
    body: `<h2>A four-hour evening agenda</h2>
${table(['Time', 'Item', 'Length'], [['6:30 PM', 'Registration, tea and photographs', '45 min'], ['7:15 PM', 'Welcome and the year in pictures', '15 min'], ['7:30 PM', 'Leadership address', '15 min'], ['7:45 PM', 'Awards, first half', '20 min'], ['8:05 PM', 'Team performances', '35 min'], ['8:40 PM', 'Awards, second half, and long-service honours', '20 min'], ['9:00 PM', 'Dinner, music, dancing', '90 min']])}
<h2>Ideas that are better than another speech</h2>
${ul('<b>Thank the unseen:</b> an award for the people others depend on, chosen by colleagues', '<b>Families for the first hour:</b> children enjoy the photo corner and leave before late dinner', '<b>A wall of small wins:</b> one card from each team, up all evening', '<b>Department food stalls:</b> each team brings one dish from home', '<b>Five-minute founders’ story:</b> one honest story from the early days')}
<h2>Who should own what?</h2>
${table(['Job', 'Decides', 'By when'], [['Venue and food', 'Hall, menu, seating, power backup', '6 weeks before'], ['Stage and sound', 'Screen, microphones, music licence, rehearsal', '4 weeks before'], ['Awards', 'Categories, jury, trophies, spelling of names', '3 weeks before'], ['Guests', 'Invitation, replies, entry list', '3 weeks before'], ['Travel', 'Cabs, parking, safe late-night travel', '1 week before']])}
<h2>Invitation wording</h2>
${say('A year of early calls, late fixes and good tea deserves an evening off. You are invited to our Annual Function on Friday, 26 March at 6:30 PM, The Grand Hall, Pune. Please reply by 15 March with your meal choice.')}
<p>For clients and senior guests, write a more formal line and give the host’s name and designation. Mention dress, whether families are invited, and the finishing time.</p>
<h2>What to ask in the RSVP</h2>
${check('Attending, and how many people if families are invited', 'Vegetarian, non-vegetarian, vegan or Jain meal', 'Do you need transport home?', 'Any access need, such as a wheelchair or a seat near the door')}
${qa(['Is an online invitation formal enough for an office event?', 'Yes, if the design is restrained and the wording is correct. It also gives you one entry list, a meal count and QR passes at the door, which an email or a PDF does not.'], ['How early should we invite people?', 'Three to four weeks for employees; five to six weeks for clients, board members or anyone who has to travel.'])}`,
    links: [['/occasions/corporate/annual-function', 'Annual function invitation designs'], ['/occasions/corporate/awards-night', 'Awards night invitations'], ['/occasions/corporate', 'All corporate invitations']]
  },
  {
    slug: 'shop-opening-ceremony-plan', topic: 'Office & business', occ: ['shop-opening', 'office-inauguration', 'restaurant-opening', 'showroom-launch'],
    title: 'Shop Opening Ceremony: Plan, Checklist & Invitation · NYOTLY',
    h1: 'Shop Opening Ceremony: Plan, Checklist and Invitation',
    description: 'Plan the opening of a shop, office, showroom or restaurant: puja and ribbon cutting in order, a two-week checklist, guest groups and invitation messages.',
    lede: 'Hold the puja with family in the morning and open to customers later the same day. Two short gatherings are calmer than one crowded one, and customers see a shop that is ready.',
    published: D,
    body: `<h2>What is the order of an opening ceremony?</h2>
${table(['When', 'What', 'Who'], [['Morning, at the muhurat', 'Ganesh puja, Lakshmi puja or your own prayer', 'Family, partners, staff'], ['After the puja', 'First bill or first entry in the books', 'The eldest member or first customer'], ['Late afternoon', 'Ribbon cutting and a two-minute welcome', 'Chief guest, neighbours, press if any'], ['For the next two hours', 'Guests look around, snacks, photographs', 'Customers and friends'], ['Evening', 'Doors open to everyone', 'The neighbourhood']])}
<h2>Two-week checklist</h2>
${check('Day 14: confirm the muhurat with your priest and the chief guest’s time', 'Day 12: signboard, lights and billing system working', 'Day 10: send invitations to family, suppliers, neighbours and first customers', 'Day 7: order flowers, prasad, snacks, ribbon and scissors', 'Day 5: train staff on prices, returns and where things are', 'Day 3: put your shop on Google Maps and test the link', 'Day 1: clean, stock the shelves, keep change and a second payment method', 'The day: one person greets, one person bills, one person handles photographs')}
<h2>Whom to invite</h2>
${ul('<b>Neighbouring shops,</b> before anyone else. They send you customers and lend you a ladder', '<b>Suppliers and the people who built the shop,</b> including the carpenter and the electrician', '<b>Friends and family,</b> mainly for the puja', '<b>Likely customers,</b> for the evening, with opening hours')}
<h2>Invitation wording</h2>
${say('With your good wishes we are opening Meera Home Store on Sunday, 14 March. Puja at 9:30 AM, ribbon cutting at 5:00 PM. Please come, look around and have tea with us.')}
${say('ईश्वर की कृपा और आप सबके स्नेह से हम अपने नए प्रतिष्ठान का शुभारंभ कर रहे हैं। आपकी उपस्थिति प्रार्थनीय है।', true)}
${qa(['Should an offer go on the invitation?', 'Keep the invitation warm and put the offer on one small line, with its dates and conditions. An invitation that is mostly an advertisement gets forwarded less.'], ['How do guests find a new shop?', 'Send a map link and name a landmark everybody knows. New addresses often do not appear correctly in map searches for the first few days.'])}`,
    links: [['/occasions/housewarming/shop-opening', 'Shop opening invitation designs'], ['/occasions/housewarming/office-inauguration', 'Office inauguration invitations'], ['/occasions/housewarming/restaurant-opening', 'Restaurant opening invitations']]
  },
  {
    slug: 'sangeet-night-planning', topic: 'Weddings & anniversaries', occ: ['sangeet', 'mehendi', 'haldi'],
    title: 'Sangeet Night Plan: Running Order, Ideas & Invitation · NYOTLY',
    h1: 'Sangeet Night: Running Order, Ideas and Invitation',
    description: 'Plan a sangeet that does not run late: a three-hour running order, performance ideas for every age, a sound checklist, a four-week plan and invitation wording.',
    lede: 'Plan eight to ten performances of three minutes each, serve dinner in the middle rather than at the end, and ask one cousin who is not dancing to run the list.',
    published: D,
    body: `<h2>A three-hour running order</h2>
${table(['Time', 'Item'], [['7:30 PM', 'Guests arrive, dholak or soft music, snacks'], ['8:00 PM', 'Welcome by the hosts and a Ganesh vandana'], ['8:10 PM', 'Grandparents and children first'], ['8:30 PM', 'Family of one side, then the other, turn by turn'], ['9:00 PM', 'Dinner opens; one singer or a playlist continues'], ['9:30 PM', 'Friends’ performances and a game with the couple'], ['9:50 PM', 'The couple’s dance'], ['10:00 PM', 'Dance floor, within local sound rules']])}
<p>In India, loudspeakers outdoors are generally not permitted from 10 PM to 6 AM, though states can allow later hours on certain days. Ask the venue what applies on your date.</p>
<h2>Performance ideas for every age</h2>
${ul('<b>Then and now:</b> parents dance to a song from their own wedding year', '<b>How they met:</b> four short songs that tell the story, one minute each', '<b>Antakshari with teams mixed</b> across both families', '<b>Dadi’s song:</b> a folk song from home, with words on the screen so all can join', '<b>Children’s minute:</b> one easy song with one easy step', '<b>Surprise from far away:</b> a video from relatives who cannot travel')}
<h2>Four-week plan</h2>
${check('Week 4: collect names of performers and one song each', 'Week 3: cut every track to three minutes and put them in one folder', 'Week 2: share practice videos; send guests the date, dress and map', 'Week 1: final order; one person holds all tracks on two devices', 'The day: sound check two hours before, stage marks, water, safety pins')}
<h2>Invitation wording</h2>
${say('Two families, one dance floor. Join us for the sangeet of Rhea and Arnav on Thursday, 11 February from 7:30 PM. Wear something you can dance in.')}
${say('ढोलक की थाप पर, अपनों के साथ। संगीत संध्या में आपका स्वागत है।', true)}
<p>If the sangeet is part of a longer wedding, show each function with its own time, venue and dress code on one invitation, and let guests reply for each function. The number at the sangeet is rarely the number at the wedding.</p>
${qa(['How many performances are enough?', 'Eight to ten. At three minutes each with a short gap, that is about forty-five minutes on stage, split by dinner.'], ['Do we need an anchor?', 'Two friends, one from each side, are usually better than a hired anchor. Give them names, relations and how to pronounce them.'])}`,
    links: [['/occasions/wedding/sangeet', 'Sangeet invitation designs'], ['/blog/plan-multiple-wedding-functions', 'Planning many wedding functions'], ['/occasions/wedding', 'All wedding invitations']]
  },
  {
    slug: 'wedding-anniversary-party-ideas', topic: 'Weddings & anniversaries', occ: ['silver-jubilee', 'golden-jubilee', 'wedding-anniversary', 'vow-renewal'],
    title: '25th & 50th Anniversary Party Ideas and Invitation · NYOTLY',
    h1: '25th and 50th Anniversary Party: Ideas and Invitation',
    description: 'Ideas for a parents’ silver or golden jubilee: a relaxed programme, memories to collect, planning a surprise, a checklist and invitation wording.',
    lede: 'The best jubilee parties are built around the couple’s own people and photographs. Collect the memories first; choose the hall and the cake after that.',
    published: D,
    body: `<h2>What to do at a silver or golden jubilee</h2>
${ul('<b>The second varmala:</b> the couple exchange garlands again, and grandchildren carry them in', '<b>One photograph for each year,</b> in order, along a wall or a string of lights', '<b>The original menu:</b> two dishes from the wedding lunch, if someone remembers', '<b>Letters:</b> ask twenty people for ten lines each and read out three', '<b>The wedding album, retaken:</b> the same poses with whoever is present', '<b>A blessing or puja in the morning,</b> dinner with friends in the evening')}
<h2>A gentle programme</h2>
${table(['Part', 'Length', 'Good to know'], [['Welcome and tea', '30 min', 'Chairs with backs, near the stage'], ['Garlands and cake', '15 min', 'Do it early, while elders are fresh'], ['Photo story', '10 min', 'Not more than forty pictures'], ['Three people speak', '10 min', 'A friend, a child, a grandchild'], ['Dinner with old songs', '90 min', 'Keep the music low enough to talk']])}
<h2>How to keep it a surprise</h2><p>Tell the couple about a small family dinner on the same date so they keep the evening free and dress well. Give guests a time thirty minutes earlier than the couple’s, and write “It is a surprise” in the first line of the invitation, not the last.</p>
<h2>Five-week checklist</h2>
${check('Week 5: guest list from an old phone book and the wedding album', 'Week 4: venue without stairs, and the date', 'Week 3: send the invitation; ask guests for one old photograph', 'Week 2: menu with a soft, low-spice option', 'Week 1: photo story, garlands, cake, someone to drive elders home')}
<h2>Invitation wording</h2>
${say('Twenty-five years, two children, one very old scooter. Please join us as our parents, Sunita and Prakash, celebrate their silver jubilee on Sunday, 9 May, 7 PM.')}
${say('माता-पिता के विवाह की पचासवीं वर्षगाँठ पर आपका आशीर्वाद और साथ चाहिए। सपरिवार पधारें।', true)}
${qa(['Which year is which jubilee?', 'The 25th anniversary is the silver jubilee, the 50th is the golden jubilee and the 60th is usually called the diamond jubilee.'], ['Should we ask guests not to bring gifts?', 'If you prefer that, say it kindly: “Your blessings are the gift; please bring an old photograph instead.”'])}`,
    links: [['/occasions/wedding/silver-jubilee', 'Silver jubilee invitations'], ['/occasions/wedding/golden-jubilee', 'Golden jubilee invitations'], ['/occasions/wedding/wedding-anniversary', 'Anniversary party invitations']]
  },
  {
    slug: 'milestone-birthday-ideas-for-parents', topic: 'Birthdays & baby', occ: ['60th-birthday', '50th-birthday', 'surprise-birthday'],
    title: '50th & 60th Birthday Ideas for Mum or Dad · NYOTLY',
    h1: 'A 50th or 60th Birthday for Mum or Dad: Ideas and Invitation',
    description: 'Ideas for a parent’s 50th or 60th birthday: five party styles compared, a two-and-a-half-hour programme, surprise tips, Shashtipoorthi notes and wording.',
    lede: 'Start with who your parent would most like to see, not with a theme. Six old friends in one room will be remembered longer than any decoration.',
    published: D,
    body: `<h2>Which kind of party suits them?</h2>
${table(['Style', 'Suits a parent who', 'Guests'], [['Lunch at home', 'Likes calm, good food and going to bed on time', '15 to 30'], ['Old friends’ reunion', 'Still talks about college or the first job', '20 to 40'], ['Puja and family meal', 'Wants blessings before cake', '30 to 80'], ['Dinner and music', 'Sings at every gathering', '50 to 120'], ['A short trip', 'Would rather not have a party at all', '6 to 12']])}
<h2>Ideas worth the effort</h2>
${ul('<b>Sixty small things:</b> sixty notes from sixty people, in one box', '<b>The newspaper of the day:</b> a front page about their life, written by the family', '<b>A table for every decade,</b> with photographs, songs and food of that time', '<b>Someone unexpected:</b> a school friend, a teacher, a first colleague', '<b>Their own recipe</b> cooked by the children, however it turns out')}
<h2>A programme of two and a half hours</h2>
${table(['Part', 'Length'], [['Arrival, snacks, looking at photographs', '40 min'], ['Cake or puja, and blessings from elders', '15 min'], ['A film or slideshow made by the family', '8 min'], ['Two short speeches and one from the birthday person', '12 min'], ['Lunch or dinner, songs on request', '75 min']])}
<h2>What is Shashtipoorthi or Shashtyabdapoorthi?</h2><p>It is a ceremony held by many families, especially in South India, when a person completes sixty years. It commonly includes a havan and the couple renewing their marriage vows in front of their children. Customs and the exact day differ, so ask your family priest before printing or sharing a time.</p>
<h2>Invitation wording</h2>
${say('Papa turns sixty and still refuses to slow down. Help us make him sit for one evening. Dinner on Saturday, 17 April, 7:30 PM. It is a surprise, so please do not call him.')}
${say('हमारी माँ के साठवें जन्मदिन पर आप सपरिवार पधारें और उन्हें अपना आशीर्वाद दें।', true)}
${qa(['How do we find their old friends?', 'Begin with one person from each stage of life and ask each for two more names. Personal invitation links help here, because every friend is greeted by name.'], ['What do guests need to know?', 'Date, time, map, whether it is a surprise, dress, a phone number for the family and whether you would like photographs or a few written lines beforehand.'])}`,
    links: [['/occasions/birthday/60th-birthday', '60th birthday invitations'], ['/occasions/birthday/50th-birthday', '50th birthday invitations'], ['/guides/birthday-invitation-wording', 'Birthday invitation wording']]
  },
  {
    slug: 'baby-shower-godh-bharai-plan', topic: 'Birthdays & baby', occ: ['godh-bharai', 'baby-shower', 'seemantham', 'valaikappu'],
    title: 'Godh Bharai & Baby Shower Plan: Programme and Games · NYOTLY',
    h1: 'Godh Bharai or Baby Shower: Programme, Games and Invitation',
    description: 'Plan a Godh Bharai, Seemantham or baby shower around the mother’s comfort: a two-hour programme, thali list, gentle games and invitation wording.',
    lede: 'Two hours, a comfortable chair, food she actually likes, and an easy way to leave early. Plan around the mother first and the photographs second.',
    published: D,
    body: `<h2>One celebration, many names</h2>
${table(['Name', 'Where it is common', 'Often includes'], [['Godh Bharai', 'North India', 'Fruit, sweets and gifts placed in the mother’s lap'], ['Shaad', 'Bengal', 'A meal of the mother’s favourite dishes'], ['Dohale Jevan', 'Maharashtra', 'Flower jewellery, songs and special food'], ['Seemantham', 'South India', 'Puja, mantras and blessings'], ['Valaikappu', 'Tamil Nadu', 'Glass bangles put on by the women of the family'], ['Baby shower', 'Cities everywhere', 'Cake, games and gifts']])}
<p>The month and the rituals differ between families. Many hold it in the seventh month; some do not hold it at all, or keep it private. Ask the elders and, about travel and long sitting, the doctor.</p>
<h2>A two-hour programme</h2>
${table(['Minutes', 'What happens'], [['0 to 20', 'Guests settle; juice and light snacks'], ['20 to 35', 'Tilak, aarti and a short blessing'], ['35 to 60', 'Godh or bangles, with songs'], ['60 to 80', 'One or two sitting games'], ['80 to 120', 'Lunch; the mother eats first']])}
<h2>For the thali</h2>
${check('Haldi, kumkum, rice and a diya kept away from fabrics', 'Coconut, five fruits and dry fruits', 'Sweets the mother can eat', 'Bangles, a saree or dupatta, flowers without a strong smell')}
<h2>Gentle games</h2>
${ul('<b>Name from A to Z:</b> one baby name for each letter, in two minutes', '<b>Whose lullaby?</b> Hum it; others guess', '<b>Letters for later:</b> each guest writes a line for the child to read at eighteen', '<b>Guess the grandparent</b> from baby photographs')}
<p>Avoid games that guess the size of the mother, and avoid guessing whether it is a boy or a girl. Finding out or revealing the sex of a baby before birth is against the law in India.</p>
<h2>What should the invitation say?</h2>
${say('A little one is on the way, and Kavya would love her favourite people around her. Please join us for her Godh Bharai on Sunday, 7 March, 11 AM to 1 PM, followed by lunch.')}
<p>Add the finishing time, seating on chairs or the floor, the colour of the day if there is one, and a name to call who is not the mother. More examples are in <a href="/blog/godh-bharai-invitation-messages">Godh Bharai messages</a>.</p>`,
    links: [['/occasions/baby/godh-bharai', 'Godh Bharai invitation designs'], ['/occasions/baby/baby-shower', 'Baby shower invitations'], ['/blog/baby-shower-invitation-wording', 'Baby shower wording']]
  },
  {
    slug: 'garba-night-planning', topic: 'Festivals & society events', occ: ['garba', 'dandiya', 'navratri'],
    title: 'Society Garba Night: Plan, Checklist and Invitation · NYOTLY',
    h1: 'Garba Night for a Society or Office: Plan and Invitation',
    description: 'Plan a safe, happy garba or dandiya night: space and circles, a three-hour programme, permissions, passes, a committee checklist and invitation wording.',
    lede: 'Decide the number of dancers from the size of the ground, begin with aarti, start slowly and get faster, and use passes at the gate so the ground never becomes too full.',
    published: D,
    body: `<h2>A three-hour programme</h2>
${table(['Time', 'What happens'], [['7:00 PM', 'Gates open, passes checked, snacks'], ['7:20 PM', 'Aarti of Maa Durga or Maa Amba'], ['7:40 PM', 'Slow garba in circles; beginners join the outer circle'], ['8:30 PM', 'Break: water, prizes for children'], ['8:45 PM', 'Faster garba'], ['9:20 PM', 'Dandiya raas'], ['9:50 PM', 'Best dress and best circle, closing aarti']])}
<h2>Committee checklist</h2>
${check('Written permission from the society, and local permission for loudspeakers and hours', 'A flat, dry ground with the centre kept free for the mandap or diya', 'Two exits, one always open; a first-aid table; drinking water on both sides', 'Lights over the ground and over the parking', 'Dandiya sticks given out only for raas, away from small children', 'Shoes: one marked place, with someone looking after it', 'Volunteers with a badge: gate, water, stage, lost children')}
<h2>Ideas for a better evening</h2>
${ul('<b>A thirty-minute class</b> the evening before for people who do not know the steps', '<b>One circle for families</b> with children and grandparents, slower and near the seats', '<b>Colour of the night,</b> told a week before', '<b>Prizes for joining in,</b> not only for costumes', '<b>Food by residents,</b> with fasting food marked clearly')}
<h2>Passes and headcount</h2><p>Ask every flat to reply with the number of people for each night. Send each family its own link, and check a QR pass at the gate. You will know how many plates to order, and you will not need a paper list in the dark.</p>
<h2>Invitation wording</h2>
${say('Nine nights, one ground, all our neighbours. Come and dance on Saturday, 2 October from 7 PM on the central lawn. Aarti at 7:20. Please bring your family pass.')}
${say('माँ अंबे की आराधना और गरबे की रात। आप सपरिवार सादर आमंत्रित हैं।', true)}
${qa(['What is the difference between garba and dandiya?', 'Garba is danced in circles with claps and turns, usually around a lamp or an image of the goddess. Dandiya raas is danced in pairs or lines with sticks, usually after the garba.'], ['Which nights are best for a society?', 'The weekend within Navratri brings the most families. If you hold only one night, avoid Ashtami evening unless you know that most families finish their puja early.'])}`,
    links: [['/occasions/festivals/garba', 'Garba night invitations'], ['/occasions/festivals/dandiya', 'Dandiya invitations'], ['/occasions/community', 'Community event invitations']]
  },
  {
    slug: 'diwali-party-at-home', topic: 'Festivals & society events', occ: ['diwali', 'lakshmi-puja', 'house-party'],
    title: 'Diwali Party at Home: Ideas, Menu Plan & Invitation · NYOTLY',
    h1: 'A Diwali Party at Home: Ideas, Plan and Invitation',
    description: 'Host a Diwali party without spending it in the kitchen: an evening plan, food to make ahead, games, diya safety and invitation wording.',
    lede: 'Choose an evening in the week before Diwali rather than the day itself, invite for a fixed three hours, and serve food that can be eaten standing up.',
    published: D,
    body: `<h2>A simple evening plan</h2>
${table(['Time', 'What happens'], [['7:00 PM', 'Guests light one diya each as they arrive'], ['7:20 PM', 'Snacks and chaat, music low'], ['8:00 PM', 'Games in two rooms: cards in one, families in the other'], ['9:00 PM', 'Dinner'], ['9:45 PM', 'Sweets, tea and a small gift at the door']])}
<h2>Food you can make ahead</h2>
${ul('<b>The day before:</b> chutneys, namkeen, dahi for chaat, one sweet', '<b>In the morning:</b> chole, pulao masala, kebab or tikki mixture', '<b>At the party:</b> only frying, warming and putting together', '<b>Mark clearly:</b> Jain food, food with nuts, food for people who are fasting')}
<h2>Games for a mixed crowd</h2>
${ul('<b>Teen patti with matchsticks</b> or tokens instead of money', '<b>Tambola with festival words</b> in place of numbers', '<b>Rangoli in pairs:</b> one describes, one draws', '<b>Whose memory?</b> Guests write one Diwali memory; others guess who')}
<h2>Safety around diyas</h2>
${check('Keep diyas on trays, away from curtains, dupattas and doorways', 'Give children battery lights for the floor', 'Keep a bucket of water or sand near the door', 'Follow local rules on crackers, and keep pets indoors')}
<h2>Invitation wording</h2>
${say('The lights are up, the kaju katli is hidden, and we are ready for you. Diwali party at ours on Saturday, 23 October, 7 to 10 PM. Wear something bright. Children very welcome.')}
${say('दीपों का उत्सव, अपनों का साथ। हमारे घर दीपावली मिलन में आप सपरिवार आमंत्रित हैं।', true)}
${qa(['Do I need an RSVP for a house party?', 'Yes, if you are cooking. A yes, a number and a food preference, one week before, are enough.'], ['What should the invitation mention?', 'Start and finish time, flat number and parking, whether children are invited, whether there will be cards, and “no gifts, please” if you mean it.'])}`,
    links: [['/occasions/festivals/diwali', 'Diwali invitation designs'], ['/occasions/puja/lakshmi-puja', 'Lakshmi Puja invitations'], ['/occasions/festivals', 'All festival invitations']]
  },
  {
    slug: 'how-to-choose-online-invitation', topic: 'Choosing an invitation', occ: [],
    title: 'Image, PDF, Video or Website Invitation: Which to Choose · NYOTLY',
    h1: 'Image, PDF, Video or Website: Which Online Invitation Should You Choose?',
    description: 'A fair comparison of image, PDF, video and website invitations for Indian events: what each does well, where it falls short, and which one suits your guests.',
    lede: 'Send an image for a small, simple gathering. Choose a website invitation when guests need directions, several functions or a reply. Choose a video when the feeling matters more than the details.',
    published: D,
    body: `<h2>The four kinds, side by side</h2>
${table(['', 'Image', 'PDF', 'Video', 'Website'], [['Best for', 'A small party', 'A formal letter or many pages', 'A teaser or save the date', 'Weddings and events with replies'], ['Opens in WhatsApp chat', 'Yes, at once', 'As a file', 'Yes, plays in chat', 'As a link'], ['Tap for map or calendar', 'No', 'Possible, often missed', 'No', 'Yes'], ['Guests can reply on it', 'No', 'No', 'No', 'Yes'], ['Change it after sending', 'Send again', 'Send again', 'Make and send again', 'Change once, same link'], ['Works without internet', 'Yes, once saved', 'Yes, once saved', 'Yes, once saved', 'No'], ['Easy to print', 'Yes', 'Yes', 'No', 'Not the same as a card']])}
<h2>When is a free image enough?</h2><p>For one event, one place, close friends and no need to count people, a free image from a design app is a sensible choice. You do not need to pay for an invitation website for eight people and a pizza.</p>
<h2>When is a website invitation worth paying for?</h2>
${check('You have more than one function, with different times or places', 'You need a headcount or meal choices for a caterer', 'Guests are coming to a place they do not know', 'Details may still change', 'You want each family greeted by name', 'You would like passes or check-in at the door')}
<h2>Questions to ask before you buy any online invitation</h2>
${ul('Is the price for one event, or a monthly plan?', 'Can I see the whole design before I pay?', 'Can I correct a mistake after sending it, and does that cost more?', 'How long does it stay online?', 'Do guests have to install an app or log in to reply?', 'Who can see my guests’ phone numbers?', 'Will the music start by itself? In a meeting, that matters.')}
<h2>Where NYOTLY fits</h2><p>NYOTLY makes invitation websites, and a <a href="/free-pdf-invitation">free PDF invitation</a> that carries a small NYOTLY mark. It also makes <a href="/video-invitation">video invitations</a> (₹499, free preview first). An invitation website costs, once per event: ₹1999 for corporate events and big school functions, concerts and launches; ₹999 for a wedding (₹2100 for the complete Nyota Wedding website); ₹499 for most other occasions; ₹299 for small events and regional festivals. Every design can be previewed free before paying, guests reply without an app or a login, and you can edit after sharing. You can choose a ready design or <a href="/create-your-own-invitation">design your own</a>, or ask our <a href="/wedding-card-designer">wedding card designers</a> to make one from scratch (₹4999).</p>
<h2>Can you use two kinds together?</h2><p>Many families do. Print a few cards for elders and the first card for the temple, send a picture or a short video in the family group, and put the website link under it for the map, functions and reply. A printed card can also carry a QR code to the same link.</p>`,
    links: [['/invitations', 'See every invitation design'], ['/pricing', 'Prices and what is included'], ['/blog/digital-vs-traditional-wedding-cards', 'Digital or printed wedding cards']]
  }
];
