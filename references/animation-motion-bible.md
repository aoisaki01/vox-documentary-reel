# Animation, Motion, Lighting & Sound Bible (6-Video + Rev07 Synthesis)

Distilled from forensic audits of 6 vertical EarnEdits/Vox reels (`DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`) and calibrated through 7 headless AE 2024 revisions (`rev01`–`rev07`).

---

## 1. Speed-Graph & Motion Physics (Zero Linear Keys!)

Never leave AE keyframes linear or at weak default `33%` ease. Every animation uses `scripts/ae_motion_lib.jsxinc`:

| Motion Archetype | Helper / Settings | Exact Ease (`out` from k1 → `in` to k2) | Motion Blur | Where Used |
|---|---|---|---|---|
| **Cinema S-Curve Move** | `setKeys(prop, ts, vs, 74, 74)` | `74%` out → `74%` in | `true` (camera/plates) | Pans, zooms, fades, lens rack-focus, vignette transitions |
| **Galway Kinetic Pop / Card Settle** | `setGalwayExpoOut(prop, t0, t1, v0, v1)` | `12%` out → `92%` in (`6f = 0.20s`) | **`false`** (crisp text/cards!) | `S07` polarity words, `S04` 10fps collage card settle, `S04` headline drops, brush trims |
| **Continuous Multi-Waypoint Camera** | `pan()` / `zoom()` / `track()` | Stops `70%` Easy Ease; pass-through waypoints `52%` continuous velocity (`openIn`/`openOut` > 0 across whip cuts!) | `true` (`172°` shutter) | Skyline dive-out, Esri satellite flight sweeps, timeline pan, portal zoom |
| **WhipOut → WhipIn Cut Handoff** | Exit `openOut = 1.8–2.25` → Entry `openIn = 1.6–1.85` | Peak velocity sits *right across the cut frame* + `direct()` blur peaking at cut | `true` | `S01→S02`, `S03→S04`, `S04→S05`, `S08→S09`, `S09→S10` |
| **Polarity / Strobe Instant Switches** | `setKeys(..., undefined, undefined, true)` (`HOLD`) | Instant 1-frame snap | — | Yellow ↔ dark paper flips, 1f `#140DFA` blue flash, halftone/vignette per-scene opacity |

### Rig Separation Rule (Never Fight Camera & Drift!)
Separate continuous micro-drift or impact jolts from main camera keyframes using a 2-tier Null parent chain:
- **2D Rig:** `Impact_Or_Drift_Null` (parent, `Anchor=[540,960], Position=[540,960]`) → `Camera_Rig` (child, keyed with `pan`/`zoom`/`rot`).
- **True 3D Camera Rig (`make3DCamRig`, Preferred for Depth & Dynamic Camera Moves!):**
  - `Cam3D_Drift` (`3D Null`, continuous breathing sway via `camHandheld3D`) → `Cam3D_Rig` (`3D Null`, keyed 6-DOF via `camOrbit3D`) → **One-Node `Cam3D`** (`addCamera`, `autoOrient = NO_AUTO_ORIENT`, `Zoom = 1200`, `Position = [540, 960, -1200]` so `Z = 0` renders at exact `100%` scale!).
  - **Real Multi-Plane Z-Parallax:** Place BG walls at `Z = +200..+320` (use `set3D(lyr, +260, ..., 1200)` to auto-compensate scale!), Hero subject at `Z = 0`, Floating Titles/Cards at `Z = -120..-200`, and Blurred Foreground Occlusion silhouettes at `Z = -280..-380`.
  - **6 Dynamic 3D Camera Archetypes (Rotate Across Every Reel!):**
    1. **3D Drone Terrain / Map Flyover:** Tilt Esri satellite map or blueprint grid (`X-Rot = -26°..-36°`), fly `Cam3D` low across cities with synchronized Pitch (`X`), Bank (`Z-Roll ±8°`), and Z-altitude sweeps!
    2. **3D Tabletop Pitch-Down Sweep:** Start high angled over a flat baize/mahogany evidence table (`X-Rot = +16°`, `Z = +120`), swoop down into a tight low-angle close-up (`X-Rot = -8°`, `Z = -320`, `Y-Rot` orbit) over highlighted documents.
    3. **3D Multi-Plane Parallax Orbit:** Orbit `Y-Rot (-10° → +10°)` + Dolly `Z (0 → -220)` + gentle Dutch Roll (`Z-Roll ±4°`) across 3 separated Z planes (BG + Hero + Foreground Title/Silhouette) — creates unmistakable cinema depth!
    4. **3D Card / Print Swing-Drop (`add3DCardFlip`):** Archival photos, newspapers, and PiPs flip/swing into frame along `X-Rot` (`35° → -4°`) and `Y-Rot` (`-35° → +6°`) with Galway `ExpoOut` (`12/92`).
    5. **3D Optical Rack-Focus (`enableDOF = true` + `camRackFocus3D`):** Real shallow camera DOF (`Aperture = 50–85px`) pulling focus smoothly from a foreground document (`Focus = 980`) to a background hero (`Focus = 1380`).
    6. **3D Crane Pull-Back & Orbit Outro:** Start tight on a vintage CRT screen (`Z = -380`, `Y-Rot +9°`, `X-Rot -8°`) and glide smoothly back into a centered full-desk reveal while a frosted-glass pill hovers closer in foreground Z-space (`Z = -210`).
  - **CRITICAL AE 3D Rule:** Always place 2D Adjustment Layers (`direct()`, `addAdj()`) strictly at the **TOP** of each scene precomp (above all 3D layers & `Cam3D`) — placing a 2D adjustment layer *between* 3D layers breaks AE Classic 3D camera rendering!

