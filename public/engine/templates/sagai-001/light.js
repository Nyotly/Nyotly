// The light of a pierced lamp on a plaster wall. Every point of the wall looks back at the lamp: the direction says which hole it is seen through, so the
// pattern opens, bends and softens with distance as it does in a real room. Four shades: stars, flowers, feather eyes, honeycomb.
const VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const FS = `precision highp float;uniform vec2 r,L;uniform float S,t,k0,k1,mk,g,q;uniform vec3 c;uniform vec4 A,B;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float star(vec2 p,float s){p=abs(p);return min(max(p.x,p.y),(p.x+p.y)*.7071)-s;}
vec2 pat(float k,vec2 u,float b){float d=1.,id=0.;
if(k<.5){vec2 m=fract(u)-.5,n=fract(u+.5)-.5;d=star(m,.27);float e=abs(n.x)+abs(n.y)-.15;id=e<d?0.:mod(floor(u.x)+floor(u.y)*7.,5.);d=min(d,e);}
else if(k<1.5){vec2 m=fract(u)-.5,n=fract(u+.5)-.5;float l=length(m),z=atan(m.y,m.x);z=abs(mod(z+.3927,.7854)-.3927);vec2 e=l*vec2(cos(z),sin(z));d=min(length(vec2((e.x-.26)*.62,e.y))-.074,l-.055);float o=length(n)-.10;id=o<d?0.:mod(floor(u.x)+floor(u.y)*3.,5.);d=min(d,o);}
else if(k<2.5){float w=floor(u.y);vec2 m=vec2(fract(u.x+mod(w,2.)*.5)-.5,fract(u.y)-.5);float s=length(vec2(m.x/max(.35,.95-.62*m.y),m.y*.86));float o=length(m+vec2(0.,.08))-.115;d=min(max(s-.37,.27-s),o);id=o<=d?1.:0.;}
else{vec2 s=vec2(1.,1.73205),m=mod(u,s)-.5*s,n=mod(u-.5*s,s)-.5*s;bool z=dot(m,m)<dot(n,n);vec2 v=z?m:n;vec2 i=u-v;v=abs(v);float x=max(v.x*.5+v.y*.866,v.x);d=max(x-.41,.17-x);d=min(d,x-.075);id=mod(floor(i.x*2.+.5)+floor(i.y*1.3+.5)*3.,5.);}
return vec2(1.-smoothstep(-b,b,d),id);}
vec3 tint(float i){return i>.5&&i<1.5?vec3(1.,.42,.50):i>2.5&&i<3.5?vec3(.60,1.,.70):vec3(1.);}
void main(){vec2 p=vec2(gl_FragCoord.x,r.y-gl_FragCoord.y),e=(p-L)/S;e.y=-e.y;float l=length(e),z=sqrt(l*l+1.);vec2 u=vec2(atan(e.x)+t,asin(e.y/z))*3.5;float b=min(.34,.026+.046*l+.13*(1.-min(q,1.))),f=1./(1.+l*l*.42);
vec2 a=pat(k0,u,b);vec3 w=tint(a.y)*a.x;if(mk>.01){vec2 d=pat(k1,u,b);w=mix(w,tint(d.y)*d.x,mk);}
vec2 n=p/r.x*9.;float x=no(n)*.5+no(n*3.1)*.28+no(n*9.7)*.14+no(p*.6)*.08;vec3 m=c*(.86+.28*x);vec3 W=vec3(1.,.80,.46);
vec3 o=m*((.15+.10*exp(-l*1.2))*vec3(.62,.60,1.)+w*W*f*1.45*g*q+W*f*.10*g);
vec2 y=(p-A.xy)/A.z;o+=m*vec3(1.,.16,.44)*A.w*exp(-dot(y,y)*2.2)*1.05;y=(p-B.xy)/B.z;o+=m*vec3(.10,.95,.66)*B.w*exp(-dot(y,y)*2.2)*.92;
o=pow(1.-exp(-o*1.7),vec3(.8));gl_FragColor=vec4(o+(h(p)-.5)*.012,1.);}`;
export function wall(cv) {
  const gl = cv.getContext('webgl', { alpha: false, antialias: false }); if (!gl) { cv.classList.add('is-still'); return null; } const sh = (k, s) => { const o = gl.createShader(k); gl.shaderSource(o, s); gl.compileShader(o); return o; }, P = gl.createProgram(); gl.attachShader(P, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(P, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(P); if (!gl.getProgramParameter(P, gl.LINK_STATUS)) { console.warn('light:', gl.getProgramInfoLog(P) || 'no program'); cv.classList.add('is-still'); return null; } gl.useProgram(P); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const at = gl.getAttribLocation(P, 'a'); gl.enableVertexAttribArray(at); gl.vertexAttribPointer(at, 2, gl.FLOAT, false, 0, 0); const U = Object.fromEntries(['r', 'L', 'S', 't', 'k0', 'k1', 'mk', 'g', 'q', 'c', 'A', 'B'].map(k => [k, gl.getUniformLocation(P, k)])); let W = 0, H = 0, k = Math.min(1.25, devicePixelRatio || 1), last = 0, slow = 16, rest = 0, turn = 0;
  return { gl, paint(o) { const now = performance.now(), d = now - last; last = now; if (d < 400) { slow = slow * .94 + d * .06; if (slow > 30 && k > .6) { k = Math.max(.6, k * .8); slow = 16; } else if (slow > 44 && k > .42) { k = .42; slow = 16; } else if (slow > 44 && k <= .42) rest = 2; }  // a slow phone: a softer picture first, then fewer of them
    if (rest && (turn = (turn + 1) % (rest + 1))) return; const w = Math.round(cv.clientWidth * k), hh = Math.round(cv.clientHeight * k); if (!w || !hh) return; if (w !== W || hh !== H) { W = cv.width = w; H = cv.height = hh; gl.viewport(0, 0, w, hh); } gl.uniform2f(U.r, W, H); gl.uniform2f(U.L, o.x * k, o.y * k); gl.uniform1f(U.S, o.S * k); gl.uniform1f(U.t, o.rot); gl.uniform1f(U.k0, o.k0); gl.uniform1f(U.k1, o.k1 ?? o.k0); gl.uniform1f(U.mk, o.mk || 0); gl.uniform1f(U.g, o.g); gl.uniform1f(U.q, o.q ?? 1); gl.uniform3fv(U.c, o.c); for (const n of ['A', 'B']) { const v = o[n] || [0, 0, 1, 0]; gl.uniform4f(U[n], v[0] * k, v[1] * k, Math.max(1, v[2] * k), v[3]); } gl.drawArrays(gl.TRIANGLES, 0, 3); }, free: () => gl.getExtension('WEBGL_lose_context')?.loseContext() };
}
