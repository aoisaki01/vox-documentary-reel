#!/usr/bin/env python3
"""
audit_creative_plan.py — v5.0 Pre-Flight Creative Director & Anti-Laziness Gate.

Run BEFORE generating assets or writing src/shots.py!
Exits non-zero (1) if plan/creative_plan.json violates ANY structural craft,
visual-diversity, real-asset, polarity, or anti-template law.

Usage:
  python scripts/audit_creative_plan.py plan/creative_plan.json
"""
import argparse, json, sys
from pathlib import Path

VALID_PROFILES = {"clean_3d", "halftone_45", "dotmatrix_6px", "crt_grille"}
REAL_SOURCE_TYPES = {
    "real_archival_photo", "esri_satellite_map", "primary_document",
    "bespoke_data_viz", "archival_footage_frame", "editorial_newspaper"
}
BANNED_TEXT_SLIDE_WORLDS = {"blank_text_slide", "rules_text_only", "empty_room_ilustrasi"}


def audit_plan(plan_path: Path):
    data = json.loads(plan_path.read_text(encoding="utf-8-sig"))
    errs = []
    warns = []

    prof = data.get("optical_profile", "")
    if prof not in VALID_PROFILES:
        errs.append(f"INVALID_OPTICAL_PROFILE ('{prof}'; choose one of {sorted(VALID_PROFILES)})")

    fonts = data.get("font_system", [])
    if not (2 <= len(fonts) <= 3):
        errs.append(f"FONT_SYSTEM_COUNT ({len(fonts)}; lock to 2-3 cohesive font roles per reel)")

    beats = data.get("beats", [])
    if not (9 <= len(beats) <= 15):
        errs.append(f"BEAT_COUNT ({len(beats)}; must be 9-15 distinct visual beats for 38-55s reel)")

    bright_count = 0
    max_dark_streak = 0
    cur_dark = 0
    worlds = set()
    refs_used = set()
    transitions = set()
    cameras = []
    lightings = set()
    real_beats = 0
    text_only_beats = 0
    asset_counts = {}
    overlaps = 0

    for idx, b in enumerate(beats):
        bid = b.get("id", f"S{idx+1:02d}")
        dur = float(b.get("duration_s", 0))
        if dur < 1.2 or dur > 6.5:
            errs.append(f"{bid}: DURATION_OUT_OF_RANGE ({dur:.2f}s; target 1.5-5.5s)")
        if dur > 4.5 and not str(b.get("midpoint_visual_shift", "")).strip():
            errs.append(f"{bid}: LONG_BEAT_NO_MIDPOINT_SHIFT ({dur:.2f}s > 4.5s requires explicit midpoint_visual_shift!)")

        pol = str(b.get("polarity", "")).upper()
        if pol == "BRIGHT":
            bright_count += 1
            cur_dark = 0
        elif pol == "DARK":
            cur_dark += 1
            max_dark_streak = max(max_dark_streak, cur_dark)
        else:
            # Color/accent resets dark streak
            cur_dark = 0

        w = str(b.get("visual_world", "")).strip()
        if w in BANNED_TEXT_SLIDE_WORLDS:
            errs.append(f"{bid}: BANNED_VISUAL_WORLD ('{w}')")
        if w:
            worlds.add(w)

        ref_id = str(b.get("inspired_by_ref", "")).strip()
        if ref_id:
            refs_used.add(ref_id)

        tr = str(b.get("transition_out", "")).strip()
        if tr:
            transitions.add(tr)
            if any(k in tr.lower() for k in ("overlap", "arc", "drip", "oof", "panoramic", "portal", "lift")):
                overlaps += 1
        if "fade_to_black" in tr.lower() or "fade_void" in tr.lower():
            errs.append(f"{bid}: BANNED_FADE_TO_BLACK_TRANSITION ('{tr}')")

        cam_m = str(b.get("camera_move", "")).strip()
        if not cam_m:
            errs.append(f"{bid}: MISSING_CAMERA_MOVE")
        cameras.append(cam_m)

        lgt = str(b.get("lighting_mood", "")).strip()
        if not lgt:
            errs.append(f"{bid}: MISSING_LIGHTING_MOOD")
        else:
            lightings.add(lgt)

        st = str(b.get("source_type", "")).strip()
        if st in REAL_SOURCE_TYPES:
            real_beats += 1
        if st == "text_only":
            text_only_beats += 1
        if "ilustrasi" in json.dumps(b).lower():
            errs.append(f"{bid}: BANNED_ILUSTRASI_LABEL detected")

        for a in b.get("assets", []):
            if str(a).startswith("tex_paper") or str(a).startswith("v3_paper"):
                continue
            asset_counts[a] = asset_counts.get(a, 0) + 1

    if bright_count < 3:
        errs.append(f"TOO_FEW_BRIGHT_BEATS ({bright_count} < 3; include >=3 bright archival paper/editorial beats luma>=180!)")
    if max_dark_streak > 4:
        errs.append(f"DARK_MONOTONY_STREAK ({max_dark_streak} consecutive DARK beats; break up dark stretches with bright/color polarity!)")
    if len(worlds) < 5:
        errs.append(f"LOW_WORLD_DIVERSITY ({len(worlds)} < 5 distinct visual worlds)")
    if len(refs_used) < 3:
        errs.append(f"SINGLE_REF_CLONE_RISK (only {len(refs_used)} of the 8 IG references cited: {sorted(refs_used)}; synthesize techniques from >=3 distinct references!)")
    if len(transitions) < 4:
        errs.append(f"LOW_TRANSITION_DIVERSITY ({len(transitions)} < 4 distinct transition types)")
    if overlaps < 5:
        errs.append(f"TOO_FEW_OVERLAPPING_TRANSITIONS ({overlaps} < 5)")
    if len(lightings) < 3:
        errs.append(f"LOW_LIGHTING_VARIETY ({len(lightings)} < 3 distinct lighting moods)")
    if beats and (real_beats / len(beats)) < 0.50:
        errs.append(f"LOW_REAL_ARCHIVAL_RATIO ({real_beats}/{len(beats)} = {100*real_beats/len(beats):.0f}% < 50%; prioritize real photos, faces, maps & documents!)")
    if text_only_beats > 2:
        errs.append(f"TOO_MANY_TEXT_ONLY_SLIDES ({text_only_beats} > 2; every bright beat needs real visual objects, docs, diagrams, or props!)")

    # Asset reuse cap (allow final bookend to echo S01 once, so <=2 max, NEVER >=3!)
    reused = {k: v for k, v in asset_counts.items() if v >= 3}
    if reused:
        errs.append(f"LAZY_ASSET_RECYCLING (assets reused >=3 times: {reused})")

    # Check consecutive identical camera moves (>2 in a row)
    for i in range(len(cameras) - 2):
        if cameras[i] and cameras[i] == cameras[i+1] == cameras[i+2]:
            warns.append(f"CAMERA_MONOTONY: '{cameras[i]}' repeated 3 beats in a row (beats {i+1}-{i+3})")

    # Check script storytelling sanity if provided
    story = data.get("story", {})
    if story:
        wc = int(story.get("word_count", 0))
        if wc and not (85 <= wc <= 155):
            warns.append(f"SCRIPT_WORD_COUNT ({wc}; sweet spot across all 8 IG docs is 93-135 words)")
        hook = str(story.get("cold_open_hook", "")).lower()
        for slop in ("di video kali ini", "tahukah kamu", "mari kita bahas", "selamat datang"):
            if slop in hook:
                errs.append(f"BANNED_SLOP_HOOK ('{slop}')")

    report = {
        "plan_file": str(plan_path),
        "optical_profile": prof,
        "beats_count": len(beats),
        "bright_beats": bright_count,
        "max_dark_streak": max_dark_streak,
        "distinct_worlds": len(worlds),
        "distinct_refs_synthesized": sorted(refs_used),
        "distinct_transitions": sorted(transitions),
        "distinct_lighting_moods": len(lightings),
        "real_archival_ratio": round(real_beats / max(1, len(beats)), 2),
        "text_only_beats": text_only_beats,
        "warnings": warns,
        "plan_gate": "PASS" if not errs else "FAIL",
        "errors": errs,
    }
    print(json.dumps(report, indent=2))
    return 0 if not errs else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", help="Path to plan/creative_plan.json")
    args = ap.parse_args()
    sys.exit(audit_plan(Path(args.plan)))
