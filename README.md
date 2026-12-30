# Vox Documentary Reel (`vox-documentary-reel` v4.0)

Agent skill for producing studio-grade **`9:16` (`1080x1920 @ 30fps`) Vox / EarnEdits vertical documentary reels** (`< 20 MB`) end-to-end with **cross-model deterministic consistency** (Claude, Gemini, ChatGPT, Codex) AND a strict **Zero-Template Uniqueness Contract**: craft parameters & optical standards are locked in code and audited automatically, while every reel's Cold Open, visual worlds, transition chain, infographics, and Closing Bookend MUST be 100% unique to its story!

**Deterministic Hybrid Standard (v4.0):** Out-of-the-box unified 45° halftone + `±1.7 px` chromatic fringe + 16fps grain + 5 strobe modes (`scripts/diorama3d/post.frag`), built-in `lens.py` visual primitives (`curved_paper_draw` `deform.w=4`, `arc_wipe_card` `kind=41`, `feathered_plane` `kind=40`, `yellow_tag_wipe` `kind=35`, `red_pen_oval` `kind=36`, `blur_scramble_title`, `leader_callout`, `q16`), explicit numeric [`references/production-parameters-spec.md`](references/production-parameters-spec.md), automated **`STYLE_GATE: PASS/FAIL`** anti-slop auditor inside `render_pipeline.py check`, Real-Face Archival Priority & panoramic 3–5 plane 3D character dioramas, beat-synced viral documentary BGM with `sidechaincompress` vocal-pocket ducking, Block Hammer ID 4-Engine Voice-Over, and headless **After Effects 2024 `.aep` packaging**.

![Vox Documentary Reel v3.6 Cebongan V5 Showcase](examples/v5_showcase_grid.jpg)

## Example Blueprints & Showcase Videos (API Syntax References Only — NEVER Clone!)

1. **v3.6 Definitive Hybrid Blueprint — *Tragedi Lapas Cebongan 2013* (`V5`):**
   - **Blueprint:** [`examples/cebongan_v5_master_blueprint.py`](examples/cebongan_v5_master_blueprint.py) (Real 2013 archival faces & panoramic 4-layer 3D Mahmil II-11 defendants, R6 `deform.w=4` floating curved papers + curved torn-paper dissolve, wide north-padded `kind=40` Esri map, curved arc wipes `kind=41`, silky 30fps+4xMB × 16fps halftone, beat-synced *Me and the Devil* sidechain mix)
   - **Showcase Grid:** [`examples/v5_showcase_grid.jpg`](examples/v5_showcase_grid.jpg)
2. **Mode A Classic 3D Diorama — *Bangladesh Bank $1B Heist* (`R6`):**
   - **Watch / Download Master (`1080x1920 @ 30fps CFR`, `55.00s`, `18.44 MB`):** [`examples/r6_diorama_example.mp4`](examples/r6_diorama_example.mp4)
   - **Blueprint:** [`examples/r6_shots_blueprint.py`](examples/r6_shots_blueprint.py) · **Grid:** [`examples/r6_showcase_grid.jpg`](examples/r6_showcase_grid.jpg)
3. **Mode B Pure Headless AE 2024 Archival 15fps Paper-Cut (`Rev07`):**
   - **Watch / Download Master (`1080x1920 @ 30fps CFR`, `43.07s`, `17.11 MB`):** [`examples/vox_r7_example.mp4`](examples/vox_r7_example.mp4)
   - **AE Build Script (`0` errors, `1,846` smooth Bezier keys):** [`examples/Build_R7.jsx`](examples/Build_R7.jsx)
- **Full Breakdown & Verified Metrics:** [`examples/README.md`](examples/README.md)

---

## What's Inside (v3.6)

1. **Zero-Template Uniqueness Contract + 28 Archetypes × 12 Transitions × 8 Instagram Forensic References:**
   - Distilled from pixel-by-pixel audits of **8 EarnEdits / Vox vertical reels** (`DhXxC38INW1`, `DffBJweOo9e`, `DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`).
   - Enforces a unique Cold Open, `>= 5` distinct visual worlds & surface polarities, `>= 5` transition mechanics, bespoke story-native schematics/charts, and a unique Closing Bookend on every single video.
2. **GPU Multi-Layer 3D Diorama + Tactile Halftone Print Engine (`scripts/diorama3d/`, `41` Shaders `kind=0..41`):**
   - **Real-Face Archival Priority & Panoramic 3D Splitting (`scripts/split_diorama_layers.py`):** Prioritize real documentary faces & locations first (trimmed clean of corner logos), split full-width landscape photos into 3–5 RGBA Z-planes (`Depth-Anything-V2` + halo-free Navier-Stokes BG inpaint), and pan smoothly across wide `layer3d(..., aspect_w=9.6*(W/H), aspect_h=9.6)` planes.
   - **R6-Exact Floating Curved Paper Physics (`deform.w = 4`):** Subdivided `flex` grid with living breeze curl (`curl >= 0.20`), damped spring wobble, UV-locked Multiply yellow highlights (`kind=14/15/38`), and specular lens glints — never stiff flat cardboard.
   - **Silky `30 fps` + `4x` Motion-Blurred Transitions × `16 fps` Tactile Print Optics (`post_dhxx16.frag`):** Smooth `14–22f` dual-scene `overlaps`, curved circular bottom-to-top arc wipes (`kind=41`), velocity-matched OOF roll-tilts, curved torn-paper dissolves (`kind=38`), and soft UV edge-feathered wide maps (`kind=40`) paired with global 45° `2.67 px` halftone dot-screen, `±1.7 px` chromatic fringe, `16 fps` stepped grain/red-ovals/waveforms/puffs, and 5 strobe modes.
   - **Blazing-Fast GPU Rendering + Editable AE `.aep`:** Renders `1,470–1,650` frames (`1080x1920`) with `2x–4x` sub-frame motion blur in `~40–56s` on RTX 3060, encodes `< 20 MB` NVENC master (`alimiter <= -1.0 dB`), and packages editable After Effects 2024 `.aep` (`ae_packager_template.jsx`, `DONE totalErrors=0`).
