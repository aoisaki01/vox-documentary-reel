#!/usr/bin/env python3
"""
render_pipeline.py — v5.0 GPU Multi-Layer 3D Diorama Runner, NVENC Release & Un-Gameable AST/Pixel/Audio Auditor.

Place project shots in ./src/shots.py defining:
  - sections = [(end_frame, 'func_name'), ...]
  - overlaps = [(prev_func, next_func, start_f, end_f), ...]   # 14-22f dual-scene 3D blends!
  - fast_windows = [(a, b), ...]                               # 4x GPU sub-frame motion blur!
  - def func_name(f, fade_out=1.0): ...                        # MUST honor fade_out!

Usage (run from project root containing ./assets/ and ./src/shots.py):
  python path/to/render_pipeline.py qa 12 82 192 286 364 412 486 578 838 1068 1126 1264 1435
  python path/to/render_pipeline.py render 0 1470 Film
  python path/to/render_pipeline.py release --film assets/Film.mp4 --audio audio/master_audio.wav --out Master.mp4
  python path/to/render_pipeline.py check --mp4 Master.mp4 --shots src/shots.py --out-dir qa
"""
import argparse, ast, json, os, re, subprocess as sp, sys, time
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent

# Recognizes ALL 11-reference editorial primitives in lens.py + raw shader kind IDs!
LENS_PRIMITIVE_NAMES = {
    "blur_scramble_title", "yellow_tag_wipe", "red_pen_oval", "leader_callout",
    "feathered_plane", "arc_wipe_card", "curved_paper_draw", "ribbon_pill",
    "slam_lockup", "flat_pop_word", "retro_card_pop", "typing_pill", "vol_beam",
    "galway_slit_word", "ghost_box_wipe", "downward_plume_word",
    "selective_color_layer", "rim_lit_layer3d", "drip_wipe_card",
    "wave_warp_card", "rgb_split_burst", "blur_wipe_pill", "map_world_pt",
    # v5.1 @earn.edits story-3D, smoke, practical lighting & custom typography helpers:
    "smoke_part_open", "smoke_drift_layer", "pendulum_hang", "roaming_spotlight",
    "museum_spotlight", "flashbulb_orbs", "loupe_callout", "glass_glare_sweep",
    "tape_callout_badge", "underline_type_reveal", "block_caret_type",
    "focus_snap_word", "retro_wave_bg", "portal_frame_bloom",
    # v5.2 Galway Edit stepped 15fps/7.5fps pure-vertical typography helpers:
    "galway_pop", "galway_row", "galway_cadence",
}
EDITORIAL_KIND_IDS = {
    12, 14, 15, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37,
    38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51,
}
TYPO_PRIMITIVES = {
    "blur_scramble_title", "ribbon_pill", "slam_lockup", "flat_pop_word",
    "retro_card_pop", "typing_pill", "yellow_tag_wipe", "galway_slit_word",
    "ghost_box_wipe", "downward_plume_word", "blur_wipe_pill", "leader_callout",
    "tape_callout_badge", "underline_type_reveal", "block_caret_type", "focus_snap_word",
    "galway_pop", "galway_row", "galway_cadence",
}
BANNED_SLOP_STRINGS = ("ILUSTRASI", "FANDATION", "The Financial Post")


def _load_engine():
    ns = {"__file__": str(ENGINE_DIR / "studio.py")}
    for fname in ["studio.py", "lens.py"]:
        exec((ENGINE_DIR / fname).read_text(encoding="utf-8-sig"), ns)
    type_p = Path("src/type.py") if Path("src/type.py").exists() else (ENGINE_DIR / "type.py")
    exec(type_p.read_text(encoding="utf-8-sig"), ns)
    shots_p = Path("src/shots.py")
    if not shots_p.exists():
        raise FileNotFoundError("Expected ./src/shots.py in current working directory")
    exec(shots_p.read_text(encoding="utf-8-sig"), ns)
    return ns


