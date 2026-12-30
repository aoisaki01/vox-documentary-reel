# R6 Multi-Layer 3D Diorama Choreography (Zero Moons, 1-by-1 Staggered Layers, DffBJweOo9e Typography)
sections = [
 (51,   'opening'),
 (156,  'jam'),
 (279,  'city'),
 (378,  'wire'),
 (521,  'sumup'),
 (702,  'travel'),
 (816,  'casino'),
 (944,  'arrival'),
 (999,  'room'),
 (1134, 'error'),
 (1253, 'typeflight'),
 (1385, 'reveal'),
 (1530, 'press'),
 (1650, 'endcard'),
]

# Dual-scene layered 3D blend windows: (prev_scene, next_scene, blend_start_f, blend_end_f)
# Allows incoming 3D layers to enter 1-by-1 directly OVER the receding outgoing scene!
overlaps = [
 ('opening',    'jam',        48,  66),
 ('jam',        'city',      152, 169),
 ('city',       'wire',      275, 293),
 ('wire',       'sumup',     374, 390),
 ('sumup',      'travel',    516, 533),
 ('travel',     'casino',    698, 716),
 ('casino',     'arrival',   812, 828),
 ('arrival',    'room',      940, 956),
 ('room',       'error',     995, 1009),
 ('typeflight', 'reveal',   1248, 1266),
 ('reveal',     'press',    1380, 1398),
 ('press',      'endcard',  1514, 1534),
]

normal = unit(np.cross(origin, dest))
route = grid(224, 6, lambda u, v: tuple(
 np.moveaxis(
  np.array([path(t) for t in u.flat]).reshape((*u.shape, 3)) * (1.002 + .128 * np.sin(pi * u)[:, :, None])
  + normal * (v - .5)[:, :, None] * .034, -1, 0)))

def spacepos(t): return path(t) * (1.002 + .128 * sin(pi * t))

# =========================================================================
# S01 (0..51): 3D BRUSHED-STEEL BANK VAULT LOCK RINGS (ZERO MOON!) + WIDE OBLIQUE SLAM
# =========================================================================
def opening(f, fade_out=1.0):
 global flash, smear, blur
 p = dec4(f, 0, 26)
 push = sm(f, 40, 64)
 a_all = fade_out * (1. - sm(f, 51, 65))
 if a_all <= .005: return
 if fade_out >= .99:
  sky(f, 1. - p + push * .6)
 # 3D Camera dolly back -> slight push forward through the 3 concentric brushed-steel bank vault rings!
 cam_z = 9.0 - 1.4 * (1. - p) - 2.6 * push
 cam((.28 * (1. - p), -.22 * (1. - p), cam_z), (0., -.1, 0.), 6. * (1. - p) - 4. * push, 1.875)
 # 3 SEPARATE 3D METALLIC VAULT RINGS ENTERING 1-BY-1 AT STAGGERED Z-PLANES (cleanly below title!)
 rings = [
  (0,  -2.6, 4.7, '6b7485',  28. + f * 1.15,  14., -12.),
  (5,  -1.3, 3.3, '8f98a8', -35. - f * 1.55, -10.,  16.),
  (10, -0.2, 2.0, 'c4b39a',  15. + f * 2.10,   8.,  -8.),
 ]
 for st, z0, sz, col, rz, rx, ry in rings:
  ea, dx, dy, dz, erx, erz, edof = stage_enter(f, st, 15, z_from=-2.2, y_from=-.5, dof_from=1.8)
  if ea <= .005: continue
  rm = T(dx, -1.08 + dy, z0 + dz + 2.8 * push) @ R(rx + 18. * (1. - p), ry - 12. * (1. - p), rz) @ S(sz * (0.85 + 0.15 * ea + 0.35 * push))
  A['strength'].value = 1.0
  card(rm, 1., 1., '', col, 26, ea * a_all)
  A['strength'].value = 0.
 # Warm crimson-gold vault core glow (NO moon!)
 glow(T(0., -1.08, -1.8 + 1.5 * push), 3.9, 3.9, 'e83824', .22 * p * a_all)
 glow(T(0., -1.08, -1.2 + 1.5 * push), 1.9, 1.9, 'ffbe78', .26 * p * a_all)
 cam()
 # Glowing data streaks shooting radially past the vault rings (matching DffBJweOo9e opening energy!)
 for st, theta in [(3, 141), (8, -22), (12, 63), (18, 118), (24, -47), (32, 165)]:
  s = (f - st) * .16
  if abs(s) > 2.2: continue
  r = radians(theta + 180)
  x = (.55 + s) * cos(r); y = -.85 + (.55 + s) * sin(r)
  streak(f, x, y, theta, 1.85, peak(f, st + 2, 7) * a_all)
  if abs(s) < .26: flare(x, y, .55, peak(s, .08, .17) * a_all)
 # Unified wide-oblique DffBJweOo9e slam lockup cleanly above the vault rings (ZERO overlap!)
 mo = T(0., 1.88 - .25 * push, .25 + 2.4 * push) @ R(-3. * (1. - p), 6. * (1. - p), -5.0 + 3.2 * p + 4. * push) @ S(1.0 + 0.52 * push)
 if f >= 6 and a_all > .05:
  slam_lockup(mo, 'PERAMPOKAN', 'BANK', 'FEBRUARI  2016', 4.35, .56, 3.05, .62, f, 6)
  lenshit(f, mo, (-1.15, .32, 0.), 20, 'ffd4c9', .62 * a_all)
  lenshit(f, mo, (.85, -.30, 0.), 32, 'fff4f0', .65 * a_all)
 smear = max(smear, .04 * peak(f, 10, 4))
 flash = max(flash, .14 * peak(f, 10, 2.5))

