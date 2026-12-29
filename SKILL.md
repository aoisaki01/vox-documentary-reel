---
name: vox-documentary-reel
description: >-
  Produce studio-grade 9:16 vertical Vox / EarnEdits documentary-collage reels
  end-to-end in headless Adobe After Effects 2024 (no GUI). Use when generating
  authentic archival, satellite, cutout, hand-marker, VFX, and paper/halftone
  assets, or when animating vertical documentary explainers, history/true-crime
  reels, tactile 10–15fps editorial collages, radial peripheral vignette blur,
  impact turbulence, Galway polarity typography, and smooth Easy Ease In/Out
  After Effects builds (<20 MB NVENC master).
---

# Vox Documentary Reel (Headless AE 2024 Production System)

Build complete, studio-grade `1080x1920 @ 30fps CFR` vertical documentary-collage reels (`< 20 MB`) end-to-end without opening the After Effects GUI. Distilled from forensic pixel audits of 6 EarnEdits/Vox vertical reels (`DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`) and 7 real headless AE 2024 build iterations (`rev01`–`rev07`).

## Disclosed References & Production Scripts

Load only the reference required by your active phase:
- **Asset generation, real archival/satellite stitching, VFX keying, cutouts & marker tip calibration** → [Asset Generation Bible](./references/asset-generation-bible.md)
- **6-video animation catalog, 100% Easy Ease speed graphs, 15fps/10fps cadence, radial vignette blur, Galway S07 type, impact turbulence, lighting & SFX** → [Animation & Motion Bible](./references/animation-motion-bible.md)
- **AE 2024 headless CLI flags, `setParentWithJump` math, property-index traps, pure-ASCII ES3 & NVENC rules** → [AE 2024 Headless Guardrails](./references/ae-headless-guardrails.md)

Reusable scripts inside `./scripts/`:
- `scripts/generate_editorial_textures.py` — steady paper fibers (light/dark/yellow), 45° halftone dot screens, dry-brush acrylic strokes, CRT aperture grille
- `scripts/fetch_esri_satellite_map.py` — stitches real Esri World Imagery satellite mosaics for any lon/lat bbox + labeled city coordinates JSON + aerial PiP crops
- `scripts/process_cutouts_and_vfx.py` — studio green-screen chroma key + despill, black-bg fireball clean, white-bg volumetric smoke RGBA, torn-paper B&W cutouts, 2x2 white-outlined sticker slicer, yellow marker tip-anchor JSON detector
- `scripts/ae_motion_lib.jsxinc` — drop-in pure-ASCII ES3 ExtendScript motion engine (`smoothKeys` 0-linear, `setGalwayExpoOut`, `addOvalMask`, `addPeripheralVignetteBlur`, `addImpactTurbulence`, `galwayWord`, steady `paper()`, zero-bleed `direct()`, `addPosterize`)
- `scripts/audit_vertical_reel.py` — full `1080x1920` decoded pixel audit (`ffprobe`, `volumedetect`, dark/flat/frozen check, 6 vertical QA sheets + 8-frame motion strips)

---

## Six-Phase Workflow

### Phase 1 — Script, Beat Map & Audio Lock
1. Lock the narration WAV (`48 kHz` stereo) and extract word-level timestamps with Whisper (`whisper_words.json`).
2. Partition the reel into `8–16` high-contrast visual scenes (`1.5–6.0s` each; zero static hold `> 5s`). Assign each beat a distinct visual archetype from the 16-scene catalog in [Animation & Motion Bible](./references/animation-motion-bible.md) so consecutive scenes alternate surface polarity (dark moody photo ↔ light archival paper ↔ saturated yellow/crimson ↔ dark satellite map).
3. Mix sub-bass-anchored documentary BGM (`75–92%` energy `< 200 Hz`, ducked `~6–10 dB` under narration) + anticipatory foley whooshes (`-100ms` to `-140ms` pre-cut lead), camera shutters, marker/pencil strokes, and sub-hits. Lock export master `<= -1.0 dB` true peak.
- **Done when:** Scene beat table (`start_frame`, `end_frame`, surface polarity, visual archetype, required assets, SFX timestamps) covers `100%` of total frames with zero gaps.

### Phase 2 — 4-Path Authentic Asset Production
Generate every visual plate using the strict 4-path hierarchy in [Asset Generation Bible](./references/asset-generation-bible.md):
1. **Textures first:** Run `python scripts/generate_editorial_textures.py --out-dir <assets_dir>` to produce steady paper fibers, 45° halftone screens, dry-brush highlights, and CRT grille.
2. **Real-world geography & archival photos:** Use `python scripts/fetch_esri_satellite_map.py` for satellite maps and aerial PiP crops (zero cartoon vector maps), plus public-domain archival photography where real events/people are shown.
3. **Photorealistic VFX, hands & sticker cutouts:** Generate isolated VFX/hands/silhouettes on pure `#00FF00` chroma green (airliners, hands, characters), pure `#000000` black (fireballs, backlit clouds), or pure `#FFFFFF` white (volumetric dark smoke, tactical silhouette grids), then process cleanly with `python scripts/process_cutouts_and_vfx.py`. Always read generated `hand_tip.json` for exact chisel-tip anchor coordinates.
4. **Visual asset gate:** Inspect every generated hero plate, cutout, map, and PiP via `read_file` before writing JSX. Reject cartoon vectors, visible green fringes, straight crop edges, or wrong aspect ratios.
- **Done when:** Every asset in the beat table exists on disk and passed visual inspection via `read_file`.

