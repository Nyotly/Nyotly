type Json = Record<string, unknown>;

/** A new invitation starts from the design's settings and wording only — never the demo couple's names, dates, venues or events. */
const KEEP_TEXT = new Set(['title', 'heading', 'blessing', 'verse', 'connector', 'greeting', 'request', 'subtitle']);
/** Designs whose sample cover line is somebody's name (a school, a company, a band): it must never start on a customer's card. */
const SAMPLE_LINE = new Set([...`annual-function annual-general-meeting annual-sports-meet art-craft-exhibition art-exhibition awards-night board-meeting book-fair business-dinner channel-partner-meet client-appreciation college-fest college-freshers convocation corporate-party cultural-fest dance-performance dealer-meet dj-night educational-excursion environment-day graduation-ceremony investor-meet kindergarten-graduation little-chef-day live-music music-concert prize-distribution reading-day school-annual-day society-annual-function sports-day storytelling-day talent-show`.split(' ').map(x => `${x}-001.cover.subtitle`), 'film-screening-001.cover.heading', 'photography-exhibition-001.cover.heading']);
export function cleanStart(config: any, a: string, b: string, date: string): Json {
  const out: Json = {};
  for (const sec of config.schema.sections) {
    const demo = (config.demo?.[sec.key] || {}) as Json; const o: Json = {};
    if (sec.toggleable) o.show = sec.optional ? demo.show === true : demo.show !== false;
    for (const f of sec.fields) {
      const d = demo[f.key];
      if (f.type === 'list' || f.type === 'keys') o[f.key] = [];
      else if (['select', 'toggle', 'number'].includes(f.type)) o[f.key] = d ?? f.default ?? (f.type === 'toggle' ? false : '');
      else if (SAMPLE_LINE.has(`${config.id}.${sec.key}.${f.key}`)) o[f.key] = '';   // not even its default, which is the same sample name
      else if (f.type === 'text' && KEEP_TEXT.has(f.key) && typeof d === 'string') o[f.key] = d;
      else if (f.default !== undefined) o[f.key] = f.default;
    }
    out[sec.key] = o;
  }
  const cover = out.cover as Json; cover.partnerA = a; cover.partnerB = b; if (date) cover.date = date;
  if (out.closing && 'signature' in (out.closing as Json)) (out.closing as Json).signature = [a, b].filter(Boolean).join(' & ');
  return out;
}