# =========================================================================
# S02 (51..156): 4-LAYER SEPARATED 3D SERVER ROOM DIORAMA (1-BY-1 LAYERED ENTRY!)
# =========================================================================
def jam(f, fade_out=1.0):
 global flash, smear, redcast, blur
 t = sm(f, 51, 156)
 exit_u = sm(f, 148, 168)
 a_all = fade_out * (1. - exit_u)
 if a_all <= .005: return
 # Silky 6-DOF 3D camera orbiting & dollying into the printer while layers separate in true Z-depth!
 eye_x = key(f, 48, -.55, 76, -.12, 114, .22, 156, .48, 168, .65)
 eye_y = key(f, 48, .52, 76, .18, 114, -.16, 156, -.42, 168, -.55)
 eye_z = key(f, 48, 8.2, 68, 9.2, 112, 8.6, 146, 7.6, 168, 6.8)
 roll  = key(f, 48, -4.5, 76, -1.2, 116, 1.4, 156, -2.5, 168, -4.0)
 zoom  = key(f, 48, 1.02, 72, 1.06, 114, 1.12, 148, 1.24, 168, 1.38)
 cam((eye_x, eye_y, eye_z), (.04 * t, -.32 * t, 0.), roll, 1.875 * zoom)
 red_p = .55 * sm(f, 123, 142)

 # LAYER 1 (f48): Far Server Racks & Rainy Night Window (Z = -2.6, soft far DOF!)
 a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 48, 14, z_from=-1.2, y_from=.25, dof_from=2.0)
 layer3d('office_0_bg.png', -2.6, a1 * a_all, dx1, dy1, dz1, scale_mul=1.18, dof=1.1 + d1, red_glow=red_p * .25, kind_id=10)

 # LAYER 2 (f53): Isolated Glowing Green CRT Terminal & Keyboard (Z = -0.9, enters 2nd!)
 a2, dx2, dy2, dz2, rx2, rz2, d2 = stage_enter(f, 53, 15, z_from=-1.4, y_from=-.85, rx_from=-10., dof_from=2.2)
 layer3d('office_1_crt.png', -0.9, a2 * a_all, dx2, dy2, dz2, rx=rx2, rz=rz2, scale_mul=1.08, dof=.45 + d2, red_glow=red_p * .2)

 # LAYER 3 (f58): Isolated Dot-Matrix SWIFT Printer & Streaming Tractor Paper (Z = +0.45, HERO SHARP!)
 a3, dx3, dy3, dz3, rx3, rz3, d3 = stage_enter(f, 58, 16, z_from=1.2, y_from=-1.35, rx_from=14., dof_from=2.5)
 layer3d('office_2_printer.png', 0.45, a3 * a_all, dx3, dy3, dz3, rx=rx3, rz=rz3, scale_mul=1.04, dof=d3, red_glow=red_p * .35)

 # LAYER 4 (f64): Foreground Dark Desk Edge & Binder (Z = +1.85, soft foreground cinema DOF!)
 a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 64, 16, z_from=1.4, y_from=-1.6, dof_from=2.2)
 layer3d('office_3_fg.png', 1.85, a4 * a_all, dx4, dy4, dz4, scale_mul=1.05, dof=1.6 + d4, red_glow=red_p * .4)

 # Diegetic glowing LEDs in 3D space!
 glow(T(.22, .45, -0.7), 2.2, 1.3, '45f47c', (.16 + .05 * cos(.55 * f)) * a2 * a_all)
 glow(T(1.52, -1.55, 0.55), .65, .55, 'ff3d03', (.24 + .70 * sm(f, 123, 140)) * a3 * a_all)
 cam()
 if a3 > .5:
  flare(.85, -1.45, .55, (.12 + .60 * peak(f, 137, 5) + .45 * peak(f, 148, 4)) * a_all, 'ff451a', roll)
 dust(f, .48, .18 * a_all, -.15 * t, .32 * t)

 # Crisp DffBJweOo9e-matched title lockup (Times Italic + wide PragmaticaBlackObl — ZERO skinny Impact!)
 if 66 < f < 126:
  q = dec4(f, 67, 84); e = sm(f, 108, 126)
  mo = T(-.06 - .18 * e, 2.25 + .55 * (1. - q) + 1.8 * e, .15) @ R(-6., -5., 1.8 - 3.5 * t) @ S(.98 + .06 * t - .1 * e)
  soft(mo, 6.4, 2.6, '070910', .76 * q * (1. - e) * a_all)
  text(mo @ T(0., .28, 0.), 'Bank Sentral', 2.25, .40, white, 'italic', q * (1. - e) * a_all, .68)
  flat_pop_word(mo @ T(0., -.24, .06), 'BANGLADESH', 3.65, .50, white, f, 74, face='oblique', shadow=.72)
  lenshit(f, mo, (1.2, -.32, .05), 96, size=.50 * (1. - e) * a_all)

 redcast = max(redcast, .58 * peak(f, 138, 2.2) * a_all)

# =========================================================================
# S03 (156..279): 4-LAYER SEPARATED 3D DHAKA TOWER DIORAMA (1-BY-1 RISING LAYERS!)
# =========================================================================
def city(f, fade_out=1.0):
 global flash, smear, blur
 t = sm(f, 156, 279)
 exit_u = sm(f, 272, 292)
 a_all = fade_out * (1. - exit_u)
 if a_all <= .005: return

 eye_x = key(f, 152, -.75, 192, -.22, 240, .28, 279, .68, 292, .95)
 eye_y = key(f, 152, .65, 192, .12, 240, -.12, 279, .22, 292, .45)
 eye_z = key(f, 152, 9.6, 192, 8.9, 242, 8.3, 279, 7.5, 292, 6.8)
 roll  = key(f, 152, 5.5, 192, 1.2, 242, -1.6, 279, 3.2, 292, 5.5)
 zoom  = key(f, 152, 1.04, 192, 1.08, 242, 1.15, 279, 1.26, 292, 1.42)
 cam((eye_x, eye_y, eye_z), (-.08 * t, .08 * (1. - t), 0.), roll, 1.875 * zoom)

 # LAYER 1 (f152): Far Stormy Night Sky (Z = -3.8)
 a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 152, 14, z_from=-1.2, y_from=.4, dof_from=1.6)
 layer3d('dhaka_0_sky.png', -3.8, a1 * a_all, dx1, dy1, dz1, scale_mul=1.24, dof=0.8 + d1, kind_id=10)

 # LAYER 2 (f155): Mid-Far Dhaka City Skyline & Glowing Amber Streets (Z = -1.8, slides up 2nd!)
 a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, 155, 14, z_from=-1.0, y_from=-1.15, dof_from=1.8)
 layer3d('dhaka_1_city.png', -1.8, a2 * a_all, dx2, dy2, dz2, scale_mul=1.14, dof=0.75 + d2)
 # Soft night mist veil over far skyline center so horizon reads atmospheric before tower locks in
 soft(T(0., -.2, -1.2), 5.2, 4.4, '101622', .46 * a2 * a_all)

 # LAYER 3 (f159): Isolated Iconic Bangladesh Bank Tower (Z = +0.25, rises heroically & locks sharp!)
 a3, dx3, dy3, dz3, rx3, _, d3 = stage_enter(f, 159, 16, z_from=-1.3, y_from=-1.55, rx_from=-8., dof_from=2.1)
 layer3d('dhaka_2_tower.png', 0.25, a3 * a_all, dx3, dy3, dz3, rx=rx3, scale_mul=1.06, dof=d3)

 # Warm lit office windows pulsing softly on the 3D tower plane!
 if a3 > .3:
  for j, (wx, wy) in enumerate([(.32, 1.28), (-.48, .84), (.34, .34), (-.46, -.12), (.30, -.56)]):
   g = (.20 + .14 * sin((f - 145) * .095 + 2 * j)) * a3 * a_all
   glow(T(wx + dx3, wy + dy3, 0.30 + dz3), .78, .26, 'ff9638', g)

 # LAYER 4 (f168): Foreground Concrete Rooftop Parapet (Z = +2.15, sweeps up into foreground bokeh!)
 a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 168, 18, z_from=1.5, y_from=-1.85, dof_from=2.4)
 layer3d('dhaka_3_fg.png', 2.15, a4 * a_all, dx4, dy4, dz4, scale_mul=1.08, dof=1.8 + d4)

 cam()
 dust(f, .40, .20 * a_all, .12 * t, -.20 * t)

 # Reference-exact DffBJweOo9e '1950s' horizontal ribbon-stretch pill + light-blur sweep!
 if 162 <= f < 245:
  out = sm(f, 224, 245)
  m = T(.02 - .18 * t, 2.75 + 2.8 * out, .20) @ R(0., -5. + 8. * t, roll * .35 - 1.5) @ S(1.02 + .12 * out)
  ribbon_pill(m, '5 Februari', 3.05, .68, f, 163, crimson, white, 'pill', dur=16.)
  if f >= 178:
   text(m @ T(0., -.62, .08), 'Dhaka, 2016', 1.85, .36, white, 'italic', dec(f, 178, 192) * (1. - out) * a_all, .58)
  lenshit(f, m, (-.75, .28, .18), 182, size=.78 * (1. - out) * a_all)

