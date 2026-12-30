# TRAGEDI LAPAS CEBONGAN YOGYAKARTA (V2 — 100% ORIGINAL VOX × MULTI-LAYER 3D DIORAMA)
# ZERO template cloning from Bangladesh Bank Heist!
# 10 bespoke visual worlds alternating across 7 surface polarities, all locked to audio/master_audio.wav (49.00s / 1470f).

sections = [
 (70,   'cold_open_cctv'),     # 0.00-2.33s  "23 Maret 2013." — 2x2 Night-Vision CCTV Quad Wall -> 3D push into CAM 02 + channel glitches!
 (222,  'tugu_stopwatch'),     # 2.33-7.40s  "Dini hari di Sleman... ditembus hanya dalam 15 menit." — 4-Layer Tugu Jogja + Live 3D Ticking Stopwatch!
 (422,  'timeline_rewind'),    # 7.40-14.07s "Semuanya berawal 4 hari sebelumnya. 19 Maret, di Hugo's Cafe..." — BRIGHT ARCHIVAL PAPER + Rewinding 3D Timeline + Taped Polaroid!
 (590,  'emerald_dossiers'),   # 14.07-19.67s "Empat tersangka ditangkap polisi, 22 Maret dipindahkan..." — EMERALD BAIZE + 4-Card 3D Manila Dossier Fan + Transfer Slip!
 (740,  'merapi_radar_map'),   # 19.67-24.67s "Tapi tengah malam berikutnya... Kartasura menuju Sleman." — 3D Esri Mount Merapi Map + Tactical Radar Sweep + 45deg Aerial PiP!
 (922,  'corridor_blueprint'), # 24.67-30.73s "Petugas dilumpuhkan, CCTV diambil, di balik Sel A5..." — 4-Layer Prison Corridor -> Royal-Blue 3D Architectural Blueprint of Sel A5!
 (998,  'polarity_beats'),     # 30.73-33.27s "15 menit. Empat nyawa di balik jeruji." — High-Impact Yellow <-> Charcoal 1f Polarity Slit-Mask Typography!
 (1102, 'press_comet_board'),  # 33.27-36.73s "Penyelidikan TNI AD akhirnya membuka fakta mengejutkan." — 3-Column Color Press Wall -> 4-Sheet Forensic 3D Board w/ Comet Trails!
 (1346, 'court_verdict_viz'),  # 36.73-44.87s "12 prajurit diseret ke Mahmil II-11... 11 tahun penjara & dipecat." — 4-Layer Mahogany Courtroom + 3D Vox 12-Defendant Verdict Bar Chart!
 (1470, 'editorial_finale'),   # 44.87-49.00s "Tragedi Cebongan, ujian terbesar hukum di balik jeruji." — 3D Sweeping Iron-Bar Shadows + Silver Monochrome Jogja + Frosted Glass Pill!
]

# Smooth overlapping dual-scene 3D blend windows (zero basic radial zoom-blur cuts!)
overlaps = [
 ('cold_open_cctv',     'tugu_stopwatch',      64,   82),
 ('tugu_stopwatch',     'timeline_rewind',    216,  230),
 ('timeline_rewind',    'emerald_dossiers',   416,  432),
 ('emerald_dossiers',   'merapi_radar_map',   584,  600),
 ('merapi_radar_map',   'corridor_blueprint', 734,  750),
 ('polarity_beats',     'press_comet_board',  992, 1008),
 ('press_comet_board',  'court_verdict_viz', 1096, 1114),
 ('court_verdict_viz',  'editorial_finale',  1338, 1358),
]

fast_windows = [(a - 6, b + 8) for _, _, a, b in overlaps] + [(0, 22), (245, 315), (435, 515), (620, 725), (822, 865), (922, 996), (1035, 1075), (1215, 1280)]

# Geodesic route ribbon on 3200x2400 Esri Jogja-Solo satellite plane (Kartasura -> Lapas Cebongan)
def _route_pt(t):
    p0 = np.array([(0.803 - 0.5) * 17.6, (0.5 - 0.141) * 13.2, 0.06])
    p1 = np.array([(0.520 - 0.5) * 17.6, (0.5 - 0.560) * 13.2, 0.56])
    p2 = np.array([(0.222 - 0.5) * 17.6, (0.5 - 0.587) * 13.2, 0.06])
    u = 1.0 - t
    return u * u * p0 + 2.0 * u * t * p1 + t * t * p2

def _route_ribbon():
    def fn(u, v):
        pts = np.array([_route_pt(float(tt)) for tt in u.flat]).reshape((*u.shape, 3))
        tang = np.array([_route_pt(min(1.0, float(tt) + 0.01)) - _route_pt(max(0.0, float(tt) - 0.01)) for tt in u.flat]).reshape((*u.shape, 3))
        perp = np.stack([-tang[:, :, 1], tang[:, :, 0], np.zeros_like(tang[:, :, 2])], axis=-1)
        nrm = np.maximum(1e-6, np.linalg.norm(perp, axis=-1, keepdims=True))
        pts = pts + (perp / nrm) * ((v - 0.5)[:, :, None] * 0.16)
        return pts[:, :, 0], pts[:, :, 1], pts[:, :, 2]
    return grid(160, 4, fn)

cebongan_route = _route_ribbon()


