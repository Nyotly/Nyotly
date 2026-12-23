// What an invitation designed from scratch costs: decided by what is used on the page, never by the occasion.
// The Studio shows it while designing; checkout and publishing work it out again on the server from the saved design.
import { KINDS } from './model.js';
import { PLAN_PRICE } from '../prices.js';

export const PLANS = [null,
  { name: 'Card', text: 'Photos on your card (the first page) only' },
  { name: 'Your photos', text: 'Your own photos anywhere: gallery, functions, story' },
  { name: 'Guest photos', text: 'Everything, and guests can add their photos too' }];

/** 1, 2 or 3. The card is the first section guests see. */
export function planOf(content) {
  const doc = content?.studio?.doc; if (!doc?.secs) return 1; if (doc.gp === true) return 3;
  const has = x => JSON.stringify(x ?? null).includes('"media:');
  const shown = doc.secs.filter(s => !s.hide), blocks = new Set(shown.map(s => KINDS[s.k]?.block).filter(Boolean));
  return shown.slice(1).some(has) || [...blocks].some(k => has(content[k])) ? 2 : 1;
}
/** What moving up costs for an invitation that is already paid: only the difference. */
export const upgradeCost = (from, to) => to > from ? PLAN_PRICE[to] - PLAN_PRICE[from] : 0;