# =========================================================================
# S04 (279..378): 6-LAYER 3D HOODED HACKER + STAGGERED CURVED SWIFT ORDERS
# =========================================================================
def wire(f, fade_out=1.0):
 global flash, blur, smear
 t = sm(f, 279, 378)
 exit_u = sm(f, 370, 388)
 a_all = fade_out * (1. - exit_u)
 if a_all <= .005: return
 rack_bg = 2.6 * sm(f, 312, 342)

 eye_x = key(f, 275, .58, 315, .05, 355, -.38, 388, -.68)
 eye_y = key(f, 275, -.25, 315, .08, 355, .14, 388, .28)
 eye_z = key(f, 275, 9.6, 315, 8.8, 360, 8.1, 388, 7.2)
 roll  = key(f, 275, -5.5, 315, 0.8, 360, 2.2, 388, -3.5)
 cam((eye_x, eye_y, eye_z), (0., .12, 0.), roll, 1.875 * (1.04 + .12 * t))

 # LAYER 1 (f275): Clean Server Corridor BG (Z = -3.0)
 a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 275, 14, z_from=-1.2, dof_from=1.8)
 layer3d('lazarus_0_bg.png', -3.0, a1 * a_all, dx1, dy1, dz1, scale_mul=1.20, dof=1.1 + rack_bg + d1, bw=sm(f, 313, 346), kind_id=10)

 # LAYER 2 (f281): Isolated Hooded Hacker Silhouette rising separately out of darkness (Z = -0.35!)
 a2, dx2, dy2, dz2, rx2, _, d2 = stage_enter(f, 281, 18, z_from=-1.6, y_from=-1.25, rx_from=-8., dof_from=2.4)
 layer3d('lazarus_1_hood.png', -0.35, a2 * a_all, dx2, dy2, dz2, rx=rx2, scale_mul=1.08, dof=rack_bg * .85 + d2, bw=sm(f, 313, 346) * .75)

 cam()
 dust(f, .55, .32 * a_all, .14 * t, .28 * t)

 # LAYERS 3..6 (f312+): 4 Curved 3D SWIFT Transfer Sheets flying & stacking 1-by-1 in front of the hooded hacker!
 if f > 310:
  for j in [3, 2, 1, 0]:
   u = f - 311 - j * 5
   p = dec4(u, 0, 22)
   q = sm(f, 360 + j * 2, 386)
   if u <= 0: continue
   side = 1 if j % 2 == 0 else -1
   # Front sheet sweeps smoothly UP & OVER camera at exit as physical 3D wipe into S05!
   m = T((1. - p) * side * 5.2 + side * .22 * j,
         -.30 + .54 * j + .42 * cos(t * pi) - 1.4 * (1. - p) + 4.8 * q,
         .42 - .48 * j + 5.8 * q) @ R(-14. + 12. * t + 48. * (1. - p) - 24. * q,
                                       -58. * side * (1. - p) + 14. - 16. * q,
                                       side * (-9. + 16. * t + 74. * (1. - p) + j * 5) - 12. * q) @ S(.96 - .035 * j)
   shade(m, 3.35, 4.50, .74 * p * a_all)
   sheet(m, order(35 - j), 3.28, 4.46, (-1.25 - 1.0 * sin(t * 6 + 1.2 * j), .16 + .85 * (1. - p), .42 * side))
  if f < 376:
   out_p = sm(f, 358, 376)
   mp = T(-.05, 2.68 + 2.6 * out_p, 1.15) @ R(4., -5., 2.5)
   ribbon_pill(mp, '35 instruksi', 3.15, .64, f, 320, crimson, white, 'pill', dur=16.)
   lenshit(f, mp, (-.30, .25, .05), 342, size=.50 * (1. - out_p) * a_all)

# =========================================================================
# S05 (378..521): ZERO MOON!! TRUE DffBJweOo9e 90-DEG FLOOR-TO-WALL 3D CAMERA PITCH-UP!
# =========================================================================
def sumup(f, fade_out=1.0):
 global smear, blur, flash, fall
 t = sm(f, 378, 521)
 a_all = fade_out * (1. - sm(f, 514, 532))
 if a_all <= .005: return

 # Pitch angle: starts looking straight DOWN at the engraved bank stone floor (76 deg),
 # then smoothly pitches UPWARD to horizon (6 deg) revealing starry space & upright NY SWIFT card!
 pitch_u = ease(f, 440, 480)
 cam_pitch = mix(76., 6.0, pitch_u)
 cam_roll  = mix(-5.5, 3.2, t) - 6. * sm(f, 502, 524)
 cam_rad   = mix(8.2, 9.5, pitch_u) + 1.5 * sm(f, 504, 530)
 rad_p     = radians(cam_pitch)
 eye_pos   = (0.35 * sin(t * pi), cam_rad * sin(rad_p) - 0.85 * (1. - pitch_u), cam_rad * cos(rad_p))
 tgt_pos   = (0.0, mix(-1.4, 0.85, pitch_u), 0.0)

 if fade_out >= .99:
  sky(f, .35 + .55 * pitch_u)
 cam(eye_pos, tgt_pos, cam_roll, 1.875)

 # LAYER 1: 3D HORIZONTAL ENGRAVED DARK CENTRAL BANK STONE FLOOR (X = 90 deg, ZERO MOON!!)
 floor_a = sm(f, 374, 386) * a_all
 floor_m = T(0., -1.85, 0.) @ R(90., 0., 0.)
 card(floor_m, 14.5, 18.5, '', 'ffffff', 25, floor_a)

 # LAYER 2: DffBJweOo9e EXACT FLOOR-PRINTED CHUNKY TYPOGRAPHY ('SENILAI / 951 JUTA / DOLAR')
 # Lies physically FLAT ON THE 3D FLOOR and drops cleanly below horizon when camera pitches up!
 txt_floor_m = T(0., -1.81, 0.15 + 1.25 * pitch_u) @ R(-90., 0., 0.)
 if f < 490:
  fa = a_all * (1. - sm(f, 464, 488))
  if fa > .01:
   flat_pop_word(txt_floor_m @ T(0., .98, 0.), 'SENILAI',  3.10, .44, white,   f, 380, face='heavy', shadow=.65 * fa)
   flat_pop_word(txt_floor_m @ T(0., .08, 0.), '951 JUTA', 4.35, .86, crimson, f, 395, face='heavy', shadow=.72 * fa)
   flat_pop_word(txt_floor_m @ T(0., -.82, 0.), 'DOLAR',   2.95, .52, white,   f, 411, face='heavy', shadow=.65 * fa)

 # LAYER 3 (f456+): UPRIGHT 3D VERTICAL WALL ABOVE HORIZON — Crimson Dashed Card + Curved NY SWIFT Order!
 if f >= 454:
  u = dec4(f, 455, 482)
  ex = sm(f, 502, 526)
  # Floats cleanly centered in starry sky ABOVE the folded stone floor horizon (ZERO overlap with floor text!)
  cm = T(-5.8 * ex, 1.38 - 1.15 * (1. - u) + .35 * ex, -1.6 + 1.4 * ex) @ R(12. * (1. - u), -18. * (1. - u) - 24. * ex, -4. + 7. * u + 14. * ex) @ S(0.88)
  # Red dashed retro backing card behind the upright SWIFT order (DffBJweOo9e Strip 3 Warhead Red Card homage!)
  glow(cm @ T(0., .15, -.15), 5.6, 5.8, crimson, .26 * u * a_all)
  card(cm @ T(0., .12, -.08), 4.45, 3.25, '', 'ba0a1c', 28, sm(u, 0., .55) * a_all)
  # Curved SWIFT Order REF 01/35 floating in front of the red dashed card!
  sm_card = cm @ T(0., -.10, .28) @ R(0., -10. + 10. * u, 3. - 3. * u)
  shade(sm_card, 3.65, 5.05, .78 * u * a_all)
  sheet(sm_card, order(1), 3.62, 4.98, (-.32 - .55 * (1. - u), .38 - .25 * ex, .18))
  ribbon_pill(sm_card @ T(-.05, -.88, .28) @ R(0., 0., -4.), 'New York', 2.95, .64, f, 476, crimson, white, 'pill', dur=15.)
  lenshit(f, sm_card, (1.02, -.50, .42), 496, size=.60 * a_all)

 cam()
 fall = 1.15

