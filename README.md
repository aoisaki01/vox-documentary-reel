# Vox Documentary Reel (`vox-documentary-reel` v3.1)

Agent skill for producing studio-grade **`9:16` (`1080x1920 @ 30fps`) Vox / EarnEdits vertical documentary reels** (`< 20 MB`) end-to-end.

**Approved Default Standard (v3.1):** **GPU Multi-Layer 3D Diorama Engine** (`scripts/diorama3d/` + `scripts/split_diorama_layers.py`) — splits every scene into **3–5 separated RGBA Z-depth layers** (`BG → Mid → Hero → FG Occlusion`) entering **1-by-1** over **12–20f overlapping 3D blends** with real per-layer Camera Depth-of-Field, silky native `30 fps` + `4x` GPU sub-frame motion blur (`~40s` full render on RTX 3060!), reference-exact `DffBJweOo9e` typography & animations, topic-native 3D centerpieces (zero cloned moons!), and automatic headless **After Effects 2024 `.aep` packaging**. Also includes the **Block Hammer ID × Vox 4-Engine Voice-Over Pipeline** and **Mode B Pure-AE 15fps Archival Paper-Cut Collage**.

![Vox Documentary Reel v3.1 R6 Approved 3D Diorama Showcase](examples/r6_showcase_grid.jpg)

## Example Output Videos

### 1. Approved Default Standard (Mode A — Multi-Layer 3D Diorama `R6`)
- **Watch / Download Full Master (`1080x1920 @ 30fps CFR`, `55.00s`, `18.44 MB`, `40.7s` GPU render):** [`examples/r6_diorama_example.mp4`](examples/r6_diorama_example.mp4)
- **Complete 14-Scene Reproducible Blueprint:** [`examples/r6_shots_blueprint.py`](examples/r6_shots_blueprint.py)

### 2. Mode B — Pure Headless AE 2024 Archival 15fps Paper-Cut (`Rev07`)
- **Watch / Download Master (`1080x1920 @ 30fps CFR`, `43.07s`, `17.11 MB`):** [`examples/vox_r7_example.mp4`](examples/vox_r7_example.mp4)
- **Complete AE 2024 Headless Build Script (`0` errors, `1,846` smooth Bezier keys, `0` linear keys):** [`examples/Build_R7.jsx`](examples/Build_R7.jsx)
- **Full Breakdown & Verified Metrics:** [`examples/README.md`](examples/README.md)

---

## What's Inside (v3.1)

1. **Approved GPU Multi-Layer 3D Diorama Engine (`scripts/diorama3d/` + `references/diorama-3d-engine.md`):**
   - **3–5 Layer RGBA Z-Depth Splitting (`scripts/split_diorama_layers.py`):** Uses `Depth-Anything-V2` + halo-free Navier-Stokes BG inpainting + scanline-normalized 3-row team depth splitting so backgrounds, midgrounds, heroes, foreground silhouettes, and multi-person casts sit on independent Z-planes and enter **1-by-1** with real DOF parallax.
   - **Dual-Scene Overlapping 3D Transitions (`overlaps`):** Bans harsh radial zoom-blur hard cuts in favor of `12–20f` overlapping layered blends, **90° Floor-to-Wall 3D Camera Pitch-Up**, **Continuous War-Room Pull-Back past volumetric pendant lamps (`kind=29`) + 3D Curled Newspapers (`deform.w=4`)**, **Fixed-3D-World Scattered Serif Camera Fly-Back**, **3-Row Separated Team Crane Pull-Back**, and **Physical Dark Curtain Slide-Up → `O`-Dot Portal → 3-Layer Vintage CRT Pull-Back**.
   - **Reference-Exact `DffBJweOo9e` Typography & Animations (`lens.py`):** `slam_lockup` (`PragmaticaBlackObl`), `ribbon_pill` (`NeueHaasGrotDisp-95Black` horizontal stretch + L→R white blur sweep), `flat_pop_word` (`FRAHV` paper-grit ink), `retro_card_pop` (`COOPBL` expanding textured card with crisp white rim), fixed-3D space serif (`timesi`), and blinking-cursor `typing_pill` (`arialbd`).
   - **Blazing-Fast GPU Rendering + Editable AE `.aep`:** Renders `1,650` frames (`1080x1920`) with `2x–4x` sub-frame motion blur in `~40s` on RTX GPUs, encodes `< 20 MB` NVENC master (`alimiter <= -1.0 dB`), and packages an editable After Effects 2024 `.aep` (`ae_packager_template.jsx`).
2. **Block Hammer ID × Vox 4-Engine Voice-Over Pipeline (`scripts/generate_vox_voice.py`):**
   - **`elevenlabs-v3`** (`Liam`, `stability: 0.0`, acting tags `[serious]`/`[whispers]`/`[excited]`), **`elevenlabs-v2`**, **`gemini-puck`**, and **`gemini-charon`** (0 ElevenLabs quota), with Pass-1 raw Whisper prefix-leak/tail-click auto-trimming, `-16 LUFS` mastering, and `whisper_words.json`.
3. **28 Scene Archetypes × 12 Transitions × 5 Cadence Flavors (`references/scene-variation-cookbook.md`):**
   - Forensic library synthesized across **7 EarnEdits / Vox reference reels** (`DffBJweOo9e`, `DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`).