# =========================================================================
# S01 (0..70): COLD OPEN — 3D 4-CAMERA SECURITY CCTV QUAD MONITOR WALL!
# =========================================================================
def cold_open_cctv(f, fade_out=1.0):
    global flash, smear, blur, redcast
    t = sm(f, 0, 70)
    push = sm(f, 52, 80)
    a_all = fade_out * (1. - sm(f, 66, 80))
    if a_all <= .005: return
    if fade_out >= .99:
        card(T(0., 0., -3.5), 11., 18., 'tex_paper_dark.png', '242d29', 10, a_all)

    # 3D Camera starts slightly pitched/angled over the 2x2 CCTV monitor bank, then pushes smoothly INTO CAM 02!
    eye_x = key(f, 0, -.52, 34, .12, 62, .98, 80, 1.38)
    eye_y = key(f, 0, .30, 34, -.04, 62, .95, 80, 1.40)
    eye_z = key(f, 0, 10.1, 36, 8.6, 62, 6.0, 80, 3.6)
    roll  = key(f, 0, -4.5, 36, 1.2, 68, -2.0, 80, -3.5)
    cam((eye_x, eye_y, eye_z), (mix(0., 1.25, push), mix(0., 1.30, push), 0.), roll, 1.875)

    # 4 SEPARATE 3D CCTV MONITOR SCREENS ENTERING 1-BY-1 AT STAGGERED Z-PLANES!
    # CAM 01 & 02 start pre-rolled (-6, -2) so frame 0 opens with instant live green-phosphor hook (zero black f0)!
    cams = [
        (-6, -1.36,  1.62, -0.35, 'plate_jogja.png',  'CAM 01  GERBANG',  28),
        (-2,  1.36,  1.62,  0.10, 'plate_prison.png', 'CAM 02  BLOK A',   999),  # stays live as camera dives in!
        ( 3, -1.36, -1.62, -0.15, 'plate_cafe.png',   'CAM 03  HALAMAN',  38),
        ( 7,  1.36, -1.62,  0.25, 'plate_prison.png', 'CAM 04  SEL A5',   46),
    ]
    for st, cx, cy, cz, tex, lbl, cut_f in cams:
        ea, dx, dy, dz, rx, _, edof = stage_enter(f, st, 12, z_from=-1.6, y_from=-.4, rx_from=12., dof_from=1.6)
        if ea <= .005: continue
        lost = sm(f, cut_f, cut_f + 4) if cut_f < 900 else 0.
        cm = T(cx + dx, cy + dy, cz + dz) @ R(rx, (1. - ea) * -14., 0.)
        # Dark monitor bezel backing
        card(cm @ T(0., 0., -.03), 2.58, 2.58, '', '0a0e0c', 0, ea * a_all)
        # Live green-phosphor CCTV shader (kind=31) switching to snow static when lost!
        A['strength'].value = lost
        A['rack'].value = edof
        card(cm, 2.46, 2.46, tex, 'ffffff', 31, ea * a_all)
        A['strength'].value = 0.; A['rack'].value = 0.
        # Monitor HUD text (padded inside bezel)
        text(cm @ T(-.34, .98, .04), lbl, 1.48, .17, 'd8ffdc' if lost < .5 else 'ff4248', 'mono', ea * a_all, .5, kind_id=0)
        if lost > .5:
            card(cm @ T(0., 0., .04), 1.80, .40, '', 'b80c18', 0, .88 * a_all)
            text(cm @ T(0., 0., .06), 'SIGNAL LOST', 1.56, .22, white, 'mono', a_all, 0, kind_id=0)
        else:
            # Blinking crimson REC indicator
            if int(f / 8) % 2 == 0:
                card(cm @ T(.96, .98, .05), .16, .16, '', 'ff2430', 3, ea * a_all)
            sec = 57 + int(f / 20)
            ts = f"00:14:{sec:02d}" if sec < 60 else f"00:15:{sec-60:02d}"
            text(cm @ T(.46, -.98, .04), ts, 1.08, .17, '9dffaa', 'mono', ea * a_all, .4, kind_id=0)

    cam()
    # Clean bold stamped date bar floating cleanly across the horizontal divider gap (y=0)!
    if f >= 6:
        du = dec4(f, 6, 18)
        dm = T(0., 0.0 - .2 * push, .55 + 2.0 * push) @ S(1.0 + .35 * push)
        card(dm, 4.55 * du, .90, '', '0c0e10', 0, .92 * du * a_all)
        card(dm @ T(0., .44, .02), 4.55 * du, .05, '', crimson, 0, du * a_all)
        card(dm @ T(0., -.44, .02), 4.55 * du, .05, '', crimson, 0, du * a_all)
        flat_pop_word(dm @ T(0., .08, .04), '23 MARET 2013', 3.75, .50, white, f, 8, face='heavy', shadow=.45)
        text(dm @ T(0., -.26, .04), 'LAPAS KLAS IIB CEBONGAN  //  SLEMAN', 3.20, .17, 'fdec18', 'mono', sm(f, 16, 26) * a_all, 0, kind_id=0)
    redcast = max(redcast, .28 * peak(f, 46, 3.0) * a_all)


# =========================================================================
# S02 (70..222): 4-LAYER TUGU YOGYAKARTA NIGHT DIORAMA + LIVE 3D TICKING STOPWATCH!
# =========================================================================
def tugu_stopwatch(f, fade_out=1.0):
    global flash, smear, blur
    t = sm(f, 70, 222)
    exit_u = sm(f, 214, 228)
    a_all = fade_out * (1. - exit_u)
    if a_all <= .005: return

    eye_x = key(f, 64, -.68, 120, -.12, 178, .28, 228, .72)
    eye_y = key(f, 64, .52, 120, .08, 178, -.16, 228, .15)
    eye_z = key(f, 64, 9.6, 120, 8.9, 178, 8.2, 228, 7.4)
    roll  = key(f, 64, 4.5, 120, 0.8, 178, -1.8, 228, 3.0)
    cam((eye_x, eye_y, eye_z), (-.05 * t, .04, 0.), roll, 1.875 * (1.04 + .14 * t))

    # 4 SEPARATED LAYERS OF MONUMEN TUGU YOGYAKARTA ENTERING 1-BY-1!
    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 64, 14, z_from=-1.2, y_from=.3, dof_from=1.6)
    layer3d('jogja_0_bg.png', -3.6, a1 * a_all, dx1, dy1, dz1, scale_mul=1.22, dof=1.0 + d1, kind_id=10)

    a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, 69, 15, z_from=-1.0, y_from=-1.1, dof_from=1.8)
    layer3d('jogja_1_mid.png', -1.6, a2 * a_all, dx2, dy2, dz2, scale_mul=1.12, dof=0.55 + d2)

    a3, dx3, dy3, dz3, rx3, _, d3 = stage_enter(f, 74, 16, z_from=-1.3, y_from=-1.55, rx_from=-8., dof_from=2.1)
    layer3d('jogja_2_hero.png', 0.25, a3 * a_all, dx3, dy3, dz3, rx=rx3, scale_mul=1.06, dof=d3)

    a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 79, 17, z_from=1.5, y_from=-1.75, dof_from=2.3)
    layer3d('jogja_3_fg.png', 2.10, a4 * a_all, dx4, dy4, dz4, scale_mul=1.08, dof=1.7 + d4)

    cam()
    dust(f, .38, .18 * a_all, .12 * t, -.18 * t)

    # Subtle minimalist editorial location tag at top (f70..146)
    if 70 <= f < 150:
        u = dec4(f, 70, 84); out = sm(f, 134, 150)
        m = T(0., 2.28 + 1.8 * out, .22)
        soft(m, 5.8, 1.5, '080a0e', .65 * u * (1. - out) * a_all)
        text(m @ T(0., .18, 0.), 'SLEMAN, YOGYAKARTA', 3.55, .38, white, 'pill', u * (1. - out) * a_all, .65, track=12)
        text(m @ T(0., -.28, 0.), 'Dini hari  //  00.15 WIB', 2.25, .28, 'fdec18', 'mono', dec(f, 76, 90) * (1. - out) * a_all, .5)

    # UNIQUE VISUAL METAPHOR: Live Ticking 3D Digital Stopwatch counting rapidly 00:00 -> 15:00!
    if f >= 134:
        su = dec4(f, 134, 152)
        out2 = sm(f, 210, 224)
        # Count smoothly from 00:00 up to 15:00 by f196!
        ct = ease(f, 140, 198)
        mins = min(15, int(ct * 15.99))
        secs = 0 if mins >= 15 else int((ct * 15.0 * 60) % 60)
        clock_str = f"{mins:02d}:{secs:02d}"
        sm_m = T(0., 2.15 + 2.2 * out2, .30) @ R(0., -6. * (1. - su), 0.) @ S(.88 + .12 * su)
        soft(sm_m, 6.2, 2.8, '0a080c', .76 * su * (1. - out2) * a_all)
        glow(sm_m, 4.6, 2.2, crimson if mins >= 15 else 'ff9428', (.24 + .14 * (mins >= 15)) * su * (1. - out2) * a_all)
        text(sm_m @ T(0., .58, 0.), 'PINTU BESI DITEMBUS DALAM', 3.05, .22, 'e0dcd4', 'mono', su * (1. - out2) * a_all, .45)
        text(sm_m @ T(0., -.08, .05), clock_str, 3.35, .92, crimson if mins >= 15 else 'fdec18', 'heavy', su * (1. - out2) * a_all, .75)
        if f >= 194:
            text(sm_m @ T(0., -.74, .06), 'MENIT.', 1.45, .30, white, 'pill', dec(f, 194, 204) * (1. - out2) * a_all, .55, track=24)


