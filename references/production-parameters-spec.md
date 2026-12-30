# Deterministic Production Parameters & Anti-Slop Spec (`v4.0`)

> **READ THIS BEFORE WRITING A SINGLE LINE OF `src/shots.py`!**
> This file exists so **ANY AI model** (Claude, Gemini, ChatGPT, Codex) produces the **exact same studio-grade Vox / EarnEdits visual craft, motion fluidity, contrast rhythm, and broadcast punch** — while keeping every video's narrative structure, opening, visual worlds, and closing **100% unique**.
> Every number below was calibrated from **8 Instagram EarnEdits/Vox reels** (`DhXxC38INW1`, `DffBJweOo9e`, `DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`), verified studio masters (`Bangladesh_Heist_R6`, `Lapas_Cebongan_V5`), and a forensic autopsy of common AI failure modes.

---

## 1. Hard Quantitative Budgets (Enforced by `render_pipeline.py check`)

| Parameter | Mandatory Target | Why It Fails If Ignored |
|---|---|---|
| **Resolution & Frame Rate** | `1080x1920 @ 30/1 CFR` | Mobile vertical native; silky 30fps 3D camera + 16fps tactile accents |
| **Total Scene Count (`sections`)** | **`9 – 14` distinct beats** for a `40–55s` reel (`1.8s – 5.2s` avg per beat) | `<= 5` scenes produces boring 8-second PowerPoint slideshows |
| **Max Hold Without Visual Shift** | **`<= 4.5s` (`135f`)** without a cut, rack-focus + prop entrance, or 3D scene change | Holding a single empty room for `6–8s` swapping text kills retention |
| **Surface Polarity Contrast (`luma`)** | **`max_luma >= 170`** AND **`(p95_luma - p10_luma) >= 75`**; include **`>= 3` bright paper/editorial scenes** (`luma 185–230`) interleaved between dark 3D dioramas (`luma 30–75`) | All-dark reels (`max_luma < 110`) look gloomy, flat, and amateur |
| **Dual-Scene `overlaps`** | **`>= 6` overlaps** (`14 – 22f` each) across the reel | Hard cuts or fade-to-black-void transitions feel stiff and broken |
| **4x Motion Blur (`fast_windows`)** | Cover **EVERY overlap, camera whip, and curved paper swoop** (`>= 8` windows) | Unblurred fast camera sweeps look synthetic and jittery |
| **Tactile Editorial Shaders (`kind=35..41`)** | Use **`>= 4` distinct editorial shaders** (`yellow_tag_wipe`, `red_pen_oval`, `curved_paper_draw`, `feathered_plane`, `arc_wipe_card`, `kind=37` waveform, `kind=38` tear, `kind=39` search ring) | Plain centered text over photos does NOT look like Vox / EarnEdits |
| **Real Human / Archival Subject Ratio** | **`>= 55%` of scenes** contain **real people, real archival faces/photos, real Esri maps, or bespoke data/evidence plates** — **ZERO empty AI rooms stamped `ILUSTRASI`!** | Empty classrooms/alleys/hospitals with `ILUSTRASI` feel like cheap stock slideshows |
| **Unique Asset / Prop Reuse Cap** | **Max `1x` per prop/room** (only the closing bookend may echo S01 in monochrome/re-staged form) | Reusing the exact same wall calendar or empty room 3–4 times looks lazy |
| **Audio Loudness & Peak** | **`mean_volume: -17.0 .. -14.2 dB`**, **`max_volume: -2.0 .. -1.0 dB`**, **`clipped_0db = 0`** | `-18.7 dB` mixes sound weak on mobile feeds; `0 dB` distorts |
| **File Size** | **`< 20.0 MB`** (target `15 – 18.5 MB`, NVENC VBR `2520k`) | Fast mobile playback & zero upload recompression crush |

---

## 2. Exact World-Space Coordinate & Safe-Zone System (`eye=(0,0,9), lens=1.875`)

At the default camera `cam()` (`eye=(0, 0, 9.0), target=(0, 0, 0), lens=1.875`):
- **Full visible viewport at `Z = 0`:**
  - Width: **`X ∈ [-2.70, +2.70]`** (`5.40` units total)
  - Height: **`Y ∈ [-4.80, +4.80]`** (`9.60` units total)
- **TikTok / IG Reels Safe Zone (NEVER place text or key faces outside this box!):**
  - Horizontal Safe Zone: **`X ∈ [-2.15, +2.15]`** (leaves `110 px` left/right margin!)
  - Vertical Safe Zone: **`Y ∈ [-3.05, +2.90]`** (avoids top status bar & bottom TikTok caption/UI overlay!)
