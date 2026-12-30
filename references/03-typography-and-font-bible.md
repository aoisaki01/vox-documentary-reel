# Typography, Font Choreography & Anti-Stretch Bible (`v5.0`)

Synthesized across **all 8 EarnEdits / Vox reference reels** + verified fixes for peer-AI text stretching (`1.7x` spaghetti text), missing word spaces (`RSLAVALETTE` / `TENGAHMALAM`), and top-edge clipping.

---

## 1. The 5 Universal Font Roles (Lock Max 3 Per Reel!)

Every reel MUST lock a cohesive **2–3 family typography system** (1 Hero Display + 1 Editorial Serif + 1 Technical/UI Mono or Pill Sans). Never mix 6 random fonts in one 45s video!

| Editorial Role | `studio.py` `font=` Key | Windows Primary → Safe Fallback | Best Used For |
|---|---|---|---|
| **1. Wide Oblique Hero Slam** | `'oblique'` | `PragmaticaBlackObl.otf` → `FRAHVIT.TTF` → `arialbi.ttf` | Cold-open 2-line power titles (`slam_lockup`) |
| **2. Heavy Condensed / Display** | `'heavy'` / `'pill'` | `FRAHV.TTF` / `NeueHaasGrotDisp-95Black` → `arialbd.ttf` | Blur-scramble headlines, floor ink, yellow tags, glossy pills (`ribbon_pill`, `flat_pop_word`) |
| **3. Editorial Italic Serif** | `'italic'` / `'georgia'` | `timesi.ttf` / `georgiai.ttf` → `ariali.ttf` | Polarity turns, Fixed-3D scattered space words, red cassette quotes, downward halftone plumes (`galway_slit_word`, `downward_plume_word`) |
| **4. Retro Display Card** | `'retro'` | `COOPBL.TTF` (Cooper Black) → `FRAHV.TTF` | Amber/orange retro billboard cards (`retro_card_pop` `kind=27`) |
| **5. Archival Mono / UI / Serif** | `'mono'` / `'serif'` / `'url'` | `consolab.ttf` / `timesbd.ttf` / `arialbd.ttf` | Dates, radar tags, dossier stamps, typewriter pills, newsprint headlines |

---

## 2. Three Ironclad Anti-Slop Typography Laws (Enforced in `studio.py`!)

1. **ALWAYS USE `text_fit()` — NEVER GUESS `(w, h)` IN RAW `text()`!**
   - Raw `text(m, st, w, h)` stretches glyphs to arbitrary rectangles (causing `0.59x` / `1.70x` spaghetti distortion!).
   - **`text_fit(m, st, h, max_w=4.15, c='ffffff', font='heavy', a=1.0, shadow=0.55, kind_id=24)`** locks exact natural glyph aspect ratio and proportionally shrinks `h` if `w > max_w` — **guaranteed zero stretched letters!**
2. **NEVER Negative-Track Space Characters:**
   - `studio.py` v5.0 automatically prevents negative `track` from shrinking `' '` space widths (fixing `TENGAHMALAM`, `RSLAVALETTE`, `BULANTERANG`). Prefer `track = 0` on display headlines and `track = 8..16` on tracked micro-subtitles.
3. **Mobile Legibility Floor & Safe-Zone Discipline:**
   - Minimum text height: **`h >= 0.22`** for mono/micro labels, **`h >= 0.34`** for editorial subtitles/quotes, **`h >= 0.44..0.72`** for hero display headlines!
   - **Strict Safe Zone at `cam()` (`eye=(0,0,9), lens=1.875`):** **`X ∈ [-2.15, +2.15]`**, **`Y ∈ [-3.05, +2.90]`**.
   - **Backing Scrim (`soft()`):** Always place `soft(T(x, y, z-.04), w*1.45, h*2.8, '0a0c10', 0.62)` behind light typography over busy photographic 3D backgrounds.
   - **Anti-Clipping Exit:** Fade alpha cleanly to `0.0` BEFORE outgoing text crosses `|Y| = 3.5` (never leave clipped `...MBER` hanging at the top border!).
   - **Zero Text-on-Text Collisions During Overlaps:** Honor `fade_out` in EVERY overlapped scene AND avoid putting outgoing & incoming hero titles at the exact same `Y` coordinate during a crossfade!