---

## 2. Cadence Architecture (`~15 fps` Artisanal + `10 fps` Collage Inside `30 fps CFR`)

Render `Main` at **`30.0 fps CFR`** (exact Whisper caption beats & audio sync), and control motion feel via `ADBE Posterize Time` adjustment layers placed **above** scene precomps (so precomps compute lush `172°` shutter motion blur *before* frame stepping):
- **Master Editorial Cadence (`15 fps`, on-2s):** `S01..S03`, `S05..S12` — cohesive, tactile documentary rhythm without dizzy high-frequency jitter. Even frames (`f % 2 == 0`, e.g., `f0594` blue flash) land cleanly on exact integer `15 fps` ticks!
- **Tactile Collage Stop-Motion (`10 fps`, on-3s):** `S04` 19-card dossier board (`240..312`), stepping smoothly back to `15 fps` for the `S04→S05` WhipOut (`312..320`).
- **Live Caption Pills (`PC_Global_Caption_Pills`):** Placed **ABOVE** `Cadence_15fps_*` and `Global_Peripheral_Lens_Blur` so every spoken word hits on its exact frame and stays razor legible.

---

## 3. Global Optical Look: Radial Peripheral Lens Blur + Halftone + Zero-Jitter Paper

Apply this exact top-of-`Main` optical finishing stack across all documentary scenes (`S01..S11`, ending before UI demo `S12a`):
1. **Rock-Steady Paper Substrates:** Zero `random()` boil expressions; gentle `103% → 105%` slow drift only. Zero `ADBE Noise2` per-frame flicker.
2. **45° Global Halftone Overlay (`tex_halftone_oval.png`, `Multiply`):** `66%` on bright storm skies (`S01`), `54%` on warm clouds (`S02`), `28%` on bright white paper (`S03`/`S04`), `32–38%` on maps, dark paper, and yellow polarity scenes (`S05..S11`).
3. **`Global_Peripheral_Lens_Blur` Adjustment Layer (`0..1064`):**
   - `ADBE Gaussian Blur 2` (`Repeat Edge Pixels = 1`), `24px` (`S01–S03`), `15px` (`S04` so outer portraits remain legible), `22px` (`S05–S11`).
   - **Inverted 4-Point Bezier Oval Mask** centered `[540, 960]`, radii `rx = 345, ry = 550`, `inverted = true`, **`Mask Feather = [245, 290]`**. Keeps center `~690x1100` 100% tack-sharp while perimeter corners melt into creamy shallow-DOF bokeh!
4. **`Global_Optical_Vignette` Adjustment Layer (`0..1064`):**
   - `ADBE Exposure2` (`-0.55 EV` on moody scenes; `-0.28..-0.30 EV` on light/yellow paper) with inverted Bezier oval mask (`rx = 370, ry = 600`, `inverted = true`, `Mask Feather = [285, 340]`).

---

## 4. Signature VFX & Impact Mechanics

