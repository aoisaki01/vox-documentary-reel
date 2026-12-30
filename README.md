# Vox Documentary Reel (`vox-documentary-reel` v3.0)

Agent skill for producing studio-grade **`9:16` (`1080x1920`) Vox / EarnEdits vertical documentary-collage & Multi-Layer 3D Diorama reels** end-to-end (headless After Effects 2024 + GPU ModernGL 3D Diorama pipeline) — powered by the **Block Hammer ID × Vox 4-Engine Voice-Over Pipeline** (`ElevenLabs v3/v2` + `Gemini 3.8 Flash TTS Puck/Charon`), **`Depth-Anything-V2` Multi-Plane 3D Layer Splitting (`scripts/split_diorama_layers.py`)**, and a **28-Archetype, 12-Transition Visual Variation System** distilled across **7 studied EarnEdits / Vox reference reels** (including `DffBJweOo9e`).

![Vox Documentary Reel R7 Showcase](examples/showcase_grid.jpg)

## Example Output Video

- **Watch / Download Full Master (`1080x1920 @ 30fps CFR`, `43.07s`, `17.11 MB`):** [`examples/vox_r7_example.mp4`](examples/vox_r7_example.mp4)
- **Complete Reproducible AE 2024 Headless Build Script (`0` errors, `1846` smooth Bezier keys, `0` linear keys):** [`examples/Build_R7.jsx`](examples/Build_R7.jsx)
- **Full Example Breakdown & Metrics:** [`examples/README.md`](examples/README.md)

## What's Inside (v3.0)

0. **True Multi-Layer 3D Diorama Engine & `DffBJweOo9e` Reference Typography (`scripts/split_diorama_layers.py`):**
   - Splits single scenes & multi-person cutouts into **3–5 genuinely separated RGBA Z-planes** (`Far BG`, `Midground`, `Hero`, `FG Occlusion` + 3-row team splits) using `Depth-Anything-V2` + halo-free Navier-Stokes inpainting so layers enter **1-by-1** over **12–20f dual-scene overlapping blends** with real per-layer Camera Depth-of-Field (banning harsh radial zoom-blur cuts and 1-layer flat zooms!).
   - Codifies **90° Floor-to-Wall 3D Camera Pitch-Up**, **Continuous 3D Pull-Back out of Chalkboards/CRTs**, **Fixed-3D-World Scattered Serif Fly-Back**, **Physical Curtain Slide-Up → `O`-Dot Portal**, **Anti-Copycat Topic-Native 3D Centerpieces** (zero cloned moons!), and reference-exact `DffBJweOo9e` font & text animation specs (`PragmaticaBlackObl`, `NeueHaasGrotDisp-95Black` ribbon-stretch pills, `FRAHV.TTF` flat textured pops, `COOPBL.TTF` expanding retro cards, `timesi.ttf` 3D serif, and blinking-cursor typing pills).

1. **Block Hammer ID × Vox 4-Engine Voice-Over Pipeline (`scripts/generate_vox_voice.py`):**
   - **`elevenlabs-v3` (`Liam`, `stability: 0.0`):** Cinematic Indonesian/English delivery with inline acting tags (`[serious]`, `[whispers]`, `[excited]`, `[surprised]`, `[laughs]`).
   - **`elevenlabs-v2` (`Liam`, `/with-timestamps`):** Exact Block Hammer ID Ep 1–5 classic punchy settings + native character timestamps.
   - **`gemini-puck` (`Gemini 3.8 Flash TTS`):** Block Hammer ID Ep 6–25 production educator voice (**0 ElevenLabs quota**).
   - **`gemini-charon` (`Gemini 3.8 Flash TTS`):** Deep serious Vox / Johnny Harris investigative documentary voice (**0 ElevenLabs quota**).
   - Built-in **Pass-1 raw Whisper `difflib` auto-trimmer** (eliminates spoken director-prompt leaks & tail breath clicks), broadcast mastering (`highpass 75Hz`, `loudnorm -16 LUFS`, `alimiter <= -1.0 dB`, `48 kHz` stereo WAV + MP3), and exact `whisper_words.json` export.
2. **28 Scene Archetypes × 12 Transitions × 5 Cadence Flavors (`references/scene-variation-cookbook.md`):**
   - Synthesized from full forensic frame-by-frame & audio-stem studies of **6 EarnEdits / Vox reels** (`DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`).
   - Covers **5 Visual Worlds** (Archival Investigation, Cold War Chiaroscuro Bunker, Historical Selective-Color Mystery, Retro 90s Tech & Blueprint Grids, Modern Kinetic Carousel & Meta UI) with an enforced **Scene Diversity Contract** so reels never look repetitive.
   - **12 Signature Transition Mechanics:** WhipOut→WhipIn, Curved Circular Arc Wipe, 5f Jagged Drip Matte, Foreground Crowd-Occlusion Silhouette Wipe, Wave-Warp Exposure Vanish, Coordinate-Locked Portal / Cursor Iris, 1f Cobalt-Blue / 2f Layered Hue-Luma Remap Flash, 4f RGB Split Slam, 1f Hard Polarity Flip, Words-Only Blur Exit, Asymmetric 60%-Jump Slide Wipe, and Horizontal Blur-Wipe Pill Reveal.
