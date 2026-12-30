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
def ribbon_pill(m, s, w, h, f, start_f, col=crimson, tc=white, face='pill', dur=16., alpha=1.0):
 """DffBJweOo9e glossy pill: stretches open horizontally from sliver while text sweeps left-to-right with white light blur!"""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + dur)
 w_cur = w * (0.14 + 0.86 * u)
 tilt_y = 22. * (1. - u)
 tilt_z = -4.5 * (1. - u)
 mp = m @ T(0., -0.35 * h * (1. - u), 0.) @ R(0., tilt_y, tilt_z)
 glow(mp, w_cur * 2.1, h * 3.6, col, .24 * u * alpha)
 A['focus'].value = -0.7 + 1.65 * sm(f, start_f + 2, start_f + dur + 8)
 draw(flex, mp @ S(w_cur, h, 1.), col, 12, '', sm(u, 0., .35) * alpha, (.28, .03, -.03, 1))
 if s and f >= start_f + 2:
  tu = dec(f, start_f + 2, start_f + dur + 2)
  A['focus'].value = -0.15 + 1.35 * tu
  A['strength'].value = 0.85 * (1. - sm(tu, .45, 1.))
  A['rack'].value = 2.6 * (1. - tu)
  text_fit(mp @ T(0., .015, .14), s, h * .64, max_w=w * .84, c=tc, font=face, a=sm(tu, 0., .45) * alpha, shadow=.32, kind_id=24)
  A['rack'].value = 0.; A['strength'].value = 0.

def slam_lockup(m, line1, line2, sub, w1, h1, w2, h2, f, start_f, c1=crimson, c2=white, alpha=1.0):
 """DffBJweOo9e unified wide-oblique 3D slam lockup (aspect-locked via text_fit, supports alpha!)."""
 if f < start_f or alpha <= .003: return
 u1 = dec4(f, start_f, start_f + 13)
 u2 = dec4(f, start_f + 3, start_f + 15)
 u_sub = dec(f, start_f + 14, start_f + 26)
 sc1 = 2.25 - 1.25 * u1
 sc2 = 2.15 - 1.15 * u2
 m1 = m @ T(0., h1 * .62 + .18 * (1. - u1), 2.2 * (1. - u1)) @ R(0., 0., -8. * (1. - u1)) @ S(sc1)
 m2 = m @ T(0., -h2 * .52 - .12 * (1. - u2), 1.9 * (1. - u2)) @ R(0., 0., -6. * (1. - u2)) @ S(sc2)
 glow(m1, w1 * 1.85, h1 * 3.1, c1, .28 * u1 * alpha)
 A['focus'].value = -0.3 + 1.6 * sm(f, start_f + 8, start_f + 32)
 A['strength'].value = .45 * peak(f, start_f + 18, 8)
 text_fit(m1, line1, h1, max_w=max(w1, 4.1), c=c1, font='oblique', a=sm(u1, 0., .35) * alpha, shadow=.65, kind_id=24)
 text_fit(m2, line2, h2, max_w=max(w2, 4.1), c=c2, font='oblique', a=sm(u2, 0., .35) * alpha, shadow=.72, kind_id=24)
 A['strength'].value = 0.
 if sub and u_sub > .01:
  text_fit(m @ T(0., -h2 * 1.28, .05), sub, h2 * .32, max_w=4.0, c='d8d6dc', font='pill', a=u_sub * .88 * alpha, shadow=.45, kind_id=24, track=14)

def flat_pop_word(m, word, w, h, c, f, start_f, face='heavy', shadow=.58, alpha=1.0):
 """Crisp flat surface-textured paper-grit word pop (aspect-locked, supports alpha!)."""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + 7)
 sc = 1.22 - 0.22 * u
 a = sm(f, start_f, start_f + 4) * alpha
 A['rack'].value = 1.8 * (1. - u)
 text_fit(m @ T(0., -.06 * h * (1. - u), .08 * (1. - u)) @ S(sc), word, h, max_w=max(w, 4.1), c=c, font=face, a=a, shadow=shadow, kind_id=24)
 A['rack'].value = 0.

def retro_card_pop(m, lines, w, h, f, start_f, card_col=amber, face='retro', alpha=1.0):
 """Textured retro amber/orange rounded card expanding from tiny rect + word-by-word pop."""
 if f < start_f or alpha <= .003: return
 k = spring_pop(f, start_f, start_f + 14, over=0.05)
 sc_x = 0.16 + 0.84 * k
 sc_y = 0.12 + 0.88 * k
 mc = m @ S(sc_x, sc_y, 1.)
 glow(mc, w * 1.9, h * 2.4, 'fe5212', .34 * min(1., k) * alpha)
 card(mc, w, h, '', card_col, 27, sm(f, start_f, start_f + 5) * alpha)
 for (word, y_off, ww, hh, col, delay_f) in lines:
  flat_pop_word(m @ T(0., y_off, .08), word, ww, hh, col, f, start_f + delay_f, face=face, shadow=.22, alpha=alpha)