3. **Block Hammer ID × Vox 4-Engine Voice-Over & Beat-Synced Viral BGM Sidechain Pipeline (`scripts/generate_vox_voice.py` + `references/voice-production-bible.md`):**
   - `elevenlabs-v3` (`Liam`), `elevenlabs-v2`, `gemini-puck`, `gemini-charon` + Pass-1 raw Whisper auto-trimmer + curated viral documentary BGM drop alignment + `900 Hz / 2.2 kHz` vocal-pocket EQ carve + `sidechaincompress` ducking + lossless `-c:v copy` instant BGM swaps.
4. **4-Path Authentic Asset Generation + Mode B Headless AE 2024 Motion Engine (`scripts/ae_motion_lib.jsxinc` v2.1):**
   - North-padded Esri World Imagery satellite mosaics (`fetch_esri_satellite_map.py`), chroma cutouts & tip-locked marker hands (`process_cutouts_and_vfx.py`), 12 steady editorial textures (`generate_editorial_textures.py`), and 6-DOF AE 3D camera + 15fps paper-cut collage library.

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

## Quick Usage (Mode A — Unified Hybrid 3D Standard)

```powershell
# 1. Generate Broadcast Voice-Over + Word Timestamps
python "$skill/scripts/generate_vox_voice.py" --engine elevenlabs-v3 --text-file ./script.txt --out-dir ./audio

# 2. Split Real Archival/Scene Plates into Independent 3D RGBA Layers (full landscape aspect for multi-person photos!)
python "$skill/scripts/split_diorama_layers.py" scene --in assets/real_scene.png --out-dir assets/layers --prefix s01 --cuts 34,86,185

# 3. 3-Second GPU QA Stills -> Full 30fps+4xMB Render (~50s) -> < 20 MB Release & Decoded Audit
python "$skill/scripts/diorama3d/render_pipeline.py" qa 12 82 286 364 412 486 578 838 1068 1126 1264 1435
python "$skill/scripts/diorama3d/render_pipeline.py" render 0 1470 Film
python "$skill/scripts/diorama3d/render_pipeline.py" release --film assets/Film.mp4 --audio audio/master_audio.wav --out Master.mp4
python "$skill/scripts/diorama3d/render_pipeline.py" check --mp4 Master.mp4 --out-dir qa

# 4. Package Editable After Effects 2024 Project (Headless)
& 'C:\Program Files\Adobe\Adobe After Effects 2024\Support Files\AfterFX.com' `
  -noui -m -s "$.evalFile('C:/path/to/Build_Master.jsx');"
```

---

## Skill Layout

- [`SKILL.md`](SKILL.md) — Zero-Template Uniqueness Contract, Deterministic Hybrid v4.0 workflow & 10-point release gate
- [`references/production-parameters-spec.md`](references/production-parameters-spec.md) — **MANDATORY FIRST READ:** Exact numeric budgets, safe-zone coordinates, 4-layer Z/scale/DOF tables, polarity quotas, transition recipes, Banned AI-Slop list & Pre-Flight Blueprint Table
- [`references/diorama-3d-engine.md`](references/diorama-3d-engine.md) — GPU 3D Diorama Engine Bible (`kind=0..41`, Z-planes, `overlaps`, `deform.w=4` curved paper, unified `post.frag`)
- [`references/dhxxc38inw1-forensic-dna.md`](references/dhxxc38inw1-forensic-dna.md) — Per-frame forensic dissection of `DhXxC38INW1` (45° halftone, chromatic fringe, strobes, torn-paper dissolve)
- [`references/voice-production-bible.md`](references/voice-production-bible.md) — Block Hammer ID × Vox 4-engine voice guide, viral documentary BGM drop sync & sidechain vocal-pocket mixing
- [`references/scene-variation-cookbook.md`](references/scene-variation-cookbook.md) — 28 scene archetypes, 12 transition mechanics, 5 cadences & 6 sampled palettes
- [`references/asset-generation-bible.md`](references/asset-generation-bible.md) — Real-Face Archival Priority, panoramic 3D splitting, north-padded Esri maps & Windows font stack
- [`references/animation-motion-bible.md`](references/animation-motion-bible.md) — Speed-graph physics, multi-layer 3D laws, radial vignette blur & Galway polarity type
- [`references/ae-headless-guardrails.md`](references/ae-headless-guardrails.md) — AE 2024 headless flags, `setParentWithJump` 3D pivot math & safe effects allowlist
- [`scripts/diorama3d/`](scripts/diorama3d/) — Turnkey GPU ModernGL 3D Diorama Engine (`scene.vert`, `scene.frag`, `post.frag`, `post_dhxx16.frag`, `studio.py`, `lens.py`, `type.py`, `render_pipeline.py`, `ae_packager_template.jsx`)
- [`scripts/`](scripts/) — `split_diorama_layers.py`, `generate_vox_voice.py`, `fetch_esri_satellite_map.py`, `process_cutouts_and_vfx.py`, `generate_editorial_textures.py`, `ae_motion_lib.jsxinc`, `audit_vertical_reel.py`
- [`examples/`](examples/) — Cebongan V5 blueprint (`cebongan_v5_master_blueprint.py`, `v5_showcase_grid.jpg`), R6 3D Diorama (`r6_diorama_example.mp4`, `r6_shots_blueprint.py`), Mode B archival (`vox_r7_example.mp4`, `Build_R7.jsx`)
