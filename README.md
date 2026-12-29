# Vox Documentary Reel (`vox-documentary-reel`)

Agent skill for producing studio-grade **`9:16` (`1080x1920`) Vox / EarnEdits vertical documentary-collage reels** end-to-end in **headless Adobe After Effects 2024** (no GUI) — covering authentic 4-path asset generation, Esri satellite map stitching, chroma/cutout/marker-tip extraction, `10–15 fps` editorial collage animation, radial peripheral vignette blur, structural impact turbulence, Galway slit-mask kinetic typography, 100% Easy Ease In/Out speed graphs, and fast MFR + GPU NVENC mastering (`< 20 MB`).

Distilled from forensic pixel audits of 6 vertical documentary reels and 7 real headless After Effects 2024 build iterations (`rev01`–`rev07`).

![Vox Documentary Reel R7 Showcase](examples/showcase_grid.jpg)

## Example Output Video

- **Watch / Download Full Master (`1080x1920 @ 30fps CFR`, `43.07s`, `17.11 MB`):** [`examples/vox_r7_example.mp4`](examples/vox_r7_example.mp4)
- **Complete Reproducible AE 2024 Headless Build Script (`0` errors, `1846` smooth Bezier keys, `0` linear keys):** [`examples/Build_R7.jsx`](examples/Build_R7.jsx)
- **Full Example Breakdown & Metrics:** [`examples/README.md`](examples/README.md)

## What This Skill Teaches the Agent

1. **4-Path Authentic Asset Generation (Zero Cartoon Vectors):**
   - **Real Esri World Imagery Satellite Maps & Aerial PiPs** (`scripts/fetch_esri_satellite_map.py`) — stitches real satellite tiles for any `(lon, lat)` bounding box with monochrome slate grading, crisp labels, and exact pixel `coords.json`.
   - **Photorealistic Cutouts, VFX & Tip-Locked Marker Hands** (`scripts/process_cutouts_and_vfx.py`) — green-screen keying + despill, black-background fireball cleanup, white-background volumetric smoke RGBA, torn-paper B&W stickers, 2×2 white-outlined character sticker slicing, and automatic yellow chisel-tip anchor detection (`hand_tip.json`).
   - **Rock-Steady Editorial Textures** (`scripts/generate_editorial_textures.py`) — light/dark/yellow paper fibers, 45° halftone dot screens, ragged dry-brush highlights, and CRT aperture grille.
   - **Native AE Vector & UI Elements** — sharp shapes, Catmull-Rom glowing routes, Trim Paths underlines, and live precomp-embedded UI mockups.
2. **Cinema-Grade Headless AE 2024 Motion Engine (`scripts/ae_motion_lib.jsxinc`):**
   - **100% Smooth Easy Ease In/Out (`linear_keys = 0`):** `68–92%` Easy Ease on stops, `52%` velocity-continuous flow on pass-throughs, plus Galway `ExpoOut` (`12%` out / `92%` in).
   - **Zero-Jitter Paper & Zero-Flicker Grain:** Steady slow-drifting archival substrates without dizzy `random()` boil or per-frame `ADBE Noise2` flicker.
   - **Cohesive `15 fps` Cadence (`10 fps` Collage) Inside `30 fps CFR`:** Smooth `172°` shutter motion blur rendered inside precomps before posterizing, with captions on exact spoken beats.
   - **Radial Peripheral Lens Blur Vignette:** Inverted 4-point Bezier oval masks (`Gaussian Blur 15–24px` + optical exposure falloff) keeping the focal center tack-sharp while perimeter corners melt into shallow-DOF bokeh.
   - **Structural Impact Turbulence & Galway Slit-Mask Polarity Type:** Large-wavelength `ADBE Turbulent Displace` (`Size 145–175`, `Amount 18–24`) for organic impact buckling, plus pure bottom-to-top vertical slit-masked serif words with halftone shadows and rough ink brush underlines.
   - **16 Verified Scene Archetypes** distilled across 6 studied vertical documentary reels.

## Install

Requires **Python 3.10+**, **FFmpeg/FFprobe** on `PATH`, and **Adobe After Effects 2024** (`AfterFX.com` & `aerender.exe`) for headless `.aep` compilation and rendering.

On Windows (PowerShell):

```powershell
$skill = Join-Path $HOME ".gemini/config/skills/vox-documentary-reel"
git clone https://github.com/aoisaki01/vox-documentary-reel.git $skill
python -m pip install -r "$skill/scripts/requirements.txt"
```

