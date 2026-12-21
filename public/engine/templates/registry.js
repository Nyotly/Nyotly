// All templates known to the engine. Adding a design = add a folder + one line here.
import royalBurgundy from './royal-burgundy-wedding-001/config.js';
import templeDawn from './temple-dawn-wedding-001/config.js';
import velvetStage from './velvet-stage-wedding-001/config.js';
import mithila from './mithila-wedding-001/config.js';
import lanterns from './midnight-lanterns-birthday-001/config.js';
import threshold from './green-threshold-housewarming-001/config.js';
import ivory from './ivory-floral-wedding-001/config.js';
import diyaAarti from './diya-aarti-puja-001/config.js';
import moonCradle from './moon-cradle-baby-001/config.js';
import royalMirror from './royal-mirror-garden-wedding-001/config.js';
import heirloom from './heirloom-wedding-001/config.js';
import aangan from './aangan-kolam-puja-001/config.js';   // design studio batch 1 — live since 19 Dec 2026 (owner: "make it live")
import safar from './safar-birthday-001/config.js';     // design studio batch 2 — live since 19 Dec 2026
import neel from './neel-housewarming-001/config.js';
import xmasEnchanted from './enchanted-christmas-001/config.js';   // Christmas & New Year's Eve collection, Dec 2026
import xmasManor from './manor-christmas-001/config.js';
import xmasSoiree from './soiree-christmas-001/config.js';
import nyeGold from './midnight-gold-nye-001/config.js';
import nyeGala from './midnight-gala-nye-001/config.js';
import nyeSparkle from './sparkle-nye-001/config.js';   // design studio batch 3, the first book design — live since 19 Dec 2026
import makeAWish from './make-a-wish-birthday-001/config.js';      // ritual collection, Dec 2026
import pehliChaabi from './pehli-chaabi-housewarming-001/config.js';
import pushpanjali from './pushpanjali-puja-001/config.js';
import kangan from './kangan-baby-001/config.js';
import nanheKadam from './nanhe-kadam-baby-001/config.js';
import kantha from './kantha-baby-001/config.js';      // design studio batch 4
import patrika from './patrika-wedding-001/config.js';  // design studio batch 5, the second book design
import pothi from './pothi-path-puja-001/config.js';      // design studio batch 6, the first puja book
import sideA from './side-a-birthday-001/config.js';      // design studio batch 7
import barkat from './barkat-housewarming-001/config.js';  // design studio batch 8
import akshar from './akshar-baby-001/config.js';         // design studio batch 9
import hatheli from './hatheli-wedding-001/config.js';    // design studio batch 10
import purna from './purna-kalash-puja-001/config.js';   // design studio batch 11
import patang from './patang-birthday-001/config.js';     // design studio batch 12
import gathbandhan from './gathbandhan-wedding-001/config.js';    // design studio batch 12
import khidki from './khidki-housewarming-001/config.js';    // design studio batch 13
import jhoola from './jhoola-baby-001/config.js';    // design studio batch 14
import deepdaan from './deepdaan-puja-001/config.js';    // design studio batch 15
import thapa from './thapa-haldi-wedding-001/config.js';    // design studio batch 16
import inaam from './inaam-birthday-001/config.js';       // design studio, 21 Dec
import saamaan from './saamaan-housewarming-001/config.js';  // design studio, 21 Dec
import khilona from './khilona-baby-001/config.js';        // design studio, 21 Dec
import havan from './havan-puja-001/config.js';            // design studio, 21 Dec
import mandap from './mandap-wedding-001/config.js';       // design studio, 21 Dec
import tasveer from './tasveer-birthday-001/config.js';    // design studio, 21 Dec
import dehleez from './dehleez-housewarming-001/config.js'; // design studio, 21 Dec
import { config as bulbule } from './bulbule-baby-001/config.js';
import { config as tulsi } from './tulsi-puja-001/config.js';
import { musicSection } from '../music/library.js';

// Engine-standard features every template inherits without extra work.
/** Temporary site-wide price (₹) — every design, every order. null = each design's own price. */
export const PRICE_OVERRIDE = null;
/** Prices set by the admin (Command Centre → Designs → Prices). In the browser they arrive with the page
 *  (#nyotly-site-data, added by the Worker); the Worker itself reads them from the database for checkout. */
