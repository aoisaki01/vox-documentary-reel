# Scene Variation Cookbook (28 Archetypes × 12 Transitions × 5 Cadences)

Synthesized from full forensic frame-by-frame dissections & contact-sheet audits of **6 EarnEdits / Vox reels**:
1. **`DhfXhSQuWc5`** (9/11 & Operation Neptune Spear — archival collage, Esri satellite map, marker hands, portal zoom)
2. **`DhIQx3QRPie`** (EarnEdits Plugin Showcase — 12fps classroom, 10-card carousel, ghost-box wipe, redacted AE drag strobe, live Fill picker)
3. **`DhDGyiqSMKD`** (Stanislav Petrov 1983 Bunker — 3-plane chiaroscuro, cyclic green→amber→red CRT strobe, stitched panoramic pan, downward halftone cast plume)
4. **`Dg2JFOSIKPd`** (Mary Celeste 1872 Ghost Ship — selective-color desaturation ramps, Wave-Warp vanish, turbulent ripple rings, `CC Page Turn` newspaper, woven denim type, frosted-glass pill)
5. **`DgujeppoY3a`** (CERN 1990 First Website — 20→25fps pulldown, Bliss meadow/pixel sky, live-hand CRT desk, progressive HTML reveal, foreground crowd-occlusion wipe, blueprint kinetic grids)
6. **`Dgm-Q8youTK`** (Zodiac 1969 Cipher Letters — 18fps cadence, 6px radial dot-matrix, RGB tri-column press room, emerald baize `Multiply` redactions, 4-sheet `CC Page Turn` + comet border glows)

---

## Mandatory Scene Diversity Contract (Anti-Repetition Law)

Never build every reel with the same 5 templates or flat 2D pans! For every `30–50s` reel (`10–14` scenes):
1. Pick archetypes from **at least 3–4 distinct Visual Worlds** below (zero back-to-back duplicate archetypes).
2. Alternate **surface polarity** (dark atmospheric ↔ bright archival paper ↔ saturated color/yellow/blue/crimson ↔ textured wood/baize/denim) on **`>= 70%` of cuts**.
3. Rotate **at least 3–4 distinct Transition Mechanics** from Section 2 (never WhipOut on every cut!).
4. Use **TRUE 3D Cameras (`make3DCamRig`, `camOrbit3D`, `set3D`, `add3DCardFlip`) on at least `60–75%` of scenes** — combining 3D multi-plane Z-parallax (`BG +260 / Hero 0 / FG -180`), 3D tilted terrain/tabletop flyovers, 3D card flips, Dutch-roll dolly orbits, and crane pull-backs!
5. Match **Cadence Flavor** (Section 3) and **Color Palette** (Section 4) to the subject genre.
6. **Precomp Overlap Rule for Arc/Drip Transitions:** When using `addCurvedArcWipe` or `addDripMatteWipe` over a cut (`8–10f`), always make the outgoing scene precomp **`+10f` longer** so the incoming matte wipes directly over the live moving outgoing scene (zero dark comp gap!).

---

## 1. The 28-Archetype Scene Library (Grouped by 5 Visual Worlds)

### World 1 — Archival Investigation & Conspiracy (`DhfXhSQuWc5`, `Dgm-Q8youTK`)