# =========================================================================
# S03 (222..422): BRIGHT ARCHIVAL DRAFTING PAPER POLARITY FLIP + REWINDING 3D TIMELINE + TAPED POLAROID!
# =========================================================================
def timeline_rewind(f, fade_out=1.0):
    global flash, smear, blur
    t = sm(f, 222, 422)
    a_all = fade_out * (1. - sm(f, 416, 430))
    if a_all <= .005: return
    # Smooth vertical slide-up reveal of bright archival paper directly over dark Jogja night!
    slide_in = dec4(f, 216, 232)
    paper_y = -9.9 * (1. - slide_in)

    # Subtle 3D drafting desk orbit over BRIGHT ARCHIVAL PAPER (huge visual contrast!)
    eye_x = key(f, 222, -.35, 315, .05, 422, .45)
    eye_y = key(f, 222, .25, 315, -.05, 422, -.30)
    eye_z = key(f, 222, 9.4, 315, 8.7, 422, 8.2)
    cam((eye_x, eye_y, eye_z), (0., 0., 0.), mix(-2.2, 2.0, t), 1.875)

    # LAYER 1: Bright tactile archival paper (Z = -1.6) + subtle warm drafting rules
    card(T(0., paper_y, -1.6), 7.6, 13.5, 'tex_paper_light.png', 'f2eee4', 10, a_all)
    # Fine horizontal drafting grid lines on paper
    for gy in [-2.8, -1.4, 0.0, 1.4, 2.8]:
        card(T(0., paper_y + gy, -1.52), 7.2, .014, '', 'b8b0a2', 0, .42 * a_all)

    # LAYER 2: HORIZONTAL 3D TIMELINE AXIS REWINDING BACKWARD FROM 23 MARET -> 19 MARET!
    # Smooth S-curve whip pan from X(23 MAR) back to X(19 MAR) between f234 and f292!
    rewind_u = ease(f, 234, 294)
    axis_x = mix(-7.4, 0.0, rewind_u)  # 19 MAR ends dead center x=0 with wide 1.85 spacing (zero overlap!)
    ty = 2.65 + paper_y
    # Main dark graphite timeline ruler bar (Z = -0.5)
    card(T(0., ty, -0.50), 7.8, .045, '', '1e1b18', 0, .88 * slide_in * a_all)
    # 5 Date ticks spaced 1.85 units apart: 19 MAR (x=0), 20 MAR (1.85), 21 MAR (3.70), 22 MAR (5.55), 23 MAR (7.40)
    dates = [('19 MAR', 0.0, True), ('20 MAR', 1.85, False), ('21 MAR', 3.70, False), ('22 MAR', 5.55, False), ('23 MAR', 7.40, False)]
    for lbl, ox, is_target in dates:
        px = axis_x + ox
        if abs(px) > 3.6: continue
        # Tick bar
        card(T(px, ty, -0.46), .055, .36 if is_target else .22, '', crimson if is_target else '24201c', 0, a_all)
        # Yellow highlight badge behind target 19 MAR once settled!
        if is_target and f >= 284:
            hu = dec4(f, 284, 298)
            card(T(px, ty + .52, -0.44), 1.56 * hu, .48, '', 'fdec18', 0, .92 * hu * a_all)
        text(T(px, ty + .52, -0.40), lbl, 1.24 if is_target else 0.86, .28 if is_target else .19,
             crimson if is_target else '4a443e', 'heavy' if is_target else 'mono', a_all, 0, kind_id=0)
    if f >= 230:
        text(T(0., ty + 1.12, -0.42), '4 HARI SEBELUMNYA  //  KILAS BALIK', 3.65, .20, '5a5248', 'mono', dec(f, 230, 245) * a_all, 0, kind_id=0)

    # LAYER 3 (f296+): TAPED CRIME-SCENE POLAROID OF HUGO'S CAFE DROPPING ONTO DRAFTING PAPER IN 3D!
    if f >= 294:
        pu = dec4(f, 294, 316)
        # Drops down from camera Z=+2.6 onto Z=+0.25 with realistic card tilt & drop shadow!
        pm = T(0., -0.35 + 1.25 * (1. - pu) + paper_y, 0.25 + 2.4 * (1. - pu)) @ R(26. * (1. - pu), -16. * (1. - pu), -4.5 + 2.0 * pu)
        shade(pm, 3.85, 4.55, .58 * pu * a_all)
        card(pm, 3.65, 4.35, 'v2_polaroid_cafe.png', 'ffffff', 23, sm(pu, 0., .35) * a_all)
        # Red string + crimson pushpin connecting '19 MAR' on the timeline down to the top of the Polaroid!
        if f >= 312:
            su = dec4(f, 312, 326)
            card(T(0., 2.25 - .35 * su + paper_y, 0.35), .035, 1.15 * su, '', crimson, 0, .92 * a_all)
            card(T(0., 2.65 + paper_y, 0.38), .22, .22, '', crimson, 3, a_all)

    # LAYER 4 (f356+): Bold dark archival ink callout stamped below Polaroid on "seorang prajurit Kopassus tewas dikeroyok"!
    if f >= 356:
        ku = dec4(f, 356, 372)
        bm = T(0., -3.05 + paper_y, .45) @ R(0., 0., -1.5)
        card(bm, 4.65 * ku, .92, '', '191614', 0, .95 * ku * a_all)
        flat_pop_word(bm @ T(0., .16, .04), 'SERKA HERU SANTOSO', 3.75, .32, 'fdec18', f, 362, face='heavy', shadow=0)
        flat_pop_word(bm @ T(0., -.20, .04), 'TEWAS DIKEROYOK', 3.15, .28, white, f, 386, face='heavy', shadow=0)

    cam()