def typing_pill(m, full_text, w, h, f, start_f, type_start_f, col=neon, tc='121614', alpha=1.0):
 """Search/CTA pill expanding horizontally + typing char-by-char with blinking cursor."""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + 13)
 w_cur = w * (0.18 + 0.82 * u)
 glow(m, w_cur * 2.0, h * 3.4, col, .26 * u * alpha)
 A['focus'].value = -0.6 + 1.5 * sm(f, start_f, start_f + 22)
 draw(flex, m @ S(w_cur, h, 1.), col, 12, '', sm(u, 0., .35) * alpha, (.20, .02, -.02, 1))
 if f >= type_start_f:
  n_chars = min(len(full_text), int((f - type_start_f) * 0.42))
  blink = '|' if ((int(f) // 6) % 2 == 0 or n_chars < len(full_text)) else ' '
  shown = full_text[:n_chars] + blink
  text_fit(m @ T(0., .01, .14), shown, h * .52, max_w=w * .82, c=tc, font='url', a=alpha, shadow=0, kind_id=0)


# =====================================================================
# v4.0 DETERMINISTIC HYBRID VISUAL PRIMITIVES (OUT-OF-THE-BOX FOR EVERY AI!)
# =====================================================================
def q16(f):
 """Exact DhXxC38INW1 16.00 FPS stepped clock for tactile 2D print accents ONLY
    (red pen ovals, crinkled puffs, waveform, typewriter). NEVER pass q16(f) to
    3D cameras, 3D layers, curved papers, or scene transitions (keep those 30fps!)."""
 k = int(round(f))
 return (int((k * 16) // 30) * 30.0) / 16.0

def blur_scramble_title(m, line_str, w_total, h_char, col, f, start_f, dur=20., face='heavy', alpha=1.0):
 """Per-character random-order blur-cloud title reveal (DhXxC38INW1 T01)."""
 if f < start_f or alpha <= .005: return
 chars = list(line_str)
 n = len(chars)
 cw = w_total / max(1, n)
 for i, ch in enumerate(chars):
  if ch == ' ': continue
  h_val = ((i * 37 + ord(ch) * 17) % 13) / 13.0
  st = start_f + h_val * (dur * 0.54)
  u = dec4(f, st, st + dur * 0.46)
  if u <= 0.01: continue
  x_off = (i - (n - 1) * 0.5) * cw
  y_jit = (1.0 - u) * ((1 if i % 2 == 0 else -1) * 0.22)
  sc = 1.0 + 0.48 * (1.0 - u)
  A['rack'].value = 2.8 * (1.0 - u)
  text(m @ T(x_off, y_jit, 0.) @ S(sc), ch, cw * 0.92, h_char, col, face, sm(u, 0., .45) * alpha, shadow=.58, kind_id=24)
 A['rack'].value = 0.

def yellow_tag_wipe(m, label, w, h, f, start_f, dur=13., text_col='161412', alpha=1.0):
 """Multiply-style rough yellow #F4EB18 marker block wiping L->R behind crisp bold label (kind=35)."""
 if f < start_f or alpha <= .005: return
 u = dec4(f, start_f, start_f + dur)
 A['strength'].value = u
 card(m, w, h, '', 'f4eb18', 35, 0.98 * alpha)
 A['strength'].value = 0.
 if u > 0.24:
  tu = sm(u, 0.24, 0.92)
  text(m @ T(0., .01, .03), label, w * 0.84, h * 0.66, text_col, 'heavy', tu * alpha, shadow=0, kind_id=0)

def red_pen_oval(m, w, h, f, start_f, dur=18., col='cc1422', alpha=1.0):
 """16fps stepped hand-drawn 1.18-loop red pen oval circle (kind=36)."""
 if f < start_f or alpha <= .005: return
 A['strength'].value = dec(q16(f), start_f, start_f + dur)
 card(m, w, h, '', col, 36, alpha)
 A['strength'].value = 0.

def leader_callout(p_dot, p_elbow, p_end, label, col_hex, f, start_f, alpha=1.0):
 """Angled editorial/X-ray leader line + glowing colored callout label."""
 if f < start_f or alpha <= .005: return
 u1 = dec4(f, start_f, start_f + 8)
 u2 = dec4(f, start_f + 5, start_f + 13)
 dx1, dy1 = p_elbow[0] - p_dot[0], p_elbow[1] - p_dot[1]
 l1 = math.hypot(dx1, dy1) * u1
 ang1 = math.degrees(math.atan2(dy1, dx1))
 mx1, my1 = p_dot[0] + dx1 * u1 * 0.5, p_dot[1] + dy1 * u1 * 0.5
 card(T(mx1, my1, .18) @ R(0., 0., ang1), l1, .024, '', 'eef2f8', 0, .94 * alpha)
 if u2 > 0.01:
  dx2 = (p_end[0] - p_elbow[0]) * u2
  mx2 = p_elbow[0] + dx2 * 0.5
  card(T(mx2, p_elbow[1], .18), abs(dx2), .024, '', 'eef2f8', 0, .94 * alpha)
  tx = p_elbow[0] + (p_end[0] - p_elbow[0]) * 0.52
  text(T(tx, p_elbow[1] + .18, .20), label, abs(p_end[0] - p_elbow[0]) * 0.96, .20, col_hex, 'heavy', sm(u2, 0.2, 0.95) * alpha, shadow=.55, kind_id=24)

def feathered_plane(m, w, h, tex_name, alpha=1.0, feather=0.075, bw=0.0, dof=0.0, tint='ffffff'):
 """Soft UV edge-feathered 3D map or wide panoramic BG plane (kind=40 -> ZERO hard edge cuts!)."""
 if alpha <= .003: return
 A['strength'].value = float(feather)
 A['bw'].value = float(bw)
 A['rack'].value = float(max(0., dof))
 card(m, w, h, tex_name, tint, 40, alpha)
 A['strength'].value = 0.; A['bw'].value = 0.; A['rack'].value = 0.

def arc_wipe_card(m, w, h, tex_name, f, start_f, end_f, alpha=1.0, tint='ffffff'):
 """Curved circular bottom-to-top paper arc wipe (kind=41, Dg2JFOSIKPd & Dgm-Q8youTK style!)."""
 if f < start_f or alpha <= .003: return
 prog = mix(-0.05, 1.30, ease(f, start_f, end_f))
 A['strength'].value = prog
 card(m, w, h, tex_name, tint, 41, alpha)
 A['strength'].value = 0.

def curved_paper_draw(tex_name, w, h, f, start_f, end_f, alpha=1.0, kind_id=15,
                      hi_val=0.0, lift_start=None, tear_start=None, tear_mask='',
                      base_curl=0.22):
 """R6-EXACT deform.w == 4 floating curved wind-flexing document/newspaper renderer!
    Guarantees persistent living curvature (base_curl >= 0.20, NEVER rigid flat!) +
    aerodynamic swoop + spring-damped breeze wobble + optional lift-off or curved tear dissolve.
    Returns (model_matrix, effective_alpha) so caller can anchor red_pen_oval / lenshit onto it.
 """
 u = dec4(f, start_f, start_f + 34)
 tp = sm(f, start_f, end_f)
 lift = ease(f, lift_start, end_f) if (lift_start is not None and f >= lift_start) else 0.0
 tear = ease(f, tear_start, end_f) if (tear_start is not None and f >= tear_start) else 0.0
 wob = sin((f - start_f - 6) * .203) * exp(-max(0., f - start_f - 20) * .053)
 m = (T(5.7 * (1. - u) + .08 - .16 * tp - 5.2 * lift,
        -1.90 * (1. - u) - .12 + .18 * tp + 2.0 * lift + .16 * tear,
        .20 + .42 * tp + .75 * lift + .46 * tear)
      @ R(-15. + 12. * u + 22. * lift + 5. * tear,
          26. - 31. * u + 28. * lift - 7. * tear,
          66. - 72. * u + 9. * tp - 22. * lift)
      @ S(.96 + .07 * tp + .10 * tear))
 pa = sm(u, 0., .24) * (1. - 0.90 * lift) * alpha
 curl = base_curl + .14 * (1. - tp) + 1.38 * (1. - sm(f, start_f + 8, start_f + 38)) + 1.40 * lift + .24 * tear
 deform_p = (curl, .22 * wob, .26 + 1.36 * wob + .55 * lift, 4)
 if tear > 0.008 and tear_mask:
  texture(tear_mask).use(1)
  A['strength'].value = tear * 1.10
  draw(flex, m @ S(w, h, 1.), 'fffdfa', 38, tex_name, pa, deform_p)
  A['strength'].value = 0.
 else:
  soft(m @ T(.04, -.14, -.18), w * 1.90, h * 1.78, '0a070a', .68 * sm(u, 0., .45) * pa)
  A['strength'].value = float(hi_val)
  draw(flex, m @ S(w, h, 1.), 'fffdfa', kind_id, tex_name, pa, deform_p)
  A['strength'].value = 0.
 return m, pa


# =====================================================================
# v5.0 CROSS-8-REFERENCE MODE A PRIMITIVES (ALL 8 IG REELS REPRESENTED EQUALLY!)
# =====================================================================
def map_world_pt(coords, city, map_w, map_h, img_w=3200., img_h=2400., z=0.05):
 """Convert pixel [x, y] from map_coords.json into exact 3D local plane coordinates
    inside the map's transform — so pins, routes & radar circles NEVER drift off cities!"""
 px, py = coords[city]
 return np.array([(px / img_w - 0.5) * map_w, (0.5 - py / img_h) * map_h, z], dtype=float)

def galway_slit_word(m, st, h, c, f, start_f, face='italic', max_w=4.1, alpha=1.0):
 """DhfXhSQuWc5 S07 pure vertical bottom-to-top Galway slit-mask pop (zero scale bounce!)."""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + 7)
 a = sm(f, start_f, start_f + 3) * alpha
 text_fit(m @ T(0., -0.58 * h * (1. - u), 0.), st, h, max_w=max_w, c=c, font=face, a=a, shadow=.45, kind_id=24)

def ghost_box_wipe(m, st, h, f, start_f, dur=16., max_w=4.1, ghost_col='a6a8ac', ink_col='141416', alpha=1.0):
 """DhIQx3QRPie S05 blurred light-gray ghost text swept left-to-right by sharp matte box!"""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + dur)
 A['rack'].value = 2.4
 w_act, h_act = text_fit(m @ T(0., 0., -.02), st, h, max_w=max_w, c=ghost_col, font='heavy', a=0.55 * alpha, shadow=0, kind_id=0)
 A['rack'].value = 0.
 # Sharp ink text + dark highlight swipe reveals cleanly L->R
 A['strength'].value = u
 card(m @ T(0., 0., 0.), w_act * 1.12, h_act * 1.38, '', '141416', 35, 0.94 * alpha)
 A['strength'].value = 0.
 if u > 0.15:
  text_fit(m @ T(0., 0., .04), st, h, max_w=max_w, c='f8f8f6', font='heavy', a=sm(u, 0.15, 0.85) * alpha, shadow=0, kind_id=0)

def downward_plume_word(m, st, h, f, start_f, col='f6ff01', face='italic', max_w=4.1, alpha=1.0):
 """DhDGyiqSMKD S09 neon-yellow italic serif with strictly downward (+Y) halftone cast plume (kind=46)!"""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + 8)
 text_fit(m @ T(0., -0.35 * h * (1. - u), 0.), st, h, max_w=max_w, c=col, font=face, a=sm(u, 0., .45) * alpha, shadow=0, kind_id=46)

def selective_color_layer(tex_name, z_plane, bw_ramp, alpha=1.0, hero_rad=0.34, boost=0.35,
                          dx=0., dy=0., dz=0., scale_mul=1.18, dof=0., aspect_w=5.4, aspect_h=9.6):
 """Dg2JFOSIKPd S04/S05 animated full-color -> selective-color surround desaturation ramp (kind=42)!"""
 if alpha <= .003: return
 persp = max(0.15, (9.0 - z_plane) / 9.0) * scale_mul
 A['focus'].value = float(hero_rad)
 A['bw'].value = float(bw_ramp)
 A['strength'].value = float(boost)
 A['rack'].value = float(max(0., dof))
 card(T(dx, dy, z_plane + dz), aspect_w * persp, aspect_h * persp, tex_name, 'ffffff', 42, alpha)
 A['focus'].value = 3.0; A['bw'].value = 0.; A['strength'].value = 0.; A['rack'].value = 0.

def rim_lit_layer3d(tex_name, z_plane, rim_strength=0.85, alpha=1.0, dx=0., dy=0., dz=0.,
                    rx=0., ry=0., rz=0., scale_mul=1.08, dof=0., bw=0.85, aspect_w=5.4, aspect_h=9.6):
 """DhDGyiqSMKD S04/S12 3-plane chiaroscuro directional crimson rim-lit cutout (kind=43)!"""
 if alpha <= .003: return
 persp = max(0.15, (9.0 - z_plane) / 9.0) * scale_mul
 A['strength'].value = float(rim_strength)
 A['bw'].value = float(bw)
 A['rack'].value = float(max(0., dof))
 card(T(dx, dy, z_plane + dz) @ R(rx, ry, rz), aspect_w * persp, aspect_h * persp, tex_name, 'ffffff', 43, alpha)
 A['strength'].value = 0.; A['bw'].value = 0.; A['rack'].value = 0.

def drip_wipe_card(m, w, h, tex_name, f, start_f, end_f, alpha=1.0, tint='ffffff'):
 """Dg2JFOSIKPd S06->S07 5-8f jagged turbulent vertical drip matte wipe (kind=44)!"""
 if f < start_f or alpha <= .003: return
 A['strength'].value = mix(-0.12, 1.25, ease(f, start_f, end_f))
 card(m, w, h, tex_name, tint, 44, alpha)
 A['strength'].value = 0.

def wave_warp_card(m, w, h, tex_name, warp_u, alpha=1.0, tint='ffffff'):
 """Dg2JFOSIKPd S07->S08 sinusoidal vertical wave-warp exposure vanish (kind=45)!"""
 if alpha <= .003: return
 A['strength'].value = float(max(0., min(1., warp_u)))
 card(m, w, h, tex_name, tint, 45, alpha)
 A['strength'].value = 0.

def rgb_split_burst(f, hit_f, dur=4.0, amp=0.013):
 """Dg2JFOSIKPd S12 / DhIQx3QRPie 4f magenta/cyan chromatic split burst."""
 global rgb_split, flash
 d = abs(f - hit_f)
 if d < dur:
  u = 1.0 - d / dur
  rgb_split = max(rgb_split, amp * u * u)
  flash = max(flash, 0.28 * u * u)

def blur_wipe_pill(m, label, w, h, f, start_f, col=crimson, tc=white, dur=14., alpha=1.0):
 """Dgm-Q8youTK S04/S14 glossy beveled pill expanding horizontally w/ glowing trailing white blur-bar!"""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + dur)
 w_cur = w * (0.12 + 0.88 * u)
 A['focus'].value = -0.6 + 1.6 * u
 draw(flex, m @ S(w_cur, h, 1.), col, 12, '', sm(u, 0., .30) * alpha, (.22, .02, -.02, 1))
 if u > 0.20:
  tu = sm(u, 0.20, 0.95)
  text_fit(m @ T(0., .01, .10), label, h * .58, max_w=w * .84, c=tc, font='pill', a=tu * alpha, shadow=.28, kind_id=24)
  bar_x = (-0.42 + 0.86 * tu) * w
  glow(m @ T(bar_x, 0., .14), 0.26, h * 0.95, 'ffffff', (1.0 - tu) * 0.72 * alpha)


