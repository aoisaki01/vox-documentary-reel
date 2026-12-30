---
name: vox-documentary-reel
description: >-
  Produce studio-grade 9:16 vertical Vox / EarnEdits documentary reels end-to-end.
  Definitive standard (v3.6): Unified Hybrid Engine combining Real-Face Archival Priority
  & panoramic 3-5 plane 3D character dioramas (Depth-Anything-V2), R6-exact floating
  curved paper physics (deform.w=4), silky 30fps + 4x motion-blurred transitions
  (overlaps, curved arc wipes kind=41, OOF roll-tilts, curved torn-paper dissolves kind=38),
  soft UV edge-feathered wide maps (kind=40), global 45-deg 2.67px halftone + 16fps tactile
  print accents, strict Anti-Template Uniqueness Contract (100% original Cold Open, scene
  order, visual worlds & ending every reel across 28 archetypes & 41 shaders), beat-synced
  viral documentary BGM with sidechain vocal-pocket ducking, Block Hammer ID voice-over
  (ElevenLabs v3/v2 & Gemini Flash TTS + Whisper sync), and editable AE 2024 .aep packaging.
---

# Vox Documentary Reel (v3.6 — Definitive Hybrid Standard: Anti-Template Unique Visuals × Panoramic Real-Face 3D × R6 Curved Paper × Silky 30fps Transitions × 45° Halftone)

Build complete, studio-grade `1080x1920 @ 30fps CFR` vertical documentary reels (`< 20 MB`) end-to-end. Distilled from forensic pixel & audio-stem audits of **8 EarnEdits / Vox vertical reels** (`DhXxC38INW1`, `DffBJweOo9e`, `DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`), our **GPU Multi-Layer 3D Diorama + Tactile Halftone Print Engine** (`post_dhxx16.frag` + `41` shaders), **8 headless AE 2024 builds**, and **25+ Block Hammer ID voice-over productions**.