const ADMIN_PRICES = (() => {
  try { const el = globalThis.document?.getElementById('nyotly-site-data'); if (!el) return {};
    return Object.fromEntries((JSON.parse(el.textContent).templates || []).filter(t => Number.isInteger(t.price) && t.price > 0).map(t => [t.id, t.price])); } catch { return {}; }
})();

function withEngineFeatures(config) {
  const price = ADMIN_PRICES[config.id] ?? PRICE_OVERRIDE;
  if (price != null && config.catalogue) config.catalogue = { ...config.catalogue, price };
  if (!config.schema.sections.some(s => s.key === 'music')) config.schema.sections.push(musicSection());
  config.music = { volume: .35, fadeInMs: 2500, ...(config.music || {}) };
  return config;
}

export const templates = {
  [royalBurgundy.id]: withEngineFeatures(royalBurgundy),
  [templeDawn.id]: withEngineFeatures(templeDawn),
  [velvetStage.id]: withEngineFeatures(velvetStage),
  [mithila.id]: withEngineFeatures(mithila),
  [lanterns.id]: withEngineFeatures(lanterns),
  [threshold.id]: withEngineFeatures(threshold),
  [ivory.id]: withEngineFeatures(ivory),
  [diyaAarti.id]: withEngineFeatures(diyaAarti),
  [moonCradle.id]: withEngineFeatures(moonCradle),
  [royalMirror.id]: withEngineFeatures(royalMirror),
  [heirloom.id]: withEngineFeatures(heirloom),
  [aangan.id]: withEngineFeatures(aangan),
  [safar.id]: withEngineFeatures(safar),
  [neel.id]: withEngineFeatures(neel),
  [xmasEnchanted.id]: withEngineFeatures(xmasEnchanted),
  [xmasManor.id]: withEngineFeatures(xmasManor),
  [xmasSoiree.id]: withEngineFeatures(xmasSoiree),
  [nyeGold.id]: withEngineFeatures(nyeGold),
  [nyeGala.id]: withEngineFeatures(nyeGala),
  [nyeSparkle.id]: withEngineFeatures(nyeSparkle),
  [makeAWish.id]: withEngineFeatures(makeAWish),
  [pehliChaabi.id]: withEngineFeatures(pehliChaabi),
  [pushpanjali.id]: withEngineFeatures(pushpanjali),
  [kangan.id]: withEngineFeatures(kangan),
  [nanheKadam.id]: withEngineFeatures(nanheKadam),
  [kantha.id]: withEngineFeatures(kantha),
  [patrika.id]: withEngineFeatures(patrika),
  [pothi.id]: withEngineFeatures(pothi),
  [sideA.id]: withEngineFeatures(sideA),
  [barkat.id]: withEngineFeatures(barkat),
  [akshar.id]: withEngineFeatures(akshar),
  [hatheli.id]: withEngineFeatures(hatheli),
  [purna.id]: withEngineFeatures(purna),
  [patang.id]: withEngineFeatures(patang),
  [gathbandhan.id]: withEngineFeatures(gathbandhan),
  [khidki.id]: withEngineFeatures(khidki),
  [jhoola.id]: withEngineFeatures(jhoola),
  [deepdaan.id]: withEngineFeatures(deepdaan),
  [thapa.id]: withEngineFeatures(thapa),
  [inaam.id]: withEngineFeatures(inaam),
  [saamaan.id]: withEngineFeatures(saamaan),
  [khilona.id]: withEngineFeatures(khilona),
  [havan.id]: withEngineFeatures(havan),
  [mandap.id]: withEngineFeatures(mandap),
  [tasveer.id]: withEngineFeatures(tasveer),
  [dehleez.id]: withEngineFeatures(dehleez),
  [bulbule.id]: withEngineFeatures(bulbule),
  [tulsi.id]: withEngineFeatures(tulsi)
};

export function getTemplate(id) {
  return Object.prototype.hasOwnProperty.call(templates, id) ? templates[id] : null;
}
