# Approved Multi-Layer 3D Diorama Engine (`scripts/diorama3d/`)

> **USER-APPROVED DEFAULT VISUAL STANDARD (v3.2 — Anti-Template Creative Diversity Law):** Use this GPU ModernGL Multi-Layer 3D Diorama + After Effects 2024 Packager pipeline as the **default craft standard** for all new `9:16` documentary reels unless the user explicitly asks for 2D/15fps paper-cut archival collage (`Mode B`). **Craft quality is the constant; scene design, visual metaphors, openings, and endings MUST be 100% unique per story!**

Distilled from forensic dissection of **7 EarnEdits / Vox vertical reels** (`DffBJweOo9e`, `DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`) and validated across multiple distinct productions (`examples/r6_diorama_example.mp4`, `Lapas_Cebongan_V2_Master.mp4`).

---

## 0. Mandatory Anti-Template Creative Originality Law (CRITICAL!)

**NEVER treat `examples/r6_shots_blueprint.py` as a fill-in-the-blank template!** Reusing the same opening, scene sequence, props, or outro across different topics destroys Vox editorial authenticity.

- **WHAT TO KEEP CONSTANT (Craft Standard):**
  - Every photographic scene split into **3–5 separated RGBA Z-depth planes** entering **1-by-1** (`layer3d` + `stage_enter`) with real per-layer Camera DOF.
  - Smooth **12–20f overlapping dual-scene 3D blends** (`overlaps`) — zero harsh radial zoom-blur cuts.
  - Silky native **`30 fps` CFR** + `2x–4x` sub-frame GPU motion blur.
  - Crisp editorial typography & calibrated visual hierarchy (zero skinny `Impact` extrusions, zero overlapping labels).
