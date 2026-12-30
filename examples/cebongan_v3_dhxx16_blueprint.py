# TRAGEDI LAPAS CEBONGAN YOGYAKARTA (V3 — EXACT DhXxC38INW1 TACTILE STOP-MOTION STYLE!)
# 100% ORIGINAL LAPAS CEBONGAN STORY — ZERO BANGLADESH HEIST TEMPLATES!
# Forensic Style Match to DhXxC38INW1:
#   - EXACT 16.00 FPS global posterized cadence (step = floor(round(f) * 16 / 30) * 30 / 16)
#   - Global 45-deg / 135-deg 2.67px halftone dot-screen + +/-1.7px cyan/red chromatic fringe (post.frag)
#   - 2-step solarized red/cobalt & negative/cyan strobe hits (iris = -1..-5)
#   - Per-character random-order blur-cloud scramble title
#   - Creased folded paper + rough 1.15-loop hand-drawn red pen oval circles (kind=36)
#   - Spinning woven black felt circle on wrinkled mustard kraft paper
#   - Glowing monochrome political map (Cobalt Kartasura + Crimson Sleman) + yellow highlighter tags
#   - Dark halftone X-ray architectural cutaway of BLOK ANGGREK / SEL A5 + angled leader lines + volumetric light cones
#   - Cloudy cotton paper + overhead microcassette recorder + live audio waveform (kind=37) + red italic typewriter
#   - Scratched 16mm dark film + fixed-3D scattered serif fly-back
#   - 1-step white flash + curled CC Page Turn newspaper + 3-line yellow highlight + ragged torn-paper upward dissolve (kind=38)
#   - 12-defendant glowing X-ray dot-matrix verdict infographic (zero corporate PowerPoint bars!)

import math

sections = [
 (90,   's01_map_open'),        # 0.00-3.00s  "23 Maret 2013. Dini hari di Sleman..." — Editorial Map Zoom + f12-14 Solarize Strobe + Blur-Scramble + Paper-Crumple Puff!
 (162,  's02_creased_15m'),     # 3.00-5.40s  "...ditembus hanya dalam 15 menit." — Creased White Paper + f98-101 Neg/Cyan Strobe + Hand-Drawn Red Pen Oval "15 Menit."!
 (252,  's03_felt_circle'),     # 5.40-8.40s  "Semuanya berawal 4 hari sebelumnya. 19 Maret di Hugo's Cafe..." — Spinning Black Felt Circle on Mustard Paper + B&W Cafe Clip!
 (424,  's04_cafe_evidence'),   # 8.40-14.13s "...prajurit Kopassus tewas dikeroyok. Empat tersangka ditangkap..." — Creased Cotton Paper + Taped Polaroid + 4 Suspect Cards + Red Oval!
 (592,  's05_political_map'),   # 14.13-19.73s "...22 Maret dipindahkan... tengah malam Kartasura ke Sleman." — Full Political Map (Blue Kartasura + Red Sleman) + Yellow Tags + Convoy!
 (896,  's06_xray_sel_a5'),     # 19.73-29.87s "Petugas dilumpuhkan, CCTV diambil, di balik Sel A5..." — Match-Cut -> Dark Halftone X-Ray BLOK ANGGREK + Leader Lines + Spotlight Cones!
 (998,  's07_cassette_tape'),   # 29.87-33.27s "15 menit. Empat nyawa di balik jeruji." — Cloudy Cotton Paper + Overhead Microcassette + Live Waveform + Red Typewriter + OOF Tilt!
 (1056, 's08_scratched_serif'), # 33.27-35.20s "Penyelidikan TNI AD akhirnya..." — Scratched 16mm Dark Film + Fixed-3D Scattered Serif Fly-Back!
 (1148, 's09_newspaper_tear'),  # 35.20-38.27s "...membuka fakta mengejutkan." — 1-Step White Flash + CC Page Turn Newspaper + 3-Line Highlight + Red Oval + Torn-Paper Dissolve!
 (1470, 's10_verdict_finale'),  # 38.27-49.00s "12 prajurit diseret ke Mahmil II-11... 11 thn & dipecat... Tragedi Cebongan." — 12-Node Glowing X-Ray Verdict Grid -> Halftone Tugu Finale!
]

# Notice: DhXxC38INW1 uses crisp 16fps polarity/strobe cuts + seamless match-cuts & torn-paper dissolve (ZERO mushy crossfades!)
# S09 draws the incoming courtroom directly underneath the jagged upward torn-paper dissolve so tear reveals live scene cleanly!
overlaps = [
 ('s05_political_map', 's06_xray_sel_a5', 586, 602),
]

fast_windows = []  # Exact 16fps stepping handles every frame cleanly without inter-step ghost blur!


