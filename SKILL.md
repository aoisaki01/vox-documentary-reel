---
name: vox-documentary-reel
description: >-
  Produce studio-grade 9:16 vertical Vox / EarnEdits documentary reels end-to-end
  with cross-model consistency (Claude, Gemini, ChatGPT, Codex). Definitive v5.2
  Multi-Role Studio Architecture (5 accountable roles: Story Architect, Archival
  Researcher, Creative Director, 3D/Audio Engineer, Independent Reality-Checker QA
  Auditor) synthesizing ALL 11 Instagram @earn.edits/Vox reference reels equally —
  NEVER a single-reference or approved-episode template! Includes story-driven 3D staging,
  volumetric smoke, practical lighting, physical tactile archival artifacts (zero AI-slop
  dark CSS dashboards!), optional Galway-Edit 15fps/7.5fps pure-vertical word-by-word
  typography (galway_row, galway_pop, galway_cadence), GPU ModernGL 3D Diorama Engine
  (52 shaders kind=0..51, unified parametric post.frag opt_profile 0..3, aspect-locked
  text_fit(), all-11-ref lens.py primitives, curved_paper_draw deform.w=4), pre-flight
  Creative Plan validator (audit_creative_plan.py), un-gameable AST/pixel/audio
  STYLE_GATE auditor (render_pipeline.py check exiting non-zero on FAIL), dynamic AE
  2024 .aep packager, tone-matched dark documentary BGM + curated tactile foley mix,
  and Mode B headless AE archival collage.
---

# Vox Documentary Reel (`v5.2` — Multi-Role Studio Architecture × All 11 `@earn.edits` References × Zero-Slop Physical Archival Craft & Optional 7.5/15fps Galway Kinetic Typography)

Build complete, studio-grade `1080x1920 @ 30fps CFR` vertical documentary reels (`< 20 MB`, standard `38–55s` or extended deep-dive `65–105s` via tuned `--bitrate-k`) end-to-end. Engineered from forensic pixel, FFT, typography, and audio-stem audits of **ALL 11 `@earn.edits` / Vox Instagram reference reels** (`DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`, `DffBJweOo9e`, `DhXxC38INW1`, `Dd08TpPONpx`, `DYURMKHoayc`, `DezENZFuBDN`), `52` GPU shaders (`kind=0..51`), `4` parametric optical profiles, **8 headless AE 2024 builds**, and **25+ Block Hammer ID voice-over productions**.

> **ZERO-TEMPLATE & ANTI-LAZINESS CONSTITUTION (NON-NEGOTIABLE!):**
> 1. **ALL 11 References Are Equal Creative Pillars — NEVER Clone Any Approved Video:** NEVER build every video as a clone of only 1 or 2 references OR copy the scene order, props, typography, BGM, or layout of a previously approved episode (including `examples/archive/`)! Invent fresh staging, lighting, typography cadence, and visual metaphors tailored strictly to each new story.
> 2. **ZERO AI-Slop Dark CSS Dashboards & Crammed Red Pills:** NEVER build dark `#121418` Tailwind/SaaS UI cards, 2-column grid stat boxes, fake vector ECGs, or 30-character shiny red plastic pill tubes! Represent facts, forensics, timelines, and people through **real physical tactile artifacts**: fiber-grained scanned typescript papers, tilted taped press photos, matte archival prints swinging on physical nails, real newspapers, and real DSLR/press photography.
> 3. **Split Into 5 Accountable Studio Roles (`references/00-team-roles-and-self-prompt.md`):** Never let one rushed pass skip research, fake a plan, ignore layer QA, or rubber-stamp its own failing render.
> 4. **Two Hard Machine Gates Block Lazy / Slop Output:**
>    - **Pre-Flight Gate (`audit_creative_plan.py`):** Exits `1` before coding if `plan/creative_plan.json` lacks bright polarity contrast, real archival ratio, reference diversity, or motivated lighting/camera variety.
>    - **Post-Render Gate (`render_pipeline.py check`):** Exits `2` (`STYLE_GATE: FAIL`) on low sustained polarity contrast, weak/silent audio, stale unrendered `shots.py` edits, ignored `fade_out`, missing multi-plane 3D depth, static holds, low editorial device variety, or recycled textures!

---

## Progressive Disclosure Reference Map (Load Only What Your Active Role Needs!)

