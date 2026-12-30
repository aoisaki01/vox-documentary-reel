# Examples: Vox Documentary Reel (`v5.0`)

> **ZERO-TEMPLATE POLICY:** Use [`api_cookbook_snippets.py`](api_cookbook_snippets.py) (isolated 15–25 line Mode A syntax snippets across all 8 Instagram references) when coding `src/shots.py`. The historical full-reel blueprints under [`archive/`](archive/) exist strictly as proof-of-craft showcases — **NEVER clone their opening, scene sequence, or ending!**

---

## Example 0 (Historical Showcase — Hybrid 3D × 45° Halftone): *Tragedi Lapas Cebongan 2013* (`V5`)

![Cebongan V5 Showcase Grid](v5_showcase_grid.jpg)

- **Archived Blueprint (Syntax Reference Only):** [`archive/cebongan_v5_master_blueprint.py`](archive/cebongan_v5_master_blueprint.py)
- **Verified Decoded Master Metrics:** `1080x1920 @ 30/1 CFR` (`1,470` frames, `49.00s`, `16.16 MB`), `mean_volume = -16.8 dB`, `max_volume = -1.4 dB`, `clipped_0db = 0`, `dark_frames = []`, `frozen_runs_ge12f = []`, AE 2024 `Lapas_Cebongan_V5.aep` (`DONE totalErrors = 0`).
- **Craft Highlights Demonstrated (Historical Showcase):**
  - **Real-Face Archival Priority & Panoramic 3D Splitting:** Real 2013 photos of Dicky Ambon & Adrianus/Dedi, Hugo's Cafe CCTV, Lapas Cebongan green main gate & officers, and all 3 Mahmil II-11 defendants (Kodik, Sugeng, Ucok) separated into 4-layer panoramic RGBA Z-planes + clean opaque `2×2` real-face dossier grid.
  - **R6-Exact Floating Curved Paper (`deform.w = 4`):** Both *Berita Acara Pemindahan* (S04B) and *The Yogyakarta Chronicle* (S09) swoop and breathe with persistent sinusoidal wind-flex + UV-locked Multiply yellow highlights + curved jagged torn-paper upward dissolve (`kind=38`) directly revealing the live 3D courtroom underneath.
  - **Zero Hard Layer Edge Cuts (`kind=40`):** North-padded `3200×2400` Esri satellite map (`Kartasura` at `y = 42%`, >1,000 px mountain terrain above) with procedural UV edge feather.
  - **Silky `30 fps + 4x` Motion Blur × `16 fps` Tactile Halftone:** 9 dual-scene `overlaps` + curved circular arc wipes (`kind=41`) + OOF roll-tilt + global 45° `2.67 px` halftone & `±1.7 px` chromatic fringe + beat-synced *Me and the Devil* sidechain mix.

---

## Example 1 (Mode A Classic 3D Diorama): *Bangladesh Bank $1B Heist* (`R6`)

![R6 3D Diorama Showcase Grid](r6_showcase_grid.jpg)

- **Rendered Master Video:** [`r6_diorama_example.mp4`](r6_diorama_example.mp4) (`18.44 MB`)
- **Archived Blueprint (Syntax Reference Only):** [`archive/r6_shots_blueprint.py`](archive/r6_shots_blueprint.py)
- **3D Layer & Typography Reference:** `https://www.instagram.com/reel/DffBJweOo9e/` *(100% original Bangladesh Bank Heist centerpieces — zero cloned Moon scenes!)*

### Verified Decoded Specs (`r6_audit.json`)

| Metric | Measured Result |
|---|---|
| Resolution & Frame Rate | `1080x1920 @ 30/1 CFR` (`1,650` frames, `55.00s`, native silky 30 fps w/ 2x–4x motion blur) |
| Full GPU Render Speed | **`40.7 seconds`** on NVIDIA RTX 3060 (ModernGL + NVENC) |
| Codec & File Size | H.264 NVENC (`yuv420p`) + AAC `48 kHz` stereo — **`18.44 MB`** |
| Audio Loudness | `mean_volume = -16.3 dB`, `max_volume = -1.6 dB`, `0` clipped samples |
| Pixel Integrity | `dark_frames = []`, **`frozen_runs_ge12f = []`**, AE packager `totalErrors = 0` |

