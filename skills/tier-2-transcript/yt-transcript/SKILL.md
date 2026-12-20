---
name: yt-transcript
description: Analyze any YouTube video from its transcript — summary, hook teardown, structure map, retention risks, 5 rewrite angles for your channel. Bring your own transcript (paste-in).
version: 1.1.0
requires: transcript text (any source)
---

# yt-transcript — Transcript Intelligence (Tier 2)

## Goal
Turn any video's transcript into intel for YOUR channel: how the video hooks, how it's structured, where it risks losing people, and 5 ways to make a better version for your audience.

## Design Note — Why Paste-In, By Choice
This skill is deliberately engine-agnostic: it consumes transcript TEXT from any source, so the stack stays 100% self-owned with zero external MCP servers.

Getting a transcript takes 20 seconds:
- On the video page: `...more` → **Show transcript** → copy
- Or use any transcript tool/script you already have
- Devanagari, Roman Hindi, English — all fine

## When to Use
- Reverse-engineering an outlier video before making your version
- Studying a top creator's structure in your niche
- Turning a competitor's video into 5 video ideas for you (not copies — angles)

## What You Need to Provide
1. The transcript (with timestamps if possible)
2. Video title + view count (context)
3. What you want: full teardown / hook only / ideas only

## What You Get Back
1. **3-line summary** — claim, proof, payoff
2. **Hook teardown** — first 15s reconstructed, scored on the 5 dimensions (curiosity/stakes/clarity/specificity/speed)
3. **Structure map** — every section with its job + average section length
4. **Retention risks** — 3 spots where viewers likely drop and why
5. **5 rewrite angles** — different audiences/angles where the same topic works for YOUR channel

## Copy-Paste Prompt
```
Act as a YouTube content analyst.
Video title: [TITLE]  Views: [N]
Transcript: [PASTE TRANSCRIPT]

Give me:
1. SUMMARY — 3 lines: main claim, proof used, final payoff
2. HOOK TEARDOWN — reconstruct the first ~15 seconds, score 1–10 on curiosity, stakes, clarity, specificity, speed, total /50
3. STRUCTURE MAP — table: section start → job of that section → approximate length
4. RETENTION RISKS — the 3 most likely drop points and why
5. FIVE REWRITE ANGLES — same topic, different audience or angle, each titled for my channel

Rules: quotes from the transcript stay verbatim; angles must be different videos, not copies.
```

## Output Format
Numbered blocks 1–5, structure map as a table.

## Honest Limits
- Garbage transcript = garbage analysis. Auto-captions of Hinglish videos often mangle words — skim-fix before pasting.
- Without real retention data, drop-point risks are educated guesses (see yt-retention for real data).
