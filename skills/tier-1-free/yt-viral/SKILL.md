---
name: yt-viral
description: Find viral video ideas in your niche using outlier analysis, 21 hook formulas and 5-dimension hook scoring. Zero API keys needed.
version: 1.1.0
---

# yt-viral — Viral Idea Finder

## Goal
Give you 10 video ideas for your niche, each with an outlier-ratio estimate and two scored hooks — so you shoot the idea with the highest proof of demand, not the one you "feel" is good.

## Core Method
- **Outlier ratio** = a video's views ÷ the channel's average views. Ratio > 3x = outlier. Outliers are proven demand for a topic, packaging or angle.
- **Hook scoring** — every hook is scored 1–10 on 5 dimensions: curiosity, stakes, clarity, specificity, speed. Total out of 50; ship hooks scoring 40+.

## When to Use
- Before planning any video (feed yt-plan the winner)
- Weekly: find what is breaking out in your niche right now
- When your last 5 videos underperformed and you need a new angle

## What You Need to Provide
1. Your channel/niche (or a competitor channel name)
2. Optional: 3 videos you personally think went viral in your niche
3. Optional: your target language (Hindi / English / Hinglish)

## What You Get Back
1. 10 idea cards: topic, outlier evidence/estimate, target emotion
2. 2 hooks per idea, each with the 5-dimension score table
3. One recommended idea with reasoning

## Copy-Paste Prompt
```
Act as a YouTube viral strategist for Indian creators.
My niche: [NICHE/CHANNEL]. Language: [HINDI/ENGLISH/HINGLISH].
Videos I think are outliers in this niche: [PASTE TITLES + VIEW COUNTS, or "none"]

Give me 10 video ideas. For each idea:
1. Topic + why demand exists (estimate an outlier ratio: typical views of this topic on similar channels ÷ their channel average; flag estimates >3x as OUTLIER POTENTIAL and say which channel pattern you base it on)
2. Two hooks, each using a DIFFERENT hook formula from this list of 21:
   Question | Shock stat | Mistake warning | Before-After | Secret reveal | Challenge | List promise | Time promise ("in X minutes") | Contrarian | Story open | Result first | Curiosity gap | Fear of loss | Comparison | Tutorial promise | Case study | "Nobody tells you" | Money angle | Speed angle | Confession | Trend-jack
3. Score each hook 1–10 on: curiosity, stakes, clarity, specificity, speed. Show the table and total /50.

Rules: hooks must be ≤15 words, spoken-style Hindi/English mix if language is Hinglish, no clickbait I can't pay off in the video.
End with: the ONE idea you would shoot first and why (outlier evidence + best hook).
```

## Output Format
One table per section: `Idea | Formula | Hook | C/S/Cl/Sp/Spd | Total | Outlier est.` Then a short "shoot this first" verdict.

## Honest Limits
- Without real view counts from you, outlier ratios are estimates based on the model's knowledge — paste real numbers to get real ratios.
- The model cannot browse YouTube live. Recent trends (last 2–4 weeks) are unknown to it unless you paste them.
- A scored hook is a strong hook, not a guaranteed click — the thumbnail does half the work (use yt-visual).
