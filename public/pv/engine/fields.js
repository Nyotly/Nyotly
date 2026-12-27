// Shared editor fields that every template can reuse (keeps options consistent across designs).

export const TIMER_STYLES = [['classic', 'Classic numbers'], ['flip', 'Flip cards'], ['rings', 'Progress rings'], ['minimal', 'Minimal line'], ['flap', 'Split-flap (airport board)']];

/** Countdown section: choose how the timer looks. */
export const countdownStyleField = { key: 'style', label: 'Timer style', type: 'select', default: 'classic', options: TIMER_STYLES };

/** Extra fields for each function/event (Mehendi, Sangeet, Wedding, Reception…). */
export const eventDesignFields = [
  { key: 'style', label: 'Card design', type: 'select', default: 'classic', options: [['classic', 'Classic card'], ['photo', 'Full photo'], ['arch', 'Arched photo frame'], ['minimal', 'Minimal']] },
  { key: 'tone', label: 'Colour', type: 'select', default: 'auto', options: [['auto', 'Automatic (by function)'], ['mehendi', 'Mehendi green'], ['haldi', 'Haldi yellow'], ['sangeet', 'Sangeet violet'], ['wedding', 'Wedding red'], ['reception', 'Reception gold'], ['engagement', 'Engagement rose'], ['puja', 'Puja saffron'], ['theme', 'Design colours']] },
  { key: 'dressCode', label: 'Dress code (optional)', type: 'text', max: 80, placeholder: 'e.g. Shades of green' },
  { key: 'mapsUrl', label: 'Google Maps link (optional)', type: 'url' }
];

/** Section-level options for the events section. */
export const eventLayoutFields = (layout = 'spotlight') => [
  { key: 'layout', label: 'Layout', type: 'select', default: layout, options: [['spotlight', 'A card for each function'], ['timeline', 'Compact timeline']] },
  { key: 'timer', label: 'Countdown on each function', type: 'select', default: 'minimal', options: [['none', 'No countdown'], ...TIMER_STYLES] }
];
export const countdownStyle = (style = 'classic') => ({ ...countdownStyleField, default: style });

/** Function name → colour family (used when tone is "auto"). */
export function toneFor(name, tone) {
  if (tone && tone !== 'auto') return tone;
  const n = String(name || '').toLowerCase();
  if (/mehe?n?di|mehndi|henna/.test(n)) return 'mehendi';
  if (/haldi|pithi|ubtan|mayra/.test(n)) return 'haldi';
  if (/sangeet|garba|dandiya|cocktail|dance|music/.test(n)) return 'sangeet';
  if (/reception|dinner|party/.test(n)) return 'reception';
  if (/engage|sagai|ring|roka|tilak|nichay/.test(n)) return 'engagement';
  if (/puja|pooja|ganesh|havan|satyanarayan|griha|path/.test(n)) return 'puja';
  if (/wedding|vivah|shaadi|phera|lagna|muhurt|kanyadaan|vidaai|vidai|nikah|baraat/.test(n)) return 'wedding';
  return 'theme';
}

/* ───── Shared optional sections (every design can offer them; each can be switched off) ───── */
export const ICON_OPTIONS = [['dress', 'Dress code'], ['parking', 'Parking'], ['stay', 'Stay / hotel'], ['transport', 'Travel'], ['weather', 'Weather'], ['food', 'Food'],
  ['kids', 'Children'], ['camera', 'Photos / unplugged'], ['clock', 'Timing'], ['accessible', 'Accessibility'], ['gift', 'Gifts'], ['diet', 'Food & allergies'], ['medical', 'Medical help'], ['essentials', 'Nearby essentials'], ['etiquette', 'Guest etiquette'], ['contact', 'Contact'], ['info', 'Other']];

