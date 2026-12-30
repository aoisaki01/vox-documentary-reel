# TRAGEDI LAPAS CEBONGAN YOGYAKARTA (V4 — HYBRID MASTER: 3D MULTI-LAYER CHARACTER DIORAMAS × DhXxC38INW1 16FPS HALFTONE!)
# FUSES ALL THREE USER-APPROVED PILLARS:
#   1. R6 Approved Multi-Layer 3D Character Dioramas (3-5 RGBA Z-planes entering 1-by-1, real human characters,
#      6-DOF 3D camera orbits, hanging pendant lamps + volumetric light cones, creamy per-layer Camera DOF!)
#   2. DhXxC38INW1 Exact Tactile Print DNA (exact 16.00 FPS stop-motion cadence, global 45-deg 2.67px halftone +
#      +/-1.7px chromatic fringe, 2-step solarize/neg/cyan/white strobes, per-char blur-scramble, hand-drawn
#      1.18-loop red pen ovals, creased paper, felt circle, live cassette waveform, jagged torn-paper upward dissolve!)
#   3. 100% Original Lapas Cebongan 2013 Visual Worlds (ZERO Bangladesh Bank Heist templates or recycled characters!)

import math

sections = [
 (86,   's01_tugu_open_3d'),     # 0.00-2.87s  4-Layer 3D Monumen Tugu Night + f12-14 Solarize Strobe + Per-Char Blur-Scramble ("23 MARET 2013")
 (162,  's02_creased_15m'),      # 2.87-5.40s  Creased White Paper + f92-95 Neg/Cyan Strobe + Hand-Drawn Red Pen Oval ("15 Menit.")
 (324,  's03_club_crowd_3d'),    # 5.40-10.80s 4-Layer 3D Hugo's Cafe REAL CROWD Diorama + Hanging Lamp Cone + Ribbon Pill + Polaroid + Red Oval!
 (468,  's04_felt_dossiers_3d'), # 10.80-15.60s Spinning Black Felt Circle on Mustard Paper -> 3D Curved Transfer Dossiers + Multiply Yellow Highlight!
 (612,  's05_map_squad_3d'),     # 15.60-20.40s 3D Tilted Political Map (Cobalt Kartasura -> Crimson Sleman) -> 4-Layer 3D ARMED NIGHT SQUAD rising 1-by-1!
 (896,  's06_raid_xray_3d'),     # 20.40-29.87s 5-Layer 3D Prison Corridor + REAL 3D NIGHT-VISION SOLDIER -> Rack-Focus Floating 3D X-Ray SEL A5 + Cones!
 (994,  's07_cassette_tape'),    # 29.87-33.13s Cloudy Cotton Paper + 3D Overhead Microcassette + Live 16fps Waveform + Red Typewriter + OOF Tilt!
 (1048, 's08_scratched_serif'),  # 33.13-34.93s Scratched 16mm Dark Film + Fixed-3D Scattered Serif Fly-Back ("Penyelidikan TNI AD membuka fakta.")!
 (1142, 's09_newspaper_tear'),   # 34.93-38.07s 1-Step White Flash + 3D CC Page Turn Newspaper + 3-Line Highlight + Red Oval -> Jagged Torn-Paper Upward Dissolve!
 (1346, 's10_court_verdict_3d'), # 38.07-44.87s 5-Layer 3D Mahmil II-11 Courtroom + REAL 3D JUDGE + FLOATING 3D GAVEL + 12-Node X-Ray Verdict Grid!
 (1470, 's11_finale_bars_3d'),   # 44.87-49.00s 2-Step Neg/Cyan Strobe -> 5-Layer 3D Tugu Jogja Crane Pull-Back past Sweeping 3D Iron Bars + ixtaworks!
]

# Smooth overlapping dual-scene 3D layered blends where 3D worlds meet (crisp 16fps polarity/strobe/tear on print cuts!)
overlaps = [
 ('s03_club_crowd_3d',    's04_felt_dossiers_3d', 316, 330),
 ('s05_map_squad_3d',     's06_raid_xray_3d',     604, 622),
]

fast_windows = []  # Exact 16.00 FPS stepped cadence across the entire reel!


