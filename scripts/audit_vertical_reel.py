"""Vertical 9:16 REF vs OURS SBS contact sheets, 8-frame motion strips, hero stills & pixel/audio audit."""

from __future__ import annotations
import argparse
import json
import math
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def load_font(size: int = 15) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for c in ("C:/Windows/Fonts/consolab.ttf", "C:/Windows/Fonts/arialbd.ttf"):
        if Path(c).exists():
            try:
                return ImageFont.truetype(c, size=size)
            except Exception:
                pass
    return ImageFont.load_default()


def parse_fps(rate_str: str) -> float:
    if not rate_str or rate_str == "0/0":
        return 0.0
    if "/" in rate_str:
        n, d = rate_str.split("/", 1)
        return float(n) / float(d) if float(d) else 0.0
    return float(rate_str)


def run_ffprobe(vp: Path) -> dict:
    data = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_format", "-show_streams", "-count_frames",
        "-print_format", "json", str(vp)
    ], text=True))
    vs = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    as_ = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    r_fps = parse_fps(vs.get("r_frame_rate", "0/0"))
    avg_fps = parse_fps(vs.get("avg_frame_rate", "0/0"))
    return {
        "width": int(vs.get("width", 0)),
        "height": int(vs.get("height", 0)),
        "codec": vs.get("codec_name"),
        "pix_fmt": vs.get("pix_fmt"),
        "r_frame_rate": vs.get("r_frame_rate"),
        "avg_frame_rate": vs.get("avg_frame_rate"),
        "fps": round(r_fps or avg_fps, 4),
        "nb_read_frames": int(vs.get("nb_read_frames", 0)),
        "duration_video": float(vs.get("duration", 0.0) or 0.0),
        "size_mb": round(int(data.get("format", {}).get("size", 0)) / (1024 * 1024), 2),
        "audio_codec": as_.get("codec_name") if as_ else None,
        "audio_sample_rate": int(as_.get("sample_rate", 0)) if as_ else None,
        "audio_channels": int(as_.get("channels", 0)) if as_ else None,
    }


def run_volumedetect(vp: Path) -> dict:
    proc = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(vp), "-af", "volumedetect", "-f", "null", "-"
    ], capture_output=True, text=True)
    out = proc.stderr + "\n" + proc.stdout
    res = {"mean_volume_db": None, "max_volume_db": None, "clipped_0db": 0}
    for ln in out.splitlines():
        if "mean_volume:" in ln:
            res["mean_volume_db"] = float(ln.split("mean_volume:")[1].split("dB")[0].strip())
        elif "max_volume:" in ln:
            res["max_volume_db"] = float(ln.split("max_volume:")[1].split("dB")[0].strip())
        elif "histogram_0db:" in ln:
            res["clipped_0db"] = int(ln.split("histogram_0db:")[1].strip().split()[0])
    return res


def decode_raw(vp: Path, w: int, h: int) -> np.ndarray:
    proc = subprocess.run([
        "ffmpeg", "-v", "error", "-i", str(vp), "-vf", f"scale={w}:{h}:flags=area",
        "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
    ], capture_output=True, check=True)
    fb = w * h * 3
    n = len(proc.stdout) // fb
    return np.frombuffer(proc.stdout[: n * fb], dtype=np.uint8).reshape((n, h, w, 3))


def extract_frames(vp: Path, indices: list[int], w: int, h: int) -> dict[int, Image.Image]:
    uniq = sorted(set(indices))
    out: dict[int, Image.Image] = {}
    fb = w * h * 3
    for s in range(0, len(uniq), 90):
        chunk = uniq[s : s + 90]
        expr = "+".join(f"eq(n\\,{i})" for i in chunk)
        proc = subprocess.run([
            "ffmpeg", "-v", "error", "-i", str(vp),
            "-vf", f"select='{expr}',scale={w}:{h}:flags=lanczos",
            "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
        ], capture_output=True, check=True)
        n = len(proc.stdout) // fb
        for k in range(min(n, len(chunk))):
            out[chunk[k]] = Image.frombytes("RGB", (w, h), proc.stdout[k * fb : (k + 1) * fb])
    return out