> **ZERO-TEMPLATE UNIQUENESS CONTRACT (RULE #1 — ABSOLUTELY NON-NEGOTIABLE!):**
> **Craft DNA is constant; visual structure MUST be 100% unique every single video!**
> - **NEVER** treat `examples/r6_shots_blueprint.py` or `examples/cebongan_v5_master_blueprint.py` as fill-in-the-blank templates!
> - **NEVER** copy-paste the same Cold Open, scene sequence, transition order, infographic layout, props, or Closing Bookend from a previous reel or from any of the 8 reference reels!
> - **EVERY new reel MUST invent from scratch:**
>   1. A **bespoke Cold Open** tailored exclusively to *this* story's hook.
>   2. A fresh rotation of **`>= 5` distinct visual worlds & surface polarities** picked from the [28-Archetype Cookbook](./references/scene-variation-cookbook.md) (plus 1–2 brand-new topic-native schematics/charts).
>   3. A fresh rotation of **`>= 5` distinct transition mechanics** from the 12-transition library (never the same transition chain twice).
>   4. A **story-resonant Closing Bookend** unique to *this* reel's emotional thesis.

> **UNIFIED HYBRID CRAFT PILLARS (v3.6 — CONSTANT QUALITY STANDARD):**
> 1. **Real-Face Archival Priority & Panoramic 3D Character Dioramas (`>= 60%` of scenes):** For real historical/news subjects, **ALWAYS prioritize authentic real faces & locations from public archival/news photos** (trimmed cleanly of corner logos; use generic silhouettes/avatars ONLY if real photos truly cannot be found!). Split full-width landscape photos into 3–5 RGBA Z-planes (`Depth-Anything-V2`) and stage them on wide panoramic 3D planes (`layer3d(..., aspect_w=9.6*(W/H), aspect_h=9.6)`) so 6-DOF cameras glide smoothly across real subjects without tight 9:16 face cropping.
> 2. **R6-Exact Floating Curved Paper Physics (`deform.w == 4`):** Floating newspapers, memos, transfer orders, and dossiers MUST use the subdivided `flex` mesh with **`deform.w = 4`** (persistent living breeze curl `>= 0.20` + damped spring `wob` + aerodynamic swoop + UV-locked Multiply yellow highlights directly inside `kind=14/15/38`) — **NEVER** a rigid flat rectangle (`deform.w = 1` decaying to 0)!
> 3. **Silky `30 fps` + `4x` Motion-Blurred 3D Cameras & 10/10 Transitions × `16 fps` Tactile Print Accents:** NEVER quantize 3D camera flights, curved paper swoops, or scene transitions down to bare 16fps without motion blur (makes transitions feel stiff!). Drive ALL 3D cameras, 1-by-1 layer entries, `14–22f` dual-scene `overlaps`, curved circular arc wipes (`kind=41`), OOF roll-tilts, and curved torn-paper dissolves (`kind=38` on `flex`+`deform.w=4`) at **silky native `30 fps` + `4x` sub-frame GPU motion blur (`fast_windows`)**, while applying **`q16(f)`** strictly to tactile 2D print accents (red pen ovals `kind=36`, crinkled puffs, live waveform `kind=37`, typewriter, grain `tm16`) + global 45° `2.67 px` halftone & `±1.7 px` chromatic fringe (`post_dhxx16.frag`)!
> 4. **Zero Hard Layer Edge Cuts:** Pad Esri satellite map bounding boxes generously north/south so pinned cities sit inside `y = 38–62%` of the `3200×2400` canvas (`> 1,000px` real terrain margin above tilted horizons), apply **`kind = 40`** (soft procedural UV edge-feather) on tilted maps & wide backgrounds, and keep `scale_mul >= 1.28` on all 3D BG planes. Never overlap translucent dossier cards mid-fade (`2×2` clean opaque gallery).
> 5. **Beat-Synced Viral Documentary BGM + Sidechain Vocal-Pocket Mix:** Audition (`read_file` audio) and scan BGM RMS energy so the track's intro build-up spans Act 1 and the **main viral orchestral/synth drop lands dead-on the Act 2 turning point**, carved cleanly at `900 Hz` & `2.2 kHz` with true `sidechaincompress` triggered by the raw voiceover (never double-stack BGM!).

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
3. Mix beat-synced documentary BGM (curated viral dark-documentary track or sub-bass drone aligned so the main drop lands on Act 2's turning point; carve `900 Hz` & `2.2 kHz` vocal pocket + `sidechaincompress` ducked under raw `voiceover_tight.wav`, NEVER double-stacking BGM!) + subtle anticipatory foley whooshes (`-100ms` to `-140ms`). Lock export master `mean -17..-14 dB`, `max <= -1.0 dB` true peak, `0` clips, and listen via `read_file` before muxing!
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
7. **Anti-Template Creative Originality Verified:** Unique Cold Open, unique Closing Bookend, `>= 5` distinct visual worlds/surface polarities, `>= 5` transition types, bespoke topic-native data/schematics, and ZERO cloned scene sequences, templates, or props from prior reels (`r6`, `cebongan_v5`) or reference landmarks.
8. **Real-Face Priority, Curved Paper & Zero Edge-Cut Integrity:** Authentic archival faces prioritized over avatars; floating documents/newspapers use R6 `deform.w=4` curved physics (`curl >= 0.20`); zero hard map/layer edge cutoffs (`kind=40` + north-padded maps + `scale_mul >= 1.28`); zero cut-off titles, zero translucent card overlaps, zero Telea triangle wedges.
9. **Silky `30 fps` + `4x` Motion Blur × `16 fps` Tactile Print Hybrid:** Native `30 fps` silky motion with `4x` sub-frame motion blur across all transitions/cameras/curved papers (`fast_windows`) paired with global 45° halftone + `16 fps` tactile print accents (`q16`), plus beat-synced single-BGM sidechain mix audibly verified via `read_file`.
10. All decoded QA contact sheets & motion strips visually inspected via `read_file` before delivery.