# =====================================================================
# v5.1 @EARN.EDITS STORY-DRIVEN 3D, SMOKE, PRACTICAL LIGHTING & CUSTOM TEXT
# (Synthesized frame-by-frame from Dd08TpPONpx, DhXx, DhDG, Dgm, DYUR, DezENZ!)
# =====================================================================
def smoke_part_open(f, start_f, end_f, col='eceae6', alpha=1.0):
 """Dd08TpPONpx f0000-0021 & DhDGyiqSMKD f0000-0012 volumetric cloud veil parting upward/outward!"""
 if f > end_f + 4 or alpha <= .003: return
 u = ease(f, start_f, end_f)
 a = (1.0 - sm(u, 0.62, 1.0)) * alpha
 if a <= .003: return
 # Upper billowing bank lifting up-right + lower counter-drifting veil
 A['strength'].value = 0.05 + 0.70 * u
 A['focus'].value = 1.4
 A['bw'].value = 0.65
 card(T(0.45 * u, 0.8 + 3.6 * u, 2.35) @ S(1.0 + 0.35 * u), 7.8, 12.2, '', col, 47, a * 0.96)
 card(T(-0.65 * u, -0.6 + 2.2 * u, 2.10) @ S(1.0 + 0.45 * u), 8.2, 11.4, '', col, 47, a * 0.82)
 A['strength'].value = 0.; A['focus'].value = 3.0; A['bw'].value = 0.

