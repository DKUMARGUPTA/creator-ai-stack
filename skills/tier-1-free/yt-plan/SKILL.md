---
name: yt-plan
description: Turn one video idea into a complete shoot-ready plan — angle, viewer promise, structure, b-roll list, length. Zero dependencies.
version: 1.1.0
---

# yt-plan — Video Planner

## Goal
Convert one idea into a complete plan so you never sit in front of the camera wondering "ab kya bolna hai".

## When to Use
- Right after yt-viral gives you a winning idea
- Before scripting (yt-script consumes this plan)

## What You Need to Provide
1. The idea/title
2. Target viewer (beginner / intermediate / buyer)
3. Target length (Short <60s, Mid 4–8 min, Long 10–20 min)

## What You Get Back
1. **Angle** — the one sentence that makes this video different
2. **Viewer promise** — what they can do after watching
3. **Structure map** — timestamped blocks: hook → setup → value blocks (3–5) → proof → CTA
4. **Retention spikes** — a planned pattern-interrupt every 30–40 seconds
5. **B-roll list** — one visual idea per block
6. **CTA plan** — what you ask for and where (at 70%, never at the start)

## Copy-Paste Prompt
```
Act as a YouTube video strategist. Build a shoot-ready plan.
Idea: [IDEA]. Viewer: [BEGINNER/INTERMEDIATE/BUYER]. Length: [X MIN].
Language style: Hinglish, spoken not written.

Give me:
1. ANGLE — one sentence on why this video beats every other video on this topic
2. PROMISE — "after this video the viewer can ___"
3. STRUCTURE — timestamped blocks with a one-line goal each: 0:00 hook, setup, 3–5 value blocks, proof/result, CTA
4. RETENTION SPIKES — one planned pattern interrupt per 30–40s (question to camera, b-roll change, on-screen number, mini-story, "but here's the mistake")
5. B-ROLL LIST — one concrete visual per block (screen recording, prop, action)
6. CTA — exactly what to ask and at what % of the video

Rules: no block without a goal; every value block must answer "so what?"; CTA never in the first 30 seconds.
```

## Output Format
Numbered sections 1–6 as above. Structure as a timestamp table.

## Honest Limits
- Plans are hypotheses. Your first 3 videos with a new format teach you more than any plan — log what happened and feed it back.
- B-roll ideas assume you can screen-record or shoot basic footage.