### Key Multi-Layer 3D Diorama Techniques Demonstrated
1. **`S01` Brushed-Steel Bank Vault Lock Rings (Zero Moon!):** 3 independent rotating metallic 3D rings entering 1-by-1 (`Z=-2.6, -1.3, -0.2`) + wide oblique `PragmaticaBlackObl` unified slam (`PERAMPOKAN / BANK / FEBRUARI 2016`).
2. **`S02` 4-Layer Server Room (`BG → CRT → Printer → FG Desk`):** 4 RGBA layers extracted via `split_diorama_layers.py` entering 1-by-1 over a 18-frame dual-scene overlap with per-layer DOF.
3. **`S03` 4-Layer Dhaka Night (`Sky → Skyline → Isolated Tower → FG Rooftop`):** Bangladesh Bank Tower rises independently in front of misty Dhaka skyline + `NeueHaasGrotDisp-95Black` horizontal ribbon-stretch pill (`5 Februari`) with white light-blur sweep.
4. **`S04` 6-Layer Hooded Hacker + Curled SWIFT Orders:** Isolated hooded silhouette + 4 curved 3D SWIFT orders fanning in 1-by-1 + `35 instruksi` ribbon pill.
5. **`S05` 90° Floor-to-Wall 3D Camera Pitch-Up (Zero Moon!):** Engraved dark bank granite floor (`kind=25`) with flat textured `FRAHV` `SENILAI / 951 JUTA / DOLAR` folding cleanly into a 3D horizon as camera pitches `76° → 6°`, revealing an upright crimson dashed card + curved SWIFT Order `REF 01/35` + `New York` ribbon pill.
6. **`S06` 3D Blue Earth + Geodesic Flight Arc:** Realistic clouded 3D Earth orbiting smoothly from New York to Manila along a glowing orange geodesic route.
7. **`S07` 4-Layer Manila VIP Casino + 3D Spinning Poker Chips:** Opulent lounge BG → 3 VIP players & emerald table → hanging green banker's lamp + volumetric beam → blurred foreground gambler shoulder.
8. **`S09` & `S13` 4-Layer War Room Pull-Back + 3D Curled Newspaper:** Camera pulls back from dark-green chalkboard past 5 leaning analysts, chroma-keyed black industrial pendant lamp + volumetric cone, and foreground documents — then racks focus (`dof=2.6, bw=0.92`) while `The Financial Post` curls smoothly past with yellow highlight sweep.
9. **`S11` Fixed-3D-World Scattered Serif Camera Fly-Back:** `Salah / ketik / menghentikan` (`timesi.ttf`) pinned at fixed staggered 3D `(X, Y, Z)` coordinates while ONLY the 3D camera flies backward & un-rolls (`-32° → -4.5°`).
10. **`S12` Architectural Bank Vault Rotunda + 3-Row Separated 5 Investigators (Zero Moon!):** Lead (`Z=+0.65`) → Inner Pair (`Z=-0.25`) → Outer Pair (`Z=-1.15`) entering 1-by-1 with true Z-parallax in front of a golden-amber vault cyber-matrix while a textured orange `COOPBL` retro card (`JEJAK KE / LAZARUS / GROUP`) expands cleanly above their heads.
11. **`S13 → S14` Physical Dark Curtain Wipe → `O`-Dot Portal → 3-Layer Vintage CRT Pull-Back:** Heavy dark curtain slides physically up over the live War Room (`BERAPA / YANG / LOLOS?`), blue circular iris blooms, camera pulls smoothly out of the curved blue CRT glass (`81 JUTA / DOLAR / LOLOS`) as the separated keyboard rises in foreground parallax and the green search pill types `ixtaworks|` char-by-char with a real blinking cursor.

---

## Example 2 (Mode B — Archival Paper-Cut Collage): Headless AE 2024 (`Rev07`)

![Showcase Grid](showcase_grid.jpg)

- **Rendered Master Video:** [`vox_r7_example.mp4`](vox_r7_example.mp4) (`17.11 MB`)
- **Headless AE 2024 Build Script:** [`Build_R7.jsx`](Build_R7.jsx)
- **Study Reference:** `https://www.instagram.com/reel/DhfXhSQuWc5/`

### Verified Decoded Specs (`audit_r7.json`)

| Metric | Measured Result |
|---|---|
| Resolution & Frame Rate | `1080x1920 @ 30/1 CFR` (`1,292` frames, `43.07s`), `15 fps` archival cadence (`10 fps` dossier grid) |
| Codec & File Size | H.264 NVENC (`yuv420p`) + AAC `48 kHz` stereo — **`17.11 MB`** |
| Audio Loudness | `mean_volume = -15.1 dB`, `max_volume = -1.7 dB`, `0` clipped samples |
| Keyframe Speed Graphs | `1,846` native Bezier keys, **`0` linear keys** (`totalErrors=0`) |
| Pixel Integrity | `dark_mismatch = 0`, `flat_mismatch = 0`, `frozen_runs = 0` |
