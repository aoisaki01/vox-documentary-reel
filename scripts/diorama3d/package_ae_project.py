#!/usr/bin/env python3
"""
package_ae_project.py — Dynamic Headless After Effects 2024 .aep Packager Generator (v5.0).

Eliminates hardcoded Bangladesh Bank strings! Reads actual video duration via ffprobe,
reads beat markers from src/shots.py (or plan/creative_plan.json), reads optional captions
from audio/whisper_words.json, emits a clean pure-ASCII ES3 Build_<Project>.jsx, and
optionally invokes AfterFX.com headlessly to compile <Project>.aep (verifying DONE totalErrors=0).

Usage:
  python scripts/diorama3d/package_ae_project.py \
    --film assets/Film.mp4 --audio audio/master_audio.wav \
    --shots src/shots.py --out-aep MyStory.aep --run
"""
import argparse, ast, json, os, re, shutil, subprocess, sys
from pathlib import Path

SKILL_SCRIPTS = Path(__file__).resolve().parent.parent


def probe_frames(film_path: Path) -> int:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=nb_frames", "-of", "default=noprint_wrappers=1:nokey=1",
        str(film_path)
    ], text=True).strip()
    if out.isdigit():
        return int(out)
    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(film_path)
    ], text=True).strip())
    return int(round(dur * 30.0))


def parse_sections(shots_path: Path, total_frames: int):
    if shots_path and shots_path.exists():
        txt = shots_path.read_text(encoding="utf-8-sig")
        matches = re.findall(r"^\s*\(\s*(\d+)\s*,\s*['\"]([^'\"]+)['\"]", txt, re.M)
        if matches:
            cuts = [0]
            labels = []
            for end_f, name in matches:
                cuts.append(int(end_f))
                clean = re.sub(r"[^A-Za-z0-9 _\-/]", "", name.replace("_", " ")).strip()
                labels.append(clean[:44])
            cuts[-1] = total_frames
            return cuts, labels
    return [0, total_frames], ["S01 Master Sequence"]


