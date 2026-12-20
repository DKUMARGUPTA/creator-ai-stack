# Audio Pipeline: "AI se video kaise banaye"

Phase-1 deliverable produced with the **yt-voice** skill — the fix for robotic AI narration.
Four outputs: (1) humanized script, (2) TTS generation code, (3) FFmpeg chain, (4) mux command.

---

## Output 1 — Humanized Script (before → after)

The hook section, transformed:

**BEFORE (written style — this is what sounds robotic):**
> Aaj main aapko batata hoon ki AI se video kaise banaya jata hai. Ye process bahut aasan hai aur isme sabse important step ye hai ki aapki voice natural lagni chahiye.

**AFTER (spoken style, engine-ready — full marker system):**
```
30 din pehle maine [emphasis]AI se[/emphasis] video banana shuru kiya.
[dramatic pause]
Result dekho — [short pause] 3 lakh views.
[breath]
Aur yaar, maine ek bhi editor ko paisa nahi diya.
Aaj dekhta hoon — [emphasis]wahi poora process[/emphasis], screen pe, live.
[short pause]
Stay with me... kyunki Step 2 mein [emphasis]wahi trick[/emphasis] hai —
jo aapki AI voice ko human jaisi bana deti hai.
```

Transformation rules applied:
- Fillers: `yaar`, `dekho` (2 per 100 words — no more)
- Sentences ≤12 words, fragments allowed
- Markers: `[short pause]` / `[dramatic pause]` / `[breath]`
- `[emphasis]` on the words that carry the line
- Phonetic spellings where the engine struggles: `Visuals → Vee-joo-als`, `Thumbnail → Thum-nail`

---

## Output 2 — TTS Generation Code

### Option A: ChatTTS (local, free, built-in laughter + breath)
```python
# pip install ChatTTS torch torchaudio
import torch, torchaudio, ChatTTS

chat = ChatTTS.Chat()
chat.load(compile=False)

chunks = ["chunk 1 — hook text...", "chunk 2 — setup text..."]  # split per section

wavs = chat.infer(
    chunks,
    params_infer_code=ChatTTS.InferCodeParams(
        temperature=0.3,          # stability ~0.4 equivalent: alive, not monotone
        top_P=0.7,
        top_K=20,
    ),
    params_refine_text=ChatTTS.RefineTextParams(
        oral=2,                   # filler words ("yaar", "dekho") allowed
        laugh=1,                  # light laughter moments
        break_=[4, 6],            # pause density
    ),
)

for i, w in enumerate(wavs):
    torchaudio.save(f"chunk_{i}.wav", torch.tensor(w).unsqueeze(0), 24000)
```

### Option B: Coqui XTTS v2 (local, free, voice cloning from a 6s sample)
```python
# pip install TTS
from TTS.api import TTS

tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
tts.tts_to_file(
    text="humanized script text here",
    speaker_wav="my_voice_sample.wav",   # 6s clean sample of a voice you own
    language="en",                        # use "hi" for Devanagari text
    file_path="tts_raw.wav",
)
```

### Option C: Azure neural voice "Swara" (cloud free tier, best Hinglish rhythm)
Use SSML:
```xml
<speak version="1.0" xml:lang="en-IN">
  30 din pehle maine <emphasis>AI se</emphasis> video banana shuru kiya.
  <break time="500ms"/>
  Result dekho — <prosody pitch="+10%">3 lakh views?</prosody>
</speak>
```

### Settings that matter (any engine)
| Setting | Value |
|---|---|
| stability | 0.3–0.5 |
| variance / exaggeration | 0.6–0.8 |
| speed | 1.0x–1.05x (never stretch the file later) |
| emotion | Excited / Conversational / Storytelling |

**Always generate 30 seconds first and listen. Full video only after that.**

---

## Output 3 — FFmpeg Post Chain (order matters)

```bash
# 1 de-ess → 2 EQ → 3 compress 2.5:1 → 4 room tone (~5%) → 5 loudnorm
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

What each stage does:
1. `highpass 80Hz` — removes rumble
2. `deesser` — tames sharp "S" sounds (the #1 AI giveaway)
3. `equalizer 300Hz +3dB` — voice body/warmth; `treble 10kHz −4dB` — cuts artificial sizzle
4. `acompressor 2.5:1` — evens out loud-soft swings, voice sits forward
5. **`aecho 0.8:0.85:60:0.12` — the room tone. ~5% mix, ~60ms. Dry audio screams "AI"; this tiny reverb makes it feel recorded in a real room — the biggest game-changer in the whole chain.**
6. `loudnorm −14 LUFS, TP −1.5dB` — YouTube loudness standard

---

## Output 4 — Final Synced MP4

```bash
# visuals.mp4 = screen recordings + broll-intro.svg captured + thumbnail used as poster
ffmpeg -i visuals.mp4 -i tts_final.wav \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest \
  final_video.mp4
```

B-roll frames from the SVG (optional, frame-perfect route):
```bash
ffmpeg -framerate 30 -i broll_frame%03d.png -c:v libx264 -pix_fmt yuv420p broll.mp4
```

---

## Verification Checklist
- [ ] 30s test generated and listened BEFORE full render
- [ ] Fillers ≤3 per 100 words (more sounds drunk, not human)
- [ ] Every `[dramatic pause]` has a real 500ms break in the audio
- [ ] Room tone present (listen: A/B the dry file vs final — the final should sound "in a room")
- [ ] Loudness −14 LUFS (verify: `ffmpeg -i tts_final.wav -af loudnorm=print_format=summary -f null -`)
- [ ] Audio length matches video sections before mux
