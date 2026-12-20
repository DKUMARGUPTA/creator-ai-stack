---
name: yt-voice
description: Make AI narration sound like a real human — humanized Hinglish script, TTS generation settings, FFmpeg audio chain, synced MP4. Fixes robotic, hard-to-understand AI audio.
version: 1.1.0
---

# yt-voice — Human AI Voice Pipeline

## Goal
Take a written script and produce narration people describe as "bhai ye AI voice nahi lag rahi". Four outputs: (1) humanized script, (2) TTS generation code, (3) FFmpeg chain, (4) final synced MP4.

## Why AI Audio Sounds Fake — the 4 roots
1. **Monotone prosody** — every word gets equal energy
2. **Machine-gun pacing** — zero pauses, zero breath
3. **Hinglish rhythm clash** — English engine butchering Hindi words
4. **Written script fed to a speech engine** — full sentences, no fillers, no interruptions

Fix all four in order: script → engine → settings → post-processing. Skipping the script step is why most AI narration fails no matter the engine.

---

## STEP 1 — Humanize the Script
- Fillers, natural: *yaar, matlab, dekho, toh* — 2–3 per 100 words, never more (more sounds drunk, not human)
- Split long sentences into fragments ≤12 words
- Insert markers: `[short pause]`, `[dramatic pause]`, `[breath]`
- Mark stress: `[emphasis]` before the word that carries the line
- Phonetic spellings for words the engine eats: Visuals → *Vee-joo-als*, Thumbnail → *Thum-nail*

## STEP 2 — Engine & Voice
- **ChatTTS** (local, free — has built-in laughter + breath) or **Coqui XTTS v2** (local, free — voice cloning from a 6s sample)
- Cloud option: Azure neural voice **"Swara"** — good Hinglish rhythm, free tier
- Character: conversational / young / energetic. NEVER the "documentary narrator" preset.

## STEP 3 — Generation Settings
| Setting | Value | Why |
|---|---|---|
| emotion | Excited / Conversational / Storytelling | monotone killer #1 |
| stability | 0.3–0.5 | lower = more alive variation |
| variance / exaggeration | 0.6–0.8 | pitch + energy swings |
| speed | 1.0x–1.05x | never stretch audio afterwards with uniform atempo |
| SSML breaks | `<break time="500ms"/>` at [dramatic pause] | pacing |
| SSML pitch | `<prosody pitch="+10%">` on questions | melody |

## STEP 4 — FFmpeg Post Chain (order matters)
```bash
# 1 de-ess → 2 EQ (body boost, sizzle cut) → 3 compress 2.5:1 → 4 room tone → 5 loudnorm
ffmpeg -i tts_raw.wav -af "
highpass=f=80,
deesser=i=0.3,
equalizer=f=300:width_type=q:width=1.0:g=3,
treble=f=10000:g=-4,
acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150:makeup=2,
aecho=0.8:0.85:60:0.12,
loudnorm=I=-14:TP=-1.5:LRA=11
" -ar 48000 tts_final.wav
```
- The tiny room tone (`aecho 0.8:0.85:60:0.12` ≈ 5% mix, ~60ms) is the game-changer: **dry audio screams "AI"**. 5% room reverb makes it feel recorded in a real room.
- Output: −14 LUFS (YouTube standard), true peak −1.5 dB.

## Full Copy-Paste Prompt
```
Act as an audio director. Humanize my script and build my TTS + FFmpeg pipeline.
Script: [PASTE SCRIPT]
Voice: [male/female], mood: [energetic/conversational/storytelling]
Engine I will run: [ChatTTS / XTTS v2 / Azure]

Do exactly this:
1. Rewrite the script: fillers (yaar/matlab/dekho/toh, max 3 per 100 words), fragments ≤12 words, [short pause]/[dramatic pause]/[breath] markers, [emphasis] marks, phonetic spellings for hard English words in Hindi context
2. Generation code for my engine with: stability 0.4, variance 0.7, speed 1.02, SSML <break time="500ms"/> at dramatic pauses, <prosody pitch="+10%"> on questions
3. The exact FFmpeg chain: de-ess → EQ (300Hz +3dB, 10kHz −4dB) → acompressor 2.5:1 → aecho room tone ~5% → loudnorm -14 LUFS / TP -1.5dB
4. The mux command to combine tts_final.wav with my video.mp4 (video stream copied, audio AAC 192k)

Give me the humanized script FIRST as plain text I can review before generating audio.
```

## Mux Command (output 4)
```bash
ffmpeg -i video.mp4 -i tts_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final.mp4
```

## Honest Limits
- This skill designs the pipeline; it does not render audio. You need ChatTTS/XTTS v2 installed locally (free) or an Azure account (free tier).
- Always generate 30 seconds first and listen before committing to the full video.
- Hinglish quality varies by engine — test Hindi-heavy and English-heavy sentences separately; feed Hindi-script Devanagari text to Hindi voices, Roman to English voices, and mix at the edit if needed.
- Don't stack every trick at once. If it still sounds off, the script (Step 1) is usually the culprit — not the engine.
