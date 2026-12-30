---
name: vox-documentary-reel
description: >-
  Produce studio-grade 9:16 vertical Vox / EarnEdits documentary reels end-to-end.
  Default approved standard (v3.2): GPU Multi-Layer 3D Diorama Engine (Depth-Anything-V2
  3-5 plane RGBA layer separation, 1-by-1 staggered dual-scene 3D blends, native 30fps
  with 4x sub-frame motion blur, Anti-Template Creative Diversity Law requiring 100%
  unique openings/endings/visual worlds per story across 28 archetypes & 35 shaders,
  plus editable After Effects 2024 .aep packaging). Also includes Block Hammer ID
  expressive voice-over generation (ElevenLabs v3/v2 & Gemini Flash TTS + Whisper sync)
  and Mode B archival 15fps paper-cut AE collage (<20 MB NVENC master).
---

# Vox Documentary Reel (v3.4 — Unified Hybrid Standard: 3D Multi-Layer Characters × `DhXxC38INW1` 16fps Halftone)

Build complete, studio-grade `1080x1920 @ 30fps CFR` vertical documentary reels (`< 20 MB`) end-to-end. Distilled from forensic pixel & audio-stem audits of **8 EarnEdits / Vox vertical reels** (`DhXxC38INW1`, `DffBJweOo9e`, `DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`), our **GPU Multi-Layer 3D Diorama + 16fps Halftone Print Engine** (`post_dhxx16.frag` + `39` shaders), **7 headless AE 2024 builds**, and **25+ Block Hammer ID voice-over productions**.

> **UNIFIED HYBRID STANDARD (MANDATORY — DO NOT SPLIT THESE THREE PILLARS!):**
> 1. **Multi-Layer 3D Characters & Dioramas (`>= 60%` of scenes):** NEVER fall back to flat 2D diagrams all reel! Keep real human characters, rooms, landmarks, and hanging volumetric lamps separated into **3–5 RGBA Z-planes (`Depth-Anything-V2`)** entering **1-by-1** with 6-DOF 3D camera orbits and creamy per-layer Camera DOF.
> 2. **Exact `DhXxC38INW1` Tactile Print Optics & `16.00 FPS` Cadence:** Run `scripts/diorama3d/post_dhxx16.frag` (global 45° `2.67 px` halftone dot-screen over ALL layers + `±1.7 px` cyan/red chromatic fringe + 16fps stepped grain + 5 strobe flash modes) and quantize animation time with `q16(f)` (`16.00 fps`, exact `1010101010101011` cadence) — combined with blur-scramble titles, hand-drawn red pen ovals (`kind=36`), live waveforms (`kind=37`), dark X-ray overlays, and jagged torn-paper upward dissolves (`kind=38`).
> 3. **Anti-Template Creative Diversity Law:** NEVER clone the same opening, ending, scene order, or characters from another reel! Reference [`examples/cebongan_v4_hybrid_blueprint.py`](./examples/cebongan_v4_hybrid_blueprint.py) and [`examples/r6_shots_blueprint.py`](./examples/r6_shots_blueprint.py) as syntax examples only.

> **ANTI-TEMPLATE CREATIVE LAW (MANDATORY):** The Multi-Layer 3D Diorama craft quality (3–5 separated RGBA layers entering 1-by-1, overlapping dual-scene blends, creamy DOF, silky 30fps, clean editorial typography) is our **constant standard** — **NEVER clone the same opening, ending, scene order, or props across different videos!** Every single reel MUST invent a fresh Cold Open, alternate `>= 5` distinct visual worlds & surface polarities from our 28-archetype Cookbook, include topic-native infographics/schematics/data charts, and end with a unique story-resonant bookend.

## Two Production Modes (Default = Mode A!)

- **Mode A — Approved Default: Multi-Layer 3D Diorama Engine (`DffBJweOo9e` × `R6` style):**
  Use this by **default for every new documentary reel** unless the user specifically requests 15fps paper-cut collage. Every scene is split into **3–5 separated RGBA Z-depth planes** (`BG → Mid → Hero → FG Occlusion`) entering **1-by-1** over **12–20f overlapping dual-scene 3D blends** with real per-layer Camera Depth-of-Field, silky native `30 fps` + `4x` GPU sub-frame motion blur, `DffBJweOo9e`-exact typography & animations, topic-native 3D centerpieces (zero cloned moons!), and packaged into an editable AE 2024 `.aep`.
  → **Read [`references/diorama-3d-engine.md`](./references/diorama-3d-engine.md)** and use **`scripts/diorama3d/`** + **`scripts/split_diorama_layers.py`**.