# =========================================================================
# S04 (422..590): EMERALD-GREEN BAIZE EVIDENCE TABLE + 4-CARD 3D MANILA DOSSIER FAN!
# =========================================================================
def emerald_dossiers(f, fade_out=1.0):
    global flash, smear, blur
    t = sm(f, 422, 590)
    a_all = fade_out * (1. - sm(f, 582, 598))
    if a_all <= .005: return
    # Asymmetric 60%-jump horizontal slide reveal onto rich Emerald Baize felt (Dgm-Q8youTK A09 signature!)
    sl = dec4(f, 416, 430)
    slide_x = 6.4 * (1. - sl)

    eye_x = key(f, 422, -.45, 505, .05, 590, .48)
    eye_y = key(f, 422, .35, 505, .0, 590, -.28)
    eye_z = key(f, 422, 9.6, 505, 8.8, 590, 8.3)
    cam((eye_x, eye_y, eye_z), (0., 0., 0.), mix(-3.5, 2.5, t), 1.875)

    # LAYER 1: Rich textured Emerald Green Baize felt tabletop (Z = -1.8)
    card(T(slide_x, 0., -1.8), 8.2, 14.5, 'tex_emerald_baize.png', 'd6e8dc', 10, a_all)
    # Warm overhead table lamp pool on the felt
    glow(T(slide_x, .4, -1.72), 6.2, 7.5, 'ffe8b8', .16 * a_all)

    # LAYERS 2..5 (f422+): 4 SEPARATED 3D MANILA SUSPECT DOSSIERS FANNING OUT 1-BY-1 ACROSS 4 Z-PLANES!
    # At f488 ("22 Maret dipindahkan..."), the 4 folders fan neatly outward to reveal the Official Transfer Order!
    spread = ease(f, 488, 520)
    cards = [
        ('v2_dossier_01.png', 422, -1.42,  1.45, -0.30, -14., -2.65,  2.15),
        ('v2_dossier_02.png', 428, -0.48,  0.55,  0.00,  -5.,  2.65,  2.05),
        ('v2_dossier_03.png', 434,  0.48, -0.35,  0.30,   5., -2.65, -2.05),
        ('v2_dossier_04.png', 440,  1.42, -1.25,  0.60,  14.,  2.65, -2.15),
    ]
    for fn, sf, x0, y0, z0, rz0, x_sp, y_sp in cards:
        if f < sf: continue
        u = dec4(f, sf, sf + 16)
        cx = mix(x0, x_sp, spread) + (1. - u) * 3.8 * (1 if x0 >= 0 else -1) + slide_x
        cy = mix(y0, y_sp, spread) - (1. - u) * 2.2
        cz = z0 - 0.8 * spread + 1.4 * (1. - u)
        cm = T(cx, cy, cz) @ R(18. * (1. - u), -22. * (1. - u), rz0 + 8. * spread * (1 if x0 >= 0 else -1)) @ S(1.0 - .18 * spread)
        shade(cm, 2.35, 2.95, .62 * u * a_all)
        card(cm, 2.25, 2.85, fn, 'ffffff', 23, sm(u, 0., .35) * a_all)

    # Top title banner during 4-card fan
    if 426 <= f < 504:
        ou = sm(f, 486, 504)
        text(T(slide_x, 3.05 + 1.2 * ou, .75), '4 TERSANGKA DITANGKAP', 3.95, .42, white, 'heavy', dec(f, 426, 440) * (1. - ou) * a_all, .68)

    # LAYER 6 (f492+): OFFICIAL BERITA ACARA PEMINDAHAN RISING CENTER-STAGE WITH YELLOW MULTIPLY HIGHLIGHT!
    if f >= 490:
        tu = dec4(f, 492, 518)
        tm = T(slide_x, -.10 - 1.8 * (1. - tu), .72 + 1.2 * (1. - tu)) @ R(22. * (1. - tu), -14. * (1. - tu), -2.5 * (1. - tu))
        shade(tm, 3.75, 5.10, .74 * tu * a_all)
        sheet(tm, 'doc_transfer_cebongan.png', 3.65, 4.98, (-.28 * (1. - tu), .22 * (1. - tu), .08))
        # Animated yellow highlighter sweeping dead-center over 'LAPAS KLAS IIB CEBONGAN, SLEMAN'!
        if f >= 522:
            hi = dec(f, 522, 550)
            A['strength'].value = hi
            card(tm @ T(-.02, .51, .06), 3.04, .25, '', 'fdec18', 35, .60 * a_all)
            A['strength'].value = 0.
        if f >= 518:
            ribbon_pill(tm @ T(0., 2.82, .12), '22 MARET 2013', 3.15, .58, f, 518, crimson, white, 'pill', dur=14.)
    cam()