| ID | Archetype | Visual Anatomy & Exact Motion | Best Narrative Beat |
|---|---|---|---|
| **A01** | **Cloud-Parting Cold Open + Impact Turbulence** | Backlit wispy cloud curtain parts (`f00–12`) revealing graded real skyline/bunker → moving threat enters L→R → structural large-wavelength `ADBE Turbulent Displace` (`Size 145–175`, `Amount 18–24`) + crimson flash + tight fireball (`Screen`) + feathered dark smoke. | Opening 2–3.5s hook / catastrophe |
| **A02** | **10fps Editorial Dossier Contact Sheet** | Steady off-white paper + dry-brush yellow acrylic header + `12–19` archival mugshots/cards popping center-out on `10fps` with Galway `ExpoOut` (`12/92`) vertical settle (zero dizzy random wobble). | Listing suspects, victims, key actors, evidence items |
| **A03** | **Real Esri Satellite Map + 45° Aerial PiPs** | Dark monochrome Esri mosaic (`3200x2400`) + glowing Catmull-Rom routes (`Trim Paths`) + auto-oriented vehicles + white-bordered `z=16` aerial PiPs wiping in at `45°` + 10–14 waypoint smooth Bezier flight camera. | Geography, routes, spread, military/supply movements |
| **A04** | **Overhead Hand Placement + Tip-Locked Marker Circle** | Left B&W real hand sweeps torn-paper cutout onto paper → right selective-color hand (Anchor Point locked to `hand_tip.json`) physically traces double-pass yellow grease-pencil circle + wipes yellow name bar. | Identifying a key suspect, founder, or culprit |
| **A05** | **Pre-Frame Overlapping Decade Timeline** | Transparent-BG timeline axis glides in across top `14f` *before* previous scene exits → fast horizontal whip pan across years (`Direct Blur 18–44px`) → dead-calm settle on target year with yellow date pill pop & peripheral blur softening neighbors. | Time skips, multi-year hunts, historical chronology |
| **A06** | **Orbiting 4-Pose Sticker Squad + Zero-Jump Portal Zoom** | Tilted polaroid/site photo orbited by 4 distinct white-outlined silhouette cutouts (2×2 sheet, subtle chromatic fringe) → glowing yellow polygon outline + mono location tag → coordinate-locked `screenSpacePortal()` zoom (`100%→1180%`) into monochrome interior. | Raids, headquarters, zooming inside a secret place |
| **A07** | **4-Sheet `CC Page Turn` Board + Comet Glow Trails** | Dark charcoal slate board (`#302C2B`) → 4 evidence/cipher sheets unroll via diagonal `CC Page Turn` (`8f`), bottom row held in shallow DOF blur → sequentially cycling glowing `ADBE Trim Paths` comet trails (`red → yellow`) orbiting each sheet → vertical exponential WhipOut→WhipIn pan to solo sheet. | Multi-part evidence, unsolved files, comparing 4 documents |
| **A08** | **RGB Tri-Column Newsroom + Desaturating Desk Tilt** | Curved bottom-arc reveal onto 3 vibrant vertical color panels (crimson `#BD0218` / cyan-blue `#128AEB` / emerald `#14ED0B`) with crisp white vertical dividers & masthead typography → camera tilts down onto overhead walnut desk as RGB walls desaturate to dark monochrome (`ADBE Tint`) while 3 document strips scroll horizontally. | Media frenzy, 3 rival institutions/companies/newspapers |
| **A09** | **Emerald Baize Evidence Desk + 3D Unfold + `Multiply` Redactions** | Asymmetric 1-frame `60%` horizontal slide reveal onto emerald felt (`#278A60`) → letter enters with 3D paper-unfold rotation → `MULTIPLY`-blended scarlet/yellow highlighter strokes (`addMultiplyHighlighter`) keep ink readable underneath → secondary clipping slides out from *behind* the letter + italic serif callouts above. | Smoking-gun letters, leaked memos, decoded secrets |
| **A10** | **Moonlit Silhouette + Masked Crimson Tint + Crosshair Ignition** | Defocused moonlit cyan sky (`#25434A`) dissolves to standing hooded/silhouette figure → masked crimson tint highlights clothing (`#8E2026`) → glowing white crosshair/emblem blooms (`ADBE Glo2`) synced to #1 SFX peak + 2 hand-drawn 6fps boiling white callout arrows (`Trim Paths`). | Describing a mysterious perpetrator, disguise, or symbol |

---

### World 2 — Cold War Chiaroscuro & Tactical Alert (`DhDGyiqSMKD`)

