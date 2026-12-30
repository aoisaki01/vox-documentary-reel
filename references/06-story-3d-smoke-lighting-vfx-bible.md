# `@earn.edits` Story-Driven 3D, Smoke, Practical Lighting & VFX Masterclass (`v5.1`)

Reverse-engineered frame-by-frame directly from **`@earn.edits`** flagship reels (`Dd08TpPONpx` *The Scream*, `DhXxC38INW1` *MH370*, `DhDGyiqSMKD` *Petrov 1983*, `Dgm-Q8youTK` *Zodiac 1969*, `DYURMKHoayc` *Warren Buffett*, and `DezENZFuBDN` *EarnEdits's own AE + AI workflow breakdown*).

> **CORE LAW — ZERO "RANDOM WIGGLING 3D"!**
> Cheap AI 3D reels take 1 flat picture (or 3 slices) and apply pointless `sin(f)` camera wobble. **`@earn.edits` NEVER moves a camera or places a Z-plane without a STORY PURPOSE.** Every Z-layer either **reveals**, **occludes**, **casts a shadow onto**, **focus-racks past**, or **physically interacts with** the next beat!

---

## 1. The 7 Story-Driven 3D Staging Architectures (Layer-Per-Layer Narrative!)

| # | Architecture | Verified `@earn.edits` Example | Exact Z-Layer Choreography & Story Function |
|---|---|---|---|
| **1** | **Continuous Spatial Room / Gallery Wall** | `Dd08TpPONpx f0090–270`, `DhDGyiqSMKD f0776–814` | Build **ONE wide continuous room/wall** (e.g., brown paneled museum gallery OR stitched radar→server→CRT bunker). Pan/dolly continuously from Beat A to Beat B inside the *same* architectural space so the brain perceives a real physical place instead of disconnected slides! |
| **2** | **Foreground Parallax Occlusion Wipe ("Character Clears the Stage")** | `Dd08TpPONpx f0171–187`, `Dgm-Q8youTK f0054–68` | Hero stands tack-sharp in **FG (`Z = +1.8`)** → BG transforms behind them (`Norway fjord → Museum wall 1892`) → **FG character slides LEFT and racks out-of-focus (`dof 0 → 2.4`)** *at the exact moment* the next hero (`The Scream` painting) swings into **Midground (`Z = +0.2`)**! Use foreground bokeh silhouettes as organic wipes! |
| **3** | **Subject-Sandwiched 5-Plane Depth (BG → Ink → Action → FG Silhouette → Smoke)** | `Dd08TpPONpx WWII f0296–350`, `DezENZFuBDN t=16–19s` | **NEVER put all elements behind the subject!** Sandwich the hero between Far BG (`Z=-2.6`, empty room/city photo), Mid-Ink (`Z=-0.8`, distressed crimson title stamped onto the world), Hero/Flying Action (`Z=+0.2`, casting real offset soft drop shadows `(+0.12, -0.14)` onto BG!), FG Prop/Silhouette (`Z=+1.5`, rotary phone, painter's palette table, marching soldiers, `dof=1.6`), and **FG Billowing Smoke (`Z=+2.0`)**! |
| **4** | **Green-Screen Subject + Clean Empty Room Separation (`DezENZFuBDN` Studio Method)** | `DezENZFuBDN t=15–19s` *(verified on @earn.edits's live AE screen!)* | Generate the **empty studio room** first (exact lighting direction) AND generate the **character/prop on pure `#00FF00` green screen** with matching lighting angle → key cleanly → place BG at `Z=-3.0`, Character at `Z=+0.2`, Desk/Phone Prop at `Z=+1.4` → orbit 3D camera & wrap animated 3D spline paths around hands/props! |
| **5** | **Physical Pendulum & Gravity Hinge Physics** | `Dd08TpPONpx f0181–270`, `DYURMKHoayc t=13–15s` | Framed paintings, chalkboards, hanging lamps, and Polaroids pivot around their **top nail/wire anchor** via `pendulum_hang(m_top_nail, f, start_f, init_deg=-28)` (`angle(t) = A * exp(-k*t) * cos(w*t)`) instead of sliding rigidly like PowerPoint! |
| **6** | **White-Backlight Portal Push-In & Reverse Pinhole Pull-Back** | `Dd08TpPONpx f0278–294` & `f1011–1027` | **Push-In:** Focal frame ignites with blazing white backlight (`portal_frame_bloom()` `kind=51`); next scene's archival photo spawns *inside the frame* and rockets 3D-forward past the glowing border. **Reverse Pinhole:** Entire lit room shrinks backward inside a glowing white square halo until it collapses into a tiny pinhole surrounded by dark 3D scattered words flying past camera! |
| **7** | **Live Physical Hand / Tool Interaction** | `Dd08TpPONpx f0885–930` & `f1140–1260`, `DYURMKHoayc t=17.5–19.5s` | Isolated real human hands enter physically from frame edges to brush-paint across a canvas, slide 4 glowing `.AEP` cards inward from all 4 corners, or stack currency on a green cutting mat (`Z = +1.2`, casting crisp contact shadow onto `Z = 0`!). |

---

## 2. The 4 Smoke, Cloud & Atmospheric VFX Recipes (ZERO Flat Gray Blobs!)

Every smoke or cloud layer in `@earn.edits` has **depth, directional backlighting, velocity, and narrative purpose**:

| # | Smoke / Cloud Effect | Reference Origin | Exact Mode A (`scene.frag` / `lens.py`) & AE Recipe |
|---|---|---|---|
| **1** | **Cold-Open Volumetric Cloud/Smoke Parting Reveal** | `Dd08TpPONpx f0000–0021`, `DhDGyiqSMKD f0000–0012` | Call **`smoke_part_open(f, start_f=0, end_f=22)` (`kind=47`)**. Two domain-warped FBM cloud planes (`Z = +2.35` & `+2.10`, top-left backlit) cover 100% of frame at `f=0`, then physically roll upward & split outward (`+Y`, `±X`, scale `1.0 → 1.45`) while eroding smoothly (`strength: 0.08 → 0.90`) as the 3D diorama tilts into focus underneath! |
| **2** | **Multi-Depth Sandwiched Battle / Atmospheric Smoke** | `Dd08TpPONpx WWII f0290–0360`, `Dgm-Q8youTK f0000–0008` | Call **`smoke_drift_layer()` (`kind=47`) TWICE at different Z-planes**: slow warm-gray haze behind midground (`z=-0.4, density=0.45, alpha=0.35`) + counter-drifting bright-rimmed foreground billows at top (`y_bias=+3.6, z=+1.95`) and bottom (`y_bias=-3.5, z=+2.05`). Flying 3D objects pass *between* the smoke banks! |
| **3** | **3-Stage Muzzle Flash → Jet Flame → Rising Smoke Ribbon** | `Dgm-Q8youTK f0034–0068` | Frame `0–1`: hot amber-white radial flash (`#FDE532`, `glow()`) + directional orange spill on nearby surfaces; Frame `1–3`: elongated horizontal flare streak; Frame `4–34`: narrow diagonal rising FBM smoke ribbon (`smoke_drift_layer` scaled slender & tilted `+38°`, drifting upward & thinning out)! |
| **4** | **16fps Stop-Motion Crinkled Paper-Ball Vanish Puff** | `DhXxC38INW1 f0059–0080` | Object vanishes on a `q16(f)` beat into a 3-step crinkled paper-cloud puff (`scale 0.45 → 1.15 → 1.38`, `alpha 1 → 0`) paired immediately with a translucent expanding crimson pulse ring (`kind=39`)! |

---

## 3. The 6 Motivated Practical Lighting Recipes (Light Must Come From a Source!)

Never brighten a dark 3D scene flatly — tie EVERY light pool to a visible or implied physical fixture:

1. **Practical Overhead Gallery Sconce / Linear Picture-Light Bar (`Dd08TpPONpx f0076–270`, `f0390–540`):** Place a small warm brass fixture/bar (`#FFD48A` glow) directly above the framed artwork or wall title + downward conical light pool (`vol_beam()` `kind=29`) + soft dark contact shadow (`shade()`) strictly beneath the frame's bottom edge!
2. **Dynamic Roaming Flashlight / Projector Cone Over Dark Grid (`Dd08TpPONpx f0553–604`):** Keep the dark blueprint/graph grid heavily dimmed (`#150904`), then sweep **`roaming_spotlight(tx, ty, rz_deg)` (`kind=48`, additive blend)** dynamically across the wall so the beam physically hunts and illuminates each spoken italic word (`And` → `here's` → `a` → `strange` → `fact`)!
3. **Dramatic Overhead Museum Spotlight + Paparazzi Flash-Bulb Orbs (`Dd08TpPONpx f0975–1015`):** Deep teal room (`#192E3A`) + crisp converging top-down **`museum_spotlight()` (`kind=48`)** centered on the hero + **`flashbulb_orbs(f, start_f, end_f)`** popping `3–5f` white bokeh camera flashes around the frame!
4. **Diagonal Specular Glass-Glare Sweep (`Dd08TpPONpx f0645–660`):** Right as framed artworks or glass dossiers land on a bright wall, sweep **`glass_glare_sweep(m, w, h, f, a, b)` (`kind=49, bw=1`)** diagonally across the glass surface!
5. **Semantic Mask Illumination + Emblem Ignition (`Dgm-Q8youTK f0890–960`):** Pulse a semantic mask (e.g., red tint on hood + glowing eye slits + hand-drawn curving white arrow), then drop the tint and trigger a **pure white radial emblem bloom (`#FDFCF4`, `glow()` peak)** synced 0f to the #1 SFX boom while a second white arrow curves in!
6. **Warm-vs-Cool Subject Color Break + Cyclic CRT Hue Strobe (`DhDGyiqSMKD f0012–74`, `f0788–814`):** Keep room/secondary figures desaturated or sickly green-tinted (`#AAB900`) while breaking **only the dramatic protagonist into warm natural skin color (`#D4906A`)**, accented by a cyclic `1.5 Hz` Green ↔ Red radar/console strobe!

---

## 4. Signature `@earn.edits` VFX Arsenal (All Built Into `scene.frag` & `lens.py`!)

| VFX Effect | Helper (`lens.py`) | Shader `kind` | Where It Shines Best |
|---|---|---|---|
| **Red Magnifying Loupe + Projection Trapezoid Beam** | `loupe_callout()` | `kind=49` + `34` | Zooming into a hidden sentence, signature, micro-date, or forensic clue on a painting/document (`Dd08TpPONpx f0798–856`) |
| **Upward Spotlight Cone Portrait Projection** | `vol_beam()` + framed Polaroid | `kind=29` | Projecting real human portraits/suspects upward from X-ray schematic nodes or radar pins (`DhXxC38INW1 f0580–628`) |
| **Blazing White Backlight Portal Frame** | `portal_frame_bloom()` | `kind=51` | Pushing into a frame to enter a new archival world OR collapsing a whole room into a pinhole inside 3D word space (`Dd08TpPONpx f0280`, `f1017`) |
| **Concentric Pulsing Retro Optical-Wave BG** | `retro_wave_bg()` | `kind=50` | High-energy financial/biography hooks behind a cutout portrait & colliding giant numbers (`DYURMKHoayc`, `DhSwpH1oXzC`) |
| **3-Plane Chiaroscuro Crimson Rim Cutout** | `rim_lit_layer3d()` | `kind=43` | Tense Cold War / thriller / interrogation portraits lit sharply on one silhouette edge (`DhDGyiqSMKD`) |
| **Animated Selective-Color Focus Ramp** | `selective_color_layer()` | `kind=42` | Entering full color then draining surroundings to B&W while keeping the smoking-gun clue vibrant (`Dg2JFOSIKPd`) |
| **Curved Floating Paper + Torn-Paper Upward Dissolve** | `curved_paper_draw()` | `kind=15` + `38` | Living wind-flexing newspapers/memos that tear upward to reveal live 3D action underneath (`DffBJweOo9e` × `DhXxC38INW1`) |
| **Curved Arc Wipe / Jagged Drip Wipe / Wave-Warp** | `arc_wipe_card()`, `drip_wipe_card()`, `wave_warp_card()` | `kind=41, 44, 45` | Organic non-PowerPoint surface transitions (`Dg2JFOSIKPd`, `Dgm-Q8youTK`) |
