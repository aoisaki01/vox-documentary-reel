#!/usr/bin/env python3
"""Fetch & grade real Esri World Imagery satellite mosaics and high-res aerial PiPs.

Subcommands:
  map  --bbox lon_min,lat_min,lon_max,lat_max --zoom 7 [--cities cities.json] [--city Name:lon:lat:major ...]
       --out-img map.png --out-coords coords.json [--width 3200 --height 2400]
  pip  --lon <lon> --lat <lat> [--zoom 16 --size 440 --grid 3] --out pip.png [--bw]
"""

from __future__ import annotations
import argparse
import io
import json
import math
import urllib.request
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

HEADERS = {"User-Agent": "DocumentaryMapBuilder/1.0 (editorial motion-graphics; contact: research@example.com)"}
ESRI_TILE = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"


def fetch_bytes(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def lonlat_to_tile_xy(lon: float, lat: float, z: int) -> tuple[float, float]:
    n = 2.0 ** z
    x = (lon + 180.0) / 360.0 * n
    lat_r = math.radians(lat)
    y = (1.0 - math.asinh(math.tan(lat_r)) / math.pi) / 2.0 * n
    return x, y


def load_font(bold: bool, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for fp in candidates:
        if Path(fp).exists():
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


def cmd_map(args: argparse.Namespace) -> None:
    lon_min, lat_min, lon_max, lat_max = [float(v.strip()) for v in args.bbox.split(",")]
    if getattr(args, "pad_frac", 0.0) > 0.0:
        dlon = (lon_max - lon_min) * args.pad_frac
        dlat = (lat_max - lat_min) * args.pad_frac
        lon_min -= dlon; lon_max += dlon
        lat_min -= dlat; lat_max += dlat
    z = args.zoom
    x_min, y_min = lonlat_to_tile_xy(lon_min, lat_max, z)
    x_max, y_max = lonlat_to_tile_xy(lon_max, lat_min, z)
    tx0, tx1 = int(math.floor(x_min)), int(math.ceil(x_max))
    ty0, ty1 = int(math.floor(y_min)), int(math.ceil(y_max))
    tw = 256
    mosaic = Image.new("RGB", ((tx1 - tx0 + 1) * tw, (ty1 - ty0 + 1) * tw), (28, 30, 32))

    ok = 0
    for ty in range(ty0, ty1 + 1):
        for tx in range(tx0, tx1 + 1):
            url = ESRI_TILE.format(z=z, y=ty, x=tx)
            try:
                tile = Image.open(io.BytesIO(fetch_bytes(url))).convert("RGB")
                mosaic.paste(tile, ((tx - tx0) * tw, (ty - ty0) * tw))
                ok += 1
            except Exception as e:
                print(f"  [warn] tile {z}/{ty}/{tx}: {e}")

    cx0, cy0 = (x_min - tx0) * tw, (y_min - ty0) * tw
    cx1, cy1 = (x_max - tx0) * tw, (y_max - ty0) * tw
    cropped = mosaic.crop((int(cx0), int(cy0), int(cx1), int(cy1)))
    cw, ch = cropped.size
    sat = cropped.resize((args.width, args.height), Image.Resampling.LANCZOS)

    # Dark moody Vox slate-charcoal monochrome relief grade
    arr = np.array(sat, dtype=np.float32)
    luma = 0.2126 * arr[:, :, 0] + 0.7152 * arr[:, :, 1] + 0.0722 * arr[:, :, 2]
    blue_excess = np.clip((arr[:, :, 2] - arr[:, :, 0]) / 45.0, 0.0, 1.0)
    gray = np.clip(luma * (0.72 - 0.30 * blue_excess) + 6.0, 0, 255)
    blur = cv2.GaussianBlur(gray, (0, 0), 9.0)
    gray = np.clip(gray + (gray - blur) * 0.55, 16, 178)
    gray = np.clip((gray - 20.0) * 0.76 + 24.0, 16, 152)
    rgb = np.stack([gray * 0.99, gray * 1.00, gray * 0.98], axis=-1).astype(np.uint8)
    map_img = Image.fromarray(rgb, "RGB")

    cities: list[dict] = []
    if args.cities:
        cities.extend(json.loads(Path(args.cities).read_text(encoding="utf-8")))
    for spec in args.city or []:
        parts = spec.split(":")
        cities.append({
            "name": parts[0],
            "lon": float(parts[1]),
            "lat": float(parts[2]),
            "major": (len(parts) > 3 and parts[3].lower() in ("1", "true", "major", "yes")),
            "label": (len(parts) <= 4 or parts[4].lower() not in ("0", "false", "no")),
        })

    def geo_to_px(lon: float, lat: float) -> list[int]:
        tx, ty = lonlat_to_tile_xy(lon, lat, z)
        px = ((tx - tx0) * tw - cx0) * (args.width / cw)
        py = ((ty - ty0) * tw - cy0) * (args.height / ch)
        return [int(round(px)), int(round(py))]

    dr = ImageDraw.Draw(map_img)
    f_major = load_font(True, 26)
    f_minor = load_font(False, 19)
    coords: dict[str, list[int]] = {}
    for item in cities:
        px, py = geo_to_px(float(item["lon"]), float(item["lat"]))
        coords[item["name"]] = [px, py]
        if (not getattr(args, "no_labels", False)) and item.get("label", True) and 10 < px < args.width - 80 and 10 < py < args.height - 30:
            major = bool(item.get("major", False))
            col = (228, 228, 224) if major else (162, 164, 166)
            fnt = f_major if major else f_minor
            if major:
                dr.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(245, 240, 220))
            dr.text((px + 9, py - 12), item["name"], fill=col, font=fnt, stroke_width=2, stroke_fill=(18, 18, 20))

    out_img = Path(args.out_img)
    out_img.parent.mkdir(parents=True, exist_ok=True)
    map_img.save(out_img, "PNG")
    if args.out_coords:
        out_c = Path(args.out_coords)
        out_c.parent.mkdir(parents=True, exist_ok=True)
        out_c.write_text(json.dumps(coords, indent=2), encoding="utf-8")
    print(f"OK map {out_img} ({args.width}x{args.height}, tiles={ok}, mean_luma={gray.mean():.1f}, pins={len(coords)})")


def cmd_pip(args: argparse.Namespace) -> None:
    tx_f, ty_f = lonlat_to_tile_xy(args.lon, args.lat, args.zoom)
    tx_c, ty_c = int(math.floor(tx_f)), int(math.floor(ty_f))
    half = args.grid // 2
    tw = 256
    canvas = Image.new("RGB", (args.grid * tw, args.grid * tw), (28, 30, 32))
    for dy in range(-half, half + 1):
        for dx in range(-half, half + 1):
            url = ESRI_TILE.format(z=args.zoom, y=ty_c + dy, x=tx_c + dx)
            tile = Image.open(io.BytesIO(fetch_bytes(url))).convert("RGB")
            canvas.paste(tile, ((dx + half) * tw, (dy + half) * tw))
    cx = int((tx_f - (tx_c - half)) * tw)
    cy = int((ty_f - (ty_c - half)) * tw)
    r = min(args.size // 2, cx, cy, canvas.width - cx, canvas.height - cy)
    crop = canvas.crop((cx - r, cy - r, cx + r, cy + r)).resize((args.size, args.size), Image.Resampling.LANCZOS)
    if args.bw:
        crop = crop.convert("L").convert("RGB")
    crop = ImageEnhance.Contrast(crop).enhance(1.16)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    crop.save(out, "PNG")
    print(f"OK pip {out} ({args.size}x{args.size}, z={args.zoom})")


def main() -> None:
    ap = argparse.ArgumentParser(description="Fetch real Esri World Imagery satellite maps & aerial PiPs.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_map = sub.add_parser("map", help="Stitch regional monochrome satellite map + coordinates JSON.")
    p_map.add_argument("--bbox", required=True, help="lon_min,lat_min,lon_max,lat_max")
    p_map.add_argument("--zoom", type=int, default=7)
    p_map.add_argument("--width", type=int, default=3200)
    p_map.add_argument("--height", type=int, default=2400)
    p_map.add_argument("--cities", help="Path to JSON list of {name, lon, lat, major?, label?}")
    p_map.add_argument("--city", action="append", help="Inline pin Name:lon:lat[:major][:label]")
    p_map.add_argument("--no-labels", action="store_true", help="Do not burn tiny Esri labels into PNG (render crisp 3D labels via map_world_pt instead!)")
    p_map.add_argument("--pad-frac", type=float, default=0.0, help="Expand bbox on all sides by fraction (e.g. 0.35 keeps pins centered in y=38..62% -> ZERO tilted top edge cut!)")
    p_map.add_argument("--out-img", required=True)
    p_map.add_argument("--out-coords", help="Output JSON mapping city names -> [px, py]")
    p_map.set_defaults(func=cmd_map)

    p_pip = sub.add_parser("pip", help="Fetch centered high-res aerial PiP inset.")
    p_pip.add_argument("--lon", type=float, required=True)
    p_pip.add_argument("--lat", type=float, required=True)
    p_pip.add_argument("--zoom", type=int, default=16)
    p_pip.add_argument("--size", type=int, default=440)
    p_pip.add_argument("--grid", type=int, default=3, help="Odd tile grid size (3 or 5)")
    p_pip.add_argument("--bw", action="store_true", help="Convert PiP to monochrome B&W")
    p_pip.add_argument("--out", required=True)
    p_pip.set_defaults(func=cmd_pip)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