def q16(f):
    """EXACT DhXxC38INW1 16.00 FPS cadence quantization (8 steps / 15 frames = 1010101010101011!)."""
    k = int(round(f))
    return (int((k * 16) // 30) * 30.0) / 16.0


def blur_scramble_title(m, line_str, w_total, h_char, col, f16, start_f, dur=22., face='heavy'):
    """Exact DhXxC38INW1 T01 per-character random-order blur-cloud reveal!"""
    if f16 < start_f: return
    chars = list(line_str)
    n = len(chars)
    cw = w_total / max(1, n)
    for i, ch in enumerate(chars):
        if ch == ' ': continue
        h_val = ((i * 37 + ord(ch) * 17) % 13) / 13.0
        st = start_f + h_val * (dur * 0.56)
        u = dec(f16, st, st + dur * 0.44)
        if u <= 0.01: continue
        x_off = (i - (n - 1) * 0.5) * cw
        y_jit = (1.0 - u) * ((1 if i % 2 == 0 else -1) * 0.22)
        sc = 1.0 + 0.52 * (1.0 - u)
        A['rack'].value = 3.0 * (1.0 - u)
        text(m @ T(x_off, y_jit, 0.) @ S(sc), ch, cw * 0.92, h_char, col, face, sm(u, 0., .45), shadow=.58, kind_id=24)
    A['rack'].value = 0.


def yellow_tag_wipe(m, label, w, h, f16, start_f, dur=14., text_col='161412'):
    """Exact DhXxC38INW1 yellow #F4EB18 marker block wiping L->R behind crisp bold label!"""
    if f16 < start_f: return
    u = dec4(f16, start_f, start_f + dur)
    A['strength'].value = u
    card(m, w, h, '', 'f4eb18', 35, 0.98)
    A['strength'].value = 0.
    if u > 0.26:
        tu = sm(u, 0.26, 0.94)
        text(m @ T(0., .01, .03), label, w * 0.84, h * 0.66, text_col, 'heavy', tu, shadow=0, kind_id=0)


def leader_callout(p_dot, p_elbow, p_end, label, col_hex, f16, start_f):
    """Exact DhXxC38INW1 X-Ray angled thin leader line + glowing colored label!"""
    if f16 < start_f: return
    u1 = dec(f16, start_f, start_f + 8)
    u2 = dec(f16, start_f + 5, start_f + 13)
    dx1, dy1 = p_elbow[0] - p_dot[0], p_elbow[1] - p_dot[1]
    l1 = math.hypot(dx1, dy1) * u1
    ang1 = math.degrees(math.atan2(dy1, dx1))
    mx1, my1 = p_dot[0] + dx1 * u1 * 0.5, p_dot[1] + dy1 * u1 * 0.5
    card(T(mx1, my1, .18) @ R(0., 0., ang1), l1, .024, '', 'eef2f8', 0, .94)
    if u2 > 0.01:
        dx2 = (p_end[0] - p_elbow[0]) * u2
        mx2 = p_elbow[0] + dx2 * 0.5
        card(T(mx2, p_elbow[1], .18), abs(dx2), .024, '', 'eef2f8', 0, .94)
        tx = p_elbow[0] + (p_end[0] - p_elbow[0]) * 0.52
        text(T(tx, p_elbow[1] + .18, .20), label, abs(p_end[0] - p_elbow[0]) * 0.96, .20, col_hex, 'heavy', sm(u2, 0.2, 0.95), shadow=.55, kind_id=24)


def _map_pt(t):
    p0 = np.array([(2570./3200. - 0.5) * 16.0, (0.5 - 339./2400.) * 12.0, 0.05])
    p1 = np.array([(1640./3200. - 0.5) * 16.0, (0.5 - 1180./2400.) * 12.0, 0.05])
    p2 = np.array([( 709./3200. - 0.5) * 16.0, (0.5 - 1408./2400.) * 12.0, 0.05])
    u = 1.0 - t
    return u * u * p0 + 2.0 * u * t * p1 + t * t * p2

def _make_map_ribbon():
    def fn(u, v):
        pts = np.array([_map_pt(float(tt)) for tt in u.flat]).reshape((*u.shape, 3))
        tang = np.array([_map_pt(min(1., float(tt)+.01)) - _map_pt(max(0., float(tt)-.01)) for tt in u.flat]).reshape((*u.shape, 3))
        perp = np.stack([-tang[:,:,1], tang[:,:,0], np.zeros_like(tang[:,:,2])], axis=-1)
        nrm = np.maximum(1e-6, np.linalg.norm(perp, axis=-1, keepdims=True))
        pts = pts + (perp / nrm) * ((v - 0.5)[:, :, None] * 0.14)
        return pts[:,:,0], pts[:,:,1], pts[:,:,2]
    return grid(140, 3, fn)

v4_route = _make_map_ribbon()


# =========================================================================
# S01 (0..86): 4-LAYER 3D MONUMEN TUGU YOGYAKARTA NIGHT DIORAMA + f12-14 SOLARIZE STROBE + BLUR-SCRAMBLE!
# =========================================================================
def s01_tugu_open_3d(f, fade_out=1.0):
    global iris, smear, blur
    f16 = q16(f)
    k = int(round(f))
    t = sm(f16, 0, 86)
    whip_out = sm(f16, 74, 86)

    # Lush 6-DOF 3D camera orbiting & dollying past 4 separated Tugu Yogyakarta Z-planes!
    eye_x = key(f16, 0, -.62, 42, -.05, 86, .58)
    eye_y = key(f16, 0, .42, 42, .04, 86, -.22)
    eye_z = key(f16, 0, 9.8, 44, 8.4, 86, 6.8)
    roll  = key(f16, 0, -4.5, 42, 0.6, 86, 4.5)
    cam((eye_x, eye_y, eye_z), (0., .06, 0.), roll, 1.875 * (1.02 + .14 * t))

    # 4 SEPARATED RGBA 3D LAYERS ENTERING 1-BY-1 (pre-rolled -5f so f0 opens instantaneously!)
    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f16, -6, 14, z_from=-1.2, y_from=.3, dof_from=1.4)
    layer3d('jogja_0_bg.png', -3.6, a1 * fade_out, dx1, dy1, dz1, scale_mul=1.24, dof=1.1 + d1, kind_id=10)

    a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f16, -1, 14, z_from=-1.0, y_from=-1.0, dof_from=1.7)
    layer3d('jogja_1_mid.png', -1.5, a2 * fade_out, dx2, dy2, dz2, scale_mul=1.14, dof=0.55 + d2)

    a3, dx3, dy3, dz3, rx3, _, d3 = stage_enter(f16, 4, 15, z_from=-1.3, y_from=-1.4, rx_from=-8., dof_from=2.0)
    layer3d('jogja_2_hero.png', 0.30, a3 * fade_out, dx3, dy3, dz3, rx=rx3, scale_mul=1.06, dof=d3)

    a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f16, 10, 16, z_from=1.5, y_from=-1.6, dof_from=2.2)
    layer3d('jogja_3_fg.png', 2.15, a4 * fade_out, dx4, dy4, dz4, scale_mul=1.08, dof=1.7 + d4)

    cam()
    dust(f16, .42, .22 * fade_out, .14 * t, -.18 * t)

    # Exact DhXxC38INW1 T01 Per-Character Random-Order Blur-Cloud Scramble Title in night sky above Tugu!
    tm = T(0., 2.28 + 1.4 * whip_out, .30)
    soft(tm, 5.8, 1.85, '0a0c10', 0.68 * (1. - whip_out) * fade_out)
    blur_scramble_title(tm @ T(0., .28, 0.), '23 MARET 2013', 3.95, .48, white, f16, 6, dur=24., face='heavy')
    blur_scramble_title(tm @ T(0., -.24, 0.), 'SLEMAN · YOGYAKARTA', 3.35, .24, 'f4eb18', f16, 12, dur=20., face='heavy')
    if f16 >= 34:
        ribbon_pill(T(0., 1.48, .35), '00.15 WIB', 2.45, .52, f16, 34, crimson, white, 'pill', dur=12.)

    # EXACT DhXxC38INW1 f12-13 SOLARIZE RED/COBALT + f14 BLOOD-RED MONOCHROME STROBE HIT!
    if k in (12, 13):
        iris = -1.0
    elif k == 14:
        iris = -2.0
    smear = max(smear, 0.06 * whip_out)


