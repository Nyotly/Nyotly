// All templates known to the engine. Adding a design = add a folder + one line here.
import royalBurgundy from './royal-burgundy-wedding-001/config.js';

export const templates = {
  [royalBurgundy.id]: royalBurgundy
};

export function getTemplate(id) {
  return Object.prototype.hasOwnProperty.call(templates, id) ? templates[id] : null;
}
