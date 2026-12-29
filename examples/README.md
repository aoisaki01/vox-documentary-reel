# Example: Vox Documentary Reel (`Rev07` Headless AE 2024 Master)

![Showcase Grid](showcase_grid.jpg)

- **Rendered Master Video:** [`vox_r7_example.mp4`](vox_r7_example.mp4) (`17.11 MB`)
- **Headless AE 2024 Build Script:** [`Build_R7.jsx`](Build_R7.jsx)
- **Study Reference:** `https://www.instagram.com/reel/DhfXhSQuWc5/`

## Verified Decoded Specs (`audit_r7.json`)

| Metric | Measured Result |
|---|---|
| Resolution & Frame Rate | `1080x1920 @ 30/1 CFR` (`1292` frames, `43.0667s`) |
| Editorial Motion Cadence | `15 fps` master (`10 fps` on 19-card dossier collage) |
| Codec & File Size | H.264 NVENC (`yuv420p`) + AAC `48 kHz` stereo — **`17.11 MB`** |
| Audio Loudness | `mean_volume = -15.1 dB`, `max_volume = -1.7 dB`, `0` clipped samples |
| Keyframe Speed Graphs | `1,846` native Bezier keys, **`0` linear keys** (`totalErrors=0`) |
| Pixel Integrity | `dark_mismatch = 0`, `flat_mismatch = 0`, `frozen_runs = 0` |

## Techniques Demonstrated Across the 12 Scenes

1. **`S01` Skyline Dive & Impact Turbulence (`0:00–0:03.8`):** Cloud curtain pull-back, real Manhattan photographic plate, L→R airliner approach, large-wavelength `ADBE Turbulent Displace` shockwave (`Size 175 / Amount 24`), crimson impact flash, tight fireball, and feathered mid-tower smoke.
2. **`S02` Cloud Bridge (`0:03.8–0:05.0`):** Fast cool-to-warm cloud transition, glowing `9/11 ATTACK` title drop, and vertical WhipOut.
3. **`S03` Graphite Date (`0:05.0–0:08.0`):** Rock-steady light archival paper (zero jitter), letter-by-letter stamp, and dry yellow highlighter oval.
4. **`S04` 10fps Dossier Contact Sheet (`0:08.0–0:10.7`):** Center-out 19-card vertical Galway `ExpoOut` settle at `10 fps`, dry-brush yellow acrylic header, and `15 fps` WhipOut left.
5. **`S05` Esri Satellite Routes (`0:10.7–0:19.3`):** Real `3200x2400` Esri World Imagery mosaic, 4 Catmull-Rom flight arcs, white-bordered aerial PiP pop-ins, blazing explosions, and 14-waypoint smooth Bezier camera with radial peripheral vignette blur.
6. **`S06` Kinetic Counter & 1f Blue Strobe (`0:19.3–0:21.7`):** Decelerating `3000+` counter, exact `#140DFA` cobalt-blue flash, and split exit.
7. **`S07` Galway Slit-Mask Polarity Type (`0:21.7–0:24.3`):** Yellow ↔ dark paper polarity flips with pure-vertical bottom-to-top Galway `ExpoOut` reveals emerging from an invisible baseline slit, synchronized halftone-dot shadows, and a rough ink brush underline on `again.`.
8. **`S08` Hand Placement & Tip-Locked Marker (`0:24.3–0:27.8`):** B&W hand sweeping in a torn-paper portrait sticker followed by a selective-color yellow marker hand whose anchor is locked to the exact chisel tip painting the grease-pencil circle.
9. **`S09` Pre-Frame Decade Timeline (`0:26.9–0:30.7`):** Overlapping top pre-frame timeline whipping across `2001 → 2011` and settling dead-calm on `2011 / 2 May 2011` while peripheral lens blur softens `2010` and `2012`.
10. **`S10–S11` Tactical Sticker Orbit & Zero-Jump Portal Zoom (`0:30.5–0:35.5`):** 4 distinct white-outlined tactical silhouettes orbiting an aerial compound polaroid, followed by a coordinate-locked trapezoid portal zooming cleanly into a monochrome room reconstruction.
11. **`S12a–S12b` Live AE UI Demo → Monochrome CTA (`0:35.5–0:43.1`):** Dark fade-in, green card selection + drag ghost + drop zone, cascading pastel timeline bars + live playing precomp viewport + timecode, transitioning into a left-anchored monochrome blurred CTA with `CC Light Sweep` and staggered `GET THE LINK.`.
