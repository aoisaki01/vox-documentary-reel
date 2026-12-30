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
 float f = blur + fall * .0068 * smoothstep(.24, .66, r);
 vec3 a = texture(screen, u).rgb;
 vec3 s = a * 1.65;
 vec3 b = vec3(0.);
 for(int i = 0; i < 16; i++){
  float j = float(i);
  vec2 dir = vec2(cos(j * 2.4), sin(j * 2.4)) * (.18 + .057 * j);
  vec2 q = clamp(u + f * dir * vec2(1., .56) + p * (j - 7.5) * .11 * smear, vec2(.001), vec2(.999));
  s += texture(screen, q).rgb;
  vec3 l = textureLod(screen, clamp(u + dir * .024 * vec2(1., .56), vec2(.001), vec2(.999)), 3.5).rgb;
  b += max(vec3(0.), l - .60);
 }
 vec3 c = s / 17.65 + b * .058;
 c *= 1. - .52 * smoothstep(.22, .84, r);
 c = mix(c, vec3(.96, .025, .072) * (.34 + dot(c, vec3(.56, .75, .57))), red);
 c += flash * vec3(1., .885, .795);
 c = 1.036 * (c - .24) + .24 + vec3(.012, .013, .019);
 float g = h(floor(v * vec2(1080., 1920.)) + floor(tm) * .74);
 vec2 co = vec2(p.x * 1080., p.y * 1920.);
 float moire = cos(co.x * 1.08 + co.y * 1.08) * cos(co.x * 1.08 - co.y * 1.08);
 c.rgb += (g - .48) * .034 + (moire - .21) * grain * smoothstep(.04, .39, dot(c.rgb, vec3(.333)));
 if(iris > 0.){
  float ir = 1. - smoothstep(iris - .022, iris + .012, length(p * vec2(.5625, 1.)));
  c = mix(c, vec3(.145, .255, .485), ir);
 }
 color = vec4(c, 1.);
}
