---
name: yt-studio
description: Read your real channel data through YOUR OWN Google Cloud project — traffic sources, CTR, retention, subscriber sources — and turn it into decisions. Tier 3.
version: 1.1.0
requires: Google Cloud project (OAuth) — yours, not a third-party service
---

# yt-studio — Your Channel Data (Tier 3)

## Goal
Turn YouTube Studio's raw numbers into weekly decisions, using YOUR OWN Google Cloud project. No third-party analytics service sees your data.

## Setup Once (15 minutes, free)
1. [console.cloud.google.com](https://console.cloud.google.com) → New project
2. Enable **YouTube Data API v3** (+ **YouTube Analytics API** for deeper metrics)
3. OAuth consent screen → External → add yourself as test user
4. Credentials → OAuth Client ID → Desktop app → download JSON
5. Daily free quota: **10,000 units**. A `videos.list` costs 1 unit; `search.list` costs 100 — search sparingly.

## The Analysis Tools (what to ask for)
| # | Analysis | Data needed | Decision it drives |
|---|---|---|---|
| 1 | Traffic source split | Analytics | Where to double down (Suggested vs Search vs Shorts) |
| 2 | CTR by video | Analytics | Which thumbnails need yt-visual remake |
| 3 | Average view duration by video | Analytics | Which format retains |
| 4 | Subscriber source per video | Analytics | Which videos convert viewers → subs |
| 5 | Impressions trend | Analytics | Packaging problem vs distribution problem |
| 6 | Search terms report | Analytics | Feed yt-seo with real queries |
| 7 | Title pattern comparison | Data API | Your repeatable title formula |
| 8 | Upload-time performance | Data API | Your best publish slot |
| 9 | Playlist binge rate | Analytics | Playlist order fixes |
| 10 | Shorts vs long funnel | Analytics | How Shorts viewers convert |
| 11 | Top outliers (views ÷ channel avg) | Data API | Feed yt-viral with real ratios |
| 12 | Comment sentiment sample | Data API | Content topics your audience begs for |
| 13 | Weekly health snapshot | Both | The one number to move this week |

## Copy-Paste Prompt
```
Act as a YouTube data analyst. I'll paste raw numbers from YouTube Studio / my API pulls.
Data: [PASTE]
Question: [ONE OF THE 13 ANALYSES or "full health check"]

Give me:
1. What the data says — 3 findings, each tied to a specific number I pasted
2. What it means — the decision each finding drives (thumbnail remake / format change / schedule shift)
3. This week's ONE metric to move + the move

Rules: no advice without a number behind it; flag assumptions clearly.
```

## Output Format
Findings → decisions → one metric focus.

## Honest Limits
- Setup is one-time but real: OAuth screens can intimidate beginners — budget the 15 minutes.
- Analytics API has ~48h delay on some metrics; don't panic over yesterday's numbers.
- This skill interprets data you provide; it does not pull data by itself (keeps the stack dependency-free).
