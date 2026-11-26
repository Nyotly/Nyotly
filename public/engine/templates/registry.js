// All templates known to the engine. Adding a design = add a folder + one line here.
import royalBurgundy from './royal-burgundy-wedding-001/config.js';
import templeDawn from './temple-dawn-wedding-001/config.js';
import velvetStage from './velvet-stage-wedding-001/config.js';
import mithila from './mithila-wedding-001/config.js';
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
  [mithila.id]: withEngineFeatures(mithila)
};

export function getTemplate(id) {
  return Object.prototype.hasOwnProperty.call(templates, id) ? templates[id] : null;
}