def smoke_drift_layer(z_plane, f, y_bias=0.0, speed=1.0, density=0.62, col='d8d6d2', alpha=1.0):
 """Dd08TpPONpx WWII f0290-0360 multi-depth ambient drifting smoke (place BG & FG to sandwich 3D planes!)."""
 if alpha <= .003: return
 persp = max(0.20, (9.0 - z_plane) / 9.0)
 A['strength'].value = max(0.05, 1.0 - float(density))
 A['focus'].value = float(speed)
 A['bw'].value = 0.35
 card(T(0.0, y_bias, z_plane), 6.8 * persp, 6.2 * persp, '', col, 47, alpha)
 A['strength'].value = 0.; A['focus'].value = 3.0; A['bw'].value = 0.

def pendulum_hang(m_anchor, f, start_f, init_deg=-28.0, damp=0.068, freq=0.22):
 """Dd08TpPONpx f0181-0270 & DYURMKHoayc physical top-nail pendulum swing transform!
    Pass m_anchor positioned at the TOP nail/hook; attach frame offset below pivot."""
 dt = max(0.0, float(f - start_f))
 ang = float(init_deg) * exp(-damp * dt) * cos(freq * dt)
 return m_anchor @ R(0., 0., ang)

def roaming_spotlight(target_x, target_y, rz_deg=0.0, spread=0.46, col='a85224', alpha=0.86, z=-0.05):
 """Dd08TpPONpx f0553-0604 sweeping flashlight/projector beam illuminating dark architectural grid!"""
 if alpha <= .003: return
 G.blend_func = gl.SRC_ALPHA, gl.ONE
 A['focus'].value = float(spread)
 A['strength'].value = 0.15
 card(T(target_x, target_y, z) @ R(0., 0., rz_deg), 6.4, 9.2, '', col, 48, alpha)
 A['focus'].value = 3.0; A['strength'].value = 0.
 G.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA

def museum_spotlight(x=0.0, y_top=4.6, w=5.8, h=8.8, col='cbe8f5', alpha=0.42, z=0.65):
 """Dd08TpPONpx f0975-1015 dramatic converging overhead museum spotlight cone!"""
 if alpha <= .003: return
 G.blend_func = gl.SRC_ALPHA, gl.ONE
 A['focus'].value = 0.44
 A['strength'].value = 0.96
 card(T(x, y_top - h * 0.5, z), w, h, '', col, 48, alpha)
 A['focus'].value = 3.0; A['strength'].value = 0.
 G.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA

def flashbulb_orbs(f, start_f, end_f, seed=7, alpha=1.0):
 """Dd08TpPONpx f0995-1015 transient paparazzi camera flash-bulb bokeh flares around hero!"""
 if f < start_f or f > end_f or alpha <= .003: return
 rng = np.random.default_rng(seed)
 for i in range(6):
  hit = start_f + (end_f - start_f) * (i + 0.35) / 6.2
  dt = abs(f - hit)
  if dt < 6.5:
   ox = float(rng.uniform(-1.95, 1.95))
   oy = float(rng.uniform(-2.6, 2.6))
   u = 1.0 - dt / 6.5
   glow(T(ox, oy, 1.15), 1.35 * (0.6 + 0.6 * u), 1.35 * (0.6 + 0.6 * u), 'ffffff', (u * u) * 0.92 * alpha)

