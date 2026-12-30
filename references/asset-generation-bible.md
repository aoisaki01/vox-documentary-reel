# Asset Generation Bible (4-Path Authentic Pipeline)

Never draw fake vector cities, cartoon maps, or flat blob fireballs when building Vox/EarnEdits documentary reels. Every visual layer belongs to one of four explicit production paths.

---

## Path 1 — Real-World Satellite Maps & Archival Photography (Default for Real History / News)

### A. Real Satellite Mosaics & Aerial PiPs (`scripts/fetch_esri_satellite_map.py`)
Wikimedia Commons often rate-limits (`403`/`429`), whereas **Esri World Imagery** public map tiles stitch cleanly into crisp `3200x2400` real-earth satellite mosaics at zero cost and zero watermarks:
- **Regional flight/route map (`z=6..8`):**
  ```powershell
  python scripts/fetch_esri_satellite_map.py map `
    --bbox -81.2,36.6,-69.5,43.3 --zoom 7 `
    --cities cities.json --out-img assets/map_satellite.png --out-coords assets/map_coords.json
  ```
  - Automatically darkens raw blue ocean pixels (`blue_excess`), applies local unsharp relief contrast for mountains/highways, grades to moody dark slate-charcoal (`mean luma ~47`), burns crisp city labels, and outputs `map_coords.json` with **exact pixel `[x, y]` coordinates** for every pin and flight route!
