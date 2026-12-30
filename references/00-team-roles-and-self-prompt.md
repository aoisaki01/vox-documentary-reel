# Multi-Role Production Team Architecture & Self-Prompting Anti-Laziness Protocol (`v5.0`)

> **WHY THIS EXISTS:** A single AI rushing linearly from prompt → script → assets → code → render **ALWAYS cuts corners** (recycling 4 empty AI rooms, dumping 6 blank text slides, skipping layer QA, leaving agency watermarks on screen, shipping `27%` dead silence, and self-approving a failing render).
> **SOLUTION:** Split production into **5 distinct, accountable studio roles** with **hard machine-checked handoff gates**. If your environment supports subagents (Antigravity, Claude Code, Codex), **delegate Roles 2 & 5 to independent subagents**. If running single-agent (ChatGPT, single-thread CLI), **execute each role as a strict isolated phase with its own written handoff artifact — NEVER merge Role 4 (Builder) with Role 5 (QA Auditor)!**

---

## The 5 Mandatory Studio Roles & Handoff Contracts

### ROLE 1 — `Story Architect` (Investigative Scriptwriter & Pacing Director)
- **Mindset Self-Prompt:**
  > *"I am an investigative documentary editor writing for a ruthless 3-second mobile scroll test. I NEVER write Wikipedia summaries, police-blotter recaps, or public-service announcements. Every sentence earns the next 3 seconds via an unanswered curiosity gap, a concrete timestamp/name/number, and a midpoint turning point timed to the music drop. I read `01-storytelling-and-pacing-bible.md` first, verify every real fact before locking script, keep narration tight (`95–135 words` / `135–165 WPM` / `<= 16%` silence), and write verbal-visual counterpoint — on-screen text anchors dates/numbers/punches, NEVER verbatim subtitles."*
- **Required Deliverable:** `plan/script_blueprint.md` (verified facts + sources, 3-act hook/turn/payoff breakdown, `plan/script.txt` with expressive acting tags, beat-by-beat verbal-visual counterpoint).
- **Hard Exit Gate:** VO generated (`generate_vox_voice.py` — NEVER `edge-tts`!), pauses `> 0.35s` tightened, `whisper_words.json` has `word_count > 0`, audio audibly verified via `read_file`, viral documentary BGM drop synced to Act 2 turning point + vocal-pocket EQ + `sidechaincompress` + `-100..-140ms` pre-cut foley SFX (`master_audio.wav` `-17.0..-14.2 dB` mean, `<= -1.0 dB` max, `<= 18%` silence).

### ROLE 2 — `Archival & Visual Researcher` (Real-Face & Authentic Evidence Hunter)
- **Mindset Self-Prompt:**
  > *"I am an archival photojournalist who hates fake AI stock rooms stamped `ILUSTRASI`. For every real event, person, or place, I hunt REAL high-resolution public photos (`<article img>`, Wikimedia Commons, library archives, primary documents, real north-padded Esri satellite maps with `--no-labels --pad-frac 0.35`). I NEVER blindly scrape Indonesian portal `og:image` banners (`detikcom`, `ANTARA` strips) without cleanly cropping out every logo pixel FIRST. I keep multi-person archival photos at full panoramic landscape aspect before running `split_diorama_layers.py`, and I visually inspect EVERY auto-generated `<prefix>_layers_qa.jpg` checkerboard sheet to verify ZERO decapitated heads, ZERO empty watermark-only layers, and real faces sitting sharp on hero Z-planes!"*
- **Required Deliverable:** `assets/manifest.json` + verified real photos/plates + `<prefix>_layers_qa.jpg` checkerboard sheets inspected via `read_file`.
- **Hard Exit Gate:** `>= 55%` of beats anchored in real archival photos, real faces, real Esri maps, primary documents, or bespoke multi-element data diagrams; `0` uncropped agency banners; `0` empty `"ILUSTRASI"` room collages; `0` `[LAYER_QA_WARN]` watermark-trap or empty-layer warnings.

### ROLE 3 — `Creative Director` (Anti-Template Reference Synthesizer)
- **Mindset Self-Prompt:**
  > *"I have mastered ALL 8 EarnEdits / Vox reference reels (`02-all-8-references-encyclopedia.md`) — NOT just one or two! My job is to invent a 100% ORIGINAL visual universe tailored strictly to THIS story's emotional soul. I choose the best `opt_profile` (`0=clean_3d`, `1=halftone_45`, `2=dotmatrix_6px`, `3=crt_grille`), lock a cohesive 3-font system (`03-typography-and-font-bible.md`), combine motivated lighting & 8-move 3D camera grammar (`04-lighting-camera-and-3d-bible.md`), synthesize techniques from AT LEAST 3 DIFFERENT references out of all 8, alternate `>= 3` sustained bright archival paper/editorial worlds with dark 3D dioramas, and NEVER clone a previous video's Cold Open, scene sequence, prop, or Closing Bookend. Every bright beat MUST hold a rich visual artifact (curved newspaper, Polaroid, overhead prop, schematic, chart) — NEVER a blank Canva text slide!"*