> For Codex or Claude Code, clone into `$HOME/.codex/skills/vox-documentary-reel` or `$HOME/.claude/skills/vox-documentary-reel`.

## Quick Usage

### 1. Generate Editorial Print & CRT Textures
```powershell
python "$skill/scripts/generate_editorial_textures.py" --out-dir ./assets
```

### 2. Stitch a Real Esri Satellite Map & Aerial PiP
```powershell
python "$skill/scripts/fetch_esri_satellite_map.py" map `
  --bbox -81.2,36.6,-69.5,43.3 --zoom 7 `
  --city "New York:-74.0060:40.7128:major" `
  --city "Washington:-77.0369:38.9072:major" `
  --out-img ./assets/map_satellite.png --out-coords ./assets/map_coords.json

python "$skill/scripts/fetch_esri_satellite_map.py" pip `
  --lon -77.0563 --lat 38.8719 --zoom 16 --size 440 --out ./assets/pip_site.png
```

### 3. Process Photorealistic Cutouts, VFX & Marker Hands
```powershell
python "$skill/scripts/process_cutouts_and_vfx.py" chroma-key   --in raw_plane.jpg   --out assets/plane.png --trim
python "$skill/scripts/process_cutouts_and_vfx.py" fire-black   --in raw_fire.jpg    --out assets/fireball.png --size 1024
python "$skill/scripts/process_cutouts_and_vfx.py" smoke-white  --in raw_smoke.jpg   --out assets/smoke.png
python "$skill/scripts/process_cutouts_and_vfx.py" torn-cutout  --in portrait.jpg    --out assets/portrait_sticker.png
python "$skill/scripts/process_cutouts_and_vfx.py" marker-hand  --in raw_hand.jpg    --out assets/hand_marker.png --tip-json assets/hand_tip.json
python "$skill/scripts/process_cutouts_and_vfx.py" sticker-grid --in poses_2x2.jpg   --out-dir assets --prefix operator
```

### 4. Compile & Render Headlessly (After Effects 2024 + NVENC `< 20 MB`)
```powershell
& 'C:\Program Files\Adobe\Adobe After Effects 2024\Support Files\AfterFX.com' `
  -noui -m -s "$.evalFile('C:/path/to/Build_Master.jsx');"

& 'C:\Program Files\Adobe\Adobe After Effects 2024\Support Files\aerender.exe' `
  -project ./Master.aep -comp Main -s 0 -e 1291 `
  -RStemplate "Best Settings" -OMtemplate "High Quality" `
  -mfr ON 100 -sound OFF -close DO_NOT_SAVE_CHANGES -output G:\ae_turbo_tmp\raw.mov

ffmpeg -y -i G:\ae_turbo_tmp\raw.mov -c:v h264_nvenc -preset p6 -rc vbr -b:v 2950k -maxrate 4600k -bufsize 9200k `
  -pix_fmt yuv420p -af "alimiter=limit=0.80:level=disabled:attack=0.1:release=50" `
  -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart ./Master.mp4
```

### 5. Audit Decoded Video (`ffprobe`, Loudness, Contact Sheets & Motion Strips)
```powershell
python "$skill/scripts/audit_vertical_reel.py" --ref ref.mp4 --ours Master.mp4 --out ./qa --prefix r1
```

## Skill Layout

- [`SKILL.md`](SKILL.md) — 6-phase agent workflow & 10-point release gate
- [`references/asset-generation-bible.md`](references/asset-generation-bible.md) — 4-path asset hierarchy, ImageGen prompt contracts, extraction rules, Windows font stack
- [`references/animation-motion-bible.md`](references/animation-motion-bible.md) — speed-graph recipes, 15fps/10fps cadence, radial vignette blur, Galway polarity type, impact turbulence, 16 scene archetypes, and sound design
- [`references/ae-headless-guardrails.md`](references/ae-headless-guardrails.md) — AE 2024 headless flags, `setParentWithJump` coordinate math, property-index traps, and safe effects allowlist
- [`scripts/`](scripts/) — reusable Python asset/QA CLIs and pure-ASCII ES3 ExtendScript motion library (`ae_motion_lib.jsxinc`)
- [`examples/`](examples/) — full rendered R7 showcase video (`vox_r7_example.mp4`), showcase grid, and complete `Build_R7.jsx` blueprint
