from scipy.interpolate import PchipInterpolator

white = 'fff9f2'
crimson = 'ec0b23'
blood = 'b8081a'
ink = '121016'
lemon = 'fdec18'
amber = 'ffae29'
neon = '38ff4d'

@lru_cache(None)
def curve(arr):
 a = np.array(arr, dtype=float)
 return PchipInterpolator(a[::2], a[1::2])

def key(t, *pts):
 return float(curve(pts)(min(pts[-2], max(pts[0], t))))

def glow(m, w, h, color, a):
 if a <= .002: return
 G.blend_func = gl.SRC_ALPHA, gl.ONE
 soft(m, w, h, color, a)
 G.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA

def flare(x, y, r, a, col='fff6d7', angle=0):
 if a < .002: return
 m = T(x, y, 0) @ R(0, 0, angle)
 glow(m, 4.6 * r, 4.6 * r, col, .18 * a)
 glow(m, 1.35 * r, 1.35 * r, col, .68 * a)
 glow(m, r * .44, r * .44, 'ffffff', a)
 glow(m, 4.2 * r, .078 * r, col, .84 * a)
 glow(m, .052 * r, 2.35 * r, col, .58 * a)
 for j in range(6):
  glow(m @ R(0, 0, 11 + 37 * j), 2.15 * r, .036 * r, col, .24 * a)

@lru_cache(None)
def starfield(i):
 rng = np.random.default_rng(99 + i)
 b = []; idx = []
 count = [1370, 315, 140][i]
 for _ in range(count):
  x = rng.uniform(-6.5, 6.5); y = rng.uniform(-8.5, 8.5); z = rng.uniform(-.6, .6)
  s = (.005 + rng.random() ** 3 * .022) * [1, 2, 6][i]
  m = len(b)
  for u, v in [(0, 0), (0, 1), (1, 1), (1, 0)]:
   b.append([x + (u - .5) * s, y + (v - .5) * s, z, u, v])
  idx.extend([m, m + 1, m + 2, m, m + 2, m + 3])
 return mesh(b, idx)

def dust(t, mag=1, a=.45, x=0, y=0):
 flat(); G.blend_func = gl.SRC_ALPHA, gl.ONE
 for k in range(3):
  m = T(x * (.4 + .6 * k) + .17 * sin(t * .004) * (k + 1),
        y * (.4 + .6 * k) + sin(t * .005) * .25,
        (-1.9 + k) * 1.5) @ R(0, 0, (t * .011 - 1) * (k + 1)) @ S(.76 + mag * (.15 + .09 * k))
  draw(starfield(k), m, 'efece6', 3, '', a * [.70, .78, .22][k])
 G.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA

def black(t, a=.55):
 card(T(0, 0, -1), 9.4, 16.5, 'tex_paper_dark.png', '4e4b52')
 glow(T(.28, -.42, 0), 10., 12., '8f7c79', .048)
 dust(t, a=a)

# =====================================================================
# TRUE MULTI-PLANE 3D LAYER RENDERER (1-by-1 Staggered Entry & Real DOF!)
# =====================================================================
def layer3d(tex_name, z_plane, alpha=1.0, dx=0.0, dy=0.0, dz=0.0,
            rx=0.0, ry=0.0, rz=0.0, scale_mul=1.0, dof=0.0, bw=0.0,
            tint='ffffff', red_glow=0.0, kind_id=23, aspect_w=5.4, aspect_h=9.6):
 """Render an isolated RGBA/RGB layer at its true 3D Z-plane with automatic reference perspective match.
    At eye=(0,0,9), lens=1.875, a layer at z_plane scaled by (9 - z_plane)/9 fills 100% of frame 1:1.
    Moving the 3D camera OR sliding individual layers in (dx, dy, dz) creates REAL 3D multi-plane parallax!
 """
 if alpha <= .003: return
 persp = max(0.15, (9.0 - z_plane) / 9.0) * scale_mul
 w = aspect_w * persp
 h = aspect_h * persp
 m = T(dx, dy, z_plane + dz) @ R(rx, ry, rz)
 A['rack'].value = float(max(0., dof))
 A['bw'].value = float(bw)
 A['strength'].value = float(red_glow)
 card(m, w, h, tex_name, tint, kind_id, alpha)
 A['rack'].value = 0.; A['bw'].value = 0.; A['strength'].value = 0.

