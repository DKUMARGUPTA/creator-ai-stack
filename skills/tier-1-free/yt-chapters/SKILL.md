---
name: yt-chapters
description: Generate and validate YouTube chapters — 0:00 start, minimum 3 chapters, each at least 10 seconds, keyword-rich names. Zero dependencies.
version: 1.1.0
---

# yt-chapters — Chapters Generator + Validator

## Goal
Chapters that help retention AND search: correct format, keyword-rich names, no rule violations that silently disable chapters.

## The 4 Hard Rules (YouTube enforces these)
1. First chapter MUST start at 0:00 — one second late and ALL chapters are disabled
2. Minimum 3 chapters
3. Each chapter minimum 10 seconds
4. Timestamps must be ascending, format `M:SS` or `MM:SS`

## When to Use
- Before every upload
- Auditing old videos whose chapters silently broke

## What You Need to Provide
1. Script/sections with rough timings, OR a full transcript with timestamps
2. Main keyword (optional)

## What You Get Back
1. Chapter list, validated against all 4 rules
2. Names written as search phrases ("Step 1: Script AI se free" — not "Part 1")
3. Violations found in existing chapters + exact fixes

## Copy-Paste Prompt
```
Act as a YouTube chapters specialist.
Content with timings: [PASTE SCRIPT SECTIONS W/ TIMINGS OR TRANSCRIPT]
Main keyword: [KEYWORD or "choose"]

1. Generate chapters: first at 0:00, ≥3 chapters, each ≥10 seconds, names = mini search phrases containing the keyword or a benefit (never "Part 1", never "Intro" for a chapter that has content)
2. Validate against ALL 4 rules and print PASS/FAIL for each rule
3. If I pasted existing chapters: list every violation and the corrected line

Output the final block exactly in YouTube description format (lines like `0:00 Title`) ready to paste.
```

## Output Format
Validated chapter block in a code fence + the 4-rule PASS/FAIL checklist.

## Honest Limits
- Timings from a script are estimates ±20%; re-check against the final edit before uploading, one wrong timestamp breaks everything.
- Chapters also feed YouTube's "key moments" in search — keep names factual, not clickbait.
