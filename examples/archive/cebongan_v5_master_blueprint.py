# TRAGEDI LAPAS CEBONGAN YOGYAKARTA (V5 — DEFINITIVE HYBRID MASTER)
# FIXES ALL 5 USER CRITIQUES + FUSES ALL 8 INSTAGRAM REFERENCES & APPROVED R6 CRAFT:
#   1. R6-Exact Floating Curved Paper Physics (deform.w == 4 sinusoidal wind-flex + damped spring wobble +
#      UV-locked Multiply yellow highlights + lens flare glint) on BOTH Transfer Order (S04B) & Newspaper (S09)!
#   2. Real-Face Archival Priority Law: REAL 2013 Lapas Cebongan / Mahmil II-11 archival faces & locations
#      (Dicky Ambon, Adrianus/Dedi, Hugo's Cafe CCTV, Lapas Cebongan iron cell gate & officer, Koptu Kodik,
#      Serda Sugeng, Serda Ucok in red beret) separated into 4-layer panoramic 3D RGBA planes — ZERO silhouettes!
#   3. Zero Hard Layer Edge Cuts: Wide north-padded Esri satellite map (v5_map_wide.png, Kartasura at y=1012/2400)
#      + soft procedural UV edge-feather shader (kind=40) + generous scale_mul >= 1.28 on all 3D BG planes!
#   4. Silky 30fps + 4x Motion-Blurred 3D Cameras & 10/10 Velocity-Continuous Transitions (dual-scene overlaps,
#      curved circular arc wipes kind=41, aerodynamic paper swoops, OOF roll-tilt, curved torn-paper dissolve)
#      paired with 16fps stepped tactile print accents (q16 red pen ovals, crinkled puffs, waveform, grain)
#      and global 45-deg 2.67px halftone dot-screen + +/-1.7px chromatic fringe!
#   5. Clean Non-Overlapping 2x2 Real-Face Dossier Grid (zero clipping, zero translucent ghost bleed!).

import math

sections = [
 (86,   's01_tugu_open_3d'),     # 0.00-2.87s  4-Layer 3D Tugu Jogja Night + f12-14 Solarize Strobe + Blur-Scramble + Ribbon Pill
 (162,  's02_creased_15m'),      # 2.87-5.40s  Curved Arc Wipe -> Creased Paper + f92-95 Neg/Cyan Strobe + 16fps Red Pen Oval ("15 Menit.")
 (324,  's03_club_crowd_3d'),    # 5.40-10.80s 4-Layer 3D Hugo's Cafe Crowd + Hanging Lamp -> REAL 2013 Hugo's CCTV Polaroid + Red Oval!
 (468,  's04_real_dossiers_3d'), # 10.80-15.60s 4-Layer Panoramic REAL Dicky Ambon & Dedi -> 2x2 Real-Face Dossiers -> R6 deform.w=4 Transfer Order!
 (612,  's05_map_gate_3d'),      # 15.60-20.40s Wide Feathered 3D Political Map (kind=40, ZERO edge cut!) -> 4-Layer Panoramic REAL Lapas Cebongan Gate!
 (896,  's06_raid_xray_3d'),     # 20.40-29.87s 5-Layer 3D Prison Corridor + Real 3D NVG Soldier -> Floating 3D X-Ray SEL A5 + Real-Face Cones!
 (994,  's07_cassette_tape'),    # 29.87-33.13s Curved Arc Cotton Paper Sweep + 3D Overhead Microcassette + 16fps Live Waveform + Red Typewriter!
 (1048, 's08_scratched_serif'),  # 33.13-34.93s Velocity-Matched OOF Roll-Tilt -> 16mm Dark Film + Silky 3D Scattered Serif Fly-Back!
 (1142, 's09_newspaper_tear'),   # 34.93-38.07s White Flash + R6 deform.w=4 Curved Floating Newspaper (Real 2013 Photo!) -> Curved Torn-Paper Dissolve!
 (1346, 's10_mahmil_verdict_3d'),# 38.07-44.87s 5-Layer Panoramic REAL Mahmil II-11 Defendants (Kodik/Sugeng/Ucok) + 3D Gavel + 12-Node X-Ray Matrix!
 (1470, 's11_finale_bars_3d'),   # 44.87-49.00s 3D Overlap + Neg/Cyan Strobe -> 5-Layer Monochrome Tugu Jogja + Sweeping 3D Iron Bars + ixtaworks!
]

# 8 Dual-Scene Overlapping 3D Layered & Curved-Arc Transitions (14-22f silky velocity hand-offs!)
# (S09 -> S10 renders live 3D Mahmil directly underneath the tearing curved newspaper inside S09 for exact tear Z-order!)
overlaps = [
 ('s01_tugu_open_3d',      's02_creased_15m',       72,   92),
 ('s02_creased_15m',       's03_club_crowd_3d',    150,  170),
 ('s03_club_crowd_3d',     's04_real_dossiers_3d', 310,  330),
 ('s04_real_dossiers_3d',  's05_map_gate_3d',      454,  476),
 ('s05_map_gate_3d',       's06_raid_xray_3d',     598,  620),
 ('s06_raid_xray_3d',      's07_cassette_tape',    882,  904),
 ('s07_cassette_tape',     's08_scratched_serif',  980, 1000),
 ('s08_scratched_serif',   's09_newspaper_tear',  1042, 1054),
 ('s10_mahmil_verdict_3d', 's11_finale_bars_3d',  1334, 1354),
]

# 4x GPU Sub-Frame Motion Blur across EVERY transition, camera whip, and R6 curved floating paper swoop!
fast_windows = [
 (68, 98),     # T01 Curved Arc Wipe
 (146, 176),   # T02 Zoom-Through into Hugo's Cafe
 (230, 256),   # Polaroid 3D fly-in
 (306, 338),   # T03 3D Overlap into Real Victims & Dossiers
 (388, 434),   # T04 R6 deform.w=4 Floating Transfer Order swoop
 (450, 482),   # T05 Paper Lift-off into Wide Feathered Map
 (534, 566),   # T06 Map Dive into Real Lapas Gate
 (594, 628),   # T07 Gate Pass-Through into Prison Corridor
 (752, 782),   # X-Ray Sel A5 3D reveal
 (878, 922),   # T08 Curved Arc Paper Sweep + Cassette swoop
 (976, 1008),  # T09 OOF Roll-Tilt into Scattered Serif
 (1038, 1090), # T10 White Flash + R6 deform.w=4 Floating Newspaper swoop
 (1110, 1152), # T11 Curved Torn-Paper Dissolve into Real Mahmil Defendants
 (1330, 1364), # T12 Overlap + Strobe into Finale Bars
]