def loupe_callout(src_xy, pill_xy, pill_w, pill_h, tex_zoom, f, start_f, col=crimson, alpha=1.0):
 """Dd08TpPONpx f0798-0856 glowing red magnifying projection beam + floating frosted-glass loupe pill!"""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + 12)
 sx, sy = src_xy; px, py = pill_xy
 # 1. Glowing source capsule marker
 glow(T(sx, sy, 0.32), 0.95 * u, 0.22 * u, col, 0.72 * u * alpha)
 # 2. Translucent glowing trapezoid projection beam from source -> enlarged loupe pill
 mid_x = 0.5 * (sx + px); mid_y = 0.5 * (sy + py)
 bh = max(0.35, abs(sy - py))
 G.blend_func = gl.SRC_ALPHA, gl.ONE
 A['bw'].value = 0.0; A['focus'].value = 0.14; A['strength'].value = u
 card(T(mid_x, mid_y, 0.36), pill_w * 0.96, bh, '', col, 49, 0.85 * alpha)
 A['strength'].value = 0.; A['focus'].value = 3.0
 G.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA
 # 3. Enlarged floating glass loupe pill w/ clean capsule clip & soft red rim glow
 glow(T(px, py, 0.38), pill_w * 1.25, pill_h * 1.95, col, 0.55 * u * alpha)
 A['focus'].value = -0.5 + 1.4 * u
 card(T(px, py, 0.44) @ S(0.25 + 0.75 * u), pill_w, pill_h, tex_zoom or '', 'ffffff' if tex_zoom else 'dfe4ec', 34, sm(u, 0., .35) * alpha)

def glass_glare_sweep(m, w, h, f, start_f, end_f, alpha=0.55):
 """Dd08TpPONpx f0645-0660 diagonal specular glass reflection gliding across framed artwork!"""
 if f < start_f or f > end_f or alpha <= .003: return
 u = ease(f, start_f, end_f)
 G.blend_func = gl.SRC_ALPHA, gl.ONE
 A['bw'].value = 1.0; A['strength'].value = u
 card(m @ T(0., 0., 0.04), w, h, '', 'ffffff', 49, alpha)
 A['bw'].value = 0.; A['strength'].value = 0.
 G.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA

def tape_callout_badge(m, label, f, start_f, col=lemon, ink_col=ink, h=0.22, alpha=1.0):
 """Dd08TpPONpx f0150-0181 jagged yellow masking-tape name badge pinned onto a 3D subject cutout!"""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + 8)
 w_est = max(1.15, len(label) * h * 0.62 + 0.48)
 A['strength'].value = u
 card(m @ T(0., 0., 0.02), w_est, h * 1.85, '', col, 35, 0.96 * alpha)
 A['strength'].value = 0.
 if u > 0.25:
  text_fit(m @ T(0., 0.005, 0.05), label, h, max_w=w_est * 0.86, c=ink_col, font='heavy', a=sm(u, .25, .85) * alpha, shadow=0, kind_id=0)

def underline_type_reveal(m, st, h, f, start_f, dur=14., col=white, line_col=crimson, face='oblique', max_w=3.8, alpha=1.0):
 """Dd08TpPONpx f0080-0105 '1892' ghost-digit typewriter + shooting red underline bar!"""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + dur)
 n_vis = max(1, int(round(u * len(st))))
 sub = st[:n_vis]
 # Faint blurred ghost of full string underneath while revealing
 if u < 0.95:
  A['rack'].value = 2.0
  text_fit(m @ T(0., 0., -0.02), st, h, max_w=max_w, c=col, font=face, a=0.22 * (1.0 - u) * alpha, shadow=0, kind_id=0)
  A['rack'].value = 0.
 w_act, h_act = text_fit(m, sub, h, max_w=max_w, c=col, font=face, a=sm(u, 0., .20) * alpha, shadow=0.42, kind_id=24)
 # Shooting glowing red underline bar
 A['strength'].value = u
 card(m @ T(0., -h_act * 0.68, 0.02), max(0.25, w_act * 1.05), max(0.055, h_act * 0.14), '', line_col, 35, 0.95 * alpha)
 A['strength'].value = 0.