# =========================================================================
# S05 (590..740): 3D TILTED ESRI MOUNT MERAPI SATELLITE MAP + TACTICAL RADAR SWEEP!
# =========================================================================
def merapi_radar_map(f, fade_out=1.0):
    global smear, flash, blur
    t = sm(f, 590, 740)
    u_rt = ease(f, 636, 720)
    a_all = fade_out * (1. - sm(f, 732, 748))
    if a_all <= .005: return
    a_in = sm(f, 584, 598)
    if fade_out >= .99:
        sky(f, .25 + .35 * t)

    pt_cur = _route_pt(u_rt)
    eye_x = mix(4.2, -3.1, u_rt)
    eye_y = mix(2.6, -1.9, u_rt) - 2.1
    eye_z = key(f, 584, 8.6, 625, 6.2, 685, 5.5, 725, 4.9, 748, 4.2)
    cam((eye_x, eye_y, eye_z), (pt_cur[0] * .84, pt_cur[1] * .84, 0.), mix(-4.5, 3.5, t), 1.875)

    # LAYER 1: Real 3200x2400 Esri World Imagery Satellite Mosaic (Kartasura + Mount Merapi + Lapas Cebongan)
    map_m = T(0., 0., 0.) @ R(-15., 0., 0.)
    card(map_m, 17.6, 13.2, 'map_jogja_solo_esri.png', 'e6eef8', 10, a_in * a_all)

    # LAYER 2: TACTICAL ROTATING RADAR SWEEP RINGS (kind=32!) over Kartasura & Lapas Cebongan + Glowing Route!
    p_k = _route_pt(0.0); p_c = _route_pt(1.0)
    card(map_m @ T(p_k[0], p_k[1], .06), 2.8, 2.8, '', '2ef26a', 32, .85 * a_in * a_all)
    if f >= 632:
        A['strength'].value = u_rt
        draw(cebongan_route, map_m, 'ff3814', 22, '', a_all)
        A['strength'].value = 0.
        glow(map_m @ T(*pt_cur), 1.8, 1.8, 'ffaa48', .88 * a_all)
        if u_rt > 0.72:
            ga = sm(u_rt, 0.72, 1.0)
            card(map_m @ T(p_c[0], p_c[1], .06), 3.1 * ga, 3.1 * ga, '', crimson, 32, .95 * ga * a_all)
            glow(map_m @ T(*p_c), 2.4 * ga, 2.4 * ga, 'ff2214', .85 * ga * a_all)

    cam()
    # LAYER 3: 45-degree Tilted Aerial Satellite PiP of Kartasura -> then Lapas Cebongan z=17!
    if 602 <= f < 684:
        pk = dec4(f, 604, 622); outk = sm(f, 666, 684)
        mk = T(-1.10 - 2.6 * outk, 2.15 + .8 * (1. - pk), .25) @ R(4., 12. * (1. - pk) - 6., -4.)
        shade(mk, 2.15, 2.15, .72 * pk * (1. - outk) * a_all)
        card(mk, 2.08, 2.08, '', 'fff9f0', 0, pk * (1. - outk) * a_all)
        card(mk @ T(0., 0., .02), 1.94, 1.94, 'pip_kartasura.png', 'ffffff', 0, pk * (1. - outk) * a_all)
        text(mk @ T(0., -1.24, .05), 'KARTASURA, SOLO', 1.85, .25, white, 'pill', pk * (1. - outk) * a_all, .65)

    if f >= 674:
        pc = dec4(f, 676, 694); outc = sm(f, 730, 746)
        mc = T(1.05 + 2.8 * outc, 2.05 + .8 * (1. - pc), .30) @ R(4., -12. * (1. - pc) + 6., 4.)
        shade(mc, 2.25, 2.25, .76 * pc * (1. - outc) * a_all)
        card(mc, 2.18, 2.18, '', 'ff2a24', 0, pc * (1. - outc) * a_all)
        card(mc @ T(0., 0., .02), 2.04, 2.04, 'pip_lapas_cebongan.png', 'ffffff', 0, pc * (1. - outc) * a_all)
        ribbon_pill(mc @ T(0., -1.32, .08), '00.15 WIB', 2.25, .48, f, 690, crimson, white, 'pill', dur=13.)

    if 598 <= f < 735:
        mt = T(0., -2.75, .20)
        soft(mt, 6.2, 1.5, '0a0a0e', .68 * a_in * a_all)
        text(mt @ T(0., .16, 0.), 'KARTASURA KE SLEMAN', 3.45, .36, 'fdec18', 'pill', a_in * a_all, .65)
        text(mt @ T(0., -.28, 0.), 'Rombongan bersenjata  //  42 km', 2.85, .28, white, 'italic', a_in * a_all, .6)


# =========================================================================
# S06 (740..922): 4-LAYER PRISON CORRIDOR DOLLY -> ROYAL-BLUE 3D ARCHITECTURAL BLUEPRINT OF SEL A5!
# =========================================================================
def corridor_blueprint(f, fade_out=1.0):
    global flash, smear, blur, redcast
    # PART A (f734..840): 4-LAYER SEPARATED STEEL-BLUE PRISON CORRIDOR DOLLY!
    if f < 842:
        t = sm(f, 740, 836)
        a_p = fade_out * (1. - sm(f, 826, 842))
        eye_x = key(f, 734, -.42, 785, .04, 840, .38)
        eye_y = key(f, 734, .24, 785, -.02, 840, -.16)
        eye_z = key(f, 734, 9.8, 785, 8.5, 840, 6.8)
        cam((eye_x, eye_y, eye_z), (0., -.04, 0.), mix(-3.5, 2.5, t), 1.875 * (1.04 + .16 * t))

        a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 734, 14, z_from=-1.2, dof_from=1.6)
        layer3d('prison_0_bg.png', -3.4, a1 * a_p, dx1, dy1, dz1, scale_mul=1.22, dof=0.9 + d1, kind_id=10)
        a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, 739, 15, z_from=-1.0, dof_from=1.8)
        layer3d('prison_1_mid.png', -1.1, a2 * a_p, dx2, dy2, dz2, scale_mul=1.10, dof=0.35 + d2)
        a3, dx3, dy3, dz3, _, _, d3 = stage_enter(f, 744, 16, z_from=1.1, dof_from=2.0)
        layer3d('prison_2_hero.png', 0.55, a3 * a_p, dx3, dy3, dz3, scale_mul=1.05, dof=d3)
        a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 749, 16, z_from=1.4, dof_from=2.2)
        layer3d('prison_3_fg.png', 2.15, a4 * a_p, dx4, dy4, dz4, scale_mul=1.08, dof=1.6 + d4)

        # Sweeping flashlight beam inside corridor!
        vol_beam(T(sin(f * .08) * .8, 0.9, -0.3) @ R(0., 0., sin(f * .08) * 14.), 3.4, 5.8, 'b8d8ff', .18 * a2 * a_p)
        cam()
        if f >= 786:
            ribbon_pill(T(0., 2.55, .25), 'CCTV DIAMBIL', 3.45, .64, f, 786, crimson, white, 'pill', dur=13.)
            redcast = max(redcast, .36 * peak(f, 790, 2.5) * a_p)

    # PART B (f826..922): ROYAL-BLUE (#092398) 3D ARCHITECTURAL BLUEPRINT SCHEMATIC OF 'BLOK ANGGREK — SEL A5'!
    if f >= 826:
        bp_in = dec4(f, 826, 844)
        t2 = sm(f, 830, 922)
        # Slide & unfold dramatically in 3D space!
        eye_x = mix(-.85, .55, t2)
        eye_y = mix(-.65, .35, t2)
        eye_z = key(f, 826, 10.2, 855, 8.6, 895, 7.2, 922, 6.2)
        cam((eye_x, eye_y, eye_z), (0.35 * t2, 0.15 * t2, 0.), mix(-6.0, 3.5, t2), 1.875)

        # LAYER 1: Royal-Blue Technical Blueprint Grid Plane (Z = -2.2, zero edge seams!)
        card(T(0., 0., -2.2), 12.5, 21.0, 'tex_grid_blueprint.png', 'dce8ff', 10, bp_in * fade_out)

        # LAYER 2 (f832+): Crisp White-Line CAD Floorplan of BLOK ANGGREK — SEL A5 hovering at Z = +0.25!
        su = dec4(f, 832, 852)
        sm_bp = T(0., -0.05, 0.25 - 1.6 * (1. - su)) @ R(-18. * (1. - su) + 8. * t2, 14. * (1. - su) - 6. * t2, 0.)
        card(sm_bp, 4.65, 5.58, 'v2_blueprint_sel_a5.png', 'ffffff', 23, sm(su, 0., .4) * fade_out)

        # LAYER 3 (f856+): Pulsing Crimson Alert Glow centered cleanly inside SEL A5 on the CAD schematic!
        if f >= 856:
            pulse = .55 + .45 * sin((f - 856) * .45)
            glow(sm_bp @ T(0.84, .40, .06), 1.85, 1.35, 'ff1c24', .72 * pulse * fade_out)
        cam()
        if f >= 878:
            flat_pop_word(T(0., -3.15, .35), '4 TAHANAN TEWAS DI SEL A5', 4.35, .34, 'fdec18', f, 878, face='heavy', shadow=.65)