### A. Structural Impact Turbulence (`S01` Plane Strike / Explosions)
Never use small high-frequency `Turbulent Displace` (`Size < 80`, `Amount > 40`) — it turns straight architecture into wavy underwater noodles. Use **large-wavelength structural shockwave distortion** + a gentle damped `15 fps` camera thump (`11px`, never frantic `24px` buzz-shake):
- **On hero plate (after `ADBE Tile`):** `ADBE Turbulent Displace`: `Size = 175`, `Complexity = 1.5`, `Amount = [t0-1: 0, t0+1: 24, t0+4: 15, t0+8: 6, t0+14: 0]`, `Evolution = posterizeTime(15); time * 320;`.
- **Localized Shockwave Adj Layer (`t0-1..t0+20`):** `addTile` + feathered oval mask centered on impact (`rx=290, ry=350, feather=[135,135]`) + `ADBE Turbulent Displace` (`Size = 145`, `Complexity = 1.4`, `Amount = [0 -> 18 -> 10 -> 3 -> 0]`).
- **Paired Flash & Radial Pulse:** 9-frame crimson `ADBE Tint` + `Overlay` solid burn + `CC Radial Fast Blur` (`0 -> 30 -> 12 -> 0`) + `ADBE Optics Compensation` (Reverse Lens, `0 -> 42 -> 12 -> 0`).

### B. Galway Slit-Mask Vertical Polarity Typography (`S07` & Full-Screen Impact Statements)
Replace flat cuts or ugly horizontal smear with **pure-vertical Galway kinetic type** (`galwayWord()`):
- Invisible horizontal baseline slit matte (`W x 110` centered `[540, 954]`, `TrackMatteType.ALPHA`).
- Word slides **purely vertically bottom-to-top** (`[540, 1044] → [540, 960]` over `6f = 0.20s`) via `setGalwayExpoOut` (`12% out / 92% in`) + `3f` opacity fade, `motionBlur = false`, zero scale bounce!
- Dark-on-yellow words carry a synchronized halftone-dotted offset shadow (`tex_halftone_dots_full.png` `Multiply` `64%`, alpha-matted to blurred offset text gliding up in lockstep).
- Yellow-on-dark polarity words carry warm `ADBE Glo2` (`thresh 0.46, rad 26, int 0.72`).
- When the *same* word flips polarity (`never` yellow → dark), hold its position in place for an instant visual punch rather than re-sliding.
- Finish the climactic word (`again.`) with a `24`-segment sinusoidal Galway rough ink brush underline (`ADBE Roughen Edges` `Border 2.2, Scale 24`, `Trim Paths` `ExpoOut` over `9f`).

### C. Zero-Jump Coordinate-Locked Portal Zoom-Through (`S10 → S11`)
When zooming through a polygonal outline on a photo (`S10`) into an interior scene (`S11`), compute the exact screen-space vertices at the handoff frame:
$$\text{Screen}_X = \text{CamPos}_X + (v_x - \text{CamAnchor}_X)\cdot \frac{\text{CamScale}}{100}, \quad \text{Screen}_Y = \text{CamPos}_Y + (v_y - \text{CamAnchor}_Y)\cdot \frac{\text{CamScale}}{100}$$
Place `S11`'s `Portal matte` & glowing `Portal edge` at those exact screen-space vertices on `S11` local frame `0`, anchored on `CamPos`, then scale `100% → 1180%` smoothly! Zero jump!

---

## 5. Expanded 28-Archetype Catalog, 12 Transitions & v2.0 `ae_motion_lib.jsxinc` Helpers

For the complete **28-archetype visual library** across 5 distinct visual worlds (`DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`), the **12 signature transition mechanics**, **5 cadence flavors (`10/12/15/18/20/30 fps`)**, and **6 sampled color palettes**, read **[Scene Variation Cookbook](./scene-variation-cookbook.md)**.

