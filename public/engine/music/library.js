// NYOTLY music library — original compositions owned by NYOTLY (see docs/MUSIC_LICENCE.md).
// Every template inherits music automatically: the track is chosen from the
// template's occasion unless the template or the invitation owner picks one.
export const tracks = {
  'romantic-raag':   { title: 'Romantic Raag',   mood: 'romantic',   seconds: 65 },
  'cheerful-day':    { title: 'Cheerful Day',    mood: 'cheerful',   seconds: 69 },
  'devotional-dawn': { title: 'Devotional Dawn', mood: 'devotional', seconds: 64 },
  'elegant-evening': { title: 'Elegant Evening', mood: 'elegant',    seconds: 63 },
  'festive-lights':  { title: 'Festive Lights',  mood: 'festive',    seconds: 65 }
};
const VERSION = 'v1';
export const trackFiles = id => ({ m4a: `/engine/music/${id}.${VERSION}.m4a`, webm: `/engine/music/${id}.${VERSION}.webm` });

export const moodForOccasion = {
  wedding: 'romantic', engagement: 'romantic', anniversary: 'romantic',
  birthday: 'cheerful', 'baby-shower': 'cheerful', baby: 'cheerful', parties: 'cheerful',
  puja: 'devotional', housewarming: 'devotional',
  festivals: 'festive',
  corporate: 'elegant', education: 'elegant', personal: 'elegant', 'religions-international': 'elegant', other: 'elegant'
};

/** Which track plays: owner's choice → template's choice → occasion mood → elegant. */
export function resolveTrack(config, content) {
  const own = content?.music?.track;
  if (own && own !== 'auto' && tracks[own]) return own;
  const tpl = config.music?.track;
  if (tpl && tracks[tpl]) return tpl;
  const mood = config.music?.mood || moodForOccasion[config.occasion] || 'elegant';
  return Object.keys(tracks).find(id => tracks[id].mood === mood) || 'elegant-evening';
}

/** Standard editor section added to every template's schema by the engine. */
export function musicSection() {
  return {
    key: 'music', label: 'Music', engine: true, fields: [
      { key: 'enabled', label: 'Play music when guests open the invitation', type: 'toggle', default: true },
      { key: 'track', label: 'Track', type: 'select', default: 'auto',
        options: [['auto', 'Recommended for this design'], ...Object.entries(tracks).map(([id, t]) => [id, `${t.title} (${t.mood})`])] }
    ]
  };
}