- **High-resolution aerial PiP inset (`z=15..17`, e.g., buildings, compounds, crash sites):**
  ```powershell
  python scripts/fetch_esri_satellite_map.py pip `
    --lon -77.0563 --lat 38.8719 --zoom 16 --size 440 --out assets/pip_pentagon.png
  ```
- **Rule:** Always pass the generated `map_coords.json` coordinates directly into AE flight curves and PiP anchors so markers sit dead-on real geography.

### B. Real-Face Archival Priority Law & Panoramic 3D Splitting (MANDATORY for Real History / News!)
- **ALWAYS prioritize genuine archival faces & real event photos FIRST** (public news `og:image`, Wikimedia REST/API with descriptive `User-Agent`, USGS, NASA, Library of Congress). Use generic silhouette/avatar icons **ONLY** when real faces truly cannot be found anywhere online!
- **Trim Agency Watermarks Cleanly:** Before using any news photo, crop out tiny corner badges (e.g., bottom-left `ANTARAFOTO` or top-right channel logos) and verify on a QA contact sheet via `read_file`.
- **Keep Full-Width Panoramic Aspect When 3D-Splitting Multi-Person Photos:** NEVER pre-crop a `16:9` or `3:2` multi-person news photo into a skinny `9:16` strip (it chops faces on the sides!). Run `split_diorama_layers.py scene` at full landscape aspect (`target_h=1080`) with adaptive depth cuts between background wall → seated/standing people → foreground heads, and render with `layer3d(..., aspect_w=9.6*(W/H), aspect_h=9.6, kind_id=40)` so 3D cameras pan seamlessly across ALL real faces with zero edge cuts!
- **North-Padded Esri Satellite Maps (Zero Top Edge Cut!):** When building tilted 3D maps (`R(-18°..-22°, 0, 0)`), pad the Esri `bbox` generously north and south so pinned cities sit inside **`y = 38–62%`** of the `3200×2400` canvas (`> 1,000 px` of real terrain above the northernmost pin!), clean any duplicate auto-baked Esri labels before burning editorial typography, and render with **`kind = 40`** (soft procedural UV edge-feather)!
- Grade historical skylines to cool slate-teal atmospheric contrast (`luma * 0.74..0.86`) when compositing under storm clouds, and turn raw archival portraits into **authentic torn-paper B&W stickers** with `scripts/process_cutouts_and_vfx.py torn-cutout` (or clean opaque `2×2` real-face archival dossier cards — zero translucent card overlap!).

---

## Path 2 — Photorealistic ImageGen Plates + Exact Extraction (`scripts/process_cutouts_and_vfx.py`)

When an asset cannot be photographed or downloaded cleanly (isolated airliners, photographic hands placing cutouts, hands holding a bright yellow highlighter marker, billowing smoke, volumetric fireballs, storm skies, 4-pose tactical silhouettes, historical interior reconstructions), generate **studio-isolated plates** using the `image-generator` subagent with strict background color contracts, then process them deterministically:

| Asset Role | Required ImageGen Background | Prompt Contract | Processing Subcommand | AE Blend Mode |
|---|---|---|---|---|
| **Airliner / Vehicle / Object Cutout** | Solid `#00FF00` chroma green | *"Clean crisp side profile facing RIGHT, studio lighting, flat uniform #00FF00 chroma green background, zero drop shadow, full object in frame"* | `chroma-key` (despill + 1px soft edge + tight crop) | `Normal` |
| **Volumetric Fireball / Muzzle Blast / Spark Burst** | Pure `#000000` black | *"Photorealistic cinematic orange-white explosion fireball with hot embers, isolated centered on pure solid #000000 black background, zero edges clipped"* | `fire-black` (clamps near-black `< 8` to pure `#000000` so zero box seam appears) | `Screen` or `Add` |
| **Billowing Dark Smoke Plume** | Pure `#FFFFFF` white | *"Dense dark charcoal-gray billowing volumetric collapse smoke plume, centered isolated on pure solid #FFFFFF white background, zero cropping"* | `smoke-white` (inverted luma alpha matte + white fringe despill) | `Normal` (+ feathered oval crop mask in AE so zero hard edge!) |
| **Foreground Backlit Storm Clouds** | Pure `#000000` black | *"Dramatic backlit cyan-white storm clouds wispy curtain on pure #000000 black background"* | `fire-black` | `Screen` |
| **Left Placement Hand (B&W)** | Solid `#00FF00` chroma green | *"Top-down overhead real photograph of human left hand palm open placing a paper cutout, crisp high-contrast B&W lighting, flat #00FF00 green screen, forearm exiting bottom-left"* | `chroma-key --bw` | `Normal` |
| **Right Marker Hand (Selective Color Yellow)** | Solid `#00FF00` chroma green | *"Overhead real photograph of human right hand holding a bright neon-yellow chisel-tip highlighter marker pointing UP-LEFT, crisp B&W skin and sleeve, vivid yellow marker, flat #00FF00 green screen"* | `marker-hand` (chroma key + selective-color yellow lock + **auto-detects exact chisel tip `[tip_x, tip_y]` into `hand_tip.json`**!) | `Normal` (`Anchor Point = [tip_x, tip_y]`) |
| **4-Pose Tactical / Character Stickers** | Pure `#FFFFFF` white | *"2x2 grid of 4 distinct solid black tactical soldier silhouettes with rifles (kneeling, advancing, aiming, breaching), crisp clean edges on pure #FFFFFF white background, generous margin between poses"* | `sticker-grid` (slices 2x2 into 4 RGBA PNGs with `~6px` crisp white sticker border + subtle 1–2px green/cyan chromatic edge fringe!) | `Normal` |
| **Multi-Plane Depth Scenes (Bunker, Conference, Street)** | Full-bleed photographic + separate `#00FF00` foreground cutouts | Always separate into **3 depth planes**: (1) Background room/environment + overhead/gooseneck lamp, (2) Hero subject cutout (`#00FF00`), (3) **Blurred foreground occlusion silhouettes** (heads/shoulders/desk props) for parallax & wipe reveals! | `chroma-key` on Planes 2 & 3 | `Normal` |
| **Vintage CRT Monitor / Sideboard / Newspaper Flatlay** | Clean full-bleed photographic with blank phosphor / neutral paper slot | *"Vintage beige 1990s CRT monitor on wooden desk / antique sideboard, blank neutral white screen (ZERO text, ZERO logos), dramatic studio lighting"* — composite live AE precomps or Playwright `2x` HTML pages onto the blank screen! | Direct plate + AE `Corner Pin` / 2D Precomp | `Normal` |
| **Stitched Panoramic Dual-Room Plate** | Wide `2160x1920` photographic | Stitch two adjacent zones side-by-side (e.g. radar console left → server rack & officer desk right) so camera executes a continuous `16f` lateral pan with zero cut seam (`DhDGyiqSMKD S11→S12`). | Direct wide plate | `Normal` |

### Critical Extraction Guardrails
1. **Never draw boxy fake sleeve patches** onto hand cutouts — frame the generated hand photo naturally so the wrist/forearm exits off the bottom edge of the `1080x1920` canvas cleanly.
2. **Always lock marker hands to `hand_tip.json`**: set `Anchor Point = [tip_x, tip_y]` so keying `Position` along the exact polyline vertices of the highlighter stroke makes the marker nib physically paint the yellow ink with zero gap.
3. **Never reuse 1 pose across an orbiting ring**: generate a 2x2 (4-pose) or 2x3 (6-pose) silhouette sheet and cycle `poses[i % poses.length]` with selective horizontal flips.
4. **Prevent straight crop edges on smoke/clouds**: apply a feathered rectangular/elliptical crop mask (`feather 80–90px`) in AE on every smoke plume and cloud layer.

---

## Path 3 — Procedural Print, Paper, Halftone & CRT Textures (`scripts/generate_editorial_textures.py`)