def q16(f):
    """EXACT DhXxC38INW1 16.00 FPS cadence quantization (8 steps / 15 frames = 1010101010101011!)."""
    k = int(round(f))
    return (int((k * 16) // 30) * 30.0) / 16.0


def blur_scramble_title(m, line_str, w_total, h_char, col, f16, start_f, dur=24., face='heavy'):
    """Exact DhXxC38INW1 T01 (A PLANE TOOK OFF) per-character random-order blur-cloud reveal!"""
    if f16 < start_f: return
    chars = list(line_str)
    n = len(chars)
    cw = w_total / max(1, n)
    for i, ch in enumerate(chars):
        if ch == ' ': continue
        # Deterministic pseudo-random per-letter delay so letters emerge out-of-order like 'P A E O F'!
        h_val = ((i * 37 + ord(ch) * 17) % 13) / 13.0
        st = start_f + h_val * (dur * 0.58)
        u = dec(f16, st, st + dur * 0.42)
        if u <= 0.01: continue
        x_off = (i - (n - 1) * 0.5) * cw
        y_jit = (1.0 - u) * ((1 if i % 2 == 0 else -1) * 0.24)
        sc = 1.0 + 0.55 * (1.0 - u)
        A['rack'].value = 3.2 * (1.0 - u)
        text(m @ T(x_off, y_jit, 0.) @ S(sc), ch, cw * 0.92, h_char, col, face, sm(u, 0., .45), shadow=.55, kind_id=24)
    A['rack'].value = 0.


def yellow_tag_wipe(m, label, w, h, f16, start_f, dur=14., text_col='161412'):
    """Exact DhXxC38INW1 yellow #F4EB18 marker block wiping L->R behind crisp bold label!"""
    if f16 < start_f: return
    u = dec4(f16, start_f, start_f + dur)
    A['strength'].value = u
    card(m, w, h, '', 'f4eb18', 35, 0.98)
    A['strength'].value = 0.
    if u > 0.28:
        tu = sm(u, 0.28, 0.95)
        text(m @ T(0., .01, .03), label, w * 0.84, h * 0.66, text_col, 'heavy', tu, shadow=0, kind_id=0)


def leader_callout(p_dot, p_elbow, p_end, label, col_hex, f16, start_f, text_align='right'):
    """Exact DhXxC38INW1 X-Ray angled thin leader line + glowing colored label!"""
    if f16 < start_f: return
    u1 = dec(f16, start_f, start_f + 8)
    u2 = dec(f16, start_f + 5, start_f + 13)
    # Segment 1: diagonal p_dot -> p_elbow
    dx1, dy1 = p_elbow[0] - p_dot[0], p_elbow[1] - p_dot[1]
    l1 = math.hypot(dx1, dy1) * u1
    ang1 = math.degrees(math.atan2(dy1, dx1))
    mx1, my1 = p_dot[0] + dx1 * u1 * 0.5, p_dot[1] + dy1 * u1 * 0.5
    card(T(mx1, my1, .16) @ R(0., 0., ang1), l1, .024, '', 'e8ecf2', 0, .92)
    # Segment 2: horizontal p_elbow -> p_end
    if u2 > 0.01:
        dx2 = (p_end[0] - p_elbow[0]) * u2
        mx2 = p_elbow[0] + dx2 * 0.5
        card(T(mx2, p_elbow[1], .16), abs(dx2), .024, '', 'e8ecf2', 0, .92)
        tx = p_elbow[0] + (p_end[0] - p_elbow[0]) * 0.52
        text(T(tx, p_elbow[1] + .17, .18), label, abs(p_end[0] - p_elbow[0]) * 0.96, .20, col_hex, 'heavy', sm(u2, 0.2, 0.95), shadow=.5, kind_id=24)


# Route curve matching exact Kartasura (2570,339) -> Lapas Cebongan (709,1408) on 3200x2400 v3_map_diy_jateng.png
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
        pts = pts + (perp / nrm) * ((v - 0.5)[:, :, None] * 0.13)
        return pts[:,:,0], pts[:,:,1], pts[:,:,2]
    return grid(140, 3, fn)

v3_route = _make_map_ribbon()


# =========================================================================
# S01 (0..90): EDITORIAL MAP ZOOM + f12-14 SOLARIZE STROBE + BLUR-SCRAMBLE + PAPER CRUMPLE PUFF!
# =========================================================================
def s01_map_open(f, fade_out=1.0):
    global iris, smear, blur, flash
    f16 = q16(f)
    k = int(round(f))
    t = sm(f16, 0, 88)
    # Camera starts wide enough to frame BOTH Cobalt Kartasura & Crimson Sleman, zooms into Sleman, then pitches out!
    p_end = _map_pt(1.0)
    zoom_in = ease(f16, 0, 44)
    whip_out = sm(f16, 76, 90)
    ex = mix(0.2, p_end[0] + 0.5, zoom_in) + 1.8 * whip_out
    ey = mix(0.5, p_end[1] + 0.4, zoom_in) - 1.4 * whip_out
    ez = mix(12.4, 6.5, zoom_in) - 1.6 * whip_out
    cam((ex, ey, ez), (mix(0.1, p_end[0] + 0.3, zoom_in), mix(0.4, p_end[1] + 0.2, zoom_in), 0.), mix(-2.0, 2.5, t) + 8.0 * whip_out, 1.875)

    # Full editorial monochrome DIY/Jateng political map (Blue Kartasura + Crimson Sleman!)
    card(T(0., 0., 0.), 16.0, 12.0, 'v3_map_diy_jateng.png', 'ffffff', 10, fade_out)

    # Glowing crimson route tracing from Kartasura toward Sleman (f14..60)
    rt = ease(f16, 10, 62)
    A['strength'].value = rt
    draw(v3_route, T(0., 0., .03), crimson, 22, '', fade_out)
    A['strength'].value = 0.

    # At f60: Crinkled paper vanish puff (cycles 4 stop-motion cutouts at 8fps!) + crimson search ring bloom (f66-82)!
    if f16 >= 58:
        puff_idx = int((f16 - 58) / 3.5) % 4
        puff_sc = 1.25 + 0.48 * sm(f16, 58, 74)
        puff_a = sm(f16, 58, 61) * (1. - sm(f16, 76, 88))
        soft(T(p_end[0], p_end[1], .09), 2.2 * puff_sc, 2.2 * puff_sc, 'e8e4dc', .32 * puff_a * fade_out)
        card(T(p_end[0], p_end[1], .10) @ R(0., 0., puff_idx * 35.), 1.65 * puff_sc, 1.65 * puff_sc, f'v3_crumple_{puff_idx}.png', 'f2eee6', 23, puff_a * fade_out)
    if f16 >= 65:
        ru = dec(f16, 65, 77)
        ra = sm(f16, 65, 69) * (1. - sm(f16, 77, 87))
        card(T(p_end[0], p_end[1], .12), 2.35 * ru, 2.35 * ru, '', crimson, 39, ra * fade_out)

    cam()
    # Exact DhXxC38INW1 T01 Per-Character Random-Order Blur-Cloud Scramble Title cleanly in upper dark map band!
    tm = T(0., 2.68 + 1.2 * whip_out, .30)
    soft(tm, 5.6, 1.65, '0c0e10', 0.62 * (1. - whip_out) * fade_out)
    blur_scramble_title(tm @ T(0., .24, 0.), '23 MARET 2013', 3.75, .44, white, f16, 8, dur=24., face='heavy')
    blur_scramble_title(tm @ T(0., -.24, 0.), 'LAPAS CEBONGAN SLEMAN', 3.45, .24, 'f4eb18', f16, 12, dur=22., face='heavy')

    # EXACT DhXxC38INW1 f12-13 SOLARIZE RED/COBALT + f14 BLOOD-RED MONOCHROME STROBE HIT!
    if k in (12, 13):
        iris = -1.0
    elif k == 14:
        iris = -2.0
    smear = max(smear, 0.08 * whip_out)


# =========================================================================
# S02 (90..162): CREASED WHITE PAPER + f98-101 NEGATIVE/CYAN STROBE + HAND-DRAWN RED PEN OVAL!
# =========================================================================
def s02_creased_15m(f, fade_out=1.0):
    global iris, blur
    f16 = q16(f)
    k = int(round(f))
    t = sm(f16, 90, 162)
    # Slow continuous tactile drift & zoom-in on creased folded white paper (exact DhXxC38INW1 f0090-148!)
    cam((mix(-.18, .22, t), mix(.14, -.16, t), mix(9.2, 7.6, t)), (0., 0., 0.), mix(-2.2, 1.8, t), 1.875)
    card(T(0., 0., -0.6), 7.6, 13.6, 'v3_paper_creased.png', 'ffffff', 10, fade_out)

    # Halftone-textured dark condensed "15 Menit." + rough hand-drawn 1.15-loop red pen oval!
    if f16 >= 102:
        tu = dec4(f16, 102, 114)
        tm = T(0., .06, .15) @ S(0.75 + 0.25 * tu)
        text(tm, '15 Menit.', 2.65, .64, '2a2e2c', 'heavy', sm(tu, 0., .35) * fade_out, shadow=0, kind_id=24)
        # Rough red pen ellipse drawing briskly around "15 Menit." (kind=36!)
        ou = dec(f16, 106, 124)
        A['strength'].value = ou
        card(tm @ T(0., -.02, .04), 3.45, 1.38, '', 'cc1422', 36, fade_out)
        A['strength'].value = 0.
        if f16 >= 122:
            text(tm @ T(0., -.92, .04), 'PINTU BESI DITEMBUS  //  00.15 WIB', 3.45, .18, '424644', 'mono', sm(f16, 122, 134) * fade_out, shadow=0, kind_id=0)

    # EXACT DhXxC38INW1 f0098-99 DARK NEGATIVE INVERT + f0100-101 ELECTRIC CYAN FLASH!
    if k in (98, 99):
        iris = -3.0
    elif k in (100, 101):
        iris = -4.0


# =========================================================================
# S03 (162..252): SPINNING WOVEN BLACK FELT CIRCLE ON WRINKLED MUSTARD PAPER (DhXxC38INW1 T03!)
# =========================================================================
def s03_felt_circle(f, fade_out=1.0):
    global blur
    f16 = q16(f)
    t = sm(f16, 162, 252)
    # Rapid zoom-out + un-rotate -22deg -> 0deg from dark woven fabric revealing the circle over mustard paper!
    zu = dec4(f16, 162, 184)
    ez = mix(3.2, 8.8, zu) + 0.5 * t
    roll = mix(-22.0, 0.0, zu) + 1.5 * sin(t * pi)
    cam((0., 0., ez), (0., 0., 0.), roll, 1.875)

    # Layer 1: Wrinkled mustard-ochre kraft paper BG
    card(T(0., 0., -1.4), 9.6, 17.0, 'v3_paper_mustard.png', 'ffffff', 10, fade_out)
    # Layer 2: Hand-cut dark woven charcoal felt circle cutout!
    card(T(0., 0., -0.2), 6.2, 6.2, 'v3_felt_circle.png', 'ffffff', 23, fade_out)
    # Layer 3: Centered high-contrast B&W halftone Hugo's Cafe archival photo frame!
    if f16 >= 164:
        pu = dec4(f16, 164, 180)
        A['bw'].value = 0.94
        card(T(0., .06, .08) @ S(0.86 + 0.14 * pu), 3.15, 2.35, 'plate_cafe.png', 'e4e2dc', 11, sm(pu, 0., .35) * fade_out)
        A['bw'].value = 0.
    # Layer 4: Chunky condensed white uppercase popping word-by-word above & below photo (exact EXPERTS FINALLY / HAVE A CLUE!)
    flat_pop_word(T(0.,  2.12, .18), 'EMPAT HARI',  3.15, .52, white, f16, 174, face='heavy', shadow=.45)
    flat_pop_word(T(0.,  1.56, .18), 'SEBELUMNYA',  3.35, .52, white, f16, 182, face='heavy', shadow=.45)
    flat_pop_word(T(0., -1.62, .18), '19 MARET 2013', 3.45, .48, 'f4eb18', f16, 196, face='heavy', shadow=.45)
    flat_pop_word(T(0., -2.14, .18), "HUGO'S CAFE",  2.85, .42, white, f16, 210, face='heavy', shadow=.45)


# =========================================================================
# S04 (252..424): CREASED ARCHIVAL PAPER + TAPED POLAROID + 4 SUSPECT CARDS + RED OVAL!
# =========================================================================
def s04_cafe_evidence(f, fade_out=1.0):
    global iris
    f16 = q16(f)
    k = int(round(f))
    t = sm(f16, 252, 424)
    cam((mix(-.28, .28, t), mix(.20, -.20, t), mix(9.2, 8.2, t)), (0., 0., 0.), mix(-2.5, 2.2, t), 1.875)

    # Layer 1: Creased archival cotton paper
    card(T(0., 0., -1.4), 8.2, 14.5, 'v3_paper_creased.png', 'ffffff', 10, fade_out)

    # PART A (f252..346): Taped Polaroid of Hugo's Cafe drops onto paper + red pen circles "SERKA HERU SANTOSO"!
    out_a = sm(f16, 336, 352)
    if f16 < 354:
        pu = dec4(f16, 254, 272)
        pm = T(-4.5 * out_a, 0.55 + 1.4 * (1. - pu), .15 + 1.5 * (1. - pu)) @ R(18. * (1. - pu), -14. * (1. - pu), -3.5)
        shade(pm, 3.65, 4.35, .52 * pu * (1. - out_a) * fade_out)
        card(pm, 3.50, 4.20, 'v2_polaroid_cafe.png', 'ffffff', 23, sm(pu, 0., .35) * (1. - out_a) * fade_out)

        # Yellow highlighter tag + red pen circled name below Polaroid!
        yellow_tag_wipe(T(-4.5 * out_a, -1.92, .25), 'PRAJURIT KOPASSUS TEWAS', 3.75, .44, f16, 278, dur=14.)
        if f16 >= 296:
            nu = dec4(f16, 296, 308)
            nm = T(-4.5 * out_a, -2.55, .28)
            text(nm, 'Serka Heru Santoso', 3.15, .42, '201e1c', 'italic', nu * (1. - out_a) * fade_out, shadow=0, kind_id=24)
            A['strength'].value = dec(f16, 302, 320)
            card(nm @ T(0., 0., .04), 3.65, 1.05, '', 'cc1422', 36, (1. - out_a) * fade_out)
            A['strength'].value = 0.

    # PART B (f344..424): 4 Archival Suspect Manila Dossiers snap in 1-by-1 at 16fps + yellow "4 TERSANGKA" marker tag!
    if f16 >= 342:
        cards = [
            ('v2_dossier_01.png', 344, -1.18,  1.28, -0.10, -8.),
            ('v2_dossier_02.png', 354,  1.18,  1.02,  0.08,  6.),
            ('v2_dossier_03.png', 364, -1.12, -1.18,  0.16,  5.),
            ('v2_dossier_04.png', 374,  1.15, -1.35,  0.24, -7.),
        ]
        for fn, sf, cx, cy, cz, rz in cards:
            if f16 < sf: continue
            u = dec4(f16, sf, sf + 12)
            cm = T(cx + (1. - u) * 2.8 * (1 if cx > 0 else -1), cy - (1. - u) * 0.8, cz) @ R(0., 0., rz + (1. - u) * 14.)
            shade(cm, 2.28, 2.86, .55 * u * fade_out)
            card(cm, 2.18, 2.76, fn, 'ffffff', 23, sm(u, 0., .4) * fade_out)
        yellow_tag_wipe(T(0., 2.92, .35), '4 TERSANGKA DITANGKAP', 3.95, .52, f16, 356, dur=14.)
        if f16 >= 390:
            yellow_tag_wipe(T(0., -3.02, .35), 'DIPINDAHKAN KE SEL A5', 3.85, .48, f16, 390, dur=14.)


# =========================================================================
# S05 (424..592): FULL EDITORIAL POLITICAL MAP (COBALT KARTASURA + CRIMSON SLEMAN) + YELLOW TAGS + CONVOY!
# =========================================================================
def s05_political_map(f, fade_out=1.0):
    global smear
    f16 = q16(f)
    t = sm(f16, 424, 592)
    a_all = fade_out * (1. - sm(f16, 586, 600))
    if a_all <= .005: return
    p_solo = _map_pt(0.0)
    p_slem = _map_pt(1.0)
    # 16fps exponential zoom into Sleman (f424..490) -> pan smoothly to Cobalt Kartasura -> follow red convoy back to Sleman (f510..586)!
    if f16 < 500:
        u1 = ease(f16, 424, 488)
        tx = mix(0.6, p_slem[0] + 0.4, u1)
        ty = mix(0.2, p_slem[1] + 0.2, u1)
        ez = mix(10.8, 5.8, u1)
    else:
        u2 = ease(f16, 502, 582)
        pt = _map_pt(u2)
        tx = pt[0] * 0.92
        ty = pt[1] * 0.92
        ez = mix(6.4, 5.2, u2)
    cam((tx, ty, ez), (tx * 0.96, ty * 0.96, 0.), mix(-2.0, 2.5, t), 1.875)

    card(T(0., 0., 0.), 16.0, 12.0, 'v3_map_diy_jateng.png', 'ffffff', 10, a_all)

    # Red convoy trail racing along white dashed line from Kartasura -> Sleman (f502..582)!
    if f16 >= 500:
        rt = ease(f16, 502, 582)
        A['strength'].value = rt
        draw(v3_route, T(0., 0., .04), crimson, 22, '', a_all)
        A['strength'].value = 0.
        pt = _map_pt(rt)
        glow(T(pt[0], pt[1], .08), 1.4, 1.4, 'ff3824', .85 * a_all)
        if rt > 0.72:
            ra = sm(rt, 0.72, 1.0)
            card(T(p_slem[0], p_slem[1], .07), 2.5 * ra, 2.5 * ra, '', crimson, 39, ra * a_all)

    cam()
    # Exact DhXxC38INW1 yellow highlighter tags over political map!
    if f16 < 508:
        yellow_tag_wipe(T(0., 2.38, .28), '22 MARET 2013', 2.85, .48, f16, 434, dur=12.)
        if f16 >= 454:
            text(T(0., 1.84, .28), 'TITIPAN POLDA DIY -> LAPAS CEBONGAN', 3.75, .20, white, 'mono', sm(f16, 454, 466) * a_all, shadow=.6, kind_id=0)
    else:
        yellow_tag_wipe(T(0., 2.38, .28), '00.15 WIB  //  42 KM', 3.45, .48, f16, 514, dur=12.)
        text(T(0., -2.55, .28), 'KARTASURA MENUJU SLEMAN', 3.45, .30, white, 'heavy', sm(f16, 520, 534) * a_all, shadow=.65, kind_id=24)


# =========================================================================
# S06 (592..896): MATCH-CUT -> DARK HALFTONE X-RAY CUTAWAY OF BLOK ANGGREK / SEL A5 + SPOTLIGHT CONES!
# (Direct DhXxC38INW1 MH370 Boeing 777 X-Ray DNA applied 100% natively to Lapas Cebongan!)
# =========================================================================
def s06_xray_sel_a5(f, fade_out=1.0):
    global iris
    f16 = q16(f)
    t = sm(f16, 592, 896)
    a_in = sm(f16, 586, 602)

    # Camera enters with whole Blok Anggrek X-ray schematic (f592..710),
    # zooms cleanly onto Pos Jaga & CCTV (f710..790), then centers SEL A5 + spotlight dossier cones (f790..896) with zero edge clipping!
    if f16 < 710:
        u = dec4(f16, 592, 622)
        ex, ey, ez = 0.0, mix(-1.4, 0.15, u), mix(11.0, 9.0, u)
    elif f16 < 792:
        u = ease(f16, 710, 760)
        ex, ey, ez = mix(0.0, 0.10, u), mix(0.15, 0.72, u), mix(9.0, 7.6, u)
    else:
        u = ease(f16, 792, 836)
        ex, ey, ez = mix(0.10, 0.15, u), mix(0.72, 0.88, u), mix(7.6, 7.2, u)
    cam((ex, ey, ez), (ex * 0.85, ey * 0.85, 0.), mix(-1.8, 1.2, t), 1.875)

    # Dark tactile scratched matte charcoal void (exact DhXxC38INW1 X-ray BG!)
    card(T(0., 0., -2.2), 11.5, 20.0, 'v3_film_scratched.png', '868a92', 10, a_in * fade_out)

    # HERO X-RAY CUTAWAY OF BLOK ANGGREK — SEL A5!
    card(T(0., 0., 0.), 5.4, 9.6, 'v3_xray_sel_a5.png', 'ffffff', 23, a_in * fade_out)

    # Pulsing crimson glow over the 4 target squares inside SEL A5
    pulse = 0.55 + 0.45 * sin(f16 * 0.35)
    glow(T(0.96, 0.65, 0.06), 1.45, 1.45, 'ff222c', (0.35 + 0.35 * pulse) * a_in * fade_out)

    # EXACT DhXxC38INW1 ANGLED THIN LEADER CALLOUTS — earlier blue/yellow callouts fade out cleanly before spotlight dossiers pop (zero overlap!)
    if f16 < 806:
        leader_callout((0.88, 2.05), (0.35, 2.72), (-1.75, 2.72), 'PETUGAS DILUMPUHKAN', '56c0ff', f16, 628)
        leader_callout((-0.26, 1.48), (-0.65, 1.82), (-1.88, 1.82), 'CCTV DIAMBIL', 'f4eb18', f16, 692)
    leader_callout((0.92, 0.48), (0.35, -0.35), (-1.72, -0.35), 'SEL A5 · 4 TAHANAN', 'ff3a44', f16, 772)

    # VOLUMETRIC SPOTLIGHT CONES PROJECTING 2 ARCHIVAL DOSSIER CARDS UPWARD FROM SEL A5 (100% INSIDE FRAME!)
    if f16 >= 808:
        cu1 = dec4(f16, 808, 820)
        vol_beam(T(0.45, 1.55, 0.12) @ R(0., 0., 162.), 1.35, 1.75, 'd8dce4', .22 * cu1 * fade_out)
        card(T(-0.32, 2.25, 0.22) @ S(0.08 + 0.92 * cu1), 1.08, 1.36, 'v2_dossier_01.png', 'ffffff', 23, sm(cu1, 0., .35) * fade_out)
    if f16 >= 826:
        cu2 = dec4(f16, 826, 838)
        vol_beam(T(1.18, 1.55, 0.12) @ R(0., 0., 196.), 1.35, 1.75, 'd8dce4', .22 * cu2 * fade_out)
        card(T(1.08, 2.25, 0.22) @ S(0.08 + 0.92 * cu2), 1.08, 1.36, 'v2_dossier_02.png', 'ffffff', 23, sm(cu2, 0., .35) * fade_out)

    cam()
    # Bottom anchor label cleanly readable
    if f16 >= 840:
        yellow_tag_wipe(T(0., -3.10, .30), '4 TAHANAN TEWAS DI SEL A5', 4.15, .48, f16, 840, dur=14.)


# =========================================================================
# S07 (896..998): CLOUDY COTTON PAPER + OVERHEAD MICROCASSETTE RECORDER + LIVE WAVEFORM + RED TYPEWRITER!
# (Direct DhXxC38INW1 T08 f0765-928 tactile prop + waveform + OOF tilt exit!)
# =========================================================================
def s07_cassette_tape(f, fade_out=1.0):
    global blur
    f16 = q16(f)
    t = sm(f16, 896, 998)
    oof = sm(f16, 982, 998)

    cam((0., 0., mix(9.0, 9.8, oof)), (0., 0., 0.), mix(0.0, 18.0, oof), 1.875)
    # Layer 1: Cloudy archival cotton paper
    card(T(0., 0., -1.0), 8.2, 14.5, 'v3_paper_cotton.png', 'ffffff', 10, fade_out)

    # Layer 2: Overhead tactile microcassette voice recorder sliding & rotating in from lower-right!
    su = dec4(f16, 900, 922)
    cm = T(mix(2.6, 0.0, su), mix(-3.2, -0.72, su), .12) @ R(0., 0., mix(-34., 0., su) + 8. * oof) @ S(1.0 - 0.12 * oof)
    card(cm, 2.75, 4.25, 'v3_prop_cassette.png', 'ffffff', 23, fade_out)

    # Layer 3: Live animated black editorial audio waveform oscillating right above cassette!
    if f16 >= 918:
        wu = dec(f16, 918, 938)
        A['strength'].value = wu
        card(T(0., 1.65, .18) @ R(0., 0., 8. * oof), 3.35, .62, '', '26282a', 37, fade_out)
        A['strength'].value = 0.

    # Layer 4: Red italic serif typewriter quote typing character-by-character!
    if f16 >= 924:
        full1 = '"15 menit. Empat nyawa'
        full2 = 'di balik jeruji."'
        n1 = min(len(full1), int((f16 - 924) * 0.65))
        n2 = min(len(full2), max(0, int((f16 - 954) * 0.65)))
        if n1 > 0:
            s1 = full1[:n1]
            text(T(0., 2.52, .20) @ R(0., 0., 8. * oof), s1, max(0.28, len(s1) * 0.155), .32, 'b41422', 'italic', fade_out, shadow=0, kind_id=0)
        if n2 > 0:
            s2 = full2[:n2]
            text(T(0., 2.14, .20) @ R(0., 0., 8. * oof), s2, max(0.28, len(s2) * 0.155), .32, 'b41422', 'italic', fade_out, shadow=0, kind_id=0)

    # Exact DhXxC38INW1 f0923-928 heavy out-of-focus exit blur right before hard flip to black 16mm film!
    blur = max(blur, 0.0085 * oof)


# =========================================================================
# S08 (998..1056): SCRATCHED 16MM DARK FILM + FIXED-3D SCATTERED SERIF FLY-BACK (DhXxC38INW1 T09!)
# =========================================================================
def s08_scratched_serif(f, fade_out=1.0):
    f16 = q16(f)
    t = ease(f16, 998, 1054)
    # Camera starts tight & rolled on "Fakta" then smoothly pulls backward & un-rolls at crisp 16fps!
    eye_z = mix(4.2, 10.4, t)
    roll = mix(-32.0, -3.0, t)
    cam((mix(-0.6, 0.0, t), mix(0.8, 0.0, t), eye_z), (0., 0., 0.), roll, 1.875)

    card(T(0., 0., -2.6), 11.5, 20.0, 'v3_film_scratched.png', 'ffffff', 10, fade_out)
    # Fixed staggered 3D world-space italic serif words spread cleanly across all 4 quadrants (zero overlap!)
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
# S09 (1056..1148): 1-STEP WHITE FLASH + CC PAGE TURN NEWSPAPER + 3-LINE HIGHLIGHT + TORN-PAPER DISSOLVE!
# (Direct DhXxC38INW1 T10 & T11 f1004-1125!)
# =========================================================================
def s09_newspaper_tear(f, fade_out=1.0):
    global iris
    f16 = q16(f)
    k = int(round(f))
    # Exact DhXxC38INW1 f1004 1-step inverted bright white flash!
    if k in (1056, 1057):
        iris = -5.0

    t = sm(f16, 1058, 1148)
    tear = ease(f16, 1118, 1148)
    if tear < 0.01:
        card(T(0., 0., -2.2), 9.0, 16.0, 'v3_film_scratched.png', '929498', 10, fade_out)
    else:
        # Draw desaturated mahogany courtroom LIVE UNDERNEATH so jagged torn-paper upward dissolve reveals it!
        layer3d('court_0_bg.png', -3.2, fade_out, scale_mul=1.22, dof=2.2, bw=0.88, tint='6e6a64', kind_id=10)
        layer3d('court_1_mid.png', -1.0, fade_out * .85, scale_mul=1.10, dof=1.1, bw=0.88, tint='76726c')
        layer3d('court_2_hero.png', 0.4, fade_out * .70, scale_mul=1.05, dof=0.8, bw=0.88, tint='686460')
        soft(T(0., 0.15, 0.8), 7.2, 8.2, '101214', 0.62 * tear * fade_out)

    # Newspaper spins & unrolls upright (cylindrical CC Page Turn deform!), then zooms slightly as bottom tears away upward!
    unroll = dec4(f16, 1058, 1084)
    nm = T(mix(2.6, 0.0, unroll), mix(-1.8, 0.0, unroll), .25 + 1.0 * tear) @ R(mix(22., 0., unroll), mix(-32., 0., unroll), mix(-24., -1.5, unroll)) @ S(1.0 + 0.12 * sm(f16, 1084, 1118) + 0.18 * tear)

    if tear < 0.01:
        # 3-Line Multiply Yellow Highlighter sweeps across headline (f1080..1112) using kind=15!
        hi3 = (f16 - 1080) / 10.0
        A['strength'].value = max(0., min(3.0, hi3))
        shade(nm, 4.35, 5.80, .68 * unroll * fade_out)
        draw(flex, nm @ S(4.25, 5.66, 1.), 'ffffff', 15, 'v3_newspaper_cebongan.png', fade_out, (-1.6 * (1. - unroll), 0.35 * (1. - unroll), 0.06, 1))
        A['strength'].value = 0.
        # Rough hand-drawn red pen oval circling "Penyelidikan TNI AD" on top line!
        if f16 >= 1096:
            ou = dec(f16, 1096, 1112)
            A['strength'].value = ou
            card(nm @ T(-0.22, 1.72, .08), 3.35, .64, '', 'cc1422', 36, fade_out)
            A['strength'].value = 0.
    else:
        # EXACT DhXxC38INW1 T11 RAGGED TORN-PAPER UPWARD DISSOLVE (kind=38, photo = v3_tear_mask.png)!
        texture('v3_tear_mask.png').use(1)
        A['strength'].value = tear * 1.08
        draw(quad, nm @ S(4.25, 5.66, 1.), 'ffffff', 38, 'v3_newspaper_cebongan.png', fade_out)
        A['strength'].value = 0.


# =========================================================================
# S10 (1148..1470): 12-NODE GLOWING X-RAY VERDICT INFOGRAPHIC -> HALFTONE MONOCHROME TUGU FINALE!
# =========================================================================
def s10_verdict_finale(f, fade_out=1.0):
    global iris
    f16 = q16(f)
    k = int(round(f))

    # PART A (f1126..1346): 12-DEFENDANT GLOWING X-RAY DOT-MATRIX VERDICT INFOGRAPHIC OVER DESATURATED COURTROOM!
    if f16 < 1346:
        t = sm(f16, 1148, 1346)
        cam((mix(-.42, .42, t), mix(.24, -.24, t), mix(8.8, 7.8, t)), (0., 0., 0.), mix(-2.2, 1.8, t), 1.875)

        # 4-Layer Mahogany Courtroom heavily desaturated & darkened into tactile archival halftone backdrop!
        layer3d('court_0_bg.png', -3.2, fade_out, scale_mul=1.22, dof=2.2, bw=0.88, tint='6e6a64', kind_id=10)
        layer3d('court_1_mid.png', -1.0, fade_out * .85, scale_mul=1.10, dof=1.1, bw=0.88, tint='76726c')
        layer3d('court_2_hero.png', 0.4, fade_out * .70, scale_mul=1.05, dof=0.8, bw=0.88, tint='686460')
        soft(T(0., 0.15, 0.8), 7.2, 8.2, '101214', 0.72 * fade_out)

        cam()
        # Clean top archival header
        hu = dec4(f16, 1144, 1160)
        card(T(0., 2.55, .20) @ S(0.92 + 0.08 * hu), 4.55, 1.05, 'v3_verdict_header.png', 'ffffff', 23, hu * fade_out)

        # 12 GLOWING X-RAY VERDICT NODES (3x4 tactile matrix styled after DhXxC38INW1's glowing red/blue/yellow seat grid!)
        # Row 0 (TOP): 3 CRIMSON NODES = DIPECAT (Serda Ucok 11y, Serda Sugeng 8y, Koptu Kodik 6y!)
        # Row 1..2:    5 AMBER NODES (1 thn 9 bln), 1 BLUE NODE (1 thn 6 bln), 3 SILVER NODES (4 bln 20 hr)!
        nodes = [
            (-1.25,  1.20, 'ff2a36', '11 THN', 1162, True),
            ( 0.00,  1.20, 'e02832', '8 THN',  1172, True),
            ( 1.25,  1.20, 'c82832', '6 THN',  1182, True),
            (-1.50,  0.15, 'f4b828', '1.9T',   1192, False),
            (-0.75,  0.15, 'f4b828', '1.9T',   1196, False),
            ( 0.00,  0.15, 'f4b828', '1.9T',   1200, False),
            ( 0.75,  0.15, 'f4b828', '1.9T',   1204, False),
            ( 1.50,  0.15, 'f4b828', '1.9T',   1208, False),
            (-1.12, -0.78, '48b4ff', '1.6T',   1214, False),
            (-0.37, -0.78, 'b8c0cc', '4.6B',   1218, False),
            ( 0.37, -0.78, 'b8c0cc', '4.6B',   1222, False),
            ( 1.12, -0.78, 'b8c0cc', '4.6B',   1226, False),
        ]
        for nx, ny, ncol, nlbl, sf, is_main in nodes:
            if f16 < sf: continue
            nu = dec4(f16, sf, sf + 10)
            sz_n = (0.78 if is_main else 0.48) * (0.25 + 0.75 * nu)
            glow(T(nx, ny, .18), sz_n * 2.2, sz_n * 2.2, ncol, (0.48 if is_main else 0.30) * nu * fade_out)
            card(T(nx, ny, .22), sz_n, sz_n, '', ncol, 0, 0.96 * fade_out)
            text(T(nx, ny, .26), nlbl, sz_n * 0.85, (0.22 if is_main else 0.14), 'ffffff' if is_main else '16181c', 'heavy', nu * fade_out, shadow=0, kind_id=0)

        # Clean legend labels under rows
        if f16 >= 1184:
            text(T(0., 0.68, .25), 'UCOK (11T)   ·   SUGENG (8T)   ·   KODIK (6T)   [DIPECAT]', 4.25, .16, 'f4eb18', 'mono', sm(f16, 1184, 1196) * fade_out, shadow=.5, kind_id=0)
        if f16 >= 1226:
            text(T(0., -1.24, .25), '9 PERSONEL LAINNYA: 4 BLN 20 HR – 1 THN 9 BLN', 3.95, .16, 'cfd4dc', 'mono', sm(f16, 1226, 1238) * fade_out, shadow=.5, kind_id=0)

        # Climax Verdict Highlight ("11 TAHUN PENJARA & DIPECAT") circled by hand-drawn red pen!
        if f16 >= 1246:
            yellow_tag_wipe(T(0., -1.96, .30), 'EKSEKUTOR UTAMA: 11 TAHUN', 4.15, .52, f16, 1246, dur=14.)
        if f16 >= 1280:
            vu = dec4(f16, 1280, 1294)
            text(T(0., -2.62, .30), '& DIPECAT DARI TNI', 3.10, .34, white, 'heavy', vu * fade_out, shadow=.6, kind_id=24)
            A['strength'].value = dec(f16, 1288, 1306)
            card(T(0., -2.62, .34), 4.30, .96, '', 'e81c28', 36, fade_out)
            A['strength'].value = 0.
    else:
        # PART B (f1346..1470): EXACT 2-STEP NEG/CYAN STROBE -> MONOCHROME HALFTONE TUGU JOGJA FINALE!
        if k in (1346, 1347):
            iris = -3.0
        elif k in (1348, 1349):
            iris = -4.0

        t2 = sm(f16, 1346, 1470)
        cam((mix(0.32, -0.18, t2), mix(0.15, 0.0, t2), mix(7.6, 9.4, t2)), (0., 0., 0.), mix(2.5, 0.0, t2), 1.875)
        layer3d('jogja_0_bg.png', -3.2, fade_out, scale_mul=1.22, dof=1.6, bw=0.95, tint='a6aab2', kind_id=10)
        layer3d('jogja_1_mid.png', -1.4, fade_out * .85, scale_mul=1.12, dof=0.8, bw=0.95, tint='a2a6ae')
        layer3d('jogja_2_hero.png', 0.2, fade_out * .92, scale_mul=1.06, dof=0.3, bw=0.95, tint='babec6')
        soft(T(0., 0.35, 0.8), 7.0, 5.4, '0e1012', 0.72 * fade_out)
        cam()

        # Per-character blur-scramble closing thesis + red underline + crisp white tactile print badge 'ixtaworks'!
        blur_scramble_title(T(0.,  1.05, .28), 'TRAGEDI',  3.25, .64, white,   f16, 1352, dur=18., face='heavy')
        blur_scramble_title(T(0.,  0.34, .28), 'CEBONGAN', 3.75, .68, crimson, f16, 1362, dur=18., face='heavy')
        if f16 >= 1380:
            text(T(0., -0.36, .28), 'Ujian terbesar hukum', 3.10, .38, white, 'italic', dec(f16, 1380, 1396) * fade_out, shadow=.6, kind_id=0)
        if f16 >= 1404:
            text(T(0., -0.84, .28), 'di balik jeruji.', 2.45, .40, 'f4eb18', 'italic', dec(f16, 1404, 1420) * fade_out, shadow=.6, kind_id=0)
        # Clean tactile white print card badge matching DhXxC38INW1 outro pill!
        if f16 >= 1418:
            bu = dec4(f16, 1418, 1430)
            bm = T(0., -2.18, .32) @ S(0.65 + 0.35 * bu)
            card(bm, 2.55, .56, '', 'f4f2ec', 0, 0.96 * bu * fade_out)
            text(bm @ T(0., .01, .04), 'ixtaworks', 1.85, .28, '141416', 'pill', bu * fade_out, shadow=0, kind_id=0, track=10)
