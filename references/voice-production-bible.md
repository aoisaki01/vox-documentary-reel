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

---

## 4. Viral Documentary BGM Curation, Beat-Drop Alignment & Sidechain Mix (v3.6)

### A. Proven Viral & Tone-Matched Documentary BGM Palette (`v5.2` — Match Story Gravity!)
| Story Mood | Verified Tracks (Instrumental / No-Copyright / Slowed) | Best Narrative Fit |
|---|---|---|
| **Serious Tragic True-Crime / Real-World Murder / Chilling Mystery** | **Jimena Contreras — *Alien or Cake?*** *(YT Audio Library, No Copyright — icy minimal dread!)*, Soap&Skin — *Me and the Devil (Slowed Inst.)*, Trent Reznor — *Hand Covers Bruise* | Serious real-world crime, court trials, disturbing forensics (**NEVER put theatrical action-movie war drums like *Black Vortex* on tragic serious cases — it sounds "fun"/goofy!**) |
| **Action / Military Raid / Heist / Geopolitical Thriller** | VØJ & Narvent — *Memory Reboot (Slowed)*, Ludwig Göransson — *Can You Hear The Music (Slowed)*, Kevin MacLeod — *Black Vortex* (CC-BY) | High-tempo cyber heists, raids, geopolitical escalations |
| **Tragic Dark History / Existential** | Øneheart & reidenshi — *Snowfall (Slowed + Reverb)*, Gibran Alcocer — *Idea 10 / Idea 22 (Slowed)* | Historical tragedies, quiet reflective endings |
| **Night Noir / Urban / High-Velocity 3D** | Mr.Kitty — *After Dark (Slowed Inst.)*, Hans Zimmer — *Cornfield Chase (Slowed Dark Piano)* | Night scenes, kinetic 3D transitions, dramatic verdicts |

### Curated Tactile Foley & Audio Mixing Guardrails (`v5.2`)
- **Real Curated Tactile Foley > Synthetic Noise / Trailer Braams:** Always prefer real tactile documentary foley (e.g., `click`, `marker-short/quick/circle`, `mid-whoosh`, `typewriter`, `typing-burst/long`, `burn-2`, `camera`, `key-tap`) — and if the user supplies custom SFX files, use **exclusively** the user's SFX pack! Avoid harsh synthetic noise sweeps or overused trailer braam horns on restrained serious journalism.
- **Scale BGM Gain to Raw Track RMS:** Always measure raw BGM RMS before mixing! Loud `-9.5 dB` tracks (such as *Alien or Cake?*) need `volume=0.24..0.28` + vocal-pocket EQ (`900 Hz -2.8 dB`, `2.2 kHz -4.2 dB`) + `sidechaincompress`, while quieter `-20 dB` tracks need `volume=0.45..0.55`.
- **NEVER Put `loudnorm` Inside `filter_complex` After `amix`:** FFmpeg's `loudnorm` lookahead inside a complex mix graph can silently trim `~2.3s` off the spoken ending! Normalize raw VO first, mix with EQ + `sidechaincompress` + `alimiter=limit=0.82:level=disabled:attack=0.1:release=50`, then `ffprobe` exact duration AND listen to the tail via `read_file`!
- **Whisper Re-Alignment on Tightened VO (`> 0.28s → 0.17s` + Optional `atempo=1.12..1.18`):** When tightening long pauses on extended deep-dive narrations (`60–105s`), run Whisper **WITHOUT `initial_prompt`** (`initial_prompt=""`) so Whisper never skips words!

### B. Mandatory Beat-Drop Alignment & Sidechain Vocal-Pocket Workflow
1. **Audition & Scan RMS First:** Always listen to the candidate BGM via `read_file` (`AudioOptions`) and inspect 3-second RMS energy buckets to locate the exact **build-up** (`t_start`) and **main orchestral/bass drop** (`t_drop`).
2. **Align Drop to Act 2 Turning Point:** Choose `ss = t_drop - t_video_climax` so Act 1 rides the rising tension and the **main viral drop hits dead-on the story's turning point** (e.g., `t_bgm_start = 37.5s` on *Me and the Devil* lands the 0:57.9 drop right on `20.4s` raid entry and the 1:24.0 hit on the `46.5s` closing title!).
3. **Never Double-Stack BGM & Never Ship Dead Air:** Always mix fresh from raw `audio/voiceover.wav` (or pause-tightened `voiceover_tight.wav`, verifying `audio_silence_pct <= 18%` and `word_count > 0` in `whisper_words.json`!) + the chosen viral BGM — NEVER layer a new BGM over an existing `master_audio.wav`, and NEVER ship a `99.6%` sub-bass dead hum with zero foley SFX!
4. **Broadcast Sidechain + Vocal-Pocket EQ Command (Verified `-16.8 dB` mean / `-1.4 dB` max / `0` clips):**
   ```powershell
   $filter = "[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=49.0,atrim=0:49.0," +
             "highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=1.6,volume=1.34,asplit=2[vo_mix][vo_sc];" +
             "[1:a]atrim=start=37.5:duration=49.0,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo," +
             "equalizer=f=900:t=q:w=1.0:g=-2.2,equalizer=f=2200:t=q:w=1.2:g=-3.8,volume=0.45," +
             "afade=t=in:st=0:d=0.45,afade=t=out:st=47.2:d=1.8[bgm_eq];" +
             "[bgm_eq][vo_sc]sidechaincompress=threshold=0.018:ratio=4.5:attack=16:release=260:makeup=1.0[bgm_duck];" +
             "[vo_mix][bgm_duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.80:level=disabled:attack=0.1:release=50[out]"
   ffmpeg -v error -y -i audio/voiceover.wav -i audio/bgm_viral/track.mp3 `
     -filter_complex $filter -map "[out]" -c:a pcm_s16le -ar 48000 -ac 2 audio/master_audio.wav
   # Lossless 0.3s video stream-copy swap (zero video quality loss!):
   ffmpeg -v error -y -i Master_Orig.mp4 -i audio/master_audio.wav `
     -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 -shortest -movflags +faststart Master_Final.mp4
   ```
5. **Listen to Final Mix via `read_file`:** Confirm crisp VO intelligibility, dead-on drop sync, smooth ducking, and zero distortion before delivery.