# =========================================================================
# S02 (86..162): CREASED WHITE PAPER POLARITY FLIP + f92-95 NEG/CYAN STROBE + HAND-DRAWN RED PEN OVAL!
# =========================================================================
def s02_creased_15m(f, fade_out=1.0):
    global iris
    f16 = q16(f)
    k = int(round(f))
    t = sm(f16, 86, 162)
    cam((mix(-.18, .22, t), mix(.14, -.16, t), mix(9.2, 7.6, t)), (0., 0., 0.), mix(-2.2, 1.8, t), 1.875)
    card(T(0., 0., -0.6), 7.6, 13.6, 'v3_paper_creased.png', 'ffffff', 10, fade_out)

    if f16 >= 98:
        tu = dec4(f16, 98, 112)
        tm = T(0., .06, .15) @ S(0.76 + 0.24 * tu)
        text(tm, '15 Menit.', 2.68, .64, '2a2e2c', 'heavy', sm(tu, 0., .35) * fade_out, shadow=0, kind_id=24)
        ou = dec(f16, 104, 122)
        A['strength'].value = ou
        card(tm @ T(0., -.02, .04), 3.48, 1.40, '', 'cc1422', 36, fade_out)
        A['strength'].value = 0.
        if f16 >= 120:
            text(tm @ T(0., -.92, .04), 'PINTU BESI LAPAS CEBONGAN DITEMBUS', 3.75, .17, '424644', 'mono', sm(f16, 120, 132) * fade_out, shadow=0, kind_id=0)

    if k in (92, 93):
        iris = -3.0
    elif k in (94, 95):
        iris = -4.0


# =========================================================================
# S03 (162..324): 4-LAYER 3D HUGO'S CAFE REAL HUMAN CROWD DIORAMA + VOLUMETRIC LAMP + POLAROID & RED OVAL!
# =========================================================================
def s03_club_crowd_3d(f, fade_out=1.0):
    global blur
    f16 = q16(f)
    t = sm(f16, 162, 324)
    a_all = fade_out * (1. - sm(f16, 316, 330))
    if a_all <= .005: return

    # 6-DOF 3D camera orbiting & dollying into the packed crimson-neon Hugo's Cafe crowd!
    eye_x = key(f16, 162, -.68, 240, -.04, 324, .62)
    eye_y = key(f16, 162, .45, 240, -.02, 324, -.32)
    eye_z = key(f16, 162, 9.6, 240, 8.2, 324, 7.2)
    roll  = key(f16, 162, -4.5, 240, 1.0, 324, -3.0)
    cam((eye_x, eye_y, eye_z), (0., -.08, 0.), roll, 1.875 * (1.04 + .12 * t))

    rack_bg = 1.9 * sm(f16, 232, 258)
    bw_bg = 0.65 * sm(f16, 232, 258)

    # LAYER 1: Glowing Back Bar & Lit Bottles (Z = -3.2)
    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f16, 162, 12, z_from=-1.2, dof_from=1.6)
    layer3d('club_0_bg.png', -3.2, a1 * a_all, dx1, dy1, dz1, scale_mul=1.22, dof=0.9 + rack_bg + d1, bw=bw_bg, kind_id=10)

    # LAYER 2: REAL HUMAN NIGHTCLUB CROWD + SPARKLING CHANDELIER (Z = +0.25, HERO SHARP!)
    a2, dx2, dy2, dz2, rx2, _, d2 = stage_enter(f16, 168, 14, z_from=-1.0, y_from=-1.1, rx_from=-8., dof_from=2.0)
    layer3d('club_1_layer.png', 0.25, a2 * a_all, dx2, dy2, dz2, rx=rx2, scale_mul=1.06, dof=rack_bg * .6 + d2, bw=bw_bg * .7)

    # LAYER 3: Overhead 3D Hanging Pendant Lamp + Warm Volumetric Light Cone (Z = +1.05!)
    a3, dx3, dy3, dz3, _, _, d3 = stage_enter(f16, 173, 14, z_from=0.8, y_from=1.8, dof_from=1.6)
    vol_beam(T(dx3, 1.05 + dy3, 0.95 + dz3), 4.2, 5.2, 'ff9878', .20 * a3 * a_all)
    card(T(dx3, 3.55 + dy3, 1.10 + dz3), 2.1, 1.45, 'lamp_cut.png', 'ffffff', 23, a3 * a_all)

    # LAYER 4: Extreme Foreground Booth & Chandelier Bokeh (Z = +2.15!)
    a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f16, 178, 15, z_from=1.4, y_from=-1.5, dof_from=2.2)
    layer3d('club_2_layer.png', 2.15, a4 * a_all, dx4, dy4, dz4, scale_mul=1.08, dof=1.6 + d4)

    cam()
    dust(f16, .45, .24 * a_all, -.12 * t, .22 * t)

    # PART A (f170..238): Reference glossy ribbon pill '19 Maret 2013' + 'Hugo's Cafe, Yogyakarta'
    if 170 <= f16 < 246:
        out_p = sm(f16, 228, 246)
        mp = T(0., 2.48 + 2.0 * out_p, .28)
        ribbon_pill(mp, '19 Maret 2013', 3.25, .62, f16, 170, crimson, white, 'pill', dur=14.)
        if f16 >= 186:
            text(mp @ T(0., -.58, .05), "Hugo's Cafe, Yogyakarta", 2.95, .34, white, 'italic', dec(f16, 186, 200) * (1. - out_p) * a_all, .65)

    # PART B (f234..324): Taped Polaroid & Red Pen Oval ('Serka Heru Santoso') floating in 3D OVER the defocused live crowd!
    if f16 >= 234:
        pu = dec4(f16, 234, 250)
        pm = T(0., 0.35 + 1.4 * (1. - pu), .32 + 1.6 * (1. - pu)) @ R(22. * (1. - pu), -16. * (1. - pu), -3.5)
        shade(pm, 3.35, 4.00, .66 * pu * a_all)
        card(pm, 3.20, 3.85, 'v2_polaroid_cafe.png', 'ffffff', 23, sm(pu, 0., .35) * a_all)
        yellow_tag_wipe(T(0., -1.86, .40), 'PRAJURIT KOPASSUS TEWAS', 3.85, .44, f16, 252, dur=13.)
        if f16 >= 270:
            nu = dec4(f16, 270, 282)
            nm = T(0., -2.48, .42)
            soft(nm, 4.4, 1.0, '0d0c0e', .68 * nu * a_all)
            text(nm, 'Serka Heru Santoso', 3.15, .40, white, 'italic', nu * a_all, shadow=.5, kind_id=24)
            A['strength'].value = dec(f16, 276, 294)
            card(nm @ T(0., 0., .04), 3.72, 1.02, '', 'ee1c2a', 36, a_all)
            A['strength'].value = 0.


