---
name: vox-documentary-reel
description: >-
  Produce studio-grade 9:16 vertical Vox / EarnEdits documentary-collage reels
  end-to-end in headless Adobe After Effects 2024 (no GUI), including
  Block Hammer ID expressive Indonesian/English voice-over generation
  (ElevenLabs v3/v2 & Gemini 3.8 Flash TTS Puck/Charon + Whisper word sync),
  authentic 4-path archival/satellite/cutout/VFX assets, 28 diverse scene
  archetypes, 12 transition mechanics, 5 cadence flavors (10–20fps/30fps),
  radial peripheral vignette blur, impact turbulence, Galway polarity type,
  and 100% Easy Ease In/Out After Effects builds (<20 MB NVENC master).
---

# Vox Documentary Reel (v3.0 — True Multi-Layer 3D Diorama Engine + 7-Reel Visual Universe + Block Hammer ID Voice Engine)

Build complete, studio-grade `1080x1920 @ 30fps CFR` vertical documentary-collage reels (`< 20 MB`) end-to-end without opening the After Effects GUI. Distilled from forensic pixel & audio-stem audits of **7 EarnEdits / Vox vertical reels** (`DffBJweOo9e`, `DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`), **7 headless AE 2024 build iterations**, our **R6 GPU Multi-Layer 3D Diorama pipeline**, and **25+ Block Hammer ID voice-over productions**.

## Disclosed References & Production Scripts

Load only the reference required by your active phase:
- **Voice-over generation (ElevenLabs v3/v2 + Gemini Flash TTS Puck/Charon), Whisper auto-trim & broadcast audio stem mixing** → [Voice Production Bible](./references/voice-production-bible.md)
- **28 scene archetypes across 5 visual worlds, 12 transition mechanics, 5 cadence flavors & 6 sampled color palettes (Anti-Repetition Contract)** → [Scene Variation Cookbook](./references/scene-variation-cookbook.md)
- **4-path authentic asset generation, Esri satellite stitching, VFX keying, cutouts & marker tip calibration** → [Asset Generation Bible](./references/asset-generation-bible.md)
- **Speed-graph physics (`linear_keys = 0`), radial vignette blur, structural impact turbulence & Galway polarity typography** → [Animation & Motion Bible](./references/animation-motion-bible.md)
- **AE 2024 headless CLI flags, `setParentWithJump` math, property-index traps, pure-ASCII ES3 & NVENC rules** → [AE 2024 Headless Guardrails](./references/ae-headless-guardrails.md)

Reusable scripts inside `./scripts/`:
- `scripts/generate_vox_voice.py` — 4-engine Block Hammer ID × Vox voiceover generator (`elevenlabs-v3`, `elevenlabs-v2`, `gemini-puck`, `gemini-charon`), Pass-1 raw Whisper prefix-leak/tail-click auto-trimmer, `-16 LUFS` broadcast mastering (`alimiter <= -1.0 dB`), `48 kHz` WAV/MP3 + `whisper_words.json`
- `scripts/generate_editorial_textures.py` — 12 steady substrates: light/dark/yellow paper, 45° halftones, dry brush, CRT aperture grille, `6px` radial dot-matrix, royal-blue/dark blueprint grids, ribbed woven denim, emerald baize
- `scripts/fetch_esri_satellite_map.py` — stitches real Esri World Imagery satellite mosaics for any lon/lat bbox + labeled city `coords.json` + aerial PiP crops
- `scripts/process_cutouts_and_vfx.py` — green-screen chroma key + despill, black-bg fireball clean, white-bg smoke RGBA, torn-paper B&W stickers, 2×2 white-outlined sticker slicer, yellow marker tip-anchor JSON detector
- `scripts/split_diorama_layers.py` — v3.0 `Depth-Anything-V2` multi-plane RGBA 3D diorama splitter + halo-free Navier-Stokes BG inpainter + row-relative 3-tier team depth splitter (ensures BG, midground, hero, and foreground are separate 3D Z-planes entering 1-by-1!)
- `scripts/ae_motion_lib.jsxinc` — pure-ASCII ES3 ExtendScript v2.1 2D + **True 3D Camera** motion engine (`smoothKeys` 0-linear, `setGalwayExpoOut`, `addPeripheralVignetteBlur`, `addImpactTurbulence`, `addGalwayPolarityWord`, `screenSpacePortal`, 12 v2 variation helpers, plus **6-DOF 3D Camera Suite**: `make3DCamRig`, `set3D`, `camOrbit3D`, `camHandheld3D`, `add3DCardFlip`, `camRackFocus3D`)
- `scripts/audit_vertical_reel.py` — full `1080x1920` decoded pixel audit (`ffprobe`, `volumedetect`, dark/flat/frozen check, 6 vertical QA sheets + 8-frame motion strips)

---

## Six-Phase Workflow