# =========================================================================
# S06 (521..702): 3D BLUE EARTH + 81 JUTA DOLAR + NEW YORK -> MANILA GEODESIC ARC
# =========================================================================
def travel(f, fade_out=1.0):
 global smear, flash, blur
 t = sm(f, 521, 702)
 p = dec4(f, 518, 554)
 u = sm(f, 626, 686)
 arrive = sm(f, 680, 712)
 a_all = fade_out * (1. - sm(f, 700, 715))
 if a_all <= .005: return
 if fade_out >= .99:
  sky(f, t + .75 * u)

 s = key(f, 516, 0.55, 544, 1.62, 574, 1.48, 598, 1.60, 626, 2.75, 644, 2.52, 663, 2.02, 683, 2.65, 696, 3.35, 712, 4.6)
 focus = path(key(f, 516, -.41, 550, -.17, 585, .05, 614, .01, 638, .14, 657, .486, 685, .94, 702, 1.0))
 rot = I.copy(); rot[:3, :3] = [np.cross(normal, focus), normal, focus]
 m = T(-.25 + .45 * p - .30 * u,
       key(f, 516, -2.6, 546, -.52, 570, -.75, 596, -.96, 625, -.08, 665, -.18, 689, .40, 712, .55),
       -2.2 * (1. - p)) @ R(12. - 23. * u, 6. - 17. * t + 13. * arrive, -18. + 38. * t - 18. * u) @ rot @ S(s)
 glow(T(*track(m), 0.), s * 3.8, s * 3.6, 'abcaff', .21 * p * a_all)
 solid()
 draw(ball, m, 'ffffff', 5, 'earth.jpg', a_all)
 if f > 614:
  A['strength'].value = u
  draw(route, m, 'f83e18', 22, '', a_all)
  for loc, x in enumerate([origin, dest]):
   if loc == 1 and f < 671: continue
   draw(ball, m @ T(*(x * 1.003)) @ S(.021), 'ffe1b8', 0, '', a_all)
 flat()

 # Crisp DffBJweOo9e-matched floating titles above Earth!
 if f < 626:
  sel = sm(f, 596, 624)
  mo = T(0., 2.02 + 1.45 * (1. - p) + 4.2 * sel, .25) @ R(2., -5. + 5. * p, 5. - 5. * t) @ S(1.02 - .10 * t + .40 * sel)
  if f < 574:
   ex1 = sm(f, 558, 574)
   a_m = mo @ T(0., 2.2 * ex1, 0.) @ S(1. - ex1 * .65)
   text(a_m @ T(0., .32, 0.), '4 transaksi', 2.55, .48, white, 'italic', dec(f, 526, 540) * (1. - ex1) * a_all, .78)
   flat_pop_word(a_m @ T(0., -.34, .05), 'LOLOS', 2.75, .64, crimson, f, 542, face='oblique', shadow=.72)
  if f >= 559:
   a_m = mo @ T(0., -.55 * (1. - dec4(f, 560, 576)), 0.)
   slam_lockup(a_m, '81 JUTA', 'DOLAR', '', 3.65, .70, 2.85, .52, f, 560, crimson, white)
   lenshit(f, a_m, (1.05, -.24, .12), 594, size=.68 * a_all)

 if f >= 614:
  x, y = track(m, spacepos(u))
  flare(x, y, 1.38 - .85 * sm(f, 637, 668) + 2.6 * arrive, .82 * sm(f, 614, 629) * a_all, 'ffb86c', 20. - 40. * t)
  glow(T(x, y, 0.), 1.65, 1.45, 'ff5a22', .44 * a_all)
  for j, n in enumerate(['New York', 'Manila']):
   pos = [origin, dest][j]; px, py = track(m, pos)
   pp = dec(f, 613 + 60 * j, 632 + 54 * j) * (1. - sm(f, 637 + 55 * j, 655 + 49 * j))
   if pp <= .002: continue
   soft(T(px, py + .48, 0.), 3.8, 1.4, '110908', .74 * pp * a_all)
   text(T(px, py + .42 + .18 * (1. - pp), 0.) @ R(0., 0., 4. - j * 6.), n, 2.05 - j * .25, .44, white, 'italic', pp * a_all, .75)
   glow(T(px, py, 0.), .42, .42, 'ff875a', pp * a_all)
 dust(f, 1. + u, .32 * a_all, -2.1 * u, .28 * t)
 flash = max(flash, .42 * peak(f, 702, 4.2))

def chip(m, c, a=1.0):
 solid()
 draw(ring, m @ S(1., 1., .128), c, 8, '', a)
 for side in [1, -1]:
  d = m @ T(0., 0., side * .065) @ R(0 if side > 0 else 180)
  draw(disc, d, c, 7, '', a)
  text(d @ T(0., 0., .006), '100', .392, .19, c, 'serif', a, 0, kind_id=0)
 flat()