# =========================================================================
# S07 (922..998): HIGH-IMPACT 1-FRAME POLARITY FLIPS (YELLOW <-> CHARCOAL <-> CRIMSON)
# =========================================================================
def polarity_beats(f, fade_out=1.0):
    global flash, smear, blur
    a_all = fade_out * (1. - sm(f, 992, 1006))
    if a_all <= .005: return
    # 3 hard-cut visual polarity punches matching exact Whisper syllables:
    # f922..943: Vivid Editorial Yellow Paper ("15 MENIT.")
    # f943..965: Deep Charcoal Paper ("EMPAT NYAWA")
    # f965..998: Deep Crimson-Charcoal ("DI BALIK JERUJI.")
    # Use integer frame for hard 1-frame polarity flips so sub-frame shutter NEVER double-exposes across cut!
    fi = int(round(f))
    if fi < 943:
        u = dec4(f, 922, 932)
        sc = 1.16 - 0.16 * u
        card(T(0., 0., -1.5), 7.5, 13.5, 'tex_paper_yellow.png', 'fff430', 10, a_all)
        m = T(0., -.28 * (1. - u), .10) @ R(0., 0., -2.8 * (1. - u)) @ S(sc)
        # Halftone offset shadow + pure black heavy display!
        text(m @ T(.08, -.16, -.05), '15 MENIT.', 4.35, .96, '141210', 'heavy', .32 * u * a_all, 0, kind_id=0)
        text(m, '15 MENIT.', 4.35, .96, '121114', 'heavy', a_all, 0, kind_id=24)
    elif fi < 965:
        u = dec4(f, 943, 953)
        sc = 1.18 - 0.18 * u
        card(T(0., 0., -1.5), 7.5, 13.5, 'tex_paper_dark.png', '3e3b42', 10, a_all)
        m = T(0., -.28 * (1. - u), .10) @ R(0., 0., 2.8 * (1. - u)) @ S(sc)
        glow(m, 5.6, 2.4, 'fdec18', .32 * u * a_all)
        text(m @ T(0., .44, 0.), 'EMPAT', 3.55, .82, 'fdec18', 'heavy', a_all, .65, kind_id=24)
        text(m @ T(0., -.44, 0.), 'NYAWA', 3.75, .82, white, 'heavy', dec4(f, 948, 956) * a_all, .65, kind_id=24)
    else:
        u = dec4(f, 965, 976)
        sc = 1.16 - 0.16 * u
        card(T(0., 0., -1.5), 7.5, 13.5, 'tex_paper_dark.png', '521a1e', 10, a_all)
        m = T(0., -.24 * (1. - u), .10) @ R(0., 0., -2.2 * (1. - u)) @ S(sc)
        glow(m, 5.8, 2.6, crimson, .28 * u * a_all)
        text(m @ T(0., .42, 0.), 'DI BALIK', 3.55, .74, white, 'heavy', a_all, .68, kind_id=24)
        text(m @ T(0., -.40, 0.), 'JERUJI.', 3.85, .86, 'fdec18', 'heavy', dec4(f, 972, 982) * a_all, .72, kind_id=24)
        # Rough crimson ink underline sweeping cleanly left-to-right!
        lu = dec4(f, 976, 990)
        card(m @ T(-1.95 * (1. - lu), -.98, .05), 3.90 * lu, .10, '', crimson, 0, a_all)


