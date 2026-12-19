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
import aangan from './aangan-kolam-puja-001/config.js';   // design studio batch 1 (preview only until the owner says "Make it live")
import safar from './safar-birthday-001/config.js';     // design studio batch 2
import neel from './neel-housewarming-001/config.js';   // design studio batch 3, the first book design
import { musicSection } from '../music/library.js';

// Engine-standard features every template inherits without extra work.
/** Temporary site-wide price (₹) — every design, every order. null = each design's own price. */
export const PRICE_OVERRIDE = null;
/** Temporary per-design prices (₹) set by the owner: Diya Aarti stays at ₹9 (owner's instruction, 19 Dec 2026). */
export const PRICE_BY_DESIGN = { 'diya-aarti-puja-001': 9 };

function withEngineFeatures(config) {
  const price = PRICE_BY_DESIGN[config.id] ?? PRICE_OVERRIDE;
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
  [neel.id]: withEngineFeatures(neel)
};

export function getTemplate(id) {
  return Object.prototype.hasOwnProperty.call(templates, id) ? templates[id] : null;
}
