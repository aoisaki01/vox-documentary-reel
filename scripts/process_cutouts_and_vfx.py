#!/usr/bin/env python3
"""Deterministic plate processor for photorealistic VFX, cutouts, marker hands, and sticker grids.

Subcommands:
  chroma-key   --in raw.jpg --out out.png [--bw] [--trim]
  fire-black   --in raw.jpg --out out.png [--size 1024]
  smoke-white  --in raw.jpg --out out.png
  torn-cutout  --in raw.jpg --out out.png [--width 620 --height 740 --border 14]
  marker-hand  --in raw.jpg --out out.png --tip-json hand_tip.json
  sticker-grid --in grid2x2.jpg --out-dir out/ --prefix soldier [--height 320 --outline 6]
"""

from __future__ import annotations
import argparse
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageOps


def chroma_green_key(bgr: np.ndarray, spill_suppress: float = 1.0) -> np.ndarray:
    """Clean #00FF00 green-screen extraction with soft edge & green spill suppression -> RGBA uint8."""
    f = bgr.astype(np.float32)
    b, g, r = f[:, :, 0], f[:, :, 1], f[:, :, 2]
    max_rb = np.maximum(r, b)
    green_diff = g - max_rb
    alpha = 1.0 - np.clip((green_diff - 22.0) / 58.0, 0.0, 1.0)
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0.65)
    spill = np.maximum(0.0, g - max_rb) * spill_suppress
    g_clean = np.clip(g - spill * 0.92, 0, 255)
    return np.dstack([r, g_clean, b, alpha * 255.0]).astype(np.uint8)


def cmd_chroma_key(args: argparse.Namespace) -> None:
    bgr = cv2.imread(args.inp)
    if bgr is None:
        raise FileNotFoundError(args.inp)
    rgba = chroma_green_key(bgr, spill_suppress=1.0)
    if args.bw:
        gray = (0.299 * rgba[:, :, 0] + 0.587 * rgba[:, :, 1] + 0.114 * rgba[:, :, 2]).astype(np.uint8)
        rgba = np.dstack([gray, gray, gray, rgba[:, :, 3]])
    if args.trim:
        ys, xs = np.where(rgba[:, :, 3] > 20)
        if len(xs) > 0:
            rgba = rgba[max(0, ys.min() - 6):ys.max() + 6, max(0, xs.min() - 6):xs.max() + 6]
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(rgba, "RGBA").save(out, "PNG")
    print(f"OK chroma-key {out} ({rgba.shape[1]}x{rgba.shape[0]})")


def cmd_fire_black(args: argparse.Namespace) -> None:
    im = Image.open(args.inp).convert("RGB")
    if args.size > 0:
        im = im.resize((args.size, args.size), Image.Resampling.LANCZOS)
    arr = np.clip((np.array(im, dtype=np.float32) - 8.0) * 1.06, 0, 255).astype(np.uint8)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr, "RGB").save(out, "PNG")
    print(f"OK fire-black {out} ({arr.shape[1]}x{arr.shape[0]}, pure #000000 corners for Screen/Add)")


def cmd_smoke_white(args: argparse.Namespace) -> None:
    sa = np.array(Image.open(args.inp).convert("RGB"), dtype=np.float32)
    luma = 0.2126 * sa[:, :, 0] + 0.7152 * sa[:, :, 1] + 0.0722 * sa[:, :, 2]
    alpha = np.clip((244.0 - luma) / 145.0, 0.0, 1.0)
    smk_rgb = np.clip(sa * 0.85, 0, 215)
    rgba = np.dstack([smk_rgb, alpha * 255.0]).astype(np.uint8)
    ys, xs = np.where(rgba[:, :, 3] > 18)
    if len(xs) > 0:
        rgba = rgba[max(0, ys.min() - 10):ys.max() + 10, max(0, xs.min() - 10):xs.max() + 10]
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(rgba, "RGBA").save(out, "PNG")
    print(f"OK smoke-white {out} ({rgba.shape[1]}x{rgba.shape[0]} RGBA)")


def cmd_torn_cutout(args: argparse.Namespace) -> None:
    im = ImageOps.fit(Image.open(args.inp).convert("RGB"), (args.width, args.height), method=Image.Resampling.LANCZOS)
    bgr = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    mask = np.zeros(bgr.shape[:2], np.uint8)
    rect = (int(args.width * 0.04), int(args.height * 0.025), int(args.width * 0.92), int(args.height * 0.96))
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(bgr, mask, rect, bgd, fgd, 6, cv2.GC_INIT_WITH_RECT)
    fg = np.where((mask == 2) | (mask == 0), 0, 255).astype(np.uint8)
    nl, lbl, st, _ = cv2.connectedComponentsWithStats(fg)
    if nl > 1:
        best = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        fg = np.where(lbl == best, 255, 0).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8))

    k_sz = max(7, args.border * 2 + 1)
    dil = cv2.dilate(fg, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k_sz, k_sz)))
    noise = cv2.GaussianBlur(np.random.default_rng(19).normal(0, 1, fg.shape).astype(np.float32), (0, 0), 3.0)
    border = (dil.astype(np.float32) + noise * 52.0 > 120.0)

    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gray = np.clip((gray - 125.0) * 1.42 + 132.0, 10, 245)
    gray = np.clip(gray + np.random.default_rng(7).normal(0, 4.5, gray.shape), 10, 245).astype(np.uint8)

    out_arr = np.zeros((args.height, args.width, 4), dtype=np.uint8)
    out_arr[border] = (234, 232, 226, 255)
    fm = fg > 127
    out_arr[fm, 0] = gray[fm]; out_arr[fm, 1] = gray[fm]; out_arr[fm, 2] = gray[fm]; out_arr[fm, 3] = 255
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out_arr, "RGBA").save(out, "PNG")
    print(f"OK torn-cutout {out} ({args.width}x{args.height})")


