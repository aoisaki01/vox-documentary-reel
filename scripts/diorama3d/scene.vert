#version 330
in vec3 a;
in vec2 st;
uniform mat4 M, P;
uniform float time;
uniform vec4 deform;
out vec3 pt;
out vec2 uv;
out float Z;
void main(){
 vec3 p = a;
 if(deform.w == 1.){
  p.z += deform.x * (p.x*p.x - .043) + deform.y * p.y*p.y + deform.z * p.x*p.y;
 }
 if(deform.w == 4.){
  float speed = deform.x;
  float theta = (1.7 + deform.y) * speed;
  float ang = theta * (p.x + .09);
  p.x = sin(ang) / theta - .09;
  p.z = 3.97 * (cos(ang) - 1.) / theta;
  p.z += deform.z * p.x * p.y + .26 * sin(st.y * 6. + time * .17) * speed;
  float u = .15 * speed * sin(p.x * 2. + time * .204);
  p.x += u * (p.y * p.y - .12);
  p.z += .07 * speed * sin(p.y * 10. + time * .177) + .14 * p.y * p.y;
 }
 if(deform.w == 2.){
  float t = st.y;
  float d = max(t - .18, 0.);
  float drop = smoothstep(.16, .42, t);
  p.y = .61 - 1.045 * smoothstep(.274, .708, t) + deform.y * sin(27.*t) * drop * (1. - smoothstep(.54, .67, t)) + .021 * drop * sin(24.*t);
  p.z = .22 + 2.5 * min(t, .275) + .073 * drop + .079 * sin(d*9. + deform.x) * drop + deform.y * cos(27.*t + a.x) * drop + 2.45 * max(0., t - .595);
 }
 if(deform.w == 3.){
  float u = st.y;
  p.y = .54 + u * .87;
  p.z = -.14 - .24 * pow(u, 3.) + .07 * sin(u * 4. + deform.x) * u;
 }
 pt = (M * vec4(p, 1.)).xyz;
 uv = (deform.w == 3.) ? vec2(st.x, 1. - st.y) : st;
 gl_Position = P * vec4(pt, 1.);
 Z = gl_Position.w;
}