- **Mandatory Text Backing Scrim (`soft`):** Whenever white/yellow typography sits over a detailed photographic 3D scene, place a subtle `soft(T(x, y, z-.04), w*1.5, h*2.8, '0a0c10', 0.58..0.72)` vignette behind it so text pops cleanly at mobile size.
- **Anti-Clipping Exit Rule:** When animating outgoing text/cards upward or sideways, ALWAYS fade alpha cleanly to `0.0` (`(1. - ex_u)`) BEFORE the element reaches `|Y| = 3.6` — **NEVER leave half-cut letters hanging off the top edge of the screen!**

---

## 3. Exact 3D Camera & Multi-Layer Depth Parameters

### A. 4-Layer RGBA Z-Plane Staging (`layer3d` + `stage_enter`)
NEVER zoom a single flat image! Every photographic 3D scene MUST use 3–5 separated RGBA layers (`scripts/split_diorama_layers.py`):

| Layer | `z_plane` | `scale_mul` (MANDATORY!) | `dof` (Idle → Rack Focus) | `stage_enter` Stagger & Offset |
|---|---:|---:|---:|---|
| **L1: Far BG / Sky / Wall** | **`-3.4` to `-3.2`** | **`1.28 – 1.32`** *(prevents edge reveal on roll!)* | `0.85 – 1.4` → `+2.0` | `st = cut_in`, `dur = 13..15f`, `z_from = -1.2`, `kind_id = 10` or `40` |
| **L2: Midground / Crowd / Doors** | **`-1.5` to `-0.4`** | **`1.10 – 1.18`** | `0.35 – 0.6` → `+1.5` | `st = cut_in + 5f`, `dur = 14..15f`, `y_from = -0.9`, `z_from = -1.0` |
| **L3: Hero Subject (Real Face / Character / Monument)** | **`+0.20` to `+0.45`** | **`1.06 – 1.10`** | **`0.0 – 0.15` (razor sharp!)** → `+1.0` | `st = cut_in + 10f`, `dur = 15..16f`, `y_from = -1.2`, `rx_from = -7°` |
| **L4: Hanging Lamp + Volumetric Cone** *(optional interior)* | **`+1.05` to `+1.25`** | `card(..., 'lamp_cut.png')` | `0.2 – 0.5` | `st = cut_in + 12f`, `y_from = +1.7`, `vol_beam(..., a=0.16..0.22)` |
| **L5: Extreme FG Bokeh (Iron Bars / Heads / Gavel / Desk)** | **`+1.85` to `+2.15`** | **`1.08 – 1.12`** | **`1.5 – 1.8` (creamy bokeh!)** | `st = cut_in + 15f`, `dur = 16f`, `z_from = +1.4`, `y_from = -1.4` |

### B. Wide Panoramic 3D Rule (For `16:9` / `3:2` Real News Photos)
When splitting a landscape real photo (`W × H`, e.g., 3 defendants sitting side-by-side):
- **NEVER crop to `9:16` before running `Depth-Anything-V2`!** Keep full landscape width (`target_h = 1080`).
- Pass **`aspect_w = 9.6 * (W / H), aspect_h = 9.6`** into `layer3d(...)`, and set `kind_id = 40` on `0_bg`!
- Camera panoramic orbit envelope: `eye_x = key(f, t0, -1.6, t_mid, 0.0, t1, +1.6)` with `target = (eye_x * 0.70, 0.02, 0.)` — glides smoothly across ALL subjects with ZERO exposed side/top/bottom edges!

### C. Continuous 6-DOF Camera Motion Envelope (Zero Frozen Cameras!)
Every 3D scene MUST animate continuous 6-DOF camera motion via `key()` (PCHIP smooth spline):
- **`eye_x`:** sweep `±0.50` to `±0.75` (portrait 9:16 scenes) or `±1.2` to `±1.8` (panoramic scenes)
- **`eye_y`:** subtle crane arc `+0.30` → `-0.18`
- **`eye_z`:** dolly push-in `9.6 → 7.0` OR crane pull-back `7.2 → 9.6`
- **`roll`:** gentle cinema roll `-3.8° → +2.8°` (keep `|roll| <= 4.5°` so BG `scale_mul=1.30` never exposes corners!)
- **`lens`:** subtle breathing zoom `1.875 * (1.03 + 0.10 * t)`