def q16(f):
    """Exact DhXxC38INW1 16.00 FPS stepped cadence for tactile print accents (ovals, puffs, waveform, typewriter)."""
    k = int(round(f))
    return (int((k * 16) // 30) * 30.0) / 16.0


def blur_scramble_title(m, line_str, w_total, h_char, col, f, start_f, dur=20., face='heavy', alpha=1.0):
    """Exact DhXxC38INW1 T01 per-character random-order blur-cloud reveal (silky 30fps settling!)."""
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
    """Yellow #F4EB18 rough marker block wiping L->R behind crisp bold label."""
    if f < start_f or alpha <= .005: return
    u = dec4(f, start_f, start_f + dur)
    A['strength'].value = u
    card(m, w, h, '', 'f4eb18', 35, 0.98 * alpha)
    A['strength'].value = 0.
    if u > 0.24:
        tu = sm(u, 0.24, 0.92)
        text(m @ T(0., .01, .03), label, w * 0.84, h * 0.66, text_col, 'heavy', tu * alpha, shadow=0, kind_id=0)


def leader_callout(p_dot, p_elbow, p_end, label, col_hex, f, start_f, alpha=1.0):
    """X-Ray angled thin leader line + glowing colored label."""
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


# Exact map coordinates calibrated to assets/v5_map_wide.png (3200x2400 -> 20.0 x 15.0 world plane!)
# Kartasura = [2059, 1012] (>1,000px terrain ABOVE it -> ZERO top edge cut!), Lapas Cebongan = [1070, 1367]
MAP_W, MAP_H = 20.0, 15.0
def _map_pt(t):
    p0 = np.array([(2059./3200. - 0.5) * MAP_W, (0.5 - 1012./2400.) * MAP_H, 0.05])
    p1 = np.array([(1565./3200. - 0.5) * MAP_W, (0.5 - 1255./2400.) * MAP_H, 0.05])
    p2 = np.array([(1070./3200. - 0.5) * MAP_W, (0.5 - 1367./2400.) * MAP_H, 0.05])
    u = 1.0 - t
    return u * u * p0 + 2.0 * u * t * p1 + t * t * p2

def _make_map_ribbon():
    def fn(u, v):
        pts = np.array([_map_pt(float(tt)) for tt in u.flat]).reshape((*u.shape, 3))
        tang = np.array([_map_pt(min(1., float(tt)+.01)) - _map_pt(max(0., float(tt)-.01)) for tt in u.flat]).reshape((*u.shape, 3))
        perp = np.stack([-tang[:,:,1], tang[:,:,0], np.zeros_like(tang[:,:,2])], axis=-1)
        nrm = np.maximum(1e-6, np.linalg.norm(perp, axis=-1, keepdims=True))
        pts = pts + (perp / nrm) * ((v - 0.5)[:, :, None] * 0.16)
        return pts[:,:,0], pts[:,:,1], pts[:,:,2]
    return grid(140, 3, fn)

v5_route = _make_map_ribbon()


# Shared continuous 5-layer panoramic REAL 2013 Mahmil II-11 Defendants stage (seamless S09 tear -> S10 orbit!)
def _draw_mahmil_3d(f, alpha_all, desat_extra=0.0):
    t = sm(f, 1114, 1346)
    desat = max(desat_extra, 0.45 * sm(f, 1192, 1228))
    # Silky 30fps panoramic camera sweeping smoothly across ALL THREE REAL DEFENDANTS:
    # Left (Koptu Kodik) -> Center (Serda Sugeng) -> Right (Serda Ucok)!
    eye_x = key(f, 1114, -1.65, 1190, -0.35, 1275, 1.35, 1354, 1.85)
    eye_y = key(f, 1114,  0.22, 1220,  0.04, 1354, -0.14)
    eye_z = key(f, 1114,  9.20, 1220,  8.35, 1354,  7.75)
    roll  = key(f, 1114, -2.4,  1230,  0.6,  1354,  2.2)
    cam((eye_x, eye_y, eye_z), (eye_x * 0.72, 0.02, 0.), roll, 1.875 * (1.03 + .06 * t))

    # Panoramic aspect_w = 18.24, aspect_h = 9.60 (fills 100% height + huge horizontal pan margin, ZERO edge cuts!)
    pw, ph = 18.24, 9.60
    # LAYER 1: Inpainted Dark Courtroom Wood Wall BG (Z = -3.4)
    layer3d('rdefw_0_bg.png', -3.4, alpha_all, scale_mul=1.28, dof=1.4 + 1.0 * desat, bw=0.25 + 0.55 * desat,
            tint='c8c2ba', kind_id=40, aspect_w=pw, aspect_h=ph)
    # LAYER 2: ALL 3 REAL DEFENDANTS (Kodik, Sugeng, Ucok in Kopassus Green + Red Berets!) (Z = +0.25, HERO SHARP!)
    layer3d('rdefw_1_layer.png', 0.25, alpha_all, scale_mul=1.08, dof=0.10 + 0.95 * desat, bw=0.12 + 0.52 * desat,
            aspect_w=pw, aspect_h=ph)
    # LAYER 3: Mid-Foreground Shoulders & Red Beret Edges (Z = +1.15)
    layer3d('rdefw_2_layer.png', 1.15, alpha_all * 0.95, scale_mul=1.08, dof=0.95 + 0.75 * desat, bw=0.20 + 0.50 * desat,
            aspect_w=pw, aspect_h=ph)
    # LAYER 4: Overhead Studio Pendant Lamp + Warm Volumetric Cone (Z = +1.25)
    vol_beam(T(eye_x * 0.65, 1.35, 1.15), 5.2, 5.8, 'ffe4bc', .16 * alpha_all)
    card(T(eye_x * 0.65, 3.72, 1.25), 2.0, 1.4, 'lamp_cut.png', 'ffffff', 23, alpha_all)
    # LAYER 5: Foreground Courtroom Heads Bokeh (Z = +2.05) + Rising 3D Mahogany Judge's Gavel!
    layer3d('rdefw_3_layer.png', 2.05, alpha_all * 0.85, scale_mul=1.10, dof=1.8 + 0.5 * desat, bw=0.30 + 0.45 * desat,
            aspect_w=pw, aspect_h=ph)
    if f >= 1144:
        gu = dec4(f, 1144, 1168)
        layer3d('gavel_2_layer.png', 1.95, sm(gu, 0., .38) * alpha_all * 0.90,
                dx=eye_x * 0.85 + 0.18, dy=-3.42 - 1.5 * (1. - gu), scale_mul=0.56, dof=0.95 + 0.65 * desat)


# =========================================================================
# S01 (0..86): 4-LAYER 3D MONUMEN TUGU YOGYAKARTA NIGHT DIORAMA + SOLARIZE STROBE + BLUR-SCRAMBLE!
# =========================================================================
def s01_tugu_open_3d(f, fade_out=1.0):
    global iris, smear
    k = int(round(f))
    t = sm(f, 0, 86)
    whip_out = sm(f, 70, 88)

    # Silky 30fps 6-DOF 3D camera orbiting & dollying smoothly past 4 separated Tugu Yogyakarta Z-planes!
    eye_x = key(f, 0, -.58, 42, -.04, 88, .54)
    eye_y = key(f, 0, .38,  42, .04,  88, -.20)
    eye_z = key(f, 0, 9.6,  44, 8.3,  88, 6.7)
    roll  = key(f, 0, -4.0, 42, 0.5,  88, 3.8)
    cam((eye_x, eye_y, eye_z), (0., .06, 0.), roll, 1.875 * (1.03 + .13 * t))

    # 4 SEPARATED RGBA 3D LAYERS ENTERING 1-BY-1 (generous scale_mul >= 1.30 on BG -> ZERO edge cuts!)
    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, -6, 14, z_from=-1.2, y_from=.25, dof_from=1.4)
    layer3d('jogja_0_bg.png', -3.6, a1 * fade_out, dx1, dy1, dz1, scale_mul=1.32, dof=1.0 + d1, kind_id=10)

    a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, -1, 14, z_from=-1.0, y_from=-0.95, dof_from=1.6)
    layer3d('jogja_1_mid.png', -1.5, a2 * fade_out, dx2, dy2, dz2, scale_mul=1.18, dof=0.50 + d2)

    a3, dx3, dy3, dz3, rx3, _, d3 = stage_enter(f, 4, 15, z_from=-1.2, y_from=-1.35, rx_from=-7., dof_from=1.9)
    layer3d('jogja_2_hero.png', 0.30, a3 * fade_out, dx3, dy3, dz3, rx=rx3, scale_mul=1.10, dof=d3)

    a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 10, 16, z_from=1.4, y_from=-1.55, dof_from=2.1)
    layer3d('jogja_3_fg.png', 2.15, a4 * fade_out, dx4, dy4, dz4, scale_mul=1.12, dof=1.6 + d4)

    cam()
    dust(f, .42, .22 * fade_out, .14 * t, -.18 * t)

    tm = T(0., 2.26 + 1.15 * whip_out, .30)
    a_txt = (1. - whip_out) * fade_out
    soft(tm, 5.8, 1.85, '0a0c10', 0.68 * a_txt)
    blur_scramble_title(tm @ T(0., .28, 0.), '23 MARET 2013', 3.95, .48, white, f, 5, dur=22., face='heavy', alpha=a_txt)
    blur_scramble_title(tm @ T(0., -.24, 0.), 'SLEMAN · YOGYAKARTA', 3.35, .24, 'f4eb18', f, 11, dur=18., face='heavy', alpha=a_txt)
    if f >= 32:
        ribbon_pill(T(0., 1.46 + 1.15 * whip_out, .35), '00.15 WIB', 2.45, .52, f, 32, crimson, white, 'pill', dur=12.)

    # Exact DhXxC38INW1 f12-13 Solarize + f14 Blood-Red Strobe Accent!
    if k in (12, 13):
        iris = -1.0
    elif k == 14:
        iris = -2.0


