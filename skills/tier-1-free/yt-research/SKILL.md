---
name: yt-research
description: Research-ground any video before scripting — real data points, real audience questions, competitor gap, trend check, fact-risk list. Free tools only, zero dependencies.
version: 1.0.0
---

# yt-research — Research Brief Builder

## Goal
Turn a hot idea into a *grounded* idea. Script likhne se pehle topic ke real data points, real audience questions aur competitor gap nikalna — taaki video facts par khadi ho, assumptions par nahi. Retention se pehle trust banta hai.

## When to Use
- Right after yt-viral picks the idea, BEFORE yt-plan (the brief upgrades the angle)
- Every data-heavy video: finance, tech, news explainer, health, education
- Any video where you plan to say a number ("₹2,000 me best", "30% faster", "India me 80% log")

## What You Need to Provide
1. The idea/title (one line)
2. Niche + target viewer
3. Language: Hinglish / Hindi / English (sources get searched in that language too)

## What You Get Back
1. **5 verified data points** — number + who published it + year, ready to cite on screen
2. **5 real audience questions** — pulled from YouTube/Google autocomplete style queries and Reddit/Quora phrasing
3. **Competitor gap scan** — 3 top videos on this topic: what all of them cover, what NONE of them cover (that gap is your angle)
4. **Trend check** — is interest in this topic rising, falling, or seasonal (Google Trends logic)
5. **Angle upgrade** — final angle sentence rewritten using the gap
6. **Fact-risk list** — claims that need care (health, finance, legal) + how to phrase them safely ("can help" not "cures")

## Copy-Paste Prompt
```
Act as a YouTube research analyst. Build a research brief for a video.
Idea: [IDEA]. Niche: [NICHE]. Viewer: [VIEWER]. Language: [HINGLISH/HINDI/ENGLISH].

Give me:
1. FIVE DATA POINTS — the 5 most useful verified facts/numbers for this video. For each: the figure, who published it, and the year. If you are not certain a figure is real, mark it UNVERIFIED — do not invent.
2. FIVE AUDIENCE QUESTIONS — the exact questions real viewers search on this topic (YouTube autocomplete style + Reddit/Quora phrasing), in my target language.
3. COMPETITOR GAP — list the 3 things top videos on this topic all cover, then name 2 concrete things none of them cover. The gap must be checkable by a viewer.
4. TREND CHECK — rising / falling / seasonal, and why.
5. ANGLE UPGRADE — rewrite my angle in one sentence so it attacks the gap.
6. FACT-RISK LIST — every claim in this video that touches health, money, or law, and the safe way to phrase each.

Rules: no invented statistics — UNVERIFIED beats fake. Sources must be nameable (site + year). Questions must be phrased the way viewers actually type, not the way marketers write.
```

## Output Format
Numbered blocks 1–6. Data points as a mini-table (figure / source / year / UNVERIFIED flag).

## When NOT to Use
- Opinion, story or entertainment videos with no factual claims — yt-plan is enough
- Breaking news you cannot verify in time — wait, or drop the claim

## Honest Limits
- The AI does the reasoning, you do the clicking: open the sources yourself before publishing and keep a note of them.
- Autocomplete research is manual: type your topic into YouTube/Google search and note the suggestions — that IS the audience-question data.
- Never publish a number you cannot trace to a named source. "Sab kehte hain" is not a source.
