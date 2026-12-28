import { registerHooks } from 'node:module'; const pub = new URL('../../public', import.meta.url).href;
registerHooks({ resolve(s, c, next) { return /^\/(engine|motion|js|img)\//.test(s) ? next(pub + s, c) : next(s, c); } });
