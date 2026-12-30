# Vox Documentary Reel (`vox-documentary-reel` v5.1)

Agent skill for producing studio-grade **`9:16` (`1080x1920 @ 30fps`) Vox / `@earn.edits` vertical documentary reels** (`< 20 MB`) end-to-end with **cross-model consistency** (Claude, Gemini, ChatGPT, Codex) — driven by a **5-Role Studio Team Protocol**, **all 11 `@earn.edits` Instagram reference reels equally**, **story-driven 3D staging, volumetric smoke & practical lighting**, **zero-template originality**, and **two hard automated anti-laziness gates**.

![Vox Documentary Reel v5.0 Showcase](examples/v5_showcase_grid.jpg)

---

## Why `v5.0` Solves Cross-Model Inconsistency & AI Laziness

1. **Mandatory 5-Role Production Team (`references/00-team-roles-and-self-prompt.md`):**
   Splits work into **Story Architect** → **Archival Researcher** → **Creative Director** → **3D/Audio Engineer** → **Independent Reality-Checker QA Auditor** (default verdict: `REJECT`), eliminating single-pass shortcuts and self-approval.
2. **ALL 11 `@earn.edits` Reference Reels Synthesized Equally (`references/02-all-8-references-encyclopedia.md` & `06-story-3d-smoke-lighting-vfx-bible.md`):**
   Complete measured craft recipes across `DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`, `DffBJweOo9e`, `DhXxC38INW1`, `Dd08TpPONpx` (*The Scream*), `DYURMKHoayc` (*Warren Buffett*), and `DezENZFuBDN` (*`@earn.edits` live AE+AI 3D breakdown*) — backed by dedicated bibles for **Storytelling & Pacing (`01`)**, **16 Kinetic Text Choreographies + Custom From-Scratch Formulas (`03`)**, **Lighting, 4 Optical Profiles & 8 Camera Moves (`04`)**, **Deterministic Parameters (`05`)**, and **Story-Driven 3D, Volumetric Smoke, Practical Spotlights & VFX (`06`)**.
3. **Upgraded Cross-11-Ref GPU ModernGL Engine (`scripts/diorama3d/`, `52` Shaders `kind=0..51`):**
   - **Parametric `post.frag` (`opt_profile` 0..3):** Switch cleanly between `0=clean_3d`, `1=halftone_45` (`2.67 px` + `±1.7 px` CA), `2=dotmatrix_6px` (radial `6 px`), and `3=crt_grille`, plus `rgb_split` bursts and 5 strobe modes!
   - **Upgraded `scene.frag` (`kind=0..51`):** Fixed custom-newspaper UV highlights (`14/15`) + selective-color ramps (`42`), chiaroscuro crimson rim (`43`), turbulent drip matte (`44`), wave-warp vanish (`45`), downward `+Y` halftone plume (`46`), **volumetric domain-warped FBM billowing smoke (`47`)**, **roaming flashlight & overhead museum spotlight cones (`48`)**, **red magnifying loupe trapezoid beam & diagonal glass glare (`49`)**, **concentric pulsing retro optical-wave bands (`50`)**, and **blazing white backlight portal frame aura (`51`)**!
   - **Aspect-Locked `text_fit()` & All-11-Ref `lens.py` Primitives:** Zero stretched spaghetti fonts, zero fused word spaces, `alpha` on all helpers, `map_world_pt()` 3D-locked pins, and built-in `smoke_part_open()`, `smoke_drift_layer()`, `pendulum_hang()`, `roaming_spotlight()`, `museum_spotlight()`, `flashbulb_orbs()`, `loupe_callout()`, `glass_glare_sweep()`, `portal_frame_bloom()`, `retro_wave_bg()`, `focus_snap_word()`, `underline_type_reveal()`, `tape_callout_badge()`, `block_caret_type()`, `curved_paper_draw()`, `arc_wipe_card()`, `drip_wipe_card()`, `wave_warp_card()`, `feathered_plane()`, `rim_lit_layer3d()`, `selective_color_layer()`, `galway_slit_word()`, `ghost_box_wipe()`, `downward_plume_word()`, `blur_wipe_pill()`, `rgb_split_burst()`.
   - **Clean Dynamic AE 2024 Packager (`package_ae_project.py`):** Zero hardcoded Bangladesh Bank strings! Auto-builds project-specific `.jsx` & compiles editable `.aep` headlessly (`DONE totalErrors=0`).
4. **Two Un-Gameable Automated Quality Gates:**
   - **Pre-Flight (`scripts/audit_creative_plan.py`):** Validates `plan/creative_plan.json` BEFORE asset gen or coding (exits `1` on fail).
   - **Post-Render (`scripts/diorama3d/render_pipeline.py check`):** AST + decoded pixel + audio silence + file-freshness auditor (exits `2` on `STYLE_GATE: FAIL`), plus auto-emitted `audit_sheet_01..03.jpg`, `audit_transitions.jpg`, and `audit_loupe_1to1.jpg`.
   - **Watermark-Trap Layer Guard (`scripts/split_diorama_layers.py`):** Auto-emits `<prefix>_layers_qa.jpg` checkerboard and flags uncropped news banners or empty layers!
5. **Template Gravity Removed:** Replaced full-reel copy-paste templates with isolated cross-8-ref API snippets ([`examples/api_cookbook_snippets.py`](examples/api_cookbook_snippets.py)); historical full-reel examples (`r6`, `cebongan_v5`) archived strictly as reference showcases.