# =========================================================================
# S04 (324..468): SPINNING WOVEN FELT CIRCLE ON MUSTARD PAPER -> 3D CURVED DOSSIERS + TRANSFER ORDER!
# =========================================================================
def s04_felt_dossiers_3d(f, fade_out=1.0):
    f16 = q16(f)
    t = sm(f16, 324, 468)
    a_in = sm(f16, 316, 330)

    # PART A (f316..396): Spinning dark woven felt circle on wrinkled mustard kraft paper (DhXxC38INW1 T03!)
    if f16 < 398:
        zu = dec4(f16, 320, 340)
        ex_u = sm(f16, 384, 398)
        cam((0., 0., mix(3.6, 8.8, zu) - 2.2 * ex_u), (0., 0., 0.), mix(-20., 0., zu), 1.875)
        card(T(0., 0., -1.4), 9.6, 17.0, 'v3_paper_mustard.png', 'ffffff', 10, a_in * fade_out)
        card(T(0., 0., -0.2), 6.2, 6.2, 'v3_felt_circle.png', 'ffffff', 23, a_in * fade_out)
        # 4 Archival Suspect Mugshot Dossiers fanning inside the felt circle!
        for idx, (fn, cx, cy, rz, sf) in enumerate([
            ('v2_dossier_01.png', -1.05,  0.45, -10., 332),
            ('v2_dossier_02.png', -0.35, -0.10,  -3., 338),
            ('v2_dossier_03.png',  0.35,  0.35,   4., 344),
            ('v2_dossier_04.png',  1.05, -0.20,  11., 350),
        ]):
            if f16 < sf: continue
            du = dec4(f16, sf, sf + 10)
            dm = T(cx, cy - 0.8 * (1. - du), .10 + idx * .05) @ R(16. * (1. - du), -12. * (1. - du), rz)
            shade(dm, 1.48, 1.88, .58 * du * fade_out)
            card(dm, 1.42, 1.80, fn, 'ffffff', 23, sm(du, 0., .4) * fade_out)
        flat_pop_word(T(0.,  2.15, .32), '4 TERSANGKA', 3.35, .50, white, f16, 336, face='heavy', shadow=.45)
        flat_pop_word(T(0.,  1.62, .32), 'DITANGKAP',   3.10, .48, 'f4eb18', f16, 344, face='heavy', shadow=.45)
        flat_pop_word(T(0., -1.85, .32), 'POLDA DIY',   2.75, .42, white, f16, 356, face='heavy', shadow=.45)
    else:
        # PART B (f398..468): 3D Curved Official Transfer Order flying & flexing in 3D space over creased paper + Multiply Highlight!
        cam((mix(-.35, .35, sm(f16, 398, 468)), 0., mix(9.2, 8.2, sm(f16, 398, 468))), (0., 0., 0.), mix(-3., 2., sm(f16, 398, 468)), 1.875)
        card(T(0., 0., -1.6), 8.6, 15.2, 'v3_paper_creased.png', 'ffffff', 10, fade_out)
        tu = dec4(f16, 398, 418)
        tm = T(0., -.18 - 1.6 * (1. - tu), .35 + 1.2 * (1. - tu)) @ R(24. * (1. - tu), -18. * (1. - tu), -2.5 * (1. - tu))
        shade(tm, 3.72, 5.05, .64 * tu * fade_out)
        sheet(tm, 'doc_transfer_cebongan.png', 3.60, 4.92, (-1.1 * (1. - tu), 0.35 * (1. - tu), 0.08))
        if f16 >= 418:
            A['strength'].value = dec(f16, 418, 444)
            card(tm @ T(-.02, .51, .06), 3.04, .25, '', 'f4eb18', 35, .68 * fade_out)
            A['strength'].value = 0.
        yellow_tag_wipe(T(0., 2.75, .42), '22 MARET 2013  //  SEL A5', 3.95, .48, f16, 408, dur=13.)