# =========================================================================
# S02 (86..162): CURVED CIRCULAR ARC PAPER WIPE (kind=41) -> CREASED PAPER + NEG/CYAN STROBE + 16FPS RED OVAL!
# =========================================================================
def s02_creased_15m(f, fade_out=1.0):
    global iris, blur
    k = int(round(f))
    f16 = q16(f)
    t = sm(f, 86, 162)
    wipe_u = ease(f, 72, 92)      # Curved circular paper arc rises smoothly over Tugu (Dg2JFOSIKPd style!)
    push_out = ease(f, 150, 170)  # Velocity-continuous zoom-through into Hugo's Cafe!

    cam((mix(-.18, .22, t), mix(.12, -.14, t), mix(9.2, 7.5, t) - 2.6 * push_out),
        (0., 0., 0.), mix(-2.2, 1.8, t) + 5.0 * push_out, 1.875)

    # Curved circular bottom-to-top arc wipe during overlap (f72..92), full creased paper after!
    if f < 93:
        A['strength'].value = mix(-0.05, 1.30, wipe_u)
        card(T(0., 0., -0.5), 8.2, 14.6, 'v3_paper_creased.png', 'ffffff', 41, fade_out)
        A['strength'].value = 0.
    else:
        card(T(0., 0., -0.5), 8.2, 14.6, 'v3_paper_creased.png', 'ffffff', 10, fade_out * (1. - push_out * 0.92))

    if f >= 96:
        tu = dec4(f, 96, 110)
        a_t = sm(tu, 0., .35) * fade_out * (1. - push_out)
        tm = T(0., .06, .15 + 1.4 * push_out) @ S((0.76 + 0.24 * tu) * (1.0 + 0.55 * push_out))
        text(tm, '15 Menit.', 2.68, .64, '2a2e2c', 'heavy', a_t, shadow=0, kind_id=24)
        # 16fps stepped tactile red pen oval around "15 Menit."!
        ou = dec(f16, 102, 122)
        A['strength'].value = ou
        card(tm @ T(0., -.02, .04), 3.48, 1.40, '', 'cc1422', 36, fade_out * (1. - push_out))
        A['strength'].value = 0.
        if f >= 118:
            text(tm @ T(0., -.92, .04), 'PINTU BESI LAPAS CEBONGAN DITEMBUS', 3.75, .17, '424644', 'mono',
                 sm(f, 118, 130) * fade_out * (1. - push_out), shadow=0, kind_id=0)

    if k in (92, 93):
        iris = -3.0
    elif k in (94, 95):
        iris = -4.0
    blur = max(blur, 0.0045 * push_out * (1. - push_out) * 4.0)


# =========================================================================
# S03 (162..324): 4-LAYER 3D HUGO'S CAFE REAL CROWD + HANGING LAMP -> REAL 2013 HUGO'S CCTV POLAROID!
# =========================================================================
def s03_club_crowd_3d(f, fade_out=1.0):
    f16 = q16(f)
    t = sm(f, 162, 324)
    a_in = sm(f, 152, 168)
    a_out = 1. - sm(f, 310, 328)
    a_all = fade_out * a_in * a_out
    if a_all <= .005: return

    # Silky 30fps 6-DOF 3D camera orbiting into Hugo's Cafe crowd!
    eye_x = key(f, 150, -.75, 238, -.04, 330, .68)
    eye_y = key(f, 150, .42,  238, -.02, 330, -.30)
    eye_z = key(f, 150, 10.2, 238,  8.2, 330,  7.0)
    roll  = key(f, 150, -4.5, 238,  0.8, 330, -3.2)
    cam((eye_x, eye_y, eye_z), (0., -.08, 0.), roll, 1.875 * (1.04 + .10 * t))

    rack_bg = 1.95 * sm(f, 232, 256)
    bw_bg   = 0.65 * sm(f, 232, 256)

    # LAYER 1: Glowing Back Bar & Bottles (Z = -3.2, generous scale_mul=1.30 -> ZERO edge cut!)
    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 152, 14, z_from=-1.2, dof_from=1.6)
    layer3d('club_0_bg.png', -3.2, a1 * a_all, dx1, dy1, dz1, scale_mul=1.30, dof=0.85 + rack_bg + d1, bw=bw_bg, kind_id=10)

    # LAYER 2: REAL HUMAN NIGHTCLUB CROWD + CHANDELIER (Z = +0.25, HERO SHARP!)
    a2, dx2, dy2, dz2, rx2, _, d2 = stage_enter(f, 158, 15, z_from=-1.0, y_from=-1.05, rx_from=-7., dof_from=2.0)
    layer3d('club_1_layer.png', 0.25, a2 * a_all, dx2, dy2, dz2, rx=rx2, scale_mul=1.10, dof=rack_bg * .6 + d2, bw=bw_bg * .7)

    # LAYER 3: Overhead 3D Hanging Pendant Lamp + Volumetric Cone (Z = +1.05)
    a3, dx3, dy3, dz3, _, _, d3 = stage_enter(f, 163, 15, z_from=0.8, y_from=1.7, dof_from=1.6)
    vol_beam(T(dx3, 1.05 + dy3, 0.95 + dz3), 4.2, 5.2, 'ff9878', .20 * a3 * a_all)
    card(T(dx3, 3.55 + dy3, 1.10 + dz3), 2.1, 1.45, 'lamp_cut.png', 'ffffff', 23, a3 * a_all)

    # LAYER 4: Extreme Foreground Bokeh (Z = +2.15)
    a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 168, 16, z_from=1.4, y_from=-1.4, dof_from=2.1)
    layer3d('club_2_layer.png', 2.15, a4 * a_all, dx4, dy4, dz4, scale_mul=1.12, dof=1.6 + d4)

    cam()
    dust(f, .45, .24 * a_all, -.12 * t, .22 * t)

    # PART A (f168..244): Reference glossy ribbon pill '19 Maret 2013' + "Hugo's Cafe, Yogyakarta"
    if 168 <= f < 246:
        out_p = sm(f, 228, 246)
        mp = T(0., 2.48 + 2.0 * out_p, .28)
        ribbon_pill(mp, '19 Maret 2013', 3.25, .62, f, 168, crimson, white, 'pill', dur=14.)
        if f >= 184:
            text(mp @ T(0., -.58, .05), "Hugo's Cafe, Yogyakarta", 2.95, .34, white, 'italic',
                 dec(f, 184, 198) * (1. - out_p) * a_all, .65)

    # PART B (f234..324): REAL 2013 HUGO'S CAFE CCTV POLAROID (v5_polaroid_hugos_real.png!) + Red Pen Oval!
    if f >= 234:
        pu = dec4(f, 234, 252)
        ex = ease(f, 308, 326)
        pm = T(-4.2 * ex, 0.36 + 1.45 * (1. - pu) + 0.5 * ex, .32 + 1.5 * (1. - pu)) @ R(20. * (1. - pu), -15. * (1. - pu) + 18. * ex, -3.2 - 12. * ex)
        shade(pm, 3.35, 4.00, .66 * pu * a_all)
        card(pm, 3.20, 3.85, 'v5_polaroid_hugos_real.png', 'ffffff', 23, sm(pu, 0., .35) * a_all)
        yellow_tag_wipe(T(0., -1.86, .40), 'PRAJURIT KOPASSUS TEWAS', 3.85, .44, f, 250, dur=13., alpha=a_all)
        if f >= 268:
            nu = dec4(f, 268, 280)
            nm = T(0., -2.48, .42)
            soft(nm, 4.4, 1.0, '0d0c0e', .68 * nu * a_all)
            text(nm, 'Serka Heru Santoso', 3.15, .40, white, 'italic', nu * a_all, shadow=.5, kind_id=24)
            # 16fps hand-drawn red pen oval
            A['strength'].value = dec(f16, 274, 294)
            card(nm @ T(0., 0., .04), 3.72, 1.02, '', 'ee1c2a', 36, a_all)
            A['strength'].value = 0.