def cmd_marker_hand(args: argparse.Namespace) -> None:
    bgr = cv2.imread(args.inp)
    if bgr is None:
        raise FileNotFoundError(args.inp)
    rgba = chroma_green_key(bgr, spill_suppress=1.0)
    r, g, b, a = [rgba[:, :, i].astype(np.float32) for i in range(4)]
    is_yellow = np.clip(((r + g) * 0.5 - b - 55.0) / 55.0, 0.0, 1.0)
    gr = 0.299 * r + 0.587 * g + 0.114 * b
    nr = gr * (1 - is_yellow) + np.clip(r * 1.06, 0, 255) * is_yellow
    ng = gr * (1 - is_yellow) + np.clip(g * 1.06, 0, 255) * is_yellow
    nb = gr * (1 - is_yellow) + np.clip(b * 0.35, 0, 90) * is_yellow
    out_arr = np.dstack([nr, ng, nb, a]).astype(np.uint8)

    ym = (is_yellow > 0.55) & (a > 180)
    ys, xs = np.where(ym)
    if len(xs) > 0:
        idx = int(np.argmin(xs + ys))
        tip_x, tip_y = int(xs[idx]), int(ys[idx])
    else:
        tip_x, tip_y = out_arr.shape[1] // 3, out_arr.shape[0] // 4

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out_arr, "RGBA").save(out, "PNG")
    meta = {"file": out.name, "width": int(out_arr.shape[1]), "height": int(out_arr.shape[0]), "tip_x": tip_x, "tip_y": tip_y}
    if args.tip_json:
        Path(args.tip_json).write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"OK marker-hand {out} | tip=({tip_x}, {tip_y})")


def cmd_sticker_grid(args: argparse.Namespace) -> None:
    arr = np.array(Image.open(args.inp).convert("L"))
    h, w = arr.shape
    quads = [arr[0:h // 2, 0:w // 2], arr[0:h // 2, w // 2:w], arr[h // 2:h, 0:w // 2], arr[h // 2:h, w // 2:w]]
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    saved = 0
    k_out = max(5, args.outline * 2 - 1)
    for qi, q in enumerate(quads, start=1):
        fg = (q < 160).astype(np.uint8) * 255
        ys, xs = np.where(fg > 0)
        if len(xs) < 100:
            continue
        pad = 22
        crop = fg[max(0, ys.min() - pad):min(fg.shape[0], ys.max() + pad),
                  max(0, xs.min() - pad):min(fg.shape[1], xs.max() + pad)]
        crop = cv2.copyMakeBorder(crop, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=0)
        scale = float(args.height) / crop.shape[0]
        nw, nh = max(1, int(crop.shape[1] * scale)), args.height
        crop = cv2.resize(crop, (nw, nh), interpolation=cv2.INTER_AREA)
        _, crop = cv2.threshold(crop, 120, 255, cv2.THRESH_BINARY)
        outline = cv2.dilate(crop, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k_out, k_out)))
        out_rgba = np.zeros((nh, nw, 4), dtype=np.uint8)
        om, fm = outline > 0, crop > 0
        out_rgba[om] = (232, 236, 232, 255)
        out_rgba[fm] = (22, 22, 24, 255)
        fringe = (np.roll(outline, -2, axis=1) > 0) & (~om) & (~fm)
        out_rgba[fringe] = (145, 225, 165, 145)
        dst = out_dir / f"{args.prefix}_{qi:02d}.png"
        Image.fromarray(out_rgba, "RGBA").save(dst, "PNG")
        saved += 1
    print(f"OK sticker-grid saved {saved} white-outlined cutouts in {out_dir}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Process chroma cutouts, VFX overlays, torn stickers, and marker hands.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("chroma-key")
    p1.add_argument("--in", dest="inp", required=True); p1.add_argument("--out", required=True)
    p1.add_argument("--bw", action="store_true"); p1.add_argument("--trim", action="store_true")
    p1.set_defaults(func=cmd_chroma_key)

    p2 = sub.add_parser("fire-black")
    p2.add_argument("--in", dest="inp", required=True); p2.add_argument("--out", required=True)
    p2.add_argument("--size", type=int, default=1024)
    p2.set_defaults(func=cmd_fire_black)

    p3 = sub.add_parser("smoke-white")
    p3.add_argument("--in", dest="inp", required=True); p3.add_argument("--out", required=True)
    p3.set_defaults(func=cmd_smoke_white)

    p4 = sub.add_parser("torn-cutout")
    p4.add_argument("--in", dest="inp", required=True); p4.add_argument("--out", required=True)
    p4.add_argument("--width", type=int, default=620); p4.add_argument("--height", type=int, default=740)
    p4.add_argument("--border", type=int, default=14)
    p4.set_defaults(func=cmd_torn_cutout)

    p5 = sub.add_parser("marker-hand")
    p5.add_argument("--in", dest="inp", required=True); p5.add_argument("--out", required=True)
    p5.add_argument("--tip-json", required=True)
    p5.set_defaults(func=cmd_marker_hand)

    p6 = sub.add_parser("sticker-grid")
    p6.add_argument("--in", dest="inp", required=True); p6.add_argument("--out-dir", required=True)
    p6.add_argument("--prefix", default="sticker"); p6.add_argument("--height", type=int, default=320)
    p6.add_argument("--outline", type=int, default=6)
    p6.set_defaults(func=cmd_sticker_grid)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
