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
import { musicSection } from '../music/library.js';

// Engine-standard features every template inherits without extra work.
function withEngineFeatures(config) {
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
  [royalMirror.id]: withEngineFeatures(royalMirror)
};

export function getTemplate(id) {
  return Object.prototype.hasOwnProperty.call(templates, id) ? templates[id] : null;
}
