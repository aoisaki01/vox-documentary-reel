#!/usr/bin/env python3
"""
split_diorama_layers.py — v3.0 Multi-Plane 3D Diorama Layer Extractor

Splits single cinematic photographs or multi-person cutouts into genuinely separated
RGBA Z-depth layers (Far BG, Midground, Hero Subject, Foreground Occlusion) using
Depth-Anything-V2 + halo-free Navier-Stokes/Gaussian background filling so 3D cameras
can fly between layers and animate each plane entering 1-by-1 with real DOF parallax.

Usage:
  # Split a single photo into 3-4 Z-depth layers + clean inpainted BG:
  python split_diorama_layers.py scene --in plate.png --out-dir ./layers --prefix s01 --cuts 34,90,196

  # Split a multi-person RGBA cutout into 3 staggered Z-depth rows (Lead / Mid / Back):
  python split_diorama_layers.py team --in team_rgba.png --out-dir ./layers --prefix inv
"""
import argparse, os, cv2
import numpy as np
from PIL import Image


def load_depth_pipe():
    import torch
    from transformers import pipeline
    device = 0 if torch.cuda.is_available() else -1
    return pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device=device)


def estimate_depth(pipe, rgb_np):
    res = pipe(Image.fromarray(rgb_np))
    dep = np.array(res["depth"], dtype=np.uint8)
    if dep.shape[:2] != rgb_np.shape[:2]:
        dep = cv2.resize(dep, (rgb_np.shape[1], rgb_np.shape[0]), interpolation=cv2.INTER_LINEAR)
    return dep


def soft_mask(bin_mask, open_k=3, close_k=9, feather=2.2, dilate_px=0):
    m = (bin_mask.astype(np.uint8) * 255)
    if open_k > 0:
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (open_k, open_k)))
    if close_k > 0:
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (close_k, close_k)))
    if dilate_px > 0:
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (dilate_px * 2 + 1, dilate_px * 2 + 1)))
    if feather > 0:
        k = int(feather * 2) * 2 + 1
        m = cv2.GaussianBlur(m, (k, k), feather * 0.65)
    return m


def smooth_bg_fill(rgb, mask_bin, dilate=12, blur_k=51, darken=0.72):
    """Navier-Stokes inpaint + heavy pocket smooth so zero geometric Telea wedges appear behind parallaxing layers."""
    m = (mask_bin.astype(np.uint8) * 255)
    if dilate > 0:
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (dilate * 2 + 1, dilate * 2 + 1)))
    inp = cv2.inpaint(rgb[:, :, ::-1], m, 9, cv2.INPAINT_NS)[:, :, ::-1]
    blurred = cv2.GaussianBlur(inp, (blur_k, blur_k), 0)
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255.0, (41, 41), 0)[:, :, None]
    out = inp.astype(np.float32) * (1.0 - mf * 0.92) + blurred.astype(np.float32) * (mf * 0.92)
    out = out * (1.0 - mf * (1.0 - darken))
    return np.clip(out, 0, 255).astype(np.uint8)


def save_rgba(path, rgb, alpha):
    Image.fromarray(np.dstack([rgb, alpha.astype(np.uint8)]), "RGBA").save(path)