### Phase 1 — Voice-Over Generation, Beat Map & Audio Lock
1. Read [Voice Production Bible](./references/voice-production-bible.md) and generate narration via `python scripts/generate_vox_voice.py --engine <elevenlabs-v3|elevenlabs-v2|gemini-puck|gemini-charon> --text-file script.txt --out-dir ./audio`.
   - Use **`elevenlabs-v3`** (`Liam`, `stability=0.0`, tags `[serious]`/`[whispers]`/`[excited]`/`[laughs]`) for maximum cinematic drama, **`elevenlabs-v2`** for punchy Block Hammer classic delivery, or **`gemini-puck` / `gemini-charon`** for zero-ElevenLabs-quota daily/investigative runs.
   - Always listen to `audio/voiceover.mp3` via `read_file` to verify zero prompt leaks or tail clicks before editing!
2. Read [Scene Variation Cookbook](./references/scene-variation-cookbook.md) and partition the reel into `10–14` high-contrast beats (`1.5–5.5s` each; zero static hold `> 5s`). Enforce the **Scene Diversity Contract**: pick from **at least 3–4 distinct Visual Worlds**, alternate surface polarity on **`>= 70%` of cuts**, and rotate **at least 3–4 distinct Transition Mechanics** (never WhipOut every cut!).
3. Mix sub-bass-anchored documentary BGM (`75–93%` energy `< 200 Hz`, ducked `4–10 dB` under narration) + anticipatory foley whooshes (`-100ms` to `-140ms` pre-cut lead), soft camera shutters, marker strokes, and sub-hits. Lock export master `<= -1.0 dB` true peak.
- **Done when:** `voiceover.wav`, `whisper_words.json`, and a diverse beat table covering `100%` of frames are locked and audibly verified.

### Phase 2 — 4-Path Authentic Asset Production
Generate every visual plate using the strict 4-path hierarchy in [Asset Generation Bible](./references/asset-generation-bible.md):
1. **Textures first:** Run `python scripts/generate_editorial_textures.py --out-dir <assets_dir>` to generate all 12 rock-steady substrates (paper, halftones, 6px dot-matrix, blueprint/dark grids, woven denim, emerald baize, CRT grille).
2. **Real-world geography & archival photos:** Use `python scripts/fetch_esri_satellite_map.py` for satellite maps and aerial PiP crops (zero cartoon vector maps), plus public-domain archival photography where real events/people are shown.
3. **Photorealistic VFX, multi-plane cutouts & UI plates:** Generate isolated plates on pure `#00FF00` chroma green (vehicles, hands, 3-depth-plane characters, foreground crowd occlusion silhouettes), pure `#000000` black (fireballs, backlit clouds), or pure `#FFFFFF` white (volumetric dark smoke, 2×2 tactical stickers), and render Retina `2x` UI/newspaper/cipher plates via Playwright. Always inspect `hand_tip.json` for marker tip anchors.
4. **Visual asset gate:** Inspect every generated hero plate, cutout, map, and PiP via `read_file` before writing JSX. Reject cartoon vectors, visible green fringes, straight crop edges, or wrong aspect ratios.
- **Done when:** Every asset in the beat table exists on disk and passed visual inspection via `read_file`.

### Phase 3 — Headless AE 2024 Script Authoring & Compilation
1. Author `Build_Master.jsx` in BOM-less pure-ASCII ES3 (`charCodeAt <= 127`) incorporating `scripts/ae_motion_lib.jsxinc` and all rules in [AE 2024 Headless Guardrails](./references/ae-headless-guardrails.md).
2. Enforce the **Five Mandatory Craft Laws**:
   - **Zero-Jitter Paper & Zero-Flicker Grain:** Never attach `random()` jitter expressions to paper backgrounds and omit per-frame `ADBE Noise2` flicker; rely on steady fiber textures + 45° halftone or `6px` dot-matrix + gentle slow drift.
   - **100% Smooth Easy Ease Speed Graphs:** Route every non-HOLD keyframe through `smoothKeys()` / `setGalwayExpoOut()` (`68–92%` Easy Ease on stops, `52%` continuous flow on pass-throughs, **`linear_keys = 0`**).
   - **Genre-Matched Editorial Cadence Inside `30 fps CFR`:** Apply `ADBE Posterize Time` (`15 fps` archival default, `18 fps` true-crime noir, `10–12 fps` collage/chalkboard, or native `30 fps` high-velocity UI whips) *after* precomps render smooth `172°` shutter motion blur.
   - **Radial Peripheral Lens Blur Vignette:** Stack `Global_Peripheral_Lens_Blur` (`Gaussian Blur 15–24px`, inverted 4-point Bezier oval mask, feather `[245, 290]`) + `Global_Optical_Vignette` (`Exposure -0.28..-0.55 EV`) over documentary scenes so the focal center stays tack-sharp while perimeter margins melt smoothly.
   - **True Multi-Layer 3D Dioramas & 1-by-1 Staggered Transitions (`>= 60%` of scenes):** NEVER glue BG and hero objects onto one flat image and NEVER use generic radial zoom-blur cuts! Separate scenes into **3–5 independent RGBA Z-planes** (`split_diorama_layers.py` or `#00FF00` cutouts) that enter **1-by-1 staggered (`4–6f` apart)** over **12–20f dual-scene blend overlaps** with real per-layer Camera Depth-of-Field. Include 90° Floor-to-Wall 3D camera pitch-ups, continuous 3D pull-backs out of chalkboards/CRTs past volumetric pendant lamps, fixed-3D-world scattered serif fly-backs, and 3-row separated team crane pull-backs. Always match `DffBJweOo9e` typography (`PragmaticaBlackObl`, `NeueHaasGrotDisp-95Black` ribbon-stretch pills, `FRAHV.TTF` flat textured pops, `COOPBL.TTF` retro card, `timesi.ttf` 3D space serif, blinking-cursor typing pill) and replace any reference-specific landmarks (like the Moon) with original topic-native 3D centerpieces!
   - **Crafted Typography & Impact Optics:** Rotate Galway slit-mask vertical polarity type, downward-only `+Y` halftone cast plumes, dual-layer ghost-to-black wipes, `MULTIPLY` document highlighters, and large-wavelength structural impact turbulence (`Size 145–175`, `Amount 18–24`).