3. **4-Path Authentic Asset Generation (Zero Cartoon Vectors):**
   - **Real Esri World Imagery Satellite Maps & Aerial PiPs** (`scripts/fetch_esri_satellite_map.py`)
   - **Photorealistic Cutouts, VFX & Tip-Locked Marker Hands** (`scripts/process_cutouts_and_vfx.py`)
   - **12 Rock-Steady Editorial Substrates** (`scripts/generate_editorial_textures.py`) — light/dark/yellow paper, 45° halftones, dry brush, CRT aperture grille, `6px` radial dot-matrix, blueprint & dark grids, ribbed woven denim, and emerald baize.
4. **Cinema-Grade Headless AE 2024 2D + True 3D Camera Motion Engine (`scripts/ae_motion_lib.jsxinc` v2.1):**
   - **True 6-DOF 3D Camera Suite:** One-Node `Cam3D` + 2-tier `Cam_Drift_3D → Cam_Rig_3D` rig (`make3DCamRig`, `set3D` auto-scale Z-parallax, `camOrbit3D` dolly/pitch/yaw/Dutch-roll, `camHandheld3D` organic breathing, `add3DCardFlip`, `camRackFocus3D` optical DOF). Enables 3D satellite drone flyovers, 3D tabletop pitch-downs, multi-plane Z-parallax orbits, 3D flipping archival prints, and 3D crane pull-backs!
   - `100%` smooth Easy Ease In/Out (`linear_keys = 0`), radial peripheral lens blur vignette, large-wavelength impact turbulence, Galway slit-mask polarity type, plus **12 drop-in v2 ES3 helpers** (`addSelectiveColorRamp`, `addWaveWarpVanish`, `addRgbSplitFlash`, `addCurvedArcWipe`, `addDripMatteWipe`, `addPageTurnReveal`, `addCometBorderGlow`, `addMultiplyHighlighter`, `addDownwardHalftonePlume`, `addGhostBoxTextWipe`, `addFrostedGlassPill`, `addCrtHueRampStrobe`).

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

### 1. Generate Broadcast Voice-Over + Word Timestamps
```powershell
# ElevenLabs v3 expressive (requires ELEVENLABS_API_KEY)
python "$skill/scripts/generate_vox_voice.py" `
  --engine elevenlabs-v3 `
  --text "[serious] Sebelas September dua ribu satu. [whispers] Dari satu peristiwa itu, [excited] perburuan paling mahal dimulai!" `
  --out-dir ./audio

# Or Gemini 3.8 Flash TTS (requires GEMINI_API_KEY, 0 ElevenLabs quota)
python "$skill/scripts/generate_vox_voice.py" `
  --engine gemini-charon --text-file ./script.txt --out-dir ./audio
```

### 2. Generate 12 Editorial Print, Grid, Denim, Baize & CRT Textures
```powershell
python "$skill/scripts/generate_editorial_textures.py" --out-dir ./assets
```

### 3. Stitch Real Esri Satellite Maps & Process Cutouts / VFX
```powershell
python "$skill/scripts/fetch_esri_satellite_map.py" map `
  --bbox -81.2,36.6,-69.5,43.3 --zoom 7 `
  --city "New York:-74.0060:40.7128:major" `
  --city "Washington:-77.0369:38.9072:major" `
  --out-img ./assets/map_satellite.png --out-coords ./assets/map_coords.json

python "$skill/scripts/process_cutouts_and_vfx.py" marker-hand --in raw_hand.jpg --out assets/hand_marker.png --tip-json assets/hand_tip.json
python "$skill/scripts/process_cutouts_and_vfx.py" sticker-grid --in poses_2x2.jpg --out-dir assets --prefix operator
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

- [`SKILL.md`](SKILL.md) — 6-phase workflow, Scene Diversity Contract & 10-point release gate
- [`references/voice-production-bible.md`](references/voice-production-bible.md) — Block Hammer ID × Vox 4-engine voice guide, ElevenLabs v3 tags, Gemini auto-trim & broadcast audio stem rules
- [`references/scene-variation-cookbook.md`](references/scene-variation-cookbook.md) — 28 scene archetypes across 5 visual worlds, 12 transition mechanics, 5 cadence flavors & 6 sampled palettes
- [`references/asset-generation-bible.md`](references/asset-generation-bible.md) — 4-path asset hierarchy, ImageGen prompt contracts, extraction rules, Windows font stack
- [`references/animation-motion-bible.md`](references/animation-motion-bible.md) — speed-graph physics (`linear_keys = 0`), radial vignette blur, Galway polarity type, impact turbulence & v2.0 ES3 helper catalog
- [`references/ae-headless-guardrails.md`](references/ae-headless-guardrails.md) — AE 2024 headless flags, `setParentWithJump` coordinate math, property-index traps, and safe effects allowlist
- [`scripts/`](scripts/) — reusable Python voice/asset/QA CLIs and pure-ASCII ES3 ExtendScript motion library (`ae_motion_lib.jsxinc` v2.0)
- [`examples/`](examples/) — full rendered R7 showcase video (`vox_r7_example.mp4`), showcase grid, and complete `Build_R7.jsx` blueprint
