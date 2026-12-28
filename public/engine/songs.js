// NYOTLY music library — original compositions owned by NYOTLY (see docs/MUSIC_LICENCE.md).
// Every template inherits music automatically: the track is chosen from the
// template's occasion unless the template or the invitation owner picks one.
export const tracks = {
  'romantic-raag':   { title: 'Romantic Raag',   mood: 'romantic',   seconds: 65 },
  'cheerful-day':    { title: 'Cheerful Day',    mood: 'cheerful',   seconds: 69 },
  'devotional-dawn': { title: 'Devotional Dawn', mood: 'devotional', seconds: 64 },
  'elegant-evening': { title: 'Elegant Evening', mood: 'elegant',    seconds: 63 },
  'festive-lights':  { title: 'Festive Lights',  mood: 'festive',    seconds: 65 },
  'shubh-milan':     { title: 'Shubh Milan',     mood: 'soft wedding', seconds: 85 }   // Nyota Wedding's own; any family can pick it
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

/** A YouTube link (watch, youtu.be, shorts, music.youtube.com) → its video id, or '' if it is not one. */
export function youtubeId(v) {
  if (typeof v !== 'string' || !v || v.length > 500) return '';
  let u; try { u = new URL(v.trim()); } catch { return ''; }
  if (u.protocol !== 'https:' || u.username) return '';
  const host = u.hostname.replace(/^(www|m|music)\./, '');
  const id = host === 'youtu.be' ? u.pathname.slice(1).split('/')[0] : host === 'youtube.com' ? (u.searchParams.get('v') || /^\/(?:shorts|embed|live)\/([\w-]+)/.exec(u.pathname)?.[1] || '') : '';
  return /^[\w-]{6,20}$/.test(id) ? id : '';
}

/** Designs whose owners may pick their own song from YouTube. Switched off for every design (owner's decision, Dec 2026):
 *  YouTube requires its player to stay visible (at least 200 x 200), which was too large on guests' phones. Add a design id to turn it back on. */
export const YOUTUBE_SONG_DESIGNS = new Set([]);
export const allowsYouTubeSong = id => YOUTUBE_SONG_DESIGNS.has(id);

/** Standard editor section added to every template's schema by the engine. */
export function musicSection(designId) {
  const yt = allowsYouTubeSong(designId);
  return {
    key: 'music', label: 'Music', engine: true, fields: [
      { key: 'enabled', label: 'Play music when guests open the invitation', type: 'toggle', default: true },
      { key: 'track', label: 'Track', type: 'select', default: 'auto',
        options: [['auto', 'Recommended for this design'], ...Object.entries(tracks).map(([id, t]) => [id, `${t.title} (${t.mood})`]), ...(yt ? [['youtube', 'Our own song (YouTube link)']] : [])] },
      ...(yt ? [{ key: 'youtube', label: 'YouTube link of your song', type: 'youtube', max: 500, placeholder: 'https://www.youtube.com/watch?v=…',
        help: 'Paste the link of the song’s official video, for example from the music label’s own channel. Guests see an “Our song” button and it plays from YouTube only when they tap it.' }] : [])
    ]
  };
}
