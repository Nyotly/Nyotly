// NYOTLY price list (₹ per event). The only place prices are decided: design cards, pages, the Studio, the admin screen and checkout
// all read it. The admin Prices screen can still set a different price for one design. Every occasion not listed here is `standard`.
export const PRICE = { small: 299, standard: 499, wedding: 999, big: 1999 };

/** Signature designs: complete wedding websites with a price of their own (set by the owner). */
export const SIGNATURE = { 'rajwada-wedding-001': 2100 };

const list = s => s.trim().split(/\s+/);
/** Big functions: every corporate event, large school and college functions, concerts and big launches. */
export const BIG = new Set(list(`
  annual-function annual-general-meeting award-ceremony awards-night board-meeting brand-launch business-dinner business-summit channel-partner-meet
  client-appreciation company-anniversary conference corporate-party dealer-meet employee-appreciation exhibition inauguration-ceremony investor-meet
  media-launch networking-event office-celebration office-farewell office-retirement press-conference product-launch recruitment-drive seminar
  team-building trade-show workshop
  school-annual-day sports-day annual-sports-meet convocation graduation-ceremony college-fest cultural-fest alumni-reunion school-foundation-day
  prize-distribution science-exhibition talent-show
  music-concert music-festival fashion-show property-launch real-estate-launch showroom-launch`));
/** Small or rare events, and regional festivals. */
export const SMALL = new Set(list(`
  pet-birthday first-haircut memorial-gathering thank-you-gathering blood-donation-camp
  game-night movie-night pyjama-party teddy-bear-party picnic-gathering bbq-party brunch-party
  friendship-day mothers-day fathers-day international-womens-day
  colour-day fruit-vegetable-day fancy-dress reading-day storytelling-day little-chef-day grandparents-day parents-day environment-day
  parent-teacher-meeting parent-orientation school-picnic educational-excursion
  bihu baisakhi vishu ugadi gudi-padwa lohri pongal onam teej hartalika-teej bhai-dooj rang-panchami`));

/** The standard price of a ready design. */
export const priceOf = (occasion, wedding = false) => BIG.has(occasion) ? PRICE.big : SMALL.has(occasion) ? PRICE.small : wedding ? PRICE.wedding : PRICE.standard;
/** Designed from scratch in the Studio: level 1, 2 or 3 by what is used (studio/plan.js). */
export const PLAN_PRICE = [0, 499, 999, 1999];
/** Video invitations: made on the customer's phone; the clean HD file after a verified payment. */
export const VIDEO_PRICE = 499;