# =========================================================================
# S07 (702..816): 4-LAYER SEPARATED 3D MANILA VIP CASINO DIORAMA + CHIPS!
# =========================================================================
def casino(f, fade_out=1.0):
 global flash, smear, blur
 t = sm(f, 702, 816)
 dive = sm(f, 752, 792)
 exit_u = sm(f, 808, 826)
 a_all = fade_out * (1. - exit_u)
 if a_all <= .005: return

 eye_x = key(f, 698, .65, 736, .12, 778, -.28, 816, -.65, 826, -1.35)
 eye_y = key(f, 698, .55, 736, .08, 778, -.24, 816, -.48, 826, -.65)
 eye_z = key(f, 698, 9.8, 736, 8.9, 778, 8.2, 816, 7.6, 826, 7.2)
 roll  = key(f, 698, 5.5, 736, 0.8, 782, -2.6, 816, -5.5, 826, -12.0)
 zoom  = key(f, 698, 1.02, 736, 1.06, 778, 1.18, 816, 1.28, 826, 1.36)
 cam((eye_x, eye_y, eye_z), (.08 * t, -.18 * dive, 0.), roll, 1.875 * zoom)

 # LAYER 1 (f698): Opulent Mahogany VIP Lounge BG (Z = -3.2)
 a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 698, 14, z_from=-1.2, dof_from=1.8)
 layer3d('casino_0_bg.png', -3.2, a1 * a_all, dx1, dy1, dz1, scale_mul=1.22, dof=1.1 + 2.4 * dive + d1, bw=dive * .35, kind_id=10)

 # LAYER 2 (f703): Isolated 3 VIP Poker Players + Emerald Table + Cash/Chips (Z = -0.55)
 a2, dx2, dy2, dz2, rx2, _, d2 = stage_enter(f, 703, 16, z_from=-1.4, y_from=-1.1, rx_from=-8., dof_from=2.2)
 layer3d('casino_2_table.png', -0.55, a2 * a_all, dx2, dy2, dz2, rx=rx2, scale_mul=1.08, dof=2.6 * dive + d2, bw=dive * .45)

 # LAYER 3 (f708): Isolated Hanging Emerald Banker's Lamp + Volumetric Warm Cone Beam (Z = +0.85, drops from top!)
 a3, dx3, dy3, dz3, _, _, d3 = stage_enter(f, 708, 16, z_from=1.2, y_from=1.65, dof_from=2.0)
 vol_beam(T(0.45 + dx3, 1.2 + dy3, 0.72 + dz3), 4.6, 5.2, 'ffd89a', .18 * a3 * (1. - dive * .5) * a_all)
 layer3d('casino_1_lamp.png', 0.85, a3 * a_all, dx3, dy3, dz3, scale_mul=1.05, dof=.5 + 1.8 * dive + d3)

 # LAYER 4 (f714): Foreground Blurred Dark Gambler's Shoulder + Front Ashtray (Z = +2.25, creamy FG bokeh!)
 a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 714, 18, z_from=1.6, x_from=-1.35, y_from=-1.35, dof_from=2.5)
 layer3d('casino_3_fg.png', 2.25, a4 * a_all, dx4, dy4, dz4, scale_mul=1.08, dof=1.9 + 1.5 * dive + d4, bw=dive * .4)

 cam()
 dust(f, .65, .30 * a_all, -.10, .40 * t)

 # 3D Spinning Poker Chips flying past the camera lens!
 for i in [2, 1, 0]:
  q = (f - 742 - i * 5) / 52.
  if q < 0 or q > 1.08: continue
  mo = T((-1.15 + i * .98) + (-1) ** i * .68 * sin(q * 5),
         -3.72 + 15.52 * q - 15.6 * q * q + 1.23 * i,
         .61 + 4.9 * q - .96 * i) @ R(-61 + 443 * q - 42 * i, 14 + 34 * cos(q * 4.4 + i), q * 295 + 41 * i) @ S(1.04 + .36 * q)
  chip(mo, ['751824', '10142b', '713627'][i], a_all)

 if f > 762:
  tu = dec4(f, 764, 782); q = sm(f, 800, 818)
  mo = T(.05, 1.35 - .95 * tu + 1.45 * q, .30 + 3.5 * q) @ R(0., 0., -6. + 9. * tu - 10. * q)
  soft(mo, 6.2, 3.1, '12080a', .72 * tu * (1. - q) * a_all)
  text(mo, 'lenyap', 2.85, .90, white, 'italic', tu * (1. - q) * a_all, .68)
  text(mo @ T(.08, -.82, 0.), 'tanpa jejak.', 2.55, .46, white, 'italic', dec4(f, 788, 802) * (1. - q) * a_all, .66)
  lenshit(f, mo, (-.20, .15, .04), 785, size=.48 * (1. - q) * a_all)

# =========================================================================
# S08 (816..944): WARM WALNUT 3D DESK + CURVED ORDER 05 + RIBBON PILL
# =========================================================================
def arrival(f, fade_out=1.0):
 global blur, smear, flash, fall
 p = dec4(f, 818, 856)
 t = sm(f, 816, 944)
 leave = sm(f, 926, 954)
 a_all = fade_out * (1. - sm(f, 940, 954))
 if a_all <= .005: return
 a_in = sm(f, 812, 824)
 z = key(f, 812, 1.42, 840, 1.24, 868, 1.18, 906, 1.22, 930, 1.32, 954, 1.75)
 desk_bg(f, z, -.85 + 1.60 * t, -1.25 + 1.75 * t, -5.5 + 7.5 * t, 2.2 - 1.1 * p, alpha=a_in * a_all)
 m = T(4.9 * (1. - p) - .10 + .12 * t, -2.0 * (1. - p) - .02 + .45 * leave, .12 + .48 * (1. - p) + 1.2 * leave) @ R(8. - 11. * t - 42. * (1. - p), -4. + 8. * t - 68. * (1. - p), -72. + 76. * p - 6. * t)
 shade(m, 3.45, 4.65, .92 * p * a_all)
 sheet(m, 'doc_swift_fandation.png', 3.50, 4.50, (-.14 - 2.3 * (1. - p), .18 + 2.1 * (1. - p) + .26 * exp(-max(f - 840, 0) * .088) * sin(f * .21), .02 + 1.3 * (1. - p)))
 glow(m @ T(-1.40, 1.68, .08), 3.6, 2.3, 'fff1cd', .14 * p * a_all)
 if f > 866:
  hi = dec(f, 867, 886)
  card(m @ T(-.312 + .38 * hi, .18, .06), .88 * hi, .18, '', 'ffd013', 0, .42 * a_all)
 if f > 874:
  mo = m @ T(-.04, 2.58, .22) @ R(0., 0., 4. - 5. * t)
  ribbon_pill(mo, '20 juta dolar', 2.85, .58, f, 874, crimson, white, 'pill', dur=15.)
 if f > 905:
  text(m @ T(0., -2.52, .22), 'Sri Lanka', 1.92, .38, white, 'italic', dec4(f, 905, 918) * a_all, .85)
 cam()
 dust(f, .55, .20 * a_all, .10 * t, .20 * t)
 fall = 1.42

# =========================================================================
# S09 (944..999): TRUE DffBJweOo9e 4-LAYER 3D WAR ROOM PULL-BACK (CHALKBOARD -> ANALYSTS -> LAMP -> TABLE!)
# =========================================================================
def room(f, fade_out=1.0):
 global blur, smear, flash
 t = sm(f, 940, 1008)
 a_all = fade_out * (1. - sm(f, 995, 1008))
 if a_all <= .005: return
 # Start tight on Chalkboard Wall (Z=6.8) -> PULL SMOOTHLY BACK (Z=9.4) past Analysts, Pendant Lamp & Table!
 eye_x = key(f, 940, -.45, 972, .05, 1008, .35)
 eye_y = key(f, 940, .45, 972, .05, 1008, -.55)
 eye_z = key(f, 940, 6.8, 968, 8.8, 994, 9.2, 1008, 7.8)
 roll  = key(f, 940, 4.5, 972, -1.0, 1008, 3.8)
 zoom  = key(f, 940, 1.32, 970, 1.06, 994, 1.12, 1008, 1.32)
 cam((eye_x, eye_y, eye_z), (.04, -.12 * t, 0.), roll, 1.875 * zoom)

 # LAYER 1 (f940): Clean Dark-Green World-Map Chalkboard Back Wall (Z = -3.0)
 a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 940, 12, z_from=-1.0, dof_from=1.6)
 layer3d('room_0_bg.png', -3.0, a1 * a_all, dx1, dy1, dz1, scale_mul=1.22, dof=1.1 + d1, kind_id=10)

 # LAYER 2 (f944): Isolated 5 Leaning Crisis Analysts (Z = -0.35, rises cleanly in front of chalkboard!)
 a2, dx2, dy2, dz2, rx2, _, d2 = stage_enter(f, 944, 15, z_from=-1.2, y_from=-1.15, rx_from=-8., dof_from=2.0)
 layer3d('room_1_analysts.png', -0.35, a2 * a_all, dx2, dy2, dz2, rx=rx2, scale_mul=1.08, dof=d2)

 # LAYER 3 (f948): Pure Chroma-Keyed Hanging Black Industrial Pendant Lamp + Volumetric Light Cone (Z = +1.15!)
 a3, dx3, dy3, dz3, _, _, d3 = stage_enter(f, 948, 14, z_from=1.0, y_from=1.85, dof_from=1.8)
 vol_beam(T(0.02 + dx3, 1.35 + dy3, 0.95 + dz3), 5.2, 6.2, 'ffe6be', .22 * a3 * a_all)
 layer3d('room_2_lamp.png', 1.15, a3 * a_all, dx3, 3.05 + dy3, dz3, scale_mul=.78, dof=0.45 + d3, aspect_w=5.4, aspect_h=4.05)

 # LAYER 4 (f952): Foreground Conference Table & Strewn Banking Documents (Z = +2.1, soft FG bokeh!)
 a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 952, 15, z_from=1.4, y_from=-1.65, dof_from=2.2)
 layer3d('room_3_fg.png', 2.10, a4 * a_all, dx4, dy4, dz4, scale_mul=1.06, dof=1.6 + d4)

 cam()
 dust(f, .60, .24 * a_all, -.12 * t, .45 * t)