3. Validate pure ASCII + `new Function(src)` in Node, then compile headlessly via `AfterFX.com -noui -m -s "$.evalFile('<posix_path>');"`.
- **Done when:** Build log prints `linear_keys=0` and `DONE totalErrors=0`, and `.aep` is saved cleanly.

### Phase 4 — Pre-Render 2-Frame Visual QA Loop
1. Render key hero, transition, typography, map, and impact frames via `ae_render_stills` (**maximum 2 frames per sequential call**, never parallel).
2. Inspect every rendered PNG via `read_file`.
3. Patch any framing, blur intensity, turbulence wavelength, cutout edge, or timing mismatch in JSX, recompile (`~25s`), and re-verify changed frames before committing to a full render.
- **Done when:** All inspected stills pass with zero clipping, zero text overlap, natural optics, and accurate timing.

### Phase 5 — Full MFR Render, GPU NVENC (`< 20 MB`) & Cleanup
1. Render `Main` headlessly via `aerender.exe -project <aep> -comp Main -s 0 -e <N-1> -RStemplate "Best Settings" -OMtemplate "High Quality" -mfr ON 100 -sound OFF -close DO_NOT_SAVE_CHANGES -v ERRORS_AND_PROGRESS -output G:\ae_turbo_tmp\<name>_raw.mov` (never pass `-mem_usage` with `-mfr ON`).
2. Encode directly to `< 20 MB` MP4 with GPU `h264_nvenc` + broadcast peak limiter (`alimiter=limit=0.80:level=disabled:attack=0.1:release=50` so `max_volume <= -1.0 dB`).
3. Immediately delete the intermediate ProRes `.mov` once NVENC succeeds.
- **Done when:** Final MP4 is `< 20 MB`, exact `1080x1920 @ 30/1 CFR`, exact frame count, `max_volume <= -1.0 dB`, and temp `.mov` is deleted.

### Phase 6 — Decoded Video Audit & Delivery
1. Run `python scripts/audit_vertical_reel.py` on the final MP4 to generate decoded contact sheets, 8-frame transition/motion strips, `ffprobe`, `volumedetect`, and per-frame luma/frozen-run JSON audit.
2. Visually inspect **every generated contact sheet and motion strip** via `read_file`.
3. Deliver clickable `file:///` links to the master MP4, editable `.aep`, build script, voiceover MP3, audit JSON, and QA sheets.

---

## 10-Point Release Gate

Every release must verify all 10 criteria from decoded files (never assume from JSX):
1. `totalErrors=0` and `linear_keys=0` logged in build log.
2. Exact `1080x1920 @ 30/1 CFR`, exact frame count, `< 20 MB` file size.
3. Audio `mean_volume` between `-17` and `-14 dB`, `max_volume <= -1.0 dB`, `clipped_0db = 0`, and voiceover verified clean via `read_file` (zero prompt leak or tail click).
4. Zero dizzy paper jitter (`random()` absent on paper layers) and zero per-frame flickering grain (`ADBE Noise2` absent on archival paper).
5. Genre-matched editorial cadence (`15/18/10–12fps` or `30fps` UI) with zero unintended frozen runs (`frozen_runs = []`) and **>= 3 distinct transition mechanics** across the reel.
6. Sharp center + creamy radial peripheral lens blur vignette verified visually across documentary scenes.
7. Zero edge bleed on directional blur / wave-warp transitions (`ADBE Tile` stacked above every `ADBE Motion Blur` / `ADBE Turbulent Displace` / `ADBE Wave Warp`).
8. Zero cut-off titles, PiP cards, or overlapping words; marker tips locked onto ink paths; `MULTIPLY` highlighters keep ink legible; seamless zero-jump portal coordinates.
9. Impact turbulence uses large cinematic wavelength (`Size >= 140`, `Amount <= 26`) with clean decay; CRT red/green strobes ramp smoothly through 2-frame amber.
10. Intermediate ProRes `.mov` deleted and all decoded QA sheets visually inspected via `read_file`.
