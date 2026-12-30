#version 330
// Unified Parametric Optical Post-Processor (v5.0 — Supports ALL 4 Measured Optical Profiles Across All 8 IG Refs!)
// opt_profile:
//   0 = Clean Cinema 3D Diorama (DffBJweOo9e clean bloom + soft micro-grain)
//   1 = 45-deg Analog Print Halftone (Default — DhXxC38INW1 / DhfXhSQuWc5 / DhDGyiqSMKD / Dg2JFOSIKPd: 2.67px 45-deg dots + +/-1.7px CA + 16fps grain)
//   2 = 6.0px Radial Square Dot-Matrix (Dgm-Q8youTK / DffBJweOo9e FFT 5.89-6.35px screen-door w/ feathered center oval!)
//   3 = Retro CRT RGB Subpixel Aperture-Grille (DgujeppoY3a CERN 1990 phosphor lattice!)
uniform sampler2D screen;
uniform float blur, flash, tm, grain, smear, red, fall, iris, opt_profile, rgb_split;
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
 float prof = floor(opt_profile + 0.5);

 // Exact 16.0 FPS stepped grain clock (1010101010101011)
 float tm16 = floor(floor(tm + 0.5) * 16.0 / 30.0);

 float f = blur + fall * .0058 * smoothstep(.26, .72, r);
 // Base analog CA (for profile 1) + on-demand Dg2JFOSIKPd 4f magenta/cyan RGB split burst (rgb_split)!
 float ca_base = (prof > 0.5 && prof < 1.5) ? (0.00165 * (0.75 + 0.65 * r)) : 0.00045;
 vec2 ca = vec2(ca_base + rgb_split, 0.0);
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

 vec2 px = vec2(u.x * 1080., u.y * 1920.);
 float lumC = dot(c, vec3(0.299, 0.587, 0.114));

 if(prof > 0.5 && prof < 1.5){
  // PROFILE 1: EXACT 45-DEG / 135-DEG DIAGONAL HALFTONE (2.67px perp / 3.77px diag — DhXxC38INW1 / DhfXh / DhDG / Dg2J)
  vec2 rot45 = vec2(px.x * 0.70710678 - px.y * 0.70710678, px.x * 0.70710678 + px.y * 0.70710678) / 3.77;
  vec2 cell = fract(rot45) - 0.5;
  float dotVal = smoothstep(0.39, 0.14, length(cell));
  float darkScreen = 1.0 - 0.165 * (1.0 - dotVal) * smoothstep(0.06, 0.45, lumC);
  float inkTooth   = 0.055 * dotVal * (1.0 - smoothstep(0.08, 0.40, lumC));
  c = c * darkScreen + vec3(inkTooth);
 } else if(prof > 1.5 && prof < 2.5){
  // PROFILE 2: 6.0px RADIAL SQUARE DOT-MATRIX (Dgm-Q8youTK & DffBJweOo9e FFT 5.89-6.35px w/ center-weighted oval mask!)
  vec2 cell6 = fract(px / 6.0) - 0.5;
  float sqDot = smoothstep(0.42, 0.18, length(cell6));
  float centerMask = 1.0 - smoothstep(0.18, 0.72, r);
  c *= 1.0 - 0.18 * (1.0 - sqDot) * centerMask * smoothstep(0.05, 0.42, lumC);
 } else if(prof > 2.5){
  // PROFILE 3: RETRO CRT RGB SUBPIXEL APERTURE-GRILLE (DgujeppoY3a CERN 1990!)
  float tri = mod(floor(px.x), 3.0);
  vec3 maskRGB = vec3(tri < 0.5 ? 1.06 : 0.94, (tri > 0.5 && tri < 1.5) ? 1.06 : 0.94, tri > 1.5 ? 1.06 : 0.94);
  float scanY = 0.93 + 0.07 * sin(px.y * 2.1);
  c *= mix(vec3(1.0), maskRGB * scanY, 0.75);
 }

 // Stepped 16 FPS organic film grain
 float g = h(floor(px * 0.65) + tm16 * 1.73);
 float gAmp = (prof < 0.5) ? (0.024 + grain * 0.25) : (0.040 + grain * 0.32);
 c += (g - 0.49) * gAmp;

 // Subtle analog contrast curve
 c = 1.045 * (c - 0.22) + 0.22;

 // 5 Built-In Editorial Strobe Modes (via negative iris values!)
 // -1: Solarize Red/Pink & Cobalt Negative | -2: Blood-Red Mono | -3: Dark Neg Invert | -4: Electric Cyan #20FFD0 | -5: Bright White Flash
 if(iris < -0.5){
  float m = floor(-iris + 0.5);
  float y = dot(c, vec3(0.299, 0.587, 0.114));
  if(m < 1.5){
   vec3 inv = 1.0 - c;
   c = mix(vec3(0.95, 0.12, 0.20), vec3(0.98, 0.78, 0.82), smoothstep(0.25, 0.82, inv.r));
   c = mix(c, vec3(0.06, 0.14, 0.68), smoothstep(0.55, 0.90, c.r - c.b));
  } else if(m < 2.5){
   c = vec3(y * 1.85 + 0.08, y * 0.06, y * 0.10);
  } else if(m < 3.5){
   c = (1.0 - clamp(c, 0.0, 1.0)) * 0.92 + vec3(0.04, 0.06, 0.05);
  } else if(m < 4.5){
   c = mix(vec3(0.06, 0.86, 0.72), vec3(0.22, 1.0, 0.88), y);
  } else {
   c = mix(vec3(0.84, 0.85, 0.84), vec3(0.96, 0.96, 0.95), 1.0 - y * 0.35);
  }
 } else if(iris > 0.){
  float ir = 1. - smoothstep(iris - .022, iris + .012, length(p * vec2(.5625, 1.)));
  c = mix(c, vec3(.145, .255, .485), ir);
 }

 color = vec4(clamp(c, 0.0, 1.0), 1.);
}
