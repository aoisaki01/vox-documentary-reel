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
- `Impact_Or_Drift_Null` (parent, `Anchor=[540,960], Position=[540,960]`) → `Camera_Rig` (child, keyed with `pan`/`zoom`/`rot`).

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

## 5. Complete 16-Archetype Visual Catalog (Synthesized Across All 6 Studied Reels)

Pick 6–12 archetypes per reel to prevent visual monotony:
1. **Atmospheric Skyline Dive-Out + Impact Turbulence** (`DhfXhSQuWc5 S01`): Cloud curtain pull-back → real skyline plate → L→R vehicle approach → structural turbulence + crimson flash + tight fireball + mid-tower feathered smoke + upward crane exit.
2. **Warm Cloud Title Bridge** (`DhfXhSQuWc5 S02`, `DhDGyiqSMKD S01`): Fast cool→warm cloud temperature swap + glowing red/white title drop + red underline trim + WhipOut down.
3. **Graphite Typewriter + Dry Highlighter Oval** (`DhfXhSQuWc5 S03`, `DhDGyiqSMKD S03`): Steady light paper + letter-by-letter stamp + hand-drawn oval highlighter (`Trim Paths` + `Turbulent Displace 2.5`).
4. **10fps Editorial Dossier Contact Sheet** (`DhfXhSQuWc5 S04`): Center-out 12–19 archival mugshot/card grid popping vertically with Galway `ExpoOut` (zero dizzy wobble) + dry-brush yellow acrylic header + WhipOut left.
5. **Esri Satellite Route Map + Aerial PiP Pop-Ins** (`DhfXhSQuWc5 S05`, `DhDGyiqSMKD S06`): Dark Esri mosaic (`3200x2400`) + Catmull-Rom glowing yellow paths + auto-oriented vehicles + white-bordered aerial PiPs wiping in at `45°` + blazing impacts + smooth 14-waypoint Bezier camera.
6. **Kinetic Counter + 1-Frame Polarity Flash + Split Exit** (`DhfXhSQuWc5 S06`): Exponentially decelerating `Slider Control` counter + white paper flash + exact 1-frame `#140DFA` cobalt-blue flash + center number shooting up while top/bottom serif lines drift apart.
7. **Galway Slit-Mask Polarity Flips** (`DhfXhSQuWc5 S07`, `DhDGyiqSMKD S08–S09`): Instant yellow ↔ charcoal paper flips + pure-vertical slit-reveal italic serif words + halftone shadows + rough ink brush finish.
8. **Photographic Hand Placement + Tip-Locked Marker Circle** (`DhfXhSQuWc5 S08`): Left B&W hand sweeps torn-paper portrait sticker into frame → right selective-color hand (anchor locked to `hand_tip.json`) physically traces double-pass yellow grease-pencil circle + wipes yellow name ribbon.
9. **Pre-Frame Overlapping Decade Timeline** (`DhfXhSQuWc5 S09`): Transparent-BG timeline glides in across top 14f *before* previous scene exits → fast horizontal whip pan across years (`Direct Blur 18–44px` keeping digits legible) → dead-calm center settle (`2011`) with yellow date box pop and peripheral blur softening neighbors (`2010`/`2012`).
10. **Orbiting White-Outlined Sticker Squad + Portal Zoom** (`DhfXhSQuWc5 S10–S11`): 4 distinct sticker silhouettes orbiting a tilted polaroid → glowing yellow polygon outline + mono location tag → coordinate-locked trapezoid iris zoom into monochrome reconstruction interior.
11. **Selective-Color Animated Desaturation Ramp** (`Dg2JFOSIKPd S04–S05`, `DgujeppoY3a S06`): Scene enters in **full color**, then ramps surrounding `ADBE HUE SATURATION` down (`0 → -90`) over `24–30f` while masked hero subject (cargo/table/person) stays richly saturated!
12. **3-Depth-Plane Chiaroscuro Bunker / Crowd Occlusion** (`DhDGyiqSMKD S07/S12`, `DgujeppoY3a S06–S07`): Separate BG room + rim-lit hero cutout + blurred foreground head/shoulder silhouettes sweeping diagonally to wipe-reveal lower-third callout bars.
13. **CRT Green→Amber→Red Hue-Ramp Strobe & Aperture Grille** (`DhDGyiqSMKD S01/S11`, `DgujeppoY3a S08`): Smooth 2-frame amber hue transition between phosphor green and crimson alert (never harsh binary toggle), paired with `tex_crt_aperture.png` and radar sweep/blips.
14. **Jagged Drip Matte / Curved Arc Wipe / CC Page Turn** (`Dg2JFOSIKPd S05/S07/S10`, `Dgm-Q8youTK S03/S11`): High-energy transitions using `ADBE Turbulent Displace` vertical drip Track Mattes (`5f`), curved top-down circular arc wipes (`8–10f`), and diagonal `CC Page Turn` newspaper corner-folds.
15. **Forensic Corkboard + Trim-Paths Comet Glows & Horizontal Carousel** (`Dgm-Q8youTK S07/S13`, `DhIQx3QRPie S04–S05`): Bell-curve horizontal card whip carousel (`10` cards), black-box vertical matte cursor revealing crisp text over blurred ghost text, and sequentially cycling glowing `Trim Paths` comet trails across evidence sheets.
16. **Live-Preview Software UI Demo → Left-Anchored Monochrome CTA** (`DhfXhSQuWc5 S12`, `DhDGyiqSMKD S14`, `DhIQx3QRPie S07–S12`): Dark fade-in → green card select & drag ghost to green timeline drop zone → cascading white-flash → pastel timeline bars + live playing precomp monitor + live timecode → left-anchored monochrome blurred zoom + `Linear Wipe` CTA bar (`CC Light Sweep`) + staggered `GET / THE / LINK.`.

---

## 6. Sound Design & Broadcast Mastering Architecture

Measured across all 6 reference stems:
- **Spectral Balance:** Documentary music beds are **sub-bass dominant (`75–92%` energy `< 200 Hz`, RMS `-21` to `-19 dBFS`)**, leaving the `200 Hz–3 kHz` midrange clean for narration (`66–75%` vocal energy, RMS `-19` to `-16 dBFS`).
- **Pre-Cut Anticipation:** Place whip-whooshes **`-100ms` to `-140ms` (`3–4 frames`) BEFORE** the visual cut frame so impact peaks dead-on the transition.
- **Curated Tactile Foley:** Soft vintage camera shutters (`camera.wav`), brush-filtered soft paper slides, marker/pencil strokes, subtle clicks, deep sub-bass drops (`< 120 Hz`) on polarity flips and portal slams. Avoid harsh metallic `shutter.wav` or clicking `scroll_burst.wav`.
- **Mandatory Broadcast Ceiling:** Reference IG reels frequently run hot (`-0.3` to `0.0 dBFS`). Always finish through FFmpeg's transparent limiter:
  ```powershell
  -af "alimiter=limit=0.80:level=disabled:attack=0.1:release=50" -c:a aac -b:a 192k -ar 48000 -ac 2
  ```
  Target: `mean_volume` `-16` to `-14.5 dB`, `max_volume <= -1.2 dB`, `clipped_0db = 0`.