- **Mode B — Archival Paper-Cut Collage (Pure Headless AE 2024, `15/10 fps`):**
  Use when the user explicitly requests flat archival paper-cut, Galway slit-mask polarity flips, or tactile `15 fps` posterized documentary collage (`DhfXhSQuWc5` style).
  → Use **`scripts/ae_motion_lib.jsxinc`** + **`references/ae-headless-guardrails.md`**.

---

## Disclosed References & Production Scripts

Load only the reference required by your active phase:
- **DEFAULT — Approved R6 GPU Multi-Layer 3D Diorama Engine, Z-plane staging, dual-scene overlaps, `DffBJweOo9e` typography & shader catalog** → [Diorama 3D Engine Bible](./references/diorama-3d-engine.md)
- **Voice-over generation (ElevenLabs v3/v2 + Gemini Flash TTS Puck/Charon), Whisper auto-trim & broadcast audio stem mixing** → [Voice Production Bible](./references/voice-production-bible.md)
- **28 scene archetypes across 5 visual worlds, 12 transition mechanics, 5 cadence flavors & 6 sampled color palettes (Anti-Repetition Contract)** → [Scene Variation Cookbook](./references/scene-variation-cookbook.md)
- **4-path authentic asset generation, Esri satellite stitching, VFX keying, cutouts & marker tip calibration** → [Asset Generation Bible](./references/asset-generation-bible.md)
- **Speed-graph physics (`linear_keys = 0`), radial vignette blur, multi-layer 3D rules & `DffBJweOo9e` typography laws** → [Animation & Motion Bible](./references/animation-motion-bible.md)
- **AE 2024 headless CLI flags, `setParentWithJump` math, property-index traps, pure-ASCII ES3 & NVENC rules** → [AE 2024 Headless Guardrails](./references/ae-headless-guardrails.md)

Reusable scripts inside `./scripts/`:
- **`scripts/diorama3d/`** *(Default Approved Engine)* — complete GPU ModernGL 3D Diorama suite (`scene.vert`, `scene.frag`, `post.frag`, `studio.py`, `lens.py`, `type.py`, `render_pipeline.py`, `ae_packager_template.jsx`)
- **`scripts/split_diorama_layers.py`** *(Default Layer Splitter)* — `Depth-Anything-V2` multi-plane RGBA 3D layer splitter + halo-free Navier-Stokes BG inpainter + row-relative 3-row team depth splitter (ensures BG, midground, hero, and foreground are separate Z-planes entering 1-by-1!)
- `scripts/generate_vox_voice.py` — 4-engine Block Hammer ID × Vox voiceover generator (`elevenlabs-v3`, `elevenlabs-v2`, `gemini-puck`, `gemini-charon`), Pass-1 raw Whisper prefix-leak/tail-click auto-trimmer, `-16 LUFS` broadcast mastering (`alimiter <= -1.0 dB`), `48 kHz` WAV/MP3 + `whisper_words.json`
- `scripts/generate_editorial_textures.py` — 12 steady substrates: light/dark/yellow paper, 45° halftones, dry brush, CRT aperture grille, `6px` radial dot-matrix, royal-blue/dark blueprint grids, ribbed woven denim, emerald baize
- `scripts/fetch_esri_satellite_map.py` — stitches real Esri World Imagery satellite mosaics + labeled city `coords.json` + aerial PiP crops
- `scripts/process_cutouts_and_vfx.py` — green-screen chroma key + despill, black-bg fireball clean, white-bg smoke RGBA, torn-paper B&W stickers, 2×2 sticker slicer, yellow marker tip-anchor JSON detector
- `scripts/ae_motion_lib.jsxinc` — pure-ASCII ES3 ExtendScript v2.1 2D + True 3D Camera motion engine (for Mode B pure-AE builds & AE packager)
- `scripts/audit_vertical_reel.py` — full `1080x1920` decoded pixel & loudness auditor

---

## Six-Phase Workflow (Mode A — Approved Default 3D Diorama Standard)