def make_pair_grid(ref_p: Path, ours_p: Path, frames: list[int], fps: float, out_path: Path,
                   title: str, cols: int = 4, cell_w: int = 234, cell_h: int = 416) -> None:
    """Side-by-side REF (left) | OURS (right) vertical 9:16 pairs — zero aspect squash!"""
    rows = max(1, math.ceil(len(frames) / cols))
    ref_i = extract_frames(ref_p, frames, cell_w, cell_h)
    ours_i = extract_frames(ours_p, frames, cell_w, cell_h)
    font = load_font(14)
    font_s = load_font(11)
    pair_w = cell_w * 2 + 2
    hdr_h, gap, pad = 24, 10, 12
    sw = pad * 2 + cols * pair_w + (cols - 1) * gap
    sh = pad * 2 + 26 + rows * (hdr_h + cell_h) + (rows - 1) * gap
    cv = Image.new("RGB", (sw, sh), (16, 16, 20))
    dr = ImageDraw.Draw(cv)
    dr.text((pad, 6), title, fill=(255, 240, 120), font=font)
    for idx, fn in enumerate(frames):
        r, c = idx // cols, idx % cols
        x0 = pad + c * (pair_w + gap)
        y0 = pad + 26 + r * (hdr_h + cell_h + gap)
        dr.rectangle([x0, y0, x0 + pair_w, y0 + hdr_h], fill=(32, 34, 42))
        dr.text((x0 + 8, y0 + 5), f"f{fn:04d} | t={fn / fps:05.2f}s", fill=(187, 253, 43), font=font)
        ry = y0 + hdr_h
        if fn in ref_i:
            cv.paste(ref_i[fn], (x0, ry))
        if fn in ours_i:
            cv.paste(ours_i[fn], (x0 + cell_w + 2, ry))
        dr.rectangle([x0 + cell_w, ry, x0 + cell_w + 2, ry + cell_h], fill=(255, 0, 145))
        dr.rectangle([x0, ry, x0 + 34, ry + 15], fill=(0, 0, 0))
        dr.text((x0 + 4, ry + 1), "REF", fill=(255, 255, 255), font=font_s)
        dr.rectangle([x0 + cell_w + 2, ry, x0 + cell_w + 42, ry + 15], fill=(0, 0, 0))
        dr.text((x0 + cell_w + 6, ry + 1), "OURS", fill=(187, 253, 43), font=font_s)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cv.save(out_path, quality=92, subsampling=0)