### Phase 3 — Headless AE 2024 Script Authoring & Compilation
1. Author `Build_Master.jsx` in BOM-less pure-ASCII ES3 (`charCodeAt <= 127`) incorporating `scripts/ae_motion_lib.jsxinc` and all rules in [AE 2024 Headless Guardrails](./references/ae-headless-guardrails.md).
2. Enforce the **Five Mandatory Craft Laws**:
   - **Zero-Jitter Paper & Zero-Flicker Grain:** Never attach `random()` jitter expressions to paper backgrounds and omit per-frame `ADBE Noise2` flicker; rely on steady fiber textures + 45° halftone + gentle slow drift.
   - **100% Smooth Easy Ease Speed Graphs:** Route every non-HOLD keyframe through `smoothKeys()` / `setGalwayExpoOut()` (`68–92%` Easy Ease In/Out on stops, `52%` continuous flow on pass-throughs, **`linear_keys = 0`**).
   - **Cohesive `10–15 fps` Editorial Cadence:** Keep `Main` comp at `30.0 fps CFR` for exact audio sync while applying `ADBE Posterize Time` (`15 fps` master editorial cadence; `10 fps` tactile collage boards) *after* precomps render smooth `172°` shutter motion blur.
   - **Radial Peripheral Lens Blur Vignette:** Stack `Global_Peripheral_Lens_Blur` (`Gaussian Blur 15–24px`, inverted 4-point Bezier oval mask, feather `[245, 290]`) + `Global_Optical_Vignette` (`Exposure -0.30..-0.55 EV`) over documentary scenes (`S01..S11`) so the focal center stays tack-sharp while perimeter margins melt smoothly.
   - **Galway Kinetic Polarity Typography & Structural Impact Turbulence:** Animate full-screen polarity words with pure bottom-to-top vertical `ExpoOut` (`12/92`) emerging from an invisible baseline slit matte + halftone shadow; drive impact shockwaves with large-wavelength `ADBE Turbulent Displace` (`Size 145–175`, `Amount 18–24`, `Complexity 1.4–1.5`, never small wavy noodles).
3. Validate pure ASCII + `new Function(src)` in Node, then compile headlessly via `AfterFX.com -noui -m -s "$.evalFile('<posix_path>');"`.
- **Done when:** Build log prints `linear_keys=0` and `DONE totalErrors=0`, and `.aep` is saved cleanly.

### Phase 4 — Pre-Render 2-Frame Visual QA Loop
1. Render key hero, impact, typography, map, and transition frames via `ae_render_stills` (**maximum 2 frames per sequential call**, never parallel).
2. Inspect every rendered PNG via `read_file` (comparing side-by-side against reference frames if remaking).
3. Patch any framing, blur intensity, turbulence wavelength, cutout edge, or timing mismatch in JSX, recompile (`~25s`), and re-verify changed frames before committing to a full render.
- **Done when:** All inspected stills pass with zero clipping, zero text overlap, natural shockwave/blur optics, and accurate timing.

### Phase 5 — Full MFR Render, GPU NVENC (`< 20 MB`) & Cleanup
1. Render `Main` headlessly via `aerender.exe -project <aep> -comp Main -s 0 -e <N-1> -RStemplate "Best Settings" -OMtemplate "High Quality" -mfr ON 100 -sound OFF -close DO_NOT_SAVE_CHANGES -v ERRORS_AND_PROGRESS -output G:\ae_turbo_tmp\<name>_raw.mov` (never pass `-mem_usage` with `-mfr ON`).
2. Encode directly to `< 20 MB` MP4 with GPU `h264_nvenc` + broadcast peak limiter (`alimiter=limit=0.80:level=disabled:attack=0.1:release=50` so `max_volume <= -1.0 dB`).
3. Immediately delete the intermediate ProRes `.mov` once NVENC succeeds.
- **Done when:** Final MP4 is `< 20 MB`, exact `1080x1920 @ 30/1 CFR`, exact frame count, `max_volume <= -1.0 dB`, and temp `.mov` is deleted.

### Phase 6 — Decoded Video Audit & Delivery
1. Run `python scripts/audit_vertical_reel.py` on the final MP4 to generate decoded contact sheets, 8-frame transition/motion strips, `ffprobe`, `volumedetect`, and per-frame luma/frozen-run JSON audit.
2. Visually inspect **every generated contact sheet and motion strip** via `read_file`.
3. Deliver clickable `file:///` links to the master MP4, editable `.aep`, build script, audit JSON, and QA sheets (plus reference attribution when applicable).

---

## 10-Point Release Gate

Every release must verify all 10 criteria from decoded files (never assume from JSX):
1. `totalErrors=0` and `linear_keys=0` logged in build log.
2. Exact `1080x1920 @ 30/1 CFR`, exact frame count, `< 20 MB` file size.
3. Audio `mean_volume` between `-17` and `-14 dB`, `max_volume <= -1.0 dB`, `clipped_0db = 0`.
4. Zero dizzy paper jitter (`random()` absent on paper layers) and zero per-frame flickering grain (`ADBE Noise2` absent).
5. Smooth `15 fps` master cadence (`10 fps` on collage grids) with zero unintended frozen runs (`frozen_runs = []`).
6. Sharp center + creamy radial peripheral lens blur vignette verified visually across documentary scenes.
7. Zero edge bleed on directional blur transitions (`ADBE Tile` stacked above every `ADBE Motion Blur` / `ADBE Turbulent Displace`).
8. Zero cut-off titles, PiP cards, or overlapping words; marker tips locked onto ink paths; seamless zero-jump portal coordinates.
9. Impact turbulence uses large cinematic wavelength (`Size >= 140`, `Amount <= 26`) with clean decay.
10. Intermediate ProRes `.mov` deleted and all decoded QA sheets visually inspected via `read_file`.
