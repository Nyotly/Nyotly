// NYOTLY Studio — the lettering library. Pure data (also read by the server). Every family is on Google Fonts under the SIL Open Font Licence.
// Only the families an invitation really uses are downloaded, each with only the weights listed here.
const L = ['latin'], D = ['devanagari', 'latin'];
const f = (id, name, cat, w, sc = L, it = 0) => ({ id, name, cat, w, sc, it });
export const FONTS = [
  f('cormorant', 'Cormorant Garamond', 'serif', [400, 500, 600, 700], L, 1), f('playfair', 'Playfair Display', 'serif', [400, 500, 600, 700], L, 1), f('cinzel', 'Cinzel', 'serif', [400, 600, 700]),
  f('marcellus', 'Marcellus', 'serif', [400]), f('bodoni', 'Bodoni Moda', 'serif', [400, 500, 700], L, 1), f('ebgaramond', 'EB Garamond', 'serif', [400, 500, 600, 700], L, 1),
  f('instrument', 'Instrument Serif', 'serif', [400], L, 1), f('fraunces', 'Fraunces', 'serif', [400, 600, 700]), f('prata', 'Prata', 'serif', [400]), f('caslon', 'Libre Caslon Display', 'serif', [400]),
  f('manrope', 'Manrope', 'sans', [400, 500, 600, 700]), f('jost', 'Jost', 'sans', [300, 400, 500, 600], L, 1), f('montserrat', 'Montserrat', 'sans', [400, 500, 600, 700]), f('poppins', 'Poppins', 'sans', [300, 400, 500, 600, 700], D),
  f('josefin', 'Josefin Sans', 'sans', [300, 400, 600]), f('outfit', 'Outfit', 'sans', [300, 400, 500, 600, 700]), f('nunito', 'Nunito', 'sans', [400, 600, 700, 800]),
  f('abril', 'Abril Fatface', 'display', [400]), f('limelight', 'Limelight', 'display', [400]), f('poiret', 'Poiret One', 'display', [400]), f('fredoka', 'Fredoka', 'display', [400, 500, 600, 700]), f('baloo', 'Baloo 2', 'display', [400, 600, 700, 800], D), f('chewy', 'Chewy', 'display', [400]),
  f('greatvibes', 'Great Vibes', 'script', [400]), f('pinyon', 'Pinyon Script', 'script', [400]), f('parisienne', 'Parisienne', 'script', [400]), f('allura', 'Allura', 'script', [400]), f('alexbrush', 'Alex Brush', 'script', [400]),
  f('sacramento', 'Sacramento', 'script', [400]), f('tangerine', 'Tangerine', 'script', [400, 700]), f('dancing', 'Dancing Script', 'script', [400, 500, 600, 700]), f('caveat', 'Caveat', 'script', [400, 600, 700]),
  f('tirohindi', 'Tiro Devanagari Hindi', 'hindi', [400], D, 1), f('notodeva', 'Noto Serif Devanagari', 'hindi', [400, 500, 600, 700], D), f('rozha', 'Rozha One', 'hindi', [400], D), f('yatra', 'Yatra One', 'hindi', [400], D),
  f('kalam', 'Kalam', 'hindi', [300, 400, 700], D), f('hind', 'Hind', 'hindi', [300, 400, 500, 600, 700], D), f('mukta', 'Mukta', 'hindi', [300, 400, 600, 700, 800], D), f('modak', 'Modak', 'hindi', [400], D),
  f('tirobangla', 'Tiro Bangla', 'regional', [400], ['bengali', 'latin'], 1), f('notobengali', 'Noto Serif Bengali', 'regional', [400, 600, 700], ['bengali', 'latin']), f('tirotamil', 'Tiro Tamil', 'regional', [400], ['tamil', 'latin'], 1), f('notatamil', 'Noto Serif Tamil', 'regional', [400, 600, 700], ['tamil', 'latin']),
  f('tirotelugu', 'Tiro Telugu', 'regional', [400], ['telugu', 'latin'], 1), f('tirokannada', 'Tiro Kannada', 'regional', [400], ['kannada', 'latin'], 1), f('notomalayalam', 'Noto Serif Malayalam', 'regional', [400, 600, 700], ['malayalam', 'latin']),
  f('notogujarati', 'Noto Serif Gujarati', 'regional', [400, 600, 700], ['gujarati', 'latin']), f('tirogurmukhi', 'Tiro Gurmukhi', 'regional', [400], ['gurmukhi', 'latin'], 1), f('notooriya', 'Noto Serif Oriya', 'regional', [400, 600, 700], ['oriya', 'latin']),
  f('nastaliq', 'Noto Nastaliq Urdu', 'regional', [400, 600, 700], ['arabic', 'latin']), f('tirhuta', 'Noto Sans Tirhuta', 'regional', [400], ['tirhuta', 'latin'])
];
export const FONT = Object.fromEntries(FONTS.map(x => [x.id, x]));
export const FONT_CATS = [['serif', 'Serif'], ['script', 'Calligraphy'], ['sans', 'Clean'], ['display', 'Display'], ['hindi', 'हिन्दी'], ['regional', 'Regional']];

/* the writing systems we can recognise, each with the family that draws it when the chosen lettering cannot */
const SCRIPTS = [['devanagari', /[\u0900-\u097F]/, 'tirohindi', 'hi'], ['bengali', /[\u0980-\u09FF]/, 'tirobangla', 'bn'], ['gurmukhi', /[\u0A00-\u0A7F]/, 'tirogurmukhi', 'pa'], ['gujarati', /[\u0A80-\u0AFF]/, 'notogujarati', 'gu'], ['oriya', /[\u0B00-\u0B7F]/, 'notooriya', 'or'],
  ['tamil', /[\u0B80-\u0BFF]/, 'tirotamil', 'ta'], ['telugu', /[\u0C00-\u0C7F]/, 'tirotelugu', 'te'], ['kannada', /[\u0C80-\u0CFF]/, 'tirokannada', 'kn'], ['malayalam', /[\u0D00-\u0D7F]/, 'notomalayalam', 'ml'], ['arabic', /[\u0600-\u06FF]/, 'nastaliq', 'ur'], ['tirhuta', /[\u{11480}-\u{114DF}]/u, 'tirhuta', 'mai']];
export const scriptsIn = t => SCRIPTS.filter(([, re]) => re.test(t || ''));
export const langOf = t => scriptsIn(t)[0]?.[3] || null;
/** Families needed to show a text in a chosen lettering: the lettering itself plus one for each script it cannot draw. */
export function familiesFor(id, text) {
  const own = FONT[id] || FONT.manrope;
  return [own, ...scriptsIn(text).filter(([s]) => !own.sc.includes(s)).map(x => FONT[x[2]])];
}
export const stackOf = list => [...list.map(x => `"${x.name}"`), list[0]?.cat === 'sans' || list[0]?.cat === 'display' ? 'system-ui,sans-serif' : 'Georgia,serif'].join(',');
/** One stylesheet address for these families. `text`: only the letters of a short sample (font menus). */
export function fontUrl(list, text) {
  if (!list.length) return null;
  const spec = x => { const n = x.name.replace(/ /g, '+'); if (text) return n;
    return x.it ? `${n}:ital,wght@${[0, 1].flatMap(i => x.w.map(w => `${i},${w}`)).join(';')}` : x.w.length > 1 ? `${n}:wght@${x.w.join(';')}` : n; };
  return `https://fonts.googleapis.com/css2?${list.map(x => 'family=' + spec(x)).join('&')}&display=swap${text ? '&text=' + encodeURIComponent(text) : ''}`;
}
