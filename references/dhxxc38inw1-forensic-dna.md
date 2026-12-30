# Forensic Frame-by-Frame Dissection: `DhXxC38INW1` (MH370 — EarnEdits / Vox Tactile Stop-Motion Style)

- **Source:** `https://www.instagram.com/reel/DhXxC38INW1/`
- **Container Specs:** `1080×1920 @ 30/1 CFR`, `1401` frames (`46.70s`), `yuv420p / bt709`, `44.1 kHz` stereo (`mean -15.1 dB`, `74.8%` audio energy `< 200 Hz` sub-bass bed).

---

## 1. Exact Effective FPS & Frame Cadence (Measured Across All 1,401 Frames)

- **Global Visual Cadence:** **EXACT `16.00 FPS`** (`Posterize Time = 16` packed inside `30.0 fps` CFR!).
- **Raw Binary Step Pattern (`f000..f060`):** `0010101010101011 010101010101011 010101010101011` (`8` active visual updates every `15` frames = `16/30` = `16.00 fps`, gap histogram `{2f: 54, 1f: 9}`).
- **Why It Matters:** Every camera zoom, map pan, cutout animation, newspaper page-turn, and title reveal steps on `16 fps` (never silky 30fps corporate interpolation!), giving the entire piece a unified tactile editorial film cadence.

---

## 2. Exact Halftone, Chromatic Aberration & Print-Texture DNA (1:1 Pixel Loupe + 2D FFT)

1. **Global 45° / 135° Diagonal Halftone Dot-Screen (`f0180` SNR `494.9`, `f0885` SNR `226.6`):**
   - Perpendicular pitch: **`2.67 px`** (`3.77 px` diagonal dot pitch at `45°` / `135°`).
   - Applied **globally over EVERYTHING** — backgrounds, maps, B&W photos, X-ray schematics, AND inside dark/white display typography (`f0120` `12 Years Later` ink is visibly dotted at 45°!).
2. **Analog Print Chromatic Aberration Fringe:**
   - Subtle horizontal **`±1.8 px` Cyan-left / Red-right RGB split** visible along every high-contrast white/black text and cutout boundary (`f0045`, `f0180`), paired with soft `~0.65 px` analog micro-blur and peripheral vignette.
3. **Real Physical Paper & Film Surfaces (Zero Flat Digital Solids):**
   - Creased/folded off-white archival paper (`#EAE7DD`, `f0090–148`).
   - Wrinkled mustard-ochre kraft paper (`#B39E36`) + dark charcoal woven felt circle cutout (`#1E1F1E`, `f0150–200`).
   - Cloudy archival cotton paper (`#D2D3D1`, `f0765–928`) with realistic soft drop shadow under real top-down props.
   - Scratched & dust-specked dark 16mm film leader (`#1D1E1D`, `f0929–1003`).
   - Monochrome dark-charcoal political map (`#1B1C1E` sea, `#383A3B` land) with glowing highlighted territories (gold `#DDA228`, crimson `#D4101C` w/ white dashed border, electric cobalt `#1B7BF0` w/ white glow border).

---

## 3. All 11 Per-Frame Transitions & Signature Animations

| # | Frames | Exact Frame-by-Frame Mechanics |
|---|---|---|
| **T01** | `f0000–0035` | **Map Zoom + 2-Step Red/Solarize Strobe (`f12–13` solarize pink/cobalt invert, `f14` blood-red monochrome) + Per-Char Blur-Cloud Scramble:** Letters materialize randomly out of vertical/radial blur clouds (`P, A, E, O, F...`) over red subtitle before locking sharp. |
| **T02** | `f0059–0089` | **Crinkled Paper-Ball Vanish Puff + Crimson Pulse Ring:** Object vanishes into a stop-motion crinkled paper/cloud puff (`f62`), translucent crimson circle blooms & fades (`f68–77`), map pitches & zooms away (`f83–89`). |
| **T03** | `f0090–0148` | **Hard Polarity Cut to Creased Paper + 2-Step Negative/Cyan Strobe (`f98–99` dark negative invert → `f100–101` electric cyan `#20FFD0` flash) + Hand-Drawn Red Oval Pen Circle:** Rough 1.15-loop red pen ellipse (`Trim Paths`) draws rapidly around halftone-dotted `"12 Years Later"`. |
| **T04** | `f0150–0200` | **Spinning Woven Black Felt Circle Cutout on Mustard Paper:** Tight dark fabric (`f150`) zooms out & un-rotates `-18° → 0°` (`f150–166`) revealing felt circle over yellow paper + centered B&W video/photo + chunky white condensed words popping 1-by-1 (`EXPERTS / FINALLY / HAVE / A / CLUE`). |
| **T05** | `f0201–0365` | **Political Map Exponential 16fps Zoom + Yellow `#F4EB18` Highlighter Tag Wipe:** Glowing Blue/Red territories + yellow highlighter rectangle wiping L→R behind date/code labels (`March 8, 2014`, `MH370`) as subject travels dashed path. |
| **T06** | `f0404–0436` | **Seamless Match-Motion Scale-Up + Top-to-Bottom X-Ray Peel:** Hero shell enters from lower-right while map whips away; shell peels top-to-bottom into glowing dark halftone X-ray schematic (`227 red`, `10 blue`, `2 yellow`) with angled thin leader lines. |
| **T07** | `f0586–0630` | **Volumetric Spotlight Cone Portrait Projection:** Camera zooms onto key glowing nodes; translucent upward light cones project framed Polaroid portraits popping `0 → 100%` in 3 stepped 16fps frames. |
| **T08** | `f0660–0690` | **Reverse X-Ray Re-Skin + Continuous Match-Zoom Out to Map:** Portraits retract, X-ray re-skins back to solid exterior tail-to-nose (`f670–676`), dashed trail extends, camera pulls cleanly back onto full map (zero hard cut). |
| **T09** | `f0765–0928` | **Hard Polarity Cut to Cotton Paper + Overhead Prop Slide-In + Live Waveform + Red Typewriter:** Physical cassette recorder slides & rotates from lower-right (`f775–795`), black waveform oscillates live while red italic serif types out quote, then tilts & blurs heavily out-of-focus (`f923–928`). |
| **T10** | `f0929–0995` | **Scratched 16mm Black Film + Fixed-3D Scattered Serif Fly-Back:** Scattered glowing italic words (`Now / 12 / years / later`) pinned in 3D space while camera un-rolls & pulls backward at `16 fps`. |
| **T11** | `f1004–1155` | **1-Step White Flash (`f1004`) + Curled `CC Page Turn` Newspaper Spin-In + 3-Line Multiply Yellow Highlight + Red Pen Circle → Jagged Torn-Paper Upward Dissolve (`f1113–1125`):** Newspaper unrolls upright, yellow highlights sweep headline + red pen circles name, then ragged torn-paper alpha matte erodes UPWARD directly out of the newspaper's bottom photo into full-color aerial/ocean zoom + dashed red highlight arc! |

---

## 4. Audio-to-Cut Synchronization
- Loudness: **`-15.1 dB` mean**, sub-bass anchored (`74.8% < 200 Hz`, `18.0% 200–1000 Hz`, `5.5% 1–4 kHz`, `1.8% > 4 kHz`).
- Major SFX / whoosh / paper-snap peaks sit tightly around `-90 ms` to `-210 ms` pre-cut anticipation or `+40..+90 ms` impact hit.