export const sections = {
  invite: (label = 'Invitation card') => ({ key: 'invite', label, toggleable: true, fields: [
    { key: 'blessing', label: 'Blessing (optional)', type: 'text', max: 80, placeholder: '॥ श्री गणेशाय नमः ॥' },
    { key: 'hosts', label: 'Hosts / invited by', type: 'text', max: 140, placeholder: 'Mr. & Mrs. Sharma' },
    { key: 'request', label: 'Request line', type: 'textarea', max: 240 },
    { key: 'connector', label: 'Word between the names', type: 'text', max: 12, default: 'weds' },
    { key: 'message', label: 'Message', type: 'textarea', max: 400 }
  ]}),
  couple: (title = 'About the bride & groom') => ({ key: 'couple', label: 'About the couple', toggleable: true, fields: [
    { key: 'title', label: 'Heading', type: 'text', max: 60, default: title },
    { key: 'photoA', label: 'Photo — first name', type: 'image' },
    { key: 'bioA', label: 'About — first name', type: 'textarea', max: 200 },
    { key: 'photoB', label: 'Photo — second name', type: 'image' },
    { key: 'bioB', label: 'About — second name', type: 'textarea', max: 200 },
    { key: 'story', label: 'Your story (each new line becomes a paragraph)', type: 'textarea', max: 1200 }
  ]}),
  info: (title = 'Good to know') => ({ key: 'info', label: 'Guest details (dress code, parking…)', toggleable: true, fields: [
    { key: 'title', label: 'Heading', type: 'text', max: 60, default: title },
    { key: 'intro', label: 'Introduction', type: 'textarea', max: 240 },
    { key: 'items', label: 'Details', type: 'list', maxItems: 12, itemLabel: 'Detail', itemFields: [
      { key: 'icon', label: 'Icon', type: 'select', default: 'info', options: ICON_OPTIONS },
      { key: 'title', label: 'Title', type: 'text', max: 40, required: true, placeholder: 'e.g. Parking' },
      { key: 'text', label: 'Details', type: 'textarea', max: 300 }
    ]}
  ]}),
  contacts: (title = 'For any help') => ({ key: 'contacts', label: 'Contacts', toggleable: true, fields: [
    { key: 'title', label: 'Heading', type: 'text', max: 60, default: title },
    { key: 'items', label: 'People guests can call', type: 'list', maxItems: 6, itemLabel: 'Contact', itemFields: [
      { key: 'name', label: 'Name', type: 'text', max: 60, required: true },
      { key: 'role', label: 'Relation / role', type: 'text', max: 60, placeholder: 'e.g. Bride’s brother, Hospitality' },
      { key: 'phone', label: 'Phone number', type: 'phone', required: true, placeholder: '+91 98765 43210' },
      { key: 'whatsapp', label: 'Show a WhatsApp button', type: 'toggle', default: true }
    ]}
  ]}),
  faq: (title = 'Questions & answers') => ({ key: 'faq', label: 'Questions & answers', toggleable: true, fields: [
    { key: 'title', label: 'Heading', type: 'text', max: 60, default: title },
    { key: 'items', label: 'Questions', type: 'list', maxItems: 12, itemLabel: 'Question', itemFields: [
      { key: 'q', label: 'Question', type: 'text', max: 120, required: true },
      { key: 'a', label: 'Answer', type: 'textarea', max: 500 }
    ]}
  ]}),
  custom: () => ({ key: 'custom', label: 'Your own sections', toggleable: true, fields: [
    { key: 'items', label: 'Add anything else — a poem, travel plan, live stream, gift note…', type: 'list', maxItems: 8, itemLabel: 'Section', itemFields: [
      { key: 'title', label: 'Heading', type: 'text', max: 80, required: true },
      { key: 'text', label: 'Text', type: 'textarea', max: 1500 },
      { key: 'photo', label: 'Photo (optional)', type: 'image' },
      { key: 'linkLabel', label: 'Button text (optional)', type: 'text', max: 40, placeholder: 'e.g. Watch live' },
      { key: 'linkUrl', label: 'Button link (optional)', type: 'link', placeholder: 'https://…' }
    ]}
  ]})
};
