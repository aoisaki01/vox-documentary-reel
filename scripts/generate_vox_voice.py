#!/usr/bin/env python3
"""
Unified Voice-Over Generator (Block Hammer ID x Vox Documentary Reel)
Supports 4 battle-tested voice profiles + broadcast mastering + exact word timestamps:
  - elevenlabs-v3  : ElevenLabs v3 (Liam, stability=0.0 Creative + inline tags [serious]/[whispers]/[excited]/[laughs])
  - elevenlabs-v2  : ElevenLabs Multilingual v2 (Liam, Block Hammer ID Ep 1-5 params + native /with-timestamps)
  - gemini-puck    : Gemini 3.8 Flash TTS (Puck, Block Hammer ID Ep 6-25 production voice, 0 ElevenLabs quota)
  - gemini-charon  : Gemini 3.8 Flash TTS (Charon, serious Vox / Johnny Harris documentary voice, 0 ElevenLabs quota)

Auto-features:
  - Loads ELEVENLABS_API_KEY / GEMINI_API_KEY from environment (or optional --env-file)
  - Auto-detects & trims Gemini TTS spoken director-prompt prefix leaks + tail breath clicks via Pass-1 raw Whisper
  - Broadcast mastering: highpass 75Hz, silence trim, optional atempo, loudnorm (-16 LUFS, TP -1.5 dB), alimiter <= -1.0 dB
  - Exports 48kHz stereo voiceover.wav + 192k voiceover.mp3 + whisper_words.json ready for AE beat-locking
"""

import argparse
import base64
import difflib
import json
import os
import pathlib
import re
import subprocess
import urllib.error
import urllib.request

DEFAULT_ENV = pathlib.Path.home() / ".gemini" / "config" / "credentials" / "hermes_imported.env"
LIAM_VOICE_ID = "TX3LPaxmHKxFdv7VOQHJ"

GEMINI_MODELS = [
    "gemini-2.5-flash-preview-tts",
    "gemini-3.8-flash-tts",
    "gemini-3.1-flash-tts-preview",
    "gemini-3.8-flash-lite-tts",
]


def load_key(name: str, env_file: pathlib.Path | None = None) -> str:
    val = os.environ.get(name, "").strip()
    if val:
        return val
    candidates = [env_file] if env_file else [pathlib.Path(".env"), DEFAULT_ENV]
    for target in candidates:
        if target and target.exists():
            for line in target.read_text(encoding="utf-8", errors="ignore").splitlines():
                s = line.strip()
                if s.startswith(f"{name}="):
                    return s.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def ffprobe_duration(path: pathlib.Path) -> float:
    return float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
            text=True,
        ).strip()
    )


def volumedetect(path: pathlib.Path) -> dict:
    null_sink = "NUL" if os.name == "nt" else "/dev/null"
    stderr = subprocess.run(
        ["ffmpeg", "-i", str(path), "-af", "volumedetect", "-f", "null", null_sink],
        capture_output=True,
        text=True,
    ).stderr
    mean_v = next((l.split("mean_volume:")[1].strip() for l in stderr.splitlines() if "mean_volume:" in l), "?")
    max_v = next((l.split("max_volume:")[1].strip() for l in stderr.splitlines() if "max_volume:" in l), "?")
    return {"mean_volume": mean_v, "max_volume": max_v}


def call_elevenlabs(api_key: str, voice_id: str, model_id: str, text: str, settings: dict, with_timestamps: bool):
    ep = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    ep += "/with-timestamps" if with_timestamps else "?output_format=mp3_44100_128"
    payload = {"text": text, "model_id": model_id, "voice_settings": settings}
    req = urllib.request.Request(
        ep,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "application/json" if with_timestamps else "audio/mpeg",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            raw = resp.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"ElevenLabs HTTP {e.code}: {e.read().decode('utf-8', errors='replace')[:400]}") from e
    if with_timestamps:
        obj = json.loads(raw.decode("utf-8"))
        return base64.b64decode(obj["audio_base64"]), obj.get("alignment") or obj.get("normalized_alignment")
    return raw, None


def call_gemini_tts(api_key: str, voice_name: str, prompt: str) -> tuple[bytes, str]:
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice_name}}},
        },
    }
    data = json.dumps(payload).encode("utf-8")
    last_err = None
    for model in GEMINI_MODELS:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                part = body["candidates"][0]["content"]["parts"][0]["inlineData"]
                return base64.b64decode(part["data"]), model
        except urllib.error.HTTPError as e:
            last_err = f"{model} -> HTTP {e.code}: {e.read().decode('utf-8', errors='replace')[:250]}"
        except Exception as e:
            last_err = f"{model} -> {e}"
    raise RuntimeError(f"All Gemini TTS models failed: {last_err}")


