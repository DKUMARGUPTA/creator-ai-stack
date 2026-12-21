# Localization Guide — One Video, Many Languages

You have one finished video that works. This guide gets it in front of a second-language audience without rebuilding from zero: which route to take, which languages are ready, where the tools break, and how to upgrade the voice when you outgrow the free engines.

Skills used here: **yt-translate** (the translation workflow) → **yt-subtitles** (captions) → **yt-dub** (the dub track) on the **yt-voice** engine. Helper: `scripts/subtitle-gen.sh` (real timestamps, free, offline).

## Three routes — pick per video, in this order

| Route | What you make | Effort | When to pick |
|---|---|---|---|
| **A. Subtitles-first** | Translated `.srt` as CC on the SAME video | 30–60 min | Always first. Cheapest demand test: the language is proven when viewers who need it start commenting |
| **B. Dub track** | Translated VO mixed over the original audio | Half a day + QA | Route A got real traction for that language. Now the voice earns its cost |
| **C. Separate channel** | Full repackaging in the target language | A second channel's work | The language is big enough to carry its own brand, catalog and upload cadence |

Do not start at B. A dub nobody asked for is the most expensive way to test demand; captions are the cheapest.

## The pipeline per route

```
A: yt-translate → yt-subtitles MODE C (on a real SRT from subtitle-gen.sh) → upload as CC
B: yt-translate → subtitle-gen.sh (slot timings) → yt-dub (clean, trim, generate, mix)
C: everything above, plus yt-package + yt-seo in the target language,
   plus its own glossary file and upload cadence
```

One non-negotiable across all routes: **the glossary file.** yt-translate's approved table gets saved as `glossary-<language>.md` and fed into every future run for that language. Vocabulary consistency is what makes the second language feel like YOUR channel instead of a translation channel.

## Language practicality matrix

Starting points from free-tool defaults — measure on your own audio before trusting them for a publish.

| Language | ASR (`subtitle-gen.sh`) | Free TTS | Dub fit | Notes |
|---|---|---|---|---|
| Hindi (Devanagari) | Good with `small`+ model | Azure `hi-IN` voices, XTTS v2 OK | Good | Test Devanagari vs Roman-script input with your engine; quality differs per engine |
| **Hinglish (mixed)** | **WEAK — see warning below** | ChatTTS best with Roman script | Good | Your default audience language; the hardest captions to auto-generate |
| English (Indian accent) | Good | All engines | Good | Keep Indian idiom; do not import US/UK phrasing |
| Bengali, Tamil, Telugu, Marathi, Gujarati, Kannada, Malayalam, Punjabi | Partial — force the language code, expect errors | Free neural voices exist for all major Indian languages (Azure `-IN` voices; list with `pip install edge-tts && edge-tts --list-voices \| grep -- "-IN-"`) | Subtitles-first | Glossary matters most here; get a native-speaker read before publishing |

## THE HINGLISH ASR WARNING

Code-mixed speech — Hindi and English switching mid-sentence — is where speech recognition accuracy drops hardest:

- **Word errors cluster at switch points.** The sentence skeleton survives; the English tech words inside Hindi grammar (or vice versa) get mangled.
- **Do not trust auto-detect.** Pass the dominant language code explicitly (`hi` or `en`) to `subtitle-gen.sh`.
- **Timing usually survives; spellings do not.** Budget a manual fix pass on the SRT — the glossary doubles as your spell-check list.
- For regional languages, the `small` model output is a DRAFT, never a publish. Use `large-v3` if your machine allows, and proofread everything.

This is why Route A comes with manual QA built in — captions generated purely by ASR are a starting point (yt-subtitles MODE C exists for exactly this).

## Voice-clone upgrade path

Grow in this order; skip a level only when you know why.

| Level | Engine | Clones a voice? | Cost | Trade-off |
|---|---|---|---|---|
| 0 | edge-tts / Azure neural free tier | No | Free quota (~500k chars/month) | Zero setup, best regional-language coverage |
| 1 | ChatTTS local (`scripts/voice-setup.sh`) | No | Free, your CPU | Best Hinglish rhythm, no clone, no Devanagari |
| 2 | Coqui XTTS v2 | Yes — from a 6s sample | Free, your CPU/GPU | Quality varies; train the reference clip in the TARGET language |
| 3 | GPT-SoVITS / CosyVoice2 / Fish Audio | Yes — dedicated voice-clone toolkits | Free, heavier setup | Outside this repo's install scope by design — evaluate and wire in yourself if you need studio-grade cloning |

Rules that apply at every level: clone only your OWN voice; anyone else's voice needs their explicit consent. And no engine rescues a written-style script — yt-voice STEP 1 (humanization) stays mandatory.

## QA checklist before publishing a localized video

- [ ] Glossary applied everywhere: title, description, captions, VO — no term drift
- [ ] Captions: spot-check 5 cues for reading speed (≤ ~16 chars/sec) and line breaks (yt-subtitles rules)
- [ ] Dub: listen to slots 1–2 and your densest slot; lip-flap on closeups → cutaway or accept knowingly
- [ ] Both audio tracks at −14 LUFS (yt-voice chain + yt-dub mix)
- [ ] One language per metadata set — do not mix scripts in one title or thumbnail
- [ ] Route B/C: native-speaker read of the full script before render, not after

## Honest limits

- The matrix is a map of free-tool defaults, not benchmarks — your audio, accent and engine version move every number.
- Auto-dub ceiling is well below a human VO artist. Route B pays off only after Route A proves demand; until then it is a hobby.
- This guide is strategy, not translation — quality is won or lost at yt-translate's glossary checkpoint.
- Free-tier quotas change without notice; re-check the TTS engine matrix in docs/languages.md when a quota shrinks.
- Nothing here clones consent: voice cloning without the owner's permission is unethical and, in many cases, illegal.
