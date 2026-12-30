# Lighting, Optical Profiles, 3D Camera & Transitions Bible (`v5.0`)

Synthesized from **all 8 Instagram references** (`DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`, `DffBJweOo9e`, `DhXxC38INW1`). Rotate lighting moods, optical surfaces, and camera moves per story — **NEVER stay stuck in one dark flat look!**

---

## 1. The 4 Selectable Global Optical Profiles (`studio.py` `opt_profile` in `post.frag`)

Choose ONE unifying optical profile in `plan/creative_plan.json` (and set `OPT_PROFILE_DEFAULT` or `opt_profile` per scene in `shots.py`):

| `opt_profile` | Profile Name | Source Reference DNA | Exact Visual Optics | Best Genre Fit |
|---:|---|---|---|---|
| **`0.0`** | `clean_3d` | `DffBJweOo9e` (clean studio) | Creamy cinema bloom, peripheral DOF bokeh, light micro-grain | High-gloss cinematic 3D essays, space/tech/heist dramas |
| **`1.0`** *(Default)* | `halftone_45` | `DhXxC38INW1`, `DhfXh`, `DhDG`, `Dg2J` | Global **45°/135° `2.67 px` (`3.77 px` diag) halftone dot-screen** over ALL scenes & ink + **`±1.7 px` Cyan/Red chromatic fringe** + `16 fps` stepped grain | Investigative true-crime, historical tragedies, archival mysteries |
| **`2.0`** | `dotmatrix_6px` | `Dgm-Q8youTK`, `DffBJweOo9e` | Global **`6.0 px` square screen-door dot-matrix** masked smoothly by a center-weighted radial oval (fades clean at borders) | Cold-case ciphers, espionage, moody neo-noir dossiers |
| **`3.0`** | `crt_grille` | `DgujeppoY3a` (CERN 1990) | Retro **CRT RGB subpixel aperture-grille** + subtle scanlines | Internet history, computing origins, retro media/finance |

---

## 2. All 6 Motivated Lighting Modes (Use `>= 3` Distinct Moods Per Reel!)

1. **Practical Overhead Pendant Pool (`DffBJweOo9e`):** Hang `lamp_cut.png` at `Z = +1.05..+1.25` casting a soft downward volumetric light cone (`vol_beam(..., 'ffe4bc', 0.16..0.22)`) over dark interiors, war rooms, or floating curved newspapers.
2. **3-Plane Chiaroscuro Directional Crimson Rim (`DhDGyiqSMKD`):** Desaturate room BG (`Z=-3.2, bw=0.95`), isolate hero character on `Z=+0.30` using **`rim_lit_layer3d(..., rim_strength=0.90)` (`kind=43`)** casting sharp crimson/amber edge light strictly on the left/top silhouette, framed by dark foreground bokeh silhouettes (`Z=+2.05`).
3. **Animated Selective-Color Focus Ramp (`Dg2JFOSIKPd`):** Enter a photographic scene in **rich full color** (`15–20f`), then drain the surroundings to B&W (`bw_ramp = ease(f, a, b)`) via **`selective_color_layer()` (`kind=42`)** while keeping the hero object/clue glowing in full color!
4. **High-Key Tactile Archival Daylight (`DhfXh`, `DhXx`, `Dgm-Q8youTK`):** Snap cleanly to bright creased paper (`#EAE7DD`), cloudy cotton (`#D2D3D1`), wrinkled mustard kraft (`#B39E36`), or emerald baize felt (`#278A60`) with directional soft cast shadows (`shade()`) scaled to Z-elevation above the surface!
5. **Diegetic Screen / Alarm Phosphor Spill (`DhDG`, `Dguj`, `DffBJ`):** Cast green night-vision phosphor (`kind=31`), cyclic green→amber→red CRT glow, electric cobalt (`#1B7BF0`) / crimson (`#D4101C`) territory blooms, or pulsing red alert cast (`redcast = 0.34 * peak(...)`) onto surrounding dark layers.
6. **Chiaroscuro Silhouette + Emblem Ignition (`Dgm-Q8youTK`):** Cool cyan fog BG (`#25434A`) + dark silhouette + subtle glowing focal point (`glow(..., 'fdfcf4')`) + `rgb_split_burst()` (`4f` magenta/cyan chromatic split) on climax reveal!

---

## 3. The 8 Motivated 3D Camera Moves (Stop Using One Generic Sway!)

Never repeat the same camera move 3 beats in a row, and **NEVER reset `cam()` before drawing 3D-attached pins/objects**!

