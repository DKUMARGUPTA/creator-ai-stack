---
name: yt-audit
description: 10-point channel audit with scores out of 10 per point and the top 3 fixes to do this week. Zero dependencies.
version: 1.1.0
---

# yt-audit — Channel Auditor

## Goal
A brutally honest channel health check across 10 points, scored, with the 3 highest-leverage fixes for this week — not a 20-item wish list.

## When to Use
- Monthly
- Before approaching sponsors/clients (send them the audit, not just a pitch)
- When growth stalled and you don't know why

## What You Need to Provide
Channel URL + answers to: niche in one line, upload frequency, last 5 video titles + views, subscriber count.

## The 10 Points (scored /10 each)
1. Niche clarity — can a stranger say in 5 seconds what this channel is about?
2. Banner — value promise + upload schedule visible
3. Thumbnail consistency — recognizable system across last 10
4. Title pattern — repeatable formula, keyword-front-loaded
5. Upload schedule — fixed day/time, actually kept
6. Playlists — binge paths by topic, not by date
7. About section — keywords + who it's for + contact
8. End screens + cards — every video routes to a next video
9. Community tab — alive between uploads (polls, posts weekly)
10. Monetization readiness — watch-hours math, evergreen vs chase ratio

## What You Get Back
Scorecard (total /100), the 3 weakest points, and exactly 3 fixes for THIS WEEK with time estimates.

## Copy-Paste Prompt
```
Act as a YouTube channel auditor. Be blunt, no motivation-speak.
Channel: [URL]. Niche: [ONE LINE]. Uploads: [FREQUENCY]. Subs: [N].
Last 5 videos (title + views): [PASTE]

1. Score all 10 points /10 with one-line justification each:
   niche clarity, banner, thumbnail consistency, title pattern, upload schedule, playlists, about section, end screens/cards, community tab, monetization readiness
2. Total /100 + the 3 weakest points
3. Exactly 3 fixes for THIS WEEK: what to do, how long it takes, expected effect

Rules: if I didn't provide data for a point, score it on what I gave and flag "assumed". No score without a reason.
```

## Output Format
Scorecard table `# | Point | Score | Why` → total → top-3 fixes.

## Honest Limits
- The model can't see your actual channel visuals — describe them or paste screenshots for accurate scores.
- An audit is a snapshot. Do the 3 fixes, then re-audit in 30 days.
