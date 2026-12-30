# api_cookbook_snippets.py — Isolated 15-25 Line Mode A Syntax Snippets Across ALL 8 IG References (v5.0)
# DO NOT COPY AS A FULL-REEL SEQUENCE! Mix, remix, and invent original visual worlds for every story.

# --- SNIPPET 1: Panoramic 4-Layer Real Archival Photo Diorama (DffBJweOo9e + Real-Face Priority) ---
def snippet_panoramic_real_3d(f, fade_out=1.0):
    # Full landscape news photo (e.g. 1920x1080 -> aspect=1.778 -> aspect_w=17.07, aspect_h=9.6)
    eye_x = key(f, 0, -1.6, 60, 0.0, 120, 1.6)
    cam((eye_x, key(f, 0, .25, 120, -.15), key(f, 0, 9.4, 120, 7.6)), (eye_x * 0.7, 0., 0.), key(f, 0, -2.5, 120, 2.2), 1.875)
    pw, ph = 17.07, 9.60
    a1, dx1, dy1, dz1, _, _, d1 = stage_enter(f, 0, 14, z_from=-1.2, dof_from=1.6)
    layer3d('scene_0_bg.png',    -3.4, a1 * fade_out, dx1, dy1, dz1, scale_mul=1.30, dof=1.1 + d1, kind_id=40, aspect_w=pw, aspect_h=ph)
    a2, dx2, dy2, dz2, _, _, d2 = stage_enter(f, 5, 15, y_from=-0.9, dof_from=1.8)
    layer3d('scene_1_layer.png', +0.25, a2 * fade_out, dx2, dy2, dz2, scale_mul=1.08, dof=d2, aspect_w=pw, aspect_h=ph)
    a3, dx3, dy3, dz3, _, _, d3 = stage_enter(f, 11, 16, z_from=1.3, y_from=-1.2, dof_from=2.1)
    layer3d('scene_2_layer.png', +2.05, a3 * fade_out, dx3, dy3, dz3, scale_mul=1.10, dof=1.6 + d3, aspect_w=pw, aspect_h=ph)
    cam()

# --- SNIPPET 2: 3-Plane Chiaroscuro Directional Crimson Rim + Downward +Y Halftone Plume (DhDGyiqSMKD) ---
def snippet_chiaroscuro_bunker(f, fade_out=1.0):
    cam((key(f, 0, -.5, 90, .5), .15, key(f, 0, 9.2, 90, 7.8)), (0., 0., 0.), key(f, 0, -3., 90, 2.), 1.875)
    layer3d('room_0_bg.png', -3.2, fade_out, scale_mul=1.30, dof=1.0, bw=0.95, kind_id=10)
    rim_lit_layer3d('officer_1_layer.png', +0.30, rim_strength=0.92, alpha=fade_out, bw=0.88)
    vol_beam(T(0., 1.4, +1.05), 4.6, 5.6, 'ffb8a8', .18 * fade_out)
    cam()
    downward_plume_word(T(0., -1.85, .30), 'CRITICAL DECISION', h=0.46, f=f, start_f=12, col='f6ff01', alpha=fade_out)

# --- SNIPPET 3: Animated Selective-Color Desaturation Ramp + Curved Arc Wipe + Drip Wipe (Dg2JFOSIKPd) ---
def snippet_selective_color_and_wipes(f, fade_out=1.0):
    bw_ramp = ease(f, 18, 46)  # Enters full color, then drains surround to B&W while center hero stays vibrant!
    selective_color_layer('evidence_table.png', -0.4, bw_ramp=bw_ramp, alpha=fade_out, hero_rad=0.32, boost=0.35)
    if f >= 70:
        arc_wipe_card(T(0., 0., .15), 8.2, 14.6, 'tex_paper_light.png', f, 70, 90, alpha=fade_out)
    # Or jagged vertical drip matte wipe (kind=44):
    # drip_wipe_card(T(0., 0., .15), 8.2, 14.6, 'next_plate.png', f, 70, 78, alpha=fade_out)

# --- SNIPPET 4: North-Padded Feathered 3D Esri Map + Locked 3D Pin + Glowing Route (DhfXhSQuWc5 + DhXxC38INW1) ---
def snippet_feathered_3d_map(f, coords, route_mesh, fade_out=1.0):
    # IMPORTANT: Keep map_world_pt pins, routes & search rings INSIDE the map_m 3D transform BEFORE cam() reset!
    MAP_W, MAP_H = 20.0, 15.0
    p_a = map_world_pt(coords, 'OriginCity', MAP_W, MAP_H)
    p_b = map_world_pt(coords, 'TargetCity', MAP_W, MAP_H)
    rt = ease(f, 10, 66)
    pt = p_a * (1. - rt) + p_b * rt
    cam((pt[0]*0.9, pt[1]*0.9 - 1.35, mix(8.2, 5.6, rt)), (pt[0]*0.95, pt[1]*0.95, 0.), mix(-3., 2.5, rt), 1.875)
    map_m = T(0., 0., 0.) @ R(-18., 0., 0.)
    feathered_plane(map_m, MAP_W, MAP_H, 'map_wide.png', alpha=fade_out, feather=0.065)
    A['strength'].value = rt; draw(route_mesh, map_m @ T(0., 0., .04), crimson, 22, '', fade_out); A['strength'].value = 0.
    card(map_m @ T(p_b[0], p_b[1], .08), 2.6 * rt, 2.6 * rt, '', crimson, 39, rt * fade_out)
    cam()  # Reset cam ONLY for screen-space HUD tags!
    yellow_tag_wipe(T(0., 2.45, .30), 'ROUTE DISTANCE · 42 KM', 3.75, .46, f, 8, alpha=fade_out)

# --- SNIPPET 5: R6 Curved Floating Paper (deform.w=4) + Curved Torn-Paper Upward Dissolve (DffBJweOo9e + DhXxC38INW1) ---
def snippet_curved_paper_tear(f, fade_out=1.0):
    nm, pa = curved_paper_draw(
        'real_newspaper.png', 4.08, 5.44, f, start_f=0, end_f=96, alpha=fade_out,
        kind_id=15, hi_val=max(0., min(3.0, (f - 26) / 10.0)),
        tear_start=66, tear_mask='tear_mask_default.png', base_curl=0.22
    )
    if f >= 42 and f < 66:
        red_pen_oval(nm @ T(-0.14, 1.54, .08), 3.30, .82, f, 42, alpha=pa)

# --- SNIPPET 6: Tactile Kinetic Typography & Optical Profiles (DhIQx3QRPie + Dgm-Q8youTK + DgujeppoY3a) ---
def snippet_kinetic_type_options(f, fade_out=1.0):
    global opt_profile
    opt_profile = 2.0  # Switch optical profile cleanly: 0=clean_3d, 1=halftone_45, 2=dotmatrix_6px, 3=crt_grille
    ghost_box_wipe(T(0., 1.8, .2), 'THE HIDDEN RECORD', h=0.44, f=f, start_f=4, alpha=fade_out)
    blur_wipe_pill(T(0., 0.8, .2), 'DECEMBER 1968', 3.4, .58, f, 14, col=crimson, alpha=fade_out)
    galway_slit_word(T(0., -0.4, .2), 'Everything changed.', h=0.46, c='161412', f=f, start_f=24, alpha=fade_out)
    text_fit(T(0., -1.4, .2), 'Zero stretched spaghetti text!', h=0.32, max_w=4.0, c='242628', font='serif', a=fade_out)
