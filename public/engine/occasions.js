// The kinds of celebration a design can belong to (config.occasion): one list for the website, the server and the scripts.
// key → [catalogue category (database slug), full label, short label, picture category]
export const OCC = {
  wedding: ['wedding', 'Wedding', 'Wedding'],
  engagement: ['wedding', 'Engagement & Couples', 'Engagement'],
  anniversary: ['wedding', 'Anniversary', 'Anniversary'],
  birthday: ['birthday', 'Birthday', 'Birthday'],
  housewarming: ['housewarming', 'Housewarming', 'New home'],
  puja: ['puja', 'Religious & Puja', 'Religious'],
  festivals: ['festivals', 'Festival', 'Festivals'],
  'baby-shower': ['baby', 'Baby Celebration', 'Baby'],
  education: ['education', 'School & College', 'School'],
  corporate: ['corporate', 'Corporate Event', 'Corporate'],
  parties: ['parties', 'Party', 'Parties'],
  entertainment: ['entertainment', 'Show & Event', 'Shows'],
  achievements: ['achievements', 'Achievement', 'Achievements'],
  community: ['community', 'Community Event', 'Community'],
  seasonal: ['seasonal', 'Seasonal Celebration', 'Seasonal'],
  'religions-international': ['religions-international', 'Faith Ceremony', 'Faiths'],
  personal: ['personal', 'Special Occasion', 'Personal'],
  christmas: ['christmas', 'Christmas', 'Christmas'],
  'new-years-eve': ['new-years-eve', 'New Year’s Eve', 'New Year’s Eve']
};
export const categoryOf = k => OCC[k]?.[0] || k;
/* Occasions a visitor also looks for under a second category (a nikah is filed with weddings and belongs to faith ceremonies too). */
const ALSO = Object.entries({
  achievements: 'award-ceremony book-launch graduation-party',
  "religions-international": 'anand-karaj baptism buddhist-wedding christian-wedding church-wedding interfaith-wedding jain-wedding nikah walima',
  community: 'blood-donation-camp society-annual-function',
  personal: 'custom-occasion memorial-gathering pet-birthday save-the-date thank-you-gathering',
  seasonal: 'fathers-day halloween international-womens-day mothers-day new-years-day valentines-day-celebration'
}).reduce((m, [c, l]) => { l.split(' ').forEach(s => m.set(s, c)); return m; }, new Map());
/** Is this design (occasion or category, plus `for`) part of a category? */
export const inCategory = (d, cat) => (d.category || categoryOf(d.occasion)) === cat || (d.for || []).some(s => ALSO.get(s) === cat);
export const labelOf = k => OCC[k]?.[1] || 'Celebration';
/** What a design is for, in a word or two: "Ram Navami" for a design made for one occasion, else its kind of celebration. */
export const tagOf = d => (d.for?.length && (d.kind || d.titleSuffix || '').replace(/\s*invitation$/i, '')) || labelOf(d.occasion);
