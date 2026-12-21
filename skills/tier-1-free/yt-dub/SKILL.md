---
name: yt-dub
description: Turn a translated script into a dubbed audio track that fits your video's timing — TTS text cleaning, trim-to-slot rewriting, per-slot audio generation on the yt-voice engine, ffmpeg duck-and-mix assembly. Free engines only (ChatTTS / XTTS v2 / Azure free tier).
version: 1.0.0
---

# yt-dub — Fit-to-Slot Dubbing

## Goal
Take the translated script from yt-translate and produce a dub track that sits ON your existing video without drifting out of sync: every spoken line lands inside the time slot the original narration left behind. Four outputs: (1) TTS-clean lines, (2) trimmed-to-slot lines, (3) per-slot audio files, (4) the ffmpeg assembly recipe that ducks the original audio and lays the dub on top.

## Why Dubs Drift — the physics
Translated speech runs longer than the original: a Hindi/Hinglish version of an English script typically runs 10–25% longer at natural pace. By the last minute the dub is seconds behind the visuals. You cannot fix this by speeding the whole track up — you fix it per line, in this order:

1. **Clean** — engines speak junk literally; strip what they must not read
2. **Trim** — rewrite each line to fit ITS slot, meaning always kept
3. **Never over-speed** — 1.2x sounds natural, 1.4x is the ceiling, beyond that rewrite shorter instead

---

## STEP 1 — Build the slot table
Timing comes from the real video, not guesses. Pick one:
- Run `bash scripts/subtitle-gen.sh yourvideo.mp4 hi` → real `.srt` with timestamps → one row per cue
- Or reuse the cue list from yt-subtitles (MODE A/C)
- Or export line timings from your editor

Slot table columns: `start | end | seconds | original line | translated line`. Each row is one audio slot to fill.

## STEP 2 — Clean the text for TTS (before any timing math)
- Keep ONLY basic punctuation: `. , ? !` — engines read dashes, quotes, brackets, emoji and markdown out loud or stumble on them
- Expand numbers and units the way they are actually spoken: 2000 → "do hazaar", 15% → "fifteen percent"
- Remove stage directions and anything that is not speech
- Keep the yt-voice markers ONLY if your engine consumes them (`[short pause]` → SSML break on Azure); raw ChatTTS gets the markers stripped
- Phonetic spellings for words the engine eats — same fix as yt-voice STEP 1

## STEP 3 — Trim each line to its slot
- Natural pace: ~2.5–3 words/sec (Hindi/Hinglish), ~2.8–3.2 words/sec (English). Measure YOUR engine once and reuse your number.
- For every line: estimated duration > slot seconds → mark TRIM
- Cut order (what to sacrifice first): fillers → doubled qualifiers → repeated references to earlier points → secondary clauses. NEVER cut: numbers, product names, the core promise of the line.
- Meaning test: if a cut changes what the viewer learns, the cut is wrong — shorten differently or let that one line overflow slightly (speed 1.15x on that segment only, `atempo=1.15`)
- Absolute ceiling: speed factor 1.2x accept, 1.4x max on short lines only, never beyond — a rushed dub sounds more fake than a late dub

## STEP 4 — Generate per-slot audio (the yt-voice engine)
- Local: `bash scripts/voice-setup.sh` (ChatTTS) — or XTTS v2 for a cloned voice; cloud free tier per docs/languages.md
- One file per slot: `seg-01.wav`, `seg-02.wav`, ... — never one long file; per-slot files let you regenerate ONLY the bad slots
- Apply the yt-voice STEP 4 post chain (de-ess → EQ → compress → room tone → loudnorm) to each file
- Render slots 1–2 FIRST, listen, fix engine settings, then batch the rest

## STEP 5 — Assemble and mix (ffmpeg)
Place each segment at its slot start, duck the original audio under the VO, normalize:

