// NYOTLY Celebration Library — birthdays, housewarmings, pujas and other single-host celebrations.
// Reuses the permanent Wedding library sections (same keys, same fields, same renderers) and swaps the cover for a
// single-name version: the birthday star or the host family, with an optional line such as "turns 30" or "Griha Pravesh".
// Section keys and field keys never change once published; new fields are always optional.
import { WEDDING_SECTIONS, CUSTOM_SECTION } from './wedding.js';
import { DETAIL_SECTIONS, PAGE_SECTION } from './details.js';

export const CELEBRATION_LIBRARY_VERSION = 1;
const t = (key, label, max, extra = {}) => ({ key, label, type: 'text', max, ...extra });
const ta = (key, label, max, extra = {}) => ({ key, label, type: 'textarea', max, ...extra });

const cover = ({ nameLabel = 'Name', subtitleLabel = 'Line below the name', dateLabel = 'Date', timeLabel = 'Time' }) => ({
  key: 'cover', label: 'Main details', n: 2,
  fields: [
    t('partnerA', nameLabel, 30, { required: true }),
    t('partnerB', 'Second name (optional)', 30),
    t('subtitle', subtitleLabel, 60),
    t('heading', 'Line above the name', 80),
    ta('message', 'Invitation message', 300),
    { key: 'date', label: dateLabel, type: 'date', required: true },
    { key: 'time', label: timeLabel, type: 'time', required: true },
    t('city', 'City / location', 80),
    t('hashtag', 'Hashtag (optional)', 40)
  ]
});

/** Sections a celebration can offer (wedding-only sections such as couple, story and roots are left out). */
const SHARED = ['invite', 'family', 'countdown', 'events', 'venue', 'stay', 'info', 'gallery', 'rsvp', 'faq', 'contacts', 'closing'];
// labels that read better outside a wedding
const RELABEL = { events: 'Programme', family: 'Hosts & family', invite: 'Invitation card' };

export function celebrationSchema({ defaults = {}, cover: coverOpts = {} } = {}) {
  const pick = WEDDING_SECTIONS.filter(s => SHARED.includes(s.key));
  const sections = [cover(coverOpts), ...pick, ...DETAIL_SECTIONS, CUSTOM_SECTION, PAGE_SECTION].map(s => ({
    key: s.key, label: RELABEL[s.key] || s.label, toggleable: s.key === 'cover' ? undefined : s.toggleable, library: 'celebration', n: s.n, ...(s.optional ? { optional: true } : {}), ...(s.internal ? { internal: true } : {}),
    fields: s.fields.map(f => { const d = defaults[`${s.key}.${f.key}`]; return d === undefined ? f : { ...f, default: d }; })
  }));
  return { library: 'celebration', libraryVersion: CELEBRATION_LIBRARY_VERSION, sections };
}