---

## 4. Exact Optical & Split-Clock Parameters (`post.frag` + `lens.py`)

`scripts/diorama3d/post.frag` is now **pre-configured out-of-the-box** with the unified optics (zero manual copying needed!):
- **Global 45° / 135° Halftone Dot-Screen:** `2.67 px` perpendicular (`3.77 px` diagonal pitch) over ALL scenes, maps, photos, and text ink.
- **Analog Print Chromatic Fringe:** `±1.7 px` cyan-left / red-right edge shift (`ca = 0.00165`).
- **16.00 FPS Stepped Organic Grain (`tm16`):** Always active automatically.
- **5 Built-In Editorial Strobe Modes (via negative `iris` for `1–2` exact integer frames `k = int(round(f))`):**
  - `iris = -1.0`: Solarize bright crimson/pink & cobalt negative (e.g., `k in (12, 13)`)
  - `iris = -2.0`: Deep blood-red monochrome flash (e.g., `k == 14`)
  - `iris = -3.0`: Dark negative paper invert (2f lead-in before cyan flash!)
  - `iris = -4.0`: Electric cyan-teal `#20FFD0` flash (2f peak!)
  - `iris = -5.0`: Bright inverted white paper flash (2f transition slam into curved newspaper!)

### Split-Clock Rule (THE SECRET TO SILKY TRANSITIONS × TACTILE PRINT FEEL!)
- **USE continuous float `f` (`30 fps` + `4x` motion blur in `fast_windows`):** ALL `cam()`, `layer3d()`, `stage_enter()`, `overlaps`, `curved_paper_draw()`, `arc_wipe_card()`, camera whips, and `kind=38` tear dissolves!
- **USE stepped `q16(f)` (`16.00 fps`):** ONLY tactile 2D print accents — `red_pen_oval()` (`kind=36`), crinkled paper puffs (`v3_crumple_0..3`), live audio waveform (`kind=37`), and typewriter text reveals!

---

## 5. Exact Floating Curved Paper & Transition Recipes (Built Into `lens.py`!)

### A. R6-Exact Floating Curved Paper (`curved_paper_draw()` — `deform.w == 4`)
**BANNED:** Drawing a newspaper, memo, or document as a flat `quad` or with `deform.w = 1` decaying to `0`!
**REQUIRED:** Call `curved_paper_draw(...)` from `lens.py` (uses `55×80` `flex` mesh + `deform.w = 4` + persistent `base_curl = 0.22` + damped spring `wob` + UV-locked Multiply yellow highlights in `kind=14/15` + optional `tear_mask` curved upward dissolve `kind=38`):
```python
nm, pa = curved_paper_draw(
    'news_plate.png', 4.08, 5.44, f, start_f=1048, end_f=1142,
    alpha=a_in * fade_out, kind_id=15, hi_val=max(0., min(3.0, (f - 1074) / 10.0)),
    tear_start=1114, tear_mask='v3_tear_mask.png', base_curl=0.22
)
```

### B. 6 Verified Transition Recipes (Rotate `>= 5` Different Types Per Reel — ZERO Fade-to-Black-Void!)
1. **Curved Circular Bottom-to-Top Arc Wipe (`arc_wipe_card`, `kind=41`):** Overlap `18–22f` (`overlaps`); incoming bright archival paper rises in a domed curve (`prog = mix(-0.05, 1.30, ease(f, a, b))`) directly over the live moving 3D scene!
2. **1-by-1 Staggered Dual-Scene 3D Overlap (`overlaps` `16–20f`):** Outgoing scene smoothly accelerates/defocuses (`fade_out = 1 - t_b*0.88`) while incoming scene's 4 RGBA layers enter staggered `5f` apart with `4x` motion blur!
3. **Curved Jagged Torn-Paper Upward Dissolve (`kind=38` ON `flex` + `deform.w=4`, `28f`):** Draw the NEXT scene's shared 3D helper directly UNDERNEATH the tearing curved newspaper (zero camera jump at the hand-off frame!).
4. **Velocity-Matched OOF Roll-Tilt (`overlaps` `18–20f`):** Outgoing bright paper rolls clockwise `0° → +22°` with `blur = 0.0085 * oof`; incoming dark scene fades in carrying `-28° → -2.5°` rotational momentum!
5. **Aerodynamic Curved Paper Lift-Off (`lift_start`, `20f`):** Floating document increases `curl` (`+1.40`) and lifts up-left while the incoming map or 3D scene glides cleanly underneath!
6. **2-Step Editorial Polarity Strobe (`iris = -3/-4` or `-1/-2` or `-5`, `2–4f`):** Land strictly on spoken impact syllables / scene transitions — NEVER use as a substitute for motion!