Run once per project to generate rock-steady, crisp print substrates:
```powershell
python scripts/generate_editorial_textures.py --out-dir <project>/assets
```
Generates:
- `tex_paper_light.png` (`1280x2160`, warm archival paper RGB `226,226,226`, multi-octave fiber noise, subtle natural specks)
- `tex_paper_dark.png` (`1280x2160`, deep charcoal matte paper RGB `33,33,33`, restrained specks)
- `tex_paper_yellow.png` (`1280x2160`, vibrant editorial yellow `#EFEA18`, gentle paper tooth)
- `tex_halftone_oval.png` (`1080x1920`, 45° rotated print dot screen concentrated radially toward center — `Multiply` blend `28–66%` on `Main`)
- `tex_halftone_dots_full.png` (`1080x1920`, uniform 45° halftone dots for text drop-shadow track mattes — always `Multiply` blend!)
- `tex_yellow_brush.png` (`760x290` RGBA, ragged organic dry-brush acrylic highlight stroke with tapered bristles)
- `tex_crt_aperture.png` (`1080x1920`, fine RGB vertical aperture-grille / scanline overlay for retro monitor & browser scenes — `Multiply` `18–35%`)
- `tex_dotgrid_6px.png` (`1080x1920`, FFT-matched `6x6 px` radially-weighted square dot-matrix overlay from Zodiac `Dgm-Q8youTK` — place *above* captions at `Multiply` `14–24%`)
- `tex_grid_blueprint.png` (`1280x2160`, royal-blue `#092398 → #071044` architectural grid with paper tooth from CERN `DgujeppoY3a`)
- `tex_grid_dark.png` (`1280x2160`, matte charcoal `#131313` fine grid from CERN `DgujeppoY3a`)
- `tex_denim_woven.png` (`1080x1920`, mist-blue `#D7E7F0 → #182C63` indigo ribbed woven denim gradient from Mary Celeste `Dg2JFOSIKPd S11`)
- `tex_emerald_baize.png` (`1280x2160`, `#278A60` forensic felt evidence table backdrop from Zodiac `Dgm-Q8youTK S08`)

### Mandatory Zero-Jitter Texture Law
- Never animate `random()` position/rotation boil on paper backgrounds (causes severe motion sickness on mobile vertical video).
- Never stack per-frame random `ADBE Noise2` grain across paper scenes. Static multi-octave paper fibers + 45° halftone dot screen deliver rich tactile print texture with zero eye strain.

---

## Path 4 — Native AE Vector Shapes, UI Mockups & Typography

Build crisp geometric elements directly as native AE layers (zero blurry raster scaling):
- **Yellow/Crimson highlighter underlines & circling paths**: AE Shape Layer + `ADBE Vector Filter - Trim` (`Trim Paths`) + subtle `ADBE Turbulent Displace` (`Amount 2.5–5`) or `ADBE Roughen Edges` (`Border 2.2`, `Scale 24`).
- **Curved route paths (maps, diagrams)**: Catmull-Rom spline sampled to 12 sub-steps per segment into `makeStrokePath()` + `ADBE Glo2`.
- **Headline banners, timeline axes, ticks, date pills, compound portal polygons, UI selection borders, timeline tracks, and playheads**: native AE Shape Layers (`makeRectShape` / `makeStrokePath`) so zooms up to `1180%` stay razor sharp.
- **High-res UI mockups (AE workspace, Win95/Mac browsers, iPhone DM composer)**: capture/render at `2x` (`2160x3840` or `1080x1920` Retina via Playwright HTML/CSS) and embed live AE precomps inside viewport/thumbnail boxes so previews animate dynamically!

### Verified Windows Typography Stack (Zero Missing Font Fallbacks)
| Editorial Role | Exact PostScript Name | Usage |
|---|---|---|
| Condensed Hero / Title Slam | `Coolvetica-HeavyComp` | `THE DEADLIEST`, `9/11 ATTACK`, `19 AL-QA*DA HIJAC*ERS`, `11 SEPT. 2001` |
| Editorial Italic Serif | `BodoniMT-BoldItalic` | Polarity words (`The / world / never / felt / safe / again.`), `Nearly / people di*d.` |
| High-Impact Counter / Numbers | `Pragmatica-BoldItalic` | Rolling stats (`3000+`), dramatic figures |
| Clean Neo-Grotesk Label | `HaasGrotDispTrial-75Bold` | Yellow name ribbons (`Osama Bin Laden`), timeline years (`2001..2012`), date badges (`2 May 2011`) |
| Monospace Captions / Geo Tags | `Consolas` | Lower-third dark caption pills (`52px`), location tags (`Abbottabad, Pakistan`), live timecodes |
| Clean UI / CTA Subtext | `SegoeUI` / `ArialMT` | `Comment “Earn”`, `GET THE LINK.`, AE/OS UI labels |
