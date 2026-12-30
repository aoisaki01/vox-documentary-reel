#version 330
in vec3 pt;
in vec2 uv;
in float Z;
uniform sampler2D tex, photo;
uniform vec4 color;
uniform int kind;
uniform float time, focus, strength, bw, rack;
uniform vec3 eye;
out vec4 frag;

float sat(float x){ return clamp(x, 0., 1.); }
float hash(vec2 p){
 vec3 q = fract(p.xyx * vec3(.1031, .1030, .0973));
 q += dot(q, q.yzx + 33.33);
 return fract((q.x + q.y) * q.z);
}
float box(vec2 a, vec2 s, float r){
 vec2 q = abs(a) - s + r;
 return min(max(q.x, q.y), 0.) + length(max(q, 0.)) - r;
}
float lum(vec3 a){ return dot(a, vec3(.299, .587, .114)); }
float smoothnoise(vec2 v){
 vec2 a = floor(v), b = fract(v);
 b = b * b * (3. - 2. * b);
 return mix(mix(hash(a), hash(a + vec2(1, 0)), b.x), mix(hash(a + vec2(0, 1)), hash(a + 1.), b.x), b.y);
}

void main(){
 vec4 c = (rack > .05 && (kind == 0 || kind == 10 || kind == 11 || kind == 23 || kind == 24 || kind == 31 || kind == 40 || kind == 41 || kind == 42 || kind == 43))
  ? textureLod(tex, uv, rack) * color
  : texture(tex, uv) * color;

 vec3 N = normalize(cross(dFdx(pt), dFdy(pt)));
 vec3 V = normalize(eye - pt);
 if(dot(N, V) < 0.) N = -N;
 vec3 L = normalize(vec3(-.48, .84, .42));
 vec2 p = uv - .5;
 float g = hash(floor(uv * 1510.));

 // kind 3: Soft radial glow / star / volumetric beam
 if(kind == 3){
  c.a *= exp(-4. * pow(length(p * 1.88), 2.)) * (1. - smoothstep(.41, .5, max(abs(p.x), abs(p.y))));
 }

 // kind 5: Realistic 3D Blue Earth with clouds & atmospheric rim
 if(kind == 5){
  float light = sat(dot(N, normalize(vec3(-.66, .51, .54))));
  float r = 1. - sat(dot(V, N));
  vec3 land = mix(c.rgb, vec3(lum(c.rgb)), .35);
  vec2 q = uv * vec2(48., 28.);
  q.y += .42 * sin(q.x * 2.) + .18 * cos(5. * q.x + 3.5 * q.y);
  float a = smoothnoise(q);
  float clouds = smoothstep(.45, .79, .39*a + .20*smoothnoise(q*4. + a) + .25*smoothnoise(q*10. + 2.*a) + .16*smoothnoise(q*27.));
  land = land * 1.48 + vec3(.027, .048, .078) + .46 * clouds;
  c.rgb = land * (.18 + 1.06 * light) + pow(r, 2.7) * vec3(.20, .49, .82) + pow(r, 6.) * vec3(.65, .83, 1.0);
  c.rgb += pow(light, 7.) * vec3(.28, .24, .22);
  c.rgb -= max(c.rgb - .66, vec3(0.)) * .68;
 }

 // kind 7 / 8: 3D Casino poker chip face & rim
 if(kind == 7 || kind == 8){
  vec2 q = uv - .5;
  float r = length(q);
  if(kind == 7){
   c.rgb *= .94 + .1 * g;
   if(r > .31 && fract(atan(p.y, p.x) * 1.273 + .07) > .58) c.rgb = vec3(.887, .832, .755);
   if(abs(r - .306) < .016 || abs(r - .387) < .007 || abs(r - .457) < .007) c.rgb *= .6;
   if(r < .306) c.rgb = vec3(.817, .789, .689);
   if(abs(r - .247) < .008 || abs(r - .264) < .006) c.rgb = vec3(.53, .29, .15);
  } else if(fract(uv.x * 8. + .07) > .58){
   c.rgb = vec3(.90, .841, .75);
  }
  c.rgb *= .48 + .57 * sat(dot(N, L)) + .15 * g;
 }

 // kind 10: Scene backdrop / photo plate with DOF + desat + cinema tint
 if(kind == 10){
  c.rgb = mix(c.rgb, vec3(lum(c.rgb)) * .80, bw);
  c.rgb *= vec3(.97, 1.0, 1.08);
  c.rgb += .028 * vec3(.28, .46, .68);
  c.rgb += strength * vec3(1., .08, .035);
 }

 // kind 11: Lit 3D cutout / investigator / layered hero with soft rim-highlight + DOF
 if(kind == 11){
  float l = .48 + .56 * sat(dot(N, vec3(-.28, .42, .88)));
  c.rgb = c.rgb * l;
  c.rgb += vec3(.82, .70, .48) * smoothstep(.24, 1., lum(c.rgb)) * .085;
  c.rgb = mix(c.rgb, vec3(lum(c.rgb) * .72), bw);
 }

 // kind 12: Glossy 3D rounded pill (red / green / amber) with moving diagonal glass sheen & thin crisp rim!
 if(kind == 12){
  float d = box(p * vec2(2., 1.), vec2(.985, .485), .095);
  c.a *= 1. - smoothstep(-.003, .003, d);
  float light = .72 + .32 * sat(dot(N, vec3(.18, .53, .82))) + .05 * (g - .5);
  c.rgb *= light * (.94 - .16 * p.y);
  // Diagonal specular gloss sweep matching DffBJweOo9e 1950s pill
  float sweepX = p.x + 1.35 * p.y - focus;
  c.rgb += .38 * exp(-10. * abs(sweepX));
  c.rgb += .14 * pow(abs(p.y) * 2., 4.) + .06 * pow(abs(p.x) * 2., 3.);
  // Thin crisp white/bright rim highlight along pill edge
  c.rgb += .52 * smoothstep(-.022, -.001, d);
 }

 // kind 13: Metallic specular title / 3D typography
 if(kind == 13){
  float diff = sat(dot(N, normalize(vec3(-.49, .36, .94))));
  float gloss = pow(sat(dot(reflect(-V, N), normalize(vec3(.43, .46, .76)))), 8.);
  float edge = abs(dot(N, V));
  float line = exp(-pow((pt.x - .36 * pt.y - focus) * 3.1, 2.));
  c.rgb *= .52 + .52 * diff;
  c.rgb += vec3(1., .95, .88) * (.08 * gloss + .18 * line + .12 * pow(sat(1. - edge), 2.));
  c.rgb *= .88 + .15 * uv.y + .05 * g;
 }

 // kind 14 / 15: 3D R6-curved floating document / newspaper with UV-locked Multiply yellow highlights!
 // FIXED v5.0: Removed legacy R6 photo-slot overwrite so custom newspaper PNGs render 100% intact!
 // kind 14: 2-line Multiply yellow highlight (strength = 0..2); kind 15: 3-line Multiply yellow highlight (strength = 0..3)
 if(kind == 14 || kind == 15){
  float light = .78 + .24 * sat(dot(N, normalize(vec3(-.55, .68, .68))));
  c.rgb *= light * (.96 + .06 * g);
  c.rgb *= 1. - .07 * exp(-abs(p.y) * 200.);
  if(kind == 14 && strength > .005){
   float s1 = sat(strength);
   float s2 = sat(strength - 1.0);
   bool tr1 = (uv.y > .356 && uv.y < .402 && uv.x > .075 && uv.x < .075 + .72 * s1);
   bool tr2 = (uv.y > .468 && uv.y < .512 && uv.x > .075 && uv.x < .075 + .54 * s2);
   if(tr1 || tr2){
    float rough = .92 + .12 * smoothnoise(uv * vec2(80., 35.));
    c.rgb = mix(c.rgb * vec3(1.0, .92, .10) * rough, c.rgb, .08);
   }
  }
  if(kind == 15 && strength > .005){
   float s1 = sat(strength);
   float s2 = sat(strength - 1.0);
   float s3 = sat(strength - 2.0);
   bool row1 = (uv.y > .183 && uv.y < .217 && uv.x > .048 && uv.x < .048 + .72 * s1);
   bool row2 = (uv.y > .228 && uv.y < .262 && uv.x > .048 && uv.x < .048 + .82 * s2);
   bool row3 = (uv.y > .276 && uv.y < .310 && uv.x > .048 && uv.x < .048 + .76 * s3);
   if(row1 || row2 || row3){
    float rough = .92 + .12 * smoothnoise(uv * vec2(80., 35.));
    c.rgb = mix(c.rgb * vec3(1.0, .92, .10) * rough, c.rgb, .08);
   }
  }
 }

 // kind 16: Glowing curved blue CRT screen glass
 if(kind == 16){
  float r = length(p * vec2(.6, 1.));
  c.rgb = vec3(.072, .135, .26) + vec3(.31, .45, .66) * pow(1. - r, 2.);
  c.rgb += .24 * exp(-2.2 * length((p + vec2(.33, .38)) * vec2(2., 1.15))) + .018 * sin(uv.y * 1285.);
  c.a *= 1. - smoothstep(-.006, .001, box(p, vec2(.496), .038));
 }

 // kind 17 / 18: Soft bottom-fade shadow / edge feather
 if(kind == 17) c.a *= smoothstep(.1, .94, uv.y);
 if(kind == 18){
  c.rgb = mix(c.rgb, vec3(lum(c.rgb)), .45);
  c.rgb *= vec3(.95, .89, .89);
  c.a *= smoothstep(.12, .72, uv.y);
 }

 // kind 19: Anamorphic light streak
 if(kind == 19){
  float r = length(p);
  c.a *= exp(-abs(p.y) * 49.) * (1. - smoothstep(.0, .49, r));
 }

 // kind 20: Yellow highlighter sweep on FANDATION strip
 if(kind == 20){
  float value = dot(c.rgb, vec3(.33));
  c.rgb = mix(c.rgb, c.rgb * vec3(1., .87, .07),
   smoothstep(.06, .56, value) * smoothstep(0., .007, strength - uv.x) *
   smoothstep(.362, .39, uv.x) * smoothstep(.3, .356, uv.y) * (1. - smoothstep(.637, .682, uv.y)));
 }

 // kind 22: Glowing 3D geodesic flight arc
 if(kind == 22){
  if(uv.x > strength) discard;
  float s = abs(uv.y - .5) * 2.;
  c.a *= 1. - smoothstep(.22, 1., s);
  c.rgb += .55 * exp(-11. * s);
 }

 // kind 23: TRUE MULTI-PLANE 3D DIORAMA RGBA LAYER (clean alpha + optional DOF + cinema grade + desat!)
 if(kind == 23){
  // Use crisp unblurred alpha at edge while blurring RGB via rack LOD so cutout silhouettes stay clean!
  float origA = texture(tex, uv).a * color.a;
  c.a = mix(origA, c.a, smoothstep(0., 2.4, rack) * .65);
  c.rgb = mix(c.rgb, vec3(lum(c.rgb)) * .78, bw);
  c.rgb *= vec3(.98, 1.0, 1.05);
  c.rgb += strength * vec3(1., .09, .04);
 }

 // kind 24: DffBJweOo9e-STYLE FLAT TEXTURED INK TYPOGRAPHY (paper-grit + subtle vertical sheen + optional light-blur sweep!)
 if(kind == 24){
  float grit = .84 + .22 * smoothnoise(uv * vec2(190., 95.)) + .10 * g;
  c.rgb *= grit;
  // Subtle top-to-bottom metallic/editorial sheen
  c.rgb *= .92 + .18 * (1. - uv.y);
  // Animated diagonal light-sweep glow (used for 1950s-style ribbon text reveal!)
  if(strength > .01){
   float sw = exp(-pow((uv.x - focus) * 4.5, 2.));
   c.rgb += vec3(1., .96, .90) * sw * strength;
  }
 }

 // kind 25: DARK ENGRAVED CENTRAL BANK LIMESTONE / GRANITE LEDGER FLOOR (replaces Moon in S05!)
 if(kind == 25){
  vec2 q = uv * vec2(18., 18.);
  float n1 = smoothnoise(q);
  float n2 = smoothnoise(q * 3.7 + n1 * 1.3);
  float n3 = smoothnoise(q * 14. + n2);
  // Subtle architectural grid lines engraved into dark bank stone
  vec2 gf = abs(fract(uv * vec2(10., 16.)) - .5);
  float gridLine = 1. - smoothstep(.475, .498, max(gf.x, gf.y));
  float stone = .14 + .12 * n1 + .07 * n2 + .04 * n3 + .035 * g;
  stone *= (.86 + .14 * gridLine);
  // Warm raking overhead spotlight on stone floor
  float spot = exp(-length(p * vec2(1.45, 1.35)) * 1.85);
  c.rgb = vec3(stone) * vec3(.94, .95, 1.02) * (.52 + 1.25 * spot);
  // Soft far-edge fade into deep dark horizon
  float horizonFade = smoothstep(.0, .14, uv.y) * smoothstep(1., .86, uv.y);
  c.a *= horizonFade;
 }

 // kind 26: 3D BRUSHED-STEEL VAULT LOCK RING / CYBER SECURITY RING (replaces Moon in S01 & S12!)
 if(kind == 26){
  vec2 q = uv - .5;
  float r = length(q);
  float ang = atan(q.y, q.x);
  // Concentric brushed-steel vault ring with tick notches!
  float ringBand = smoothstep(.36, .372, r) * (1. - smoothstep(.478, .49, r));
  float innerRim = smoothstep(.368, .374, r) * (1. - smoothstep(.382, .388, r));
  float outerRim = smoothstep(.468, .474, r) * (1. - smoothstep(.482, .488, r));
  float ticks = smoothstep(.62, .78, sin(ang * 36. + strength * 4.)) * smoothstep(.395, .41, r) * (1. - smoothstep(.445, .46, r));
  float brushed = .72 + .28 * sin(r * 220. + ang * 3.) * .35 + .15 * g;
  float spec = pow(sat(dot(N, normalize(vec3(-.45, .65, .75)))), 3.);
  c.rgb = color.rgb * brushed * (.45 + .85 * spec);
  c.rgb += vec3(1., .82, .62) * (innerRim * .55 + outerRim * .45);
  c.rgb += vec3(1., .22, .16) * ticks * (.65 + .35 * sin(time * .18 + ang * 4.));
  c.a = ringBand * color.a;
 }

 // kind 27: RETRO TEXTURED ORANGE/GOLD ROUNDED CARD WITH CRISP WHITE BORDER (DffBJweOo9e INTO A NUCL*AR BILLBOARD!)
 if(kind == 27){
  float d = box(p * vec2(1.75, 1.), vec2(.86, .48), .075);
  c.a *= 1. - smoothstep(-.004, .004, d);
  float grainTex = .88 + .18 * smoothnoise(uv * vec2(140., 80.)) + .07 * g;
  float grad = 1.06 - .24 * uv.y + .14 * exp(-length(p * 2.2));
  c.rgb *= grainTex * grad;
  // Crisp thin white retro card rim
  float rim = smoothstep(-.018, -.005, d) * (1. - smoothstep(-.003, .003, d));
  c.rgb = mix(c.rgb, vec3(1., .97, .88), rim * .88);
 }

 // kind 28: CRIMSON DASHED-BORDER CARD (DffBJweOo9e Warhead Red Card -> SWIFT New York Card!)
 if(kind == 28){
  float d = box(p * vec2(1.4, 1.), vec2(.68, .48), .06);
  c.a *= 1. - smoothstep(-.004, .004, d);
  float grainTex = .86 + .16 * smoothnoise(uv * vec2(120., 80.)) + .06 * g;
  c.rgb *= grainTex * (.88 + .25 * exp(-length(p * 2.0)));
  // White dashed inner border
  float bd = abs(d + .022);
  float dash = step(.45, fract((abs(p.x) + abs(p.y)) * 18.));
  float line = (1. - smoothstep(.003, .007, bd)) * dash;
  c.rgb = mix(c.rgb, vec3(1., .96, .92), line * .85);
 }

 // kind 29: VOLUMETRIC OVERHEAD LIGHT BEAM CONE (Hanging War-Room & Casino Lamps!)
 if(kind == 29){
  // Triangle/cone beam spreading downward from top-center (uv.y = 0 -> 1)
  float halfW = mix(.08, .50, uv.y);
  float horiz = 1. - smoothstep(halfW * .45, halfW, abs(p.x));
  float vert = smoothstep(0., .08, uv.y) * pow(1. - uv.y, 1.35);
  float dustS = .82 + .18 * smoothnoise(uv * vec2(18., 12.) + vec2(0., -time * .008));
  c.a *= horiz * vert * dustS;
 }

 // kind 30: ARCHITECTURAL BANK VAULT CYBER-MATRIX BACKDROP (ZERO MOON — S12 Climax!)
 if(kind == 30){
  // Monumental dark steel vault columns + subtle rising amber-gold cyber data streams + warm lower rim halo!
  float archR = length(vec2(p.x * 1.18, (p.y + .06) * .92));
  // Subtle concentric architectural vault ribs (not a solid sphere — dark transparent steel arches!)
  float ribs = smoothstep(.82, .96, cos(archR * 32.)) * smoothstep(.18, .55, archR) * (1. - smoothstep(.52, .75, archR));
  // Vertical golden cyber-ledger data columns rising in background
  float colId = floor(uv.x * 46.);
  float colPhase = hash(vec2(colId, 7.1));
  float colLine = smoothstep(.35, .49, abs(fract(uv.x * 46.) - .5));
  float colFlow = smoothstep(.55, .95, sin(uv.y * 28. + time * (.06 + .08 * colPhase) + colPhase * 20.));
  float colMask = smoothstep(.08, .42, abs(p.x)) * (1. - smoothstep(.42, .52, abs(p.x))) * smoothstep(.92, .35, uv.y);
  // Warm golden-amber horizon backlighting behind the 5 investigators' shoulders
  float halo = exp(-length(vec2(p.x * 1.35, (p.y - .16) * 1.85)) * 2.15);
  float upperFade = smoothstep(.02, .32, uv.y);
  vec3 base = vec3(.028, .032, .048) + vec3(.14, .11, .09) * ribs * .42;
  base += vec3(.95, .58, .18) * halo * .58;
  base += vec3(.95, .42, .14) * (1. - colLine) * colFlow * colMask * .24;
  // Subtle vertical steel pillars framing outer edges
  float pillars = smoothstep(.34, .46, abs(p.x)) * (.5 + .5 * sin(uv.x * 120.));
  base += vec3(.08, .09, .12) * pillars * .35;
  c.rgb = base * upperFade + vec3(.018, .020, .030) * (1. - upperFade);
  c.rgb += .025 * g;
 }

 // kind 31: LIVE SECURITY CCTV NIGHT-VISION MONITOR FEED + SCANLINES + SIGNAL-LOST STATIC!
 // strength = 0 -> live green phosphor CCTV; strength = 1 -> snowy TV static NO SIGNAL!
 if(kind == 31){
  float y = lum(c.rgb);
  vec3 nightv = vec3(y * .32, y * 1.18 + .04, y * .55);
  float scan = .86 + .14 * sin(uv.y * 240. + time * .4);
  float snow = hash(floor(uv * vec2(160., 220.)) + floor(time) * 3.17);
  float band = smoothstep(.78, .98, sin(uv.y * 22. + time * 1.8));
  vec3 staticCol = vec3(.14 + .62 * snow) * (.75 + .45 * band);
  c.rgb = mix(nightv * scan, staticCol, sat(strength));
  float vig = 1. - .52 * pow(length(p * 1.45), 2.2);
  c.rgb *= vig;
  float rim = smoothstep(.475, .492, max(abs(p.x), abs(p.y)));
  c.rgb = mix(c.rgb, vec3(.22, .36, .28), rim * (1. - strength * .7));
 }

 // kind 32: TACTICAL ROTATING RADAR SWEEP RING (for 3D Esri Satellite Maps & Tracking!)
 if(kind == 32){
  float r = length(p * 2.);
  float ang = atan(p.y, p.x);
  float sweepA = fract((ang / 6.283185) + time * .022);
  float wedge = pow(sweepA, 5.5) * (1. - smoothstep(.94, 1.0, r));
  float rings = smoothstep(.03, .0, abs(r - .95)) + smoothstep(.02, .0, abs(r - .62)) + smoothstep(.02, .0, abs(r - .30));
  float crossL = (smoothstep(.012, .0, abs(p.x)) + smoothstep(.012, .0, abs(p.y))) * (1. - smoothstep(.95, 1.0, r)) * .35;
  c.rgb = color.rgb * (1.25 + .6 * rings);
  c.a = sat(wedge * .65 + rings * .85 + crossL) * color.a * (1. - smoothstep(.98, 1.02, r));
 }

 // kind 33: GLOWING 3D COMET BORDER TRAIL around Forensic Evidence Sheets!
 // focus = phase around perimeter [0..1]
 if(kind == 33){
  vec2 ap = abs(p);
  float edgeD = abs(max(ap.x, ap.y) - .482);
  float border = 1. - smoothstep(.004, .016, edgeD);
  float perim = 0.;
  if(ap.y >= ap.x) perim = (p.y < 0.) ? (uv.x * .25) : (.50 + (1. - uv.x) * .25);
  else             perim = (p.x > 0.) ? (.25 + uv.y * .25) : (.75 + (1. - uv.y) * .25);
  float distC = fract(focus - perim);
  float comet = pow(1. - distC, 4.2);
  c.rgb = color.rgb * (1.1 + 1.4 * comet);
  c.a = border * (.18 + .95 * comet) * color.a;
 }

 // kind 34: SLEEK FROSTED TRANSLUCENT GLASS PILL (Minimalist Editorial Outro / CTA & Magnifying Loupe Pill!)
 if(kind == 34){
  float d = box(p * vec2(2.4, 1.), vec2(1.17, .47), .44);
  c.a = (1. - smoothstep(-.005, .005, d)) * color.a;
  float rim = smoothstep(-.038, -.004, d) * (1. - smoothstep(-.002, .005, d));
  float sheen = .20 * exp(-5.5 * abs(p.x + p.y * 1.15 - focus));
  float frost = .92 + .12 * smoothnoise(uv * vec2(95., 40.)) + .04 * g;
  c.rgb = c.rgb * frost * (.84 + .18 * (1. - uv.y)) + vec3(.96, .98, 1.) * (rim * .88 + sheen);
 }

 // kind 35: MULTIPLY-STYLE YELLOW HIGHLIGHTER STROKE (tactile soft dry edges!)
 if(kind == 35){
  if(uv.x > strength) discard;
  float rough = 1. - .15 * smoothnoise(uv * vec2(45., 18.));
  float edgeY = smoothstep(0., .12, uv.y) * smoothstep(1., .88, uv.y);
  c.rgb = color.rgb * rough;
  c.a = color.a * edgeY;
 }

 // kind 36: HAND-DRAWN ROUGH RED PEN OVAL CIRCLE (DhXxC38INW1 1.18-loop Trim Paths oval!)
 if(kind == 36){
  vec2 q = p * vec2(2.05, 2.35);
  float ang = atan(q.y, q.x);
  float prog = fract((2.35 - ang) / 6.283185);
  float wobble = 0.042 * sin(ang * 3.0 + 0.7) + 0.022 * cos(ang * 5.0 - 1.1);
  float r_oval = length(q) + wobble;
  float d1 = abs(r_oval - 0.88);
  float d2 = abs(length(q - vec2(0.02, 0.03)) + wobble - 0.84);
  float ink1 = (1.0 - smoothstep(0.014, 0.034, d1)) * step(prog, strength * 1.18);
  float ink2 = (1.0 - smoothstep(0.012, 0.030, d2)) * step(prog + 1.0, strength * 1.18);
  float penRough = 0.84 + 0.24 * smoothnoise(uv * vec2(90., 90.));
  c.rgb = color.rgb * penRough;
  c.a = sat(max(ink1, ink2)) * color.a;
 }

 // kind 37: LIVE ANIMATED EDITORIAL AUDIO WAVEFORM (DhXxC38INW1 16fps stepped speech bars!)
 if(kind == 37){
  float x = uv.x;
  if(x > strength) discard;
  float env = smoothstep(0.0, 0.12, x) * smoothstep(1.0, 0.88, x);
  float barId = floor(x * 135.0);
  float barX = abs(fract(x * 135.0) - 0.5);
  float barMask = 1.0 - smoothstep(0.28, 0.45, barX);
  float t16 = floor(time * 16.0 / 30.0);
  float burst = pow(sat(0.5 + 0.5 * sin(barId * 0.22 - t16 * 0.55) * cos(barId * 0.07 + t16 * 0.23)), 1.6);
  float amp = (0.04 + 0.42 * burst * (0.4 + 0.6 * hash(vec2(barId, t16 * 0.1)))) * env;
  float inBar = 1.0 - smoothstep(amp - 0.015, amp + 0.015, abs(p.y));
  float centerLine = 1.0 - smoothstep(0.008, 0.018, abs(p.y));
  c.rgb = color.rgb;
  c.a = sat(max(inBar * barMask, centerLine * 0.65)) * color.a;
 }

 // kind 38: JAGGED TORN-PAPER UPWARD DISSOLVE (DhXxC38INW1 newspaper tear matte; photo = tear heightmap!)
 if(kind == 38){
  float light = .78 + .24 * sat(dot(N, normalize(vec3(-.55, .68, .68))));
  c.rgb *= light * (.96 + .06 * g);
  float hVal = texture(photo, uv).r;
  if(hVal < strength) discard;
  float rim = 1.0 - smoothstep(0.0, 0.028, hVal - strength);
  c.rgb = mix(c.rgb, vec3(0.95, 0.93, 0.88), rim * 0.85 * step(0.01, strength));
 }

 // kind 39: TRANSLUCENT CRIMSON SEARCH CIRCLE + ANIMATED DASHED WHITE PERIMETER
 if(kind == 39){
  float r = length(p * 2.0);
  float ang = atan(p.y, p.x);
  float fillA = (1.0 - smoothstep(0.93, 0.96, r)) * (0.48 + 0.14 * smoothnoise(uv * 16.0));
  float rimRing = 1.0 - smoothstep(0.012, 0.026, abs(r - 0.955));
  float dashes = step(0.45, fract(ang * 14.0 / 6.283185 + time * 0.008));
  c.rgb = mix(color.rgb, vec3(0.96, 0.96, 0.98), rimRing * dashes);
  c.a = sat(max(fillA, rimRing * dashes * 0.95)) * color.a;
 }

 // kind 40: SOFT PROCEDURAL UV EDGE-FEATHERED 3D MAP / WIDE PANORAMIC BG PLANE (ZERO HARD LAYER EDGE CUTS!)
 // strength = feather margin (default 0.085 when 0); bw = desaturation
 if(kind == 40){
  float fw = (strength > 0.005) ? strength : 0.085;
  float ex = smoothstep(0.0, fw, uv.x) * smoothstep(1.0, 1.0 - fw, uv.x);
  float ey = smoothstep(0.0, fw * 1.15, uv.y) * smoothstep(1.0, 1.0 - fw * 1.15, uv.y);
  c.rgb = mix(c.rgb, vec3(lum(c.rgb)) * .88, bw);
  c.a *= ex * ey;
 }

 // kind 41: CURVED CIRCULAR BOTTOM-TO-TOP ARC WIPE (Dg2JFOSIKPd & Dgm-Q8youTK organic paper sweep!)
 // strength = progress [-0.05 .. 1.30]
 if(kind == 41){
  float prog = strength;
  float arch = (1.0 - uv.y) + 0.22 * (4.0 * p.x * p.x);
  float mask = 1.0 - smoothstep(prog - 0.030, prog + 0.015, arch);
  float rim = exp(-pow((arch - prog) * 38.0, 2.0)) * smoothstep(0.0, 0.08, prog) * (1.0 - smoothstep(1.12, 1.28, prog));
  c.rgb += vec3(0.24, 0.22, 0.18) * rim;
  c.a *= mask;
 }

 // kind 42: ANIMATED SELECTIVE-COLOR DESATURATION RAMP (Dg2JFOSIKPd S04/S05!)
 // bw = outer desaturation [0..1]; focus = protected hero oval radius (default 0.34); strength = hero boost
 if(kind == 42){
  float rad = (focus > 0.05 && focus < 1.2) ? focus : 0.34;
  float dHero = length(p * vec2(1.15, 0.92));
  float outerMask = smoothstep(rad * 0.65, rad * 1.45, dHero);
  vec3 mono = vec3(lum(c.rgb)) * .86;
  c.rgb = mix(c.rgb, mono, bw * outerMask);
  c.rgb += (1.0 - outerMask) * strength * vec3(0.14, 0.10, 0.04);
 }

 // kind 43: CHIAROSCURO 3-PLANE DIRECTIONAL RIM-LIT CUTOUT (DhDGyiqSMKD Petrov Bunker S04/S12!)
 // strength = crimson/amber rim intensity [0..1] on LEFT/TOP silhouette alpha boundary only!
 if(kind == 43){
  float origA = texture(tex, uv).a * color.a;
  c.a = mix(origA, c.a, smoothstep(0., 2.4, rack) * .65);
  c.rgb = mix(c.rgb, vec3(lum(c.rgb)) * .80, bw);
  float aLeft = texture(tex, clamp(uv - vec2(0.010, -0.006), vec2(0.0), vec2(1.0))).a;
  float rimEdge = sat((origA - aLeft) * 2.4) * smoothstep(0.15, 0.55, origA);
  c.rgb += rimEdge * strength * vec3(0.95, 0.12, 0.18) * 1.45;
 }

 // kind 44: JAGGED VERTICAL DRIP / WAVE MATTE WIPE (Dg2JFOSIKPd S06->S07!)
 // strength = progress [-0.1..1.25] dripping top-to-bottom with organic finger waves!
 if(kind == 44){
  float fingers = 0.14 * sin(uv.x * 26.0 + 1.2) + 0.09 * smoothnoise(vec2(uv.x * 18.0, 2.3)) + 0.06 * sin(uv.x * 61.0);
  float edge = uv.y - fingers;
  float mask = 1.0 - smoothstep(strength - 0.025, strength + 0.018, edge);
  c.a *= mask;
 }

 // kind 45: WAVE-WARP EXPOSURE VANISH (Dg2JFOSIKPd S07->S08!)
 // strength = warp/flash intensity [0..1]
 if(kind == 45){
  vec2 wuv = clamp(uv + vec2(0.032 * strength * sin(uv.y * 28.0 + time * 0.8), 0.022 * strength * cos(uv.x * 18.0)), vec2(0.001), vec2(0.999));
  vec4 wc = texture(tex, wuv) * color;
  wc.rgb += vec3(0.85, 0.88, 0.94) * strength * 0.65;
  c = wc;
 }

 // kind 46: STRICTLY DOWNWARD (+Y) HALFTONE CAST PLUME (DhDGyiqSMKD S09 'Moscow would strike back'!)
 // Draws downward-only dotted glow strictly BELOW glyph strokes (ZERO top halo!)
 if(kind == 46){
  float plume = 0.0;
  for(int k = 1; k <= 6; k++){
   float dy = float(k) * 0.016;
   float sampleA = texture(tex, clamp(uv - vec2(0.0, dy), vec2(0.0), vec2(1.0))).a;
   plume += sampleA * (1.0 - float(k) / 7.2);
  }
  vec2 px = uv * vec2(180., 90.);
  float dotM = smoothstep(0.45, 0.18, length(fract(px) - 0.5));
  float castA = sat(plume * 0.34) * dotM * (1.0 - smoothstep(0.15, 0.45, c.a));
  vec3 plumeCol = color.rgb * 0.85;
  c.rgb = mix(plumeCol, c.rgb, smoothstep(0.1, 0.5, c.a));
  c.a = max(c.a, castA * color.a * 0.78);
 }

 // kind 47: VOLUMETRIC DOMAIN-WARPED FBM BILLOWING SMOKE / CLOUD VEIL (Dd08TpPONpx + DhDGyiqSMKD + Dgm-Q8youTK!)
 // strength = parting/erosion threshold [0..1] (0 = full dense cloud veil, 1 = completely dissipated)
 // focus = turbulence drift speed multiplier; bw = backlit contrast lift
 if(kind == 47){
  float spd = (focus > 0.05 && focus < 8.0) ? focus : 1.0;
  vec2 q = uv * vec2(3.4, 4.2) + vec2(time * 0.0085 * spd, -time * 0.011 * spd);
  vec2 w1 = vec2(smoothnoise(q * 1.3 + vec2(1.7, 9.2)), smoothnoise(q * 1.3 + vec2(8.3, 2.8)));
  vec2 q2 = q + (w1 - 0.5) * 1.65;
  float fbm = 0.50 * smoothnoise(q2 * 1.15)
            + 0.28 * smoothnoise(q2 * 2.4 + vec2(3.1, -1.7))
            + 0.14 * smoothnoise(q2 * 5.0 + vec2(-2.4, 4.6))
            + 0.08 * smoothnoise(q2 * 10.2);
  float edge = smoothstep(0.0, 0.24, uv.x) * smoothstep(1.0, 0.76, uv.x)
             * smoothstep(0.0, 0.24, uv.y) * smoothstep(1.0, 0.76, uv.y);
  float thresh = mix(0.16, 0.76, sat(strength));
  float billow = smoothstep(thresh, thresh + 0.34, fbm);
  float litF = smoothstep(0.22, 0.80, fbm + 0.18 * (1.0 - uv.y));
  c.rgb = color.rgb * mix(0.56, 1.18 + 0.22 * bw, litF);
  c.a = billow * edge * color.a;
 }

 // kind 48: DYNAMIC ROAMING FLASHLIGHT / CONICAL MUSEUM SPOTLIGHT BEAM (Dd08TpPONpx f0553 & f0975!)
 // focus = cone spread width [0.15..1.2]; strength = top-narrow apex factor [0=wide projector, 1=tight ceiling spot]
 if(kind == 48){
  float spread = (focus > 0.05 && focus < 2.5) ? focus : 0.45;
  float apexW = mix(0.22, 0.035, sat(strength));
  float halfW = mix(apexW, spread, pow(uv.y, 0.85));
  float coneX = 1.0 - smoothstep(halfW * 0.52, halfW * 1.12, abs(p.x));
  float topFeather = mix(0.26, 0.05, sat(strength));
  float coneY = smoothstep(0.0, topFeather, uv.y) * smoothstep(1.0, 0.12, uv.y);
  float motes = 0.86 + 0.14 * smoothnoise(uv * vec2(14., 10.) + vec2(0.0, -time * 0.012));
  float core = exp(-abs(p.x) / max(0.04, halfW * 0.65)) * (1.0 - uv.y * 0.55);
  c.rgb = color.rgb * (0.95 + 0.55 * core);
  c.a = coneX * coneY * motes * color.a;
 }

 // kind 49: MAGNIFYING LOUPE TRAPEZOID PROJECTION BEAM / DIAGONAL GLASS GLARE (Dd08TpPONpx f0645 & f0806!)
 // bw < 0.5 -> glowing translucent trapezoid beam (narrow top -> wide bottom);
 // bw >= 0.5 -> diagonal framed-glass specular glare sweep (strength = sweep progress 0..1)
 if(kind == 49){
  if(bw < 0.5){
   float topW = (focus > 0.02 && focus < 0.9) ? focus : 0.18;
   float halfW = mix(topW, 0.48, uv.y);
   float inTrap = 1.0 - smoothstep(halfW - 0.03, halfW + 0.015, abs(p.x));
   float edgeGlow = exp(-abs(abs(p.x) - halfW) * 32.0) * 0.55;
   float vert = smoothstep(0.0, 0.08, uv.y) * smoothstep(1.0, 0.82, uv.y);
   c.rgb = color.rgb * (1.0 + edgeGlow);
   c.a = (inTrap * (0.48 + 0.35 * (1.0 - uv.y)) + edgeGlow * 0.45) * vert * sat(strength) * color.a;
  } else {
   float diag = (uv.x * 0.85 + uv.y * 0.55) - mix(-0.45, 1.55, sat(strength));
   float band1 = exp(-pow(diag * 11.0, 2.0));
   float band2 = exp(-pow((diag - 0.14) * 24.0, 2.0)) * 0.55;
   c.rgb = vec3(1.0, 0.99, 0.96);
   c.a = sat(band1 + band2) * color.a;
  }
 }

 // kind 50: CONCENTRIC PULSING RETRO OPTICAL-WAVE BANDS (DYURMKHoayc Warren Buffett & DhSwpH1oXzC!)
 // color = primary accent band (e.g. crimson/yellow); focus = stripe frequency; strength = organic wave wobble
 if(kind == 50){
  float freq = (focus > 1.0 && focus < 30.0) ? focus : 9.5;
  float wob = (strength > 0.01) ? strength : 0.14;
  vec2 q = p * vec2(1.0, 1.45);
  float ang = atan(q.y, q.x);
  float r = length(q) + wob * sin(ang * 3.0 + time * 0.035) + (wob * 0.55) * cos(ang * 5.0 - time * 0.025);
  float wave = sin(r * freq * 3.14159 - time * 0.08);
  float band = smoothstep(-0.08, 0.08, wave);
  vec3 cream = vec3(0.93, 0.91, 0.87);
  float paperG = 0.91 + 0.13 * smoothnoise(uv * vec2(110., 160.)) + 0.04 * g;
  c.rgb = mix(cream, color.rgb, band) * paperG;
  c.rgb *= (1.0 - 0.22 * pow(length(p * 1.25), 2.0));
  c.a = color.a;
 }

 // kind 51: WHITE BACKLIGHT PORTAL FRAME AURA (Dd08TpPONpx f0280 Push-In & f1017 Reverse Pinhole Portal!)
 // focus = inner rectangular hole half-size [0.05..0.46]; strength = bloom intensity [0..2]
 if(kind == 51){
  float hole = (focus > 0.02 && focus < 0.49) ? focus : 0.28;
  float d = box(p, vec2(hole, hole * 0.72), 0.02);
  float outerHalo = exp(-max(0.0, d) * (5.5 / max(0.35, strength)));
  float innerRim = exp(-abs(d) * 42.0);
  float rays = 0.88 + 0.12 * smoothnoise(vec2(atan(p.y, p.x) * 6.0, length(p) * 8.0 - time * 0.04));
  float edgeFade = smoothstep(0.0, 0.16, uv.x) * smoothstep(1.0, 0.84, uv.x)
                 * smoothstep(0.0, 0.16, uv.y) * smoothstep(1.0, 0.84, uv.y);
  c.rgb = color.rgb * (1.1 + 0.8 * innerRim) * rays;
  c.a = sat(outerHalo * 0.92 + innerRim * 0.65) * edgeFade * color.a;
 }

 if(c.a < .004) discard;
 frag = c;
}