# =========================================================================
# S10 (999..1134): WOODEN DESK + TIP-LOCKED MARKER HIGHLIGHTING 'FANDATION' + CURTAIN WIPE
# =========================================================================
def error(f, fade_out=1.0):
 global blur, flash, smear, redcast
 p = dec4(f, 998, 1022)
 t = sm(f, 999, 1134)
 e = sm(f, 1120, 1134)
 a_in = sm(f, 995, 1006)
 z = key(f, 995, 1.72, 1018, 1.38, 1042, 1.34, 1072, 1.44, 1098, 1.50, 1134, 1.62)
 desk_bg(f, z, .45 - 1.10 * t, -.65 + .52 * t, 4.0 - 6.8 * t, 2.6, alpha=a_in * fade_out)

 m = T(-.20 - .16 * t, .10 + .15 * p + .54 * sm(f, 1057, 1106), .05) @ R(1.2, 1.2, 5.5 - 7.5 * p + 4.2 * t)
 a = m @ T(0., .54, 0.)
 shade(a, 4.10, 5.26, .78 * p)
 sheet(a, 'doc_swift_fandation.png', 4.08, 5.24, (-.16, .12, .04))
 soft(m, 8.4, 5.2, '1a0a06', .58 * p)

 # Strip rises independently in Z with left hand -> yellow marker hand sweeps FANDATION!
 u = m @ T(.01, .03 - .35 * (1. - p), .36 + .65 * (1. - p)) @ S(.98 + .045 * t)
 shade(u, 4.65, 1.34, .76 * p)
 pen = sm(f, 1035, 1068); r = .378 + .371 * pen
 A['strength'].value = r if f >= 1035 else 0.
 card(u, 4.62, 1.294, 'doc_s07_fandation_strip.png', 'fffcf2', 20, p)
 A['strength'].value = 0.

 if f < 1049:
  h = u @ T(-2.5 + .69 * p - 1.74 * sm(f, 1022, 1049), -1.03 - .12 * p - 1.04 * sm(f, 1022, 1049), .03) @ R(0., 0., -7. + 8. * p)
  card(h @ T(.06, -.13, 0.), 3.38, 3.47, 'cut_s07_left_hand.png', '170908', 0, .52)
  card(h, 3.38, 3.47, 'cut_s07_left_hand.png', 'efdbc7', 0, p)
 if 1013 < f < 1092:
  v = dec4(f, 1013, 1035); q = sm(f, 1066, 1092)
  h = u @ T((r - .5) * 4.62 + .49 * (1. - v) + 1.74 * q, .024 + .054 * sin(3.94 * pen) - 3.68 * (1. - v) - 2.56 * q, .04) @ R(0., 0., -9. + 22. * pen + 15. * (1. - v) - 12. * q) @ S(.806 + .15 * (1. - v) + .23 * q) @ T(1.074, -1.328, 0.)
  card(h @ T(.04, -.09, 0.), 4., 7.1111, 'cut_s07_marker_hand.png', '0c0604', 0, .58)
  card(h, 4., 7.1111, 'cut_s07_marker_hand.png', 'fce6d3', 0, 1.0)

 if f > 1065:
  a_p = dec4(f, 1066, 1082); b_p = dec4(f, 1098, 1110)
  left = m @ T(.24, -1.08, .55) @ R(0., 0., 1.8)
  soft(left, 5.0, 2.55, '180905', a_p * .72)
  ribbon_pill(left, 'FANDATION', 2.85, .58, f, 1066, crimson, white, 'pill', dur=14.)
  line = dec4(f, 1094, 1105)
  if line > .01:
   card(left @ T(-1.08 * (1. - line), 0., .30) @ R(0., 0., 5.2), 2.42 * line, .052, '', '140f15')
  if b_p > .01:
   flat_pop_word(left @ T(0., -.68, .12), 'FOUNDATION', 2.95, .44, white, f, 1098, face='heavy', shadow=.85)

 cam()
 # Physical dark textured curtain sliding smoothly UP over the desk (exact DffBJweOo9e curtain wipe!)
 if e > .001:
  card(T(0., -9.9 + e * 9.9, 0.), 5.8, 9.9, 'tex_paper_dark.png', '4e4b52')
 redcast = max(redcast, .34 * peak(f, 1104, 1.8))

# =========================================================================
# S11 (1134..1253): TRUE DffBJweOo9e FIXED-3D-WORLD SCATTERED SERIF CAMERA FLY-BACK & ROLL!
# =========================================================================
def typeflight(f, fade_out=1.0):
 global smear, flash, blur
 t = sm(f, 1134, 1253)
 exit_u = sm(f, 1244, 1264)
 a_all = fade_out * (1. - exit_u)
 if a_all <= .005: return
 if fade_out >= .99:
  sky(f, 1. - t * 1.6)

 # PART A (f1134..1198): TRUE DffBJweOo9e 'But / the / Strangest / Part?' CAMERA FLY-BACK!
 # All 3 words live at FIXED staggered 3D world coordinates (x, y, z) — ONLY THE 3D CAMERA MOVES BACKWARD & UN-ROLLS!
 if f < 1202:
  u_cam = dec(f, 1134, 1190)
  u_out = sm(f, 1184, 1200)
  # Camera starts right in front of "Salah" (tilted -34 deg) and smoothly pulls back & un-rolls!
  eye_x = mix(-.42, .05, u_cam)
  eye_y = mix(1.05, -.08, u_cam)
  eye_z = mix(4.8, 10.6, u_cam) + 3.8 * u_out
  c_roll = mix(-32., -4.5, u_cam) + 14. * u_out
  cam((eye_x, eye_y, eye_z), (mix(-.45, 0., u_cam), mix(.95, -.05, u_cam), 0.), c_roll, 1.875)
  words_3d = [
   ('Salah',        -.72,  1.12,  1.95, 1.48, .56, 1134),
   ('ketik',         .92,  0.22,  0.55, 1.32, .56, 1147),
   ('menghentikan', -.18, -0.95, -0.85, 3.55, .64, 1161),
  ]
  for w_str, wx, wy, wz, ww, wh, wf in words_3d:
   if f < wf: continue
   wa = sm(f, wf, wf + 6) * (1. - u_out) * a_all
   # Soft white editorial halo behind each glowing serif word (DffBJweOo9e exact look!)
   wm = T(wx, wy, wz)
   glow(wm @ T(0., 0., -.06), ww * 1.45, wh * 2.2, 'e8ecf8', .18 * wa)
   text(wm, w_str, ww, wh, white, 'italic', wa, shadow=.42, kind_id=0)
  cam()

 # PART B (f1186..1262): Unified wide oblique 3D slam 'TRANSFER / 20 JUTA / DOLAR'!
 if f >= 1186:
  u = dec4(f, 1186, 1206)
  ex = sm(f, 1238, 1262)
  mo = T(0., .12 + 4.8 * ex, .25 - 3.6 * (1. - u) + 1.4 * ex) @ R(-6. * (1. - u), 10. * (1. - u), 5. * (1. - u) - 2. + 6. * ex) @ S(1.06 - .08 * sm(f, 1202, 1245))
  glow(mo, 6.2, 3.2, 'ff3c26', .20 * u * a_all)
  flat_pop_word(mo @ T(0., .68, 0.), 'TRANSFER', 3.05, .44, white,   f, 1186, face='oblique', shadow=.68)
  flat_pop_word(mo @ T(-.04, .02, .06), '20 JUTA', 4.15, .82, crimson, f, 1193, face='oblique', shadow=.76)
  flat_pop_word(mo @ T(-.06, -.64, .10), 'DOLAR',  2.75, .48, white,   f, 1200, face='oblique', shadow=.68)
  lenshit(f, mo, (-.80, .24, .08), 1216, size=.82 * a_all)