# =========================================================================
# S05 (468..612): 3D TILTED POLITICAL MAP -> 4-LAYER 3D ARMED NIGHT SQUAD CHARACTERS RISING 1-BY-1!
# =========================================================================
def s05_map_squad_3d(f, fade_out=1.0):
    global smear
    f16 = q16(f)
    a_all = fade_out * (1. - sm(f16, 604, 620))
    if a_all <= .005: return

    # PART A (f468..548): 3D Tilted Monochrome Political Map (Cobalt Kartasura -> Crimson Sleman) + Red Convoy + Paper Puff!
    if f16 < 552:
        t_m = sm(f16, 468, 548)
        rt = ease(f16, 478, 536)
        pt = _map_pt(rt)
        cam((pt[0] * 0.85, pt[1] * 0.85 - 1.6, mix(8.6, 5.8, t_m)), (pt[0] * 0.9, pt[1] * 0.9, 0.), mix(-4.5, 3.5, t_m), 1.875)
        map_m = T(0., 0., 0.) @ R(-22., 0., 0.)
        card(map_m, 16.0, 12.0, 'v3_map_diy_jateng.png', 'ffffff', 10, a_all)
        A['strength'].value = rt
        draw(v4_route, map_m @ T(0., 0., .04), crimson, 22, '', a_all)
        A['strength'].value = 0.
        glow(map_m @ T(*pt), 1.5, 1.5, 'ff3824', .85 * a_all)
        if rt > 0.70:
            p_end = _map_pt(1.0)
            ra = sm(rt, 0.70, 1.0)
            card(map_m @ T(p_end[0], p_end[1], .08), 2.5 * ra, 2.5 * ra, '', crimson, 39, ra * a_all)
            puff_idx = int((f16 - 518) / 3.5) % 4
            card(map_m @ T(p_end[0], p_end[1], .10), 1.75 * ra, 1.75 * ra, f'v3_crumple_{puff_idx}.png', 'f2eee6', 23, .85 * ra * a_all)
        cam()
        yellow_tag_wipe(T(0., 2.48, .30), '00.15 WIB  //  42 KM', 3.45, .48, f16, 476, dur=13.)
        text(T(0., -2.55, .30), 'KARTASURA MENUJU SLEMAN', 3.45, .30, white, 'heavy', sm(f16, 480, 494) * a_all, shadow=.65, kind_id=24)
    else:
        # PART B (f552..620): 4-LAYER 3D ARMED NIGHT SQUAD CHARACTERS RISING 1-BY-1 UNDER STARRY SKY (R6 HERO 3D CHARACTER DEPTH!)
        ts = sm(f16, 552, 616)
        eye_x = key(f16, 552, -.55, 586, .0, 620, .58)
        eye_y = key(f16, 552, .35, 586, .02, 620, -.20)
        eye_z = key(f16, 552, 9.8, 586, 8.6, 620, 7.2)
        cam((eye_x, eye_y, eye_z), (0., -.10, 0.), mix(-4.0, 3.0, ts), 1.875 * (1.04 + .12 * ts))

        a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f16, 550, 10, z_from=-1.2, dof_from=1.4)
        layer3d('squad_0_bg.png', -3.6, a1 * a_all, dx1, dy1, dz1, scale_mul=1.24, dof=0.8 + d1, kind_id=10)

        a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f16, 554, 12, z_from=-1.0, y_from=-1.0, dof_from=1.8)
        layer3d('squad_1_layer.png', -1.2, a2 * a_all, dx2, dy2, dz2, scale_mul=1.12, dof=0.4 + d2)

        a3, dx3, dy3, dz3, rx3, _, d3 = stage_enter(f16, 559, 13, z_from=0.8, y_from=-1.45, rx_from=10., dof_from=2.0)
        layer3d('squad_2_layer.png', 0.45, a3 * a_all, dx3, dy3, dz3, rx=rx3, scale_mul=1.06, dof=d3)

        a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f16, 564, 13, z_from=1.4, y_from=-1.6, dof_from=2.2)
        layer3d('squad_3_layer.png', 2.05, a4 * a_all, dx4, dy4, dz4, scale_mul=1.08, dof=1.6 + d4)

        cam()
        dust(f16, .52, .28 * a_all, .16 * ts, -.20 * ts)
        blur_scramble_title(T(0., 2.38, .32), 'ROMBONGAN BERSENJATA', 4.15, .36, white, f16, 556, dur=18., face='heavy')
        yellow_tag_wipe(T(0., 1.82, .32), 'TIBA DI LAPAS CEBONGAN', 3.65, .42, f16, 566, dur=12.)