### Phase 1 — Voice-Over Generation, Beat Map & Audio Lock
1. Read [Voice Production Bible](./references/voice-production-bible.md) and generate narration via `python scripts/generate_vox_voice.py --engine <elevenlabs-v3|elevenlabs-v2|gemini-puck|gemini-charon> --text-file script.txt --out-dir ./audio`.
   - Always listen to `audio/voiceover.mp3` via `read_file` to verify zero prompt leaks or tail clicks before editing.
2. Partition the reel into `10–14` high-contrast beats (`1.5–5.5s` each; zero static hold `> 5s`). Design **topic-native 3D centerpieces** (NEVER clone reference landmarks like the Moon from `DffBJweOo9e` into unrelated stories!).
3. Mix sub-bass-anchored documentary BGM (`75–93%` energy `< 200 Hz`, ducked `4–10 dB` under narration) + anticipatory foley whooshes (`-100ms` to `-140ms` pre-cut lead), soft shutters, marker strokes, and sub-hits. Lock export master `<= -1.0 dB` true peak.
- **Done when:** `master_audio.wav`, `whisper_words.json`, and an original beat table covering `100%` of frames are locked and audibly verified.

### Phase 2 — Multi-Plane 3D Asset Production & RGBA Layer Separation
1. Generate or source photorealistic scene plates, dark textures (`generate_editorial_textures.py`), archival/satellite assets (`fetch_esri_satellite_map.py`), chroma-green hanging lamps/hands (`process_cutouts_and_vfx.py`), and crisp documents/newspapers.
2. **MANDATORY LAYER SEPARATION:** NEVER keep background and hero objects glued onto 1 flat image! Run `scripts/split_diorama_layers.py` (`scene` for environments into 3–4 Z-planes + halo-free Navier-Stokes BG fill; `team` for multi-person cutouts into 3 staggered head-to-shoe Z-rows!) and inspect **every extracted RGBA layer on a checkerboard QA sheet** via `read_file` before writing `shots.py`.
- **Done when:** Every scene has 3–5 clean, halo-free RGBA Z-planes verified via `read_file`.

### Phase 3 — Author an Original `src/shots.py` with 1-by-1 Staggered Layers & Diverse Visual Worlds
Read [Diorama 3D Engine Bible](./references/diorama-3d-engine.md) and [Scene Variation Cookbook](./references/scene-variation-cookbook.md) (use [`examples/r6_shots_blueprint.py`](./examples/r6_shots_blueprint.py) ONLY as API syntax reference — NEVER copy its scene structure!), then author `./src/shots.py` enforcing the **Six Approved Craft & Originality Laws**:
1. **1-by-1 Layered 3D Entry (`layer3d` + `stage_enter`):** Enter `Far BG (Z=-3.2)` → `Midground (Z=-1.0)` → `Hero (Z=+0.3, dof=0)` → `Foreground Occlusion (Z=+2.1, creamy bokeh)` staggered `4–6f` apart with quartic smooth deceleration (`dec4`) and real per-layer Camera DOF.
2. **Dual-Scene Overlapping 3D Transitions (`overlaps`):** NEVER use hard cuts with harsh radial zoom blur (`smear > 0.06`). Overlap outgoing & incoming scenes by `12–20` frames so incoming layers blend cleanly 1-by-1 directly over the receding scene (or execute intentional 1-frame editorial polarity flips on spoken syllables!).
3. **100% Original Visual Worlds & Surface Polarities (Zero Template Cloning!):** Design a unique Cold Open, unique Ending, and `>= 5` distinct visual worlds per reel — mixing 4-layer photographic dioramas, multi-cam CCTV quad walls (`kind=31`), bright archival drafting paper + rewinding timelines + Polaroids, emerald baize dossier fans + multiply highlighters (`kind=35`), 3D Esri satellite tactical radar maps (`kind=32`), royal-blue CAD blueprints, 1-frame yellow/charcoal polarity beats, 3-column color press walls, 4-sheet forensic comet boards (`kind=33`), Vox 3D bar/data charts, and frosted translucent glass outro pills (`kind=34`).
4. **Crisp Editorial Typography & Animations (Zero Skinny `Impact` Extrusions!):**
   - `slam_lockup` (`PragmaticaBlackObl.otf`), `ribbon_pill` (`NeueHaasGrotDisp-95Black`), `flat_pop_word` (`FRAHV.TTF` + `kind=24` paper-grit ink), `retro_card_pop` (`COOPBL.TTF` + `kind=27`), Fixed-3D-World `timesi.ttf`, frosted glass pills (`kind=34`), or typing pills (`arialbd.ttf`) — pick the exact typographic voice that fits THIS story!
