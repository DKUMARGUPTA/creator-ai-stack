---
name: yt-script
description: Write spoken-style Hinglish YouTube scripts that hold retention — 15-second hook, pattern interrupts, natural fillers, CTA at 70%. Zero dependencies.
version: 1.1.0
---

# yt-script — Retention Script Writer

## Goal
A script that sounds like you talking to a friend over chai — not an essay read aloud. Spoken rhythm, hook in 15 seconds, retention spikes, CTA at 70%.

## When to Use
- After yt-plan (paste the plan here)
- Rewriting an old script that tanked

## What You Need to Provide
1. The yt-plan output (or just the idea if you're in a hurry)
2. Optional: `templates/voice.md` filled in — then the script matches YOUR voice
3. Target duration

## What You Get Back
1. Full script with `[SECTION]` markers
2. Inline b-roll notes: `[B-ROLL: ...]`
3. Word count + estimated runtime (Hindi/Hinglish ≈ 130–150 words/min)

## Script Rules (what makes it retain)
- **Spoken, not written**: sentences ≤12 words. Fragments are good. "Dekho" and "matlab" are allowed — naturally, 2–3 per 100 words.
- **Hook in 15s**: state the payoff + the stakes in the first two lines. No channel intro, no "namaste dosto" before the value.
- **Pattern interrupt every 30–40s**: question to camera, number on screen, mini-story, "lekin yahan sab galti karte hain".
- **Open loops**: tease the best part early, pay it off late.
- **CTA at 70%**, once, 10 seconds max. End loops back to the opening line.

## Copy-Paste Prompt
```
Act as a YouTube scriptwriter for Indian creators. Write a spoken-style script.
Plan: [PASTE YT-PLAN OUTPUT OR IDEA]
Voice: [PASTE templates/voice.md OR: energetic young creator, Hinglish, friendly "bhai" tone]
Duration: [X MINUTES]

Rules:
- Hinglish, spoken rhythm, sentences ≤12 words, natural fillers (yaar, matlab, dekho, toh) 2–3 per 100 words — not more
- First 15 seconds = payoff + stakes, no intro
- Pattern interrupt every 30–40 seconds, mark each with [SPIKE]
- Add [B-ROLL: description] lines where visuals change
- CTA at ~70% mark, once
- Last line loops back to the opening line
- Mark the hook's strongest words with *asterisks*

Output: full script with [SECTION] headers, b-roll inline, then word count + estimated runtime.
```

## Output Format
Script first, no preamble. Then: `Word count: X ≈ Y min`.

## Honest Limits
- The script is a draft — read it aloud once and replace any word you would never actually say. 5 minutes of editing beats 100% AI text.
- Estimated runtime assumes your real speaking pace; record 30s and recalculate your own words/min.
- For AI narration, feed this script to **yt-voice** next — written-style scripts sound robotic no matter the engine.
