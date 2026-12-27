// Who the invitation is from. In many weddings each family sends its own card and holds some functions at its own home.
//  · cover.hostSide: 'both' (default) | 'bride' | 'groom'   · events.items[].side: 'both' (default) | 'bride' | 'groom'
// Pure functions, shared by the page, the RSVP form and the Worker. Content saved before these fields existed is unchanged.
export const SIDE_LABEL = { bride: 'Bride’s side', groom: 'Groom’s side' };
export const sideOf = e => e?.side === 'bride' || e?.side === 'groom' ? e.side : 'both';

/** The content as one family's guests should see it: the other family's own functions are left out, and on the groom's
    family's card his name comes first. Safe to call more than once. */
export function forHost(content) {
  const f = content?.family, gone = f ? ['bride', 'groom'].filter(k => f[`${k}Show`] === false) : [];   // a family switched off keeps its words in the draft, not on the page
  if (gone.length) { const fam = { ...f, members: (f.members || []).filter(m => !gone.includes(m.side)) }; for (const k of gone) { fam[`${k}Family`] = ''; fam[`${k}Photo`] = ''; } content = { ...content, family: fam }; }
  const host = sideOf({ side: content?.cover?.hostSide }); if (host === 'both') return content;
  const out = { ...content };
  if (Array.isArray(out.events?.items)) out.events = { ...out.events, items: out.events.items.filter(e => { const s = sideOf(e); return s === 'both' || s === host; }) };
  if (host === 'groom' && out.couple?.sideA !== 'groom') {
    const cv = out.cover, cp = out.couple || { show: false }, swapped = { ...cp, sideA: 'groom' };
    if (String(cv.partnerB || '').trim()) {
      out.cover = { ...cv, partnerA: cv.partnerB, partnerB: cv.partnerA };
      for (const k of Object.keys(cp)) { const m = /^([a-z]+)([AB])$/.exec(k); if (m) { const other = m[1] + (m[2] === 'A' ? 'B' : 'A'); swapped[k] = cp[other] ?? ''; swapped[other] = cp[k]; } }
      if (Array.isArray(cp.littleThings)) swapped.littleThings = cp.littleThings.map(x => ({ ...x, a: x.b, b: x.a }));
      out.couple = swapped;
    }
  }
  return out;
}

/** Names of the functions for RSVPs. Two functions with the same name (a Haldi at each home) are told apart by family. */
export function functionNames(content) {
  const list = (forHost(content || {})?.events?.items || []).filter(e => typeof e?.name === 'string' && e.name), seen = new Set();
  return list.map(e => {
    const twin = list.some(o => o !== e && o.name === e.name), s = sideOf(e);
    let n = twin && s !== 'both' ? `${e.name} (${SIDE_LABEL[s]})` : e.name;
    if (twin && seen.has(n) && e.date) n = `${n}, ${e.date.slice(8)}/${e.date.slice(5, 7)}`;
    seen.add(n); return n;
  }).slice(0, 12);
}

/** Both families have functions of their own on this page, so each one says whose it is. */
export const mixedSides = items => { const s = new Set((items || []).map(sideOf)); return s.has('bride') && s.has('groom'); };

/** Which family a field of the form belongs to: a groom's family fills in its own side; the bride's side waits, folded and optional. */
export const fieldSide = (section, key) => section === 'couple' ? (/^[a-z]+A$/.test(key) ? 'bride' : /^[a-z]+B$/.test(key) ? 'groom' : null)
  : section === 'family' ? (/^bride/.test(key) ? 'bride' : /^groom/.test(key) ? 'groom' : null) : null;