### Core v5.0 Studio Bibles (Read in Order per Role)
- **Role 0 — Team Roles, Subagent Delegation & Anti-Laziness Self-Prompts** → [`references/00-team-roles-and-self-prompt.md`](./references/00-team-roles-and-self-prompt.md)
- **Role 1 — Viral Storytelling, 100-Word Formula, Curiosity-Gap Hooks & Pacing** → [`references/01-storytelling-and-pacing-bible.md`](./references/01-storytelling-and-pacing-bible.md)
- **Role 1/4 — 4-Engine Voice-Over, Pause-Tightening & Beat-Synced Viral BGM Sidechain Mix** → [`references/voice-production-bible.md`](./references/voice-production-bible.md)
- **Role 2 — Real-Face Archival Priority, Watermark Stripping, Panoramic 3D Splitting & Esri Maps** → [`references/asset-generation-bible.md`](./references/asset-generation-bible.md)
- **Role 3 — Complete Measured Encyclopedia of ALL 11 `@earn.edits` Reference Reels** → [`references/02-all-8-references-encyclopedia.md`](./references/02-all-8-references-encyclopedia.md)
- **Role 3 — 28 Scene Archetypes × 12 Transitions × 6 Sampled Palettes** → [`references/scene-variation-cookbook.md`](./references/scene-variation-cookbook.md)
- **Role 3/4 — Typography Stack, `text_fit()`, 16 Kinetic Text Choreographies & From-Scratch Custom Formulas** → [`references/03-typography-and-font-bible.md`](./references/03-typography-and-font-bible.md)
- **Role 3/4 — 6 Motivated Lighting Modes, 4 Optical Profiles (`opt_profile 0..3`) & 8 3D Camera Moves** → [`references/04-lighting-camera-and-3d-bible.md`](./references/04-lighting-camera-and-3d-bible.md)
- **Role 3/4 — Story-Driven 3D Staging (Zero Random Wiggle!), 4 Smoke/Fog Recipes, Practical Spotlights & Signature VFX** → [`references/06-story-3d-smoke-lighting-vfx-bible.md`](./references/06-story-3d-smoke-lighting-vfx-bible.md)
- **Role 3/4/5 — Single-Source Numeric Parameters, Safe Zones & 10 Banned AI-Slop Patterns** → [`references/05-production-parameters-spec.md`](./references/05-production-parameters-spec.md)
- **Role 4 — Mode A GPU ModernGL Diorama Engine API (`kind=0..51`)** → [`references/diorama-3d-engine.md`](./references/diorama-3d-engine.md) + [`examples/api_cookbook_snippets.py`](./examples/api_cookbook_snippets.py)
- **Opt-In Mode B Only (Pure Headless AE 2024 15fps Paper-Cut)** → [`references/ae-headless-guardrails.md`](./references/ae-headless-guardrails.md) & [`references/animation-motion-bible.md`](./references/animation-motion-bible.md)

---

## The 6-Gate Multi-Role Production Workflow (Default = Mode A GPU 3D Hybrid)

### Gate 1 — Investigative Story, Verified Script & Audio Lock (**Role 1: `Story Architect`**)
1. Read `00-team-roles-and-self-prompt.md`, `01-storytelling-and-pacing-bible.md`, and `voice-production-bible.md`.
2. Fact-check every date, name, place, and figure BEFORE scripting. Write a tight **`95–135 word`** 3-act script (`135–165 WPM`, `6–12 w/sent` + punchy stingers, unanswered curiosity-gap Cold Open — NEVER spoil your hook in Line 2, NEVER write police-blotter/PSA tone!).
3. Generate VO via `python scripts/generate_vox_voice.py --engine <elevenlabs-v3|elevenlabs-v2|gemini-charon|gemini-puck> --text-file plan/script.txt --out-dir ./audio` (**NEVER `edge-tts`!**). Tighten any pause `> 0.35s` down to `0.24–0.32s` (`<= 16%` silence), verify `whisper_words.json` has `word_count > 0`, and listen via `read_file`.
4. Audition & scan RMS of a fitting **viral dark-documentary BGM**, align its **main drop dead-on the Act 2 turning point**, carve `900 Hz / 2.2 kHz` vocal pocket + `sidechaincompress` triggered by raw VO + `-100..-140ms` pre-cut foley whooshes, limit `<= -1.0 dB`, and listen to `audio/master_audio.wav` via `read_file`.

### Gate 2 — Creative Plan & Automated Pre-Flight Gate (**Role 3: `Creative Director`**)
1. Read `02-all-8-references-encyclopedia.md`, `03-typography-and-font-bible.md`, `04-lighting-camera-and-3d-bible.md`, and `05-production-parameters-spec.md`.
2. Author `plan/creative_plan.json` choosing:
   - `optical_profile`: `"clean_3d"` (`0`), `"halftone_45"` (`1`), `"dotmatrix_6px"` (`2`), or `"crt_grille"` (`3`)
   - `font_system`: 2–3 locked cohesive font roles
   - `9–14` distinct beats synthesizing techniques from **`>= 3` of the 8 IG references**, `>= 5` distinct visual worlds, **`>= 3` sustained BRIGHT archival/editorial beats** (each carrying a real visual artifact — NEVER blank `rules()+text` slides!), `>= 3` lighting moods, varied 8-move camera grammar, `>= 5` overlapping transitions, and a 100% original Cold Open & Closing Bookend!
3. **HARD MACHINE GATE (MUST EXIT `0` BEFORE ASSET GEN OR CODING!):**
   ```powershell
   python scripts/audit_creative_plan.py plan/creative_plan.json
   ```

