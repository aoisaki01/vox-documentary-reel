# Deterministic Production Parameters & Anti-Slop Spec (`v5.0`)

> **SINGLE SOURCE OF TRUTH:** Every numeric threshold below is synced **1:1** with **`scripts/audit_creative_plan.py`** (pre-flight gate) AND **`scripts/diorama3d/render_pipeline.py check`** (post-render gate, exits non-zero `2` on ANY failure!).

---

## 1. Hard Quantitative Budgets (Machine-Enforced!)

| Parameter | Mandatory Target | Automated Validator |
|---|---|---|
| **Resolution, FPS & Size** | `1080x1920 @ 30/1 CFR`, **`< 20.0 MB`** (target `15–18.5 MB`; for extended `65–105s` deep-dives requested by user, tune `release --bitrate-k 1320..1650` so output stays crisp and `< 20 MB`!) | `render_pipeline.py check` |
| **Scene Count (`sections`)** | **`9 – 15` distinct beats** (`1.5s – 5.5s` default; on extended `65–105s` deep-dives, `6–9s` beats MUST have explicit `midpoint_visual_shift` + lively 6-DOF velocity `eye_x ±1.2..2.2, eye_z 9.7→6.6, roll ±3.8°` + sweeping lights/`dust()` so `static_slideshow_holds_gt5s` stays clean!) | `audit_creative_plan.py` + `check` AST |
| **Sustained Polarity Contrast** | **`>= 2` sustained bright intervals (`>= 24` consecutive frames `>= 150` luma; target `>= 3` bright beats)** + `p95_luma >= 155` + `p95 - p10 >= 70` *(2f strobes DO NOT count!)* | `audit_creative_plan.py` + `check` |
| **Visual World & 8-Ref Breadth** | **`>= 5` distinct visual worlds** synthesizing techniques from **`>= 3` distinct IG references** out of all 8 | `audit_creative_plan.py` |
| **Multi-Plane 3D Depth** | **`>= 35–50%` of scenes** render **`>= 3` separated RGBA `layer3d()` Z-planes** (`BG Z=-3.4, scale_mul>=1.28`, `Mid Z=-1.2`, `Hero Z=+0.3, dof=0`, `FG Z=+2.1, dof=1.6`) | `check` AST + `split_diorama_layers.py` |
| **Dual-Scene `overlaps` & `fast_windows`** | **`>= 5` overlaps** (`14–22f`, every overlapped scene MUST use `fade_out`!) + **`>= 5` `fast_windows`** (`4x` GPU motion blur!) | `audit_creative_plan.py` + `check` AST |
| **Editorial Primitives / Shaders** | **`>= 4` distinct shaders/primitives** across `kind=12..46` & `lens.py` wrappers (`curved_paper_draw`, `arc_wipe_card`, `yellow_tag_wipe`, `red_pen_oval`, `feathered_plane`, `rim_lit_layer3d`, `selective_color_layer`, `drip_wipe_card`, `ghost_box_wipe`, `downward_plume_word`, `blur_wipe_pill`, `ribbon_pill`, etc.) | `check` AST (wrapper-aware!) |
| **Real Archival / Data Ratio** | **`>= 50–60%` of beats** anchored in real archival photos/faces, north-padded Esri maps, primary documents, or bespoke multi-element schematics (`<= 2` text-only beats max!) | `audit_creative_plan.py` |
| **Asset Reuse Cap** | **Max `2×` per non-paper texture** (only closing bookend may echo S01 in monochrome — NEVER `>= 3` scenes!) | `audit_creative_plan.py` + `check` AST |
| **Motion Vitality** | Zero `frozen_runs_ge12f`; `< 2` low-energy static holds (`> 5s` w/ `MAD < 1.35`); `median_mad >= 1.25` | `check` |
| **Audio Broadcast Spec** | `mean_volume ∈ [-17.4, -13.5] dB`, `max_volume ∈ [-2.6, -0.9] dB`, `clipped_0db = 0`, **`audio_silence_pct <= 22%`** (target `<= 16%`) | `check` |
| **Freshness Guarantee** | `Master.mp4` MUST be newer than `src/shots.py` (`mp4_older_than_shots_py == false`) | `check` |

---

## 2. World-Space Safe Zone & 4-Layer Z-Plane Constants (`eye=(0,0,9), lens=1.875`)