# =========================================================================
# S04 (324..468): 4-LAYER PANORAMIC REAL VICTIMS (Dicky Ambon & Dedi) -> 2x2 REAL-FACE DOSSIERS -> R6 CURVED TRANSFER ORDER!
# =========================================================================
def s04_real_dossiers_3d(f, fade_out=1.0):
    a_in = sm(f, 310, 326)
    a_out = 1. - sm(f, 456, 474)
    a_base = fade_out * a_in
    if a_base <= .005: return

    # Continuous silky 30fps panoramic 3D diorama of REAL Dicky Ambon & Adrianus/Dedi (rdickyw_*)
    # Racks cleanly into dark bokeh as 2x2 Real-Face Dossiers & R6 deform.w=4 Transfer Order float forward!
    rack_d = 2.1 * sm(f, 330, 348) + 0.8 * sm(f, 392, 412)
    bw_d   = 0.55 * sm(f, 330, 348) + 0.30 * sm(f, 392, 412)
    eye_x = key(f, 310, -1.25, 385, 0.15, 474, 1.15)
    eye_y = key(f, 310,  0.22, 390, 0.0,  474, -0.18)
    eye_z = key(f, 310,  9.4,  390, 8.6,  474,  8.1)
    cam((eye_x, eye_y, eye_z), (eye_x * 0.65, 0., 0.), mix(-2.8, 2.2, sm(f, 310, 474)), 1.875)

    pw, ph = 17.10, 9.60
    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 310, 14, z_from=-1.2, dof_from=1.6)
    layer3d('rdickyw_0_bg.png', -3.4, a1 * a_base * a_out, dx1, dy1, dz1, scale_mul=1.28, dof=1.4 + rack_d + d1, bw=bw_d, kind_id=40, aspect_w=pw, aspect_h=ph)
    a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, 315, 15, z_from=-0.9, y_from=-0.9, dof_from=1.8)
    layer3d('rdickyw_1_layer.png', -0.6, a2 * a_base * a_out, dx2, dy2, dz2, scale_mul=1.10, dof=0.3 + rack_d + d2, bw=bw_d * 0.85, aspect_w=pw, aspect_h=ph)
    a3, dx3, dy3, dz3, _, _, d3 = stage_enter(f, 320, 15, z_from=0.7, y_from=-1.1, dof_from=2.0)
    layer3d('rdickyw_2_layer.png', 0.45, a3 * a_base * a_out, dx3, dy3, dz3, scale_mul=1.08, dof=rack_d * 0.8 + d3, bw=bw_d * 0.75, aspect_w=pw, aspect_h=ph)
    a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 324, 15, z_from=1.2, y_from=-1.2, dof_from=2.2)
    layer3d('rdickyw_3_layer.png', 1.65, a4 * a_base * a_out, dx4, dy4, dz4, scale_mul=1.08, dof=1.2 + rack_d * 0.6 + d4, bw=bw_d * 0.75, aspect_w=pw, aspect_h=ph)

    cam()
    # Soft editorial darkening vignette over the defocused real victims so cards & floating paper pop cleanly!
    soft(T(0., 0., 0.05), 8.0, 14.0, '100e10', (0.34 + 0.30 * sm(f, 330, 348)) * a_base * a_out)

    # PART A (f328..406): CLEAN 2x2 NON-OVERLAPPING REAL-FACE DOSSIERS (ZERO CLIPPING, ZERO GHOST BLEED!)
    if f < 408:
        ex_a = ease(f, 388, 406)
        a_grid = a_base * (1. - ex_a)
        # Subtle dark felt backdrop framing the 2x2 grid cleanly
        if a_grid > 0.01:
            # 2x2 NON-OVERLAPPING GALLERY: crisp 100% opaque cards (sm over 3f only — ZERO translucent overlap!)
            cards_spec = [
                ('v5_dossier_01.png', -1.08,  0.58, -3.2, 330),
                ('v5_dossier_02.png',  1.08,  0.54,  2.8, 335),
                ('v5_dossier_03.png', -1.05, -1.56,  2.4, 340),
                ('v5_dossier_04.png',  1.05, -1.60, -2.8, 345),
            ]
            for idx, (fn, cx, cy, rz, sf) in enumerate(cards_spec):
                if f < sf: continue
                du = dec4(f, sf, sf + 11)
                dm = T(cx - 3.6 * ex_a, cy - 1.15 * (1. - du), .12 + idx * .02) @ R(14. * (1. - du), -12. * (1. - du) + 18. * ex_a, rz - 8. * ex_a)
                ca = sm(f, sf, sf + 3.0) * a_grid
                shade(dm, 1.88, 2.26, .62 * du * ca)
                card(dm, 1.82, 2.18, fn, 'ffffff', 23, ca)

            # Safe-frame header cleanly ABOVE top dossier row (y=2.56 & 2.08 vs top of card y=1.67 -> ZERO overlap or clipping!)
            hd_m = T(-3.2 * ex_a, 0., .28)
            flat_pop_word(hd_m @ T(0., 2.58, 0.), '4 TERSANGKA',         3.45, .48, white,    f, 330, face='heavy', shadow=.55)
            flat_pop_word(hd_m @ T(0., 2.06, 0.), 'DITANGKAP POLDA DIY', 3.55, .30, 'f4eb18', f, 338, face='heavy', shadow=.55)

    # PART B (f392..474): R6-EXACT deform.w == 4 FLOATING CURVED WIND-FLEXING TRANSFER ORDER + UV-LOCKED YELLOW HIGHLIGHT!
    if f >= 392:
        u = dec4(f, 392, 424)
        lift = ease(f, 454, 474)
        tp = sm(f, 392, 474)
        wob = sin((f - 398) * .203) * exp(-max(0., f - 412) * .053)
        mp = (T(5.6 * (1. - u) + .08 - .16 * tp - 5.2 * lift,
                -1.85 * (1. - u) - .18 + .20 * tp + 2.0 * lift,
                .24 + .36 * tp + .75 * lift)
              @ R(-14. + 11. * u + 22. * lift, 24. - 29. * u + 28. * lift, 62. - 68. * u + 8. * tp - 22. * lift)
              @ S(.94 + .06 * tp))
        pa = sm(u, 0., .22) * (1. - 0.90 * lift) * fade_out
        shade(mp, 3.85, 5.25, .68 * sm(u, 0., .45) * pa)
        # Built-in kind=14 2-line Multiply yellow highlight curves 100% locked to the deform.w=4 mesh!
        A['strength'].value = max(0., min(2.0, (f - 418) / 11.0))
        curl = .22 + .14 * (1. - tp) + 1.38 * (1. - sm(f, 400, 428)) + 1.40 * lift
        draw(flex, mp @ S(3.68, 5.02, 1.), 'fffdfa', 14, 'doc_transfer_cebongan.png', pa,
             (curl, .22 * wob, .26 + 1.35 * wob + .55 * lift, 4))
        A['strength'].value = 0.
        if f >= 420 and lift < 0.5:
            lenshit(f, mp, (-1.2 + 2.4 * sm(f, 418, 434), 0.58, .06), 427, size=.58 * pa)
        yellow_tag_wipe(T(0., 2.74 + 1.5 * lift, .42), '22 MARET 2013  //  SEL A5', 3.95, .48, f, 404, dur=13., alpha=(1. - lift) * fade_out)