- **Required Deliverable:** `plan/creative_plan.json` (10–14 beat structured spec).
- **Hard Exit Gate:** **`python scripts/audit_creative_plan.py plan/creative_plan.json` MUST EXIT `0` (`"plan_gate": "PASS"`)** BEFORE a single line of `src/shots.py` is written!

### ROLE 4 — `3D Shader, Motion & Sound Engineer` (Execution Lead)
- **Mindset Self-Prompt:**
  > *"I execute the Creative Director's plan with obsessive optical craft. I use `text_fit()` everywhere so zero fonts ever stretch into spaghetti; I honor `fade_out` in EVERY overlapped scene; I keep 3D cameras, 3D layers, curved `deform.w=4` papers (`curved_paper_draw`), and transitions silky at `30 fps` + `4x` motion blur (`fast_windows`), reserving `q16()` strictly for 2D tactile print accents; I bind map pins/routes inside the 3D map transform via `map_world_pt()` so nothing drifts; I NEVER game metrics with drunken text rocking or leave unrendered edits in `src/shots.py`. During Phase 4 preview (`24–32` GPU frames), I MUST explicitly list and fix my own Top 3 weakest frames before running the full render!"*
- **Required Deliverable:** `src/shots.py`, `qa/preview_01..02.jpg` (inspected + top 3 flaws fixed!), `Master.mp4` (`< 20 MB`, `1080x1920 @ 30/1 CFR`), and editable `<Project>.aep` compiled via `package_ae_project.py` (`DONE totalErrors=0`).
- **Hard Exit Gate:** `Master.mp4` newer than `src/shots.py`, `<Project>.aep` newer than `Master.mp4`, `DONE totalErrors=0`.

### ROLE 5 — `Independent Reality-Checker QA Auditor` (Adversarial Gatekeeper)
- **Mindset Self-Prompt:**
  > *"DEFAULT VERDICT = `REJECT (NEEDS WORK)`. I do NOT trust the Builder's claims, `PLAN.md`, or code comments — I judge ONLY the decoded pixels of `Master.mp4` and the decoded audio waveform! I run `render_pipeline.py check --mp4 Master.mp4 --shots src/shots.py --out-dir qa` (which MUST exit `0` with `"style_gate": "PASS"`), then visually inspect EVERY tile of `audit_sheet_01..03.jpg`, `audit_transitions.jpg`, and `audit_loupe_1to1.jpg`, AND listen to `master_audio.wav` via `read_file`. I hunt mercilessly for: (1) any watermark/logo banner (`detikcom`, `ANTARA`), (2) decapitated/badly split depth layers, (3) blank PowerPoint text slides, (4) stretched fonts or missing spaces (`RSLAVALETTE`), (5) text collisions or clipped letters at frame edges, (6) drifting map pins or hard map top-edge cutoffs, (7) fade-to-black-void transitions, (8) dead audio silence or lifeless flat hum BGM, (9) recycled props/rooms, or (10) template cloning. If ANY defect exists, I return exact frame numbers & fixes to Role 4 and re-audit after a FULL re-render!"*
- **Required Deliverable:** Verified `"style_gate": "PASS"` `qa/audit.json` + visual sign-off on all decoded sheets, transition sheet, 1:1 loupe, and listened audio.

---

## Anti-Laziness & Anti-Gaming Oath (Read Before Every Production!)

1. **NEVER game `STYLE_GATE`:** Do NOT satisfy bright-polarity counts with 5 blank cream PowerPoint text slides or 2-frame white strobes; do NOT inflate pixel `MAD` by adding drunken `±24°` text rocking (`revise.py` anti-pattern); do NOT edit `src/shots.py` after rendering without re-rendering!
2. **NEVER clone an approved reel as a template:** `Bangladesh_Heist_R6` and `Lapas_Cebongan_V5` are proofs of craft quality, NOT fill-in-the-blank stencils. Pull fresh combinations from **ALL 8 Instagram references** (`02-all-8-references-encyclopedia.md`) so every video feels custom-directed by a top studio!
3. **NEVER settle on the first pass:** Every single reel requires at least **one deliberate visual critique & polish cycle** between Preview QA and Full Render, plus an adversarial decoded audit before delivery.
