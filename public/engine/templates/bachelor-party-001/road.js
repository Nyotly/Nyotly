// A desert highway for one full-screen triangle. d is the hour (0 first light, .33 noon, .67 sunset, 1 night), z is how far the jeep has come. The road, the
// sand, the poles and the bushes are placed on real ground, so they pass at the right speed.
const VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const V3 = v => `vec3(${v.map(x => x.toFixed(3)).join()})`, KEY = [[[.30, .36, .58], [1, .66, .44], [1, .86, .62], [.93, .60, .38], [.58, .31, .29], [.27, .21, .26], [.70, .42, .42]], [[.10, .46, .62], [.74, .90, .88], [1, .98, .86], [1, .80, .50], [.84, .56, .30], [.34, .33, .36], [.93, .72, .48]], [[.27, .12, .36], [1, .46, .16], [1, .80, .32], [.92, .42, .18], [.45, .14, .20], [.20, .12, .20], [.56, .18, .24]], [[.012, .03, .10], [.07, .15, .28], [.95, .95, .86], [.11, .15, .25], [.04, .06, .14], [.045, .055, .10], [.05, .08, .17]]];
const pick = i => `mix(mix(${V3(KEY[0][i])},${V3(KEY[1][i])},s0),mix(${V3(KEY[2][i])},${V3(KEY[3][i])},s2),s1)`;
const FS = `precision highp float;uniform vec2 r;uniform float d,z0,hz,px,tm;
float sm(float a,float b,float x){float t=clamp((x-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}
float h(vec2 p){p=mod(p,vec2(917.,743.));return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float fb(vec2 p){return no(p)*.55+no(p*2.1)*.28+no(p*4.3)*.17;}
float bend(float z){float w=z+z0;return (.42*(sin(w*.045)-sin(z0*.045))+.30*(sin(w*.019+1.)-sin(z0*.019+1.)))*z*.16;}
float on(float e,float a,float b,float s){return sm(s,-s,max(a-e,e-b));}
void main(){vec2 p=vec2(gl_FragCoord.x,r.y-gl_FragCoord.y);float m=min(r.x,r.y*.62);float u=(p.x-r.x*.5)/m,v=(hz*r.y-p.y)/m,V=max(v,0.);
float s0=sm(0.,1.,clamp(d*3.,0.,1.)),s2=sm(0.,1.,clamp(d*3.-2.,0.,1.)),s1=sm(0.,1.,clamp(d*3.-1.,0.,1.)),ni=clamp((d-.80)*5.,0.,1.);
vec3 c0=${pick(0)},c1=${pick(1)},c2=${pick(2)},c3=${pick(3)},c4=${pick(4)},c5=${pick(5)},c6=${pick(6)};
float sy=mix(mix(.06,.62,s0),mix(.10,.55,s2),s1),R=mix(mix(.17,.055,s0),mix(.24,.05,s2),s1);vec3 o;
if(v>0.){o=mix(c1,c0,1.-exp(-V*2.3));float q=length(vec2(u-.16,v-sy));o+=c2*exp(-q*3.2)*.40*(1.-ni*.7);o=mix(o,c2,sm(R+.004,R-.004,q));vec2 g=floor(p/(r.x>1400.?3.:2.5));float s=h(g);o+=sm(.988,1.,s)*ni*sm(.02,.3,V)*(.7+.3*sin(tm*2.+s*900.));
for(int k=0;k<2;k++){float K=float(k),a=mix(.10,.055,K),f=mix(1.3,2.4,K),w=mix(3.,9.,K),t=a*(fb(vec2(u*f+w+z0*.0006*(K+1.),w))*1.5-.28);o=mix(o,mix(c6,c4,K*.55)*(1.+.18*(fb(vec2(u*7.,v*30.))-.5)),sm(.002,-.002,v-t));}}
else{float z=.62/max(.001,-v),Z=min(z,90.),X=u*z-bend(Z)+px,w=mod(Z+z0,3000.);float i=fb(vec2(X*1.1+3.,w*.9))*.6+.4*sin(X*5.+w*2.+fb(vec2(X*.7,w*.3))*9.)*exp(-Z*.13);vec3 g=mix(c4,c3,clamp(.48+.42*i,0.,1.));g*=1.-.10*sm(.55,.7,fb(vec2(X*.35,w*.12)));
float e=abs(X),s=.004*z+.002;vec3 q=c5*(1.+.22*(no(vec2(X*30.,w*12.))-.5)+.10*exp(-pow((e-.42)/.13,2.)));q=mix(q,c3*.92,sm(.72,1.05,e+.30*fb(vec2(X*2.,w*.7)))*.75);g=mix(g,q,on(e,-1.,1.,s));vec3 y=mix(vec3(.97,.93,.82),c5*2.,ni*.45);g=mix(g,y,on(e,.86,.91,s)*.85);float t=fract(w/3.2);g=mix(g,y,on(e,-1.,.035,s)*sm(0.,.03,t)*sm(.55,.52,t)*.95);
g+=ni*exp(-pow(X/(.35+z*.16),2.))*exp(-z*.16)*vec3(1.,.86,.58)*mix(vec3(.32),g*3.,.6);o=mix(g,c1,(1.-exp(-z*.035))*.80);}
for(int k=8;k>=0;k--){float K=float(k),zk=(K+1.)*7.-mod(z0,7.),I=floor(z0/7.)+K+1.,ck=bend(zk),X=u*zk-ck+px,Y=v*zk+.62,f=(1.-exp(-zk*.035))*.8,s=.006*zk;if(Y<-.1||Y>2.8)continue;vec3 dark=mix(c4*.45,c1,f);
float e=abs(X+1.75),a=min(max(e-.032,max(Y-2.35,-Y)),min(max(e-.36,abs(Y-2.14)-.03),max(e-.27,abs(Y-1.92)-.03)));a=min(a,max(abs(e-.30)-.02,abs(Y-2.20)-.05));o=mix(o,dark,sm(s,-s,a));
float n=h(vec2(I,3.)),S=h(vec2(I,7.))>.35?1.:-1.,j=.20+.26*h(vec2(I,5.));vec2 b=vec2((X-S*(1.9+1.6*n))/1.25,Y-j*.75);float t=length(b)-j*(.72+.45*no(vec2(X*9.+I,Y*9.)));t=max(t,-Y);o=mix(o,mix(mix(vec3(.42,.44,.20)*c3*1.25,c4*.6,sm(j*1.2,0.,Y)),c1,f),sm(s,-s,t));}
gl_FragColor=vec4(o+(h(p)-.5)*.012,1.);}`;
export function road(cv) {
  const gl = cv.getContext('webgl', { alpha: false, antialias: false }); if (!gl) { cv.classList.add('is-still'); return null; } const sh = (k, s) => { const o = gl.createShader(k); gl.shaderSource(o, s); gl.compileShader(o); return o; }, P = gl.createProgram(); gl.attachShader(P, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(P, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(P); if (!gl.getProgramParameter(P, gl.LINK_STATUS)) { console.warn('road:', gl.getProgramInfoLog(P) || 'no program'); cv.classList.add('is-still'); return null; } gl.useProgram(P); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const at = gl.getAttribLocation(P, 'a'); gl.enableVertexAttribArray(at); gl.vertexAttribPointer(at, 2, gl.FLOAT, false, 0, 0); const U = Object.fromEntries(['r', 'd', 'z0', 'hz', 'px', 'tm'].map(k => [k, gl.getUniformLocation(P, k)])); let W = 0, H = 0, k = Math.min(1.25, devicePixelRatio || 1), last = 0, slow = 16, rest = 0, turn = 0;
  return { gl, paint(d, z, hz = .42, px = 0) { const n = performance.now(), e = n - last; last = n; if (e < 400) { slow = slow * .94 + e * .06; if (slow > 30 && k > .6) { k = Math.max(.6, k * .8); slow = 16; } else if (slow > 44 && k > .42) { k = .42; slow = 16; } else if (slow > 44 && k <= .42) rest = 2; }  // a slow phone: a softer picture first, then fewer of them
    if (rest && (turn = (turn + 1) % (rest + 1))) return; const w = Math.round(cv.clientWidth * k), hh = Math.round(cv.clientHeight * k); if (!w || !hh) return; if (w !== W || hh !== H) { W = cv.width = w; H = cv.height = hh; gl.viewport(0, 0, w, hh); } gl.uniform2f(U.r, W, H); gl.uniform1f(U.d, d); gl.uniform1f(U.z0, z % 4200); gl.uniform1f(U.hz, hz); gl.uniform1f(U.px, px); gl.uniform1f(U.tm, n / 1000 % 600); gl.drawArrays(gl.TRIANGLES, 0, 3); }, free: () => gl.getExtension('WEBGL_lose_context')?.loseContext() };
}