def run_pixel_audit(ref_p: Path, ours_p: Path, scenes: list[dict]) -> dict:
    w, h = 180, 320  # native 9:16!
    ref = decode_raw(ref_p, w, h).astype(np.float32)
    ours = decode_raw(ours_p, w, h).astype(np.float32)
    n = min(len(ref), len(ours))
    ref, ours = ref[:n], ours[:n]
    ref_l = 0.2126 * ref[..., 0] + 0.7152 * ref[..., 1] + 0.0722 * ref[..., 2]
    ours_l = 0.2126 * ours[..., 0] + 0.7152 * ours[..., 1] + 0.0722 * ours[..., 2]
    ref_m = np.abs(ref[1:] - ref[:-1]).mean(axis=(1, 2, 3))
    ours_m = np.abs(ours[1:] - ours[:-1]).mean(axis=(1, 2, 3))
    mae = np.abs(ref - ours).mean(axis=(1, 2, 3))

    dark_mismatch = []
    flat_mismatch = []
    for i in range(n):
        if ours_l[i].mean() < 12.0 and ref_l[i].mean() > 30.0:
            dark_mismatch.append(i)
        if ours_l[i].std() < 3.0 and ref_l[i].std() > 15.0:
            flat_mismatch.append(i)

    frozen_runs = []
    cur_start = None
    for i in range(len(ours_m)):
        if ours_m[i] < 0.08 and ref_m[i] > 0.8:
            if cur_start is None:
                cur_start = i
        else:
            if cur_start is not None and (i - cur_start) >= 6:
                frozen_runs.append([cur_start, i, i - cur_start])
            cur_start = None
    if cur_start is not None and (len(ours_m) - cur_start) >= 6:
        frozen_runs.append([cur_start, len(ours_m), len(ours_m) - cur_start])

    scene_stats = []
    for sc in scenes:
        a = max(0, int(sc["start_frame"]))
        b = min(n - 1, int(sc["end_frame"]))
        if b <= a:
            continue
        rm = float(ref_m[a:b].mean())
        om = float(ours_m[a:b].mean())
        ratio = round(om / rm, 3) if rm > 0.01 else 1.0
        rl = float(ref_l[a : b + 1].mean())
        ol = float(ours_l[a : b + 1].mean())
        scene_stats.append({
            "id": sc["id"],
            "frames": [a, b],
            "ref_luma": round(rl, 1),
            "ours_luma": round(ol, 1),
            "luma_delta": round(ol - rl, 1),
            "ref_motion": round(rm, 2),
            "ours_motion": round(om, 2),
            "motion_ratio": ratio,
            "mae": round(float(mae[a : b + 1].mean()), 2),
            "motion_pass": (om >= 0.65 * rm) if rm >= 0.5 else True,
        })

    return {
        "compared_frames": n,
        "global_ref_luma": round(float(ref_l.mean()), 2),
        "global_ours_luma": round(float(ours_l.mean()), 2),
        "global_ref_motion": round(float(ref_m.mean()), 2),
        "global_ours_motion": round(float(ours_m.mean()), 2),
        "global_motion_ratio": round(float(ours_m.mean() / max(ref_m.mean(), 1e-6)), 3),
        "global_mae": round(float(mae.mean()), 2),
        "dark_mismatch_count": len(dark_mismatch),
        "dark_mismatch_sample": dark_mismatch[:20],
        "flat_mismatch_count": len(flat_mismatch),
        "flat_mismatch_sample": flat_mismatch[:20],
        "frozen_runs": frozen_runs,
        "scenes": scene_stats,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", required=True, type=Path)
    ap.add_argument("--ours", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--prefix", default="r1")
    ap.add_argument("--scenes-json", type=Path, default=None)
    ap.add_argument("--sbs-frames", default="")
    ap.add_argument("--motion-strip", action="append", default=[])
    ap.add_argument("--hero-frames", default="")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    ref_probe = run_ffprobe(args.ref)
    ours_probe = run_ffprobe(args.ours)
    vol = run_volumedetect(args.ours)
    fps = ours_probe["fps"] or ref_probe["fps"] or 30.0

    scenes = []
    if args.scenes_json and args.scenes_json.exists():
        data = json.loads(args.scenes_json.read_text(encoding="utf-8"))
        scenes = data.get("scenes", [])
    audit = run_pixel_audit(args.ref, args.ours, scenes)

    sbs_files = []
    if args.sbs_frames:
        f_list = [int(x) for x in args.sbs_frames.split(",") if x.strip()]
    elif scenes:
        f_list = []
        for sc in scenes:
            a, b = int(sc["start_frame"]), int(sc["end_frame"])
            f_list.extend([min(b, a + 4), (a + b) // 2, max(a, b - 4)])
        f_list = sorted(set(f_list))
    else:
        f_list = list(range(0, ref_probe["nb_read_frames"], 36))

    per_sheet = 8
    for s in range(math.ceil(len(f_list) / per_sheet)):
        chunk = f_list[s * per_sheet : (s + 1) * per_sheet]
        op = args.out / f"sbs_{args.prefix}_{s + 1:02d}.jpg"
        make_pair_grid(args.ref, args.ours, chunk, fps, op,
                       f"REF (left) | OURS (right) [{args.prefix}] Sheet {s + 1}/{math.ceil(len(f_list) / per_sheet)}",
                       cols=4, cell_w=234, cell_h=416)
        sbs_files.append(str(op))

    strip_files = []
    for ms in args.motion_strip:
        name, fstr = ms.split(":", 1)
        fl = [int(x) for x in fstr.split(",") if x.strip()]
        op = args.out / f"motion_{name.lower()}_{args.prefix}.jpg"
        make_pair_grid(args.ref, args.ours, fl, fps, op,
                       f"MOTION STRIP {name} [{args.prefix}] — REF (left) | OURS (right)",
                       cols=4, cell_w=234, cell_h=416)
        strip_files.append(str(op))

    hero_files = []
    if args.hero_frames:
        for hf in [int(x) for x in args.hero_frames.split(",") if x.strip()]:
            op = args.out / f"hero_{args.prefix}_f{hf:04d}.png"
            ri = extract_frames(args.ref, [hf], 540, 960).get(hf)
            oi = extract_frames(args.ours, [hf], 540, 960).get(hf)
            cv = Image.new("RGB", (1084, 996), (14, 14, 18))
            dr = ImageDraw.Draw(cv)
            dr.text((12, 8), f"REF | f{hf:04d} ({hf / fps:.2f}s)", fill=(255, 255, 255), font=load_font(18))
            dr.text((554, 8), f"OURS [{args.prefix}] | f{hf:04d} ({hf / fps:.2f}s)", fill=(187, 253, 43), font=load_font(18))
            if ri:
                cv.paste(ri, (0, 36))
            if oi:
                cv.paste(oi, (544, 36))
            cv.save(op, compress_level=4)
            hero_files.append(str(op))

    out = {
        "ref_probe": ref_probe,
        "ours_probe": ours_probe,
        "volumedetect": vol,
        "pixel_audit": audit,
        "sbs_sheets": sbs_files,
        "motion_strips": strip_files,
        "hero_stills": hero_files,
    }
    report_json = args.out / f"audit_{args.prefix}.json"
    report_json.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Wrote {report_json}")
    print(f"REF: {ref_probe['width']}x{ref_probe['height']} @ {ref_probe['fps']}fps | {ref_probe['nb_read_frames']}f")
    print(f"OURS: {ours_probe['width']}x{ours_probe['height']} @ {ours_probe['fps']}fps | {ours_probe['nb_read_frames']}f | {ours_probe['size_mb']} MB")
    print(f"VOL: mean={vol['mean_volume_db']} dB | max={vol['max_volume_db']} dB | clipped={vol['clipped_0db']}")
    print(f"GLOBAL: luma ref={audit['global_ref_luma']} ours={audit['global_ours_luma']} | motion ratio={audit['global_motion_ratio']} | dark_mm={audit['dark_mismatch_count']} flat_mm={audit['flat_mismatch_count']} frozen={len(audit['frozen_runs'])}")


if __name__ == "__main__":
    main()
