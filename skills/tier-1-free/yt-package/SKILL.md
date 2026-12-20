---
name: yt-package
description: Package a video for upload — 3 scored title options, thumbnail text, full description, 15 tags, end-screen plan. Zero dependencies.
version: 1.1.0
---

# yt-package — Video Packager

## Goal
Everything around the video that decides whether it gets clicked: titles, thumbnail text, description, tags, end screen.

## When to Use
- After the script is locked, before upload
- Re-packaging an old video that had good retention but low CTR

## What You Need to Provide
1. Topic or final script (even a rough summary works)
2. Main keyword if you have one (else it picks one)

## What You Get Back
1. **3 titles** — ≤60 chars, keyword in first 40 chars, each with a different psychology (curiosity / result / fear) + a one-line CTR reasoning
2. **Thumbnail text** — ≤4 words, readable at 120px wide, plus what the image should show (feed to yt-visual)
3. **Description** — first 120 chars keyword-loaded (that's what shows before "more"), then 3–5 bullet benefits, links block, timestamp placeholder, 3 hashtags
4. **15 tags** — mix: 3 broad, 7 long-tail (Hindi + English + Hinglish spellings), 3 brand/series, 2 competitor-adjacent
5. **End-screen plan** — which video to point to and the last spoken line that sets it up

## Copy-Paste Prompt
```
Act as a YouTube packaging specialist. Package this video.
Video: [TOPIC OR SCRIPT SUMMARY]. Main keyword: [KEYWORD or "choose"].

Give me:
1. THREE titles ≤60 chars, keyword within the first 40 chars, each a different psychology (curiosity / result / fear-of-missing-out), each with one line of CTR reasoning
2. Thumbnail text: max 4 words, must be readable when the thumbnail is 120px wide. Say what the image should show.
3. Description: first 120 chars keyword-loaded; then 3–5 viewer-benefit bullets; links block; "chapters coming" placeholder; exactly 3 hashtags
4. FIFTEEN tags: 3 broad, 7 long-tail mixing Hindi/English/Hinglish spellings (e.g. both "kaise banaye" and "how to make"), 3 series/brand, 2 adjacent-topic
5. End screen: which of my other videos to promote (ask me for my catalog) + the exact last spoken line that leads into it

Rules: no title over 60 chars, no fake claims, thumbnail text must not repeat the title word-for-word.
```

## Output Format
Numbered blocks 1–5. Titles as a mini-table: `# | Title | Psychology | Why it clicks`.

## Honest Limits
- CTR reasoning is experience-based, not a guarantee. Publish, check CTR in YouTube Studio after 48h, keep the winner pattern.
- Tags matter little in 2026 ranking — the title + thumbnail + first line of description do the heavy lifting. Don't spend hours on tags.
