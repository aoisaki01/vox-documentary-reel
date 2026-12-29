# After Effects 2024 Headless Guardrails & Engineering Traps

Every guardrail below was learned the hard way across 7 headless AE 2024 revisions (`rev01`–`rev07`). Follow literally to avoid silent failures, off-screen jumps, or corrupted renders.

---

## 1. Exact Headless CLI Commands (Windows PowerShell 5.1)

### Compiling `.jsx` → `.aep` (Works Even When GUI `AfterFX.exe` Is Open!)
Without `-m`, `AfterFX.com -noui -r` forwards to an already-open GUI After Effects window and exits `0` without running your script! Always invoke an isolated headless instance with `-m -noui -s`:
```powershell
& 'C:\Program Files\Adobe\Adobe After Effects 2024\Support Files\AfterFX.com' `
  -noui -m -s "$.evalFile('C:/path/to/Build_Master.jsx');"
```
- **Pure-ASCII ES3 Gate (Run BEFORE invoking AE!):**
  ```powershell
  node -e "const fs=require('fs'); const buf=fs.readFileSync(process.argv[1]); if(buf[0]===0xEF&&buf[1]===0xBB&&buf[2]===0xBF){throw new Error('UTF8 BOM');} const s=buf.toString('utf8'); for(let i=0;i<s.length;i++){if(s.charCodeAt(i)>127){throw new Error('Non-ASCII at '+i);}} new Function(s); console.log('OK bytes='+buf.length);" Build_Master.jsx
  ```
- Use `\u201C` / `\u201D` escapes inside JS strings for typographic curly quotes (pure ASCII on disk, real curly quotes in AE).
- **Startup & Shutdown Discipline:**
  - Never call `app.project.close()` or `app.newProject()` at script startup (`-m` already launches a clean empty project).
  - Wrap everything in `try / catch / finally`: flush your log file, close with `app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES)`, and call `app.quit()` in `finally` so the `-m` headless process terminates cleanly without touching any open GUI AE session.

### Pre-Render Still QA (`ae_render_stills` MCP)
- Render **maximum 2 frames per call, strictly sequential** (never parallel calls — avoids RAM spikes).
- Inspect every PNG via `read_file` before committing to a full render.

### Full Master Render (`aerender.exe`) + GPU NVENC (`< 20 MB`)
```powershell
$tmp = 'G:\ae_turbo_tmp\master_raw.mov'
& 'C:\Program Files\Adobe\Adobe After Effects 2024\Support Files\aerender.exe' `
  -project $aep -comp 'Main' -s 0 -e ($totalFrames - 1) `
  -RStemplate 'Best Settings' -OMtemplate 'High Quality' `
  -mfr ON 100 -sound OFF -close DO_NOT_SAVE_CHANGES -v ERRORS_AND_PROGRESS -output $tmp

ffmpeg -y -i $tmp -c:v h264_nvenc -preset p6 -rc vbr -b:v 2950k -maxrate 4600k -bufsize 9200k `
  -pix_fmt yuv420p -af 'alimiter=limit=0.80:level=disabled:attack=0.1:release=50' `
  -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart $outMp4

Remove-Item -Force $tmp
```
- **NEVER pass `-mem_usage` alongside `-mfr ON 100`** (AE 2024 rejects the combination).
- Write temp ProRes `.mov` (`~130–150 Mbps`, `~750 MB` for 43s) to a fast scratch drive (`G:\ae_turbo_tmp\`) and delete immediately after verifying `NVENC_RC=0`.

---

## 2. Critical AE ExtendScript Math & API Traps

### Trap 1 — `setParentWithJump` vs `parent = rig` Coordinate Space
- `layer.setParentWithJump(rig)` attaches `rig` **without changing `layer.Position`**. That means `layer.Position` is interpreted directly in `rig`'s **layer space** (where `rig`'s top-left `[0, 0]` sits at `rig.Position - rig.Anchor`).
- When `rig` is created via `rig(c, name)` with `Anchor = [540, 960]` and `Position = [540, 960]`, `rig`'s layer space maps **1:1 to comp space** (`[540, 960]` is center, NOT `[0, 0]`!).
- **Bug prevented:** Never key a child of `rig([540, 960])` to `[0, -88]` expecting an offset from center — that shoots it to the top-left corner off-screen! Key it at `[540, 872]`. Conversely, children of a `[0, 0]`-anchored `makeNull` (`Anchor=[0,0]`) *do* use `[0, 0]` as center.

### Trap 2 — `ADBE Turbulent Displace` Property Indices!
`ADBE Turbulent Displace` property `4` (`ADBE Turbulent Displace-0004`) is **Offset (Turbulence)** — a 2D Point `[x, y]`, **NOT** Complexity! Passing a scalar throws an exception!
Always use exact indices:
- `property(1)` = Displacement (enum)
- `property(2)` = **Amount** (scalar)
- `property(3)` = **Size** (scalar)
- `property(4)` = Offset `[x, y]` (2D point)
- `property(5)` = **Complexity** (scalar)
- `property(6)` = **Evolution** (angle / expression)

### Trap 3 — Centered Text Anchors Ignore `ParagraphJustification` for Horizontal Spacing
When `addTextLayer()` centers `Anchor Point` to `[r.left + r.width/2, r.top + r.height/2]`, `LEFT_JUSTIFY` / `RIGHT_JUSTIFY` no longer anchors the edge of single-word layers! Always space multi-word staggered rows (`GET` / `THE` / `LINK.`) using measured widths from `sourceRectAtTime` or explicit centered X coordinates (`418`, `524`, `644`).

### Trap 4 — Track Matte + Halftone White Background
When using a halftone PNG (`tex_halftone_dots_full.png`, black dots on white) as a text drop-shadow via `htSh.setTrackMatte(shTxt, TrackMatteType.ALPHA)`, ALWAYS set `htSh.blendingMode = BlendingMode.MULTIPLY` so the white backing disappears and only crisp halftone dots darken the paper!

### Trap 5 — Zero Dark Edge Bleed on Directional Blur / Shockwaves
ALWAYS stack `ADBE Tile` (`Output Width = 135`, `Output Height = 135`, `Mirror Edges = 1`) **ABOVE** `ADBE Motion Blur`, `CC Radial Fast Blur`, `ADBE Optics Compensation`, or `ADBE Turbulent Displace` on every Adjustment Layer and full-bleed plate!

### Trap 6 — Headless-Safe Effects Allowlist (NEVER Use `ADBE Lumetri`!)
`ADBE Lumetri` can hang or crash `AfterFX.com -noui` on restricted GPUs. Stick exclusively to verified headless-safe matchNames:
`ADBE Tile`, `ADBE Motion Blur`, `ADBE Gaussian Blur 2`, `ADBE Exposure2`, `ADBE Brightness & Contrast 2`, `ADBE HUE SATURATION`, `ADBE Color Balance 2`, `ADBE Photo Filter`, `ADBE Tint`, `ADBE Tritone`, `ADBE Invert`, `ADBE Fill`, `ADBE Glo2`, `ADBE Drop Shadow`, `ADBE Linear Wipe`, `ADBE Turbulent Displace`, `ADBE Wave Warp`, `ADBE Roughen Edges`, `ADBE Optics Compensation`, `ADBE Posterize Time`, `ADBE Ramp`, `ADBE Shift Channels`, `CC Radial Fast Blur`, `CC Light Sweep`, `CC Page Turn`.

### Trap 7 — AE Classic 3D Camera & Adjustment Layer Rules
- Always convert headless `addCamera()` to a **One-Node Free Camera** (`cam.autoOrient = AutoOrientType.NO_AUTO_ORIENT`) before parenting to a 2-tier 3D Null Rig (`Cam_Drift_3D → Cam_Rig_3D → Cam3D`). Leaving Two-Node `Point of Interest` active fights parent `X/Y/Z` orbit rotations!
- **3D Pivot Nulls (`make3DGroup` & `make3DCamRig`):** ALWAYS set `Anchor Point === Position === pivotXYZ` (e.g. `[540, 960, 0]`) BEFORE calling `child.setParentWithJump(null)`. If `Anchor = [0, 0, 0]` while `Position = [540, 960, 0]`, children jump off-screen by `+[540, 960]`!
- **3D Tilted Background Overscan & Precomp Alpha:** In AE, a nested precomp's `bgColor` renders as **Alpha = 0** (transparent!) whenever a 3D plane tilts past the frame edge! When tilting a `Z > 0` backdrop plane (`X-rotation` pushes the bottom edge deeper into `+Z` and shrinks it in perspective!), keep `X-tilt <= 12°–15°`, overscan the plane to `>= 3000px` wide (or `1520–1580px` for non-tilted BG plates), AND place a deep 3D solid backing wall (`Z = +600`, `Scale = [450, 450, 100]`) behind it so zero gray corners ever peek through during extreme orbits!
- Never place a 2D Adjustment Layer (`direct()`, `addAdj()`) *between* 3D layers in a comp — it flattens AE's Classic 3D depth space! Place all 2D adjustment layers strictly at the **TOP** of the scene comp above all 3D layers & `Cam3D`.
- Never key `ADBE HUE SATURATION-0005` (`canVaryOverTime = false` in AE 2024); use `ADBE Tint-0003` (`Amount to Tint`, `0 → 94`) for animated full-color → monochrome desaturation ramps.
- For `CC Page Turn`, **`property(2)`** is `Fold Position [x, y]` and **`property(4)`** is `Fold Radius` (scalar) — `property(3)` is `Fold Direction` (scalar, not a point!).

### Trap 8 — PowerShell 5.1 Shell Syntax
Never chain commands with `&&` or `||` in Windows PowerShell 5.1. Use `;` and check `$LASTEXITCODE` explicitly (`if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }`).