---

## Install

Requires **Python 3.10+**, **FFmpeg/FFprobe** on `PATH`, an **OpenGL 3.3+ GPU** (NVIDIA NVENC recommended), and **Adobe After Effects 2024** (`AfterFX.com`) for headless `.aep` packaging.

```powershell
$skill = Join-Path $HOME ".gemini/config/skills/vox-documentary-reel"
git clone https://github.com/aoisaki01/vox-documentary-reel.git $skill
python -m pip install -r "$skill/scripts/requirements.txt"
```

---

## Quick 6-Gate Pipeline (Mode A)

```powershell
# Gate 1: Voiceover + Whisper sync + beat-drop viral BGM sidechain mix
python "$skill/scripts/generate_vox_voice.py" --engine elevenlabs-v3 --text-file plan/script.txt --out-dir ./audio

# Gate 2: Validate Creative Plan BEFORE generating assets or coding (must exit 0!)
python "$skill/scripts/audit_creative_plan.py" plan/creative_plan.json

# Gate 3: North-padded clean Esri map + panoramic 3D RGBA splitting (auto checkerboard QA!)
python "$skill/scripts/fetch_esri_satellite_map.py" map --bbox <lon0,lat0,lon1,lat1> --zoom 9 --no-labels --pad-frac 0.35 --out-img assets/map.png --out-coords assets/map_coords.json
python "$skill/scripts/split_diorama_layers.py" scene --in assets/real_photo.png --out-dir assets/layers --prefix s01 --cuts auto

# Gate 4-5: GPU QA preview -> Full 30fps+4xMB render -> <20MB NVENC release -> Editable AE .aep
python "$skill/scripts/diorama3d/render_pipeline.py" qa 12 82 192 286 364 412 486 578 838 1068 1126 1264 1435
python "$skill/scripts/diorama3d/render_pipeline.py" render 0 1470 Film
python "$skill/scripts/diorama3d/render_pipeline.py" release --film assets/Film.mp4 --audio audio/master_audio.wav --out Master.mp4
python "$skill/scripts/diorama3d/package_ae_project.py" --film assets/Film.mp4 --audio audio/master_audio.wav --shots src/shots.py --out-aep Project.aep --run

# Gate 6: Un-gameable AST + Pixel + Audio STYLE_GATE (exits 2 on FAIL!)
python "$skill/scripts/diorama3d/render_pipeline.py" check --mp4 Master.mp4 --shots src/shots.py --out-dir qa
```

---

## Repository Structure

- [`SKILL.md`](SKILL.md) — v5.0 6-Gate Multi-Role Orchestrator & Zero-Template Constitution
- [`references/00-team-roles-and-self-prompt.md`](references/00-team-roles-and-self-prompt.md) — 5-role studio team workflow, self-prompting directives & anti-laziness oath
- [`references/01-storytelling-and-pacing-bible.md`](references/01-storytelling-and-pacing-bible.md) — 100-word formula, 5 hook archetypes, curiosity-gap law & breath pacing
- [`references/02-all-8-references-encyclopedia.md`](references/02-all-8-references-encyclopedia.md) — Complete measured forensic craft index of ALL 11 `@earn.edits` reference reels
- [`references/03-typography-and-font-bible.md`](references/03-typography-and-font-bible.md) — 5 font roles, `text_fit()`, 16 kinetic text choreographies & custom from-scratch animation formulas
- [`references/04-lighting-camera-and-3d-bible.md`](references/04-lighting-camera-and-3d-bible.md) — 6 lighting modes, 4 optical profiles (`opt_profile 0..3`), 8 3D camera moves & 12 transitions
- [`references/05-production-parameters-spec.md`](references/05-production-parameters-spec.md) — Single-source numeric thresholds, safe zones & 10 banned AI-slop patterns
- [`references/06-story-3d-smoke-lighting-vfx-bible.md`](references/06-story-3d-smoke-lighting-vfx-bible.md) — 7 story-driven 3D staging architectures (zero random wiggle!), 4 smoke/cloud VFX recipes, 6 practical lighting rigs & signature `@earn.edits` VFX
- [`references/diorama-3d-engine.md`](references/diorama-3d-engine.md) · [`asset-generation-bible.md`](references/asset-generation-bible.md) · [`voice-production-bible.md`](references/voice-production-bible.md) · [`scene-variation-cookbook.md`](references/scene-variation-cookbook.md) · [`ae-headless-guardrails.md`](references/ae-headless-guardrails.md)
- [`scripts/diorama3d/`](scripts/diorama3d/) — ModernGL engine (`scene.vert`, `scene.frag`, `post.frag`, `studio.py`, `lens.py`, `type.py`, `render_pipeline.py`, `package_ae_project.py`, `tear_mask_default.png`)
- [`scripts/`](scripts/) — `audit_creative_plan.py`, `split_diorama_layers.py`, `fetch_esri_satellite_map.py`, `generate_vox_voice.py`, `process_cutouts_and_vfx.py`, `generate_editorial_textures.py`, `ae_motion_lib.jsxinc`
- [`examples/`](examples/) — Isolated syntax snippets ([`api_cookbook_snippets.py`](examples/api_cookbook_snippets.py)) + historical showcase media ([`examples/README.md`](examples/README.md))