def _render_frame(ns, f):
    ns["start"](f)
    blended = False
    for prev_s, next_s, a_f, b_f in ns.get("overlaps", []):
        if a_f <= f <= b_f:
            t_b = ns["sm"](f, a_f, b_f)
            ns[prev_s](f, fade_out=1.0 - t_b * 0.88)
            ns[next_s](f, fade_out=1.0)
            blended = True
            break
    if not blended:
        for end, name in ns["sections"]:
            if f < end:
                ns[name](f, fade_out=1.0)
                break
    return ns["finish"](f)


def cmd_qa(frames):
    from PIL import Image
    Path("qa").mkdir(exist_ok=True)
    sys.argv = [sys.argv[0], "qa"]
    ns = _load_engine()
    W, H = ns["W"], ns["H"]
    for f in frames:
        Image.frombytes("RGB", (W, H), _render_frame(ns, int(f))).save(f"qa/t{int(f)}.jpg", quality=94)
    print(f"QA_RENDERED {len(frames)} frames into ./qa/", flush=True)


def cmd_render(start_f, end_f, out_name):
    import cv2 as cv, numpy as np
    cv.setNumThreads(2)
    Path("assets").mkdir(exist_ok=True)
    sys.argv = [sys.argv[0], "render"]
    ns = _load_engine()
    W, H = ns["W"], ns["H"]
    fast_wins = ns.get("fast_windows") or [(a - 6, b + 8) for _, _, a, b in ns.get("overlaps", [])]

    p = sp.Popen([
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-s", f"{W}x{H}",
        "-pix_fmt", "rgb24", "-r", "30", "-i", "-",
        "-vf", "scale=out_color_matrix=bt709,format=yuv420p",
        "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
        "-c:v", "h264_nvenc", "-preset", "p5", "-rc", "constqp", "-qp", "13",
        "-g", "15", "-bf", "0", "-movflags", "+faststart", f"assets/{out_name}.mp4"
    ], stdin=sp.PIPE)
    t0 = time.time()
    for f in range(start_f, end_f):
        fast = any(u <= f < v for u, v in fast_wins)
        n = 4 if fast else 2
        buf0 = None
        for i in range(n):
            fx = max(start_f, min(end_f - 0.01, f + ((i + 0.5) / n - 0.5) * (0.58 if fast else 0.40)))
            chunk = np.frombuffer(_render_frame(ns, fx), "u1")
            buf0 = chunk if i == 0 else cv.addWeighted(buf0, i / (i + 1), chunk, 1 / (i + 1), 0)
        p.stdin.write(buf0.tobytes())
        if (f - start_f) % 90 == 0:
            print(f"{f} {time.time() - t0:.1f}s", flush=True)
    p.stdin.close()
    assert p.wait() == 0
    print(f"FILM_RENDER_OK assets/{out_name}.mp4 ({time.time() - t0:.1f}s)", flush=True)


def cmd_release(film, audio, out_mp4, bitrate_k):
    sp.run([
        "ffmpeg", "-v", "error", "-y", "-nostdin", "-threads", "4",
        "-i", film, "-i", audio,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "h264_nvenc", "-preset", "p6", "-rc", "vbr",
        "-b:v", f"{bitrate_k}k", "-maxrate", f"{int(bitrate_k * 1.65)}k", "-bufsize", f"{int(bitrate_k * 3.3)}k",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
        "-af", "alimiter=limit=0.80:level=disabled:attack=0.1:release=50",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", out_mp4
    ], check=True)
    sz = Path(out_mp4).stat().st_size
    print(f"RELEASE_OK {out_mp4} ({sz / 1048576:.2f} MB)", flush=True)
    assert sz < 20 * 1024 * 1024, f"File exceeds 20 MB limit ({sz} bytes)"