# =========================================================================
# S05 (468..612): WIDE NORTH-PADDED EDGE-FEATHERED 3D MAP (kind=40, ZERO EDGE CUT!) -> 4-LAYER REAL LAPAS CEBONGAN GATE!
# =========================================================================
def s05_map_gate_3d(f, fade_out=1.0):
    f16 = q16(f)
    a_in = sm(f, 456, 474)
    a_out = 1. - sm(f, 598, 618)
    a_all = fade_out * a_in * a_out
    if a_all <= .005: return

    # PART A (f456..556): WIDE NORTH-PADDED POLITICAL MAP (Kartasura at y=1012/2400 -> >1000px terrain above!)
    # Smoothly cross-dives into REAL Lapas Cebongan Gate across f536..556!
    dive_g = ease(f, 536, 556)
    if f < 558:
        t_m = sm(f, 462, 548)
        rt = ease(f, 474, 534)
        pt = _map_pt(rt)
        # Camera stays comfortably centered over the route so top of map is >2.5 world units ABOVE viewport!
        eye_x = pt[0] * 0.92
        eye_y = pt[1] * 0.92 - 1.35
        eye_z = mix(8.2, 5.4, t_m) - 1.8 * dive_g
        cam((eye_x, eye_y, eye_z), (pt[0] * 0.96, pt[1] * 0.96, 0.), mix(-3.2, 2.6, t_m), 1.875)

        # Subtle dark atmospheric backdrop behind map + kind=40 soft edge-feathered map -> ZERO hard edge anywhere!
        map_m = T(0., 0., 0.) @ R(-18., 0., 0.)
        ma = a_all * (1. - dive_g)
        A['strength'].value = 0.065
        card(map_m, MAP_W, MAP_H, 'v5_map_wide.png', 'ffffff', 40, ma)
        A['strength'].value = 0.

        A['strength'].value = rt
        draw(v5_route, map_m @ T(0., 0., .04), crimson, 22, '', ma)
        A['strength'].value = 0.
        glow(map_m @ T(*pt), 1.65, 1.65, 'ff3824', .88 * ma)

        if rt > 0.65:
            p_end = _map_pt(1.0)
            ra = sm(rt, 0.65, 1.0)
            card(map_m @ T(p_end[0], p_end[1], .08), 2.75 * ra, 2.75 * ra, '', crimson, 39, ra * ma)
            # 16fps tactile crinkled paper puff animation!
            puff_idx = int(max(0, (f16 - 516) / 3.5)) % 4
            card(map_m @ T(p_end[0], p_end[1], .10), 1.85 * ra, 1.85 * ra, f'v3_crumple_{puff_idx}.png', 'f2eee6', 23, .85 * ra * ma)

        cam()
        yellow_tag_wipe(T(0., 2.52, .30), '00.15 WIB  //  42 KM', 3.45, .48, f, 472, dur=13., alpha=ma)
        text(T(0., -2.55, .30), 'KARTASURA MENUJU SLEMAN', 3.45, .30, white, 'heavy', sm(f, 478, 492) * ma, shadow=.65, kind_id=24)

    # PART B (f536..618): 4-LAYER PANORAMIC 3D REAL LAPAS CEBONGAN GREEN MAIN GATE & 2 INDONESIAN GUARDS (rmainw_*)!
    if f >= 536:
        ts = sm(f, 536, 616)
        ga = a_all * dive_g
        # Silky 30fps 3D push-in toward the REAL green iron main gate of Lapas Cebongan & 2 Indonesian guards!
        eye_x = key(f, 536, -0.75, 578, 0.05, 618, 0.72)
        eye_y = key(f, 536,  0.22, 580, 0.02, 618, -0.10)
        eye_z = key(f, 536,  9.5,  580, 8.2,  618,  6.5)
        cam((eye_x, eye_y, eye_z), (eye_x * 0.55, 0.02, 0.), mix(-2.6, 2.0, ts), 1.875 * (1.03 + .12 * ts))

        pw, ph = 17.65, 9.60
        a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 536, 13, z_from=-1.2, dof_from=1.6)
        layer3d('rmainw_0_bg.png', -3.2, a1 * ga, dx1, dy1, dz1, scale_mul=1.28, dof=0.85 + d1, kind_id=40, aspect_w=pw, aspect_h=ph)

        a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, 541, 14, z_from=-0.8, y_from=-0.8, dof_from=1.8)
        layer3d('rmainw_1_layer.png', 0.15, a2 * ga, dx2, dy2, dz2, scale_mul=1.10, dof=0.08 + d2, aspect_w=pw, aspect_h=ph)

        a3, dx3, dy3, dz3, rx3, _, d3 = stage_enter(f, 546, 14, z_from=0.9, y_from=-1.0, rx_from=6., dof_from=2.0)
        layer3d('rmainw_2_layer.png', 1.35, a3 * ga, dx3, dy3, dz3, rx=rx3, scale_mul=1.08, dof=0.75 + d3, aspect_w=pw, aspect_h=ph)

        a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 551, 15, z_from=1.4, y_from=-1.2, dof_from=2.2)
        layer3d('rmainw_3_layer.png', 2.15, a4 * ga, dx4, dy4, dz4, scale_mul=1.10, dof=1.6 + d4, aspect_w=pw, aspect_h=ph)

        cam()
        dust(f, .48, .25 * ga, .16 * ts, -.18 * ts)
        blur_scramble_title(T(0., 2.42, .32), 'ROMBONGAN BERSENJATA', 4.15, .36, white, f, 548, dur=18., face='heavy', alpha=ga)
        yellow_tag_wipe(T(0., 1.84, .32), 'TIBA DI LAPAS CEBONGAN', 3.65, .42, f, 558, dur=12., alpha=ga)