def stage_enter(f, start_f, dur_f, z_from=-1.2, y_from=-0.65, x_from=0.0, rx_from=0.0, rz_from=0.0, dof_from=2.4):
 """Smooth 1-by-1 3D layer entrance helper: returns (alpha, dx, dy, dz, rx, rz, dof_extra)."""
 u = dec4(f, start_f, start_f + dur_f)
 a = sm(f, start_f, start_f + max(4., dur_f * 0.45))
 rem = 1.0 - u
 return a, x_from * rem, y_from * rem, z_from * rem, rx_from * rem, rz_from * rem, dof_from * (rem ** 1.3)

def vol_beam(m, w, h, col='ffe2b8', a=0.22):
 """Volumetric cone light under hanging 3D pendant lamps (DffBJweOo9e war-room & casino)."""
 if a <= .002: return
 G.blend_func = gl.SRC_ALPHA, gl.ONE
 card(m, w, h, '', col, 29, a)
 G.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA

# =====================================================================
# REFERENCE-EXACT DffBJweOo9e TEXT & PILL ANIMATIONS (NO SKINNY IMPACT!)
# =====================================================================
def ribbon_pill(m, s, w, h, f, start_f, col=crimson, tc=white, face='pill', dur=16.):
 """DffBJweOo9e exact '1950s' glossy pill: stretches open horizontally from sliver while text sweeps left-to-right with white light blur!"""
 if f < start_f: return
 u = dec4(f, start_f, start_f + dur)
 # Pill unfolds horizontally from 0.14x sliver -> 1.0x with subtle micro-tilt settle
 w_cur = w * (0.14 + 0.86 * u)
 tilt_y = 22. * (1. - u)
 tilt_z = -4.5 * (1. - u)
 mp = m @ T(0., -0.35 * h * (1. - u), 0.) @ R(0., tilt_y, tilt_z)
 glow(mp, w_cur * 2.1, h * 3.6, col, .24 * u)
 A['focus'].value = -0.7 + 1.65 * sm(f, start_f + 2, start_f + dur + 8)
 draw(flex, mp @ S(w_cur, h, 1.), col, 12, '', sm(u, 0., .35), (.28, .03, -.03, 1))
 if s and f >= start_f + 2:
  tu = dec(f, start_f + 2, start_f + dur + 2)
  # Horizontal light-blur sweep revealing letters left-to-right
  A['focus'].value = -0.15 + 1.35 * tu
  A['strength'].value = 0.85 * (1. - sm(tu, .45, 1.))
  A['rack'].value = 2.6 * (1. - tu)
  text(mp @ T(0., .015, .14), s, w * .78 * (0.85 + 0.15 * tu), h * .64, tc, face, sm(tu, 0., .45), shadow=.32, kind_id=24)
  A['rack'].value = 0.; A['strength'].value = 0.

