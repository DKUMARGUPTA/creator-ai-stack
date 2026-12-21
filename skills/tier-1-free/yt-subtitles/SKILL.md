---
name: yt-subtitles
description: Broadcast-standard captions for your videos — line length, reading speed and split rules; three input workflows (script, raw transcript, timestamped SRT); pairs with scripts/subtitle-gen.sh for real timestamps. Kills wall-of-text and mid-phrase caption breaks.
version: 1.0.0
---

# yt-subtitles — Broadcast-Standard Captions

## Goal
Captions people can actually read at playback speed. Inputs: your script, a raw transcript, or a machine-generated SRT. Output: a clean, numbered cue list plus a valid `.srt` block ready to upload or burn in.

## The 6 Rules (every cue, every time)
| # | Rule | Number |
|---|---|---|
| 1 | Max 2 lines per cue | ~42 characters per line (Latin) / ~35 (Devanagari) |
| 2 | Reading speed | under ~16 characters per second |
| 3 | Cue duration | 1–7 seconds; longer than 7 → split at punctuation |
| 4 | Split points | at punctuation or joining words (aur, lekin, toh, "and", "but") — never inside a noun phrase, never between verb and object |
| 5 | No orphan words | never leave a single short word alone on line 2 |
| 6 | Verbatim content | numbers, product names and tech words exactly as spoken; sound cues like [music] or [applause] get their own cue, sparingly, only when the sound carries meaning |

One sentence may span two cues only at a natural break. A cue must never start with a closing punctuation mark.

## Timing Sources — pick one
1. **Estimated (pre-record):** build cues from the script at a natural pace of 2.5–3 words per second, cumulative from 0:00. Good for planning and burn-in drafts — mark everything ESTIMATED.
2. **Real timestamps (post-record):** run `bash scripts/subtitle-gen.sh yourfile.mp4 hi` — faster-whisper produces a real `.srt` from the actual audio. Then clean it with MODE C.
3. **Editor export:** export a transcript from your editor and use MODE B or C.

## WORKFLOW A — Script → cue list
Before recording or for burn-in drafts: paste the script, get a full cue list with estimated timing plus a note on which lines will be too fast to read at your video's pace.

## WORKFLOW B — Raw transcript → cleaned cues
After recording with no timestamps: the AI first cleans the transcript (fillers kept only when meaningful, stutters removed), then builds the cue list with estimated timing.

## WORKFLOW C — Machine SRT → standard cues
From `subtitle-gen.sh` or any auto-captions: keep the real timestamps, merge cues shorter than 1 second, split cues longer than 7 seconds or over the line limit, fix punctuation and casing, keep strict time order. This is the mode you will use most — auto-captions are a starting point, never a deliverable.

## Full Copy-Paste Prompt
```
Act as a broadcast subtitle editor for YouTube videos. Work in [MODE A: from script / MODE B: from raw transcript / MODE C: from timestamped SRT].

TEXT:
[PASTE SCRIPT OR TRANSCRIPT — for MODE C paste the full SRT]

Language: [Hinglish / Hindi / English / other]. Video length: [MM:SS]. Output format: [YouTube CC .srt / burn-in captions / dub script for yt-dub].

Produce a numbered cue list that obeys every rule:
1. Maximum 2 lines per cue, about 42 characters per line (Latin) or 35 (Devanagari)
2. Reading speed under about 16 characters per second — if a cue is too dense, split it
3. Cue length between 1 and 7 seconds; a sentence may span two cues only at punctuation
4. Split at punctuation or joining words (aur, lekin, toh, magar, "and", "but") — never inside a noun phrase or between a verb and its object
5. No orphan words: never leave a single short word alone on line 2
6. Keep numbers, product names and tech words exactly as spoken
7. Sound cues like [music] or [applause] on their own cue, sparingly, only when the sound carries meaning

Mode rules:
- MODE A: estimate start and end per cue at a natural pace of 2.5-3 words per second, cumulative from 0:00. Label the whole list ESTIMATED.
- MODE B: clean the transcript first (keep fillers only when meaningful, remove stutters), then build cues with ESTIMATED timing like mode A.
- MODE C: keep the real timestamps; merge cues shorter than 1 second; split cues longer than 7 seconds or over the line limit; fix punctuation and casing; keep strict time order.

Output, in this order: (1) the numbered cue table (start | end | line 1 | line 2), (2) the same list as a valid SRT block I can save as .srt, (3) a 3-line quality report: total cues, longest cue, and any cue you could not make fit with the reason.
```

## Burn-In vs CC
- **CC (.srt upload):** viewer can toggle, YouTube indexes the text — prefer this whenever visuals already carry the text style
- **Burn-in (edit or ffmpeg `subtitles` filter):** needed when style matters or the platform strips captions — use one readable font family per script (Noto Sans for Latin, Noto Sans Devanagari for Hindi, see docs/languages.md), high contrast outline, bottom-center, safe-margin above any end-screen elements
- Never burn and upload the same captions twice on one video — pick one primary path

## When NOT to Use
- Karaoke-style word-level captions (one word highlighted at a time) — that is a motion-graphics job, not a cue list
- Live stream captions — different timing model entirely
- Deciding dub timing — that is yt-dub's fit-to-slot pipeline
- Auto-captions as final output — always pass them through MODE C first

## Honest Limits
- Estimated timing (MODE A/B) drifts from the real recording — always regenerate or verify against actual audio before publishing.
- Hinglish and other mixed-language audio confuses speech recognizers: pass the dominant language code to subtitle-gen.sh explicitly and expect to fix spellings where the language switches (timing usually stays right).
- Machine SRT quality depends on audio quality — noise, overlapping speakers and strong accents degrade both text and timestamps; proofread every cue.
- Devanagari shaping breaks in some burn-in pipelines — test one frame with conjunct characters before a full render.
- The rules here are tuned for spoken YouTube content; film-style verbatim subtitling has stricter conventions than this skill covers.