# =========================================================================
# S06 (612..896): 5-LAYER 3D PRISON CORRIDOR + REAL 3D NIGHT-VISION SOLDIER -> FLOATING 3D X-RAY SEL A5 + REAL FACES!
# =========================================================================
def s06_raid_xray_3d(f, fade_out=1.0):
    global redcast
    t = sm(f, 612, 896)
    a_in = sm(f, 598, 618)
    a_all = fade_out * a_in
    if a_all <= .005: return
    xray_u = ease(f, 756, 778)

    # Silky 30fps 6-DOF 3D dolly down the prison corridor past the real NVG armed figure!
    eye_x = key(f, 598, -.55, 700, .05, 780, .35, 896, .16)
    eye_y = key(f, 598, .28,  700, -.02, 780, -.10, 896, .10)
    eye_z = key(f, 598, 9.8,  700, 8.2,  780, 7.6,  896, 7.2)
    roll  = key(f, 598, -3.8, 700, 1.4,  780, -1.6, 896, 0.8)
    cam((eye_x, eye_y, eye_z), (0., 0., 0.), roll, 1.875 * (1.04 + .09 * t))

    dof_x = 2.4 * xray_u
    bw_x  = 0.88 * xray_u

    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 598, 14, z_from=-1.2, dof_from=1.6)
    layer3d('prison_0_bg.png', -3.4, a1 * a_all, dx1, dy1, dz1, scale_mul=1.30, dof=0.85 + dof_x + d1, bw=bw_x, kind_id=10)

    a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, 604, 15, z_from=-1.0, dof_from=1.8)
    layer3d('prison_1_mid.png', -1.2, a2 * a_all, dx2, dy2, dz2, scale_mul=1.15, dof=0.35 + dof_x + d2, bw=bw_x)

    nvg_a = (1.0 - xray_u * 0.88)
    a3, dx3, dy3, dz3, rx3, _, d3 = stage_enter(f, 610, 16, x_from=-1.35, z_from=1.0, y_from=-0.85, rx_from=7., dof_from=2.1)
    layer3d('nvg_1_layer.png', 0.42, a3 * nvg_a * a_all, dx3 - 0.15, dy3 - 0.32, dz3, rx=rx3, scale_mul=0.98, dof=d3 + dof_x)

    a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 616, 16, z_from=1.4, dof_from=2.2)
    layer3d('prison_3_fg.png', 2.15, a4 * a_all, dx4, dy4, dz4, scale_mul=1.12, dof=1.65 + d4, bw=bw_x)

    vol_beam(T(sin(f * .085) * .7, 1.1, -0.2) @ R(0., 0., sin(f * .085) * 14.), 3.4, 5.6, '98ffc2', .18 * nvg_a * a2 * a_all)

    cam()
    if 636 <= f < 704:
        ribbon_pill(T(0., 2.48, .30), 'PETUGAS DILUMPUHKAN', 3.95, .58, f, 636, crimson, white, 'pill', dur=13.)
    if 700 <= f < 764:
        ribbon_pill(T(0., 2.48, .30), 'CCTV DIAMBIL', 3.25, .60, f, 700, crimson, white, 'pill', dur=13.)
        redcast = max(redcast, .34 * peak(f, 708, 3.0) * a_all)

    # PART B (f756..896): FLOATING 3D X-RAY CUTAWAY SEL A5 + VOLUMETRIC CONES PROJECTING REAL-FACE DOSSIERS!
    if f >= 756:
        xu = dec4(f, 756, 774)
        soft(T(0., 0., .08), 7.5, 13.0, '0c0e10', 0.68 * xu * a_all)
        xm = T(0., 0.12 - 0.8 * (1. - xu), .14) @ R(16. * (1. - xu), -11. * (1. - xu), 0.) @ S(0.84 + 0.16 * xu)
        card(xm, 5.1, 9.0, 'v3_xray_sel_a5.png', 'ffffff', 23, sm(xu, 0., .4) * a_all)
        pulse = 0.55 + 0.45 * sin(f * 0.30)
        glow(T(0.88, 0.72, 0.18), 1.45, 1.45, 'ff222c', (0.35 + 0.35 * pulse) * xu * a_all)

        leader_callout((0.86, 0.58), (0.32, -0.25), (-1.70, -0.25), 'SEL A5 · 4 TAHANAN', 'ff3a44', f, 774, alpha=a_all)

        # REAL-FACE Suspect Dossiers (v5_dossier_01 & v5_dossier_02 — Dicky Ambon & Adrianus/Dedi!)
        if f >= 796:
            cu1 = dec4(f, 796, 810)
            vol_beam(T(0.40, 1.58, 0.20) @ R(0., 0., 162.), 1.30, 1.65, 'd8dce4', .22 * cu1 * a_all)
            card(T(-0.36, 2.24, 0.26) @ S(0.12 + 0.88 * cu1), 1.12, 1.36, 'v5_dossier_01.png', 'ffffff', 23, sm(cu1, 0., .28) * a_all)
        if f >= 814:
            cu2 = dec4(f, 814, 828)
            vol_beam(T(1.12, 1.58, 0.20) @ R(0., 0., 196.), 1.30, 1.65, 'd8dce4', .22 * cu2 * a_all)
            card(T(1.08, 2.24, 0.26) @ S(0.12 + 0.88 * cu2), 1.12, 1.36, 'v5_dossier_02.png', 'ffffff', 23, sm(cu2, 0., .28) * a_all)

        if f >= 834:
            yellow_tag_wipe(T(0., -3.02, .34), '4 TAHANAN TEWAS DI SEL A5', 4.15, .48, f, 834, dur=14., alpha=a_all)


