---
name: yt-seo
description: Keyword research + metadata optimization for a video — main keyword, long-tails, title/description rewrite, tags, pinned comment. Zero dependencies.
version: 1.1.0
---

# yt-seo — Search Optimizer

## Goal
Make the video findable in YouTube search and suggested — for Hindi, English and Hinglish spellings of the same query.

## When to Use
- Before upload (finalize metadata)
- Refreshing old videos that get impressions but no clicks

## What You Need to Provide
1. Video topic / script summary
2. Current title + description if re-optimizing

## What You Get Back
1. **Keyword set** — 1 main keyword + 5 long-tails, each in up to 3 spellings (Hindi script / Roman Hindi / English)
2. **Title rewrite** — keyword in first 40 chars, ≤60 total
3. **Description rewrite** — first 120 chars carry the main keyword + benefit
4. **Tag list** — 15, mirroring the spelling variants
5. **Pinned comment** — keyword-rich, adds a resource, invites one specific question
6. **Hashtags** — exactly 3

## Reality Check
Search ranking factors you control: title, description, transcript (captions), engagement. Tags are nearly dead. Captions are underrated — upload the script as captions and you just doubled your keyword surface.

## Copy-Paste Prompt
```
Act as a YouTube SEO specialist for the Indian market.
Video: [TOPIC/SUMMARY]. Current metadata: [PASTE or "new"].

Give me:
1. KEYWORDS — 1 main + 5 long-tail, each with Roman-Hindi, Devanagari and English variants people actually type
2. TITLE — rewrite, main keyword in first 40 chars, ≤60 chars total, still human-readable
3. DESCRIPTION — first 120 chars keyword-loaded + benefit; keep any existing links if pasted
4. TAGS — 15 tags covering the spelling variants (Roman Hindi + Devanagari + English)
5. PINNED COMMENT — keyword-rich, one useful resource line, ends with ONE specific question to drive replies
6. HASHTAGS — exactly 3

Bonus: remind me to upload the script as captions file (.srt) — generate the .srt if I paste timestamps.
```

## Output Format
Numbered blocks 1–6. Keywords as a table: `Query | Roman | Devanagari | English | Intent`.

## Honest Limits
- No live search-volume data (that needs the YouTube API — see yt-studio). Suggestions are pattern-based, not volume-based.
- SEO takes 2–8 weeks to show effect on new channels. Shorts and CTR move faster.