---

## 6. Explicit BANNED AI-Slop Patterns (Autopsy Lessons From Real Failures!)

**NEVER produce ANY of these — automatic rejection:**
1. **BANNED: Empty AI `"ILUSTRASI"` Rooms Recycling:** No empty classrooms, rainy alleys, empty hospital hallways, or empty courtrooms with `"ILUSTRASI"` stamped at the bottom! Prioritize real archival photos/faces, real Esri maps, real headlines, real human silhouettes/crowds, and bespoke editorial plates!
2. **BANNED: All-Dark Monotone Reels (`max_luma < 155`):** Never stay dark for 45 seconds! Inject `>= 3` high-contrast bright archival paper / cotton paper / yellow-tag / editorial worlds (`luma 190–230`) so every act pops visually!
3. **BANNED: Static Slideshow Holds (`> 4.5s` Swapping Plain Text Over Same Background):** If a scene lasts `> 4.5s`, it MUST execute a major visual evolution at its midpoint (e.g., rack focus + floating 3D Polaroid/dossiers, map-dive into real location, corridor → floating 3D X-ray schematic with spotlight cones).
4. **BANNED: Recycling the Same Prop (`3x–4x`):** Never use the same wall calendar, same phone mockup, or same room plate 3–4 times across one reel!
5. **BANNED: Stacked 4-Line PowerPoint Subtitles Over Empty Scenes:** Use Vox editorial typography (`blur_scramble_title`, glossy `ribbon_pill`, `yellow_tag_wipe`, `red_pen_oval`, `flat_pop_word`, `leader_callout`, and Fixed-3D scattered `italic` serif) — max `1–3` crisp lines per visual beat, never colliding with props or clipped at frame borders!
6. **BANNED: Fade-to-Black-Void Transitions:** Never fade a scene out to empty dark void before dropping the next prop from the top! Always bridge cuts via `overlaps`, `arc_wipe_card`, `kind=38` torn-paper dissolve, OOF roll-tilt, or strobe slams.
7. **BANNED: Hard Rectangular Layer / Map Edge Cutoffs:** Every tilted map MUST be north-padded (`pin y ∈ [38%..62%]`) and rendered via `feathered_plane()` (`kind=40`); every 3D BG plane MUST use `scale_mul >= 1.28`.
8. **BANNED: Weak Flat Audio (`mean < -17.5 dB`) or Unaligned Generic Synth Loops:** Use expressive narration + curated viral dark-documentary BGM whose drop lands dead-on Act 2's turning point + `900 Hz / 2.2 kHz` EQ carve + `sidechaincompress` ducking (`mean -17.0..-14.2 dB`, `max -2.0..-1.0 dB`).

---

## 7. Mandatory Pre-Flight Director Blueprint Table (Complete BEFORE Coding!)

Before generating assets or writing `src/shots.py`, write a **10–12 row table** verifying every parameter up front:

```markdown
| Beat | Frames (Dur) | Polarity | Real Subject / Visual World | Z-Planes / Props | Camera (x, y, z, roll) | Editorial Shader (`kind`) | Transition Out |
|---|---|---|---|---|---|---|---|
| S01 | 0..90 (3.0s) | DARK 3D | [Unique topic Cold Open — NEVER clone!] | 4L RGBA (-3.4/-1.4/+0.3/+2.1) | x:-.6->+.5, z:9.6->7.0, r:-3.5->+3 | `blur_scramble` + `ribbon_pill` + `iris=-1/-2` | `arc_wipe_card` (`kind=41`, 20f) |
| S02 | 90..165 (2.5s) | BRIGHT PAPER | Creased paper (`luma 215`) + key fact | 2D archival print + tactile ink | z:9.2->7.6, r:-2->+1.8 | `red_pen_oval` (`kind=36`, `q16`) | 3D zoom-through `overlap` (20f) |
| ... | ... | (Alternate!) | (>= 5 unique worlds, real faces, map, data!) | ... | ... | (>= 4 of `kind=35..41` + `curved_paper_draw`) | (>= 5 distinct transitions) |
```

Only proceed to asset creation & `src/shots.py` once your Blueprint Table passes **every budget in Section 1** and **zero violations in Section 6**!
