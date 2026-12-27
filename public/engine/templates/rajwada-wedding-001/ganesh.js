// Shri Ganesh in gold line: our own drawing for Rajwada. Front view, crowned, calm half-closed eyes, the trunk curling to HIS LEFT
// (the form kept in homes), one tusk whole and one broken, rising from a lotus. Keep it whole, upright and unobstructed.
// Every stroke has pathLength=1, so the opening can draw it in light; --o is the order of the stroke.
const both = d => [d, 'flip:' + d];
const LINES = [
  // crown: outline, bands, central leaf, side leaves
  [0, 2.6, ['M130 152C138 128 140 112 152 94C160 104 170 96 176 78C184 56 194 40 200 16C206 40 216 56 224 78C230 96 240 104 248 94C260 112 262 128 270 152', 'M126 157C158 140 242 140 274 157', 'M128 170C160 153 240 153 272 170']],
  [1, 1.5, ['M200 44C184 72 180 96 184 118C190 128 210 128 216 118C220 96 216 72 200 44Z', 'M200 68C192 84 190 98 193 109C197 113 203 113 207 109C210 98 208 84 200 68Z', ...both('M176 90C164 104 160 122 164 138M154 106C148 118 146 130 146 142')]],
  // ears: outer sweep, inner fold, a curl
  [2, 2.8, both('M130 172C108 138 54 128 30 160C6 196 26 250 68 268C94 278 120 268 137 246')],
  [3, 1.5, [...both('M124 186C104 162 66 156 50 178C34 206 52 238 82 248C100 253 116 246 128 232'), ...both('M112 200C98 186 76 184 68 198C62 212 74 226 90 226C102 225 106 214 98 208C92 204 86 208 88 213')]],
  // face, down into the trunk; the trunk's outer and inner edge, meeting at the curled tip
  [4, 2.8, ['M128 172C122 206 136 232 156 248C166 262 166 286 167 306C169 346 190 378 224 380C258 381 280 356 276 330C273 310 250 304 241 317C235 327 243 338 253 334', 'M272 172C278 206 264 232 244 248C232 262 224 284 221 304C219 324 226 340 238 344C250 346 258 338 253 334']],
  [5, 1.3, ['M170 268C186 276 214 276 229 267M168 287C184 295 208 295 223 286M168 306C182 314 204 314 220 306M171 326C184 332 206 330 221 322M180 346C192 348 212 344 225 335M197 364C206 362 220 356 232 345M222 372C228 366 236 358 241 347']],
  // tusks (his right whole, his left broken)
  [6, 2.2, ['M153 247C150 262 138 276 118 282C122 266 132 250 145 240', 'M247 247C250 257 256 264 264 268L270 259C264 254 258 247 255 240']],
  // eyes: brow, lid, the calm lower line
  [7, 2.4, both('M144 210C154 198 176 197 186 212C174 219 156 219 144 210')],
  [7, 1.5, [...both('M140 192C152 178 176 178 188 194'), ...both('M148 222C158 227 172 227 181 221')]],
  // tilak
  [8, 1.6, ['M178 170C192 175 208 175 222 170M181 178C193 183 207 183 219 178M184 186C194 190 206 190 216 186']],
  // lotus
  [9, 2.2, ['M200 392C184 406 182 426 200 440C218 426 216 406 200 392Z', ...both('M184 404C166 400 150 408 144 420C160 436 182 440 200 440'), ...both('M150 412C132 406 112 412 102 424C124 440 160 444 200 440')]],
  [9, 1.4, ['M96 452C140 446 260 446 304 452', ...both('M84 432C74 428 62 430 56 438M56 438C64 444 76 442 84 432')]]
];
const DOTS = [[200, 132, 3.4], [162, 143, 2], [176, 139, 2], [188, 137.5, 2], [212, 137.5, 2], [224, 139, 2], [238, 143, 2], [200, 10, 3.6], [60, 280, 3], [340, 280, 3], [60, 290, 2], [340, 290, 2], [165.5, 209, 4], [234.5, 209, 4], [44, 438, 2.4], [356, 438, 2.4]];
export const ganeshSVG = (cls = '', id = 'gn') => `<svg class="${cls}" viewBox="0 0 400 464" role="img" aria-label="Shri Ganesh"><defs>
<linearGradient id="${id}-g" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="360" y2="464"><stop offset="0" stop-color="#FFF3C9"/><stop offset=".28" stop-color="#E9BF68"/><stop offset=".5" stop-color="#FFF0BF"/><stop offset=".74" stop-color="#D6A248"/><stop offset="1" stop-color="#FFE7A6"/></linearGradient>
<radialGradient id="${id}-f" gradientUnits="userSpaceOnUse" cx="200" cy="210" r="190"><stop offset="0" stop-color="#C98A35" stop-opacity=".34"/><stop offset="1" stop-color="#7A2A2A" stop-opacity=".12"/></radialGradient></defs>
<g class="gn-fill" fill="url(#${id}-f)"><path d="M130 172C108 138 54 128 30 160C6 196 26 250 68 268C94 278 120 268 137 246ZM270 172C292 138 346 128 370 160C394 196 374 250 332 268C306 278 280 268 263 246Z"/><path d="M130 152C138 128 140 112 152 94C160 104 170 96 176 78C184 56 194 40 200 16C206 40 216 56 224 78C230 96 240 104 248 94C260 112 262 128 270 152L272 172C278 206 264 232 244 248C232 262 224 284 221 304C219 324 226 340 238 344C250 346 258 338 253 334C243 338 235 327 241 317C250 304 273 310 276 330C280 356 258 381 224 380C190 378 169 346 167 306C166 286 166 262 156 248C136 232 122 206 128 172Z"/></g>
<g fill="none" stroke="url(#${id}-g)" stroke-linecap="round" stroke-linejoin="round">${LINES.map(([o, w, ds]) => ds.map(d => { const f = d.startsWith('flip:'); return `<path pathLength="1" style="--o:${o}" stroke-width="${w}"${f ? ' transform="matrix(-1 0 0 1 400 0)"' : ''} d="${f ? d.slice(5) : d}"/>`; }).join('')).join('')}</g>
<path class="gn-til" d="M200 158C195 170 194 184 200 194C206 184 205 170 200 158Z" fill="#C22F43"/>
<g class="gn-dots" fill="url(#${id}-g)">${DOTS.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}"/>`).join('')}</g></svg>`;