# =========================================================================
# S08 (998..1102): 3-COLUMN COLOR-BLOCK PRESS WALL -> 4-SHEET FORENSIC 3D COMET BOARD!
# (ZERO reused Bangladesh Bank analysts!)
# =========================================================================
def press_comet_board(f, fade_out=1.0):
    global smear, flash, blur
    t = sm(f, 998, 1102)
    a_all = fade_out * (1. - sm(f, 1094, 1112))
    if a_all <= .005: return

    # PART A (f992..1038): 3-COLUMN BOLD EDITORIAL COLOR PRESS WALL (Dgm-Q8youTK A08!)
    if f < 1044:
        a_col = sm(f, 992, 1004) * (1. - sm(f, 1030, 1044)) * a_all
        # 3 vibrant vertical columns sliding up 1-by-1!
        cols_def = [
            (-1.82, 'b4121e', 'TIM',       'INVESTIGASI', 'TNI AD',   992),
            ( 0.00, '182c52', '4 APRIL',   '2013',        'TERBUKA',  997),
            ( 1.82, '202026', 'FAKTA',     'CEBONGAN',    'TERUNGKAP',1002),
        ]
        for cx, hex_c, l1, l2, l3, sf in cols_def:
            cu = dec4(f, sf, sf + 14)
            cm = T(cx, -5.5 * (1. - cu), -0.4)
            card(cm, 1.82, 10.6, '', hex_c, 0, a_col)
            # Crisp white vertical divider line
            card(cm @ T(.91, 0., .02), .035, 10.6, '', white, 0, .85 * a_col)
            text(cm @ T(0.,  .58, .06), l1, 1.34, .30, 'fdec18', 'heavy', cu * a_col, .4, kind_id=0)
            text(cm @ T(0.,  .00, .06), l2, 1.42, .28, white,    'heavy', cu * a_col, .4, kind_id=0)
            text(cm @ T(0., -.58, .06), l3, 1.30, .24, 'e0dcd6', 'mono',  cu * a_col, .4, kind_id=0)

    # PART B (f1030..1112): 3D DARK SLATE EVIDENCE BOARD WITH 4 FORENSIC SHEETS & GLOWING COMET BORDER TRAILS!
    if f >= 1030:
        bu = dec4(f, 1030, 1046)
        t2 = sm(f, 1034, 1102)
        eye_x = mix(-.55, .48, t2)
        eye_y = mix(.42, -.35, t2)
        eye_z = key(f, 1030, 9.8, 1068, 8.2, 1112, 7.2)
        cam((eye_x, eye_y, eye_z), (0., 0., 0.), mix(-4.5, 3.2, t2), 1.875)

        card(T(0., 0., -2.4), 9.5, 16.5, 'tex_paper_dark.png', '323036', 10, bu * a_all)

        # 4 SEPARATE FORENSIC SHEETS UNFOLDING 1-BY-1 AT STAGGERED Z-DEPTHS + GLOWING COMET TRAILS (kind=33)!
        board_sheets = [
            ('v2_sheet_01.png',        -1.12,  1.22, -0.20, 'fdec18', 1034, 2.12, 1.76),
            ('v2_sheet_02.png',         1.12,  1.22,  0.15, crimson,  1041, 2.12, 1.76),
            ('v2_sheet_03.png',        -1.12, -1.22,  0.15, crimson,  1048, 2.12, 1.76),
            ('doc_news_cebongan.png',   1.12, -1.22, -0.15, 'fdec18', 1054, 1.98, 2.50),
        ]
        for fn, sx, sy, sz, c_col, sf, sw, sh in board_sheets:
            if f < sf: continue
            u = dec4(f, sf, sf + 16)
            sm_s = T(sx, sy - .8 * (1. - u), sz + 1.2 * (1. - u)) @ R(24. * (1. - u), -18. * (1. - u), 0.)
            shade(sm_s, sw * 1.06, sh * 1.06, .68 * u * a_all)
            card(sm_s, sw, sh, fn, 'ffffff', 14, sm(u, 0., .4) * a_all)
            # Glowing comet trail orbiting the document border (kind=33)!
            A['focus'].value = ((f - sf) * 0.028) % 1.0
            card(sm_s @ T(0., 0., .04), sw * 1.06, sh * 1.06, '', c_col, 33, u * a_all)

        cam()
        flat_pop_word(T(0., 3.15, .35), 'FAKTA PENYELIDIKAN TNI AD', 4.15, .36, 'fdec18', f, 1038, face='heavy', shadow=.65)


# =========================================================================
# S09 (1102..1346): 4-LAYER MAHOGANY COURTROOM + 3D VOX 12-DEFENDANT VERDICT DATA VIZ!
# (ZERO orange Cooper Black card copy!)
# =========================================================================
def court_verdict_viz(f, fade_out=1.0):
    global smear, flash, blur
    t = sm(f, 1102, 1346)
    a_all = fade_out * (1. - sm(f, 1336, 1356))
    if a_all <= .005: return
    # Animated full-color -> moody selective desaturation ramp as Vox 3D data chart enters!
    desat = 0.72 * sm(f, 1152, 1192)

    eye_x = key(f, 1096, -.65, 1170, -.05, 1260, .35, 1356, .58)
    eye_y = key(f, 1096, .45, 1170, .05, 1260, -.18, 1356, -.28)
    eye_z = key(f, 1096, 7.8, 1170, 8.9, 1260, 9.4, 1356, 9.9)
    cam((eye_x, eye_y, eye_z), (0., .05, 0.), mix(-3.5, 2.5, t), 1.875 * (1.05 + .06 * t))

    # 4 SEPARATED GRAND COURTROOM LAYERS entering 1-by-1!
    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 1096, 15, z_from=-1.2, dof_from=1.6)
    layer3d('court_0_bg.png', -3.4, a1 * a_all, dx1, dy1, dz1, scale_mul=1.22, dof=2.8 + d1, bw=desat, tint='b0a290', kind_id=10)
    a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, 1102, 16, z_from=-1.0, y_from=-.8, dof_from=1.8)
    layer3d('court_1_mid.png', -1.1, a2 * a_all, dx2, dy2, dz2, scale_mul=1.10, dof=0.5 + 1.2 * desat + d2, bw=desat)
    a3, dx3, dy3, dz3, _, _, d3 = stage_enter(f, 1108, 16, z_from=1.0, y_from=-1.2, dof_from=2.0)
    layer3d('court_2_hero.png', 0.45, a3 * a_all, dx3, dy3, dz3, scale_mul=1.05, dof=0.8 * desat + d3, bw=desat)
    a4, dx4, dy4, dz4, _, _, d4 = stage_enter(f, 1114, 17, z_from=1.4, y_from=-1.5, dof_from=2.2)
    layer3d('court_3_fg.png', 2.05, a4 * a_all, dx4, dy4, dz4, scale_mul=1.08, dof=1.7 + d4, bw=desat)

    cam()
    dust(f, .45, .20 * a_all, .14 * t, -.25 * t)

    # VOX DATA-JOURNALISM 3D CHART PANEL floating cleanly over the desaturated mahogany courtroom!
    if f >= 1116:
        cu = dec4(f, 1116, 1136)
        cm = T(0., 0.35 - .5 * (1. - cu), .38) @ R(0., -6. * (1. - cu), 0.)
        # Sleek dark semi-transparent editorial chart card
        card(cm, 4.68, 5.45, '', '0f1014', 0, .86 * cu * a_all)
        card(cm @ T(0., 2.71, .02), 4.68, .06, '', 'fdec18', 0, cu * a_all)
        text(cm @ T(0., 2.26, .05), 'MAHKAMAH MILITER II-11 YOGYAKARTA', 4.10, .21, 'fdec18', 'mono', cu * a_all, 0, kind_id=0)
        flat_pop_word(cm @ T(0., 1.72, .05), '12 PRAJURIT DIADILI', 3.95, .44, white, f, 1122, face='heavy', shadow=.4)
        card(cm @ T(0., 1.32, .03), 4.15, .02, '', '4a4e58', 0, cu * a_all)

        # Subtle Vox vertical axis gridlines (0, 4, 8, 11 THN) inside chart area
        for gx_yr in [0.0, 4.0, 8.0, 11.0]:
            gx = -2.05 + (gx_yr / 11.0) * 2.60
            card(cm @ T(gx, -0.22, .03), .012, 2.80, '', '343844', 0, .65 * cu * a_all)

        # 12 ANIMATED 3D VERDICT BARS (Real verified Mahmil II-11 sentences: 11y, 8y, 6y + 9x 0.4-1.75y!)
        # Enter briskly right after panel opens (f1128..1178) so zero empty card void!
        bars = [
            ('SERDA UCOK (UTAMA)',  11.0, crimson,  True,  '11 THN / PECAT', 1128),
            ('SERDA SUGENG',         8.0, 'd42a22', True,  '8 THN / PECAT',  1138),
            ('KOPTU KODIK',          6.0, 'b83428', True,  '6 THN / PECAT',  1148),
            ('5 PERSONEL LAINNYA',   1.75,'7c889c', False, '1 THN 9 BLN',    1158),
            ('1 PERSONEL LAINNYA',   1.50,'687488', False, '1 THN 6 BLN',    1166),
            ('3 PERSONEL LAINNYA',   0.45,'546072', False, '4 BLN 20 HR',    1174),
        ]
        for idx, (lbl, yrs, col, fired, v_tag, sf) in enumerate(bars):
            if f < sf: continue
            bu = dec4(f, sf, sf + 16)
            by = 0.96 - idx * 0.45
            # Left label cleanly aligned at x=-2.05
            text(cm @ T(-1.05, by + .13, .05), lbl, 2.00, .15, white if fired else 'b8c0cc', 'mono', bu * a_all, 0, kind_id=0)
            # Animated horizontal bar growing L->R with generous right margin for tag!
            bw = max(0.22, (yrs / 11.0) * 2.60) * bu
            bx = -2.05 + bw * 0.5
            card(cm @ T(bx, by - .08, .05), bw, .18, '', col, 0, a_all)
            if f >= sf + 8:
                tx = -2.05 + bw + (0.72 if fired else 0.62)
                text(cm @ T(tx, by - .08, .06), v_tag, 1.24 if fired else 1.05, .15,
                     'fdec18' if fired else 'd0d6e0', 'pill' if fired else 'mono', dec(f, sf + 8, sf + 16) * a_all, 0, kind_id=0)

        # Climax Verdict Callout at bottom of panel (f1242+: "Eksekutor utamanya divonis 11 tahun penjara & dipecat")
        if f >= 1242:
            vu = dec4(f, 1242, 1260)
            card(cm @ T(0., -2.02, .06), 4.18 * vu, .86, '', crimson, 0, .94 * vu * a_all)
            flat_pop_word(cm @ T(0., -1.86, .09), '11 TAHUN PENJARA', 3.45, .36, white, f, 1252, face='heavy', shadow=.4)
            text(cm @ T(0., -2.24, .09), '& DIPECAT DARI DINAS MILITER TNI', 3.55, .18, 'fdec18', 'mono', dec(f, 1286, 1300) * a_all, 0, kind_id=0)