# =========================================================================
# S07 (896..994): CURVED CIRCULAR COTTON PAPER SWEEP -> 3D MICROCASSETTE + 16FPS WAVEFORM + OOF ROLL-TILT!
# =========================================================================
def s07_cassette_tape(f, fade_out=1.0):
    global blur
    f16 = q16(f)
    wipe_u = ease(f, 882, 904)
    oof = ease(f, 976, 1000)

    cam((0., 0., mix(9.0, 9.8, oof)), (0., 0., 0.), mix(0.0, 22.0, oof), 1.875)
    if f < 905:
        A['strength'].value = mix(-0.05, 1.30, wipe_u)
        card(T(0., 0., -0.9), 8.6, 15.2, 'v3_paper_cotton.png', 'ffffff', 41, fade_out)
        A['strength'].value = 0.
    else:
        card(T(0., 0., -0.9), 8.6, 15.2, 'v3_paper_cotton.png', 'ffffff', 10, fade_out * (1. - oof * 0.90))

    if f >= 894:
        su = dec4(f, 894, 918)
        cm = T(mix(2.8, 0.0, su), mix(-3.2, -0.72, su), .12) @ R(0., 0., mix(-34., 0., su) + 8. * oof) @ S(1.0 - 0.14 * oof)
        card(cm, 2.75, 4.25, 'v3_prop_cassette.png', 'ffffff', 23, fade_out * (1. - oof * 0.92))

    if f >= 914:
        A['strength'].value = dec(f, 914, 934)
        card(T(0., 1.65, .18) @ R(0., 0., 8. * oof), 3.35, .62, '', '26282a', 37, fade_out * (1. - oof))
        A['strength'].value = 0.

    if f >= 920:
        full1 = '"15 menit. Empat nyawa'
        full2 = 'di balik jeruji."'
        # 16fps tactile typewriter steps!
        n1 = min(len(full1), int((f16 - 920) * 0.68))
        n2 = min(len(full2), max(0, int((f16 - 950) * 0.68)))
        if n1 > 0:
            s1 = full1[:n1]
            text(T(0., 2.66, .20) @ R(0., 0., 8. * oof), s1, max(0.28, len(s1) * 0.155), .32, 'b41422', 'italic', fade_out * (1. - oof), shadow=0, kind_id=0)
        if n2 > 0:
            s2 = full2[:n2]
            text(T(0., 2.26, .20) @ R(0., 0., 8. * oof), s2, max(0.28, len(s2) * 0.155), .32, 'b41422', 'italic', fade_out * (1. - oof), shadow=0, kind_id=0)

    blur = max(blur, 0.0085 * oof)


# =========================================================================
# S08 (994..1048): VELOCITY-MATCHED OOF ROLL-TILT -> 16MM DARK FILM + SILKY 30FPS 3D SCATTERED SERIF FLY-BACK!
# =========================================================================
def s08_scratched_serif(f, fade_out=1.0):
    global blur
    a_in = sm(f, 982, 998)
    t = ease(f, 984, 1048)
    # Inherits smooth rotational velocity from S07 OOF tilt and unwinds cleanly across 3D depth words!
    cam((mix(-0.55, 0.0, t), mix(0.75, 0.0, t), mix(4.4, 10.4, t)), (0., 0., 0.), mix(-28.0, -2.5, t), 1.875)
    card(T(0., 0., -2.6), 12.2, 21.0, 'v3_film_scratched.png', 'ffffff', 10, a_in * fade_out)
    words = [
        ('Penyelidikan', -0.92,  1.55,  1.25, 1.95, .44),
        ('TNI AD',        0.65,  0.42,  0.30, 1.35, .48),
        ('membuka',      -1.02, -0.68, -0.45, 1.55, .42),
        ('fakta.',        0.92, -1.52, -0.95, 1.25, .44),
    ]
    for w_s, wx, wy, wz, ww, wh in words:
        glow(T(wx, wy, wz - .04), ww * 1.4, wh * 2.2, 'e8ecf4', .16 * a_in * fade_out)
        text(T(wx, wy, wz), w_s, ww, wh, white, 'italic', a_in * fade_out, shadow=.4, kind_id=0)
    blur = max(blur, 0.005 * (1. - a_in))


# =========================================================================
# S09 (1048..1142): WHITE FLASH + R6-EXACT deform.w == 4 FLOATING CURVED NEWSPAPER (REAL 2013 PHOTO!) -> CURVED TORN-PAPER DISSOLVE!
# =========================================================================
def s09_newspaper_tear(f, fade_out=1.0):
    global iris
    f16 = q16(f)
    k = int(round(f))
    a_in = sm(f, 1044, 1052)
    if k in (1048, 1049):
        iris = -5.0

    tear = ease(f, 1114, 1142)
    if tear < 0.008:
        card(T(0., 0., -2.4), 10.2, 18.0, 'v3_film_scratched.png', '8c9096', 10, a_in * fade_out)
        # Hanging studio pendant lamp casting warm volumetric cone onto the floating curved newspaper!
        vol_beam(T(0., 1.85, -1.2), 4.8, 5.6, 'fff0d6', .16 * a_in * fade_out)
        card(T(0., 3.88, -1.0), 2.1, 1.45, 'lamp_cut.png', 'ffffff', 23, a_in * fade_out)
    else:
        # LIVE 5-Layer Panoramic 3D REAL 2013 MAHMIL II-11 DEFENDANTS directly UNDERNEATH the tearing curved newspaper!
        _draw_mahmil_3d(f, fade_out, desat_extra=0.18 * (1. - tear))
        cam()

    # EXACT R6 APPROVED FLOATING CURVED PAPER PHYSICS (deform.w == 4)!
    # Aerodynamic swoop from right-bottom + persistent living curl >= 0.14 + damped spring wobble — NEVER rigid flat!
    u = dec4(f, 1048, 1082)
    tp = sm(f, 1048, 1142)
    wob = sin((f - 1054) * .203) * exp(-max(0., f - 1068) * .053)
    nm = (T(5.8 * (1. - u) + .08 - .16 * tp,
            -1.95 * (1. - u) - .10 + .18 * tp + .16 * tear,
            .18 + .44 * tp + .46 * tear)
          @ R(-15. + 12. * u + 5. * tear, 26. - 31. * u - 7. * tear, 68. - 74. * u + 10. * tp)
          @ S(.98 + .07 * tp + .10 * tear))
    curl = .22 + .15 * (1. - tp) + 1.40 * (1. - sm(f, 1056, 1086)) + .24 * tear
    deform_p = (curl, .22 * wob, .28 + 1.38 * wob, 4)

    if tear < 0.008:
        hi3 = (f - 1074) / 10.0
        A['strength'].value = max(0., min(3.0, hi3))
        shade(nm, 4.25, 5.66, .70 * sm(u, 0., .45) * a_in * fade_out)
        draw(flex, nm @ S(4.08, 5.44, 1.), 'fffdfa', 15, 'v5_newspaper_real.png', a_in * fade_out, deform_p)
        A['strength'].value = 0.
        # Signature R6 warm highlight lens glint sweeping along the yellow headline highlight!
        if f >= 1078:
            lenshit(f, nm, (-1.45 + 2.95 * sm(f, 1076, 1094), 1.62, .06), 1087, size=.64 * fade_out)
        if f >= 1090:
            A['strength'].value = dec(f16, 1090, 1108)
            card(nm @ T(-0.14, 1.54, .08), 3.30, .82, '', 'cc1422', 36, fade_out)
            A['strength'].value = 0.
    else:
        # CURVED JAGGED TORN-PAPER UPWARD DISSOLVE — keeps deform.w == 4 curvature right through the tear!
        texture('v3_tear_mask.png').use(1)
        A['strength'].value = tear * 1.10
        draw(flex, nm @ S(4.08, 5.44, 1.), 'fffdfa', 38, 'v5_newspaper_real.png', fade_out, deform_p)
        A['strength'].value = 0.