5. **Silky Native `30 fps` + `2x–4x` Sub-Frame Motion Blur:** Never chop 3D camera flights down to 15 fps.
6. **Zero Recycled Props or Reference Landmarks:** Never clone the Moon from `DffBJweOo9e`, vault rings/CRT outros from previous reels, or character cutouts from unrelated topics.

### Phase 4 — 3-Second GPU Visual QA Preview Loop
1. Run `python scripts/diorama3d/render_pipeline.py qa <20-28 strategic frames>` (covering every scene, mid-overlap 1-by-1 entries, 90° pitch-up, pill stretches, card placement, and CRT typing).
2. Stitch previews into 2 contact sheets and inspect **every frame** via `read_file`. Fix any text/head overlap, inpaint seam, or timing snag immediately and re-verify changed frames before full render.
- **Done when:** All preview stills pass with zero clipping, zero text overlap, clean layer separation, and crisp optics.

### Phase 5 — Full GPU Render (~40s), NVENC Release (`< 20 MB`) & Editable AE 2024 Packaging
1. Render full `1080x1920 @ 30fps` GPU master (`2x–4x` sub-frame motion blur):
   `python scripts/diorama3d/render_pipeline.py render 0 <N> Film`
2. Mux + GPU NVENC VBR encode (`< 20 MB`, broadcast limiter `alimiter=limit=0.80`):
   `python scripts/diorama3d/render_pipeline.py release --film assets/Film.mp4 --audio assets/master_audio.wav --out Master_3D.mp4`
3. Package editable AE 2024 project headlessly (`scripts/diorama3d/ae_packager_template.jsx` via `AfterFX.com -noui -m -s`), verifying `DONE totalErrors=0`.
- **Done when:** Final MP4 is `< 20 MB`, exact `1080x1920 @ 30/1 CFR`, `max_volume <= -1.0 dB`, and `.aep` compiles with `0` errors.

### Phase 6 — Decoded Video Audit & Delivery
1. Run `python scripts/diorama3d/render_pipeline.py check --mp4 Master_3D.mp4 --out-dir qa` (plus 8-frame layered transition strips for key transitions).
2. Visually inspect **every decoded contact sheet and motion strip** via `read_file`.
3. Deliver clickable `file:///` links to the master MP4, editable `.aep`, `shots.py`, audit JSON, and decoded QA sheets/strips.

---

## 10-Point Release Gate

Every release must verify all 10 criteria from decoded files (never assume from code):
1. `totalErrors=0` in AE packaging log (and `linear_keys=0` for Mode B pure-AE builds).
2. Exact `1080x1920 @ 30/1 CFR`, exact frame count, `< 20 MB` file size.
3. Audio `mean_volume` between `-17` and `-14 dB`, `max_volume <= -1.0 dB`, `clipped_0db = 0`, and voiceover audibly verified clean.
4. Every photographic scene is separated into `>= 3` RGBA Z-depth layers entering **1-by-1** with real DOF (zero flat 1-layer zooms).
5. Zero harsh radial zoom-blur hard cuts (`overlaps` dual-scene blends used across transitions) and `frozen_runs_ge12f = []`.
6. Crisp editorial typography & animations verified visually (no skinny `Impact` extrusions, zero overlapping timeline/chart labels, generous margins inside cards/columns).
7. **Anti-Template Creative Originality Verified:** Unique Cold Open, unique Closing Bookend, `>= 5` distinct visual worlds/surface polarities, bespoke topic-native data/schematics, and ZERO cloned scene sequences or props from prior reels or reference landmarks.
8. Zero cut-off titles, zero head/card overlaps, zero Telea triangle inpaint wedges, and tip-locked marker alignment.
9. Native `30 fps` silky motion with `2x–4x` sub-frame motion blur (Mode A) or verified `15/10 fps` editorial cadence without jitter/flicker (Mode B).
10. All decoded QA contact sheets & motion strips visually inspected via `read_file` before delivery.