| ID | Archetype | Visual Anatomy & Exact Motion | Best Narrative Beat |
|---|---|---|---|
| **A11** | **3-Depth-Plane Chiaroscuro Bunker / Conference Room** | Split into **3 real depth planes**: (1) dark monochrome room BG + overhead cage lamp / gooseneck desk lamp light cone, (2) hero cutout (optionally sharp crimson rim outline `#A5102C` on left/top only, or switching from B&W to **warm natural color** against a green-tinted colleague!), (3) **blurred foreground dark head/shoulder silhouettes** + acid-yellow desk paperwork bounce. | High-tension decision room, boardroom, crisis moment |
| **A12** | **Cyclic CRT Radar Hue-Ramp Strobe + Sweep Blips** | Olive-brass/beige CRT bezel (`#C3CB47`) + dual analog gauges + Russia/world map or polar radar (`RDR-07`) → **smooth 2-frame amber hue transition** between green (`#14F541`) and crimson (`#D30015`) via `addCrtHueRampStrobe()` (never harsh binary snap!) + rotating sweep wedge (`144°/s`) triggering exponential-decay red blips. | Alerts, system failures, radar/financial warning spikes |
| **A13** | **Stitched Panoramic Lateral Pan (`16f` Zero-Cut Link)** | Stitch two adjacent room plates side-by-side (`2160×1920` wide canvas) so the camera pans continuously over `16f` from a CRT console right edge directly into the adjacent server rack & red-alert officers — zero hard cut! | Connecting cause (instrument) to human reaction |
| **A14** | **Aerial Halftone Map + Nose-Up Formation Drift** | High-contrast monochrome halftone city map scrolling downward (`+Y`) under slight bank/rotation + 5 top-down cutouts (jets/missiles/drones) holding nose-up (`-Y`) with shallow DOF edge blur and diagonal dark cloud shadow band. | Incoming threats, aerial sweeps, logistics scale |
| **A15** | **Overhead Walking Crowd on Paper + Halftone Shadows** | Hard polarity flip to bright archival white paper (`#EAEAEA`) → 2 rows of overhead modern people drifting horizontally (`-55..-70 px/step`) casting `30°` diagonal halftone-screened contact shadows + opening `12–15°` Dutch roll settling upright. | Everyday public unaware of danger, mass-market scale |

---

### World 3 — Historical Mystery & Selective-Color Cinema (`Dg2JFOSIKPd`)

| ID | Archetype | Visual Anatomy & Exact Motion | Best Narrative Beat |
|---|---|---|---|
| **A16** | **Animated Full-Color → Selective-Color Desaturation Ramp** | Scene enters in **rich full color** for `15–20f`, then ramps surrounding `ADBE HUE SATURATION` down (`0 → -90`) over `24–30f` (`addSelectiveColorRamp`) while the feathered hero mask (cargo, dining table, key person) stays vibrant full color! | Drawing viewer eye to one intact clue amid a ghost scene |
| **A17** | **Wave-Warp Exposure Vanish (Crowded → Empty)** | Match-framed "before" (crowded/warm) and "after" (empty/stormy) plates bridged by `addWaveWarpVanish()`: `+1.55 EV` flash + sinusoidal vertical `ADBE Wave Warp` + vertical motion smear decaying over `5–6f` into eerie stillness. | Disappearances, sudden collapse, before/after shock |
| **A18** | **Turbulent Concentric Ripple Rings + 3D Y-Flip Cutout** | Desaturated background overtaken by expanding blue/white concentric ripple bands (`ADBE Turbulent Displace` wavy edges) while central object cutout executes a crisp 3D Y-axis flip (passing edge-on sliver) over the rings. | Turning point, mystery deepening, ripple-effect metaphor |
| **A19** | **Heavy-DOF Observer + Dashed Cobalt Spotlight + RGB-Split Tritone** | Heavy foreground DOF blur (`spyglass` / witness) looking toward sharp target framed inside a rotating dashed white circle on vibrant cobalt (`#309DEF`) → camera pushes past foreground → 4f magenta/cyan `addRgbSplitFlash()` snaps into B&W storm + red/orange `ADBE Tritone` hero! | Eyewitness discovery, ominous revelation |
| **A20** | **Scuffed Crimson / Oak Newspaper Flatlay + `CC Page Turn` + 3-Line Highlight** | Rich scuffed crimson (`#AB2F3E`) or warm oak desk (`#82452E`) + angled vintage newspaper with bottom-right `CC Page Turn` curled corner & cast shadow + bottom-left tilt-shift DOF blur + 3 staggered `MULTIPLY` `#F1FF00` highlighter strokes (`addMultiplyHighlighter`) + optional mid-scene radial zoom-blur slam. | Historical proof, press headlines, official records |
| **A21** | **Overhead Cutting Mat + Fanning Year Tiles + Selective Strobe** | Cyan cutting mat (`#1D8AC0`) with ruler ticks + first digit (`1`) already centered as remaining digits (`8-7-2`) fan rightward behind it → 4f strobe where mat/desk **desaturate** to neutral gray while tiles **luminance-invert** to black (`f1–2`), then charcoal mat + white tiles (`f3–4`), pulling back to warm oak desk + silver photo card. | Iconic year reveal (`1872`, `1990`, `2008`) with tactile punch |