def _emit_checker_qa(out_dir, prefix, cuts):
    """Auto-emit 2x2 checkerboard QA sheet + detect empty or watermark-banner-trapped layers!"""
    from PIL import ImageDraw
    paths = [os.path.join(out_dir, f"{prefix}_0_bg.png")] + [
        os.path.join(out_dir, f"{prefix}_{i+1}_layer.png") for i in range(len(cuts))
    ]
    tw, th = 420, 290
    cols = min(2, len(paths))
    rows = (len(paths) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (16, 18, 22))
    dr = ImageDraw.Draw(sheet)
    warnings = []
    for idx, p in enumerate(paths):
        im = Image.open(p).convert("RGBA")
        arr = np.array(im)
        a = arr[:, :, 3] > 24
        cov = float(a.mean()) * 100.0
        # Watermark-banner trap detector: >55% of non-transparent pixels concentrated in bottom 18% strip!
        h_img = a.shape[0]
        bot_ratio = float(a[int(h_img * 0.82):, :].sum()) / max(1.0, float(a.sum())) * 100.0
        tag = os.path.basename(p)
        if idx > 0 and cov < 2.0:
            warnings.append(f"{tag}: NEARLY_EMPTY ({cov:.1f}% opaque — adjust --cuts!)")
        if idx > 0 and bot_ratio > 55.0:
            warnings.append(f"{tag}: WATERMARK_BANNER_TRAP ({bot_ratio:.0f}% pixels trapped in bottom 18% — crop agency banner BEFORE splitting!)")
        bw, bh = tw - 16, th - 32
        bg = Image.new("RGB", (bw, bh), (42, 46, 54))
        bdr = ImageDraw.Draw(bg)
        for yy in range(0, bh, 14):
            for xx in range(0, bw, 14):
                if ((xx // 14) + (yy // 14)) % 2 == 0:
                    bdr.rectangle([xx, yy, xx + 13, yy + 13], fill=(68, 74, 84))
        im.thumbnail((bw, bh), Image.Resampling.LANCZOS)
        bg.paste(im, ((bw - im.width) // 2, (bh - im.height) // 2), im)
        r, c = divmod(idx, cols)
        sheet.paste(bg, (c * tw + 8, r * th + 26))
        col_txt = (255, 90, 90) if (idx > 0 and (cov < 2.0 or bot_ratio > 55.0)) else (240, 244, 248)
        dr.text((c * tw + 10, r * th + 6), f"{tag} | cov={cov:.1f}% bot18={bot_ratio:.0f}%", fill=col_txt)
    qa_path = os.path.join(out_dir, f"{prefix}_layers_qa.jpg")
    sheet.save(qa_path, quality=90)
    print(f"LAYER_QA_SHEET: {qa_path}")
    for w in warnings:
        print(f"[LAYER_QA_WARN] {w}")


def split_scene(in_path, out_dir, prefix, cuts):
    os.makedirs(out_dir, exist_ok=True)
    rgb = np.array(Image.open(in_path).convert("RGB"))
    pipe = load_depth_pipe()
    dep = estimate_depth(pipe, rgb)
    cv2.imwrite(os.path.join(out_dir, f"{prefix}_depth.png"), dep)

    if cuts == ["auto"]:
        p30, p62, p86 = [int(v) for v in np.percentile(dep, [30, 62, 86])]
        cuts = sorted({max(16, p30), max(p30 + 22, p62), max(p62 + 24, p86)})
    else:
        cuts = sorted(int(c) for c in cuts)
    # Layer 0: Clean inpainted far background behind all foreground bands
    bg_img = smooth_bg_fill(rgb, dep >= cuts[0])
    Image.fromarray(bg_img).save(os.path.join(out_dir, f"{prefix}_0_bg.png"))

    # Layers 1..N: Progressive depth bands (include deeper fg extension so parallax never reveals hairline seams)
    for idx, lo in enumerate(cuts):
        mask = dep >= lo
        feather = 3.4 if idx == len(cuts) - 1 else 2.2
        save_rgba(os.path.join(out_dir, f"{prefix}_{idx + 1}_layer.png"), rgb, soft_mask(mask, 3, 9, feather))
    print(f"OK split_scene {prefix}: 1 BG + {len(cuts)} RGBA layers (cuts={cuts}) saved to {out_dir}")
    _emit_checker_qa(out_dir, prefix, cuts)


def split_team(in_path, out_dir, prefix):
    """Row-relative depth separation of a 5-person RGBA cutout into 3 staggered Z-rows without chopping heads."""
    os.makedirs(out_dir, exist_ok=True)
    rgba = np.array(Image.open(in_path).convert("RGBA"))
    rgb, alpha = rgba[:, :, :3], rgba[:, :, 3]
    pipe = load_depth_pipe()
    dep = estimate_depth(pipe, rgb).astype(np.float32)
    H, W = alpha.shape
    fg_ok = alpha > 24
    xs_all = np.arange(W)

    row1 = np.zeros((H, W), dtype=bool)
    row2 = np.zeros((H, W), dtype=bool)
    for y in range(H):
        xs = np.where(fg_ok[y])[0]
        if len(xs) < 10:
            continue
        c_band = xs[(xs >= int(W * 0.28)) & (xs <= int(W * 0.68))]
        if len(c_band) > 0:
            c_max = float(np.percentile(dep[y, c_band], 88))
            x_lo = int(W * (0.37 if y < int(H * 0.19) else 0.29))
            x_hi = int(W * (0.61 if y < int(H * 0.19) else 0.66))
            row1[y] = fg_ok[y] & (xs_all >= x_lo) & (xs_all <= x_hi) & (dep[y] >= c_max - 48.0)

        for side_lo, side_hi, inner_lo, inner_hi, outer_cond in [
            (0, int(W * 0.45), int(W * 0.16), int(W * 0.42), lambda a: a < int(W * 0.16)),
            (int(W * 0.55), W, int(W * 0.56), int(W * 0.81), lambda a: a > int(W * 0.81)),
        ]:
            rem = xs[(xs >= side_lo) & (xs < side_hi) & (~row1[y, xs])]
            if len(rem) <= 5:
                continue
            mid_b = rem[(rem >= inner_lo) & (rem <= inner_hi)]
            far_b = rem[outer_cond(rem)]
            if len(mid_b) > 0 and len(far_b) > 0:
                thr = 0.5 * (float(np.percentile(dep[y, mid_b], 60)) + float(np.percentile(dep[y, far_b], 55)))
                row2[y] |= fg_ok[y] & (~row1[y]) & (xs_all >= side_lo) & (xs_all < side_hi) & (dep[y] >= thr)
            elif len(mid_b) > 0:
                row2[y] |= fg_ok[y] & (~row1[y]) & (xs_all >= inner_lo) & (xs_all <= inner_hi)

    num_l, lbls, stats, _ = cv2.connectedComponentsWithStats(row1.astype(np.uint8))
    if num_l > 1:
        row1 = (lbls == (1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))))
    row2 = row2 & (~row1)
    row3 = fg_ok & (~row1) & (~row2)

    save_rgba(os.path.join(out_dir, f"{prefix}_row1_lead.png"), rgb, np.minimum(alpha, soft_mask(row1, 3, 13, 1.4)))
    save_rgba(os.path.join(out_dir, f"{prefix}_row2_mid.png"),  rgb, np.minimum(alpha, soft_mask(row2, 3, 11, 1.8, dilate_px=4)))
    save_rgba(os.path.join(out_dir, f"{prefix}_row3_back.png"), rgb, np.minimum(alpha, soft_mask(row3, 3, 11, 1.8, dilate_px=4)))
    print(f"OK split_team {prefix}: 3 Z-rows saved to {out_dir}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p1 = sub.add_parser("scene")
    p1.add_argument("--in", dest="inp", required=True)
    p1.add_argument("--out-dir", required=True)
    p1.add_argument("--prefix", required=True)
    p1.add_argument("--cuts", default="34,90,185", help="Comma-separated uint8 depth thresholds")
    p2 = sub.add_parser("team")
    p2.add_argument("--in", dest="inp", required=True)
    p2.add_argument("--out-dir", required=True)
    p2.add_argument("--prefix", default="inv")
    args = ap.parse_args()
    if args.cmd == "scene":
        split_scene(args.inp, args.out_dir, args.prefix, args.cuts.split(","))
    else:
        split_team(args.inp, args.out_dir, args.prefix)