### Drop-In v2.0 Helpers Inside `scripts/ae_motion_lib.jsxinc`
| Helper | Purpose | Source Reel |
|---|---|---|
| `addSelectiveColorRamp(comp, surroundL, sF, eF, sat)` | Animated full-color → B&W surround ramp while masked hero stays vivid | `Dg2JFOSIKPd S04/S05` |
| `addWaveWarpVanish(comp, hitF, peakEV)` | Exposure flash + sinusoidal vertical `ADBE Wave Warp` + motion smear vanish | `Dg2JFOSIKPd S07→S08` |
| `addRgbSplitFlash(comp, targetL, hitF, durF, offPx)` | 4f magenta/cyan `ADBE Shift Channels` chromatic split burst | `Dg2JFOSIKPd S12`, `DhIQx3QRPie S03` |
| `addCurvedArcWipe(comp, targetL, sF, eF, fromBot, fth)` | Smooth circular curved arc wipe mask (bottom-up or top-down) | `Dg2JFOSIKPd S05`, `Dgm-Q8youTK` |
| `addDripMatteWipe(comp, targetL, sF, eF)` | 5f jagged vertical `ADBE Turbulent Displace` drip Track Matte | `Dg2JFOSIKPd S06→S07` |
| `addPageTurnReveal(layer, sF, eF, sXY, eXY, rad)` | `CC Page Turn` diagonal corner-fold unroll for newspapers/ciphers | `Dgm-Q8youTK S13`, `Dg2JFOSIKPd S10` |
| `addCometBorderGlow(comp, name, w, h, pos, hex, sF, eF)` | Glowing `ADBE Trim Paths` traveling comet trail around evidence cards | `Dgm-Q8youTK S13` |
| `addMultiplyHighlighter(comp, name, p0, p1, w, hex, sF, eF)` | `MULTIPLY`-blended yellow/scarlet stroke keeping document ink legible | `Dg2JFOSIKPd S10`, `DgujeppoY3a S15`, `Dgm-Q8youTK S08` |
| `addDownwardHalftonePlume(comp, txt, font, sz, pos, ...)` | Neon-yellow italic text w/ strictly `+Y` downward halftone cast plume | `DhDGyiqSMKD S09` |
| `addGhostBoxTextWipe(comp, txt, font, sz, pos, sF, eF)` | Blurred light-gray ghost text swept left-to-right by pure-black box | `DhIQx3QRPie S05` |
| `addFrostedGlassPill(comp, name, w, h, pos, sF, eF, blur)` | Live backdrop-blur frosted-glass rounded pill via Track-Matted Adj Layer | `Dg2JFOSIKPd S14` |
| `addCrtHueRampStrobe(greenL, redL, redWindows)` | Smooth 2-frame amber hue-ramp transition between CRT green & red alert | `DhDGyiqSMKD S01` |

---

## 5b. True Multi-Layer 3D Diorama Engine & `DffBJweOo9e` Typography Laws (v3.0)

Distilled from forensic frame-by-frame dissection of `DffBJweOo9e` and validated in `Bangladesh_Heist_R6.mp4` (`40.7s` GPU render, `18.44 MB`, `frozen_runs = []`):

1. **NEVER Glue Background & Objects onto One Flat Layer:**
   - Every major photographic scene MUST be separated into **3–5 genuine RGBA Z-planes** (`Far BG Z=-3.2` → `Midground Z=-1.0` → `Hero Subject Z=+0.3` → `Foreground Occlusion Z=+2.1`) via `scripts/split_diorama_layers.py` (`Depth-Anything-V2` + halo-free Navier-Stokes BG inpainting) or pure `#00FF00` chroma-key cutouts!
   - Multi-person hero lineups MUST be split via row-relative depth (`split_diorama_layers.py team`) into **3 independent Z-rows** (Front Hero `Z=+0.65`, Mid Pair `Z=-0.25`, Back Pair `Z=-1.15`) so all figures enter 1-by-1 and visibly fan out in true 3D parallax during crane pull-backs.
2. **1-by-1 Staggered Layer Entry + Dual-Scene Overlapping 3D Transitions (Zero Basic Zoom-Blur Cuts!):**
   - Ban harsh single-frame radial zoom-blur cuts (`smear > 0.06` over a hard scene boundary)!
   - Use **12–20 frame dual-scene overlap windows** where the outgoing 3D scene smoothly recedes/defocuses while the incoming scene's layers enter **1-by-1 staggered by `4–6f` each** (`BG → Mid → Hero → FG`) with smooth quartic deceleration (`1 - (1-x)^4`) and per-layer real Camera Depth-of-Field blur (`dof` LOD).
   - Rotate physical 3D camera transitions: **90° Floor-to-Wall 3D Pitch-Up** (flat ground typography folds into horizon revealing upright cards in starry space), **Continuous 3D Pull-Back out of a Chalkboard/CRT Screen** past hanging volumetric pendant lamps, **Fixed-3D-World Scattered Serif Camera Fly-Back & Un-Roll** (words stay fixed at staggered 3D `(X, Y, Z)` while ONLY the camera moves!), and **Physical Dark Textured Curtain Slide-Up → `O`-Dot Circular Portal → 3-Layer Vintage CRT Pull-Back**.