---

### World 4 — Retro Tech, Blueprint & Internet History (`DgujeppoY3a`, `Dg2JFOSIKPd S14`, `Dgm-Q8youTK S14`)

| ID | Archetype | Visual Anatomy & Exact Motion | Best Narrative Beat |
|---|---|---|---|
| **A22** | **Bliss / Pixel-Mosaic Sky + Cascading Win95 Browsers** | Smooth Bliss sky or chunky nearest-neighbor mosaic sky (`#4C6980`) + CRT subpixel lattice (`tex_crt_aperture.png`) + floating Win95 navy-bar (`#221B82`) browser cards cascading in with 3f additive white glow flash (`f0–2`). | Internet history, tech nostalgia, platform evolution |
| **A23** | **Amber/Sunlit CRT Desk + Live Typing + Progressive HTML & Search Pill** | Warm vintage CRT monitor desk with live/animated hands typing → HTML page reveals line-by-line progressively + snap-zoom jump → or cyan radial stage (`#24C4F2`) with rounded search bar typing URL (`~8–11 cps` + `4 Hz` blinking caret `|`). | Coding origins, websites, digital milestones |
| **A24** | **Blueprint Royal-Blue / Dark-Matte Grid Kinetic Type** | Deep royal-blue (`#092398`) or matte charcoal (`#131313`) subtle drifting grid (`+14px/s X, -9px/s Y`) + angled bold sans/white-glow words (`1990` + red underline, `JUST TEXT AND LINKS` with slight staggered Y baseline) + hard cuts. | Fast manifesto beats, crisp thesis statements, contrast lists |
| **A25** | **Vintage CRT / Sideboard Pull-Back Outro + Frosted-Glass / Neon Pill CTA** | Vintage CRT TV on antique sideboard or full 90s PC desk pulls back → screen displays mixed-weight headline or embedded live playing video → **Frosted-glass pill** (`addFrostedGlassPill`) expands from small red circle over antenna OR **neon-green pill** (`#34FF45`) expands horizontally from center revealing URL behind a glowing white blur-bar + caret. | High-converting outro CTA, brand/link reveal |

---

### World 5 — High-Retention Kinetic Type, Carousel & Meta UI (`DhIQx3QRPie`, `DhfXhSQuWc5`, `DhDGyiqSMKD`)

| ID | Archetype | Visual Anatomy & Exact Motion | Best Narrative Beat |
|---|---|---|---|
| **A26** | **Bell-Curve Card Carousel + Overlapping Ghost-to-Black Box Wipe** | `7–10` vertical cards on soft gray cyclorama whipping left on symmetric SFS bell curve (`-187 px/f`, `86/86` ease + velocity-linked directional blur) → overlapping `10f` before exit, `addGhostBoxTextWipe()` sweeps a crisp black matte box left-to-right over blurred light-gray ghost text, revealing sharp white words mid-letter! | Showcasing portfolio, rapid case studies, "just pick your style" |
| **A27** | **4-Card Style Fan + 6fps Boiling Arrows + Meta AE Drag & Fill Picker** | 4 staggered cards fanning in to VO pops with `6fps` boiling hand-drawn arrows → zoom-out revealing AE workspace → cursor drags card into timeline → **3-beat Redacted Drag Strobe** (`2f` inverted skeleton-bar drag plate → `1f` dark scene → `2f` inverted scene) → Fill Color Picker slides up sweeping neutral gray `#A5A5A5` → vivid green `#26B800`. | Creator/tool breakdowns, behind-the-scenes meta edits |
| **A28** | **Polarized Editorial Typography (3 Flavors)** | **(a) Galway Slit-Mask Polarity Flips** (`addGalwayPolarityWord`): yellow ↔ dark paper snaps, pure bottom-to-top vertical italic serif + halftone shadow + rough ink underline. **(b) Downward-Only `+Y` Halftone Cast Plume** (`addDownwardHalftonePlume`): neon-yellow italic on `#272727` charcoal with halftone plume strictly below baseline (zero top halo). **(c) Woven Denim Scattered Drop** (`Dg2JFOSIKPd S11`): 7 italic serif words drop onto indigo ribbed denim with multi-step downward shadows; exit directional blur hits **words only** while denim stays sharp! | Emotional climax, thesis drop, poetic pause before Act 3 |