```bash
# 1) delay each dub segment into place (adelay takes MILLISECONDS, stereo needs two values)
ffmpeg -i seg-01.wav -af "adelay=3500|3500,apad" -t 4.2 seg-01-placed.wav

# 2) duck the original music/ambience under the dub (sidechain, VO is the key)
ffmpeg -i original_audio.wav -i dub_full.wav -filter_complex \
"[1:a]volume=1.0[vo];[0:a][vo]sidechaincompress=threshold=0.03:ratio=8:attack=5:release=300[bed]" \
-map "[bed]" -map 1:a -c:a pcm_s16le ducked_mix.wav

# 3) final loudness to YouTube standard, then mux (video stream copied, not re-encoded)
ffmpeg -i ducked_mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11" dub_final.wav
ffmpeg -i video.mp4 -i dub_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k dubbed.mp4
```

- `apad` + `-t <slot seconds>` forces every segment to exactly fill its slot — this is what keeps the whole track locked to the timeline
- For a simple 2-track mix without ducking: `volume=0.15` on the original bed is the lazy-but-workable version
- Keep the original audio audible under the dub (bed at 10–15%) — a dead-silent background between dub lines feels broken

## Full Copy-Paste Prompt
```
Act as a dubbing director. My video's original narration has fixed time slots and my translated script must fit them exactly.

TARGET LANGUAGE: [Hinglish / Hindi / English / other]
VOICE ENGINE: [ChatTTS / XTTS v2 / Azure voice name]
PACE: ~2.5-3 words per second spoken; speed factor up to 1.2x acceptable, 1.4x absolute max, beyond that rewrite shorter instead.

SLOT TABLE (start | end | seconds | original line | my translated line):
[PASTE SLOT TABLE — get it from scripts/subtitle-gen.sh output or the yt-subtitles cue list]

Do exactly this, in order:
1. TEXT CLEANING: strip every line to basic punctuation (., ?!), expand numbers and units the way they are spoken in the target language, remove markdown, emoji and stage directions. Show the cleaned table.
2. FIT CHECK: for each row, estimate spoken duration at my pace. Mark each OK or TRIM.
3. TRIM PASS: rewrite every TRIM line shorter — cut fillers first, then doubled qualifiers, then repeated references; never cut numbers, product names or the main promise. Add a "dropped" column naming what you removed. If a line cannot fit without losing meaning, mark OVERFLOW (atempo 1.15 on that segment).
4. STOP after step 3 and show me the final table for approval. Continue only after I say "approved".
5. GENERATION PLAN: one cleaned line per slot, named seg-01 ... seg-N, each with its slot start in milliseconds and slot duration in seconds.
6. ASSEMBLY RECIPE: ffmpeg commands that (a) pad each segment to exactly its slot length (apad + -t), (b) delay each into place (adelay=ms|ms), (c) duck my original audio under the dub with sidechaincompress, (d) loudnorm to I=-14, TP=-1.5, and (e) mux onto my video with the video stream copied.

Keep every step's output as a table I can edit by hand.
```

## When NOT to Use
- Close-up talking heads on dense speech: the mouth will not match — no engine fixes lip-sync. Show b-roll or cutaways over dubbed lines, or stay subtitles-first (see docs/localization-guide.md Route A).
- Singing and sung hooks: trim-to-slot destroys meter; leave the original vocals in.
- Reaction/commentary videos where the original speech IS the content: the original must stay audible and full — dub the overlays only.
- Multi-speaker scenes with overlapping dialogue: per-slot assembly assumes one voice at a time.

## Honest Limits
- No lip-sync, ever. A dub replaces the voice, not the mouth — plan visuals accordingly.
- ChatTTS with Devanagari is weak (see docs/languages.md): prefer Roman-script Hinglish, or Azure voices for Devanagari output.
- Slot assembly is a script, not a DAW: no crossfades, no music automation by default — good for VO-over-b-roll, tight for dialogue scenes.
- The pace numbers are starting points, not laws — measure your own engine's words-per-second and feed YOUR number back into the prompt.
- Always render and listen to slots 1–2 plus your densest slot before generating the full track.
- Dubbing someone else's video is content theft — this skill is for YOUR content or content you have written permission to localize.