# =========================================================================
# S12 (1253..1385): ZERO MOON!! BANK VAULT CYBER-MATRIX + 5 INVESTIGATORS IN 3 STAGGERED 3D Z-ROWS!
# =========================================================================
def reveal(f, fade_out=1.0):
 global smear, flash, blur
 t = sm(f, 1253, 1385)
 exit_u = sm(f, 1378, 1396)
 a_all = fade_out * (1. - exit_u)
 if a_all <= .005: return
 if fade_out >= .99:
  sky(f, t * .6)

 # Smooth 3D cinema crane pull-back & low-angle hero tilt — creates MASSIVE real parallax across all 3 human Z-rows!
 crane = dec4(f, 1253, 1345)
 eye_x = key(f, 1248, -.55, 1300, .0, 1350, .38, 1396, .58)
 eye_y = key(f, 1248, .55, 1298, .12, 1350, -.32, 1396, -.48)
 eye_z = key(f, 1248, 7.1, 1300, 8.6, 1355, 9.6, 1396, 10.2)
 roll  = key(f, 1248, -3.5, 1300, 0.0, 1355, 1.8, 1396, 3.2)
 cam((eye_x, eye_y, eye_z), (0., .25 - .35 * crane, 0.), roll, 1.875)

 # LAYER 1 (f1248): 100% ORIGINAL BANK VAULT CYBER-MATRIX BACKDROP (Z = -4.2, ZERO MOON!!)
 a_bg = sm(f, 1248, 1266) * a_all
 card(T(0., 0.15, -4.2), 11.2, 19.5, '', 'ffffff', 30, a_bg)
 # Subtle rotating 3D steel vault security ring accent far in background (faint architectural rim, NOT a moon!)
 A['strength'].value = .65
 card(T(0., -0.55, -3.6) @ R(12., 0., f * .35), 7.8, 7.8, '', 'b89670', 26, .32 * a_bg)
 A['strength'].value = 0.
 # Warm golden rim backlight behind investigators' shoulders
 glow(T(0., -0.65, -3.2), 9.5, 6.8, 'ff9e3d', .32 * a_bg)

 # LAYER 2 (f1298+): DffBJweOo9e EXACT GLOWING RETRO ORANGE CARD EXPANDING CLEANLY ABOVE THEIR HEADS (Z = -2.2)!
 if f >= 1298:
  cm = T(0., 3.12, -2.2) @ R(0., 4. * (1. - sm(f, 1298, 1332)), 0.)
  retro_card_pop(
   cm,
   [
    ('JEJAK KE',  .64, 2.30, .35, '78181f', 8),
    ('LAZARUS',   .08, 3.80, .62, 'cf1510', 15),
    ('GROUP',    -.52, 3.00, .50, '78181f', 22),
   ],
   4.90, 2.45, f, 1298, card_col=amber, face='retro'
  )

 # LAYERS 3, 4, 5: ALL 5 INVESTIGATORS SEPARATED ACROSS 3 DISTINCT 3D Z-PLANES ENTERING 1-BY-1!!
 # Back Row (Outer Left & Outer Right, Z = -1.15) enters 3rd & fans outward with real Z-parallax!
 a_b, dxb, dyb, dzb, _, _, db = stage_enter(f, 1265, 20, z_from=-1.4, y_from=-2.4, dof_from=1.8)
 layer3d('inv_row3_back.png', -1.15, a_b * a_all, dxb, -1.62 + dyb, dzb, scale_mul=1.04, dof=0.85 + db, kind_id=11, aspect_w=5.65, aspect_h=7.06)

 # Mid Row (Woman in Blue Sari & Senior Man in Tan Suit, Z = -0.25) enters 2nd!
 a_m, dxm, dym, dzm, _, _, dm = stage_enter(f, 1259, 19, z_from=-0.9, y_from=-2.2, dof_from=1.5)
 layer3d('inv_row2_mid.png', -0.25, a_m * a_all, dxm, -1.62 + dym, dzm, scale_mul=1.02, dof=0.35 + dm, kind_id=11, aspect_w=5.65, aspect_h=7.06)

 # Front Hero (Central Lead Investigator with Glasses & Folder, Z = +0.65) rises FIRST, razor-sharp!
 a_l, dxl, dyl, dzl, _, _, dl = stage_enter(f, 1252, 18, z_from=0.8, y_from=-2.6, dof_from=1.6)
 layer3d('inv_row1_lead.png', 0.65, a_l * a_all, dxl, -1.62 + dyl, dzl, scale_mul=1.00, dof=dl, kind_id=11, aspect_w=5.65, aspect_h=7.06)

 # Soft bottom shadow grounding all 5 investigators cleanly
 card(T(0., -4.2, 1.0), 8.2, 3.6, '', '121015', 17, .52 * a_l * a_all)

 cam()
 dust(f, .95, .48 * a_all, .22 * t, -.65 * t)
 flare(-1.45, .42, .88, peak(f, 1290, 9) * .58 * a_all, 'ffe3c4', -14.)
 if f >= 1340:
  lenshit(f, T(0., 2.48, -2.2), (1.35, .10, .15), 1356, 'fff5b3', .72 * a_all)