---

## 2. The 12 Signature Transition Mechanics (Stop Using Only WhipOut!)

| # | Transition Name | Duration | Exact AE Implementation (`ae_motion_lib.jsxinc` / native) | Reference Origin |
|---|---|---:|---|---|
| **T01** | **Velocity-Continuous WhipOut → WhipIn** | `8–12f` | Exit `openOut=1.8–2.25` → Entry `openIn=1.6–1.85` + `direct()` (`ADBE Tile` above `ADBE Motion Blur` peaking at cut) + `-110ms` whoosh. | All 6 reels |
| **T02** | **Curved Circular Arc Wipe (Bottom-Up / Top-Down)** | `6–10f` | `addCurvedArcWipe()`: huge circular Bezier mask sweeping up or down with optional white bloom edge (`+0.35 EV`) + soft feather. | `Dg2JFOSIKPd S05`, `Dgm-Q8youTK S03/S07/S09/S11` |
| **T03** | **Jagged Vertical Drip Matte Wipe** | `5f` | `addDripMatteWipe()`: downward-wiping matte solid warped by `ADBE Turbulent Displace` (`Size 65`, `Amount 95`, stretched vertical) as Alpha Track Matte! | `Dg2JFOSIKPd S06→S07` |
| **T04** | **Foreground Crowd-Occlusion Silhouette Wipe** | `4–6f` | Dark blurred curved head/shoulder RGBA cutout sweeps diagonally upward-right across lens to wipe-reveal a lower-third bar or cut cleanly behind the silhouette! | `DgujeppoY3a S06→S07`, `Dgm-Q8youTK S01→S02` |
| **T05** | **Wave-Warp Exposure Vanish** | `5–6f` | `addWaveWarpVanish()`: `+1.55 EV` flash + sinusoidal vertical `ADBE Wave Warp` + vertical motion smear across match-cut plates. | `Dg2JFOSIKPd S07→S08` |
| **T06** | **Coordinate-Locked Portal / Cursor Iris Zoom** | `8–14f` | `screenSpacePortal()` polygonal iris (`100%→1180%`) OR circular pixelated iris blooming out from a `+` cursor click (`0→2400px` in `0.24s`). | `DhfXhSQuWc5 S10→S11`, `DgujeppoY3a S11→S12` |
| **T07** | **1f Cobalt-Blue / 2f Layered Hue-Luma Remap Flash** | `1–2f` | Instant 1f `#140DFA` strobe (`HOLD`) OR 2f separate masked color remaps (bg → bright aqua `#84E9DD`, card → vivid green `#29A534` — richer than plain invert!). | `DhfXhSQuWc5 S06`, `Dg2JFOSIKPd S10` |
| **T08** | **4f Magenta/Cyan RGB Split + Exposure Slam** | `4f` | `addRgbSplitFlash()` (`ADBE Shift Channels` R/B offset `±14px` decaying over `4f`) + `+1.45 EV` flash + vertical smear + horizontal oval wave stretch. | `Dg2JFOSIKPd S12` |
| **T09** | **1-Frame Hard Polarity Flip** | `1f` | Instant jump bright white/yellow paper (`luma 228`) ↔ deep charcoal (`luma 36`) on an exact spoken syllable + sub-hit. | `DhfXhSQuWc5 S07`, `DhDGyiqSMKD S02/S04/S09` |
| **T10** | **Words-Only Directional Blur Exit** | `3–4f` | Apply `ADBE Motion Blur` strictly to foreground typography layers while textured background (denim/paper) stays 100% razor-sharp! | `Dg2JFOSIKPd S11→S12` |
| **T11** | **Asymmetric 60%-Jump Baize Slide Wipe** | `6f` | `f0→f1` snaps `60%` across screen in 1 single frame (`HOLD` or ultra-steep launch), then glides smoothly across the remaining `40%` over `5f`! | `Dgm-Q8youTK S07→S08` |
| **T12** | **Horizontal Blur-Wipe Pill / Date Reveal** | `8–12f` | Glossy beveled crimson/green date pill (`DECEMBER 1968`) or URL unveils left-to-right behind a streaking horizontal `ADBE Motion Blur` mask + white blur-bar caret. | `Dgm-Q8youTK S04/S13/S14` |