def slam_lockup(m, line1, line2, sub, w1, h1, w2, h2, f, start_f, c1=crimson, c2=white):
 """DffBJweOo9e exact 'DESTROYING / THE MOON' unified wide-oblique 3D slam lockup (NO slow letter flipping!)."""
 if f < start_f: return
 u1 = dec4(f, start_f, start_f + 13)
 u2 = dec4(f, start_f + 3, start_f + 15)
 u_sub = dec(f, start_f + 14, start_f + 26)
 sc1 = 2.25 - 1.25 * u1
 sc2 = 2.15 - 1.15 * u2
 m1 = m @ T(0., h1 * .62 + .18 * (1. - u1), 2.2 * (1. - u1)) @ R(0., 0., -8. * (1. - u1)) @ S(sc1)
 m2 = m @ T(0., -h2 * .52 - .12 * (1. - u2), 1.9 * (1. - u2)) @ R(0., 0., -6. * (1. - u2)) @ S(sc2)
 glow(m1, w1 * 1.85, h1 * 3.1, c1, .28 * u1)
 # Metallic light sweep across wide oblique lockup
 A['focus'].value = -0.3 + 1.6 * sm(f, start_f + 8, start_f + 32)
 A['strength'].value = .45 * peak(f, start_f + 18, 8)
 text(m1, line1, w1, h1, c1, 'oblique', sm(u1, 0., .35), shadow=.65, kind_id=24)
 text(m2, line2, w2, h2, c2, 'oblique', sm(u2, 0., .35), shadow=.72, kind_id=24)
 A['strength'].value = 0.
 if sub and u_sub > .01:
  text(m @ T(0., -h2 * 1.28, .05), sub, w2 * .64, h2 * .26, 'd8d6dc', 'pill', u_sub * .88, shadow=.45, kind_id=24, track=18)

def flat_pop_word(m, word, w, h, c, f, start_f, face='heavy', shadow=.58):
 """DffBJweOo9e crisp flat surface-textured word pop (used on 3D floor, retro card, curtain & CRT)."""
 if f < start_f: return
 u = dec4(f, start_f, start_f + 7)
 sc = 1.22 - 0.22 * u
 a = sm(f, start_f, start_f + 4)
 A['rack'].value = 1.8 * (1. - u)
 text(m @ T(0., -.06 * h * (1. - u), .08 * (1. - u)) @ S(sc), word, w, h, c, face, a, shadow=shadow, kind_id=24)
 A['rack'].value = 0.

def retro_card_pop(m, lines, w, h, f, start_f, card_col=amber, face='retro'):
 """DffBJweOo9e exact 'INTO A / NUCL*AR / BILLBOARD' orange textured card expanding from tiny rect + crisp word-by-word pop!"""
 if f < start_f: return
 k = spring_pop(f, start_f, start_f + 14, over=0.05)
 sc_x = 0.16 + 0.84 * k
 sc_y = 0.12 + 0.88 * k
 mc = m @ S(sc_x, sc_y, 1.)
 glow(mc, w * 1.9, h * 2.4, 'fe5212', .34 * min(1., k))
 card(mc, w, h, '', card_col, 27, sm(f, start_f, start_f + 5))
 # Crisp flat textured words popping 1-by-1 inside card (NO deep extruded tumbling!)
 for (word, y_off, ww, hh, col, delay_f) in lines:
  flat_pop_word(m @ T(0., y_off, .08), word, ww, hh, col, f, start_f + delay_f, face=face, shadow=.22)

def typing_pill(m, full_text, w, h, f, start_f, type_start_f, col=neon, tc='121614'):
 """DffBJweOo9e exact 'EarnEdits.com|' green search pill expanding horizontally + typing char-by-char with blinking cursor!"""
 if f < start_f: return
 u = dec4(f, start_f, start_f + 13)
 w_cur = w * (0.18 + 0.82 * u)
 glow(m, w_cur * 2.0, h * 3.4, col, .26 * u)
 A['focus'].value = -0.6 + 1.5 * sm(f, start_f, start_f + 22)
 draw(flex, m @ S(w_cur, h, 1.), col, 12, '', sm(u, 0., .35), (.20, .02, -.02, 1))
 if f >= type_start_f:
  n_chars = min(len(full_text), int((f - type_start_f) * 0.42))
  blink = '|' if ((int(f) // 6) % 2 == 0 or n_chars < len(full_text)) else ' '
  shown = full_text[:n_chars] + blink
  # Scale width proportionally to shown characters so text doesn't stretch!
  char_w = w * 0.72 / max(1, len(full_text) + 1)
  tw = max(char_w * 1.1, char_w * len(shown))
  text(m @ T(0., .01, .14), shown, tw, h * .52, tc, 'url', 1.0, shadow=0, kind_id=0)