# =========================================================================
# S06 (612..896): 5-LAYER 3D PRISON CORRIDOR + REAL 3D NIGHT-VISION SOLDIER -> FLOATING 3D X-RAY SEL A5!
# =========================================================================
def s06_raid_xray_3d(f, fade_out=1.0):
    global redcast
    f16 = q16(f)
    t = sm(f16, 612, 896)
    a_in = sm(f16, 604, 622)
    xray_u = sm(f16, 756, 778)  # Corridor racks focus & darkens as 3D X-Ray Sel A5 floats forward!

    # Smooth 6-DOF 3D dolly down the prison corridor past the real NVG armed character, then holds for X-Ray Sel A5!
    eye_x = key(f16, 604, -.58, 700, .05, 780, .38, 896, .18)
    eye_y = key(f16, 604, .32, 700, -.02, 780, -.12, 896, .12)
    eye_z = key(f16, 604, 9.8, 700, 8.2, 780, 7.6, 896, 7.2)
    roll  = key(f16, 604, -4.2, 700, 1.5, 780, -1.8, 896, 0.8)
    cam((eye_x, eye_y, eye_z), (0., 0., 0.), roll, 1.875 * (1.04 + .10 * t))

    dof_x = 2.4 * xray_u
    bw_x  = 0.88 * xray_u

    # LAYER 1: Far Prison Corridor BG (Z = -3.4)
    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f16, 604, 13, z_from=-1.2, dof_from=1.6)
    layer3d('prison_0_bg.png', -3.4, a1 * a_in * fade_out, dx1, dy1, dz1, scale_mul=1.22, dof=0.9 + dof_x + d1, bw=bw_x, kind_id=10)

    # LAYER 2: Prison Cellblock Doors Midground (Z = -1.2)
    a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f16, 610, 14, z_from=-1.0, dof_from=1.8)
    layer3d('prison_1_mid.png', -1.2, a2 * a_in * fade_out, dx2, dy2, dz2, scale_mul=1.10, dof=0.4 + dof_x + d2, bw=bw_x)

    # LAYER 3: REAL 3D GREEN NIGHT-VISION ARMED SOLDIER CHARACTER INSIDE CORRIDOR (Z = +0.42, HERO SHARP!)
    # Enters 3rd on its own 3D plane, then fades gracefully back as the glowing X-Ray Sel A5 unfolds!
    nvg_a = (1.0 - xray_u * 0.88)
    a3, dx3, dy3, dz3, rx3, _, d3 = stage_enter(f16, 616, 15, x_from=-1.4, z_from=1.0, y_from=-0.9, rx_from=8., dof_from=2.2)
    layer3d('nvg_1_layer.png', 0.42, a3 * nvg_a * a_in * fade_out, dx3 - 0.15, dy3 - 0.35, dz3, rx=rx3, scale_mul=0.96, dof=d3 + dof_x)

    # LAYER 4: Prison Corridor FG Iron Frame Bokeh (Z = +2.15!)
    a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f16, 622, 16, z_from=1.4, dof_from=2.2)
    layer3d('prison_3_fg.png', 2.15, a4 * a_in * fade_out, dx4, dy4, dz4, scale_mul=1.08, dof=1.7 + d4, bw=bw_x)

    # Sweeping volumetric flashlight cone inside corridor!
    vol_beam(T(sin(f16 * .10) * .7, 1.1, -0.2) @ R(0., 0., sin(f16 * .10) * 14.), 3.4, 5.6, '98ffc2', .18 * nvg_a * a2 * fade_out)

    cam()
    # PART A Callouts (f638..758): Glossy red ribbon pills over the live 5-layer 3D raid corridor!
    if 638 <= f16 < 704:
        ribbon_pill(T(0., 2.48, .30), 'PETUGAS DILUMPUHKAN', 3.95, .58, f16, 638, crimson, white, 'pill', dur=13.)
    if 702 <= f16 < 764:
        ribbon_pill(T(0., 2.48, .30), 'CCTV DIAMBIL', 3.25, .60, f16, 702, crimson, white, 'pill', dur=13.)
        redcast = max(redcast, .34 * peak(f16, 708, 3.0) * fade_out)

    # PART B (f756..896): FLOATING 3D DARK HALFTONE X-RAY CUTAWAY OF 'SEL A5' HOVERING OVER DEFOCUSED CORRIDOR!
    if f16 >= 756:
        xu = dec4(f16, 756, 774)
        soft(T(0., 0., .08), 7.5, 13.0, '0c0e10', 0.68 * xu * fade_out)
        xm = T(0., 0.12 - 0.8 * (1. - xu), .14) @ R(18. * (1. - xu), -12. * (1. - xu), 0.) @ S(0.84 + 0.16 * xu)
        card(xm, 5.1, 9.0, 'v3_xray_sel_a5.png', 'ffffff', 23, sm(xu, 0., .4) * fade_out)
        pulse = 0.55 + 0.45 * sin(f16 * 0.35)
        glow(T(0.88, 0.72, 0.18), 1.45, 1.45, 'ff222c', (0.35 + 0.35 * pulse) * xu * fade_out)

        leader_callout((0.86, 0.58), (0.32, -0.25), (-1.70, -0.25), 'SEL A5 · 4 TAHANAN', 'ff3a44', f16, 774)

        # Volumetric spotlight cones projecting 2 suspect dossiers cleanly upward from Sel A5!
        if f16 >= 798:
            cu1 = dec4(f16, 798, 810)
            vol_beam(T(0.40, 1.58, 0.20) @ R(0., 0., 162.), 1.30, 1.65, 'd8dce4', .22 * cu1 * fade_out)
            card(T(-0.34, 2.22, 0.26) @ S(0.10 + 0.90 * cu1), 1.05, 1.32, 'v2_dossier_01.png', 'ffffff', 23, sm(cu1, 0., .35) * fade_out)
        if f16 >= 816:
            cu2 = dec4(f16, 816, 828)
            vol_beam(T(1.12, 1.58, 0.20) @ R(0., 0., 196.), 1.30, 1.65, 'd8dce4', .22 * cu2 * fade_out)
            card(T(1.06, 2.22, 0.26) @ S(0.10 + 0.90 * cu2), 1.05, 1.32, 'v2_dossier_02.png', 'ffffff', 23, sm(cu2, 0., .35) * fade_out)

        if f16 >= 836:
            yellow_tag_wipe(T(0., -3.02, .34), '4 TAHANAN TEWAS DI SEL A5', 4.15, .48, f16, 836, dur=14.)


# =========================================================================
# S07 (896..994): CLOUDY COTTON PAPER + 3D OVERHEAD MICROCASSETTE + LIVE WAVEFORM + RED TYPEWRITER!
# =========================================================================
def s07_cassette_tape(f, fade_out=1.0):
    global blur
    f16 = q16(f)
    oof = sm(f16, 978, 994)
    cam((0., 0., mix(9.0, 9.8, oof)), (0., 0., 0.), mix(0.0, 18.0, oof), 1.875)
    card(T(0., 0., -1.0), 8.2, 14.5, 'v3_paper_cotton.png', 'ffffff', 10, fade_out)

    su = dec4(f16, 900, 920)
    cm = T(mix(2.6, 0.0, su), mix(-3.2, -0.72, su), .12) @ R(0., 0., mix(-34., 0., su) + 8. * oof) @ S(1.0 - 0.12 * oof)
    card(cm, 2.75, 4.25, 'v3_prop_cassette.png', 'ffffff', 23, fade_out)

    if f16 >= 916:
        A['strength'].value = dec(f16, 916, 936)
        card(T(0., 1.65, .18) @ R(0., 0., 8. * oof), 3.35, .62, '', '26282a', 37, fade_out)
        A['strength'].value = 0.

    if f16 >= 922:
        full1 = '"15 menit. Empat nyawa'
        full2 = 'di balik jeruji."'
        n1 = min(len(full1), int((f16 - 922) * 0.68))
        n2 = min(len(full2), max(0, int((f16 - 952) * 0.68)))
        if n1 > 0:
            s1 = full1[:n1]
            text(T(0., 2.52, .20) @ R(0., 0., 8. * oof), s1, max(0.28, len(s1) * 0.155), .32, 'b41422', 'italic', fade_out, shadow=0, kind_id=0)
        if n2 > 0:
            s2 = full2[:n2]
            text(T(0., 2.14, .20) @ R(0., 0., 8. * oof), s2, max(0.28, len(s2) * 0.155), .32, 'b41422', 'italic', fade_out, shadow=0, kind_id=0)

    blur = max(blur, 0.0085 * oof)