### Gate 3 — Real-Face Archival Hunting & Multi-Plane 3D Splitting (**Role 2: `Archival Researcher`**)
1. Read `asset-generation-bible.md`. Prioritize **real archival photos, real faces, primary documents, and north-padded Esri satellite maps** (`fetch_esri_satellite_map.py map --no-labels --pad-frac 0.35`).
2. **BAN uncropped Indonesian news `og:image` banners** (`detikcom`, `ANTARA`) — crop cleanly free of every logo pixel BEFORE splitting!
3. Keep multi-person landscape archival photos at full panoramic width (`target_h = 1080`) and split via:
   ```powershell
   python scripts/split_diorama_layers.py scene --in assets/clean_photo.png --out-dir assets/layers --prefix s01 --cuts auto
   ```
4. **MANDATORY VISUAL QA:** Inspect EVERY auto-emitted `assets/layers/<prefix>_layers_qa.jpg` checkerboard via `read_file` — confirm zero `[LAYER_QA_WARN]` watermark-trap/empty warnings, zero decapitated heads, and real faces sharp on hero layers!

### Gate 4 — Code `src/shots.py`, Preview & Mandatory 3-Defect Self-Critique (**Role 4: `3D/Audio Engineer`**)
1. Read `diorama-3d-engine.md` and `examples/api_cookbook_snippets.py` (isolated syntax snippets only!).
2. Author `src/shots.py` obeying ALL v5.0 code laws:
   - Set `opt_profile` (`0.0..3.0`) matching `plan/creative_plan.json`.
   - Use **`text_fit()`** for ALL text (zero stretched spaghetti fonts, zero negative tracking on spaces).
   - Use built-in `lens.py` primitives across all 11 `@earn.edits` refs (`curved_paper_draw`, `arc_wipe_card`, `drip_wipe_card`, `wave_warp_card`, `feathered_plane`, `map_world_pt`, `rim_lit_layer3d`, `selective_color_layer`, `smoke_part_open`, `smoke_drift_layer`, `pendulum_hang`, `roaming_spotlight`, `museum_spotlight`, `flashbulb_orbs`, `loupe_callout`, `glass_glare_sweep`, `portal_frame_bloom`, `retro_wave_bg`, `yellow_tag_wipe`, `red_pen_oval`, `blur_scramble_title`, `ribbon_pill`, `slam_lockup`, `flat_pop_word`, `retro_card_pop`, `galway_slit_word`, `galway_pop`, `galway_row`, `galway_cadence`, `ghost_box_wipe`, `downward_plume_word`, `blur_wipe_pill`, `rgb_split_burst`, `leader_callout`, `typing_pill`, `focus_snap_word`, `underline_type_reveal`, `tape_callout_badge`, `block_caret_type`).
   - Honor `fade_out` in EVERY overlapped scene; keep 3D `cam()` silky `30 fps` + `4x` motion blur (`fast_windows`), reserving `q16()`, `q15()`, and `q75()` ONLY for 2D tactile print & stepped kinetic text accents; keep map pins inside the 3D map transform via `map_world_pt()`.
3. Run 3-second GPU preview across 24–32 frames (`render_pipeline.py qa ...`), stitch 2 contact sheets, inspect via `read_file`, and **explicitly list and fix your Top 3 weakest preview frames before full render!**

### Gate 5 — Full GPU Render, NVENC Release & Dynamic AE 2024 Packaging (**Role 4**)
```powershell
python scripts/diorama3d/render_pipeline.py render 0 <N> Film
python scripts/diorama3d/render_pipeline.py release --film assets/Film.mp4 --audio audio/master_audio.wav --out Master.mp4
python scripts/diorama3d/package_ae_project.py --film assets/Film.mp4 --audio audio/master_audio.wav --shots src/shots.py --out-aep Project.aep --run
```

### Gate 6 — Independent Adversarial QA Audit (**Role 5: `Reality-Checker QA Auditor` — Default: `REJECT`!**)
1. Run the un-gameable AST + pixel + audio + freshness gate (exits `2` on ANY failure!):
   ```powershell
   python scripts/diorama3d/render_pipeline.py check --mp4 Master.mp4 --shots src/shots.py --out-dir qa
   ```
2. Visually inspect **ALL** emitted artifacts via `read_file`: `qa/audit_sheet_01..03.jpg`, `qa/audit_transitions.jpg` (mid-overlap collision check!), `qa/audit_loupe_1to1.jpg`, AND listen to `audio/master_audio.wav` via `read_file`.
3. If ANY defect (watermark, blank text slide, text collision, font squish, drifting pin, dead silence, weak lighting, template cloning) is found, reject back to Role 4, fix, **re-render**, and re-run `check` until **`"style_gate": "PASS"` (exit `0`)** AND zero visual defects remain!
4. Deliver clickable `file:///` links to `Master.mp4`, `<Project>.aep`, `src/shots.py`, `qa/audit.json`, and decoded QA sheets/strips.