---

## 3. Editorial Cadence & Texture Matrix (5 Verified Flavors)

Keep `Main` comp at **`30.0 fps CFR`** (or `25.0 fps CFR` if matching European PAL sources) and pick the cadence matching your story's mood:

| Cadence Flavor | Effective FPS | Where Used | Texture & Optical Pairing |
|---|---:|---|---|
| **Artisanal Documentary (Default)** | **`15 fps`** (`on-2s`) | `DhfXhSQuWc5`, `DhDGyiqSMKD`, `Dg2JFOSIKPd S10–11` | Steady paper + 45° halftone oval + radial peripheral lens blur (`15–24px`). |
| **True-Crime Editorial Stop-Motion** | **`18 fps`** (`6/10` frames) | `Dgm-Q8youTK` (Zodiac) | Global **`6 px` square dot-matrix overlay** (feathered radial center mask, placed *above* captions!) + dark crimson/charcoal contrast. |
| **Tactile Dossier / Chalkboard Lo-Fi** | **`10–12 fps`** (`on-3s` / `2f-3f`) | `DhfXhSQuWc5 S04`, `DhIQx3QRPie S01` | Stippled chalk / archival mugshot grids / `6 fps` boiling hand-drawn arrows (`posterizeTime(6)`). |
| **Retro Computer Pulldown** | **`20 fps`** (`f%5==1` hold) | `DgujeppoY3a` (CERN 1990) | CRT aperture grille / RGB subpixel lattice + Win95 chrome + subtle `2–3%` mono noise. |
| **High-Velocity Showcase / UI Whip** | **`30 fps` native** | `DhIQx3QRPie S04–10`, `Dg2JFOSIKPd` ocean/ship | Pure `30 fps` velocity whips (`-187 px/f`) + velocity-driven `ADBE Motion Blur`. |

---

## 4. Curated Color & Lighting Palettes (Programmatically Sampled Across All 6 Reels)

| Palette Name | Primary Ground | Secondary Ground | Hero Accent 1 | Hero Accent 2 | Mood |
|---|---|---|---|---|---|
| **Archival 9/11 & Vox Classic** | `#E2E2E2` (light paper) | `#212121` (charcoal) | `#EFEA18` (editorial yellow) | `#D92027` (alert crimson) | Investigative, bold, iconic |
| **Cold War Nuclear Bunker** | `#181818` (bunker shadow) | `#272727` / `#EAEAEA` | `#EEFF2B` / `#F6FF01` (acid yellow) | `#D30015` / `#14F541` (CRT red/green) | Paranoid, tactical, tense |
| **Maritime Mystery & Denim** | `#1B57B5` / `#182C63` (ocean/denim) | `#AB2F3E` (scuffed crimson) | `#F5EFCB` (aged newsprint) | `#DB9820` / `#EA5435` (marker/tritone) | Atmospheric, classic, eerie |
| **Retro 90s Web & Blueprint** | `#092398` (blueprint blue) | `#131313` / `#24C4F2` (dark/cyan) | `#F1FF00` (Multiply marker) | `#E40009` / `#221B82` (crimson/Win95 navy) | Nostalgic, crisp, tech history |
| **True-Crime Zodiac Noir** | `#202020` / `#302C2B` (slate) | `#278A60` (emerald baize) | `#E7000D` / `#D5182E` (scarlet) | `#FCE625` / `#25434A` (yellow/cyan fog) | Gritty, forensic, ominous |
| **Modern Studio Showcase** | `#CBC8CC` (studio cyclorama) | `#19161A` / `#F5F2F6` (AE dark/CTA) | `#26B800` / `#34FF45` (neon green) | `#0C9BF6` (UI azure) | Clean, kinetic, creator/SaaS |