# =========================================================================
# S08 (994..1048): SCRATCHED 16MM DARK FILM + FIXED-3D SCATTERED SERIF FLY-BACK!
# =========================================================================
def s08_scratched_serif(f, fade_out=1.0):
    f16 = q16(f)
    t = ease(f16, 994, 1046)
    cam((mix(-0.6, 0.0, t), mix(0.8, 0.0, t), mix(4.2, 10.4, t)), (0., 0., 0.), mix(-32.0, -3.0, t), 1.875)
    card(T(0., 0., -2.6), 11.5, 20.0, 'v3_film_scratched.png', 'ffffff', 10, fade_out)
    words = [
        ('Penyelidikan', -0.92,  1.55,  1.25, 1.95, .44),
        ('TNI AD',        0.65,  0.42,  0.30, 1.35, .48),
        ('membuka',      -1.02, -0.68, -0.45, 1.55, .42),
        ('fakta.',        0.92, -1.52, -0.95, 1.25, .44),
    ]
    for w_s, wx, wy, wz, ww, wh in words:
        glow(T(wx, wy, wz - .04), ww * 1.4, wh * 2.2, 'e8ecf4', .16 * fade_out)
        text(T(wx, wy, wz), w_s, ww, wh, white, 'italic', fade_out, shadow=.4, kind_id=0)


# =========================================================================
# S09 (1048..1142): 1-STEP WHITE FLASH + 3D CC PAGE TURN NEWSPAPER + 3-LINE HIGHLIGHT -> TORN-PAPER DISSOLVE!
# =========================================================================
def s09_newspaper_tear(f, fade_out=1.0):
    global iris
    f16 = q16(f)
    k = int(round(f))
    if k in (1048, 1049):
        iris = -5.0

    tear = ease(f16, 1114, 1142)
    if tear < 0.01:
        card(T(0., 0., -2.4), 9.5, 16.5, 'v3_film_scratched.png', '929498', 10, fade_out)
        # Hanging overhead studio pendant lamp casting cone onto the curled newspaper!
        vol_beam(T(0., 1.8, -1.2), 4.6, 5.4, 'fff0d6', .14 * fade_out)
        card(T(0., 3.85, -1.0), 2.1, 1.45, 'lamp_cut.png', 'ffffff', 23, fade_out)
    else:
        # Live 4-Layer Real Judge + Mahogany Courtroom directly UNDERNEATH the ragged torn-paper dissolve!
        layer3d('judge_0_bg.png', -3.2, fade_out, scale_mul=1.22, dof=1.6, bw=0.55, tint='c8c2b8', kind_id=10)
        layer3d('judge_1_layer.png', -0.9, fade_out, scale_mul=1.10, dof=0.6, bw=0.45)
        layer3d('judge_2_layer.png', 0.35, fade_out, scale_mul=1.05, dof=0.2, bw=0.35)
        soft(T(0., 0., 0.8), 7.2, 12.0, '0e1012', 0.45 * tear * fade_out)

    unroll = dec4(f16, 1050, 1076)
    nm = T(mix(2.6, 0.0, unroll), mix(-1.8, 0.0, unroll), .25 + 1.0 * tear) @ R(mix(22., 0., unroll), mix(-32., 0., unroll), mix(-24., -1.5, unroll)) @ S(1.0 + 0.12 * sm(f16, 1076, 1114) + 0.18 * tear)

    if tear < 0.01:
        hi3 = (f16 - 1074) / 10.0
        A['strength'].value = max(0., min(3.0, hi3))
        shade(nm, 4.35, 5.80, .68 * unroll * fade_out)
        draw(flex, nm @ S(4.25, 5.66, 1.), 'ffffff', 15, 'v3_newspaper_cebongan.png', fade_out, (-1.6 * (1. - unroll), 0.35 * (1. - unroll), 0.06, 1))
        A['strength'].value = 0.
        if f16 >= 1090:
            A['strength'].value = dec(f16, 1090, 1106)
            card(nm @ T(-0.22, 1.72, .08), 3.35, .64, '', 'cc1422', 36, fade_out)
            A['strength'].value = 0.
    else:
        texture('v3_tear_mask.png').use(1)
        A['strength'].value = tear * 1.08
        draw(quad, nm @ S(4.25, 5.66, 1.), 'ffffff', 38, 'v3_newspaper_cebongan.png', fade_out)
        A['strength'].value = 0.