def whisper_words(audio_path: pathlib.Path, language: str = "id", initial_prompt: str = "") -> list[dict]:
    import whisper

    model = whisper.load_model("base")
    res = model.transcribe(
        str(audio_path),
        language=language,
        word_timestamps=True,
        initial_prompt=initial_prompt or None,
        condition_on_previous_text=True,
    )
    out = []
    for seg in res.get("segments", []):
        for w in seg.get("words", []):
            txt = w.get("word", "").strip()
            if txt:
                out.append({
                    "word": txt,
                    "start": round(float(w["start"]), 3),
                    "end": round(float(w["end"]), 3),
                })
    return out


def master_audio(
    src: pathlib.Path,
    wav_out: pathlib.Path,
    mp3_out: pathlib.Path,
    is_pcm24k: bool,
    tempo: float,
    ss: float | None = None,
    to: float | None = None,
):
    af = ["highpass=f=75"]
    if ss is None:
        af += [
            "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-50dB",
            "areverse",
            "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-50dB",
            "areverse",
        ]
    if abs(tempo - 1.0) > 0.005:
        af.append(f"atempo={tempo:.2f}")
    if ss is not None and to is not None:
        dur = max(0.3, (to - ss) / tempo)
        fade_st = max(0.0, dur - 0.08)
        af += ["afade=t=in:st=0:d=0.025", f"afade=t=out:st={fade_st:.3f}:d=0.08"]
    af += [
        "loudnorm=I=-16:TP=-1.5:LRA=9",
        "alimiter=limit=0.80:level=disabled:attack=0.1:release=50",
        "apad=pad_dur=0.30",
    ]

    cmd = ["ffmpeg", "-y"]
    if is_pcm24k:
        cmd += ["-f", "s16le", "-ar", "24000", "-ac", "1"]
    if ss is not None:
        cmd += ["-ss", f"{ss:.3f}"]
    if to is not None:
        cmd += ["-to", f"{to:.3f}"]
    cmd += ["-i", str(src), "-af", ",".join(af), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(wav_out)]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(wav_out), "-c:a", "libmp3lame", "-b:a", "192k", str(mp3_out)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def main():
    p = argparse.ArgumentParser(description="Block Hammer ID x Vox Documentary Reel Voice Generator")
    p.add_argument(
        "--engine",
        choices=["elevenlabs-v3", "elevenlabs-v2", "gemini-puck", "gemini-charon"],
        default="elevenlabs-v3",
        help="Voice engine & profile (default: elevenlabs-v3)",
    )
    p.add_argument("--text", help="Script text (for elevenlabs-v3 may include [serious]/[whispers]/[excited]/[laughs] tags)")
    p.add_argument("--text-file", help="Path to UTF-8 script text file")
    p.add_argument("--voice-id", default=LIAM_VOICE_ID, help="ElevenLabs premade voice ID (default: Liam)")
    p.add_argument("--speed", type=float, default=1.0, help="Audio tempo multiplier (default: 1.0; v2 Block Hammer uses ~1.07)")
    p.add_argument("--language", default="id", help="Whisper alignment language (default: id)")
    p.add_argument("--env-file", help="Optional .env file containing ELEVENLABS_API_KEY / GEMINI_API_KEY")
    p.add_argument("--out-dir", required=True, help="Output directory for voiceover.wav, voiceover.mp3, and whisper_words.json")
    p.add_argument("--skip-whisper", action="store_true", help="Skip Whisper alignment (not recommended for AE beat-lock)")
    args = p.parse_args()

    text = args.text or (pathlib.Path(args.text_file).read_text(encoding="utf-8").strip() if args.text_file else "")
    if not text:
        raise SystemExit("Provide --text or --text-file.")
    plain_text = re.sub(r"\[[^\]]+\]\s*", "", text).strip()

    env_path = pathlib.Path(args.env_file) if args.env_file else None
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    wav_out = out_dir / "voiceover.wav"
    mp3_out = out_dir / "voiceover.mp3"
    words_out = out_dir / "whisper_words.json"

    if args.engine.startswith("elevenlabs"):
        key = load_key("ELEVENLABS_API_KEY", env_path)
        if not key:
            raise SystemExit("ELEVENLABS_API_KEY not found in env or --env-file.")
        is_v3 = args.engine == "elevenlabs-v3"
        model_id = "eleven_v3" if is_v3 else "eleven_multilingual_v2"
        settings = (
            {"stability": 0.0, "similarity_boost": 0.75}
            if is_v3
            else {
                "stability": 0.45,
                "similarity_boost": 0.80,
                "style": 0.30,
                "use_speaker_boost": True,
                "speed": args.speed if args.speed != 1.0 else 1.07,
            }
        )
        raw_mp3, el_align = call_elevenlabs(
            key, args.voice_id, model_id, text if is_v3 else plain_text, settings, with_timestamps=not is_v3
        )
        tmp = out_dir / "_raw.mp3"
        tmp.write_bytes(raw_mp3)
        master_audio(tmp, wav_out, mp3_out, is_pcm24k=False, tempo=args.speed if is_v3 else 1.0)
        tmp.unlink(missing_ok=True)
        if el_align:
            (out_dir / "elevenlabs_char_alignment.json").write_text(json.dumps(el_align, indent=2), encoding="utf-8")
        used_model = model_id
    else:
        key = load_key("GEMINI_API_KEY", env_path)
        if not key:
            raise SystemExit("GEMINI_API_KEY not found in env or --env-file.")
        voice_name = "Puck" if args.engine == "gemini-puck" else "Charon"
        if voice_name == "Puck":
            prompt = (
                "ARAHAN AKTING VOICE-OVER (JANGAN BACA ARAHAN INI, HANYA BACAKAN NASKAH):\n"
                "Kamu adalah edukator Indonesia pria yang informatif, rapi, ekspresif, lincah, dan natural (bukan robot).\n"
                "BACAKAN PERSIS SEMUA KALIMAT DI BAWAH TANPA TAMBAHAN:\n\n"
                f"{plain_text}"
            )
        else:
            prompt = (
                "ARAHAN AKTING VOICE-OVER DOKUMENTER SERIUS (JANGAN BACA ARAHAN INI, HANYA BACAKAN NASKAH):\n"
                "Kamu adalah narator dokumenter investigasi pria Indonesia yang serius, padat, berbobot, dan tempo terukur.\n"
                "BACAKAN PERSIS SEMUA KALIMAT DI BAWAH TANPA TAMBAHAN:\n\n"
                f"{plain_text}"
            )
        pcm, used_model = call_gemini_tts(key, voice_name, prompt)
        tmp_pcm = out_dir / "_raw.pcm"
        tmp_pcm.write_bytes(pcm)
        tmp_wav = out_dir / "_raw_48k.wav"
        subprocess.run(
            ["ffmpeg", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(tmp_pcm), "-ar", "48000", "-ac", "2", str(tmp_wav)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        tmp_pcm.unlink(missing_ok=True)

        # Pass-1 raw Whisper (initial_prompt="" to avoid prompt hallucination!) detects spoken director-prompt leaks & tail clicks
        ss, to = None, None
        if not args.skip_whisper:
            raw_words = whisper_words(tmp_wav, language=args.language, initial_prompt="")
            script_tokens = [norm(w) for w in plain_text.split() if norm(w)]
            raw_tokens = [norm(w["word"]) for w in raw_words]
            if script_tokens and raw_words:
                sm = difflib.SequenceMatcher(None, script_tokens, raw_tokens, autojunk=False)
                matches = [(i, j, n) for (i, j, n) in sm.get_matching_blocks() if n >= 2]
                if matches:
                    first_i, first_j, _ = matches[0]
                    est_start_idx = max(0, first_j - first_i)
                    if raw_words[est_start_idx]["start"] > 0.8:
                        ss = max(0.0, raw_words[est_start_idx]["start"] - 0.08)
                    last_i, last_j, last_n = matches[-1]
                    rem_tail = max(0, len(script_tokens) - (last_i + last_n))
                    est_end_idx = min(len(raw_words) - 1, last_j + last_n - 1 + rem_tail)
                    to = raw_words[est_end_idx]["end"] + 0.20
        master_audio(tmp_wav, wav_out, mp3_out, is_pcm24k=False, tempo=args.speed, ss=ss, to=to)
        tmp_wav.unlink(missing_ok=True)

    words = [] if args.skip_whisper else whisper_words(wav_out, language=args.language, initial_prompt=plain_text)
    if words:
        words_out.write_text(json.dumps(words, indent=2, ensure_ascii=False), encoding="utf-8")

    meta = {
        "engine": args.engine,
        "model": used_model,
        "duration_sec": round(ffprobe_duration(wav_out), 3),
        "word_count": len(words),
        **volumedetect(wav_out),
    }
    (out_dir / "voice_meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(meta, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