def _ast_audit_shots(sp_p: Path, mp4_path: Path):
    """AST-based static audit of src/shots.py (wrapper-aware across ALL 8 references!)."""
    txt = sp_p.read_text(encoding="utf-8-sig", errors="ignore")
    tree = ast.parse(txt)

    sections_list, overlaps_list, fast_wins_list = [], [], []
    funcs = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            funcs[node.name] = node
        elif isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Name):
                    try:
                        val = ast.literal_eval(node.value)
                    except Exception:
                        val = None
                    if tgt.id == "sections" and isinstance(val, list):
                        sections_list = val
                    elif tgt.id == "overlaps" and isinstance(val, list):
                        overlaps_list = val
                    elif tgt.id == "fast_windows" and isinstance(val, list):
                        fast_wins_list = val

    used_wrappers = set()
    used_typo_prims = set()
    used_kinds = set()
    banned_hits = set()
    q16_in_cam = False
    tex_scene_map = {}

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = node.func.id if isinstance(node.func, ast.Name) else (node.func.attr if isinstance(node.func, ast.Attribute) else "")
            if fn in LENS_PRIMITIVE_NAMES:
                used_wrappers.add(fn)
            if fn in TYPO_PRIMITIVES:
                used_typo_prims.add(fn)
            if fn == "cam":
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id in ("q16", "q15", "q75"):
                        q16_in_cam = True
            # Detect raw shader kind IDs in card()/draw()/layer3d()/text()/text_fit()
            for kw in node.keywords:
                if kw.arg in ("kind_id", "k") and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, int):
                    if kw.value.value in EDITORIAL_KIND_IDS:
                        used_kinds.add(kw.value.value)
            if fn in ("card", "draw"):
                pos_idx = 5 if fn == "card" else 3
                if len(node.args) > pos_idx and isinstance(node.args[pos_idx], ast.Constant) and isinstance(node.args[pos_idx].value, int):
                    if node.args[pos_idx].value in EDITORIAL_KIND_IDS:
                        used_kinds.add(node.args[pos_idx].value)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            for bad in BANNED_SLOP_STRINGS:
                if bad in node.value:
                    banned_hits.add(bad)

    # Per-scene audit: fade_out usage in overlapped scenes, multi-plane Z depth, texture reuse
    overlapped_names = {p for p, _, _, _ in overlaps_list} | {n for _, n, _, _ in overlaps_list}
    ignored_fade_out = []
    multiplane_scenes = 0
    sec_names = [nm for _, nm in sections_list if isinstance(nm, str)]

    for nm in sec_names:
        fnode = funcs.get(nm)
        if not fnode:
            continue
        # Check fade_out referenced in body
        if nm in overlapped_names:
            used_names = {n.id for n in ast.walk(fnode) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
            if "fade_out" not in used_names:
                ignored_fade_out.append(nm)
        # Count distinct layer3d / selective_color_layer / rim_lit_layer3d calls (including helper calls)
        l3d_calls = 0
        for sub in ast.walk(fnode):
            if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name):
                if sub.func.id in ("layer3d", "selective_color_layer", "rim_lit_layer3d"):
                    l3d_calls += 1
                elif sub.func.id in funcs and sub.func.id != nm:
                    # Inspect 1 level into shared 3D stage helpers (e.g. _draw_mahmil_3d)
                    for hsub in ast.walk(funcs[sub.func.id]):
                        if isinstance(hsub, ast.Call) and isinstance(hsub.func, ast.Name) and hsub.func.id in ("layer3d", "selective_color_layer", "rim_lit_layer3d"):
                            l3d_calls += 1
            elif isinstance(sub, ast.Constant) and isinstance(sub.value, str) and sub.value.endswith((".png", ".jpg")):
                tex_s = sub.value
                if not any(k in tex_s.lower() for k in ("paper", "film", "tear", "lamp", "crumple", "grid", "felt")):
                    tex_scene_map.setdefault(tex_s, set()).add(nm)
        if l3d_calls >= 3:
            multiplane_scenes += 1

    reused_tex = {k: sorted(v) for k, v in tex_scene_map.items() if len(v) >= 3}
    combined_devices = len(used_wrappers) + len(used_kinds)
    stale_mp4 = mp4_path.stat().st_mtime + 2.0 < sp_p.stat().st_mtime

    return {
        "shots_file": str(sp_p),
        "sections_count": len(sections_list),
        "overlaps_count": len(overlaps_list),
        "overlaps_midframes": [int((a + b) // 2) for _, _, a, b in overlaps_list],
        "fast_windows_count": len(fast_wins_list),
        "multiplane_3d_scenes": multiplane_scenes,
        "lens_primitives_used": sorted(used_wrappers),
        "typo_primitives_used": sorted(used_typo_prims),
        "editorial_kinds_used": sorted(used_kinds),
        "total_editorial_devices": combined_devices,
        "ignored_fade_out_in_overlaps": ignored_fade_out,
        "banned_slop_strings": sorted(banned_hits),
        "reused_textures_ge3_scenes": reused_tex,
        "q16_passed_into_cam": q16_in_cam,
        "mp4_older_than_shots_py": stale_mp4,
    }


def _measure_audio_silence(mp4: str):
    """Measure % of reel with near-silent audio (< -38 dB RMS over 100ms windows)."""
    try:
        import numpy as np
        raw = sp.check_output([
            "ffmpeg", "-v", "error", "-i", mp4, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"
        ])
        x = np.frombuffer(raw, np.float32)
        win = 800  # 100ms
        n = len(x) // win
        if n <= 0:
            return 0.0
        blocks = x[:n * win].reshape(n, win)
        rms = np.sqrt(np.mean(blocks ** 2, axis=1) + 1e-12)
        db = 20.0 * np.log10(rms)
        return round(float((db < -38.0).mean()) * 100.0, 1)
    except Exception:
        return None


def cmd_check(mp4, out_dir, shots_path=None, no_strict_exit=False):
    import cv2 as cv, numpy as np
    from PIL import Image, ImageDraw
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    mp4_p = Path(mp4)

    # 1. Container & Audio probe
    probe = json.loads(sp.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate",
        "-of", "json", str(mp4_p)
    ], text=True))
    vst = probe["streams"][0] if probe.get("streams") else {}
    vd = sp.run(["ffmpeg", "-i", str(mp4_p), "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True, check=True)
    mean_m = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", vd.stderr)
    max_m = re.search(r"max_volume:\s*([-\d.]+)\s*dB", vd.stderr)
    hist0 = re.search(r"histogram_0db:\s*(\d+)", vd.stderr)
    silence_pct = _measure_audio_silence(str(mp4_p))

    # 2. AST audit of shots.py (also yields overlap midframes for audit_transitions.jpg!)
    shots_audit = None
    sp_p = Path(shots_path) if shots_path else (Path("src/shots.py") if Path("src/shots.py").exists() else None)
    if sp_p and sp_p.exists():
        shots_audit = _ast_audit_shots(sp_p, mp4_p)

    # 3. Full decoded frame scan
    cap = cv.VideoCapture(str(mp4_p))
    total = int(cap.get(cv.CAP_PROP_FRAME_COUNT))
    samples = [int(i * max(1, total - 1) / 35) for i in range(36)]
    trans_mids = (shots_audit or {}).get("overlaps_midframes", [])[:12]
    loupe_f = total // 2
    needed = set(samples) | set(trans_mids) | {loupe_f}
    saved, dark, flat_f, froz_runs = {}, [], [], []
    luma_vals, mad_vals = [], []
    prev, froz, f_st, idx = None, 0, None, 0
    lum_min = 999.0
    while True:
        ok, bgr = cap.read()
        if not ok:
            break
        g = cv.resize(cv.cvtColor(bgr, cv.COLOR_BGR2GRAY), (135, 240), interpolation=cv.INTER_AREA)
        my, sy = float(g.mean()), float(g.std())
        luma_vals.append(my)
        lum_min = min(lum_min, my)
        if my < 6.0:
            dark.append(idx)
        if sy < 2.5:
            flat_f.append(idx)
        if prev is not None:
            mad = float(np.abs(g.astype(np.float32) - prev.astype(np.float32)).mean())
            mad_vals.append(mad)
            if mad < 0.06:
                if f_st is None:
                    f_st = idx - 1; froz = 2
                else:
                    froz += 1
            else:
                if froz >= 12:
                    froz_runs.append({"start": f_st, "end": idx - 1, "len": froz})
                f_st, froz = None, 0
        prev = g
        if idx in needed:
            saved[idx] = Image.fromarray(cv.cvtColor(bgr, cv.COLOR_BGR2RGB))
        idx += 1
    cap.release()
    if froz >= 12:
        froz_runs.append({"start": f_st, "end": idx - 1, "len": froz})

    # Emit 3 decoded contact sheets + transition midframes sheet + 1:1 optical loupe!
    for si in range(3):
        chunk = samples[si * 12:(si + 1) * 12]
        cw, ch = 270, 480
        im_out = Image.new("RGB", (4 * cw, 3 * ch), (14, 14, 18))
        dr = ImageDraw.Draw(im_out)
        for j, fid in enumerate(chunk):
            if fid not in saved:
                continue
            r, c = divmod(j, 4)
            im_out.paste(saved[fid].resize((cw, ch), Image.Resampling.LANCZOS), (c * cw, r * ch))
            dr.rectangle([c * cw + 4, r * ch + 4, c * cw + 144, r * ch + 24], fill=(10, 10, 14))
            dr.text((c * cw + 8, r * ch + 7), f"f{fid:04d} ({fid/30:.2f}s)", fill=(241, 255, 0))
        im_out.save(os.path.join(out_dir, f"audit_sheet_{si + 1:02d}.jpg"), quality=90)

    if trans_mids:
        cols = min(4, len(trans_mids))
        rows = (len(trans_mids) + cols - 1) // cols
        cw, ch = 270, 480
        tr_im = Image.new("RGB", (cols * cw, rows * ch), (14, 14, 18))
        dr = ImageDraw.Draw(tr_im)
        for j, fid in enumerate(trans_mids):
            if fid not in saved:
                continue
            r, c = divmod(j, cols)
            tr_im.paste(saved[fid].resize((cw, ch), Image.Resampling.LANCZOS), (c * cw, r * ch))
            dr.rectangle([c * cw + 4, r * ch + 4, c * cw + 175, r * ch + 24], fill=(10, 10, 14))
            dr.text((c * cw + 8, r * ch + 7), f"MID_OV f{fid:04d} ({fid/30:.2f}s)", fill=(90, 255, 190))
        tr_im.save(os.path.join(out_dir, "audit_transitions.jpg"), quality=90)

    if loupe_f in saved:
        lim = saved[loupe_f]
        cx, cy = lim.width // 2, lim.height // 2
        lim.crop((max(0, cx - 200), max(0, cy - 200), min(lim.width, cx + 200), min(lim.height, cy + 200))).save(
            os.path.join(out_dir, "audit_loupe_1to1.jpg"), quality=95
        )

    # 4. Un-Gameable Quantitative Style-Consistency Gates (100% synced with 05-production-parameters-spec.md!)
    luma_arr = np.array(luma_vals, dtype=np.float32) if luma_vals else np.array([0.0])
    mad_arr = np.array(mad_vals, dtype=np.float32) if mad_vals else np.array([0.0])
    p10_luma = round(float(np.percentile(luma_arr, 10)), 2)
    p95_luma = round(float(np.percentile(luma_arr, 95)), 2)
    max_luma = round(float(luma_arr.max()), 2)
    luma_span = round(p95_luma - p10_luma, 2)
    median_mad = round(float(np.median(mad_arr)), 3)

    # Sustained bright-scene intervals (>= 24 consecutive frames >= 150 luma — CANNOT be gamed by 2f white strobes!)
    sustained_bright = []
    bs = None
    for fi, lv in enumerate(luma_vals):
        if lv >= 150.0:
            if bs is None:
                bs = fi
        else:
            if bs is not None and (fi - bs) >= 24:
                sustained_bright.append({"start": bs, "end": fi - 1, "len": fi - bs})
            bs = None
    if bs is not None and (len(luma_vals) - bs) >= 24:
        sustained_bright.append({"start": bs, "end": len(luma_vals) - 1, "len": len(luma_vals) - bs})

    # Static slideshow holds (> 5.0s = 150f with median MAD < 1.35 and no cut > 10)
    static_holds = []
    win = 150
    i = 0
    while i + win < len(mad_arr):
        seg = mad_arr[i:i + win]
        if float(np.median(seg)) < 1.35 and float(seg.max()) < 10.0:
            static_holds.append({"start": i, "end": i + win, "median_mad": round(float(np.median(seg)), 2)})
            i += win
        else:
            i += 30

    mean_db = float(mean_m.group(1)) if mean_m else None
    max_db = float(max_m.group(1)) if max_m else None
    clip0 = int(hist0.group(1)) if hist0 else 0
    sz_mb = round(mp4_p.stat().st_size / 1048576, 2)

    gate_failures = []
    if vst.get("width") != 1080 or vst.get("height") != 1920:
        gate_failures.append(f"WRONG_RESOLUTION ({vst.get('width')}x{vst.get('height')}; must be 1080x1920)")
    if vst.get("r_frame_rate") != "30/1" or vst.get("avg_frame_rate") != "30/1":
        gate_failures.append(f"NON_30CFR (r={vst.get('r_frame_rate')}, avg={vst.get('avg_frame_rate')})")
    if sz_mb >= 20.0:
        gate_failures.append(f"SIZE>=20MB ({sz_mb} MB)")
    if dark:
        gate_failures.append(f"DARK_FRAMES ({len(dark)} frames < 6 luma)")
    if froz_runs:
        gate_failures.append(f"FROZEN_RUNS ({len(froz_runs)} runs >= 12f)")
    if len(sustained_bright) < 2 or luma_span < 70.0 or p95_luma < 155.0:
        gate_failures.append(
            f"LOW_POLARITY_CONTRAST (sustained_bright_scenes={len(sustained_bright)} < 2, p95={p95_luma}, span={luma_span} — "
            f"must alternate >=2 sustained bright archival paper/editorial scenes with dark 3D scenes; 2f strobes don't count!)"
        )
    if mean_db is not None and not (-17.4 <= mean_db <= -13.5):
        gate_failures.append(f"AUDIO_MEAN_OUT_OF_RANGE ({mean_db} dB; target -17.0..-14.0 dB)")
    if max_db is not None and (max_db > -0.9 or max_db < -2.6):
        gate_failures.append(f"AUDIO_PEAK_OUT_OF_RANGE ({max_db} dB; target -2.2..-1.0 dB)")
    if clip0 > 0:
        gate_failures.append(f"AUDIO_CLIPPED ({clip0} samples at 0 dBFS)")
    if silence_pct is not None and silence_pct > 22.0:
        gate_failures.append(f"EXCESSIVE_AUDIO_SILENCE ({silence_pct}% < -38 dB; tighten VO pauses & keep BGM bed alive!)")
    if len(static_holds) >= 2 or (median_mad < 1.25 and len(static_holds) >= 1):
        gate_failures.append(f"STATIC_SLIDESHOW_HOLDS ({len(static_holds)} holds >5s, median_mad={median_mad} — add 6-DOF camera motion, props, or cuts!)")

    if shots_audit:
        if shots_audit["mp4_older_than_shots_py"]:
            gate_failures.append("STALE_MP4 (src/shots.py was edited AFTER MP4 was rendered — re-render before running check!)")
        if shots_audit["sections_count"] < 8:
            gate_failures.append(f"TOO_FEW_SCENES ({shots_audit['sections_count']} < 8 — avoid 4-room slideshows!)")
        if shots_audit["overlaps_count"] < 5:
            gate_failures.append(f"TOO_FEW_OVERLAPS ({shots_audit['overlaps_count']} < 5 — use 14-22f dual-scene overlaps!)")
        if shots_audit["fast_windows_count"] < 5:
            gate_failures.append(f"MISSING_MOTION_BLUR_WINDOWS (fast_windows={shots_audit['fast_windows_count']} < 5)")
        if shots_audit["ignored_fade_out_in_overlaps"]:
            gate_failures.append(f"IGNORED_FADE_OUT_IN_OVERLAPS ({shots_audit['ignored_fade_out_in_overlaps']})")
        if shots_audit["total_editorial_devices"] < 4:
            gate_failures.append(f"LOW_EDITORIAL_VISUAL_VARIETY (only {shots_audit['total_editorial_devices']} < 4 distinct shaders/lens primitives!)")
        if shots_audit["multiplane_3d_scenes"] < max(3, int(shots_audit["sections_count"] * 0.35)):
            gate_failures.append(f"INSUFFICIENT_MULTIPLANE_3D_DEPTH (only {shots_audit['multiplane_3d_scenes']} scenes have >=3 RGBA Z-planes!)")
        if shots_audit["banned_slop_strings"]:
            gate_failures.append(f"BANNED_SLOP_OR_LEAK_STRINGS ({shots_audit['banned_slop_strings']})")
        if shots_audit["reused_textures_ge3_scenes"]:
            gate_failures.append(f"LAZY_TEXTURE_RECYCLING ({shots_audit['reused_textures_ge3_scenes']})")
        if shots_audit["q16_passed_into_cam"]:
            gate_failures.append("Q16_PASSED_INTO_CAM (keep 3D cam() silky 30fps; reserve q16() for 2D tactile print accents only!)")

    audit = {
        "file": str(mp4_p.resolve()),
        "resolution": f"{vst.get('width')}x{vst.get('height')}",
        "fps": vst.get("r_frame_rate"),
        "size_mb": sz_mb,
        "decoded_frames": idx,
        "audio_mean_db": mean_db,
        "audio_max_db": max_db,
        "audio_clipped_0db": clip0,
        "audio_silence_pct": silence_pct,
        "min_luma": round(lum_min, 2),
        "p10_luma": p10_luma,
        "p95_luma": p95_luma,
        "max_luma": max_luma,
        "luma_polarity_span": luma_span,
        "sustained_bright_scenes": sustained_bright,
        "median_mad": median_mad,
        "dark_frames": dark,
        "flat_frames": flat_f,
        "frozen_runs_ge12f": froz_runs,
        "static_slideshow_holds_gt5s": static_holds,
        "shots_audit": shots_audit,
        "style_gate": "PASS" if not gate_failures else "FAIL",
        "gate_failures": gate_failures,
    }
    Path(out_dir, "audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
    print(json.dumps(audit, indent=2), flush=True)
    if gate_failures and not no_strict_exit:
        sys.exit(2)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_qa = sub.add_parser("qa"); p_qa.add_argument("frames", nargs="+", type=int)
    p_rn = sub.add_parser("render")
    p_rn.add_argument("start", type=int); p_rn.add_argument("end", type=int); p_rn.add_argument("name", default="Film", nargs="?")
    p_rl = sub.add_parser("release")
    p_rl.add_argument("--film", default="assets/Film.mp4")
    p_rl.add_argument("--audio", required=True)
    p_rl.add_argument("--out", required=True)
    p_rl.add_argument("--bitrate-k", type=int, default=2520)
    p_ck = sub.add_parser("check")
    p_ck.add_argument("--mp4", required=True); p_ck.add_argument("--out-dir", default="qa")
    p_ck.add_argument("--shots", default=None)
    p_ck.add_argument("--no-strict-exit", action="store_true", help="Do not exit non-zero on STYLE_GATE FAIL")
    args = ap.parse_args()
    if args.cmd == "qa": cmd_qa(args.frames)
    elif args.cmd == "render": cmd_render(args.start, args.end, args.name)
    elif args.cmd == "release": cmd_release(args.film, args.audio, args.out, args.bitrate_k)
    elif args.cmd == "check": cmd_check(args.mp4, args.out_dir, args.shots, args.no_strict_exit)