# =========================================================================
# S13 (1385..1530): 4-LAYER WAR ROOM + 3D CURLED NEWSPAPER FLY-BY + RISING CURTAIN WIPE!
# =========================================================================
def press(f, fade_out=1.0):
 global smear, flash, blur, fall
 t = sm(f, 1385, 1530)
 q = sm(f, 1400, 1430)
 a_all = fade_out
 if a_all <= .005: return

 eye_x = key(f, 1380, .45, 1425, -.05, 1485, -.35, 1530, -.45)
 eye_y = key(f, 1380, .25, 1425, .02, 1485, -.18, 1530, -.25)
 eye_z = key(f, 1380, 7.6, 1420, 8.9, 1485, 9.2, 1530, 9.4)
 roll  = key(f, 1380, -4.5, 1422, 1.2, 1490, -2.2, 1530, -3.0)
 cam((eye_x, eye_y, eye_z), (0., -.08, 0.), roll, 1.875 * (1.06 + .08 * t))

 # 4 SEPARATED WAR ROOM LAYERS entering 1-by-1 then smoothly desaturating & racking into creamy bokeh!
 a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 1380, 14, z_from=-1.2, dof_from=1.6)
 layer3d('room_0_bg.png', -3.0, a1 * a_all, dx1, dy1, dz1, scale_mul=1.22, dof=1.1 + 2.6 * q + d1, bw=.92 * q, kind_id=10)

 a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, 1385, 15, z_from=-1.0, y_from=-1.0, dof_from=1.8)
 layer3d('room_1_analysts.png', -0.35, a2 * a_all, dx2, dy2, dz2, scale_mul=1.08, dof=2.8 * q + d2, bw=.92 * q)

 a3, dx3, dy3, dz3, _, _, d3 = stage_enter(f, 1389, 14, z_from=1.0, y_from=1.5, dof_from=1.6)
 vol_beam(T(0.02 + dx3, 1.35 + dy3, 0.95 + dz3), 5.2, 6.2, 'ffe6be', .18 * a3 * (1. - .6 * q) * a_all)
 layer3d('room_2_lamp.png', 1.15, a3 * a_all, dx3, 3.05 + dy3, dz3, scale_mul=.78, dof=0.45 + 2.4 * q + d3, bw=.85 * q, aspect_w=5.4, aspect_h=4.05)

 a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 1393, 15, z_from=1.4, y_from=-1.4, dof_from=2.0)
 layer3d('room_3_fg.png', 2.10, a4 * a_all, dx4, dy4, dz4, scale_mul=1.06, dof=1.6 + 2.2 * q + d4, bw=.92 * q)

 cam()
 dust(f, .58, .20 * a_all, .46 * t, -.16 * t)

 # 3D Curled 'The Financial Post' newspaper flying right -> center (yellow highlight sweeps!) -> left!
 if f > 1401:
  u = dec4(f, 1401, 1445)
  left = sm(f, 1498, 1524)
  wob = sin((f - 1408) * .203) * exp(-max(0., f - 1422) * .053)
  m = T(5.8 * (1. - u) + .14 - .22 * t - 5.9 * left,
        -1.95 * (1. - u) - .14 + .24 * t + 1.1 * left,
        .12 + .52 * t + .65 * left) @ R(-15. + 12. * u + 25. * left, 26. - 32. * u + 30. * left, 70. - 82. * u + 14. * t - 25. * left) @ S(.96 + .08 * t)
  shade(m, 4.05, 5.50, .74 * a_all)
  A['strength'].value = sm(f, 1456, 1484)
  curl = .115 + .13 * (1. - t) + 1.40 * (1. - sm(f, 1410, 1442)) + 1.45 * left
  draw(flex, m @ S(3.95, 5.30, 1.), 'fffdfa', 15, gazette(), a_all, (curl, .18 * wob, .22 + 1.4 * wob + .62 * left, 4))
  A['strength'].value = 0.
  if f > 1462:
   lenshit(f, m, (-1.62 + 3.25 * sm(f, 1456, 1484), 1.84, .06), 1478, size=.72 * a_all)
 fall = 1.02

# =========================================================================
# S14 (1514..1650): RISING BLACK CURTAIN -> O-DOT PORTAL -> 3-LAYER VINTAGE CRT PULL-BACK + TYPING PILL!
# =========================================================================
def endcard(f, fade_out=1.0):
 global blur, smear, flash, iris, fall
 # PART A (f1514..1564): Heavy dark textured curtain physically sliding UP directly over the live War Room!
 if f < 1564:
  rise = dec4(f, 1514, 1532)
  cy = -9.9 + 9.9 * rise
  # Draw dark textured curtain (covers entire frame once rise == 1)
  card(T(0., cy, .45), 5.9, 10.2, 'tex_paper_dark.png', '48464c')
  if rise > .45:
   dust(f, .35, .28 * rise)
  # Chunky flat textured DffBJweOo9e 'SOME / EDITORS / REWATCH THIS.' word-by-word pop (FRAHV.TTF — ZERO 3D extrusion!)
  m = T(0., cy + .12, .55) @ S(1.06 - .08 * dec(f, 1524, 1554))
  flat_pop_word(m @ T(0.,  .78, 0.), 'BERAPA', 3.45, .74, white, f, 1522, face='heavy', shadow=.55)
  flat_pop_word(m @ T(0.,  .02, 0.), 'YANG',   2.65, .64, white, f, 1530, face='heavy', shadow=.55)
  flat_pop_word(m @ T(0., -.72, 0.), 'LOLOS?', 3.55, .76, white, f, 1537, face='heavy', shadow=.55)
  # Blue circular portal dot expanding smoothly from center of 'O'!
  iris = .64 * sm(f, 1550, 1564)
  return

 # PART B (f1564..1650): 3-LAYER SEPARATED 3D VINTAGE PC PULL-BACK OUT OF THE BLUE CRT GLASS!
 p = dec4(f, 1564, 1596)
 t = sm(f, 1564, 1650)
 # Camera starts tight inside glowing blue CRT screen (Z = 3.2) and smoothly pulls BACK to full vintage desk (Z = 9.0)!
 eye_z = key(f, 1564, 3.4, 1574, 5.8, 1592, 8.2, 1620, 8.85, 1650, 9.25)
 eye_y = key(f, 1564, .32, 1592, .12, 1650, .02)
 cam((0., eye_y, eye_z), (0., .10, 0.), 0., 1.875)

 # LAYER 1: Clean Dark Textured Studio Wall & Wooden Desk Backdrop (Z = -2.8)
 layer3d('crt_0_bg.png', -2.8, 1.0, scale_mul=1.18, dof=1.6, kind_id=10)

 # LAYER 2: Isolated Vintage Beige CRT Monitor & Desktop CPU Chassis (Z = -0.25)
 layer3d('crt_1_monitor.png', -0.25, 1.0, scale_mul=1.08, dof=0.0)

 # Glowing curved blue CRT screen glass locked pixel-exact to crt_1_monitor (Z = -0.18)!
 m_crt = T(0., .22, -0.18)
 card(m_crt, 2.42, 1.78, '', 'ffffff', 16, bend=(-.018, -.018, .0))
 glow(m_crt, 3.70, 2.52, '2a61fd', .18)

 # Crisp flat textured DffBJweOo9e 'OTHERS / OPEN THE' word-by-word pop inside the blue CRT screen!
 flat_pop_word(m_crt @ T(0.,  .36, .04), '81 JUTA', 1.78, .32, 'fffdf8', f, 1572, face='heavy', shadow=.35)
 flat_pop_word(m_crt @ T(0.,  .00, .04), 'DOLAR',   1.48, .30, 'fffdf8', f, 1586, face='heavy', shadow=.35)
 flat_pop_word(m_crt @ T(0., -.36, .04), 'LOLOS',   1.52, .31, 'fffdf8', f, 1600, face='heavy', shadow=.35)

 # LAYER 3 (f1570+): Isolated Foreground Vintage Beige Keyboard & Wooden Desk (Z = +1.45, glides UP in huge 3D parallax!)
 akb, dxk, dyk, dzk, _, _, dkb = stage_enter(f, 1570, 24, z_from=1.2, y_from=-1.1, dof_from=1.8)
 layer3d('crt_2_keyboard.png', 1.45, akb, dxk, dyk, dzk, scale_mul=1.06, dof=0.45 + dkb)

 # LAYER 4 (f1594+): DffBJweOo9e EXACT NEON-GREEN SEARCH PILL TYPING 'ixtaworks|' WITH BLINKING CURSOR!
 if f >= 1594:
  mt = T(0., 2.02, .05)
  typing_pill(mt, 'ixtaworks', 2.95, .64, f, 1594, 1604, col=neon, tc='111612')

 cam()
 dust(f, .40, .14, .30 * t, 0.)
 fall = .82
