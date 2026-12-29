#!/usr/bin/env python3
"""Generate rock-steady editorial print textures for 9:16 Vox / EarnEdits vertical reels.

Produces:
  - tex_paper_light.png       (1280x2160 warm archival cream/light gray paper fiber)
  - tex_paper_dark.png        (1280x2160 deep charcoal matte archival paper)
  - tex_paper_yellow.png      (1280x2160 vibrant editorial yellow #EFEA18 paper)
  - tex_halftone_oval.png     (1080x1920 45-deg print dot screen with radial center focus)
  - tex_halftone_dots_full.png(1080x1920 uniform 45-deg halftone dot pattern for text shadows)
  - tex_yellow_brush.png      (760x290 RGBA ragged organic dry-brush acrylic highlight)
  - tex_crt_aperture.png      (1080x1920 subtle RGB vertical aperture-grille / scanline overlay)
"""

from __future__ import annotations
import argparse
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw


def make_paper(
    path: Path,
    base_rgb: tuple[int, int, int],
    w: int = 1280,
    h: int = 2160,
    grain_amp: float = 8.0,
    vignette: float = 0.07,
    specks: int = 75,
    speck_alpha_max: int = 155,
    seed: int = 101,
) -> None:
    rng = np.random.default_rng(seed)
    base = np.ones((h, w, 3), dtype=np.float32) * np.array(base_rgb, dtype=np.float32)
    low = cv2.resize(rng.normal(0, 1, (h // 40, w // 40)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    mid = cv2.resize(rng.normal(0, 1, (h // 10, w // 10)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    hi = rng.normal(0, 1, (h, w)).astype(np.float32)
    base += (0.45 * low + 0.30 * mid + 0.25 * hi)[:, :, None] * grain_amp

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dist = np.hypot((xx - w / 2.0) / (w / 2.0), (yy - h / 2.0) / (h / 2.0))
    vig = 1.0 - vignette * np.clip(dist - 0.42, 0.0, 1.2)
    base *= vig[:, :, None]

    pil = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")
    dr = ImageDraw.Draw(pil, "RGBA")
    is_dark = sum(base_rgb) < 200
    for _ in range(specks):
        sx = int(rng.integers(0, w))
        sy = int(rng.integers(0, h))
        val = int(rng.integers(100, speck_alpha_max)) if is_dark else int(rng.integers(140, 185))
        al = int(rng.integers(55, 110)) if is_dark else int(rng.integers(65, 125))
        dr.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(val, val, val, al))
    pil.save(path, "PNG")


def make_halftone(path: Path, w: int = 1080, h: int = 1920, pitch: float = 10.5, radial_oval: bool = True) -> None:
    """Create 45-degree rotated print halftone screen (black dots on pure white for Multiply blend)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    ang = np.deg2rad(45.0)
    ca, sa = np.cos(ang), np.sin(ang)
    u = (xx * ca - yy * sa) / pitch
    v = (xx * sa + yy * ca) / pitch
    du = u - np.round(u)
    dv = v - np.round(v)
    r_dot = np.hypot(du, dv)

    if radial_oval:
        # Concentrated inside vertical center oval, softly fading toward frame corners
        nx = (xx - w * 0.5) / (w * 0.42)
        ny = (yy - h * 0.5) / (h * 0.38)
        rad = np.hypot(nx, ny)
        weight = np.clip(1.0 - np.clip((rad - 0.55) / 0.65, 0.0, 1.0), 0.12, 1.0)
        dot_radius = 0.25 * weight
        strength = 0.72 * weight
    else:
        dot_radius = np.full_like(r_dot, 0.30)
        strength = np.full_like(r_dot, 0.88)

    dot = np.clip((dot_radius - r_dot) / 0.08 + 0.5, 0.0, 1.0)
    val = np.clip(255.0 * (1.0 - dot * strength), 0, 255).astype(np.uint8)
    rgb = np.dstack([val, val, val])
    Image.fromarray(rgb, "RGB").save(path, "PNG")


def make_yellow_brush(path: Path, w: int = 760, h: int = 290, seed: int = 404) -> None:
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 4), dtype=np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for row_cy, row_h, x0_base, x1_base in [(96, 54, 48, 702), (186, 54, 72, 686)]:
        bristle = cv2.resize(rng.uniform(0.65, 1.0, (h // 3, 24)).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)
        edge_jit = cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 9) * 28.0
        inside_x = np.clip((xx - (x0_base + edge_jit)) / 14.0, 0, 1) * np.clip(((x1_base + edge_jit) - xx) / 14.0, 0, 1)
        inside_y = np.clip(1.0 - (np.abs(yy - row_cy) - row_h * 0.72) / 16.0, 0, 1)
        gaps = np.clip((cv2.GaussianBlur(rng.uniform(0, 1, (h, w)).astype(np.float32), (25, 3), 0) - 0.34) * 5.0, 0.35, 1.0)
        a_row = np.clip(inside_x * inside_y * bristle * gaps, 0, 1)
        arr[:, :, 0] = np.maximum(arr[:, :, 0], 236.0 * a_row)
        arr[:, :, 1] = np.maximum(arr[:, :, 1], 238.0 * a_row)
        arr[:, :, 2] = np.maximum(arr[:, :, 2], 42.0 * a_row)
        arr[:, :, 3] = np.maximum(arr[:, :, 3], 255.0 * a_row)
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA").save(path, "PNG")


def make_crt_aperture(path: Path, w: int = 1080, h: int = 1920) -> None:
    """Subtle RGB triad aperture grille + fine horizontal scanlines (for Multiply 18-35%)."""
    arr = np.full((h, w, 3), 245, dtype=np.uint8)
    # RGB phosphor triad columns (3px repeating)
    arr[:, 0::3, 1] = 212; arr[:, 0::3, 2] = 212
    arr[:, 1::3, 0] = 212; arr[:, 1::3, 2] = 212
    arr[:, 2::3, 0] = 212; arr[:, 2::3, 1] = 212
    # Fine horizontal scanlines every 4px
    arr[0::4, :, :] = (arr[0::4, :, :].astype(np.float32) * 0.84).astype(np.uint8)
    Image.fromarray(arr, "RGB").save(path, "PNG")


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate Vox/EarnEdits editorial print & CRT textures.")
    ap.add_argument("--out-dir", required=True, help="Output folder for generated PNG textures.")
    args = ap.parse_args()

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    make_paper(out / "tex_paper_light.png", (226, 226, 226), grain_amp=9.0, vignette=0.05, specks=100, seed=101)
    make_paper(out / "tex_paper_dark.png", (33, 33, 33), grain_amp=7.0, vignette=0.10, specks=60, speck_alpha_max=148, seed=202)
    make_paper(out / "tex_paper_yellow.png", (239, 234, 24), grain_amp=6.0, vignette=0.06, specks=55, seed=303)
    make_halftone(out / "tex_halftone_oval.png", radial_oval=True)
    make_halftone(out / "tex_halftone_dots_full.png", radial_oval=False)
    make_yellow_brush(out / "tex_yellow_brush.png")
    make_crt_aperture(out / "tex_crt_aperture.png")
    print(f"OK generated 7 editorial textures in {out}")


if __name__ == "__main__":
    main()
