#!/usr/bin/env python3
"""
render_pipeline.py — Reusable GPU Multi-Layer 3D Diorama Runner, NVENC Release & Decoded QA Auditor.

Place project shots in ./src/shots.py defining:
  - sections = [(end_frame, 'func_name'), ...]
  - overlaps = [(prev_func, next_func, start_f, end_f), ...]   # 12-20f dual-scene 3D blends!
  - def func_name(f, fade_out=1.0): ...

Usage (run from project root containing ./assets/ and ./src/shots.py):
  python path/to/render_pipeline.py qa 22 62 178 488 1345 1632
  python path/to/render_pipeline.py render 0 1650 Film
  python path/to/render_pipeline.py release --film assets/Film.mp4 --audio assets/master_audio.wav --out Master_3D.mp4
  python path/to/render_pipeline.py check --mp4 Master_3D.mp4 --out-dir qa
"""
import argparse, json, os, re, subprocess as sp, sys, time
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent


def _load_engine():
    ns = {"__file__": str(ENGINE_DIR / "studio.py")}
    # Always load core studio & lens from packaged diorama3d engine; allow project src/ to override type.py!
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


def cmd_check(mp4, out_dir):
    import cv2 as cv, numpy as np
    from PIL import Image, ImageDraw
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    vd = sp.run(["ffmpeg", "-i", mp4, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True, check=True)
    mean_m = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", vd.stderr)
    max_m = re.search(r"max_volume:\s*([-\d.]+)\s*dB", vd.stderr)
    hist0 = re.search(r"histogram_0db:\s*(\d+)", vd.stderr)

    cap = cv.VideoCapture(mp4)
    total = int(cap.get(cv.CAP_PROP_FRAME_COUNT))
    samples = [int(i * (total - 1) / 35) for i in range(36)]
    needed = set(samples)
    saved, dark, flat_f, froz_runs = {}, [], [], []
    prev, froz, f_st, idx = None, 0, None, 0
    lum_min = 999.0
    while True:
        ok, bgr = cap.read()
        if not ok: break
        g = cv.resize(cv.cvtColor(bgr, cv.COLOR_BGR2GRAY), (135, 240), interpolation=cv.INTER_AREA)
        my, sy = float(g.mean()), float(g.std())
        lum_min = min(lum_min, my)
        if my < 6.0: dark.append(idx)
        if sy < 2.5: flat_f.append(idx)
        if prev is not None:
            mad = float(np.abs(g.astype(np.float32) - prev.astype(np.float32)).mean())
            if mad < 0.06:
                if f_st is None: f_st = idx - 1; froz = 2
                else: froz += 1
            else:
                if froz >= 12: froz_runs.append({"start": f_st, "end": idx - 1, "len": froz})
                f_st, froz = None, 0
        prev = g
        if idx in needed:
            saved[idx] = Image.fromarray(cv.cvtColor(bgr, cv.COLOR_BGR2RGB))
        idx += 1
    cap.release()
    if froz >= 12: froz_runs.append({"start": f_st, "end": idx - 1, "len": froz})

    for si in range(3):
        chunk = samples[si * 12:(si + 1) * 12]
        cw, ch = 270, 480
        im_out = Image.new("RGB", (4 * cw, 3 * ch), (14, 14, 18))
        dr = ImageDraw.Draw(im_out)
        for j, fid in enumerate(chunk):
            if fid not in saved: continue
            r, c = divmod(j, 4)
            im_out.paste(saved[fid].resize((cw, ch), Image.Resampling.LANCZOS), (c * cw, r * ch))
            dr.rectangle([c * cw + 4, r * ch + 4, c * cw + 144, r * ch + 24], fill=(10, 10, 14))
            dr.text((c * cw + 8, r * ch + 7), f"f{fid:04d} ({fid/30:.2f}s)", fill=(241, 255, 0))
        im_out.save(os.path.join(out_dir, f"audit_sheet_{si + 1:02d}.jpg"), quality=90)

    audit = {
        "file": str(Path(mp4).resolve()),
        "size_mb": round(Path(mp4).stat().st_size / 1048576, 2),
        "decoded_frames": idx,
        "audio_mean_db": float(mean_m.group(1)) if mean_m else None,
        "audio_max_db": float(max_m.group(1)) if max_m else None,
        "audio_clipped_0db": int(hist0.group(1)) if hist0 else 0,
        "min_luma": round(lum_min, 2),
        "dark_frames": dark,
        "flat_frames": flat_f,
        "frozen_runs_ge12f": froz_runs,
    }
    Path(out_dir, "audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
    print(json.dumps(audit, indent=2), flush=True)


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
    args = ap.parse_args()
    if args.cmd == "qa": cmd_qa(args.frames)
    elif args.cmd == "render": cmd_render(args.start, args.end, args.name)
    elif args.cmd == "release": cmd_release(args.film, args.audio, args.out, args.bitrate_k)
    elif args.cmd == "check": cmd_check(args.mp4, args.out_dir)