---

## 3. All 16 Kinetic Typography Choreographies (Rotate `>= 3–4` Distinct Ones Per Reel!)

NEVER repeat a single generic fade-tilt `ink()` helper 36 times! Pick kinetic animations motivated by each beat's visual world (all built directly into `scripts/diorama3d/lens.py`!):

| # | Helper (`lens.py`) | Reference Origin | Exact Motion & Visual Signature |
|---|---|---|---|
| **1** | `blur_scramble_title()` | `DhXxC38INW1 T01` | Characters materialize in random hash order out of soft radial blur clouds before snapping sharp |
| **2** | `slam_lockup()` | `DffBJweOo9e S01` | Unified 2-line wide oblique 3D scale slam (`2.25x → 1.0x`) + crimson glow + metallic light sweep + tracked subtitle |
| **3** | `ribbon_pill()` | `DffBJweOo9e S03` | Glossy beveled crimson pill (`kind=12`) unfolds horizontally from sliver (`0.14x → 1.0x`) while letters sweep L→R with white light-blur trail |
| **4** | `blur_wipe_pill()` | `Dgm-Q8youTK S04/14` | Pill stretches open while a glowing vertical white blur-bar sweeps across revealing bold text behind it |
| **5** | `yellow_tag_wipe()` | `DhXxC38INW1 T05` | Rough dry-edge `#F4EB18` yellow highlighter block (`kind=35`) wipes L→R behind crisp dark heavy label |
| **6** | `red_pen_oval()` | `DhXxC38INW1 T03/11` | `16 fps` stepped rough hand-drawn `1.18`-loop red pen circle (`kind=36`) circling dates/names/headlines |
| **7** | `flat_pop_word()` | `DffBJweOo9e S05/14` | Paper-grit flat ink (`kind=24`) popping cleanly word-by-word (`1.22x → 1.0x`, `7f`), zero grey 3D extrusion sides |
| **8** | `retro_card_pop()` | `DffBJweOo9e S12` | Textured amber/orange rounded card w/ crisp thin white rim (`kind=27`) springs open (`0.16x → 1.0x`) + Cooper Black word pops |
| **9** | `galway_slit_word()` | `DhfXhSQuWc5 S07` | Pure vertical bottom-to-top rise (`dec4` `7f`, zero scale bounce!) paired with 1f yellow ↔ dark polarity flips |
| **10** | `ghost_box_wipe()` | `DhIQx3QRPie S05` | Blurred light-gray ghost text swept L→R by crisp dark highlight box revealing sharp white words |
| **11** | `downward_plume_word()` | `DhDGyiqSMKD S09` | Neon-yellow `#F6FF01` italic serif with **strictly downward (`+Y`) dotted halftone cast plume** (`kind=46`, zero top halo!) |
| **12** | `typing_pill()` / Fixed-3D `italic` | `DffBJweOo9e`, `Dguj`, `Dd08` | Blinking-cursor `|` char-by-char typewriter (`8–12 cps`) OR glowing italic words pinned at fixed staggered 3D `(X, Y, Z)` coordinates while camera flies backward & un-rolls |
| **13** | `focus_snap_word()` | `Dd08TpPONpx f0013` | 3D-wall-anchored word snapping from bokeh `dof=2.4` blur + `1.14x` scale into crisp focus (`8f`) *behind* foreground subject cutouts |
| **14** | `underline_type_reveal()` | `Dd08TpPONpx f0080` | Ghost-blurred full string underneath while crisp oblique digits/words type L→R synced to a shooting crimson underline bar (`1892`) |
| **15** | `tape_callout_badge()` | `Dd08TpPONpx f0150`, `DhDG` | Torn jagged `#FDEC18` yellow masking-tape name badge pinned directly onto a 3D subject cutout (moves & defocuses in the subject's Z-plane!) |
| **16** | `block_caret_type()` | `Dd08TpPONpx f0885` | Editorial cutting-mat typewriter led by a **solid glowing white rectangular cursor block (`█`)**, pairable with hand/brush interaction |

### Editorial Emphasis & Censorship Details
- **Asterisk Redaction (`DhfXhSQuWc5`, `DffBJweOo9e`):** Subtle documentary platform-safety redaction (`TER*ORIST`, `NUCL*AR`, `di*d.`) when narrating sensitive topics on TikTok/Reels.
- **Hierarchy Rule:** Every beat has **1 Primary Focal Anchor** (`h = 0.44–0.66`) + at most **1 Secondary Context Anchor** (`h = 0.24–0.34`, separated by `>= 0.55` Y units) — **NEVER 4 equal-weight centered PowerPoint lines stacked on top of each other!**

---

## 4. How to Invent Custom Text & Motion Animations From Scratch (Beyond the 16 Helpers!)

NEVER feel restricted to the 16 built-in helpers — invent story-native kinetic text animations using these **5 exact `@earn.edits` physics formulas**:

1. **Exact Frame Sync From `whisper_words.json`:**
   - Convert every spoken word's exact start time directly into frame numbers: `hit_f = int(round(word["start"] * 30.0))`.
   - Launch impact headlines **`0f` to `-1f`** on the stressed syllable; launch background wipe bars **`-2f`** ahead so the wipe lands right on the consonant!
2. **The 5 Standard Easing Curves & Exact Frame Budgets (`30 fps`):**
   - **Word Pop / Focus Snap:** `u = dec4(f, hit_f, hit_f + 7)` (`6–8 frames` — explosive fast launch, silky long settle; NEVER linear!).
   - **Pill / Highlight Wipe / Underline Sweep:** `u = dec4(f, hit_f, hit_f + 14)` (`12–16 frames`).
   - **Multi-Word Stagger Cadence:** Stagger successive words by exact `whisper_words.json` intervals OR `3–5f` for punchy 3-word stacks (`S01`: `"What if"` → `"Fear"` → `"Painting?"` with mixed scales `0.26 / 0.72 / 0.44`).
   - **Physical Hanging/Swing:** `pendulum_hang(T(x, y_nail, z), f, hit_f, init_deg=-26)` for hanging signs, tags, or frames.
   - **Continuous Drift:** Always layer a slow `0.08–0.18` unit camera or Z-drift via `key()` PCHIP splines so settled text NEVER looks frozen dead!
3. **3D-Space Text Sandwiching (True `@earn.edits` Depth!):**
   - Don't dump all text onto a 2D HUD overlay AFTER `cam()` reset! Place dramatic headlines (`What if Fear`, `THE ZODIAC KILLER`, `FALSE ALARM`) **INSIDE 3D `cam()` space at `Z = -0.6..+0.0`** *behind* foreground characters (`Z = +0.5..+1.5`) and smoke (`Z = +2.0`), so the subject & smoke physically pass IN FRONT of the typography!
4. **Split-Color Impact Contrast + Size Hierarchy:**
   - Pair a small muted/italic setup line (`h = 0.24`, white `#F8F6F0`) with a massive saturated hero word (`h = 0.62–0.74`, crimson `#EC0B23` or electric yellow `#F6FF01`) — e.g., `FALSE` (white) / `ALARM` (yellow), `THE` / `ZODIAC` (white) `KILLER` (red), `What if` (tiny italic) `Fear` (giant red italic).
5. **Custom Per-Word / Roaming-Light Swap Pattern:**
   - For high-tension reveals (`Dd08TpPONpx f0563–0604`), show **1 single italic word at a time** dead-center (`And` → `here's` → `a` → `strange` → `fact`), hard-swapping strictly on `whisper_words.json` boundaries while a **`roaming_spotlight()`** sweeps across the dark grid behind it — **zero scale bounce**, letting light + vocal rhythm carry 100% of the drama!
