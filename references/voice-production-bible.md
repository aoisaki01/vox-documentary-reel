# Voice-Over & Audio Mastering Bible (Block Hammer ID × Vox Documentary Reel)

Complete, production-tested narration pipeline combining the four exact voice recipes evolved across **Block Hammer ID** (`25+` Indonesian vertical explainers + long-form documentary essays) with the **6-reel EarnEdits / Vox broadcast audio architecture**.

Run via [`scripts/generate_vox_voice.py`](../scripts/generate_vox_voice.py) — outputs `48 kHz` stereo `voiceover.wav`, `192 kbps` `voiceover.mp3`, `voice_meta.json`, and `whisper_words.json` directly compatible with AE beat-locking.

---

## 1. The 4 Verified Voice Profiles

| CLI `--engine` | Provider & Voice | Exact Settings | Delivery Character | Best For | Quota / Cost |
|---|---|---|---|---|---|
| **`elevenlabs-v3`** *(Recommended for Dramatic Vox Reels)* | ElevenLabs **`eleven_v3`** · `Liam` (`TX3LPaxmHKxFdv7VOQHJ`) | `stability: 0.0` (*Creative*), `similarity_boost: 0.75` + inline vocal tags | Cinematic, human breaths, whispered tension, explosive reveals, authentic Indonesian cadence | Mystery, true crime, history, dramatic Vox hooks | Uses ElevenLabs chars (~700–900 chars per 45s reel) |
| **`elevenlabs-v2`** *(Block Hammer ID Ep 1–5 Classic)* | ElevenLabs **`eleven_multilingual_v2`** · `Liam` (`TX3LPaxmHKxFdv7VOQHJ`) | `stability: 0.45`, `similarity_boost: 0.80`, `style: 0.30`, `use_speaker_boost: true`, `speed: 1.07` + `/with-timestamps` | Tight, punchy, crisp, steady broadcast delivery + native character timestamps | Fast-paced factual explainers, tech/finance breakdowns | Uses ElevenLabs chars (~700–900 chars per 45s reel) |
| **`gemini-puck`** *(Block Hammer ID Ep 6–25 Production)* | **Gemini 3.8 Flash TTS** (`gemini-3.8-flash-tts` → `3.1` → `2.5` fallback) · **`Puck`** | 1-call acting-director prompt, natural `1.0x`–`1.06x` pace + **Whisper prefix/tail auto-trim** | Friendly, informative, agile, conversational Indonesian educator | High-volume daily shorts, architecture/economics/life explainers | **0 ElevenLabs quota** (Gemini API) |
| **`gemini-charon`** *(Serious Documentary Essay)* | **Gemini 3.8 Flash TTS** · **`Charon`** | 1-call serious documentary prompt, measured pace + **Whisper prefix/tail auto-trim** | Deep, authoritative, weighted investigative narrator (Vox / Johnny Harris vibe) | Serious geopolitics, war/history, finance documentaries | **0 ElevenLabs quota** (Gemini API) |

### ElevenLabs Free-Tier API Guardrail (Verified Live)
- **Community / Professional Library Voices (e.g. saved Indonesian PVC voices)** return **`HTTP 402 paid_plan_required`** (`Free users cannot use library voices via the API`) on ElevenLabs Free Tier.
- **Premade Voices** (`Liam` `TX3LPaxmHKxFdv7VOQHJ`, `Daniel` `onwK4e9ZLuTAKqWW03F9`, `George` `JBFqnCBsd6RMkjVDRZzb`, `Brian` `nPczCjzI2devNBz1zQrb`, `Adam` `pNInz6obpgDQGcFmaJgB`, `Charlie` `IKne3meq5aSn9XLyUdCD`) work cleanly via API on Free Tier across **`eleven_v3`**, **`eleven_v4_turbo`**, and **`eleven_multilingual_v2`**.

---

## 2. Scripting & Expressive Vocal Choreography

### A. ElevenLabs v3 Inline Acting Tags (`--engine elevenlabs-v3`)
Write Indonesian narration normally and insert English performance tags right before emotional beats (`stability: 0.0` Creative mode):

| Tag | Vocal Effect | Where to Place in a 40–50s Vox Reel |
|---|---|---|
| `[serious]` | Grounded, tense, lower chest resonance | Opening date/hook (`S01` cold open, tragedy/stakes) |
| `[whispers]` | Close-mic low-volume intrigue | Secret twist, hidden cause, conspiracy turn (`S03`/`S07`) |
| `[excited]` | Rising pitch, crisp energetic punch | "Aha!" reveal, breakthrough, dramatic escalation (`S05`/`S10`) |
| `[surprised]` | Sharp intake + disbelief lift | Counter-intuitive hook or shocking statistic (`S01`/`S06`) |
| `[laughs]` | Light natural chuckle | Relatable myth/irony right after a wild hook |

