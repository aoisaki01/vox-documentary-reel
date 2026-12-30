#version 330
uniform sampler2D screen;
uniform float blur, flash, tm, grain, smear, red, fall, iris;
in vec2 v;
out vec4 color;

float h(vec2 p){
 vec3 q = fract(p.xyx * vec3(.1031, .1030, .0973));
 q += dot(q, q.yzx + 33.33);
 return fract((q.x + q.y) * q.z);
}

void main(){
 vec2 u = vec2(v.x, 1. - v.y);
 vec2 p = u - .5;
 float r = length(p * vec2(.88, 1.21));

 // Exact 16.0 FPS stepped grain clock matching DhXxC38INW1 (1010101010101011!)
 float tm16 = floor(floor(tm + 0.5) * 16.0 / 30.0);

 // Soft analog micro-blur + peripheral optical vignette blur + subtle directional smear
 float f = blur + fall * .0058 * smoothstep(.26, .72, r);
 // Subtle +/-1.7px Cyan-left / Red-right analog print chromatic aberration (DhXxC38INW1 1:1 loupe!)
 vec2 ca = vec2(0.00165, 0.0) * (0.75 + 0.65 * r);
 vec3 a = vec3(
  texture(screen, clamp(u + ca, vec2(.001), vec2(.999))).r,
  texture(screen, u).g,
  texture(screen, clamp(u - ca, vec2(.001), vec2(.999))).b
 );
 vec3 s = a * 1.95;
 vec3 b = vec3(0.);
 for(int i = 0; i < 12; i++){
  float j = float(i);
  vec2 dir = vec2(cos(j * 2.4), sin(j * 2.4)) * (.16 + .062 * j);
  vec2 q = clamp(u + f * dir * vec2(1., .56) + p * (j - 5.5) * .12 * smear, vec2(.001), vec2(.999));
  s += texture(screen, q).rgb;
  vec3 l = textureLod(screen, clamp(u + dir * .020 * vec2(1., .56), vec2(.001), vec2(.999)), 3.2).rgb;
  b += max(vec3(0.), l - .68);
 }
 vec3 c = s / 13.95 + b * .044;

 // Gentle analog print edge vignette
 c *= 1. - .36 * smoothstep(.26, .88, r);

 // Soft red cast (alert pulse) + exposure flash
 c = mix(c, vec3(.94, .035, .075) * (.32 + dot(c, vec3(.56, .75, .57))), red);
 c += flash * vec3(1., .92, .84);

 // ==========================================================================
 // EXACT DhXxC38INW1 GLOBAL 45-DEG / 135-DEG DIAGONAL HALFTONE DOT-SCREEN!
 // Measured by 2D FFT at 2.67px perpendicular / 3.77px diagonal pitch!
 // Applied globally over maps, paper, photos, X-ray, AND typography ink!
 // ==========================================================================
 vec2 px = vec2(u.x * 1080., u.y * 1920.);
 vec2 rot45 = vec2(px.x * 0.70710678 - px.y * 0.70710678, px.x * 0.70710678 + px.y * 0.70710678) / 3.77;
 vec2 cell = fract(rot45) - 0.5;
 float dotVal = smoothstep(0.39, 0.14, length(cell));
 float lumC = dot(c, vec3(0.299, 0.587, 0.114));
 // Print dot screen: subtle dark dots on bright/midtones + subtle light paper-tooth dots inside dark ink!
 float darkScreen = 1.0 - 0.165 * (1.0 - dotVal) * smoothstep(0.06, 0.45, lumC);
 float inkTooth   = 0.055 * dotVal * (1.0 - smoothstep(0.08, 0.40, lumC));
 c = c * darkScreen + vec3(inkTooth);

 // 16 FPS stepped organic film grain
 float g = h(floor(px * 0.65) + tm16 * 1.73);
 c += (g - 0.49) * (0.042 + grain * 0.35);

 // Subtle analog contrast curve (rich ink blacks + warm paper highlights)
 c = 1.045 * (c - 0.22) + 0.22;

 // ==========================================================================
 // EXACT DhXxC38INW1 1-STEP STROBE FLASHES (encoded via negative iris values!)
 // -1: Solarized Red/Pink & Cobalt Negative (f0012-13)
 // -2: Deep Blood-Red Monochrome Tint (f0014)
 // -3: Full Inverted Dark Negative Paper (f0098-99)
 // -4: Electric Cyan-Teal Flash #20FFD0 (f0100-101)
 // -5: Bright Inverted White Paper Flash (f1004)
 // ==========================================================================
 if(iris < -0.5){
  float m = floor(-iris + 0.5);
  float y = dot(c, vec3(0.299, 0.587, 0.114));
  if(m < 1.5){
   // Solarized bright crimson/pink & cobalt invert
   vec3 inv = 1.0 - c;
   c = mix(vec3(0.95, 0.12, 0.20), vec3(0.98, 0.78, 0.82), smoothstep(0.25, 0.82, inv.r));
   c = mix(c, vec3(0.06, 0.14, 0.68), smoothstep(0.55, 0.90, c.r - c.b));
  } else if(m < 2.5){
   // Deep blood-red monochrome tint
   c = vec3(y * 1.85 + 0.08, y * 0.06, y * 0.10);
  } else if(m < 3.5){
   // Full dark negative invert (creased paper -> dark slate!)
   c = (1.0 - clamp(c, 0.0, 1.0)) * 0.92 + vec3(0.04, 0.06, 0.05);
  } else if(m < 4.5){
   // Electric cyan-teal flash #20FFD0
   c = mix(vec3(0.06, 0.86, 0.72), vec3(0.22, 1.0, 0.88), y);
  } else {
   // Bright inverted white flash
   c = mix(vec3(0.84, 0.85, 0.84), vec3(0.96, 0.96, 0.95), 1.0 - y * 0.35);
  }
 } else if(iris > 0.){
  float ir = 1. - smoothstep(iris - .022, iris + .012, length(p * vec2(.5625, 1.)));
  c = mix(c, vec3(.145, .255, .485), ir);
 }

 color = vec4(clamp(c, 0.0, 1.0), 1.);
}