# =========================================================================
# S10 (1142..1346): 5-LAYER 3D COURTROOM + REAL 3D JUDGE + FLOATING 3D MAHOGANY GAVEL + 12-NODE VERDICT MATRIX!
# =========================================================================
def s10_court_verdict_3d(f, fade_out=1.0):
    f16 = q16(f)
    t = sm(f16, 1142, 1346)
    desat = 0.65 * sm(f16, 1185, 1220)

    # Rich 6-DOF 3D camera orbiting the REAL JUDGE AT THE BENCH & floating 3D foreground Gavel!
    eye_x = key(f16, 1142, -.55, 1240, .02, 1346, .52)
    eye_y = key(f16, 1142, .32, 1240, .0, 1346, -.22)
    eye_z = key(f16, 1142, 9.4, 1240, 8.3, 1346, 7.6)
    cam((eye_x, eye_y, eye_z), (0., .04, 0.), mix(-3.2, 2.2, t), 1.875 * (1.04 + .08 * t))

    # LAYER 1: Courtroom Wood Paneling BG (Z = -3.4)
    layer3d('judge_0_bg.png', -3.4, fade_out, scale_mul=1.22, dof=1.6 + 1.0 * desat, bw=0.5 + 0.4 * desat, tint='a6a098', kind_id=10)
    # LAYER 2: REAL JUDGE & BENCH MIDGROUND (Z = -0.9)
    layer3d('judge_1_layer.png', -0.9, fade_out, scale_mul=1.10, dof=0.5 + 1.0 * desat, bw=0.4 + 0.45 * desat)
    # LAYER 3: REAL JUDGE HERO PLANE (Z = +0.35, crisp before racking focus to verdict matrix!)
    layer3d('judge_2_layer.png', 0.35, fade_out, scale_mul=1.06, dof=0.15 + 1.1 * desat, bw=0.35 + 0.45 * desat)
    # LAYER 4: Overhead Studio Lamp + Volumetric Cone (Z = +1.05)
    vol_beam(T(0., 1.2, 1.05), 4.4, 5.2, 'ffe8c4', .16 * fade_out)
    card(T(0., 3.65, 1.12), 2.0, 1.4, 'lamp_cut.png', 'ffffff', 23, fade_out)
    # LAYER 5: EXTREME FOREGROUND 3D MAHOGANY JUDGE'S GAVEL RISING CLEANLY AT BOTTOM BOKEH (Z = +1.85, zero overlap!)
    gu = dec4(f16, 1146, 1168)
    layer3d('gavel_2_layer.png', 1.85, sm(gu, 0., .4) * fade_out * 0.90, dx=0.20, dy=-3.12 - 1.4 * (1. - gu), scale_mul=0.62, dof=1.1 + 0.7 * desat)

    soft(T(0., 0.10, 2.0), 7.4, 7.6, '0e1014', (0.38 + 0.36 * desat) * fade_out)
    cam()

    # 12-NODE GLOWING X-RAY VERDICT MATRIX FLOATING CLEANLY IN 3D SPACE OVER THE REAL JUDGE & GAVEL!
    hu = dec4(f16, 1146, 1162)
    card(T(0., 2.58, .22) @ S(0.92 + 0.08 * hu), 4.55, 1.05, 'v3_verdict_header.png', 'ffffff', 23, hu * fade_out)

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
        if f16 < sf: continue
        nu = dec4(f16, sf, sf + 10)
        sz_n = (0.78 if is_main else 0.48) * (0.25 + 0.75 * nu)
        glow(T(nx, ny, .20), sz_n * 2.2, sz_n * 2.2, ncol, (0.48 if is_main else 0.30) * nu * fade_out)
        card(T(nx, ny, .24), sz_n, sz_n, '', ncol, 0, 0.96 * fade_out)
        text(T(nx, ny, .28), nlbl, sz_n * 0.85, (0.22 if is_main else 0.14), 'ffffff' if is_main else '16181c', 'heavy', nu * fade_out, shadow=0, kind_id=0)

    if f16 >= 1188:
        text(T(0., 0.68, .28), 'UCOK (11T)   ·   SUGENG (8T)   ·   KODIK (6T)   [DIPECAT]', 4.25, .16, 'f4eb18', 'mono', sm(f16, 1188, 1200) * fade_out, shadow=.6, kind_id=0)
    if f16 >= 1230:
        text(T(0., -1.20, .28), '9 PERSONEL LAINNYA: 4 BLN 20 HR – 1 THN 9 BLN', 3.95, .16, 'd8dce4', 'mono', sm(f16, 1230, 1242) * fade_out, shadow=.6, kind_id=0)

    if f16 >= 1246:
        yellow_tag_wipe(T(0., -1.94, .32), 'EKSEKUTOR UTAMA: 11 TAHUN', 4.15, .52, f16, 1246, dur=14.)
    if f16 >= 1280:
        vu = dec4(f16, 1280, 1294)
        text(T(0., -2.60, .32), '& DIPECAT DARI TNI', 3.10, .34, white, 'heavy', vu * fade_out, shadow=.65, kind_id=24)
        A['strength'].value = dec(f16, 1288, 1306)
        card(T(0., -2.60, .36), 4.30, .96, '', 'e81c28', 36, fade_out)
        A['strength'].value = 0.


# =========================================================================
# S11 (1346..1470): 2-STEP NEG/CYAN STROBE -> 5-LAYER 3D TUGU JOGJA + SWEEPING 3D IRON BARS + ixtaworks!
# =========================================================================
def s11_finale_bars_3d(f, fade_out=1.0):
    global iris
    f16 = q16(f)
    k = int(round(f))
    if k in (1346, 1347):
        iris = -3.0
    elif k in (1348, 1349):
        iris = -4.0

    t2 = sm(f16, 1346, 1470)
    cam((mix(0.45, -0.25, t2), mix(0.20, -0.05, t2), mix(7.4, 9.6, t2)), (0., 0., 0.), mix(3.2, 0.0, t2), 1.875)

    # 4-Layer Monumen Tugu Yogyakarta Monochrome + 5th Layer: Sweeping 3D Iron Prison Bars in extreme FG Z=+1.85!
    layer3d('jogja_0_bg.png', -3.4, fade_out, scale_mul=1.24, dof=1.8, bw=0.95, tint='a6aab2', kind_id=10)
    layer3d('jogja_1_mid.png', -1.5, fade_out * .88, scale_mul=1.14, dof=0.9, bw=0.95, tint='a2a6ae')
    layer3d('jogja_2_hero.png', 0.20, fade_out * .94, scale_mul=1.06, dof=0.25, bw=0.95, tint='c2c6ce')
    layer3d('jogja_3_fg.png', 1.65, fade_out * .82, scale_mul=1.08, dof=1.6, bw=0.95, tint='8a8e96')

    # Layer 5: 3D Vertical Iron Prison Bars sweeping physically across foreground Z = +1.90!
    bar_u = dec4(f16, 1348, 1384)
    for bi in range(7):
        bx = -2.7 + bi * 0.90 + 1.6 * (1. - bar_u)
        card(T(bx, 0., 1.90), .15, 11.5, '', '06070a', 0, .58 * bar_u * fade_out)

    soft(T(0., 0.30, 2.05), 7.2, 5.6, '0d0f12', 0.72 * fade_out)
    cam()

    blur_scramble_title(T(0.,  1.05, .28), 'TRAGEDI',  3.25, .64, white,   f16, 1352, dur=18., face='heavy')
    blur_scramble_title(T(0.,  0.34, .28), 'CEBONGAN', 3.75, .68, crimson, f16, 1362, dur=18., face='heavy')
    if f16 >= 1380:
        text(T(0., -0.36, .28), 'Ujian terbesar hukum', 3.10, .38, white, 'italic', dec(f16, 1380, 1396) * fade_out, shadow=.6, kind_id=0)
    if f16 >= 1404:
        text(T(0., -0.84, .28), 'di balik jeruji.', 2.45, .40, 'f4eb18', 'italic', dec(f16, 1404, 1420) * fade_out, shadow=.6, kind_id=0)
    if f16 >= 1418:
        bu = dec4(f16, 1418, 1430)
        bm = T(0., -2.18, .32) @ S(0.65 + 0.35 * bu)
        card(bm, 2.55, .56, '', 'f4f2ec', 0, 0.96 * bu * fade_out)
        text(bm @ T(0., .01, .04), 'ixtaworks', 1.85, .28, '141416', 'pill', bu * fade_out, shadow=0, kind_id=0, track=10)