def block_caret_type(m, st, h, f, start_f, cps=18., col=white, face='heavy', max_w=4.1, alpha=1.0):
 """Dd08TpPONpx f0885-0930 cutting-mat typewriter with solid white leading cursor block!
    Quantizes f to integer frame internally so 2x/4x GPU motion blur never double-exposes shifting text."""
 if f < start_f or alpha <= .003: return
 fi = float(int(round(f)))
 dt = max(0.0, (fi - start_f) / 30.0)
 n = min(len(st), max(0, int(dt * cps)))
 sub = st[:n]
 w_act = 0.0
 if sub:
  w_act, _ = text_fit(m, sub, h, max_w=max_w, c=col, font=face, a=alpha, shadow=0.35, kind_id=0)
 if n < len(st) or (int(dt * 4.0) % 2 == 0):
  cx = w_act * 0.5 + h * 0.42 if sub else 0.0
  card(m @ T(cx, 0., 0.02), h * 0.68, h * 0.92, '', col, 0, 0.92 * alpha)

def focus_snap_word(m, st, h, c, f, start_f, face='italic', max_w=4.1, alpha=1.0):
 """Dd08TpPONpx f0013-0060 3D-wall-anchored word snapping from bokeh blur into crisp focus!"""
 if f < start_f or alpha <= .003: return
 u = dec4(f, start_f, start_f + 8)
 A['rack'].value = 2.4 * (1.0 - u)
 text_fit(m @ S(1.0 + 0.14 * (1.0 - u)), st, h, max_w=max_w, c=c, font=face, a=sm(u, 0., .45) * alpha, shadow=0.52, kind_id=24)
 A['rack'].value = 0.

def retro_wave_bg(f, col='c4141c', freq=9.5, wobble=0.14, z=-3.6, alpha=1.0):
 """DYURMKHoayc & DhSwpH1oXzC concentric pulsing optical-wave graphic background (kind=50)!"""
 if alpha <= .003: return
 persp = max(0.25, (9.0 - z) / 9.0) * 1.25
 A['focus'].value = float(freq)
 A['strength'].value = float(wobble)
 card(T(0., 0., z), 5.6 * persp, 10.0 * persp, '', col, 50, alpha)
 A['focus'].value = 3.0; A['strength'].value = 0.

def portal_frame_bloom(m, w, h, hole=0.28, intensity=1.15, col='ffffff', alpha=1.0):
 """Dd08TpPONpx f0280 Push-In & f1017 Reverse Pinhole glowing white rectangular backlight aura (kind=51)!"""
 if alpha <= .003: return
 G.blend_func = gl.SRC_ALPHA, gl.ONE
 A['focus'].value = float(hole)
 A['strength'].value = float(intensity)
 card(m, w, h, '', col, 51, alpha)
 A['focus'].value = 3.0; A['strength'].value = 0.
 G.blend_func = gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA


# =====================================================================
# v5.2 GALWAY-EDIT STEPPED 15 FPS (ON-2s) & 7.5 FPS (ON-4s) TYPOGRAPHY
# Pure vertical bottom-to-top Position ONLY, ZERO scale bounce, ZERO blur
# smear (locks 4x sub-frame motion blur subsamples onto crisp steps while
# 3D cam() & 3D layers stay silky 30 fps!). Use as an optional kinetic
# style alongside the 16 @earn.edits primitives — never a forced template!
# =====================================================================
def q15(f):
 """Exact 15.00 fps (on-2s on 30fps timeline) stepped clock for tactile kinetic text ONLY.
    NEVER pass q15(f) into 3D cam()!"""
 return float((int(round(f)) // 2) * 2)

def q75(f):
 """Punchy 7.50 fps (on-4s on 30fps timeline) choppy editorial emphasis clock for kinetic text ONLY.
    NEVER pass q75(f) into 3D cam()!"""
 return float((int(round(f)) // 4) * 4)

def _gw_expo(t):
 t = min(1.0, max(0.0, float(t)))
 return 1.0 - ((1.0 - t) ** 4.2)

def galway_pop(x, y, z, st, h, col, face, f, hit_f, exit_f=None, max_w=4.10,
               alpha=1.0, glow_col=None, shadow=0.72, rise=0.34, dur=6.0, fps_step=15,
               underline_col=None):
 """Galway Edit stepped pure-vertical pop (15fps on-2s or 7.5fps on-4s; zero scale bounce, zero tilt!)."""
 qf = q75(f) if fps_step <= 8 else q15(f)
 if qf < hit_f or alpha <= .004: return (0.0, 0.0)
 if exit_f is not None and qf >= exit_f + 4.0: return (0.0, 0.0)
 step = 4.0 if fps_step <= 8 else 2.0
 u_in = _gw_expo((qf - hit_f) / max(step, dur))
 a_in = 1.0 if (qf - hit_f) >= step else 0.62
 a_out = 1.0 - min(1.0, max(0.0, (qf - exit_f) / 4.0)) if (exit_f is not None and qf >= exit_f) else 1.0
 a = a_in * a_out * alpha
 if a <= .004: return (0.0, 0.0)
 m = T(x, y - rise * (1.0 - u_in), z)
 if glow_col:
  tg = glyph(st, face, 0)
  ew = min(max_w, h * (float(tg.size[0]) / max(1.0, float(tg.size[1]))))
  glow(m @ T(0., 0., -0.02), ew * 1.42, h * 2.25, glow_col, 0.36 * a)
 w_act, h_act = text_fit(m, st, h, max_w=max_w, c=col, font=face, a=a, shadow=shadow, kind_id=0)
 if underline_col:
  ul_u = _gw_expo((qf - (hit_f + step)) / 8.0)
  if ul_u > 0.02:
   A['strength'].value = float(ul_u)
   card(T(x, y - h_act * 0.66, z + 0.01), max(0.25, w_act * 1.04), max(0.055, h_act * 0.14), '', underline_col, 35, 0.96 * a)
   A['strength'].value = 0.0
 return (w_act, h_act)

def galway_row(y, z, word_specs, h, f, exit_f=None, max_w=4.10, gap=0.14, alpha=1.0,
               shadow=0.72, rise=0.34, dur=6.0, fps_step=15, scrim_dark=False, underline_col=None):
 """Exact glyph-measured word-by-word Galway horizontal row!
    word_specs: [(word, col, face, hit_f, glow_col), ...]
    Each word pops strictly vertically 1-by-1 at 15fps or 7.5fps on its exact Whisper frame."""
 qf = q75(f) if fps_step <= 8 else q15(f)
 if alpha <= .004 or not word_specs: return
 if exit_f is not None and qf >= exit_f + 4.0: return
 if qf < min(w[3] for w in word_specs): return
 nat_ws = []
 for (wstr, col, face, hf, gcol) in word_specs:
  tg = glyph(wstr, face, 0)
  nat_ws.append(h * (float(tg.size[0]) / max(1.0, float(tg.size[1]))))
 total_w = sum(nat_ws) + gap * max(0, len(word_specs) - 1)
 scale = min(1.0, max_w / max(1e-4, total_w))
 hh, gg = h * scale, gap * scale
 ws = [nw * scale for nw in nat_ws]
 row_w = sum(ws) + gg * max(0, len(word_specs) - 1)
 a_out = 1.0 - min(1.0, max(0.0, (qf - exit_f) / 4.0)) if (exit_f is not None and qf >= exit_f) else 1.0
 if scrim_dark:
  soft(T(0.0, y, z - 0.06), min(5.1, row_w + 1.25), hh * 2.7, '080a0e', 0.58 * a_out * alpha)
 cx = -row_w * 0.5
 for idx, (wstr, col, face, hf, gcol) in enumerate(word_specs):
  w_cur = ws[idx]
  galway_pop(cx + w_cur * 0.5, y, z, wstr, hh, col, face, f, hf, exit_f=exit_f,
             max_w=w_cur + 0.04, alpha=alpha, glow_col=gcol, shadow=shadow,
             rise=rise, dur=dur, fps_step=fps_step)
  cx += w_cur + gg
 if underline_col:
  ul_u = _gw_expo((qf - max(w[3] for w in word_specs)) / 8.0)
  if ul_u > 0.02:
   A['strength'].value = float(ul_u)
   card(T(0.0, y - hh * 0.68, z + 0.01), max(0.30, row_w * 1.02), max(0.055, hh * 0.14), '', underline_col, 35, 0.96 * a_out * alpha)
   A['strength'].value = 0.0

def galway_cadence(beats, f, y_base=0.45, z=0.30, alpha=1.0, fps_step=8, dark_bg=True):
 """Rapid single-beat 7.5fps/15fps pure-vertical Galway word swap synced to exact Whisper frames!
    beats: [(start_f, end_f, word, h, col, face, glow_col, underline_col), ...]"""
 qf = q75(f) if fps_step <= 8 else q15(f)
 if alpha <= .004: return
 for st, en, word, h, col, face, gcol, ucol in beats:
  if qf < st or qf >= en + 2.0: continue
  if dark_bg:
   soft(T(0.0, y_base, z - 0.06), 4.9, h * 3.0, '080a0e', 0.58 * alpha)
  galway_pop(0.0, y_base, z, word, h, col, face, f, st, exit_f=en, max_w=4.15,
             alpha=alpha, glow_col=gcol, shadow=0.75 if dark_bg else 0.0,
             rise=0.42, dur=8.0 if fps_step <= 8 else 6.0, fps_step=fps_step, underline_col=ucol)