4. **4-Path Authentic Asset Generation + Mode B Headless AE 2024 Motion Engine (`scripts/ae_motion_lib.jsxinc` v2.1):**
   - Real Esri World Imagery satellite mosaics (`fetch_esri_satellite_map.py`), chroma cutouts & tip-locked marker hands (`process_cutouts_and_vfx.py`), 12 steady editorial textures (`generate_editorial_textures.py`), and 6-DOF AE 3D camera + 15fps paper-cut collage library (`ae_motion_lib.jsxinc`).

---

## Install

Requires **Python 3.10+**, **FFmpeg/FFprobe** on `PATH`, an **OpenGL 3.3+ GPU** (NVIDIA NVENC recommended), and **Adobe After Effects 2024** (`AfterFX.com`) for headless `.aep` packaging.

```powershell
$skill = Join-Path $HOME ".gemini/config/skills/vox-documentary-reel"
git clone https://github.com/aoisaki01/vox-documentary-reel.git $skill
python -m pip install -r "$skill/scripts/requirements.txt"
```

> For Codex or Claude Code, clone into `$HOME/.codex/skills/vox-documentary-reel` or `$HOME/.claude/skills/vox-documentary-reel`.

---

## Quick Usage (Mode A — Approved Multi-Layer 3D Diorama Standard)

### 1. Generate Broadcast Voice-Over + Word Timestamps
```powershell
python "$skill/scripts/generate_vox_voice.py" `
  --engine elevenlabs-v3 --text-file ./script.txt --out-dir ./audio
```

### 2. Split Scene Plates & Multi-Person Cutouts into Independent 3D RGBA Layers
```powershell
python "$skill/scripts/split_diorama_layers.py" scene --in assets/plate_office.png --out-dir assets/layers --prefix office --cuts 34,86,196
python "$skill/scripts/split_diorama_layers.py" team  --in assets/investigate.png  --out-dir assets/layers --prefix inv
```

### 3. Fast 3-Second GPU QA Stills → Full 30fps Render (~40s) → `< 20 MB` Release & Decoded Audit
```powershell
# Preview key scenes & 1-by-1 overlap frames in ~3s:
python "$skill/scripts/diorama3d/render_pipeline.py" qa 22 54 62 95 178 456 488 756 956 1168 1264 1345 1546 1632

# Render full 1080x1920 @ 30fps with 2x-4x sub-frame motion blur:
python "$skill/scripts/diorama3d/render_pipeline.py" render 0 1650 Film

# Encode < 20 MB broadcast MP4 + run full decoded pixel/audio audit:
python "$skill/scripts/diorama3d/render_pipeline.py" release --film assets/Film.mp4 --audio assets/Recut.wav --out Master_3D.mp4
python "$skill/scripts/diorama3d/render_pipeline.py" check --mp4 Master_3D.mp4 --out-dir qa
```

### 4. Package Editable After Effects 2024 Project (Headless)
```powershell
& 'C:\Program Files\Adobe\Adobe After Effects 2024\Support Files\AfterFX.com' `
  -noui -m -s "$.evalFile('C:/path/to/Build_Master.jsx');"
```

---

## Skill Layout

- [`SKILL.md`](SKILL.md) — Mode A (Default Multi-Layer 3D Diorama) & Mode B (Archival AE) workflow + 10-point release gate
- [`references/diorama-3d-engine.md`](references/diorama-3d-engine.md) — Complete Approved R6 GPU 3D Diorama Engine Bible (Z-planes, `overlaps`, `DffBJweOo9e` typography, shader catalog `kind=0..30`)
- [`references/voice-production-bible.md`](references/voice-production-bible.md) — Block Hammer ID × Vox 4-engine voice guide, Whisper auto-trim & broadcast audio rules
- [`references/scene-variation-cookbook.md`](references/scene-variation-cookbook.md) — 28 scene archetypes, 12 transition mechanics, 5 cadences & 6 sampled palettes
- [`references/asset-generation-bible.md`](references/asset-generation-bible.md) — 4-path asset hierarchy, ImageGen prompt contracts, extraction rules & Windows font stack
- [`references/animation-motion-bible.md`](references/animation-motion-bible.md) — Speed-graph physics, multi-layer 3D laws, radial vignette blur & Galway polarity type
- [`references/ae-headless-guardrails.md`](references/ae-headless-guardrails.md) — AE 2024 headless flags, `setParentWithJump` 3D pivot math & safe effects allowlist
- [`scripts/diorama3d/`](scripts/diorama3d/) — Turnkey GPU ModernGL 3D Diorama Engine (`scene.vert`, `scene.frag`, `post.frag`, `studio.py`, `lens.py`, `type.py`, `render_pipeline.py`, `ae_packager_template.jsx`)
- [`scripts/`](scripts/) — `split_diorama_layers.py`, `generate_vox_voice.py`, `fetch_esri_satellite_map.py`, `process_cutouts_and_vfx.py`, `generate_editorial_textures.py`, `ae_motion_lib.jsxinc`, `audit_vertical_reel.py`
- [`examples/`](examples/) — Approved R6 3D Diorama showcase (`r6_diorama_example.mp4`, `r6_showcase_grid.jpg`, `r6_shots_blueprint.py`) + Mode B archival collage (`vox_r7_example.mp4`, `Build_R7.jsx`)