**Example Command:**
```powershell
python scripts/generate_vox_voice.py `
  --engine elevenlabs-v3 `
  --text "[serious] Sebelas September dua ribu satu, dua pesawat menghantam Menara Kembar New York. [whispers] Dari satu peristiwa itu, [excited] perburuan paling mahal dalam sejarah intelijen dimulai selama sepuluh tahun!" `
  --out-dir ./audio_build
```

### B. Writing Numbers & Abbreviations for Clean Pronunciation
- Spell out years, dates, and symbols in the spoken script (`"Sebelas September dua ribu satu"`, `"tiga ribu jiwa"`, `"enam koma dua persen"`, `"KPR"` → `"K-P-R"` if mispronounced), while keeping clean digits (`"11 SEPT. 2001"`, `"3000+"`) on visual AE typography layers.
- Keep reels tight at **95–135 words** for `35–50s` (`~2.5–3.0 words/sec` with deliberate 0.25–0.45s dramatic beat pauses at polarity flips).

### C. Gemini Flash TTS Prompt-Leak & Tail-Click Defense (Mandatory!)
On short scripts (`< 40` words), `gemini-3.8-flash-tts` occasionally reads the Indonesian acting-director prompt aloud before starting the script and can emit a brief breath click at the final 0.15s. `scripts/generate_vox_voice.py` automatically defeats both:
1. **Pass 1 Raw Whisper (`initial_prompt=""`)**: Never pass `initial_prompt` on Pass 1 — an empty prompt forces Whisper to transcribe the literal spoken words without hallucinating the target script over a leaked prefix.
2. **`difflib.SequenceMatcher` Boundary Lock**: Locates the true first and last spoken tokens of the target script (`ss = first_word_start - 0.08`, `to = last_word_end + 0.20`).
3. **Micro-Fades + Tail Pad**: Applies `afade=t=in:st=0:d=0.025` and `afade=t=out` (`0.08s`) right before `loudnorm` and `0.30s` silence tail pad (`apad=pad_dur=0.30`), then runs **Pass 2 Whisper (`initial_prompt=plain_text`)** to emit exact `whisper_words.json`.
4. **Always listen via `read_file` (audio)** to verify zero prompt bleed and crisp start/end before building AE timelines!

---

## 3. Broadcast Mastering & 6-Reel Audio Stem Balance

Measured across Demucs stems from all 6 studied EarnEdits/Vox reels (`DhfXhSQuWc5`, `DhIQx3QRPie`, `DhDGyiqSMKD`, `Dg2JFOSIKPd`, `DgujeppoY3a`, `Dgm-Q8youTK`):

| Audio Stem | Target RMS | Spectral Pocket | Engineering Rule |
|---|---|---|---|
| **Narration (`vocals`)** | **`-17` to `-19 dBFS`** | **`66–77%` in `200 Hz–3 kHz`** | `highpass=f=75`, `loudnorm=I=-16:TP=-1.5:LRA=9`, dry intimate close-mic clarity. |
| **BGM Tension Bed (`music`)** | **`-21` to `-28 dBFS`** (`4–10 dB` under VO) | **`75–93%` sub-bass `< 200 Hz`** | Sub-drone / dark pulse / lo-fi bass stays out of the vocal midrange; sidechain-duck `-3.5 to -6 dB` during active speech. |
| **Foley & Impacts (`effects`)** | **`-20` to `-25 dBFS`** | Sub-booms (`< 120 Hz`) + crisp paper/shutter clicks | Place whip-whooshes **`-100ms` to `-140ms` (`3–4 frames`) BEFORE** visual cut frames; peak booms right on flash/slam frames. |
| **Final Export Bus** | **`-16` to `-14.5 dB` mean** | Full spectrum | **Mandatory true-peak ceiling `<= -1.0 dB` (`clipped_0db = 0`)**: `-af "alimiter=limit=0.80:level=disabled:attack=0.1:release=50"`. |

### Curated Foley Taste Rules
- **USE:** Soft vintage camera shutter (`camera.wav`), brush-filtered paper glides, marker/grease-pencil strokes, subtle UI ticks, deep sub-bass drops (`< 120 Hz`), clean air whooshes.
- **AVOID:** Harsh metallic shutter clicks, repetitive clicking scroll bursts, overly loud synthetic laser/sword hits, or un-limited `0.0 dBFS` clips.