| # | Camera Move | Reference Origin | Exact `cam()` Parameter Recipe | Narrative Motivation |
|---|---|---|---|---|
| **1** | **6-DOF Parallax Orbit & Dolly** | `DffBJweOo9e`, `Cebongan V5` | `eye_x: -.6→+.55`, `eye_y: +.32→-.18`, `eye_z: 9.6→7.0`, `roll: -3.5°→+2.8°` (`key()` PCHIP spline!) | Establishing depth & dramatic immersion |
| **2** | **Wide Panoramic Lateral Track** | `DhDGyiqSMKD S11→12`, `Cebongan V5 S10` | Full landscape `aspect_w = 9.6*(W/H)`; `eye_x: -1.7→0→+1.7`, `target_x = eye_x*0.72`, `eye_z: 9.2→7.8` | Sweeping across multiple real faces or linking instrument → human reaction |
| **3** | **Tilted Aerial Map Flyover** | `DhfXhSQuWc5`, `DhXxC38INW1` | Map tilted `R(-18°,0,0)` w/ `feathered_plane()` (`kind=40`); `cam` tracks `pt = map_world_pt()` from `z=8.2→5.4` | Routes, pursuits, geopolitical geography |
| **4** | **90° Floor-to-Space Pitch-Up** | `DffBJweOo9e S05` | Ground plane at `R(-78°,0,0)` → camera pitches smoothly upright into starry/dark vertical wall (`76°→6°`) | Pivoting from macro stat/statement to vertical evidence card |
| **5** | **Tabletop Crane Pull-Back + Rack-Focus** | `DffBJweOo9e S09/13`, `Dgm-Q8youTK S03` | Pull back `z: 6.4→9.4` while ramping BG `dof: 0.3→2.4` & `bw: 0→0.7` as curved paper/Polaroid floats forward | Revealing wider room context, then isolating a smoking-gun document |
| **6** | **Fixed-3D-Space Scattered Serif Fly-Back** | `DffBJweOo9e S11`, `DhXxC38INW1 T10` | Pin 4 italic words at staggered 3D `(X, Y, Z ∈ [+1.2..-1.0])`; camera flies `z: 4.4→10.4` & un-rolls `-28°→-2.5°` | Dramatic thesis/turning-point pause |
| **7** | **Portal / Gate Push-Through** | `DhfXhSQuWc5 S10→11`, `Dguj S11→12` | Accelerate `eye_z: 9.5→5.2` straight past foreground bars/frame/screen into the next live 3D room (`overlaps`) | Breaking inside a building, screen, or secret room |
| **8** | **Velocity-Matched OOF Roll-Tilt** | `DhXxC38INW1 T09→10` | Outgoing bright paper rolls `0°→+22°` w/ `blur = 0.0085*oof`; incoming dark scene enters at `-28°→-2.5°` | Tactile transition from archival artifact into dark revelation |

---

## 4. All 12 Transitions & Split-Clock Cadence Law

- **NEVER fade a scene out to empty dark void before dropping the next prop!**
- **Split-Clock Law:** Drive ALL 3D cameras, 3D layer entries, `overlaps` (`14–22f`), `curved_paper_draw()`, `arc_wipe_card()`, `drip_wipe_card()`, and `kind=38` tears at **silky `30 fps` + `4x` motion blur (`fast_windows`)**. Reserve **`q16(f)` (`16.00 fps`)** strictly for tactile 2D print accents (`red_pen_oval`, crinkled puffs, waveform `kind=37`, typewriter, grain `tm16`)!
- **Rotate `>= 5` distinct transitions per reel:**
  1. `14–22f` staggered 1-by-1 3D `overlaps` (honor `fade_out` in BOTH scenes!)
  2. `arc_wipe_card()` (`kind=41`, curved circular bottom-to-top paper sweep — `Dg2J`, `Dgm`)
  3. `drip_wipe_card()` (`kind=44`, 5–8f jagged turbulent vertical drip matte — `Dg2J`)
  4. `wave_warp_card()` (`kind=45`, sinusoidal vertical wave-warp vanish — `Dg2J`)
  5. `curved_paper_draw(..., tear_start=..., tear_mask='tear_mask_default.png')` (`kind=38`, curved torn-paper upward dissolve directly revealing live 3D scene underneath — `DhXx` × `DffBJ`)
  6. `curved_paper_draw(..., lift_start=...)` (aerodynamic wind-curl lift-off revealing map/scene below)
  7. `rgb_split_burst()` (`4f` magenta/cyan chromatic split slam — `Dg2J`, `DhIQ`)
  8. 5 Editorial Strobe Flashes (`iris = -1/-2` solarize/blood-red, `-3/-4` neg-invert/cyan `#20FFD0`, `-5` white flash — `DhXx`)
  9. Velocity-matched OOF Roll-Tilt (`DhXx`)
  10. Portal / Gate Push-Through (`DhfXh`, `Dguj`, `Cebongan V5`)
  11. Stitched Panoramic Lateral Pan (`DhDG`)
  12. 1-Frame Polarity Flip on spoken impact syllable (`DhfXh`, `DhDG`)