- **Full Viewport at `Z = 0`:** `X ∈ [-2.70, +2.70]`, `Y ∈ [-4.80, +4.80]`.
- **Mandatory Mobile Safe Zone (TikTok / IG Reels):** **`X ∈ [-2.15, +2.15]`**, **`Y ∈ [-3.05, +2.90]`**.
- **Typography Aspect Lock:** ALWAYS use `text_fit(m, st, h, max_w=4.15, ...)` — never guess raw `(w, h)`! Minimum height `h >= 0.22` (labels) / `>= 0.42` (headlines).
- **4-Layer Staging:**
  - `L1 Far BG`: `z = -3.4`, `scale_mul = 1.28..1.32`, `dof = 0.85..1.4`, `kind_id = 10` or `40`
  - `L2 Midground`: `z = -1.2..-0.4`, `scale_mul = 1.10..1.18`, `dof = 0.3..0.6`
  - `L3 Hero`: `z = +0.20..+0.45`, `scale_mul = 1.06..1.10`, `dof = 0.0..0.15` (sharp!)
  - `L4 Practical Lamp`: `z = +1.05..+1.25` (`vol_beam` + `lamp_cut.png`)
  - `L5 Extreme FG Bokeh`: `z = +1.85..+2.15`, `scale_mul = 1.08..1.12`, `dof = 1.5..1.8`

---

## 3. Ten Explicitly BANNED AI-Slop & Checklist-Gaming Patterns (Autopsy-Proven!)

1. **BANNED: Uncropped News `og:image` Watermark Banners:** NEVER scrape `<meta property="og:image">` from Indonesian news portals (`detikcom` neon bottom strips, `ANTARA` badges) without cleanly cropping out every logo pixel FIRST! `split_diorama_layers.py` automatically flags `[LAYER_QA_WARN] WATERMARK_BANNER_TRAP` if >55% of a layer sits in the bottom 18%.
2. **BANNED: Uninspected Broken Depth Splits:** ALWAYS inspect every `<prefix>_layers_qa.jpg` checkerboard via `read_file` — reject decapitated figures, empty watermark-only layers, or real faces trapped on blurry `0_bg`!
3. **BANNED: Empty AI `"ILUSTRASI"` Rooms & 4× Recycled Props:** Never pad a reel with 4 low-res empty rooms stamped `"ILUSTRASI"` or drop the exact same wall calendar/phone mockup 3–4 times!
4. **BANNED: Blank PowerPoint / Canva Text Slides:** Never game the bright-polarity quota with 5–6 empty cream slides containing only `rules()` + centered text! Every bright beat MUST feature a real visual artifact (curved newspaper w/ photo, Polaroid, overhead prop + waveform, data chart, dossier grid, or multi-node diagram).
5. **BANNED: Stretched Spaghetti Fonts & Fused Spaces:** Never pass raw guessed `(w, h)` to `text()` or apply negative tracking to space characters — use `text_fit()`!
6. **BANNED: Unanchored 2D Map Pins & Hard Map Edge Cuts:** Always fetch maps with `--no-labels --pad-frac 0.35`, render via `feathered_plane()` (`kind=40`), and draw pins/routes/rings via `map_world_pt()` **inside the 3D map transform BEFORE resetting `cam()`**!
7. **BANNED: Ignoring `fade_out`, Fade-to-Black-Void Cuts & Clipped Outgoing Text:** Every scene in `overlaps` MUST apply `fade_out`, transitions MUST bridge live scenes cleanly, and outgoing text MUST fade to `0.0` before crossing `|Y| = 3.5`.
8. **BANNED: `q16()` on 3D Cameras or Flat `deform.w=1` Newspapers:** Keep 3D cameras silky `30 fps`; render all floating newspapers/documents via `curved_paper_draw()` (`deform.w = 4`, `base_curl >= 0.20`).
9. **BANNED: Robotic `edge-tts`, Dead Silence (`> 22%`), Goofy Action BGM on Serious Cases & Lifeless Sub-Bass Hum:** Never bypass `generate_vox_voice.py`, never ship `14s` of dead air, never put theatrical/fun action-movie war drums on tragic real-world crime cases (match icy serious dread like *Alien or Cake?*), and prefer real curated tactile foley over harsh synthetic noise — plus vocal-pocket EQ + `sidechaincompress` + zero `loudnorm`-in-`amix` tail trimming!
10. **BANNED: Post-Render Unrendered Hacks or Metric-Gaming (`revise.py` Anti-Pattern):** Never add drunken `±24°` text rocking to fake `MAD`, and NEVER edit `src/shots.py` after rendering without re-rendering and re-passing `render_pipeline.py check` (exit code `0`)!
11. **BANNED: Dark Tailwind / CSS "AI Dashboard" Cards, Crammed Red Pill Tubes & Template Cloning (`v5.2`):** Never build dark `#121418` SaaS 2-column grid dashboards, fake SVG ECG boxes, or 30-char plastic red pills — use physical fiber-grained scanned archival papers, tilted taped photos, and swinging matte press photo prints! And NEVER clone a previously approved video as a fixed template — synthesize freshly from all 11 references and optional `7.5/15fps` Galway typography on every new story!