- **WHAT MUST BE 100% ORIGINAL EVERY VIDEO (Banned Template Recycling):**
  1. **Unique Cold Open every time:** Never reuse spinning vault rings or the same hook gimmick twice. Invent a story-native Cold Open (e.g., 2×2 security CCTV monitor wall glitching to `SIGNAL LOST`, cloud-parting catastrophe, breaking 3-column press wall, vintage cutting-mat year fan, radar bunker alert, etc.).
  2. **Rotate >= 5 Distinct Visual Worlds & Surface Polarities per reel:** Pull fresh combinations from the [28-Archetype Cookbook](./scene-variation-cookbook.md) — never stay on dark photographic plates all reel! Alternate dark 4-layer dioramas ↔ bright tactile archival paper ↔ emerald baize felt ↔ Esri satellite tactical radar ↔ royal-blue CAD blueprints ↔ vivid yellow/charcoal 1-frame polarity punches ↔ bold 3-column color press walls ↔ Vox data-journalism charts.
  3. **Bespoke Topic-Native Infographics & Schematics:** Every reel must include at least **1–2 bespoke editorial visuals** designed specifically for that story's facts (e.g., live ticking digital stopwatch, rewinding horizontal date ruler + taped Polaroid, custom CAD architectural floorplan, animated horizontal Vox verdict/economic bar chart, 4-sheet forensic comet board).
  4. **Unique Closing Bookend & Outro CTA:** Never copy-paste the beige vintage CRT PC + green typing pill onto every reel! Invent a story-resonant closing image (e.g., sweeping 3D iron-bar shadows over monochrome landmark + frosted translucent glass pill `kind=34`, woven denim typography, orbital satellite pull-out, or editorial magazine cover).
  5. **Zero Recycled Props/People Between Topics:** Never drop cutouts, desks, rooms, or landmarks from a previous project (or from reference reels like `DffBJweOo9e`'s Moon) into an unrelated story.

---

## 1. Core Architectural Philosophy (Why R6 Works)

1. **Zero Flat 1-Layer Zooms:** Every photographic scene MUST be split into **3–5 genuine RGBA Z-depth planes** (`Far BG → Midground → Hero Subject → Foreground Occlusion`) so objects enter **1-by-1** with physical 3D parallax and real per-layer Camera Depth-of-Field (`dof` mipmap LOD).
2. **Zero Harsh Radial Zoom-Blur Cuts:** Never smash two hard-cut scenes together with `smear = 0.20` radial blur! Use **12–20 frame dual-scene overlap windows** (`overlaps = [(prev, next, a_f, b_f), ...]`) where the outgoing 3D scene smoothly recedes/defocuses while the incoming scene's separated layers enter **1-by-1 staggered by `4–6f`** (`stage_enter()`).
3. **Native Silky 30 fps + 2x–4x Sub-Frame Motion Blur:** Never chop smooth 3D camera flights down to 15 fps! Render native `30 fps CFR` with GPU sub-frame motion blur (`4` subsamples during fast camera/layer motion, `2` during calm holds).
4. **Reference-Exact `DffBJweOo9e` Typography & Animations:** Ban skinny `Impact` with deep grey 3D extrusions. Use the exact 6 font/animation primitives in `scripts/diorama3d/lens.py` & `studio.py`.
5. **Anti-Copycat Originality Rule:** NEVER clone signature landmarks from reference reels (such as the Moon from `DffBJweOo9e`'s Project A119). Always invent **topic-native 3D centerpieces** (e.g., brushed-steel vault lock rings, engraved bank granite ledger floor, architectural vault cyber-matrix rotunda).

---

## 2. Step-by-Step Production Workflow (Reusable on ANY Topic)

### Step A — Separate Every Scene Plate into 3–5 Independent RGBA Z-Layers
Run `scripts/split_diorama_layers.py` (`Depth-Anything-V2-Small` + halo-free Navier-Stokes BG inpainting) OR chroma-key isolated `#00FF00` cutouts (e.g., hanging pendant lamps):
```powershell
# Split any interior/city/tabletop photo into BG + 3 RGBA depth layers:
python "$skill/scripts/split_diorama_layers.py" scene --in plate_office.png --out-dir assets/layers --prefix office --cuts 34,86,196

# Split a multi-person RGBA team cutout into 3 staggered Z-depth rows (Lead / Mid / Back) WITHOUT chopping heads:
python "$skill/scripts/split_diorama_layers.py" team --in investigate.png --out-dir assets/layers --prefix inv
```

**Critical Layer-Separation Rules (Pitfalls Already Solved!):**
- **Never use flat depth thresholds on standing people:** `Depth-Anything-V2` slopes vertically (heads have lower uint8 depth than shoes). Always normalize depth per horizontal scanline (`split_diorama_layers.py team`) so heads, arms, and shoes stay intact on their exact Z-row.
- **Avoid bright Telea triangular wedges in BG pockets:** Always use Navier-Stokes inpainting (`INPAINT_NS`) + heavy `45–65px` Gaussian pocket smoothing + `0.62–0.72` pocket darkening (`smooth_bg_fill`), or clean studio gradient synthesis behind isolated monitors/CRTs.
- **Zero Frame-0 Black & Zero Hard-Cut Shutter Ghosting:** Always pre-roll the very first scene's initial layer entry (`st = -6, -2, ...`) so frame `0` opens directly on rich visuals (`dark_frames = []`). Inside any 1-frame hard polarity cut (`if fi < 943: ... elif fi < 965: ...`), branch on **`fi = int(round(f))`** (integer frame) instead of float `f` so 4x sub-frame motion-blur subsamples (`f ± 0.21`) NEVER double-expose two opposing text cards across a hard cut!
- **Visually inspect EVERY extracted layer** on a checkerboard QA contact sheet via `read_file` before rendering!

### Step B — Place Layers on Standard Z-Depth Planes (`layer3d` + `stage_enter`)
At default camera `eye=(0, 0, 9), lens=1.875`, `layer3d(tex, z_plane, ...)` automatically compensates scale by `(9 - z_plane) / 9` so settled layers align 1:1 while camera motion & staggered entries produce huge physical parallax:

| Plane Role | Recommended `z_plane` | Stagger Delay | Default `dof` LOD | Entrance Offset (`stage_enter`) |
|---|---|---|---|---|
| **Layer 1: Far BG / Sky / Chalkboard** | `-3.8` to `-2.6` | `+0f` (at `cut - 4f`) | `0.8 – 1.2` | `z_from=-1.2, y_from=+0.2` |
| **Layer 2: Midground (Skyline / CRT / Analysts / Table)** | `-1.8` to `-0.35` | `+4f` to `+6f` | `0.2 – 0.6` | `z_from=-1.2, y_from=-1.1, rx_from=-8°` |
| **Layer 3: Hero Subject (Printer / Tower / Lead Person / Lamp)** | `+0.25` to `+0.85` | `+9f` to `+12f` | **`0.0` (tack sharp!)** | `z_from=+0.8..-1.3, y_from=-1.5` (or `+1.8` for ceiling lamp) |
| **Layer 4: Extreme Foreground Occlusion (Desk / Rooftop / Gambler / Keyboard)** | `+1.45` to `+2.25` | `+14f` to `+18f` | **`1.5 – 2.0` (creamy bokeh!)** | `z_from=+1.4, y_from=-1.6` |

### Step C — Author an Original `src/shots.py` with Dual-Scene `overlaps` & Story-Bespoke 3D Worlds
Every project defines `sections` and `overlaps` in `./src/shots.py` (reference [`examples/r6_shots_blueprint.py`](../examples/r6_shots_blueprint.py) and [`examples/cebongan_v2_shots_blueprint.py`](../examples/cebongan_v2_shots_blueprint.py) ONLY as API syntax examples showing two completely different visual worlds — NEVER clone either scene sequence!). Mix and invent fresh combinations across our **12+ 3D Diorama Techniques**:
- **4-Layer Staggered Photographic Dioramas:** `Far BG → Mid → Hero → FG Occlusion` entering 1-by-1 over a `14–18f` overlap window with real camera parallax & selective-color desaturation ramps.
- **Multi-Monitor 3D CCTV Quad Wall (`kind=31`):** 4 staggered 3D security monitors in green phosphor night-vision glitching sequentially to snowy `SIGNAL LOST` while camera dives into the live feed.
- **Archival Bright-Paper Rewinding Timeline + Taped Polaroid:** Hard vertical slide-up polarity flip to warm drafting paper + horizontal S-curve date-axis rewind + 3D dropping Polaroid linked by crimson pushpin & string.
- **Emerald Baize Felt Evidence Table + 4-Dossier 3D Fan + Multiply Highlight (`kind=35`):** Asymmetric horizontal slide onto emerald felt, 4 manila dossiers fanning across Z-planes, parting cleanly for an official document swept by dry-edge yellow highlighter.
- **3D Tilted Esri Satellite Terrain + Tactical Radar Sweep (`kind=32`) + 45° Aerial PiPs:** Full-bleed real Esri mosaic + rotating green→crimson radar rings + glowing 3D geodesic route (`kind=22`) + angled white/red-bordered aerial inset zooms.
- **Royal-Blue 3D Architectural CAD Blueprint (`#092398`):** 3D drifting blueprint grid + floating white-line CAD schematic hovering above the grid with pulsing crimson alert beacon.
- **1-Frame Polarity Slit-Mask Punches:** Vivid yellow paper ↔ charcoal ↔ deep oxblood hard cuts on spoken syllables with halftone offset shadows and sweeping ink underlines.
- **3-Column Color Press Wall → 4-Sheet Forensic Comet Board (`kind=33`):** 3 vertical color-blocked columns unfolding into 4 dark-slate forensic sheets orbited by glowing perimeter comet trails.
- **Vox Data-Journalism 3D Bar / Timeline Chart Overlay:** Selective-color desaturation ramp on a 4-layer photographic diorama behind a clean dark-card horizontal bar chart with vertical gridlines and animated proportional bars.
- **90° Floor-to-Wall 3D Pitch-Up / War-Room Lamp Pull-Back (`kind=29`) / Fixed-3D-World Scattered Serif Fly-Back:** Available when naturally motivated by the story (use sparingly — never repeat the same signature move in back-to-back reels!).
- **Bespoke Closing Bookends (`kind=34` Frosted Glass Pill / Sweeping Shadows / CRT Pull-Back):** Always match the ending visual world to the story's emotional thesis!

---

## 3. Exact `DffBJweOo9e` Typography & Animation Helpers (`lens.py`)

| Helper | Exact Windows Font | Exact Animation Behavior |
|---|---|---|
| `slam_lockup(m, l1, l2, sub, ...)` | `PragmaticaBlackObl.otf` (fallback `FRAHVIT.TTF`) | Unified 2-line wide oblique 3D slam (`2.25x → 1.0x`) + crimson glow + tracked small subtitle below (NO slow letter flipping!). |
| `ribbon_pill(m, s, w, h, f, start_f, ...)` | `NeueHaasGrotDisp-95Black-Trial.otf` | Glossy crimson pill (`kind=12`) stretches open horizontally from narrow sliver (`0.14x → 1.0x`) while letters sweep L→R with white light-blur trail. |
| `flat_pop_word(m, word, w, h, c, f, start_f)` | `FRAHV.TTF` (Franklin Gothic Heavy) | Surface-textured paper-grit ink (`kind=24`) popping smoothly word-by-word (`1.22x → 1.0x`, `7f`), zero grey 3D extrusion sides. |
| `retro_card_pop(m, lines, w, h, f, start_f)` | `COOPBL.TTF` (Cooper Black) | Textured amber/orange rounded card with crisp thin white rim (`kind=27`) expands explosively from tiny rect (`0.16x → 1.0x`) + word-by-word pop. |
| `text(..., font='italic', kind_id=0)` | `timesi.ttf` (Times New Roman Italic) | Soft white bloom halo (`glow`) pinned at fixed staggered 3D `(X, Y, Z)` coordinates while camera flies back & rolls. |
| `typing_pill(m, 'ixtaworks', w, h, ...)` | `arialbd.ttf` | Neon-green pill (`kind=12`) stretches open horizontally then types characters 1-by-1 with real blinking vertical cursor `|`. |

---

## 4. Complete Shader `kind` Reference (`scene.frag`)

- `kind=3`: Radial soft glow / starfield dust particle
- `kind=5`: Realistic 3D Blue Earth with procedural clouds & atmospheric limb scatter
- `kind=7 / 8`: 3D spinning casino poker chip face & striped edge
- `kind=10 / 11 / 23`: Backdrop, lit cutout, and **multi-plane 3D RGBA diorama layer** (clean silhouette alpha + `rack` mipmap DOF + `bw` desaturation + cinema tint)
- `kind=12`: Glossy beveled 3D rounded pill with animated diagonal specular sweep & crisp bright rim
- `kind=14 / 15`: 3D curved SWIFT slip & newspaper (`deform.w=4` cylindrical flex + yellow highlight sweep)
- `kind=16`: Curved glowing blue CRT monitor glass + scanlines
- `kind=20`: Tip-locked yellow highlighter sweep over document strip
- `kind=22`: Glowing 3D geodesic flight route over Earth
- `kind=24`: `DffBJweOo9e` paper-grit flat editorial typography + light-sweep sheen
- `kind=25`: Dark engraved central bank granite/ledger 3D floor (for 90° Floor-to-Wall Pitch-Up!)
- `kind=26`: Rotating 3D brushed-steel vault lock rings with glowing status ticks
- `kind=27`: Retro textured amber/orange rounded card with crisp thin white rim
- `kind=28`: Crimson dashed-border retro framing card
- `kind=29`: Volumetric downward overhead lamp light-beam cone
- `kind=30`: Architectural bank vault cyber-matrix rotunda backdrop
- `kind=31`: Live green-phosphor night-vision CCTV monitor feed + scanlines + morphable snowy static (`strength=0..1` → `SIGNAL LOST`)
- `kind=32`: Tactical rotating radar sweep ring + concentric range ticks & crosshair (ideal over 3D Esri satellite terrain!)
- `kind=33`: Glowing 3D orbiting perimeter comet border trail (`focus=0..1`) for forensic evidence boards
- `kind=34`: Sleek frosted translucent glass pill with organic frost noise, crisp highlight rim, and moving diagonal sheen (minimalist editorial CTA/outro!)
- `kind=35`: Multiply-style dry-edge yellow highlighter stroke (`strength=0..1` horizontal reveal) over official documents & memos
- `kind=36`: Hand-drawn rough red pen 1.18-loop oval circle (`DhXxC38INW1` `Trim Paths` oval around dates/names!)
- `kind=37`: Live animated 16fps stepped editorial audio waveform (`strength=0..1` horizontal reveal above overhead tape props!)
- `kind=38`: Jagged torn-paper upward dissolve (`photo` = torn-paper heightmap, `strength=0..1.1` reveals live scene underneath with deckled fiber edge; draw on `flex` mesh with `deform.w=4` to preserve living curved paper physics right through the tear!)
- `kind=39`: Translucent crimson search zone circle with animated dashed white perimeter
- `kind=40`: **Soft procedural UV edge-feathered 3D map / wide panoramic BG plane** (`strength` = feather margin, default `0.085`, supports `rack` DOF + `bw` desat — guarantees ZERO hard horizontal or diagonal layer cutoffs!)
- `kind=41`: **Curved circular bottom-to-top arc wipe mask** (`strength = -0.05..1.30`, luminous subtle paper rim — recreates `Dg2JFOSIKPd` & `Dgm-Q8youTK` organic curved sweeps over live 3D overlaps!)

## 4B. Unified Hybrid Default (v3.5): Silky 30fps Panoramic Real-Face 3D × R6 Curved Paper × 16fps Tactile Halftone

**NEVER sacrifice silky 3D transitions/curved paper for 16fps choppiness, and NEVER sacrifice real archival faces or halftone texture!** Fuse ALL pillars (validated in [`examples/cebongan_v5_master_blueprint.py`](../examples/cebongan_v5_master_blueprint.py)):
1. **Copy `scripts/diorama3d/post_dhxx16.frag` → `./src/post.frag`:** Activates global **45° / 135° `2.67 px` perpendicular (`3.77 px` diagonal) halftone dot-screen** over ALL layers & ink, **±1.7 px cyan/red analog print chromatic aberration**, **16 fps stepped film grain (`tm16`)**, and **5 negative-`iris` 1-step strobe flashes** (`-1` solarize red/cobalt, `-2` blood-red monochrome, `-3` dark negative paper invert, `-4` electric cyan `#20FFD0`, `-5` inverted white flash).
2. **Split Clock Architecture (Zero Stiff Transitions!):**
   - Drive **ALL 3D cameras, 3D layer entrances, `overlaps` (`14–22f` across 8–9 transitions), curved arc wipes (`kind=41`), OOF roll-tilts, curved torn-paper dissolves (`kind=38`), and R6 `deform.w=4` floating papers** at **silky native `30 fps` + `4x` GPU sub-frame motion blur (`fast_windows`)**.
   - Reserve **`q16(f)` (`16.00 FPS`)** strictly for tactile 2D editorial print accents: hand-drawn red pen ovals (`kind=36`), crinkled paper puffs (`v3_crumple_0..3`), live audio waveforms (`kind=37`), typewriter characters, and stepped film grain!
3. **Real-Face Archival Priority & Wide Panoramic 3D Splitting:**
   - Always search & extract real documentary faces/photos first (cleanly cropped free of corner agency logos); use silhouettes/avatars ONLY when real photos truly do not exist.
   - Never crop `16:9`/`3:2` multi-person archival photos into skinny `9:16` strips before splitting — run `split_diorama_layers.py` at full landscape aspect and pass `aspect_w = 9.6 * (W/H), aspect_h = 9.6` to `layer3d()` so 3D cameras pan smoothly across every real face with zero exposed edges!
4. **R6-Exact Floating Curved Paper Physics (`deform.w == 4`):**
   - Draw floating transfer orders & newspapers on the `55×80` `flex` mesh with `deform = (curl, 0.22*wob, 0.28 + 1.38*wob, 4)` keeping persistent living `curl >= 0.20` (NEVER flat `0.0`!), UV-locked Multiply yellow highlights baked directly into `kind=14/15/38`, and R6 `lenshit()` highlight glints!
5. **Zero Hard Layer Edge Cuts:**
   - Pad regional Esri satellite maps generously north/south (`Kartasura` around `y = 42%` of `3200×2400`, >1,000px terrain above!) and render with `kind=40` soft UV edge-feather + `scale_mul >= 1.28` on all 3D BG planes. Stage multi-card dossiers in a crisp opaque `2×2` gallery (zero translucent card bleed!).

---

## 5. Fast GPU Preview, Full Render, Decoded QA & Headless AE 2024 Packaging

```powershell
# 1. 3-second GPU QA stills across all scenes & overlap transitions (inspect via read_file!)
python "$skill/scripts/diorama3d/render_pipeline.py" qa 22 54 62 95 178 456 488 756 956 1168 1264 1345 1546 1632

# 2. Full 1080x1920 @ 30fps GPU render with 2x-4x sub-frame motion blur (~40s on RTX 3060!)
python "$skill/scripts/diorama3d/render_pipeline.py" render 0 1650 Film

# 3. GPU NVENC VBR master (< 20 MB) + broadcast peak limiter (<= -1.0 dB) + decoded pixel/audio audit
python "$skill/scripts/diorama3d/render_pipeline.py" release --film assets/Film.mp4 --audio assets/master_audio.wav --out Master_3D.mp4
python "$skill/scripts/diorama3d/render_pipeline.py" check --mp4 Master_3D.mp4 --out-dir qa

# 4. Package editable After Effects 2024 project (14 precomps + cut markers + optional caption track)
& 'C:\Program Files\Adobe\Adobe After Effects 2024\Support Files\AfterFX.com' `
  -noui -m -s "$.evalFile('C:/path/to/Build_Master.jsx');"
```