# =========================================================================
# S10 (1346..1470): SWEEPING 3D IRON BAR SHADOWS + MONOCHROME YOGYAKARTA FINALE + FROSTED GLASS PILL!
# (ZERO beige vintage CRT PC copy!)
# =========================================================================
def editorial_finale(f, fade_out=1.0):
    global blur, smear, flash, fall
    t = sm(f, 1346, 1470)
    a_in = sm(f, 1338, 1356)
    eye_x = mix(.35, -.15, t)
    eye_z = mix(8.0, 9.6, t)
    cam((eye_x, .05, eye_z), (0., 0., 0.), mix(2.0, 0.0, t), 1.875)

    # LAYER 1: Timeless defocused silver-monochrome Monumen Tugu Yogyakarta at night (full narrative bookend!)
    layer3d('jogja_0_bg.png', -3.2, a_in, scale_mul=1.22, dof=2.4, bw=0.96, tint='c4cad4', kind_id=10)
    layer3d('jogja_2_hero.png', -0.4, a_in * .72, scale_mul=1.06, dof=1.6, bw=0.96, tint='bcc2cc')

    # LAYER 2: 3D VERTICAL IRON PRISON-BAR SHADOWS SWEEPING ACROSS THE MONOCHROME BACKDROP!
    bar_u = dec4(f, 1344, 1378)
    for bi in range(7):
        bx = -2.7 + bi * 0.90 + 1.8 * (1. - bar_u)
        card(T(bx, 0., 0.85), .16, 11.0, '', '06070a', 0, .52 * bar_u * a_in)

    # Soft dark focal vignette behind closing editorial typography
    soft(T(0., .15, 1.0), 6.8, 5.2, '08090c', .78 * a_in)
    cam()

    # LAYER 3: Timeless Vox Closing Thesis Typography (crisp serif + heavy display + crimson divider)
    if f >= 1348:
        tu = dec4(f, 1348, 1368)
        m = T(0., .65, .30)
        flat_pop_word(m @ T(0.,  .56, 0.), 'TRAGEDI',  3.35, .64, white,   f, 1348, face='heavy', shadow=.65)
        flat_pop_word(m @ T(0., -.14, 0.), 'CEBONGAN', 3.75, .68, crimson, f, 1358, face='heavy', shadow=.68)
        # Expanding thin gold/crimson editorial rule
        ru = dec4(f, 1368, 1384)
        card(m @ T(0., -.64, .04), 3.10 * ru, .035, '', 'fdec18', 0, a_in)
        if f >= 1376:
            text(m @ T(0., -1.10, .05), 'Ujian terbesar hukum', 3.15, .40, white, 'italic', dec4(f, 1376, 1392) * a_in, .62)
        if f >= 1404:
            text(m @ T(0., -1.58, .05), 'di balik jeruji.', 2.45, .42, 'fdec18', 'italic', dec4(f, 1404, 1420) * a_in, .62)

    # LAYER 4 (f1414+): SLEEK FROSTED TRANSLUCENT GLASS PILL ('ixtaworks') blooming cleanly from a crimson dot!
    if f >= 1414:
        gu = spring_pop(f, 1414, 1432, over=0.04)
        gm = T(0., -2.35, .42)
        A['focus'].value = -0.7 + 1.5 * sm(f, 1420, 1456)
        card(gm, 2.55 * (0.22 + 0.78 * gu), .62, '', '242a34', 34, .76 * sm(f, 1414, 1422))
        text(gm @ T(0., .01, .04), 'ixtaworks', 1.68, .28, white, 'pill', sm(f, 1424, 1438), .35, kind_id=0, track=12)

    dust(f, .35, .16 * a_in, .18 * t, -.12 * t)
    fall = .95