# =========================================================================
# S10 (1142..1346): 5-LAYER PANORAMIC REAL 2013 MAHMIL II-11 DEFENDANTS (Kodik/Sugeng/Ucok) + 3D GAVEL + 12-NODE VERDICT MATRIX!
# =========================================================================
def s10_mahmil_verdict_3d(f, fade_out=1.0):
    f16 = q16(f)
    a_out = 1. - sm(f, 1334, 1354)
    a_all = fade_out * a_out
    if a_all <= .005: return
    desat = 0.45 * sm(f, 1192, 1228)

    _draw_mahmil_3d(f, a_all)
    soft(T(0., 0.15, 2.05), 8.2, 8.2, '0e1014', (0.34 + 0.34 * desat) * a_all)
    cam()

    # 12-NODE GLOWING X-RAY VERDICT MATRIX FLOATING CLEANLY IN 3D SPACE OVER THE REAL DEFENDANTS & GAVEL!
    hu = dec4(f, 1144, 1160)
    card(T(0., 2.84, .22) @ S(0.92 + 0.08 * hu), 4.55, 1.05, 'v3_verdict_header.png', 'ffffff', 23, hu * a_all)

    nodes = [
        (-1.25,  1.22, 'ff2a36', '11 THN', 1166, True),
        ( 0.00,  1.22, 'e02832', '8 THN',  1176, True),
        ( 1.25,  1.22, 'c82832', '6 THN',  1186, True),
        (-1.50,  0.18, 'f4b828', '1.9T',   1196, False),
        (-0.75,  0.18, 'f4b828', '1.9T',   1200, False),
        ( 0.00,  0.18, 'f4b828', '1.9T',   1204, False),
        ( 0.75,  0.18, 'f4b828', '1.9T',   1208, False),
        ( 1.50,  0.18, 'f4b828', '1.9T',   1212, False),
        (-1.12, -0.74, '48b4ff', '1.6T',   1218, False),
        (-0.37, -0.74, 'b8c0cc', '4.6B',   1222, False),
        ( 0.37, -0.74, 'b8c0cc', '4.6B',   1226, False),
        ( 1.12, -0.74, 'b8c0cc', '4.6B',   1230, False),
    ]
    for nx, ny, ncol, nlbl, sf, is_main in nodes:
        if f < sf: continue
        nu = dec4(f, sf, sf + 10)
        sz_n = (0.78 if is_main else 0.48) * (0.25 + 0.75 * nu)
        glow(T(nx, ny, .20), sz_n * 2.2, sz_n * 2.2, ncol, (0.48 if is_main else 0.30) * nu * a_all)
        card(T(nx, ny, .24), sz_n, sz_n, '', ncol, 0, 0.96 * a_all)
        text(T(nx, ny, .28), nlbl, sz_n * 0.85, (0.22 if is_main else 0.14), 'ffffff' if is_main else '16181c', 'heavy', nu * a_all, shadow=0, kind_id=0)

    if f >= 1188:
        text(T(0., 0.68, .28), 'UCOK (11T)   ·   SUGENG (8T)   ·   KODIK (6T)   [DIPECAT]', 4.25, .16, 'f4eb18', 'mono', sm(f, 1188, 1200) * a_all, shadow=.6, kind_id=0)
    if f >= 1230:
        text(T(0., -1.20, .28), '9 PERSONEL LAINNYA: 4 BLN 20 HR – 1 THN 9 BLN', 3.95, .16, 'd8dce4', 'mono', sm(f, 1230, 1242) * a_all, shadow=.6, kind_id=0)

    if f >= 1246:
        yellow_tag_wipe(T(0., -1.94, .32), 'EKSEKUTOR UTAMA: 11 TAHUN', 4.15, .52, f, 1246, dur=14., alpha=a_all)
    if f >= 1280:
        vu = dec4(f, 1280, 1294)
        text(T(0., -2.60, .32), '& DIPECAT DARI TNI', 3.10, .34, white, 'heavy', vu * a_all, shadow=.65, kind_id=24)
        A['strength'].value = dec(f16, 1288, 1306)
        card(T(0., -2.60, .36), 4.30, .96, '', 'e81c28', 36, a_all)
        A['strength'].value = 0.


# =========================================================================
# S11 (1346..1470): 3D OVERLAP + NEG/CYAN STROBE -> 5-LAYER MONOCHROME TUGU JOGJA + SWEEPING 3D IRON BARS + ixtaworks!
# =========================================================================
def s11_finale_bars_3d(f, fade_out=1.0):
    global iris
    k = int(round(f))
    a_in = sm(f, 1336, 1352)
    a_all = fade_out * a_in
    if a_all <= .005: return

    if k in (1348, 1349):
        iris = -3.0
    elif k in (1350, 1351):
        iris = -4.0

    t2 = sm(f, 1336, 1470)
    cam((mix(0.45, -0.22, t2), mix(0.20, -0.05, t2), mix(7.3, 9.6, t2)), (0., 0., 0.), mix(3.0, 0.0, t2), 1.875)

    layer3d('jogja_0_bg.png', -3.4, a_all, scale_mul=1.32, dof=1.8, bw=0.95, tint='a6aab2', kind_id=10)
    layer3d('jogja_1_mid.png', -1.5, a_all * .88, scale_mul=1.18, dof=0.9, bw=0.95, tint='a2a6ae')
    layer3d('jogja_2_hero.png', 0.20, a_all * .94, scale_mul=1.10, dof=0.25, bw=0.95, tint='c2c6ce')
    layer3d('jogja_3_fg.png', 1.65, a_all * .82, scale_mul=1.12, dof=1.6, bw=0.95, tint='8a8e96')

    # Layer 5: 3D Vertical Iron Prison Bars sweeping smoothly across foreground Z = +1.90!
    bar_u = dec4(f, 1344, 1384)
    for bi in range(7):
        bx = -2.7 + bi * 0.90 + 1.6 * (1. - bar_u)
        card(T(bx, 0., 1.90), .15, 11.5, '', '06070a', 0, .58 * bar_u * a_all)

    soft(T(0., 0.30, 2.05), 7.2, 5.6, '0d0f12', 0.72 * a_all)
    cam()

    blur_scramble_title(T(0.,  1.05, .28), 'TRAGEDI',  3.25, .64, white,   f, 1352, dur=18., face='heavy', alpha=a_all)
    blur_scramble_title(T(0.,  0.34, .28), 'CEBONGAN', 3.75, .68, crimson, f, 1362, dur=18., face='heavy', alpha=a_all)
    if f >= 1380:
        text(T(0., -0.36, .28), 'Ujian terbesar hukum', 3.10, .38, white, 'italic', dec(f, 1380, 1396) * a_all, shadow=.6, kind_id=0)
    if f >= 1404:
        text(T(0., -0.84, .28), 'di balik jeruji.', 2.45, .40, 'f4eb18', 'italic', dec(f, 1404, 1420) * a_all, shadow=.6, kind_id=0)
    if f >= 1418:
        bu = dec4(f, 1418, 1430)
        bm = T(0., -2.18, .32) @ S(0.65 + 0.35 * bu)
        card(bm, 2.55, .56, '', 'f4f2ec', 0, 0.96 * bu * a_all)
        text(bm @ T(0., .01, .04), 'ixtaworks', 1.85, .28, '141416', 'pill', bu * a_all, shadow=0, kind_id=0, track=10)