3. **Reference-Exact `DffBJweOo9e` Font & Text Animation Contract (Zero Skinny `Impact` Extrusion!):**
   - **Wide Oblique Opening Lockup:** `PragmaticaBlackObl.otf` / `NeueHaasGrotDisp-96BlackItalic` — unified 2-line 3D scale slam (`2.25x → 1.0x`) + tracked small subtitle underneath (NOT slow letter-by-letter 3D tumbling!).
   - **Glossy Crimson Ribbon Pill (`1950s` style):** `NeueHaasGrotDisp-95Black` inside a glossy beveled pill stretching horizontally open from a narrow sliver (`0.14x → 1.0x`) while text sweeps left-to-right with a bright white light-blur trail.
   - **Floor, Curtain & CRT Chunky Display:** `FRAHV.TTF` (Franklin Gothic Heavy) — flat surface-textured paper-grit ink popping cleanly word-by-word (`1.22x → 1.0x`, `7f`), zero cheesy dark 3D extrusion sides.
   - **Retro Glowing Card:** `COOPBL.TTF` (Cooper Black) inside a textured amber/orange rounded card with crisp thin white rim expanding rapidly from a tiny rectangle (`0.16x → 1.0x`) with micro-overshoot + word-by-word pop.
   - **Fixed-3D-Space Editorial Serif:** `timesi.ttf` (`Times New Roman Italic`) with soft white halo bloom pinned at fixed staggered 3D `(X, Y, Z)` coordinates.
   - **Search-Bar Typing Pill:** `arialbd.ttf` inside a neon-green pill typing character-by-character with a real blinking vertical cursor `|`.
4. **Anti-Copycat Originality Rule:** Never clone reference-specific landmarks (such as the Moon from `DffBJweOo9e` Project A119) into unrelated topics — always replace them with topic-native 3D centerpieces (e.g., rotating brushed-steel Bank Vault Lock Rings, engraved Bank Granite Ledger Floor, Architectural Bank Vault Cyber-Matrix Rotunda).

---

## 6. Sound Design, Voice-Over & Broadcast Mastering Architecture

For the complete **Block Hammer ID × Vox 4-Engine Voice-Over Pipeline** (`elevenlabs-v3`, `elevenlabs-v2`, `gemini-puck`, `gemini-charon`), Whisper prompt-leak/tail-click auto-trimming, and ElevenLabs Free-Tier API rules, see **[Voice Production Bible](./voice-production-bible.md)** and **`scripts/generate_vox_voice.py`**.

Measured across all 6 reference stems:
- **Spectral Balance:** Documentary music beds are **sub-bass dominant (`75–92%` energy `< 200 Hz`, RMS `-21` to `-19 dBFS`)**, leaving the `200 Hz–3 kHz` midrange clean for narration (`66–75%` vocal energy, RMS `-19` to `-16 dBFS`).
- **Pre-Cut Anticipation:** Place whip-whooshes **`-100ms` to `-140ms` (`3–4 frames`) BEFORE** the visual cut frame so impact peaks dead-on the transition.
- **Curated Tactile Foley:** Soft vintage camera shutters (`camera.wav`), brush-filtered soft paper slides, marker/pencil strokes, subtle clicks, deep sub-bass drops (`< 120 Hz`) on polarity flips and portal slams. Avoid harsh metallic `shutter.wav` or clicking `scroll_burst.wav`.
- **Mandatory Broadcast Ceiling:** Reference IG reels frequently run hot (`-0.3` to `0.0 dBFS`). Always finish through FFmpeg's transparent limiter:
  ```powershell
  -af "alimiter=limit=0.80:level=disabled:attack=0.1:release=50" -c:a aac -b:a 192k -ar 48000 -ac 2
  ```
  Target: `mean_volume` `-16` to `-14.5 dB`, `max_volume <= -1.2 dB`, `clipped_0db = 0`.
