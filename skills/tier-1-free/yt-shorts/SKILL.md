---
name: yt-shorts
description: Turn one long video into 3 loop-structured Shorts with new hooks, vertical safe-zone text and a channel CTA. Zero dependencies.
version: 1.1.0
---

# yt-shorts — Shorts Repurposer

## Goal
Extract 3 Shorts from every long video so one shoot feeds the algorithm for a week.

## When to Use
- After every long video is published
- When a long video underperformed — Shorts give the content a second life

## What You Need to Provide
1. The long video's script or transcript
2. Which moments felt strongest when recording (optional but helpful)

## What You Get Back
Per Short:
1. **Segment pick** — timestamp range from the long video + why this segment
2. **New first 3 seconds** — a fresh hook, not the long video's opening
3. **Vertical text plan** — what on-screen text goes where (top-safe, centre, none in bottom 25% + right 15%)
4. **Loop ending** — last line that flows straight back into the first line
5. **CTA** — one "full video on channel" line

## The Loop Rule
A Short that loops (end = beginning) gets rewatched. Rewatches count as view time. Every Short must pass: cut the last frame right before the first frame would repeat — the viewer can't tell where it ended.

## Copy-Paste Prompt
```
Act as a YouTube Shorts strategist. Extract 3 Shorts from this long video.
Script/transcript: [PASTE]. Strong moments I remember: [OPTIONAL].

For each Short give me:
1. SEGMENT — timestamp range + one line on why this segment can stand alone
2. HOOK — new first 3 seconds (different from the long video's opening), ≤12 words, spoken Hinglish
3. ON-SCREEN TEXT — what text appears when, respecting vertical safe zones (nothing critical in bottom 25% or right 15%)
4. LOOP — the last line that connects seamlessly back to the first line
5. CTA — one short "poora video channel par" line

Rules: each Short = ONE idea only; 25–50 seconds; no context-dependent references ("jaise maine pehle bola") — every Short must make sense alone.
```

## Output Format
Three blocks, one per Short, each with items 1–5.

## Honest Limits
- Timestamps assume your recording matches the script; verify against the real edit before cutting.
- Loops are an edit decision — the AI text sets it up, you must make the cut seamless in the editor.