def build_caption_cues(whisper_path: Path, total_frames: int):
    if not whisper_path or not whisper_path.exists():
        return []
    words = json.loads(whisper_path.read_text(encoding="utf-8-sig"))
    if not isinstance(words, list) or not words:
        return []
    cues = []
    buf = []
    st_f = None
    for w in words:
        tok = re.sub(r"[^\x20-\x7E]", "", str(w.get("word", "")).strip())
        if not tok:
            continue
        if st_f is None:
            st_f = max(0, int(round(float(w.get("start", 0)) * 30)))
        buf.append(tok)
        end_f = min(total_frames, int(round(float(w.get("end", 0)) * 30)) + 2)
        if len(buf) >= 5 or tok.endswith((".", "!", "?", ",")):
            cues.append([st_f, max(st_f + 8, end_f), " ".join(buf)])
            buf, st_f = [], None
    if buf and st_f is not None:
        cues.append([st_f, total_frames, " ".join(buf)])
    return cues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", default="assets/Film.mp4")
    ap.add_argument("--audio", default="audio/master_audio.wav")
    ap.add_argument("--shots", default="src/shots.py")
    ap.add_argument("--whisper", default="audio/whisper_words.json")
    ap.add_argument("--out-aep", required=True)
    ap.add_argument("--out-jsx", default="Build_Master_AE.jsx")
    ap.add_argument("--run", action="store_true", help="Run AfterFX.com headlessly immediately")
    args = ap.parse_args()

    film_p = Path(args.film)
    audio_p = Path(args.audio)
    if not film_p.exists():
        raise FileNotFoundError(f"Film not found: {film_p}")
    if not audio_p.exists():
        raise FileNotFoundError(f"Audio not found: {audio_p}")

    # Ensure src/ae_motion_lib.jsxinc exists locally so #include always succeeds
    Path("src").mkdir(exist_ok=True)
    Path("qa").mkdir(exist_ok=True)
    local_inc = Path("src/ae_motion_lib.jsxinc")
    if not local_inc.exists():
        src_inc = SKILL_SCRIPTS / "ae_motion_lib.jsxinc"
        if src_inc.exists():
            shutil.copyfile(src_inc, local_inc)

    total = probe_frames(film_p)
    cuts, labels = parse_sections(Path(args.shots), total)
    cues = build_caption_cues(Path(args.whisper), total)

    film_rel = film_p.as_posix()
    audio_rel = audio_p.as_posix()
    aep_name = Path(args.out_aep).name
    log_rel = f"qa/ae_build_{Path(aep_name).stem}.log"

    jsx = f'''#include "src/ae_motion_lib.jsxinc"
(function () {{
    var root = new File($.fileName).parent.fsName.replace(/\\\\/g, "/");
    var V = createVoxMotionLib(1080, 1920, 30), F = V.F, log = [], errors = 0;
    function attach(n, folder) {{
        var file = new File(root + "/" + n);
        if (!file.exists) throw Error(n + " not found");
        var ft = app.project.importFile(new ImportOptions(file));
        ft.parentFolder = folder;
        return ft;
    }}
    var C = ParagraphJustification.CENTER_JUSTIFY;
    try {{
        var ft = app.project.items.addFolder("03 / Sources");
        var s = app.project.items.addFolder("02 / Shots");
        var p = attach("{film_rel}", ft);
        var sound = attach("{audio_rel}", ft);
        var TOTAL = {total};

        var labels = {json.dumps(labels)};
        var cuts = {json.dumps(cuts)};
        var main = V.addComp("Main", TOTAL, "#141417");
        var shots = V.addComp("01 / Master Film", TOTAL, "#141417", s);
        var caps = V.addComp("01 / Subtitle Track", TOTAL, "#120F0E", s);

        for (var k = 0; k < labels.length; k++) {{
            var a = cuts[k], b = cuts[k + 1], n = labels[k];
            if (b <= a) continue;
            var comp = V.addComp(n, b - a, "#141417", s);
            var m = comp.layers.add(p);
            m.startTime = F(-a);
            m.inPoint = 0;
            m.outPoint = F(b - a);
            m.name = "Shot / " + n;
            V.placePrecomp(shots, comp, a, b, n);
            main.markerProperty.setValueAtTime(F(a), new MarkerValue(n));
        }}

        var cues = {json.dumps(cues)};
        for (var j = 0; j < cues.length; j++) {{
            var c = cues[j], st = c[0], end = c[1], cap = c[2];
            var ww = Math.min(960, cap.length * 24.0 + 56), yy = 1515;
            var plate = V.makeRectShape(caps, "Band / " + st, ww, 76, 8, "#121211", [540, yy], st, end);
            V.alpha(plate, 82);
            var txt = V.addTextLayer(caps, "CAP / " + st, cap, "Consolas", 42, "#FFFDF4", 0, C, [540, yy - 1], st, end);
            V.pan(txt, [st, [540, yy + 12], st + 5, [540, yy - 1]], 1.3, 0);
            V.pan(plate, [st, [540, yy + 13], st + 5, [540, yy]], 1.3, 0);
            V.alpha(txt, [st, 62, st + 3, 100]);
            V.alpha(plate, [st, 37, st + 3, 82]);
        }}

        V.placePrecomp(main, shots, 0, TOTAL, "Master Film");
        V.placePrecomp(main, caps, 0, TOTAL, "Subtitles (Optional)").enabled = false;
        var track = main.layers.add(sound);
        track.name = "Master_Audio_48k";
        app.project.save(new File(root + "/{aep_name}"));
        log.push("Saved {aep_name} (" + labels.length + " beats, " + TOTAL + " frames, " + cues.length + " cues)");
    }} catch (e) {{
        log.push("Error " + e.toString() + " line " + (e.line || "?"));
        errors++;
    }} finally {{
        log.push("DONE totalErrors=" + errors);
        try {{
            var z = new File(root + "/{log_rel}");
            z.open("w"); z.write(log.join("\\n") + "\\n"); z.close();
        }} catch (e2) {{}}
        try {{ app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES); }} catch (e3) {{}}
        try {{ app.quit(); }} catch (e4) {{}}
    }}
}})();
'''
    jsx_path = Path(args.out_jsx).resolve()
    jsx_path.write_text(jsx, encoding="ascii", errors="ignore")
    print(f"WROTE_JSX {jsx_path} (TOTAL={total}, beats={len(labels)}, cues={len(cues)})")

    if args.run:
        ae = r"C:\Program Files\Adobe\Adobe After Effects 2024\Support Files\AfterFX.com"
        eval_str = f"$.evalFile('{jsx_path.as_posix()}');"
        subprocess.run([ae, "-noui", "-m", "-s", eval_str], check=False)
        lp = Path(log_rel)
        if not lp.exists():
            print(f"AE_LOG_MISSING: {lp}", file=sys.stderr)
            sys.exit(1)
        log_txt = lp.read_text(encoding="utf-8", errors="ignore")
        print(log_txt)
        if "DONE totalErrors=0" not in log_txt:
            sys.exit(1)


if __name__ == "__main__":
    main()
